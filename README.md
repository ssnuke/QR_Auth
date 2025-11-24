# QR Auth & Tracking — Runnable FastAPI Project

## Overview
A runnable FastAPI backend with:
- PostgreSQL (docker-compose)
- Alembic migrations (initial migration included)
- JWT authentication (OAuth2 password flow)
- QR generation (qrcode)
- A simple HTML form served by FastAPI to create items

## Quick start (with Docker)
1. Copy `.env.example` to `.env` and edit values if needed.
2. Run `docker compose up --build`
3. Wait for containers to start. App available at `http://localhost:8000`
4. Visit `http://localhost:8000/docs` for API docs.
5. Adminer is available at `http://localhost:8080` (user/postgres, pass/postgres)

## Default credentials (from .env.example)
- admin user: admin / examplepassword

## Notes
- Alembic is configured; the image runs alembic upgrade head at container startup.
- For production, secure the JWT secret and DB password.
