import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    MONGODB_URL: str = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
    OPENWEATHER_API_KEY: str = os.getenv("OPENWEATHER_API_KEY")
    CITY: str = os.getenv("CITY", "Pune")

settings = Settings()
