import redis
import os

# Connect to Redis
# We initialize the client but don't ping immediately to allow lazy connection.
# This ensures that if Redis starts LATER, the app allows it.
redis_client = redis.Redis(
    host='localhost', 
    port=6379, 
    db=0, 
    decode_responses=True,
    socket_connect_timeout=1 # Fast fail if down
)

def get_cached_response(text: str):
    """
    Retrieve response from Redis using the text as key.
    Returns None if Redis is down or key not found.
    """
    try:
        # This will attempt to connect if not connected
        return redis_client.get(text)
    except (redis.ConnectionError, redis.TimeoutError, redis.RedisError) as e:
        print(f"[ERROR] Redis Error in GET: {e}")
        return None

def set_cached_response(text: str, response: str):
    """
    Save response to Redis with 1 hour TTL.
    """
    if response:
        try:
            # TTL: 1 hour = 3600 seconds
            redis_client.setex(text, 3600, response)
        except (redis.ConnectionError, redis.TimeoutError, redis.RedisError) as e:
            print(f"[ERROR] Redis Error in SET: {e}")
            pass # Fail silently (but log it now)
