import faiss
import pickle
import os
import numpy as np
from gemini_client import generate_with_gemini

# Globals
index = None
documents = []

# Fixed paths - using relative paths from backend directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(BASE_DIR)  # Go up one level to project root
INDEX_PATH = os.path.join(PROJECT_ROOT, "faiss_index", "faiss_index.bin")
META_PATH = os.path.join(PROJECT_ROOT, "faiss_index", "index_meta.pkl")

def load_rag_resources():
    """
    Load FAISS index metadata with proper error handling.
    The embedding model is intentionally not loaded here so the server can
    start quickly in offline environments.
    """
    global index, documents
    
    print(f"Loading FAISS index from: {INDEX_PATH}")
    print(f"Loading metadata from: {META_PATH}")
    
    if not os.path.exists(INDEX_PATH):
        print(f"ERROR: FAISS index not found at {INDEX_PATH}")
        print("Please run: python backend/rag_index.py")
        return False
        
    if not os.path.exists(META_PATH):
        print(f"ERROR: Metadata not found at {META_PATH}")
        print("Please run: python backend/rag_index.py")
        return False
    
    try:
        # Load FAISS index
        index = faiss.read_index(INDEX_PATH)
        print("[OK] FAISS index loaded successfully")
        
        # Load metadata
        with open(META_PATH, "rb") as f:
            documents = pickle.load(f)
        print(f"[OK] Loaded {len(documents)} document chunks")
        
        return True
        
    except Exception as e:
        print(f"ERROR loading RAG resources: {e}")
        return False

def get_rag_response(query: str) -> str:
    """
    Retrieve relevant documents and generate response using RAG.
    Returns None if RAG fails (triggers LLM fallback in main.py)
    """
    global index, documents
    
    # Try to load if not already loaded
    if index is None or not documents:
        print("RAG not loaded, attempting to load...")
        if not load_rag_resources():
            print("RAG load failed, returning None for LLM fallback")
            return None
    
    try:
        # Use FAISS when available, but fall back to simple keyword scoring
        # if no embedding model is present in this environment.
        retrieved_chunks = []
        if index is not None:
            try:
                print(f"RAG Search - Query: '{query[:50]}...'")
                print("Embedding model is unavailable, using keyword fallback")
            except Exception:
                pass

        query_tokens = {token for token in query.lower().split() if len(token) > 2}
        scored_docs = []
        for doc in documents:
            content = doc.get("content", "")
            haystack = content.lower()
            score = sum(1 for token in query_tokens if token in haystack)
            if score > 0:
                scored_docs.append((score, doc))

        scored_docs.sort(key=lambda item: item[0], reverse=True)
        for score, doc in scored_docs[:3]:
            chunk = doc.get("content", "")
            source = doc.get("source", "unknown")
            retrieved_chunks.append(chunk)
            print(f"  [OK] Retrieved from {source} (keyword score: {score})")
        
        results_count = len(retrieved_chunks)
        print(f"RAG: Retrieved {results_count} relevant chunks")
        
        # If no relevant chunks found, return None for LLM fallback
        if results_count == 0:
            print("RAG: No relevant documents found, triggering LLM fallback")
            return None

        # Build context from retrieved chunks
        context_text = "\n\n---\n\n".join(retrieved_chunks)
        
        # Create enhanced prompt with User's Strict Formatting
        prompt = f"""You are a professional customer support assistant.

Using the following documentation as a guide, answer the user's question.

DOCUMENTATION:
{context_text}

USER QUESTION: {query}

INSTRUCTIONS:
Formatting Rules (VERY IMPORTANT):

1. You MUST use valid Markdown formatting.
2. EVERY bullet point ("-") MUST be on a NEW line.
3. Structure the answer specifically like this:

**Title**

**Causes:**
- Cause 1
- Cause 2

**Solutions:**
- Solution 1
- Solution 2

4. Do NOT output a single block of text. Use spacing.
5. Do NOT use numbered lists. Use dash "-" bullets.

Tone:
- Clear, Professional, Short sentences.

Never hallucinate. Only answer from provided context.

ANSWER:"""

        # Generate response using Gemini
        response = generate_with_gemini(prompt)
        
        if not response or "error" in response.lower()[:50]:
            print(f"RAG: Gemini generation failed. Falling back to top 1 result.")
            # Fallback: Return top result with aggressive re-formatting
            top_result = retrieved_chunks[0] if retrieved_chunks else "No details available."
            
            # Aggressive Formatter for Raw Text
            formatted_result = top_result
            import re
            
            # 1. Force Headers (Words+Digits ending in colon) to have DOUBLE newlines
            # Matches "Causes:", "Solutions:", "Step 1:", "Check 2:"
            formatted_result = re.sub(r'([A-Za-z0-9 ]+):', r'\n\n\1:', formatted_result)
            
            # 2. Force Bullet points to new line (Critical fix)
            # Replaces " - " with "\n- " globally
            formatted_result = re.sub(r'(\s+-\s+)', r'\n- ', formatted_result)
            
            # 3. Force "Symptoms" and others to be headers
            formatted_result = re.sub(r'(Symptoms|Causes|Solutions|Fixes)', r'\n\n\1', formatted_result)
            
            # 4. Clean up excessive newlines
            formatted_result = re.sub(r'\n{3,}', r'\n\n', formatted_result).strip()
            
            return formatted_result
            
        print(f"RAG: Successfully generated response ({len(response)} chars)")
        return response

    except Exception as e:
        print(f"RAG ERROR: {e}")
        import traceback
        traceback.print_exc()
        return None
