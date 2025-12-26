
import json, datetime

def log_event(event, data):
    with open("audit_log.jsonl", "a") as f:
        f.write(json.dumps({
            "event": event,
            "data": data,
            "timestamp": datetime.datetime.utcnow().isoformat()
        }) + "\n")
