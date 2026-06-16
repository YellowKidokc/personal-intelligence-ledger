"""ClipSync intake adapter. Polls the ClipSync REST API for clipboard events."""
import requests
from datetime import datetime
from .base_adapter import BaseAdapter, RawEvent


class ClipSyncAdapter(BaseAdapter):
    source_name = "clipboard"

    def __init__(self, base_url: str = "http://localhost:3456/api"):
        self.base_url = base_url
        self.seen_ids: set = set()

    def health_check(self) -> bool:
        try:
            r = requests.get(f"{self.base_url}/status", timeout=3)
            return r.status_code == 200
        except Exception:
            return False

    def poll(self) -> list[RawEvent]:
        events = []
        try:
            r = requests.get(f"{self.base_url}/clips?limit=100", timeout=5)
            if not r.ok:
                return []
            for clip in r.json():
                cid = clip.get("id", "")
                if cid in self.seen_ids:
                    continue
                self.seen_ids.add(cid)
                events.append(RawEvent(
                    source=self.source_name,
                    timestamp=datetime.fromtimestamp(int(clip.get("timestamp", 0))) if clip.get("timestamp") else datetime.now(),
                    text=clip.get("content", ""),
                    metadata={"clip_id": cid, "pinned": clip.get("pinned", False), "slot": clip.get("slot")},
                ))
        except Exception:
            pass
        return events
