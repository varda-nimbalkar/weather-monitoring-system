# app/cron_jobs/dashboard_update_cron.py
from app.crud import compute_dashboard_summary, update_dashboard_summary

async def dashboard_update_job():
    """
    Compute and update dashboard summary for a city.
    This function is called by the AsyncIOScheduler in main.py
    """
    city = "Pune"
    try:
        summary = await compute_dashboard_summary(city)
        if summary:
            await update_dashboard_summary(summary)
            print(f"✅ Dashboard summary updated for {city}")
        else:
            print(f"⚠️ No data available to update dashboard for {city}")
    except Exception as e:
        print(f"❌ Dashboard update failed: {e}")
