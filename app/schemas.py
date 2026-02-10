from pydantic import BaseModel
from typing import Optional

class WeatherRequest(BaseModel):
    city: str

class WeatherResponse(BaseModel):
    city: str
    temperature: float
    feels_like: float
    humidity: float
    description: str
    wind_speed: float
    cached: bool = False

class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str] = None