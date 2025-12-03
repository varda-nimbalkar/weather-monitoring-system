# app/cron_jobs/alert_cron.py
from datetime import datetime
from app.crud import get_recent_weather, create_alert

# Example user-specific thresholds for alerting
USER_THRESHOLDS = {
    "high_temp": 40.0,     # Celsius
    "high_humidity": 90.0, # Percentage
}

async def alert_job():
    """
    Check recent weather data and create alerts for threshold breaches.
    This function is called by the AsyncIOScheduler in main.py
    """
    city = "Pune"
    try:
        recent_data = await get_recent_weather(city, limit=10)  # Last 10 records

        for record in recent_data:
            temp = record.get("temperature", 0)
            humidity = record.get("humidity", 0)
            alerts_to_send = []

            if temp > USER_THRESHOLDS["high_temp"]:
                alerts_to_send.append(f"High temperature alert: {temp}°C exceeds {USER_THRESHOLDS['high_temp']}°C")

            if humidity > USER_THRESHOLDS["high_humidity"]:
                alerts_to_send.append(f"High humidity alert: {humidity}% exceeds {USER_THRESHOLDS['high_humidity']}%")

            for alert_msg in alerts_to_send:
                alert_doc = {
                    "user_id": "default_user",  # Extend to real user IDs
                    "weather_id": record.get("_id"),
                    "condition": alert_msg,
                    "threshold": None,
                    "sent_at": datetime.utcnow(),
                }
                await create_alert(alert_doc)
                print(f"[ALERT] {alert_msg} for city {city} at {record.get('fetched_at')}")
    except Exception as e:
        print(f"❌ Alert job failed: {e}")
