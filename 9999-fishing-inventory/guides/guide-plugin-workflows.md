---
type: guide
tags:
- fishing
- guide
aliases:
- Plugin workflows
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-fishing-tackle-inventory]]'
link-related:
- '[[dashboard-charts]]'
- '[[dashboard-tasks]]'
---
# Plugin workflows

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. Day-to-day use: [[guide-using-ai-and-quickadd|How to use the AI and QuickAdd features]]. Related: [[dashboard-charts|Charts]], [[dashboard-tasks|Tackle tasks]], [[dashboard-trips|Trip logs]], [[template-trip-log]], [[dashboard-which-technique|Which technique]].

> [!abstract] What this adds
> Phase 5 adds a plugin layer on top of the inventory and technique notes: a guided trip log (Templater), a local-model helper (QuickAdd script), charts (Charts + Dataview), a private task list (Tasks), and optional one-click buttons (Commander). Phase 5 already added three QuickAdd choices ("Fishing: trip log", "Fishing: ask local model", "Fishing: tackle task") and enabled Charts and Tasks; backups of the old settings are `quickadd/data.json.bak_p5` and `community-plugins.json.bak_p5` in `.obsidian`. The steps below say what each choice does and how to rebuild it if you move this folder.

<!-- VISUALS-START -->
## Visual summary

### At a glance

```text
OBSIDIAN FISHING PLUGIN SETUP
│
├── Trip Logging
│   ├── Use Templater and QuickAdd to create structured trip logs in
│   │   _private/trips/.
│   ├── Logs include water, clarity, temperature, fish, lures, and
│   │   techniques.
│   └── Results are aggregated in dashboard-trips for per-water and per-lure
│       rollups.
│
├── AI Query Tools
│   ├── QuickAdd scripts allow asking a local Ollama model (qwen3.8:27b) for
│   │   summaries or gaps.
│   ├── RAG system indexes notes to answer questions about owned lures and
│   │   techniques with citations.
│   └── Answers are inserted as callouts and must be verified before acting
│       on them.
│
└── Task & UI Management
    ├── Tasks plugin tracks tackle maintenance via a dedicated task list
    │   file.
    ├── Commander plugin adds one-click buttons for trip logs and AI
    │   queries.
    └── Calendar plugin marks days with trip logs if linked from daily
        notes.
```

*AI-summarised from this guide and checked by a second model.*
<!-- VISUALS-END -->

## What is installed and what is enabled

Installed in this vault: Dataview, Meta-Bind, QuickAdd, Templater, Commander, Calendar, Charts, Tasks, Day Planner, Text Generator, Periodic Notes. Charts and Tasks were enabled in Phase 5; Text Generator is still off (enable it in Settings > Community plugins if you want it). [**Plugin-Layer**:: Dataview reads, Meta-Bind filters, Charts draws, Tasks tracks, Templater and QuickAdd create, Commander surfaces buttons]

## 1. Guided trip log (Templater + QuickAdd)

1. The template is `_templates/tpl-trip-log.md` in this folder. It asks for water, clarity, time of day, temperature, fish, lures and techniques (picked from your model and technique notes), then creates the log in `_private/trips/` named `YYYY-MM-DD-water`.
2. In QuickAdd: Manage Choices > Add choice > Template. Template path: `9999-fishing-inventory/_templates/tpl-trip-log.md` (adjust the folder name if you moved this folder). Turn on "Create note" with the folder left blank (the template moves the file itself). Name it "Fishing trip log".
3. Make sure Templater is set to run on QuickAdd-created notes: QuickAdd runs Templater syntax in its templates when the Templater plugin is installed.
4. Results show up in [[dashboard-trips]] with the per-water, per-technique and per-lure rollups.

## 2. Ask the local model about a note (QuickAdd script)

1. The script is `_scripts/ask-local-llm.js`. QuickAdd > Manage Macros > Add macro > add the script as a User Script; then add a Macro choice "Ask local model".
2. Ollama must be running. The default model is qwen3.8:27b; change `MODEL` at the top of the script.
3. It offers four modes (summarize, find gaps, trip log to bullets, free question) and inserts the answer as a callout titled "Local model answer - NOT source material, may be wrong". Check every answer before acting on it.
4. Untested inside Obsidian at the time it was written: if QuickAdd reports an error, copy the message back to Claude Code and it will fix the script.

## 2b. Ask the vault (RAG: search your notes, then answer)

1. Index once (and again after notes change): `python 99-scripts/fishing-rag/build_index.py` (add `--private` to include your trip logs; the index is written outside the vault and git, next to the pipeline workdir).
2. The bridge (`python 99-scripts/fishing-rag/server.py`, 127.0.0.1 only) starts automatically when you ask; you can also start it by hand.
3. QuickAdd macro "Fishing: ask the vault" runs `_scripts/ask-vault.js`. Ask things like "What should I throw on a tannic lake in May around docks and wood?" The answer lists owned lures and techniques with citations to your notes; "Verified" mode has a second model check each cited line.
4. Command line works too: `python 99-scripts/fishing-rag/ask.py "..."` (add `--verify`, or `--no-llm` to see what the model would be given).
5. How it decides: conditions are read from the question (keyword rules plus the model), owned lures and techniques are scored from note frontmatter (season, clarity, cover, regional fit), then the most relevant note sections are retrieved (dense bge-m3 plus keyword search) and the model answers only from those.

## 3. Task list (Tasks)

Add a QuickAdd Capture choice: capture to `9999-fishing-inventory/_private/tasks/tackle-tasks.md`, "Task" on, format `- [ ] {{VALUE}} #hooks`. The queries on [[dashboard-tasks]] group by tag.

## 4. Buttons (Commander)

Settings > Commander > Add command to the left ribbon or the status bar, and choose the QuickAdd commands above. One tap then starts a trip log or a local-model question.

## 5. Calendar and Day Planner

Trip logs are named with their date, so they sort chronologically in the file explorer. The Calendar plugin marks days that have a daily note; to see trip days there, link the trip log from that day's daily note. [**Calendar-Limit**:: Calendar only reflects daily notes, not arbitrary dated files]

## 6. Text Generator (optional)

Text Generator can talk to Ollama directly: provider "Ollama" or "OpenAI compatible", endpoint `http://localhost:11434`, model `qwen3.8:27b`. Use it for free-form drafting in your own notes. For anything that becomes part of the guide, use the pipeline below, because it checks the output.

## How the guide's AI text is made (pipeline reference)

> [!important] AI text is separate from cited text
> Cited claims are verified verbatim against their source page. AI-written text is always kept in a labelled callout and is never merged into cited claims.

- Writer: qwen3.8:27b. Judge: gemma4:26b (a different model family, so it does not mark its own homework).
- A deterministic gate rejects any number that was not in the input notes, and any regulation or named-water wording.
- Sections the judge flags are regenerated once and then dropped, never hand-edited into the note.
- Re-run after new research arrives; unchanged inputs are skipped by hash.
