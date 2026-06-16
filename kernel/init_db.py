"""Initialize the Personal Intelligence Ledger database."""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "data" / "ledger.db"


SCHEMA = """
-- Raw events from all sources
CREATE TABLE IF NOT EXISTS events (
    event_id TEXT PRIMARY KEY,
    source TEXT NOT NULL,        -- activitywatch, clipboard, screenshot, file
    timestamp TEXT NOT NULL,
    app_name TEXT,
    window_title TEXT,
    url TEXT,
    text TEXT,
    content_hash TEXT,
    horizon TEXT DEFAULT 'H1',   -- H1, H2, H3, H4
    endorsed INTEGER DEFAULT 0,  -- 0=revealed, 1=endorsed, 2=corrected
    metadata_json TEXT,
    created_at TEXT DEFAULT (datetime('now'))
);

-- Full-text search over events
CREATE VIRTUAL TABLE IF NOT EXISTS events_fts USING fts5(
    event_id UNINDEXED,
    text,
    app_name,
    window_title,
    url
);

-- Embeddings (stored as blobs for MiniLM 384-dim vectors)
CREATE TABLE IF NOT EXISTS embeddings (
    event_id TEXT PRIMARY KEY,
    model TEXT DEFAULT 'all-MiniLM-L6-v2',
    dims INTEGER DEFAULT 384,
    vector BLOB,
    FOREIGN KEY(event_id) REFERENCES events(event_id)
);

-- Session groupings
CREATE TABLE IF NOT EXISTS sessions (
    session_id TEXT PRIMARY KEY,
    start_time TEXT NOT NULL,
    end_time TEXT,
    session_mode TEXT,           -- research, work, drift, rest
    primary_project TEXT,
    secondary_projects_json TEXT,
    event_count INTEGER DEFAULT 0,
    avg_relevance REAL,
    ollama_summary TEXT,
    metadata_json TEXT
);

-- Scored results per event per lens
CREATE TABLE IF NOT EXISTS scorecards (
    scorecard_id TEXT PRIMARY KEY,
    event_id TEXT NOT NULL,
    lens_id TEXT NOT NULL,       -- intake, daily_digest, framework, work, command
    relevance_score REAL,
    context_score REAL,
    conviction_score REAL,
    conviction_stance TEXT,      -- confirm, contradict, extend, neutral
    horizon_score REAL,
    final_score REAL,
    evidence_json TEXT,
    created_at TEXT DEFAULT (datetime('now')),
    FOREIGN KEY(event_id) REFERENCES events(event_id)
);

-- Concept registry
CREATE TABLE IF NOT EXISTS concepts (
    concept_id TEXT PRIMARY KEY,
    label TEXT NOT NULL,
    definition TEXT,
    status TEXT NOT NULL DEFAULT 'AUTO',  -- AUTO, PINNED, SPLIT, MUTED, DEPRECATED, DELETED
    confidence REAL DEFAULT 0.0,
    domains_json TEXT,
    aliases_json TEXT,
    source TEXT DEFAULT 'auto',           -- auto, manual, import
    created_at TEXT DEFAULT (datetime('now')),
    updated_at TEXT DEFAULT (datetime('now'))
);

-- Concept-to-event links
CREATE TABLE IF NOT EXISTS concept_events (
    concept_id TEXT NOT NULL,
    event_id TEXT NOT NULL,
    match_method TEXT,           -- exact, fuzzy, embedding, nli
    match_score REAL,
    created_at TEXT DEFAULT (datetime('now')),
    PRIMARY KEY(concept_id, event_id),
    FOREIGN KEY(concept_id) REFERENCES concepts(concept_id),
    FOREIGN KEY(event_id) REFERENCES events(event_id)
);

-- User corrections (gold-standard training data)
CREATE TABLE IF NOT EXISTS corrections (
    correction_id TEXT PRIMARY KEY,
    target_type TEXT NOT NULL,   -- concept, event, scorecard, digest_item
    target_id TEXT NOT NULL,
    action TEXT NOT NULL,        -- pin, split, mute, delete, relabel, reject, endorse
    before_json TEXT,
    after_json TEXT,
    created_at TEXT DEFAULT (datetime('now'))
);

-- Daily digest outputs
CREATE TABLE IF NOT EXISTS daily_digests (
    date TEXT PRIMARY KEY,
    total_events INTEGER,
    total_sessions INTEGER,
    project_breakdown_json TEXT,
    top_items_json TEXT,
    connections_json TEXT,
    contradictions_json TEXT,
    pushback_items_json TEXT,
    digest_markdown TEXT,
    digest_json TEXT,
    created_at TEXT DEFAULT (datetime('now'))
);

-- Markov transition counts for context engine
CREATE TABLE IF NOT EXISTS transitions (
    from_state TEXT NOT NULL,
    to_state TEXT NOT NULL,
    count INTEGER DEFAULT 1,
    last_seen TEXT,
    PRIMARY KEY(from_state, to_state)
);
"""


def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH))
    conn.executescript(SCHEMA)
    conn.close()
    print(f"Database initialized: {DB_PATH}")


if __name__ == "__main__":
    init_db()
