# fastapi-first-api
This project is a minimal REST API built with FastAPI.

## Features

- Async endpoints
- Path parameters
- JSON responses
- Automatic documentation

## Endpoints

GET /

Returns a welcome message.

GET /saludar/{nombre}

Returns a personalized greeting.

## Run the project

```bash
uvicorn basic_api:app --reload --port 9000
