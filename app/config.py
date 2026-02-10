import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    weather_api_key: str = os.getenv("WEATHER_API_KEY")
    weather_api_url: str = os.getenv("WEATHER_API_URL")
    redis_host: str = os.getenv("REDIS_HOST", "localhost")
    redis_port: int = int(os.getenv("REDIS_PORT", 6379))
    cache_expiration: int = int(os.getenv("CACHE_EXPIRATION", 43200))

settings = Settings()