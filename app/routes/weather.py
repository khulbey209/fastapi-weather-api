from fastapi import APIRouter
from app.services.weather import fetch_weather

router = APIRouter(prefix="/weather", tags=["Weather"])


@router.get("")
async def get_weather(city: str):
    return await fetch_weather(city)
