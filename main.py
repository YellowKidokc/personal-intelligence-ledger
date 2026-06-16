"""Personal Intelligence Ledger — Main Service Entry Point."""
import json
import time
import sqlite3
from pathlib import Path
from datetime import datetime

from sources.activitywatch_adapter import ActivityWatchAdapter
from sources.clipsync_adapter import ClipSyncAdapter
from kernel.init_db import init_db, DB_PATH

PROFILE_PATH = Path("h4_profile.json")
POLL_INTERVAL = 60  # seconds


def load_profile() -> dict:
    if PROFILE_PATH.exists():
        return json.loads(PROFILE_PATH.read_text(encoding="utf-8"))
    print(f"WARNING: No h4_profile.json found. Copy h4_profile.template.json and edit it.")
    return {}


def store_event(conn: sqlite3.Connection, event) -> str:
    import hashlib, uuid
    content_hash = hashlib.sha256((event.text or "").encode()).hexdigest()[:16]
    event_id = f"evt_{int(event.timestamp.timestamp())}_{uuid.uuid4().hex[:6]}"
    conn.execute(
        "INSERT OR IGNORE INTO events (event_id, source, timestamp, app_name, window_title, url, text, content_hash, metadata_json) VALUES (?,?,?,?,?,?,?,?,?)",
        (event_id, event.source, event.timestamp.isoformat(), event.app_name, event.window_title, event.url, event.text, content_hash, json.dumps(event.metadata))
    )
    conn.commit()
    return event_id


def main():
    print("=" * 60)
    print("  Personal Intelligence Ledger")
    print("  Preference Kernel v0.1")
    print("=" * 60)
    
    # Initialize
    init_db()
    profile = load_profile()
    if not profile:
        print("No profile loaded. Running in capture-only mode.")

    # Set up adapters
    adapters = [
        ActivityWatchAdapter(),
        ClipSyncAdapter(),
    ]

    # Check health
    for adapter in adapters:
        status = "✓" if adapter.health_check() else "✗"
        print(f"  {status} {adapter.source_name}")

    conn = sqlite3.connect(str(DB_PATH))
    print(f"\nPolling every {POLL_INTERVAL}s. Press Ctrl+C to stop.\n")

    try:
        while True:
            total_new = 0
            for adapter in adapters:
                try:
                    events = adapter.poll()
                    for event in events:
                        store_event(conn, event)
                    total_new += len(events)
                except Exception as e:
                    print(f"  Error polling {adapter.source_name}: {e}")
            
            if total_new > 0:
                print(f"  [{datetime.now().strftime('%H:%M:%S')}] +{total_new} events captured")
            
            time.sleep(POLL_INTERVAL)
    except KeyboardInterrupt:
        print("\nShutting down.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
