# Personal Intelligence Ledger

**A local AI system that watches what you consume, scores it against your beliefs and priorities, finds connections you missed, pushes back when you drift, and presents a daily digest of what mattered — all on your machine, all correctable, all yours.**

![Status](https://img.shields.io/badge/Status-Active_Development-brightgreen)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![License](https://img.shields.io/badge/License-MIT-orange)
![Local](https://img.shields.io/badge/Privacy-100%25_Local-green)

## What This Is

Not a dashboard. Not a time tracker. Not a note app.

A **Personal Intelligence Ledger** — an accounting system for thought where every claim has provenance, every inference has a source trail, and every AI judgment can be corrected by you.

The dashboard is just the view. The **Preference Kernel** is the product.

## Architecture

```
Raw Intake (ActivityWatch + ClipSync)
  → Event Normalizer
  → Preference Kernel
      ├── Relevance Engine (TF-IDF + MiniLM embeddings)
      ├── Context Engine (session detection + Markov transitions)
      └── Conviction Engine (NLI + Ollama reasoning)
  → Four Time Horizons (H1: 30min, H2: 8hr, H3: 7day, H4: permanent)
  → Concept Registry (Pin / Split / Mute / Delete)
  → Dashboard Lenses (Intake / Digest / Framework / Work / Command)
  → daily_digest.json
```

## The Missing Product

Nobody has built the preference kernel. Specifically:
- No belief-aware scoring between intake and display
- No multi-timescale decay applied to personal knowledge
- No declared vs revealed preference separation
- No conviction engine detecting confirm/contradict/extend
- No user-correctable concept registry

The pieces exist (ActivityWatch, Ollama, sentence-transformers, NLI models). The architecture connecting them doesn't. This is that architecture.

## Stack

| Component | Purpose |
|-----------|---------|
| ActivityWatch | Activity intake (windows, tabs, AFK) |
| ClipSync/Nerve | Clipboard + hotkey intake |
| SQLite + FTS5 | Local ledger + full-text search |
| all-MiniLM-L6-v2 | Semantic embeddings (384-dim) |
| bart-large-mnli | NLI contradiction detection |
| Ollama + Mistral | Local LLM reasoning |
| Nexus Dashboard | HTML dashboard surface |

## Quick Start

```bash
# Clone
git clone https://github.com/YellowKidokc/personal-intelligence-ledger.git
cd personal-intelligence-ledger

# Install dependencies
pip install -r requirements.txt

# Configure your identity profile
cp h4_profile.template.json h4_profile.json
# Edit h4_profile.json with your beliefs, priorities, rules

# Initialize database
python kernel/init_db.py

# Start the service
python main.py
```

## Project Structure

```
personal-intelligence-ledger/
├── sources/              # Intake adapters
│   ├── activitywatch_adapter.py
│   ├── clipsync_adapter.py
│   └── base_adapter.py
├── kernel/               # Preference kernel
│   ├── relevance.py      # Relevance scoring
│   ├── context.py        # Context/session detection
│   ├── conviction.py     # Belief comparison (NLI + Ollama)
│   ├── horizons.py       # Four-horizon decay system
│   ├── concepts.py       # Concept registry
│   ├── scorer.py         # Combined scoring pipeline
│   └── init_db.py        # SQLite schema initialization
├── dashboard/            # HTML dashboard lenses
│   ├── nexus.html        # Main dashboard
│   └── data/             # daily_digest.json lives here
├── data/                 # SQLite database + embeddings
├── docs/                 # Vision, build spec, roadmap
├── tests/                # Golden test day + unit tests
├── h4_profile.template.json
├── main.py               # Service entry point
└── requirements.txt
```

## Design Principles

1. **Local-first** — all data stays on your machine
2. **Belief-aware** — scores against YOUR stated positions
3. **Correctable** — every AI judgment has Pin/Split/Mute/Delete
4. **Declared ≠ Revealed** — behavior alone never becomes preference
5. **Four horizons** — noise decays, patterns persist, identity is permanent
6. **Evidence provenance** — no claim without a source trail

## Three-AI Convergent Design

Architecture designed by David Lowe + Claude (Opus) + GPT through independent analysis and synthesis. See `docs/VISION.md` for the full design document.

## License

MIT
