from fastapi import FastAPI
from loguru import logger
import os, datetime, json, sys, pathlib

log_path = pathlib.Path("/var/log/app")
log_path.mkdir(parents=True, exist_ok=True)
logger.remove()
logger.add(
    log_path / "app.log",
    format="{message}",
    serialize=True,           # keluarkan JSON
    rotation="10 MB",
    retention="7 days",
)

app = FastAPI()

@app.get("/")
def read_root():
    # contoh payload log
    logger.bind(
        ts=datetime.datetime.utcnow().isoformat() + "Z",
        user_id="u_demo",
        conversation_id="conv_demo",
        step="api_call",
        seq=1,
    ).info("hello world")
    return {"message": "Hello World"}
