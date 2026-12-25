from contextlib import asynccontextmanager
from datetime import datetime, timezone
from fastapi import FastAPI

from checker import check_host
from database import get_history, init_db, save_check


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="NetDiag-API",
    description="Diagnostico de rede (DNS, TCP e HTTP) com historico em SQLite.",
    version="0.2.0",
    lifespan=lifespan,
)


@app.get("/")
def root():
    return {
        "service": "NetDiag-API",
        "status": "online",
        "docs": "/docs",
        "health": "/health",
        "check": "/check?host=google.com",
        "history": "/history",
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/check")
def run_check(host: str, port: int = 443):
    result = check_host(host=host, port=port)
    save_check(result)
    return result


@app.get("/history")
def list_history(limit: int = 20):
    safe_limit = max(1, min(limit, 100))
    return {"items": get_history(limit=safe_limit)}
