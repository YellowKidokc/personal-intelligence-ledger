# PERSONAL INTELLIGENCE LEDGER — Complete Vision Document
## POF 2828 | June 15, 2026
## Authored by: David Lowe + Opus (Claude) + GPT — Convergent Design

---

## 1. WHAT THIS IS

A local-first personal intelligence system that captures everything you experience digitally, filters it through your beliefs and priorities, finds connections you missed, pushes back when you drift, and presents a daily digest of what mattered — all running on your own machine, never touching the cloud.

It is NOT a dashboard. It is NOT a time tracker. It is NOT a note-taking app.

It is a **Personal Intelligence Ledger** — an accounting system for thought where every claim has provenance, every inference has a source trail, and every AI judgment can be corrected by you.

The dashboard is just the view. The Preference Kernel is the product.

---

## 2. WHO IT'S FOR

**V1:** David Lowe — a researcher running a 15-month multi-AI framework project, coordinating work across 6+ AI collaborators, producing 1,300+ research documents, managing a fencing business, and building software infrastructure. Needs to know: what did I consume today, what matters, what connects, what contradicts my framework, what did I miss.

**V2:** Any knowledge worker who:
- Works across multiple projects simultaneously
- Uses AI assistants and wants continuity across them
- Thinks in systems and wants connection detection
- Has stated beliefs/positions and wants contradiction alerts
- Works in flow states and needs async digests, not real-time interruption

---

## 3. THE ARCHITECTURE (Converged: Opus + GPT)

```
RAW INTAKE
  ActivityWatch (windows, tabs, AFK)
  ClipSync clipboard (copies, saves)
  Screenshots/OCR (periodic, optional)
  File watcher (saves, opens)
      │
      ▼
EVENT NORMALIZER
  Timestamp, source, app, content hash
  Dedup, store raw in SQLite
      │
      ▼
PREFERENCE KERNEL (one engine, three scorers)
  ├── Relevance Engine
  │     TF-IDF keywords + MiniLM embeddings + Concept Registry
  │     "Is this about something I care about?"
  │
  ├── Context Engine
  │     ActivityWatch session detection + Markov transitions
  │     "Is this the right thing at the right time?"
  │
  └── Conviction Engine
  │     NLI model (bart-large-mnli) + Ollama for extend/explain
  │     "Does this confirm, contradict, or extend my beliefs?"
      │
      ▼
FOUR TIME HORIZONS
  H1 Reactive (30 min half-life) — raw events, keyword scored
  H2 Session (8 hour half-life) — Ollama batches every 30 min
  H3 Pattern (7 day half-life) — nightly digest, weekly rollup
  H4 Identity (no decay) — manual beliefs profile, never auto-learned
      │
      ▼
CONCEPT REGISTRY
  Pin / Split / Mute / Deprecated / Delete
  Every concept traceable to source events
  Correction log (gold-standard training data)
      │
      ▼
DASHBOARD LENSES (same data, different weights)
  Intake Lens → what came in
  Daily Digest Lens → what mattered
  Framework Lens → how it advances research
  Work Lens → obligations and deadlines
  Command Center Lens → system status + launch pad
```


---

## 4. THE FIVE DASHBOARD VIEWS

### 4a. INTAKE (Nexus: "Input" view)
**Question it answers:** "What entered my world today?"

What it shows:
- Live feed of captured events (clipboard, windows, files)
- Each item tagged with source, timestamp, relevance score
- Color-coded: high relevance (gold), medium (blue), noise (dim)
- Items needing classification: "Is this research, drift, rest, or noise?"
- Capture status: what's connected (ActivityWatch ✓, Clipboard ✓, OCR ✗)

What it does NOT do: judge. It just shows what came in and asks you to endorse or dismiss the ambiguous items.

### 4b. DAILY DIGEST (Nexus: "Knowledge Surface" → evolved)
**Question it answers:** "What mattered today?"

What it shows:
- AI-generated narrative of the day: "You worked on X for 4 hours, copied Y, watched Z"
- Top 5 items ranked by composite score (relevance × context × conviction)
- Connection alerts: "These two things link and you haven't seen the bridge"
- Contradiction alerts: "This article opposes your Paper 7 claim"
- Pushback items (max 3/day): "You said Templeton is priority but spent 0 hours on it"
- Daily/weekly/monthly/yearly toggle for zoom levels

Powered by: nightly Ollama digest of scored events through daily_digest lens weights (identity: 0.30, session: 0.25, novelty: 0.15, connection: 0.15, urgency: 0.10, risk: 0.05)

### 4c. FRAMEWORK (Nexus: "Knowledge" + "Synthesize" → merged)
**Question it answers:** "How does today update my long-term projects?"

What it shows:
- Current claims with status (proven, pending, rejected)
- New supporting evidence found today
- New contradicting evidence found today
- Concept drift: "Your definition of X has shifted over the last month"
- AI-suggested connections (with keep/reject/pin/split buttons)
- Unresolved tensions
- Karpathy layer: Wikipedia/arXiv/Scholar connections (weekly crawl)

For Theophysics: the Ten Laws, the Papers, the axioms, experimental correlations.
For general users: their stated projects, interests, research areas.

### 4d. WORK (Nexus: "Goals" → evolved)
**Question it answers:** "What do I owe the world?"

What it shows:
- Active jobs/clients/bids (fencing)
- Deadlines with countdown (Templeton: 60 days)
- Unanswered messages flagged
- Client promises tracked
- Financial movement
- Next action per project

Lens weights: deadline 0.30, client_importance 0.25, unanswered 0.20, money_risk 0.15, identity 0.05, novelty 0.05

### 4e. COMMAND CENTER (Nexus: simplified topbar → expanded)
**Question it answers:** "What is running and where do I go next?"

What it shows:
- Service status grid: Nerve ● ClipSync ● Ollama ● Open WebUI ● ActivityWatch ● FIS
- Today's ONE priority (not a list — the single thing from H3 weekly priority)
- Quick launchers: Obsidian, Claude, Gemini, FORGE, faiththruphysics.com
- Comms check: latest messages from AI collaborators
- System health: disk space, RAM, uptime


---

## 5. THE PREFERENCE ENGINE (Technical Core)

### Three Scoring Functions

**Relevance (40% lexical + 35% semantic + 25% concept)**
- Fast path: TF-IDF keyword match against H4 seed list (milliseconds)
- Slow path: MiniLM all-MiniLM-L6-v2 embedding similarity (batched every 30 min)
- Concept path: exact/fuzzy match against Concept Registry pinned definitions
- Failure protection: "grace period" in billing email ≠ "grace" in theology → registry disambiguates

**Context (session mode + time pattern + Markov transitions)**
- ActivityWatch API provides: active app, window title, AFK status, timestamps
- Session detection: same app cluster + <15 min gap = same session
- Time patterns: learned from 2+ weeks of data (research mode 10pm-4am, work mode 8am-5pm)
- Markov chain: transition probabilities between states (theophysics:obsidian:late_night → theophysics:claude:late_night = high prob; → drift:youtube:late_night = low prob, flag)
- Floor: 0.15 minimum — never zero out unseen transitions

**Conviction (NLI prefilter + Ollama reasoning)**
- Step 1: Embed incoming content with MiniLM
- Step 2: Retrieve top-5 matching belief claims by cosine similarity
- Step 3: Run NLI model (bart-large-mnli) for entailment/contradiction classification
- Step 4: If NLI unclear but semantic score high → Ollama classifies extend/neutral with JSON output
- Output: confirm | contradict | extend | neutral + confidence + quoted evidence

### Horizon Scoring (with soft floors)

```
composite = max(H1, 0.15) × max(H2, 0.15) × max(H3, 0.15) × H4_gate

H4_gate: 0.0 (hard veto) or 1.0 (identity match)
H1-H3: only downrank, never hard veto
```

### Declared vs Revealed Preference (GPT's critical addition)

Every behavior gets one of five labels before it can influence preferences:
- Declared Preference: "I said this matters" (from H4 profile)
- Revealed Behavior: "I actually did this" (from ActivityWatch/clipboard)
- Endorsed Behavior: "I did this AND I approve it as valuable" (user clicks "keep")
- Corrected Preference: "The system got this wrong, I fixed it" (concept registry edit)
- Pinned Identity: "The system may not override this" (H4 constitution)

ONLY endorsed behavior promotes upward through horizons. Revealed behavior alone NEVER becomes long-term preference. This prevents distraction from becoming identity.

---

## 6. THE CONCEPT REGISTRY (Trust Layer)

Statuses: AUTO | PINNED | SPLIT | MUTED | DEPRECATED | DELETED

Every concept card shows:
- Label, definition, aliases, domains
- Status and confidence score
- Source events that built/influenced it
- Which dashboard views use it
- Correction history

Matching order (fastest to slowest):
1. Exact pinned alias match
2. spaCy EntityRuler phrase match
3. RapidFuzz fuzzy alias match
4. MiniLM embedding similarity to definition
5. Ollama only for ambiguous split routing

UI: searchable table with Pin/Split/Mute/Delete buttons and "Why am I seeing this?" provenance on every card.

---

## 7. PROGRAMS NEEDED

### Already Installed / Built
- ClipSync server (port 3456) ✓
- Ollama + Mistral 7B ✓
- Open WebUI (port 8080) ✓
- Nerve (compiled, running) ✓
- SQLite (built into Python) ✓
- TextGO (text selection popup) ✓
- BACKSIDE NLP pipeline (63 stations) ✓
- BIL preference layer (early version) ✓

### Need to Install
- ActivityWatch — activity tracking (have installer on NAS)
- Umi-OCR — screenshot to text (free, offline)
- sentence-transformers (pip) — MiniLM embeddings
- transformers + bart-large-mnli (pip) — NLI contradiction detection
- scikit-learn (pip) — TF-IDF vectorizer
- RapidFuzz (pip) — fuzzy concept matching
- spaCy + en_core_web_sm (pip) — entity ruler
- APScheduler or Windows Task Scheduler — cron jobs
- watchdog (pip) — file system monitoring (Phase 3)

### Model RAM Budget (32GB machine)
- Mistral 7B: ~4.4 GB
- bart-large-mnli: ~1.6 GB
- all-MiniLM-L6-v2: ~90 MB
- spaCy en_core_web_sm: ~12 MB
- Total model RAM: ~6.1 GB → leaves 25+ GB for OS and apps ✓

---

## 8. BUILD PHASES (Practical)

### Phase 0 — Foundation (Day 1-2)
- Write h4_profile.json (30-50 belief/priority/rule statements)
- Create SQLite schema (events, sessions, scorecards, concepts, corrections)
- Create golden_test_day.json (manually labeled day for scoring validation)
- Install ActivityWatch

### Phase 1 — Intake + Relevance (Week 1)
- Connect ClipSync → event normalizer → SQLite
- Connect ActivityWatch API → event normalizer → SQLite
- Build relevance scoring (TF-IDF + FTS5 first, embeddings later)
- Build Concept Registry v0 with manual pins
- Dashboard: simple intake view showing captured events with scores

### Phase 2 — Context (Week 2)
- Build session detection from ActivityWatch data
- Build time-pattern learning (rolling averages)
- Build Markov transition model (after 1 week of data)
- Dashboard: session view showing current mode and drift alerts

### Phase 3 — Conviction (Week 3)
- Embed H4 beliefs with MiniLM
- Build NLI pipeline (top-k retrieval → bart-large-mnli → confirm/contradict)
- Build Ollama extend/explain path for ambiguous items
- Dashboard: conviction cards with evidence and correction buttons

### Phase 4 — Digest + Lenses (Week 4)
- Build nightly digest script (6am cron)
- Build daily_digest.json output
- Build lens configs (intake, digest, framework, work, command)
- Dashboard: full Nexus-style views powered by real scored data
- Add correction buttons everywhere

### Phase 5 — Long-term (Month 2+)
- Endorsement promotion mechanics
- Weekly pattern detection
- Framework dashboard with claim tracking
- Concept registry UI with full Pin/Split/Mute/Delete
- Screenshot OCR integration (Umi-OCR)
- File watcher integration (watchdog)
- Cloudflare sync for cross-device


---

## 9. THE HARD PARTS (Honest Assessment)

### Will work but requires tuning
- NLI model detecting contradiction in abstract theological/physics claims (may need prompt engineering or a larger NLI model than bart-large)
- Markov chain needing 2+ weeks of data before it's useful (cold start problem)
- Conviction engine distinguishing "extends" from "confirms" (subtle difference, Ollama may struggle with Mistral 7B — may need Claude API for this one scorer)
- H4 profile compression — keeping it to 30-50 lines without losing framework depth

### Will require iteration
- Pushback calibration — too aggressive = annoying, too passive = useless. Budget of 3/day with severity threshold 0.70 and 2-day cooldown per rule
- Concept registry getting too large — need auto-archiving for low-confidence AUTO concepts older than 30 days
- Dashboard information density — the Nexus layout is clean but might need simplification for daily use

### Genuinely uncertain
- Whether Mistral 7B produces good enough daily digests, or whether this needs Claude API / larger model for the nightly synthesis
- Whether the Markov chain adds enough value over simple time-pattern rules to justify the complexity
- Whether users besides David would configure an H4 profile (most people don't know their beliefs precisely enough)

---

## 10. HOW THE NEXUS DASHBOARD MAPS

The existing Nexus dashboard (nexus-dashboard.html) already has the structure. Here's the mapping:

```
NEXUS CURRENT              →  INTELLIGENCE LEDGER
─────────────────────────────────────────────────
Knowledge Surface          →  Daily Digest + Framework Lens
  "What Changed Today"     →  scored events ranked by lens
  "Recently Ingested"      →  intake feed from ClipSync + ActivityWatch
  "Engine Discoveries"     →  conviction engine: connections + contradictions
  "Concept Map"            →  concept registry visualization

Goals                      →  Work Lens
  placeholder now          →  deadlines, obligations, priority tracking

Input                      →  Intake Lens
  placeholder now          →  raw event queue with classification prompts

Synthesize                 →  Preference Kernel status
  placeholder now          →  engine health, scoring stats, recent corrections

Output                     →  Digest export / publication queue
  placeholder now          →  daily_digest.json rendered, shareable summaries
```

The sidebar navigation stays. The topbar stays. The color system stays (knowledge=blue, goals=gold, input=green, synth=purple, output=red). The card components stay. What changes is that the content is REAL — powered by the SQLite ledger and scored by the preference kernel — instead of hardcoded demo data.

---

## 11. THE AI ROLE ON THE DASHBOARD

The AI is not a chatbot on the dashboard. The AI is the BACK END.

What the AI does (invisible):
- Scores events every 30 minutes (H2 batch)
- Generates session summaries
- Runs NLI conviction checks
- Builds the nightly digest
- Proposes connections
- Detects contradictions

What the AI does NOT do:
- Chat with you on the dashboard (use Claude/Open WebUI for that)
- Make decisions for you
- Override your corrections
- Push notifications (async digest only)

The AI's output is the daily_digest.json file. The dashboard reads that file and renders it. The AI never touches the dashboard HTML directly. Separation of concerns.

---

## 12. THE PRODUCT POTENTIAL

### For David (V1)
- Every morning: open Nexus, see yesterday's digest, know what matters
- Every session: preference kernel filters clipboard items by current mode
- Every week: pattern report shows time allocation vs stated priorities
- Every month: framework dashboard shows claim evolution and new evidence

### For Public Release (V2+)
- Strip Theophysics-specific content
- Ship with blank H4 profile template + setup wizard
- "Tell us what you care about" → generates keyword seeds
- ActivityWatch integration pre-configured
- Clipboard integration built-in
- Theme system (already built — CSS variables)
- One-click install: Nerve + Ollama + preference kernel

### What makes it different from everything on the market
- **Not a time tracker** (ActivityWatch alone does that)
- **Not a note app** (Obsidian alone does that)
- **Not a dashboard** (Grafana alone does that)
- **It's the PREFERENCE LAYER between all of them** — the thing that scores, filters, connects, and pushes back based on WHO YOU ARE, not just what you did

Nobody else has this because nobody else has combined:
1. Activity tracking + clipboard capture (intake)
2. Belief-aware scoring (conviction engine)
3. Multi-timescale decay (four horizons)
4. User-correctable concept registry (trust layer)
5. Declared vs revealed preference separation (honesty layer)

---

## 13. ONE-SENTENCE VERSION

**A local AI system that watches what you consume, scores it against your beliefs and priorities, finds connections you missed, pushes back when you drift, and presents a daily digest of what mattered — all on your machine, all correctable, all yours.**

---

*Document created June 15, 2026. Three-AI convergent design (Opus + GPT + David). Architecture locked. Build begins at Phase 0.*
