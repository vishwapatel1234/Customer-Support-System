import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import rag
from rag import load_rag_resources
from router import route_query

def check_thank_you():
    print("Loading resources...")
    load_rag_resources()
    
    query = "thank you"
    print(f"\nAnalyzing query: '{query}'")
    
    # 1. Check Router (Load models manually)
    import joblib
    try:
        vectorizer = joblib.load('backend/vectorizer.pkl')
        intent_model = joblib.load('backend/intent_model.pkl')
        query_vec_ml = vectorizer.transform([query])
        intent = intent_model.predict(query_vec_ml)[0]
        probs = intent_model.predict_proba(query_vec_ml)[0]
        confidence = max(probs)
        print(f"Router Intent: {intent} (Confidence: {confidence:.2f})")
    except Exception as e:
        print(f"ML Model Load Error: {e}")
    
    # 2. Check RAG
    print("\nChecking RAG distances...")
    query_vec = rag.model.encode([query]).astype('float32')
    distances, indices = rag.index.search(query_vec, k=3)
    
    for i, (dist, idx) in enumerate(zip(distances[0], indices[0])):
        if idx != -1:
            doc = rag.documents[idx]
            print(f"Hit {i+1} (Dist: {dist:.4f}): {doc['content'][:50]}... Source: {doc.get('source', '?')}")

if __name__ == "__main__":
    check_thank_you()
