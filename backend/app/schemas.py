from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class WeatherData(BaseModel):
    city: str
    temperature: float
    humidity: float
    pressure: float
    description: str
    fetched_at: Optional[datetime] = None

class DashboardSummary(BaseModel):
    city: str
    avg_temp: float
    max_temp: float
    min_temp: float
    avg_humidity: float
    updated_at: Optional[datetime] = None
