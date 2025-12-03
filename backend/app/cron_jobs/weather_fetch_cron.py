# app/cron_jobs/weather_fetch_cron.py
import asyncio
from app.services.weather_fetch import fetch_weather_data
from app.crud import create_weather_data

async def weather_fetch_job():
    """
    Fetch weather data and store in MongoDB.
    This function is called by the AsyncIOScheduler in main.py
    """
    try:
        data = await fetch_weather_data("Pune")  # Default city
        await create_weather_data(data)
        print(f"✅ Fetched weather data: {data}")
    except Exception as e:
        print(f"❌ Weather fetch failed: {e}")
