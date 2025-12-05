# User Service (S6)

## Run (Docker)

cp .env.example .env
docker compose up --build

API: http://localhost:5000

## Endpoints

- POST /auth/signup

  - body: { "email": "you@example.com", "password": "secret123" }
  - 201 -> user object

- POST /auth/login

  - body: { "email": "you@example.com", "password": "secret123" }
  - 200 -> { access_token, token_type, expires_in_hours }

- POST /queries

  - headers: Authorization: Bearer <token>
  - body: { "original_query": "apple earnings", "is_active": true }
  - 201 -> query
  - side-effect: produces to Kafka topic `query-processing-requests`

- GET /queries
  - headers: Authorization: Bearer <token>
  - 200 -> list your queries

## Local Dev (without Docker)

export DATABASE_URL='postgresql+asyncpg://app:app@localhost:5432/newsinsight'
export KAFKA_BOOTSTRAP_SERVERS='localhost:19092'
export JWT_SECRET='change-me'
uvicorn app.main:app --reload --port 8080
