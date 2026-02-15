import os
from fastapi import FastAPI
import psycopg
from psycopg.rows import dict_row
import redis

DATABASE_URL = os.environ.get("DATABASE_URL")
REDIS_URL = os.environ.get("REDIS_URL")

api = FastAPI(title="Transcriber Hub (infra scaffold)")

def _db_ok() -> bool:
    try:
        with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
            with conn.cursor() as cur:
                cur.execute("select 1 as ok")
                return cur.fetchone()["ok"] == 1
    except Exception:
        return False

def _redis_ok() -> bool:
    try:
        r = redis.Redis.from_url(REDIS_URL)
        return r.ping() is True
    except Exception:
        return False

@api.get("/v1/health")
def health():
    return {"db": _db_ok(), "redis": _redis_ok()}

@api.get("/v1/messages")
def list_messages(limit: int = 20):
    # Infra PR: just prove DB wiring works and return latest rows.
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
        with conn.cursor() as cur:
            cur.execute(
                "select id, source, created_at, author, status, transcript, lang, tags from messages order by created_at desc limit %s",
                (limit,),
            )
            return {"items": cur.fetchall()}
