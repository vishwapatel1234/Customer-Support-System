import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from dotenv import load_dotenv
load_dotenv()

from llm_client import generate_llm_answer

print("Testing LLM Client...")
try:
    response = generate_llm_answer("Write a short apology email.")
    print(f"\nResponse:\n{response}")
except Exception as e:
    print(f"\nCRITICAL ERROR: {e}")
    import traceback
    traceback.print_exc()
