from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings
# MongoDB client connection
client = AsyncIOMotorClient(settings.MONGODB_URL)
db = client.weather_monitoring  # Database name

# Collections
weather_data = db.weather_data
dashboard_summary = db.dashboard_summary
alerts = db.alerts
