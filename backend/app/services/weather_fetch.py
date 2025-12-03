import httpx
from app.config import settings  # ✅ FIXED: Import settings here

async def fetch_weather_data(city: str = None) -> dict:
    if not city:
        city = settings.CITY  # ✅ Now accessible
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": settings.OPENWEATHER_API_KEY,  # ✅ Now accessible
        "units": "metric"
    }
    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        return {
            "city": city,
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "pressure": data["main"]["pressure"],
            "description": data["weather"][0]["description"],
            "fetched_at": data["dt"]
        }
