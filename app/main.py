from fastapi import Depends, FastAPI, HTTPException

from app.models import (
    ForecastParams,
    HealthResponse,
    WeatherParams,
)
from app.weather_service import WeatherService, WeatherServiceError

app = FastAPI(title="Weather Proxy")
weather_service = WeatherService()


@app.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    return HealthResponse()


@app.get("/weather")
async def weather(params: WeatherParams = Depends()) -> dict:
    try:
        result = await weather_service.get_current_weather(
            latitude=params.latitude,
            longitude=params.longitude,
        )
        return result.model_dump()
    except WeatherServiceError as e:
        raise HTTPException(status_code=502, detail=str(e))


@app.get("/forecast")
async def forecast(params: ForecastParams = Depends()) -> dict:
    try:
        result = await weather_service.get_forecast(
            latitude=params.latitude,
            longitude=params.longitude,
            days=params.days,
        )
        return result.model_dump()
    except WeatherServiceError as e:
        raise HTTPException(status_code=502, detail=str(e))
