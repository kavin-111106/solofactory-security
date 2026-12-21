
from datetime import datetime, timezone


audit_logs = []


def record_audit(
    worker_id: str,
    action: str,
    status: str,
    details: str = ""
):
    log_entry = {
        "worker_id": worker_id,
        "action": action,
        "status": status,
        "details": details,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    audit_logs.append(log_entry)

    return log_entry


def get_audit_logs():
    return audit_logs
