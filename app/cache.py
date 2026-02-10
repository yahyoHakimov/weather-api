import redis
import json 
from app.config import settings
from typing import Optional

class RedisCache:
    def __init__(self):
        self.client = redis.Redis(
            host=settings.redis_host,
            port=settings.redis_port,
            decode_responses=True
        )

    def get(self, key: str) -> Optional[dict]:
        """Get cached data"""
        data = self.client.get(key)
        if data:
            return json.loads(data)
        return None
    
    def set(self, key: str, value: str, expiration: int = None):
        """Cache data with expiration"""
        if expiration is None:
            expiration = settings.cache_expiration

        self.client.setex(key, expiration, json.dumps(value))
    
    def delete(self, key: str):
        """Delete cached data"""
        self.client.delete(key)
    
    def ping(self) -> bool:
        """Check redis connection"""
        try:
            return self.client.ping()
        except: 
            return False
    
cache = RedisCache()