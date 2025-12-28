"""
Audit logger to track every decision step.
Creates an append-only log for traceability.
"""

import json
import time

LOG_FILE = "audit.log"

def log_event(event_type: str, data):
    record = {
        "timestamp": time.time(),
        "event_type": event_type,
        "data": data
    }

    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(record) + "\n")

