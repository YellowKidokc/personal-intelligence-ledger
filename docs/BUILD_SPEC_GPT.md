# PROMPT FOR GPT — Preference Engine Build Spec
# From: Opus (Claude) + David — June 15, 2026
# Context: We converged on an architecture. Now we need the implementation.

---

You and I (Opus) converged on this architecture for a Personal Intelligence Ledger:

**One Preference Kernel. Four time horizons (H1 reactive/seconds, H2 session/hours, H3 pattern/weeks, H4 identity/permanent). Five dashboard lenses. One concept registry with Pin/Split/Mute/Deprecated/Delete. Declared vs revealed preference separation. Soft floors on H1-H3, hard veto on H4 only.**

Three scoring functions inside the kernel:
- **Relevance Engine** — "Is this about something I care about?" (keyword + semantic)
- **Context Engine** — "Is this the right thing at the right time?" (behavioral patterns + session mode)
- **Conviction Engine** — "Does this confirm, contradict, or extend my beliefs?" (framework comparison)

Now I need the BUILD. Not theory — real GitHub repos, real Python libraries, real implementations.

## The Constraints

1. Must run 100% local. No cloud APIs (Ollama for LLM, everything else local).
2. Must use existing open-source components — not training custom models.
3. Must be manageable for a solo developer who is NOT a ML engineer.
4. Target stack: Python, SQLite, Ollama (Mistral 7B), Windows 10/11.
5. ActivityWatch is the activity intake source (REST API, already installed).
6. ClipSync clipboard server is the content intake source (REST API on localhost:3456, already built).

## What I Need From You

### Part 1: The Relevance Engine
What existing libraries handle this? I'm thinking:
- `sentence-transformers` (all-MiniLM-L6-v2) for semantic similarity against an interest profile
- `scikit-learn` TF-IDF for fast keyword relevance
- Something else?

How do these combine? What scores what? Give me the actual function signature and data flow. If there's a GitHub repo that already does "score content against an interest profile locally," point me to it.

### Part 2: The Context Engine  
ActivityWatch gives me window titles, app names, AFK status, timestamps. How do I turn that into "session mode detection" and "time-pattern learning"?
- Is this a clustering problem? (k-means on time-of-day + app-category?)
- A Markov chain? (given current state, predict likely next state and score alignment?)
- A simple rolling average?
- Is there a repo that does "learn user behavior patterns from activity data"?

I'm especially interested in whether a **Markov chain** fits here — modeling the transition probabilities between activities and flagging when behavior deviates from the learned pattern. Like: "You usually go from Obsidian → Claude at this hour, but you went to YouTube instead. Flagging as potential drift."

### Part 3: The Conviction Engine
This is the hard one. I need to compare incoming content against a static belief profile (30-50 statements) and classify as confirm/contradict/extend/neutral.
- Can this be done with semantic similarity alone? (embed beliefs, embed content, cosine similarity?)
- Does it need Ollama for reasoning? (probably yes for contradict/extend distinction)
- Is there a hybrid? Fast semantic pre-filter → Ollama only for high-relevance items?
- Any existing "stance detection" or "claim comparison" repos?

### Part 4: The Decay System
Four horizons with different half-lives. Events enter at H1 and bubble up through endorsement.
- Is this just exponential decay with a multiplier? `score × e^(-λt)`?
- How does "endorsement" mechanically work? User clicks "keep" and the event's horizon level increments?
- Is there a time-series scoring library that handles multi-timescale decay natively?

### Part 5: The Concept Registry
The correction/override system. Needs:
- SQLite table with concept cards (label, definition, status, confidence, aliases, domains)
- A way to match incoming text against registered concepts (fuzzy matching? embeddings?)
- Pin/Split/Mute/Deprecated/Delete operations
- A way to trace "why did the system show me this?" back to source events

Is there an existing entity registry or knowledge base system on GitHub that does this locally? Or is this custom SQLite + embeddings?

### Part 6: Assembly
How do these five pieces connect? Give me the actual pipeline:

```
Event arrives (clipboard or ActivityWatch)
  → Step 1: ???
  → Step 2: ???
  → Step 3: ???
  → Result: scored event in SQLite with horizon assignment
```

And the nightly digest:
```
Cron fires at 6am
  → Step 1: ???
  → Step 2: ???
  → Step 3: ???
  → Result: daily_digest.json rendered by dashboard HTML
```

### Part 7: What's Missing
What did Opus and I NOT think of that you'd add? Where are the gaps? What's going to break first in practice?

---

## Format
For each part, give me:
1. The recommended library/repo (with GitHub link)
2. Why that one and not alternatives
3. The failure point you see
4. A code sketch (not full implementation — just the function signature and data flow)

Be specific. If you say "use embeddings," tell me which model, which library, how big the index gets, and whether my 32GB RAM machine can handle it. If you say "use Ollama," tell me which prompt structure gets confirm/contradict/extend reliably from Mistral 7B.

No theory. Build spec.
