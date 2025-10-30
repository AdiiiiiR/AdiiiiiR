import redis
from app.config import settings

redis_client = None

def get_redis_client():
    global redis_client
    if redis_client is None:
        redis_client = redis.Redis.from_url(settings.redis_url, decode_responses=True)
    return redis_client

def add_to_blacklist(token: str, expiration_time: int):
    if expiration_time > 0:
        client = get_redis_client()
        client.setex(f"blacklist:{token}", expiration_time, "true")

def is_blacklisted(token: str) -> bool:
    client = get_redis_client()
    return client.get(f"blacklist:{token}") is not None
