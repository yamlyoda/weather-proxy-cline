from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str = "ok"


class WeatherParams(BaseModel):
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)


class ForecastParams(WeatherParams):
    days: int = Field(default=3, ge=1, le=7)


class WeatherResponse(BaseModel):
    latitude: float
    longitude: float
    temperature: float
    wind_speed: float
    source: str = "open-meteo"


class DailyForecast(BaseModel):
    date: str
    temperature_max: float
    temperature_min: float
    wind_speed_max: float


class ForecastResponse(BaseModel):
    latitude: float
    longitude: float
    daily: list[DailyForecast]
    source: str = "open-meteo"
