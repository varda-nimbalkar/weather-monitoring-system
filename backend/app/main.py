# app/main.py
import multiprocessing
import asyncio
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router as api_router
from app.cron_jobs import (
    weather_fetch_job,
    dashboard_update_job,
    cleanup_job,
    alert_job
)
from apscheduler.schedulers.asyncio import AsyncIOScheduler

app = FastAPI(title="Weather Monitoring API", version="1.0.0")

# Include API routes
app.include_router(api_router)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Scheduler instance
scheduler = AsyncIOScheduler()

@app.get("/")
async def root():
    return {"message": "Hello, Weather Monitoring!"}

@app.on_event("startup")
async def startup_event():
    # Add scheduled jobs
    scheduler.add_job(weather_fetch_job, "interval", minutes=30)   # Every 30min
    scheduler.add_job(dashboard_update_job, "interval", hours=1)   # Hourly
    scheduler.add_job(cleanup_job, "cron", hour=0)                 # Daily at midnight
    scheduler.add_job(alert_job, "interval", minutes=15)           # Every 15min
    scheduler.start()

    # Initial run of weather fetch
    await weather_fetch_job()
    print("🚀 Weather Monitoring System Started - All cron jobs active!")

if __name__ == "__main__":
    multiprocessing.freeze_support()  # Required on Windows for APScheduler
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
