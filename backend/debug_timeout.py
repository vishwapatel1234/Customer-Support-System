import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import rag
from rag import load_rag_resources

def check_timeout():
    print("Loading resources...")
    load_rag_resources()
    
    query = "connection timeout"
    print(f"\nAnalyzing query: '{query}'")
    
    # Check RAG
    print("Checking RAG distances...")
    query_vec = rag.model.encode([query]).astype('float32')
    distances, indices = rag.index.search(query_vec, k=3)
    
    print(f"Distances: {distances[0]}")
    
    found = False
    for i, (dist, idx) in enumerate(zip(distances[0], indices[0])):
        if idx != -1:
            doc = rag.documents[idx]
            print(f"Hit {i+1} (Dist: {dist:.4f}): {doc['content'][:50]}...")
            if dist < 1.7:
                found = True
                
    if found:
        print("\n✅ RAG Match SUCCESS (Distance < 1.7)")
    else:
        print("\n❌ RAG Match FAILED (All Distances > 1.7)")
        
if __name__ == "__main__":
    check_timeout()
