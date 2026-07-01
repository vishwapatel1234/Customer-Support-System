import sys
import os
import joblib
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from router import route_query, vectorizer, intent_classifier

def check_router():
    query = "connection timeout"
    print(f"Analyzing query: '{query}'")
    
    # 1. Transform text
    query_vec = vectorizer.transform([query])
    
    # 2. Predict Intent
    intent = intent_classifier.predict(query_vec)[0]
    probs = intent_classifier.predict_proba(query_vec)[0]
    confidence = max(probs)
    
    print(f"Predicted Intent: {intent}")
    print(f"Confidence: {confidence:.4f}")
    
    # 3. Route Result
    routing = route_query(query, intent, confidence)
    print(f"Routing Decision: {routing}")

if __name__ == "__main__":
    check_router()
