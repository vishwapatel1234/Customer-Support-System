import sys
import os
import redis
import time

print("--- STARTING CACHE DIAGNOSTIC ---")

# 1. Test Connection
try:
    print("Attempting to connect to Redis at localhost:6379...")
    client = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True, socket_connect_timeout=3)
    ping = client.ping()
    print(f"✅ Redis Ping Successful: {ping}")
except Exception as e:
    print(f"❌ Redis Connection Failed: {e}")
    sys.exit(1)

# 2. Test Set/Get
test_key = "test_cache_key"
test_val = f"test_value_{int(time.time())}"

try:
    print(f"Setting key '{test_key}' to '{test_val}'...")
    client.setex(test_key, 60, test_val)
    print("✅ Set successful.")
    
    print(f"Getting key '{test_key}'...")
    retrieved = client.get(test_key)
    print(f"Retrieved: {retrieved}")
    
    if retrieved == test_val:
        print("✅ Cache verified! Read/Write works.")
    else:
        print(f"❌ Value Mismatch! Expected {test_val}, got {retrieved}")

except Exception as e:
    print(f"❌ Cache Operation Failed: {e}")

print("--- DIAGNOSTIC COMPLETE ---")
