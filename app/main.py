import json
import os

from fastapi import FastAPI

app = FastAPI(title="JobPulse")

STATUS_FILE_PATH = os.getenv("STATUS_FILE_PATH", "/data/status.json")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/status")
def status():
    if not os.path.exists(STATUS_FILE_PATH):
        return {"status": "unknown", "message": "CronJob has not run yet."}

    with open(STATUS_FILE_PATH) as f:
        return json.load(f)
