from datetime import datetime, timezone

def utcnow_iso() -> str:
    return datetime.now(timezone.utc).isoformat()

def session_of(dt: datetime) -> str:
    h = dt.hour
    if 0 <= h < 8:  return "Asia"
    if 8 <= h < 16: return "London"
    return "NewYork"