# Weather Proxy

Прокси-сервис для Open-Meteo API на FastAPI.

## Запуск

```bash
# Активировать виртуальное окружение
source .venv/bin/activate

# Запустить сервер
uv run uvicorn app.main:app --reload
```

Сервер будет доступен по адресу: http://127.0.0.1:8000

Документация Swagger: http://127.0.0.1:8000/docs

## Эндпоинты

### Health check

```
GET /health
```

Ответ: `{"status": "ok"}`

### Текущая погода

```
GET /weather?latitude=41.7151&longitude=44.8271
```

Параметры:
- `latitude` — от -90 до 90
- `longitude` — от -180 до 180

### Прогноз на несколько дней

```
GET /forecast?latitude=41.7151&longitude=44.8271&days=3
```

Параметры:
- `latitude` — от -90 до 90
- `longitude` — от -180 до 180
- `days` — от 1 до 7 (по умолчанию 3)

## Конфигурация

Настройки через переменные окружения или файл `.env`:

| Переменная | Значение по умолчанию | Описание |
|---|---|---|
| `OPEN_METEO_BASE_URL` | `https://api.open-meteo.com/v1` | Базовый URL Open-Meteo API |
| `HTTP_TIMEOUT` | `10` | Таймаут HTTP-запросов (сек) |