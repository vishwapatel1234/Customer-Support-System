from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uvicorn
import re
import string
import joblib
import os
from router import route_query
from rules import get_rule_response
from cache import get_cached_response, set_cached_response
from rag import get_rag_response
from llm_client import generate_llm_answer
from validator import validate_response

# Global variables for models
models = {}

app = FastAPI(
    title="Intelligent Customer Support System",
    description="AI-powered customer support with ML intent classification, RAG, and LLM fallback",
    version="2.0.0"
)

@app.on_event("startup")
async def startup_event():
    print("=" * 60)
    print("STARTING CUSTOMER SUPPORT SYSTEM")
    print("=" * 60)

    try:
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        intent_path = os.path.join(BASE_DIR, "intent_model.pkl")
        vectorizer_path = os.path.join(BASE_DIR, "vectorizer.pkl")

        if os.path.exists(intent_path) and os.path.exists(vectorizer_path):
            models["intent_model"] = joblib.load(intent_path)
            models["vectorizer"] = joblib.load(vectorizer_path)
            print("[OK] ML models loaded successfully")
        else:
            print("[WARN] ML models not found. Intent classification will be limited.")
            models["intent_model"] = None
            models["vectorizer"] = None
            
    except Exception as e:
        print(f"[ERROR] Error loading ML models: {e}")
        models["intent_model"] = None
        models["vectorizer"] = None

    print("SYSTEM READY")
    print("API endpoint: http://127.0.0.1:8000/chat")
    print("Docs: http://127.0.0.1:8000/docs")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request Model
class ChatRequest(BaseModel):
    message: str

# Response Model
class ChatResponse(BaseModel):
    original: str
    cleaned: str
    intent: str
    confidence: float
    route: str
    source: str
    reply: Optional[str] = None

def preprocess_text(text: str) -> str:
    """
    Preprocesses the input text:
    - Lowercase
    - Remove punctuation
    - Remove extra spaces
    - Remove stopwords
    """
    if not isinstance(text, str):
        return ""

    # 1. Convert to lowercase
    text = text.lower()
    
    # 2. Remove punctuation
    translator = str.maketrans('', '', string.punctuation)
    text = text.translate(translator)
    
    # 3. Tokenize (split by space)
    tokens = text.split()
    
    # 4. Remove stopwords
    stopwords = {"is", "the", "and", "a", "an", "to", "i", "it", "this", "my"}
    filtered_tokens = [word for word in tokens if word not in stopwords]
    
    # 5. Join back to string
    cleaned_text = " ".join(filtered_tokens)
    
    return cleaned_text

@app.get("/")
async def root():
    """
    Root endpoint with API information
    """
    return {
        "message": "Intelligent Customer Support System API",
        "version": "2.0.0",
        "endpoints": {
            "chat": "/chat",
            "docs": "/docs",
            "health": "/health"
        }
    }

@app.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {
        "status": "healthy",
        "ml_models_loaded": models.get("intent_model") is not None,
        "rag_system_loaded": False
    }

@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest):
    """
    Main chat endpoint: receives message, classifies intent, routes, executes, and caches.
    """
    original_text = request.message
    
    print(f"\n{'='*60}")
    print(f"NEW REQUEST: {original_text}")
    print(f"{'='*60}")
    
    # 1. Preprocessing
    cleaned_text = preprocess_text(original_text)
    print(f"Cleaned: {cleaned_text}")
    
    intent = "unknown"
    confidence = 0.0
    
    # 2. ML Intent Classification
    if models.get("intent_model") and models.get("vectorizer") and cleaned_text:
        try:
            # Transform text
            text_vec = models["vectorizer"].transform([cleaned_text])
            
            # Predict intent
            intent = models["intent_model"].predict(text_vec)[0]
            confidence = float(models["intent_model"].predict_proba(text_vec).max())
            
            print(f"Intent: {intent} (confidence: {confidence:.2f})")
            
        except Exception as e:
            print(f"[ERROR] Prediction error: {e}")
            intent = "unknown"
            confidence = 0.0

    # 3. Routing Logic
    route = route_query(cleaned_text, intent, confidence)
    source = route
    reply = None

    print(f"Route selected: {route.upper()}")

    # 4. Execution Handler
    try:
        if route == "rule":
            # Execute Rule - Always gives consistent, detailed response
            reply = get_rule_response(cleaned_text)
            source = "rule"
            
            if reply:
                print(f"[OK] Rule matched ({len(reply)} chars)")
                # Cache rule responses for speed on repeat
                set_cached_response(cleaned_text, reply)
            else:
                print("[ERROR] Rule match failed, falling back to LLM")
                route = "llm"  # Fallback
        
        if route == "cache" and reply is None:
            # HIT: Fetch from Redis
            reply = get_cached_response(cleaned_text)
            source = "cache"
            
            if reply:
                print(f"[OK] Cache hit ({len(reply)} chars)")
            else:
                print("[ERROR] Cache miss, falling back to RAG")
                route = "rag"  # Fallback
        
        if route == "rag" and reply is None:
            # RAG Retrieval + Generation
            reply = get_rag_response(original_text)
            
            # RAG Fallback Logic
            if not reply or len(reply) < 5:
                print("[ERROR] RAG failed or returned very short response, switching to LLM")
                reply = generate_llm_answer(original_text)
                source = "llm_rag_fallback"
            else:
                print(f"[OK] RAG succeeded ({len(reply)} chars)")
                source = "rag"
            
            # VALIDATE
            if reply:
                reply = validate_response(reply, confidence)
            
            # Cache validated RAG/LLM responses
            # Cache only if it's a true RAG response (not LLM fallback)
            if source == "rag" and reply and "Sorry" not in reply and "Could you please clarify" not in reply:
                set_cached_response(cleaned_text, reply)
        
        if route == "llm" and reply is None:
            # Direct LLM (General Query)
            reply = generate_llm_answer(original_text)
            source = "llm"
            
            print(f"[OK] LLM response ({len(reply)} chars)")
            
            # VALIDATE
            reply = validate_response(reply, confidence)
            
            # Cache validated LLM responses
            # Cache only if it's a true RAG response (not LLM fallback)
            if source == "rag" and reply and "Sorry" not in reply and "Could you please clarify" not in reply:
                set_cached_response(cleaned_text, reply)
    
    except Exception as e:
        print(f"[ERROR] Execution error: {e}")
        import traceback
        traceback.print_exc()
        reply = "I apologize, but I encountered an error processing your request. Please try again or contact support@example.com"
        source = "error"
    
    # Final fallback if no reply generated
    if not reply:
        reply = "I apologize, but I couldn't generate a response. Please try rephrasing your question or contact support@example.com"
        source = "fallback"
    
    print(f"Final source: {source}")
    print(f"Response length: {len(reply)} chars")
    print(f"{'='*60}\n")
    
    return ChatResponse(
        original=original_text, 
        cleaned=cleaned_text,
        intent=intent,
        confidence=confidence,
        route=route,
        source=source,
        reply=reply
    )
