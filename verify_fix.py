import requests
import json

URL = "http://localhost:8000/chat"

def check_query(query):
    print(f"Testing Query: '{query}'")
    try:
        response = requests.post(URL, json={"message": query})
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Status: 200 OK")
            print(f"🔹 Source: {data.get('source')}")
            print(f"🔹 Reply: {data.get('reply')}")
            
            # Verification Logic
            source = data.get('source', '').lower()
            reply = data.get('reply', '').lower()
            
            if 'rag' in source:
                 print("\n🎉 SUCCESS: RAG is working correctly! (Source is RAG)")
                 return True
            elif 'llm' in source:
                 print("\n⚠️ WARNING: Still falling back to LLM.")
                 return False
            else:
                 print("\n❓ INDETERMINATE: Check reply content manually.")
                 return False
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
            return False
    except Exception as e:
        print(f"❌ Connection Error: {e}")
        return False

if __name__ == "__main__":
    check_query("page stuck loading")
