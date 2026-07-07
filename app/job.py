import json
import os
from datetime import datetime, timezone

STATUS_FILE_PATH = os.getenv("STATUS_FILE_PATH", "/data/status.json")

payload = {
    "status": "success",
    "time": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
}

with open(STATUS_FILE_PATH, "w") as f:
    json.dump(payload, f)

print(f"[jobpulse] wrote {payload}")
