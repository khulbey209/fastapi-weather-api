from fastapi import FastAPI
from app.routes.weather import router as weather_router

app = FastAPI(title="Weather API")

app.include_router(weather_router)

@app.get("/")
def root():
    return {"message": "FastAPI with clean architecture"}
