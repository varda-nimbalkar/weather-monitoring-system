# Weather Monitoring API 

**Version:** 1.0.0 | **FastAPI + MongoDB** | **Base URL:** `http://localhost:8000`



##  API Endpoints

| Endpoint | Method | Description | Parameters |
|----------|--------|-------------|------------|
| `/api/weather/current` | `GET` | Current weather | `city=Pune` |
| `/api/dashboard` | `GET` | Dashboard summary | `city=Pune` |
| `/api/dashboard/refresh` | `POST` | Refresh summary | `city=Pune` |
| `/api/alerts` | `GET` | Recent alerts | - |
| `/api/stats` | `GET` | System stats | - |
| `/api/health` | `GET` | Health check | - |

## MongoDB Collections
weather_monitoring/
├── weather_data # Raw data
├── dashboard_summary # Aggregated stats
└── alerts # Notifications


## Cron Jobs
- **30min:** Weather fetch
- **1hr:** Dashboard update  
- **15min:** Alert check
- **Daily:** Data cleanup

## /weather-monitoring-system
│
├── backend
│   ├── app
│   │   ├── __init__.py
│   │   ├── main.py            # FastAPI app entrypoint
│   │   ├── config.py          # Configurations like API keys, DB URLs
│   │   ├── models.py          # DB models (SQLAlchemy or ODM)
│   │   ├── crud.py            # DB operations
│   │   ├── schemas.py         # Pydantic schemas
│   │   ├── api
│   │   │   ├── __init__.py
│   │   │   ├── routes.py      # API routes to serve dashboard data
│   │   ├── services
│   │   │   ├── weather_fetch.py      # Code to fetch weather data from API
│   │   │   ├── data_cleanup.py       # Logic for cleaning old data
│   │   │   ├── alert_notification.py # Alert processing logic
│   │   │   ├── dashboard_processing.py # Summarize latest weather data
│   │   ├── cron_jobs
│   │   │   ├── weather_fetch_cron.py      # Cron job fetch function
│   │   │   ├── dashboard_update_cron.py   # Cron job for dashboard update
│   │   │   ├── data_cleanup_cron.py       # Cron job for purge
│   │   │   ├── alert_notification_cron.py # Cron job for alerts
│   │   ├── database.py         # DB connection and session management
│   │   ├── utils.py            # Helper functions
│   ├── requirements.txt        # Backend Python dependencies
│   └── Dockerfile              # Dockerfile for backend
│
├── frontend
│   ├── public
│   ├── src
│   │   ├── components         # React components for dashboard
│   │   ├── pages              # Pages like Dashboard
│   │   ├── services           # API calls to backend
│   │   ├── App.js
│   │   ├── index.js
│   ├── package.json
│   └── README.md
│
├── scripts                   # Shell or Python scripts for cron job scheduling
├── .env                      # Environment variables
├── docker-compose.yml        # To run backend + frontend + DB together
└── README.md                 # Project description and setup instructions




