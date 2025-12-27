import httpx
from fastapi import HTTPException
from app.config import settings
import time

# simple in-memory cache
_cache = {}
CACHE_TTL = 600  # 10 minutes


async def fetch_weather(city: str):
    city_key = city.lower()

    # 1️⃣ Check cache
    if city_key in _cache:
        cached_data, timestamp = _cache[city_key]
        if time.time() - timestamp < CACHE_TTL:
            return cached_data

    # 2️⃣ Fetch from OpenWeather
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": settings.OPENWEATHER_API_KEY,
        "units": "metric"
    }

    try:
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get(url, params=params)
    except httpx.RequestError:
        raise HTTPException(status_code=503, detail="Weather service unavailable")

    if response.status_code != 200:
        raise HTTPException(status_code=404, detail="City not found")

    data = response.json()

    result = {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "description": data["weather"][0]["description"]
    }

    # 3️⃣ Store in cache
    _cache[city_key] = (result, time.time())

    return result
