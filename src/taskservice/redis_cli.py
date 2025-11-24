from functools import lru_cache

from redis.asyncio import Redis

@lru_cache
def get_redis_cli():
    return Redis(host="127.0.0.1", port=6379, db=0, decode_responses=True)


