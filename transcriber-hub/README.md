# transcriber-hub (infra scaffold)

This repository is the **PR-INFRA.1** baseline: Docker Compose stack + secrets + volumes + basic web gateway.

## What you get now
- `postgres` + `redis`
- `api` (FastAPI) with:
  - `GET /api/v1/health`
  - `GET /api/v1/messages`
- `web` (static) served via `caddy` with BasicAuth

## Quick start
1. Install Docker + Docker Compose.
2. Copy env:
   ```bash
   cp .env.example .env
   # edit POSTGRES_PASSWORD and APP_BASIC_AUTH_PASS
   ```
3. Start:
   ```bash
   docker compose --env-file .env up -d --build
   ```
4. Open:
   - `http://<server-ip>/` (BasicAuth)
   - `http://<server-ip>/api/v1/health`

## Next PRs
- PR-DB.1: expand schema (exports, backfill_state)
- PR-WEB.1: Telegram-like chat UI + mic
- PR-ASR.1: worker + faster-whisper + distil-large-v3
- PR-BACKFILL.*: Telethon-based history backfill
