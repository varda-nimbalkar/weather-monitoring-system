from datetime import datetime, timedelta
from .database import db
from bson import ObjectId

async def create_weather_data(data: dict):
    """Create new weather data record"""
    data["fetched_at"] = datetime.utcfromtimestamp(data.get("fetched_at", datetime.utcnow().timestamp()))
    result = await db.weather_data.insert_one(data)
    return str(result.inserted_id)

async def get_recent_weather(city: str, limit: int = 48):
    """Get recent weather data for city"""
    cursor = db.weather_data.find({"city": city}).sort("fetched_at", -1).limit(limit)
    results = []
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        results.append(doc)
    return results

async def get_dashboard_summary(city: str):
    """Get latest dashboard summary for city"""
    summary = await db.dashboard_summary.find_one({"city": city})
    if summary:
        summary["_id"] = str(summary["_id"])
    return summary

async def compute_dashboard_summary(city: str):
    """Compute dashboard summary from last 24h weather data"""
    cutoff = datetime.utcnow() - timedelta(hours=24)
    pipeline = [
        {"$match": {"city": city, "fetched_at": {"$gte": cutoff}}},
        {
            "$group": {
                "_id": "$city",
                "avg_temp": {"$avg": "$temperature"},
                "max_temp": {"$max": "$temperature"},
                "min_temp": {"$min": "$temperature"},
                "avg_humidity": {"$avg": "$humidity"}
            }
        }
    ]
    result = await db.weather_data.aggregate(pipeline).to_list(length=1)
    if result:
        summary = result[0]
        summary["city"] = city
        summary["updated_at"] = datetime.utcnow()
        del summary["_id"]  # Remove MongoDB _id from group
        return summary
    return None

async def update_dashboard_summary(summary: dict):
    """Update or insert dashboard summary"""
    await db.dashboard_summary.replace_one(
        {"city": summary["city"]},
        summary,
        upsert=True
    )

async def cleanup_old_data(days: int = 2):
    """Delete weather data older than X days"""
    cutoff = datetime.utcnow() - timedelta(days=days)
    result = await db.weather_data.delete_many({"fetched_at": {"$lt": cutoff}})
    return result.deleted_count

async def create_alert(alert_data: dict):
    """Create new alert record"""
    alert_data["sent_at"] = alert_data.get("sent_at", datetime.utcnow())
    result = await db.alerts.insert_one(alert_data)
    return str(result.inserted_id)

async def get_recent_alerts(limit: int = 50):
    """Get recent alerts"""
    cursor = db.alerts.find().sort("sent_at", -1).limit(limit)
    alerts = []
    async for alert in cursor:
        alert["_id"] = str(alert["_id"])
        alerts.append(alert)
    return alerts

async def get_system_stats():
    """Get collection statistics"""
    stats = {
        "total_weather_records": await db.weather_data.count_documents({}),
        "dashboard_summaries": await db.dashboard_summary.count_documents({}),
        "total_alerts": await db.alerts.count_documents({})
    }
    return stats
