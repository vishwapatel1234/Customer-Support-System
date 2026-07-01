import sys
print("Start check...", flush=True)

print("Importing os...", flush=True)
import os
print("Importing sys...", flush=True)
import sys

print("Importing fastapi...", flush=True)
import fastapi
print("Importing uvicorn...", flush=True)
import uvicorn

try:
    print("Importing rag...", flush=True)
    import rag
    print("Importing rag SUCCESS", flush=True)
except Exception as e:
    print(f"Importing rag FAILED: {e}", flush=True)

try:
    print("Importing sentence_transformers...", flush=True)
    from sentence_transformers import SentenceTransformer
    print("Importing sentence_transformers SUCCESS", flush=True)
except Exception as e:
    print(f"Importing sentence_transformers FAILED: {e}", flush=True)

print("Done check.", flush=True)
