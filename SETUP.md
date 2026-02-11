# Weather API - Docker Setup

## Prerequisites

- Docker Desktop installed
- Visual Crossing API key

## Quick Start (1 Command)

1. Clone repository
2. Get API key from https://www.visualcrossing.com/sign-up
3. Create `.env` file:
```bash
cp .env.example .env
```

4. Edit `.env` and add your API key:
```
WEATHER_API_KEY=your_actual_api_key_here
```

5. Run everything:
```bash
docker-compose up --build
```

6. Open browser:
```
http://localhost:8000
```

## Stop Application
```bash
docker-compose down
```

## Stop and Remove Data
```bash
docker-compose down -v
```

## View Logs
```bash
# All services
docker-compose logs -f

# Only API
docker-compose logs -f api

# Only Redis
docker-compose logs -f redis
```

## Troubleshooting

### Port 8000 already in use
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <process_id> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

### Redis connection error
```bash
docker-compose restart redis
```

### API not responding
```bash
docker-compose restart api
```
```

---

## Final Project Structure
```
weather-api/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── cache.py
│   ├── weather.py
│   └── schemas.py
├── frontend/
│   └── index.html
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .dockerignore
├── .gitignore
├── SETUP.md
└── README.md