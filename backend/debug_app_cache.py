import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from cache import set_cached_response, get_cached_response
import time

print("--- TESTING APP CACHE LOGIC ---")

key = "test_query_app_logic"
val = f"response_{int(time.time())}"

print(f"1. Setting '{key}'...")
try:
    set_cached_response(key, val)
    print("   Set function returned without error.")
except Exception as e:
    print(f"   ❌ Set function CRASHED: {e}")

print(f"2. Getting '{key}'...")
try:
    retrieved = get_cached_response(key)
    print(f"   Retrieved: {retrieved}")
    
    if retrieved == val:
        print("✅ SUCCESS: Value matches.")
    elif retrieved is None:
        print("❌ FAILURE: Retrieved None (Silent Failure triggered?)")
    else:
        print(f"❌ FAILURE: Mismatch. Got {retrieved}")
except Exception as e:
    print(f"   ❌ Get function CRASHED: {e}")

print("--- TEST COMPLETE ---")
