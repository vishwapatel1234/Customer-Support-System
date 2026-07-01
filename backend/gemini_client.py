import os
import time
import requests
import google.generativeai as genai
from google.api_core import exceptions

# Configuration
GEMINI_MODEL = "gemini-1.5-flash" 
OPENROUTER_MODEL = "google/gemini-flash-1.5" # Fallback model on OpenRouter

def get_gemini_key():
    return os.getenv("GEMINI_API_KEY_1")

def get_openrouter_keys():
    keys = []
    for i in range(1, 4):
        key = os.getenv(f"OPENROUTER_API_KEY_{i}")
        if key:
            keys.append(key)
    return keys

def generate_with_openrouter(prompt: str, keys: list) -> str:
    """
    Fallback: Generates content using OpenRouter API.
    """
    url = "https://openrouter.ai/api/v1/chat/completions"
    
    for key in keys:
        headers = {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        }
        data = {
            "model": OPENROUTER_MODEL,
            "messages": [{"role": "user", "content": prompt}]
        }
        
        try:
            print(f"Trying OpenRouter with key ...{key[-4:]}")
            response = requests.post(url, headers=headers, json=data, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                return result['choices'][0]['message']['content'].strip()
            else:
                print(f"OpenRouter Error ({response.status_code}): {response.text}")
                continue # Try next key
                
        except Exception as e:
            print(f"OpenRouter Connection Error: {e}")
            continue

    return "Error: Failed to generate response from both Gemini and OpenRouter."

def generate_with_gemini(prompt: str) -> str:
    """
    Primary: Gemini API.
    Secondary: OpenRouter API (Fallback).
    """
    # 1. Try Gemini
    gemini_key = get_gemini_key()
    if gemini_key:
        try:
            print("Trying Gemini API...")
            genai.configure(api_key=gemini_key)
            model = genai.GenerativeModel(GEMINI_MODEL)
            response = model.generate_content(prompt)
            
            if response and response.text:
                return response.text.strip()
        except Exception as e:
            print(f"Gemini API Failed: {e}. Switching to Fallback.")
    
    # 2. Fallback to OpenRouter
    print("Switching to OpenRouter Fallback...")
    openrouter_keys = get_openrouter_keys()
    if openrouter_keys:
        return generate_with_openrouter(prompt, openrouter_keys)
    
    return "Error: No valid API keys found for Gemini or OpenRouter."
