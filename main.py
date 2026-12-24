from datetime import datetime, timezone
from FastAPI import FastAPI

app = FastAPI(
    title="NetPulse",
    description="Diagnostico de rede (DNS, TCP e HTTP) com historico em SQLite.",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "service": "NetPulse",
        "status": "online",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    }
