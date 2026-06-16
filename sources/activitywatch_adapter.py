"""ActivityWatch intake adapter. Polls the AW REST API for window/browser/AFK events."""
import requests
from datetime import datetime, timedelta
from .base_adapter import BaseAdapter, RawEvent


class ActivityWatchAdapter(BaseAdapter):
    source_name = "activitywatch"

    def __init__(self, base_url: str = "http://localhost:5600/api"):
        self.base_url = base_url
        self.last_poll = datetime.now() - timedelta(hours=1)

    def health_check(self) -> bool:
        try:
            r = requests.get(f"{self.base_url}/0/info", timeout=3)
            return r.status_code == 200
        except Exception:
            return False

    def poll(self) -> list[RawEvent]:
        events = []
        buckets = self._get_buckets()
        for bucket_id in buckets:
            raw = self._get_events(bucket_id, since=self.last_poll)
            for e in raw:
                events.append(RawEvent(
                    source=self.source_name,
                    timestamp=datetime.fromisoformat(e.get("timestamp", "").replace("Z", "+00:00")),
                    app_name=e.get("data", {}).get("app", ""),
                    window_title=e.get("data", {}).get("title", ""),
                    url=e.get("data", {}).get("url", ""),
                    text=e.get("data", {}).get("title", ""),
                    metadata={"bucket": bucket_id, "duration": e.get("duration", 0)},
                ))
        self.last_poll = datetime.now()
        return events

    def _get_buckets(self) -> list[str]:
        try:
            r = requests.get(f"{self.base_url}/0/buckets", timeout=5)
            return list(r.json().keys()) if r.ok else []
        except Exception:
            return []

    def _get_events(self, bucket_id: str, since: datetime, limit: int = 500) -> list:
        try:
            params = {"limit": limit, "start": since.isoformat()}
            r = requests.get(f"{self.base_url}/0/buckets/{bucket_id}/events", params=params, timeout=10)
            return r.json() if r.ok else []
        except Exception:
            return []
