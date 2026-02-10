from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from app import schemas, cache, weather
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

app = FastAPI(
    title="Weather API Wrapper",
    description="Weather service with Redis caching",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def serve_frontend():
    return FileResponse('frontend/index.html')

if os.path.exists('frontend'):
    app.mount("/static", StaticFiles(directory="frontend"), name="static")

@app.get("/weather", response_model=schemas.WeatherResponse)
async def get_weather(city: str = Query(..., min_length=2, max_length=100)):
    """Get weather for a city (with caching)"""
    
    # Normalize city name (lowercase, remove extra spaces)
    city_key = city.lower().strip().replace(" ", "_")
    
    # 1. Check cache first
    cached_data = cache.cache.get(city_key)
    if cached_data:
        cached_data["cached"] = True
        return schemas.WeatherResponse(**cached_data)
    
    # 2. Fetch from Weather API
    raw_weather = await weather.weather_client.get_weather(city)
    
    if not raw_weather:
        raise HTTPException(
            status_code=404,
            detail=f"Weather data not found for city: {city}"
        )
    
    # 3. Parse data
    weather_data = weather.weather_client.parse_weather_data(raw_weather, city)
    
    if not weather_data:
        raise HTTPException(
            status_code=500,
            detail="Failed to parse weather data"
        )
    
    # 4. Cache the result
    cache.cache.set(city_key, weather_data)
    
    return schemas.WeatherResponse(**weather_data)

@app.delete("/cache/{city}")
def clear_city_cache(city: str):
    """Clear cache for specific city"""
    city_key = city.lower().strip().replace(" ", "_")
    cache.cache.delete(city_key)
    return {"message": f"Cache cleared for {city}"}

@app.get("/health")
def health_check():
    """Check service health"""
    redis_status = cache.cache.ping()
    
    return {
        "status": "healthy" if redis_status else "degraded",
        "redis": "connected" if redis_status else "disconnected"
    }

@app.get("/cache/stats")
def cache_stats():
    """Get cache statistics"""
    try:
        info = cache.cache.client.info()
        return {
            "connected_clients": info.get("connected_clients"),
            "used_memory_human": info.get("used_memory_human"),
            "total_keys": cache.cache.client.dbsize()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))