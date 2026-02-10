import httpx
from app.config import settings
from typing import Optional

class WeatherClient:
    def __init__(self):
        self.api_key = settings.weather_api_key
        self.base_url = settings.weather_api_url
    
    async def get_weather(self, city: str) -> Optional[dict]:
        """Fetch weather from Visual Crossing API"""
        url = f"{self.base_url}/{city}"

        params = {
            "key": self.api_key,
            "unitGroup": "metric",
            "include": "current"
        }
    
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(url, params=params, timeout=10.0)
                response.raise_for_status()

                return response.json()
            except httpx.HTTPError as e:
                print(f"Weather API error: {e}")
                return None
            
    def parse_weather_data(self, raw_data: dict, city: str) -> dict:
        """Parse API response to simplified format"""
        if not raw_data or "currentConditions" not in raw_data:
            return None
        
        current = raw_data["currentConditions"]

        return {
            "city": city,
            "temperature": current.get("temp"),
            "feels_like": current.get("feelslike"),
            "humidity": current.get("humidity"),
            "description": current.get("conditions"),
            "wind_speed": current.get("windspeed"),
            "cached": False
        }
    
weather_client = WeatherClient()
        