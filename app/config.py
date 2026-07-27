from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    open_meteo_base_url: str = "https://api.open-meteo.com/v1"
    http_timeout: int = 10

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
