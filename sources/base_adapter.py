"""Base adapter interface for all intake sources."""
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class RawEvent:
    source: str
    timestamp: datetime
    text: str = ""
    app_name: str = ""
    window_title: str = ""
    url: str = ""
    content_hash: str = ""
    metadata: dict = field(default_factory=dict)


class BaseAdapter:
    """All intake adapters inherit from this."""
    source_name: str = "unknown"

    def poll(self) -> list[RawEvent]:
        """Fetch new events since last poll."""
        raise NotImplementedError

    def health_check(self) -> bool:
        """Check if the source is reachable."""
        raise NotImplementedError
