import os
import requests

# Configuration
OPENROUTER_MODEL = "openai/gpt-4o-mini"
SYSTEM_PROMPT = """You are a professional customer support assistant.

Formatting Rules (VERY IMPORTANT):

1. Always structure answers using headings and bullet points.
2. NEVER write long paragraphs.
3. Use this format exactly:

Title (short)

Causes:
- cause 1
- cause 2
- cause 3

Solutions:
- solution 1
- solution 2
- solution 3

4. Each point must be on its own line.
5. Keep sentences short and simple.
6. Do NOT merge causes and solutions.
7. Do NOT use numbered lists (1,2,3). Use dash "-" bullets.
8. If information is missing, say: "I don't know."

Tone:
- Clear
- Professional
- Simple English
- Easy for non-technical users

Never hallucinate.
You may use general knowledge to answer general questions (like greetings, drafting emails, or general advice)."""

def get_openrouter_keys():
    keys = []
    for i in range(1, 4):
        key = os.getenv(f"OPENROUTER_API_KEY_{i}")
        if key:
            keys.append(key)
    return keys

def generate_llm_answer(user_query: str) -> str:
    """
    Generates an answer using OpenRouter (GPT-4o-mini) for general queries.
    """
    keys = get_openrouter_keys()
    if not keys:
        return (
            "I’m running in offline mode right now, so I can’t reach the external "
            "LLM service.\n\n"
            "Causes:\n"
            "- No OpenRouter API keys are configured.\n"
            "- The project is running without external model access.\n\n"
            "Solutions:\n"
            "- Ask about billing, password reset, pricing, or technical support topics.\n"
            "- Add OpenRouter API keys to `.env` if you want live general-purpose replies."
        )

    url = "https://openrouter.ai/api/v1/chat/completions"
    
    for key in keys:
        headers = {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        }
        data = {
            "model": OPENROUTER_MODEL,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_query}
            ],
            "temperature": 0.2,
            "max_tokens": 512
        }
        
        try:
            print(f"LLM: Trying OpenRouter with key ...{key[-4:]}")
            response = requests.post(url, headers=headers, json=data, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                content = result['choices'][0]['message']['content'].strip()
                return content
            else:
                print(f"LLM Error ({response.status_code}): {response.text}")
                continue 
                
        except Exception as e:
            print(f"LLM Connection Error: {e}")
            continue

    return (
        "I’m unable to answer that through the external LLM right now.\n\n"
        "Causes:\n"
        "- The configured API keys failed or timed out.\n"
        "- The remote LLM service is currently unavailable.\n\n"
        "Solutions:\n"
        "- Try again in a moment.\n"
        "- Rephrase your question into a support topic like billing or technical help."
    )
