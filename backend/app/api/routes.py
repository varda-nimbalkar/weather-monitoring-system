# app/api/routes.py
from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import JSONResponse
from typing import Optional
from datetime import datetime, timedelta
from pymongo import DESCENDING

# Absolute imports
from app.database import db
from app.crud import (
    get_recent_weather, get_dashboard_summary, cleanup_old_data, 
    create_weather_data, compute_dashboard_summary, update_dashboard_summary
)
from app.services.weather_fetch import fetch_weather_data
from app.schemas import WeatherData, DashboardSummary

# Define router
router = APIRouter(prefix="/api", tags=["weather"])

# --- Endpoints ---

@router.get("/weather/recent")
async def get_recent_weather_endpoint(
    city: str = Query("Pune", description="City name"),
    limit: int = Query(48, ge=1, le=1000, description="Number of recent records")
):
    data = await get_recent_weather(city, limit)
    return JSONResponse(content={"city": city, "data": data})

@router.get("/weather/current")
async def get_current_weather(city: str = "Pune"):
    try:
        weather = await fetch_weather_data(city)
        await create_weather_data(weather)
        return JSONResponse(content={"status": "success", "data": weather})
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"API fetch failed: {str(e)}")

@router.get("/dashboard")
async def get_dashboard_summary_endpoint(city: str = "Pune"):
    summary = await get_dashboard_summary(city)
    if not summary:
        return JSONResponse(content={"message": "No summary available yet"})
    return JSONResponse(content=summary)

@router.post("/dashboard/refresh")
async def refresh_dashboard_summary(city: str = "Pune"):
    summary = await compute_dashboard_summary(city)
    if summary:
        await update_dashboard_summary(summary)
        return JSONResponse(content={"status": "updated", "summary": summary})
    return JSONResponse(content={"status": "no data for summary"})

@router.delete("/weather/cleanup")
async def manual_cleanup(days: int = Query(2, ge=1)):
    deleted = await cleanup_old_data(days)
    return JSONResponse(content={
        "status": "success", 
        "deleted_count": deleted,
        "cutoff_days": days
    })

@router.get("/weather/trends")
async def get_weather_trends(
    city: str = "Pune",
    hours: int = Query(24, ge=1, le=168)  # Up to 7 days
):
    cutoff = datetime.utcnow() - timedelta(hours=hours)
    pipeline = [
        {"$match": {"city": city, "fetched_at": {"$gte": cutoff}}},
        {
            "$group": {
                "_id": {
                    "hour": {"$hour": "$fetched_at"},
                    "day": {"$dayOfYear": "$fetched_at"}
                },
                "avg_temp": {"$avg": "$temperature"},
                "avg_humidity": {"$avg": "$humidity"},
                "count": {"$sum": 1}
            }
        },
        {"$sort": {"_id.day": 1, "_id.hour": 1}}
    ]
    
    cursor = db.weather_data.aggregate(pipeline)
    trends = await cursor.to_list(length=None)
    return JSONResponse(content={"trends": trends})

@router.get("/alerts")
async def get_recent_alerts(limit: int = Query(50, ge=1, le=1000)):
    cursor = db.alerts.find().sort("sent_at", DESCENDING).limit(limit)
    alerts = []
    async for alert in cursor:
        alerts.append(alert)
    return JSONResponse(content={"alerts": alerts})

@router.get("/stats")
async def get_system_stats():
    weather_count = await db.weather_data.count_documents({})
    summary_count = await db.dashboard_summary.count_documents({})
    alert_count = await db.alerts.count_documents({})
    
    return JSONResponse(content={
        "total_weather_records": weather_count,
        "dashboard_summaries": summary_count,
        "total_alerts": alert_count,
        "last_updated": datetime.utcnow().isoformat()
    })

@router.get("/health")
async def health_check():
    return JSONResponse(content={
        "status": "healthy",
        "database": "mongodb",
        "timestamp": datetime.utcnow().isoformat()
    })
