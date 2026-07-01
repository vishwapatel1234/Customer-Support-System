import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import rag
from rag import load_rag_resources, model

def diagnose():
    print("="*60)
    print("DIAGNOSING RAG FOR 'page stuck loading'")
    print("="*60)
    
    # 1. Load Resources
    print("Loading resources...")
    success = load_rag_resources()
    if not success:
        print("FATAL: Failed to load RAG resources")
        return

    # 2. Check Index Size
    print(f"Index size: {rag.index.ntotal}")
    print(f"Documents: {len(rag.documents)}")

    # 3. Perform Manual Search
    query = "page stuck loading"
    print(f"\nEncoding query: '{query}'")
    query_vec = rag.model.encode([query]).astype('float32')
    
    distances, indices = rag.index.search(query_vec, k=5)
    
    print("\nRESULTS:")
    print(f"Distances: {distances[0]}")
    print(f"Indices: {indices[0]}")
    
    found_match = False
    for i, (dist, idx) in enumerate(zip(distances[0], indices[0])):
        if idx != -1 and idx < len(rag.documents):
            doc_source = rag.documents[idx].get('source', 'unknown')
            doc_content = rag.documents[idx].get('content', '')[:100] + "..."
            
            print(f"\nHit {i+1}:")
            print(f"  Distance: {dist:.4f}")
            print(f"  Threshold: 1.7")
            print(f"  Result: {'PASS' if dist < 1.7 else 'FAIL'}")
            print(f"  Source: {doc_source}")
            print(f"  Content: {doc_content}")
            
            if dist < 1.7:
                found_match = True

    print("\nCONCLUSION:")
    if found_match:
        print("✅ RAG should succceed (Match found < 1.7)")
    else:
        print("❌ RAG will fail (No matches < 1.7)")
        print("RECOMMENDATION: Increase threshold or add more keywords.")

if __name__ == "__main__":
    diagnose()
