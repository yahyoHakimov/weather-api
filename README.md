# Weather API Wrapper Service

Weather service with Redis caching.

## Quick Start with Docker
```bash
# 1. Clone repo
git clone https://github.com/yahyoHakimov/weather-api
cd weather-api

# 2. Get API key
# Sign up at: https://www.visualcrossing.com/sign-up

# 3. Create .env file
cp .env.example .env
# Edit .env and add your API key

# 4. Run (single command!)
docker-compose up --build
```

Open: http://localhost:8000

## Without Docker

See [SETUP.md](SETUP.md) for manual setup.

## Features

- ✅ Real-time weather data
- ✅ Redis caching (12h TTL)
- ✅ Modern UI
- ✅ Docker support
- ✅ API documentation

## Tech Stack

- FastAPI
- Redis
- httpx
- Docker

## License

MIT
