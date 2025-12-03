# app/cron_jobs/cleanup_cron.py
from app.crud import cleanup_old_data

async def cleanup_job():
    """
    Cleanup old weather data from the database.
    This function is called by the AsyncIOScheduler in main.py
    """
    try:
        deleted = await cleanup_old_data()
        print(f"✅ Deleted {deleted} old weather entries")
    except Exception as e:
        print(f"❌ Cleanup job failed: {e}")
