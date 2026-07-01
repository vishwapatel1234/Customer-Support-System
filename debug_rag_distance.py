import sys
import os
import faiss
import pickle
from sentence_transformers import SentenceTransformer
import numpy as np

# Setup paths - Force backend into path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.join(BASE_DIR, "backend")
sys.path.append(BACKEND_DIR)

# Paths to index
INDEX_PATH = os.path.join(BASE_DIR, "faiss_index", "faiss_index.bin")
META_PATH = os.path.join(BASE_DIR, "faiss_index", "index_meta.pkl")

def debug_rag(query):
    # Buffer stdout to ensure printing
    print(f"DEBUGGING RAG FOR: '{query}'", flush=True)
    
    if not os.path.exists(INDEX_PATH):
        print("ERROR: Index not found.", flush=True)
        return

    # Load resources
    print(f"Loading index from {INDEX_PATH}...", flush=True)
    try:
        index = faiss.read_index(INDEX_PATH)
        with open(META_PATH, "rb") as f:
            documents = pickle.load(f)
        
        print("Loading SentenceTransformer...", flush=True)
        model = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Vector search
        query_vec = model.encode([query]).astype('float32')
        distances, indices = index.search(query_vec, k=5)
        
        print("\nRESULTS:", flush=True)
        for i, (dist, idx) in enumerate(zip(distances[0], indices[0])):
            if idx != -1:
                # Calculate L2 to Cosine if possible, but just show L2
                doc = documents[idx]
                print(f"Rank {i+1}:", flush=True)
                print(f"  Distance: {dist:.6f}", flush=True)
                print(f"  Source: {doc.get('source', 'unknown')}", flush=True)
                print(f"  Content snippet: {doc['content'][:50].replace(chr(10), ' ')}...", flush=True)
                
                if dist < 1.7:
                    print("  [PASS] < 1.7", flush=True)
                else:
                    print("  [FAIL] >= 1.7", flush=True)
                print("-" * 30, flush=True)
                
    except Exception as e:
        print(f"CRASH: {e}", flush=True)

if __name__ == "__main__":
    debug_rag("page stuck loading")
