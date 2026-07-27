import httpx

from app.config import settings
from app.models import (
    DailyForecast,
    ForecastResponse,
    WeatherResponse,
)


class WeatherServiceError(Exception):
    pass


class WeatherService:
    def __init__(self) -> None:
        self.base_url = settings.open_meteo_base_url
        self.timeout = settings.http_timeout

    async def get_current_weather(
        self, latitude: float, longitude: float
    ) -> WeatherResponse:
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,wind_speed_10m",
        }
        data = await self._request("/forecast", params)
        try:
            current = data["current"]
            return WeatherResponse(
                latitude=latitude,
                longitude=longitude,
                temperature=current["temperature_2m"],
                wind_speed=current["wind_speed_10m"],
            )
        except (KeyError, TypeError) as e:
            raise WeatherServiceError(f"Unexpected response format: {e}") from e

    async def get_forecast(
        self, latitude: float, longitude: float, days: int
    ) -> ForecastResponse:
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "daily": "temperature_2m_max,temperature_2m_min,wind_speed_10m_max",
            "forecast_days": days,
        }
        data = await self._request("/forecast", params)
        try:
            daily = data["daily"]
            entries = []
            for i in range(len(daily["time"])):
                entries.append(
                    DailyForecast(
                        date=daily["time"][i],
                        temperature_max=daily["temperature_2m_max"][i],
                        temperature_min=daily["temperature_2m_min"][i],
                        wind_speed_max=daily["wind_speed_10m_max"][i],
                    )
                )
            return ForecastResponse(
                latitude=latitude,
                longitude=longitude,
                daily=entries,
            )
        except (KeyError, TypeError, IndexError) as e:
            raise WeatherServiceError(f"Unexpected response format: {e}") from e

    async def _request(self, path: str, params: dict) -> dict:
        url = f"{self.base_url}{path}"
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            try:
                response = await client.get(url, params=params)
                response.raise_for_status()
                return response.json()
            except httpx.TimeoutException as e:
                raise WeatherServiceError("External API timed out") from e
            except httpx.HTTPStatusError as e:
                raise WeatherServiceError(
                    f"External API returned {e.response.status_code}"
                ) from e
            except httpx.RequestError as e:
                raise WeatherServiceError(f"Request to external API failed: {e}") from e
