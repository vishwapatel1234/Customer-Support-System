import os
import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

# Fixed paths - relative to backend directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(BASE_DIR)
DOCS_DIR = os.path.join(BASE_DIR, "docs")
INDEX_DIR = os.path.join(PROJECT_ROOT, "faiss_index")
INDEX_FILE = os.path.join(INDEX_DIR, "faiss_index.bin")
META_FILE = os.path.join(INDEX_DIR, "index_meta.pkl")

# Configuration
CHUNK_SIZE = 500  # Increased for better context
OVERLAP = 100  # Increased overlap for better continuity

def load_documents():
    """
    Load all .txt files from docs directory and split into chunks
    """
    documents = []
    
    if not os.path.exists(DOCS_DIR):
        print(f"ERROR: Docs directory not found at {DOCS_DIR}")
        print("Please create the docs/ folder and add your .txt files")
        return []

    # Load ALL .txt files
    txt_files = [f for f in os.listdir(DOCS_DIR) if f.endswith(".txt")]
    
    if not txt_files:
        print(f"WARNING: No .txt files found in {DOCS_DIR}")
        return []
    
    print(f"Found {len(txt_files)} text files: {txt_files}")

    for filename in txt_files:
        filepath = os.path.join(DOCS_DIR, filename)
        print(f"Loading: {filename}")
        
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                text = f.read()
            
            print(f"  File size: {len(text)} characters")
            
            print(f"  File size: {len(text)} characters")
            
            print(f"  File size: {len(text)} characters")
            
            # SMART TOPIC CHUNKING
            # Group text by Major Headers (UPPERCASE LINES) to keep context together.
            
            lines = text.split('\n')
            current_chunk = []
            chunk_count = 0
            
            for line in lines:
                is_header = line.strip().isupper() and len(line.strip()) > 5
                
                # If we hit a new major header and we have accumulated content, save the previous chunk
                if is_header and current_chunk:
                    # Join previous lines
                    full_chunk_text = "\n".join(current_chunk).strip()
                    if len(full_chunk_text) > 20: # Filter noise
                         documents.append({
                            "source": filename,
                            "content": full_chunk_text,
                            "chunk_id": chunk_count
                        })
                         chunk_count += 1
                    current_chunk = [] # Reset for new topic
                
                current_chunk.append(line)
            
            # Don't forget the last chunk
            if current_chunk:
                full_chunk_text = "\n".join(current_chunk).strip()
                if len(full_chunk_text) > 20:
                     documents.append({
                        "source": filename,
                        "content": full_chunk_text,
                        "chunk_id": chunk_count
                    })
                     chunk_count += 1
            
            print(f"  Created {chunk_count} topic-based chunks")
            
        except Exception as e:
            print(f"ERROR loading {filename}: {e}")
            continue
    
    return documents

def build_index():
    """
    Build FAISS index from documents
    """
    print("=" * 60)
    print("STARTING INDEXING PROCESS")
    print("=" * 60)
    
    # 1. Load Documents
    print("\n1. Loading documents...")
    documents = load_documents()
    
    if not documents:
        print("ERROR: No documents to index. Exiting.")
        return
    
    total_chunks = len(documents)
    print(f"\n✓ Successfully loaded {total_chunks} chunks from {len(set(d['source'] for d in documents))} files")
    
    # Show breakdown by file
    from collections import Counter
    file_counts = Counter(d['source'] for d in documents)
    print("\nChunks per file:")
    for filename, count in sorted(file_counts.items()):
        print(f"  - {filename}: {count} chunks")
    
    # 2. Generate Embeddings
    print("\n2. Loading embedding model...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    print("✓ Model loaded")
    
    print("\n3. Generating embeddings...")
    print("   This may take a moment...")
    embeddings = model.encode([d['content'] for d in documents], show_progress_bar=True)
    print(f"✓ Generated {embeddings.shape[0]} embeddings of dimension {embeddings.shape[1]}")
    
    # 3. Create FAISS Index
    print("\n4. Building FAISS index...")
    dimension = embeddings.shape[1]
    
    # Using IndexFlatL2 for exact search (best for small-medium datasets)
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings.astype('float32'))
    print(f"✓ FAISS index built with {index.ntotal} vectors")
    
    # 4. Save Index and Metadata
    print("\n5. Saving to disk...")
    
    # Create directory if it doesn't exist
    if not os.path.exists(INDEX_DIR):
        os.makedirs(INDEX_DIR)
        print(f"✓ Created directory: {INDEX_DIR}")
    
    # Save FAISS index
    faiss.write_index(index, INDEX_FILE)
    print(f"✓ Saved FAISS index to: {INDEX_FILE}")
    print(f"  File size: {os.path.getsize(INDEX_FILE) / 1024:.2f} KB")
    
    # Save metadata
    with open(META_FILE, "wb") as f:
        pickle.dump(documents, f)
    print(f"✓ Saved metadata to: {META_FILE}")
    print(f"  File size: {os.path.getsize(META_FILE) / 1024:.2f} KB")
    
    # 5. Verification
    print("\n6. Verifying index...")
    loaded_index = faiss.read_index(INDEX_FILE)
    print(f"✓ Verification successful - Index contains {loaded_index.ntotal} vectors")
    
    print("\n" + "=" * 60)
    print("INDEXING COMPLETE!")
    print("=" * 60)
    print(f"\nSummary:")
    print(f"  Total documents indexed: {total_chunks}")
    print(f"  Index file: {INDEX_FILE}")
    print(f"  Metadata file: {META_FILE}")
    print(f"\nYou can now start the server with: python backend/main.py")

if __name__ == "__main__":
    build_index()
