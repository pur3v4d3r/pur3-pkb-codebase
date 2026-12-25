---
type: guide
tags:
- fishing
- guide
aliases:
- Using the AI and QuickAdd features
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-fishing-tackle-inventory]]'
link-related:
- '[[guide-plugin-workflows]]'
- '[[dashboard-trips]]'
---
# How to use the AI and QuickAdd features

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. Setup and wiring: [[guide-plugin-workflows|Plugin workflows]]. Related: [[dashboard-trips|Trip logs]], [[dashboard-charts|Charts]], [[dashboard-tasks|Tackle tasks]], [[dashboard-tie-on|What should I tie on]], [[moc-fishing-techniques|Fishing Techniques]].

> [!abstract] What you can do
> Four QuickAdd commands start everything. Press `Ctrl+P`, type `QuickAdd`, and pick one:
> - **Fishing: ask the vault** - ask a fishing question; the answer comes from your own notes, with sources.
> - **Fishing: ask local model** - summarize or question the note you have open.
> - **Fishing: trip log** - a guided form that files a private trip log.
> - **Fishing: tackle task** - drop a to-do (hooks, photos, restock) into your task list.

> [!warning] Read this first: AI answers are drafts
> Local models make mistakes. Every AI answer is inserted as a callout labelled "may be wrong". Cited text in the guide (with a source link and a verified quote) is different from AI text; never treat AI text as a source. Check the cited notes before you spend money or change a rig because of an answer.

<!-- VISUALS-START -->
## Visual summary

### At a glance

```text
AI & QUICKADD FOR BASS ANGLERS
│
├── Ask the vault
│   ├── Ask questions with conditions like month, clarity, cover
│   └── Use Fast for brainstorming or Verified to check citations
│
├── Local model notes
│   ├── Summarize the open note into six key bullets
│   └── Find gaps or convert trip logs into action bullets
│
└── Trip logs & tasks
    ├── Log water, clarity, and best lures in a private folder
    └── Create tackle tasks tagged for hooks, photos, or restock
```

*AI-summarised from this guide and checked by a second model.*
<!-- VISUALS-END -->

## 1. Ask the vault

**The helper starts itself.** The first time you ask, QuickAdd launches `99-scripts/fishing-rag/server.py` in the background (it listens on your PC only), waits for it to load the index (10-30 seconds), then sends your question. It shuts itself down after 3 hours without a question. Ollama must also be running; if the local model app is open, it is. To start it by hand instead, run `python 99-scripts/fishing-rag/server.py` in a terminal.

**Then in Obsidian:** open any note, run **Fishing: ask the vault**, type your question, and choose **Fast** or **Verified**. The answer lands at your cursor as a callout.

### Questions that work well

- What should I throw on a tannic lake in May around docks and wood?
- Best way to fish a squarebill around stumps in stained water in the fall?
- It is January, clear water, cold front. What is in my box that fits, and how do I fish it?
- Which of my lures work in grass edges when the water is stained?
- What do I do when bass follow a jerkbait but will not bite?

Put the **conditions** in the question: month or season, water clarity (clear, stained, tannic), and cover (docks, wood, stumps, grass, points, ledges, riprap). The helper reads those words, scores the lures you own against them, and then looks up the matching sections of your notes. If you leave out the month it assumes today's season and says so in the answer.

### What the answer contains

1. **Best picks** - owned lures by exact name with how many you own, plus techniques, each with citation numbers like [3].
2. **How to fish it**, **Backup plan**, **Gaps** (what your notes do not say) and an optional **My judgment** (not from your notes).
3. **Sources** - the notes behind the numbers, as links. Click them.

### Fast or Verified?

- **Fast** is one model call (it can take a minute or two, longer if the GPU is busy). Good for brainstorming.
- **Verified** adds a second, different model that checks each cited line against the note it cites. Lines it doubts get "(check: citation may not support this)" at the end, and a flags line appears under the answer. Use it before you act on an answer. In testing it caught a real error (a "Silent" squarebill described as noisy).

### What it can and cannot do

- Your photographed inventory is hard baits (crankbaits, lipless, jerkbaits, topwater), so "owned" picks come from those. Soft plastics, jigs, spinnerbaits and frogs show up as techniques and catalog notes, not as counts.
- It only knows what is in the notes. If something is missing, the Gaps section says so; that is your cue to add or research it.
- It never gives regulations or limits. Check the current FWC rules yourself.

### Keeping it current

After notes change (new lures, a regenerated vault, new research), rebuild the search index: `python 99-scripts/fishing-rag/build_index.py` (takes a few minutes), then restart the helper. Add `--private` to include your own trip logs so answers can use what worked for you; that index stays on your PC.

## 2. Ask the local model about the open note

Run **Fishing: ask local model**. Pick one mode:

- **Summarize this note** - six bullets.
- **Find gaps** - up to eight questions the note leaves open; handy for deciding what to research next.
- **Trip log to bullets** - turns a rough trip log into "what worked / what did not / verify next".
- **Ask my own question** - free text about the open note.

It reads only the open note (first 14,000 characters). This one does not need the helper, only Ollama.

## 3. Log a trip

1. Run **Fishing: trip log**.
2. Pick the water (or choose "type other water" and type it), clarity, and time of day.
3. Type water temperature, fish caught, biggest fish; pick lures and techniques from your own notes (pick one at a time, choose "(done)" when finished), then the best lure and best technique.
4. The log is created in the private trips folder, named with the date and water, and opens ready for notes under Conditions, What worked, What did not, and Verify next trip.

Fill in wind and weather in the properties if you want them in the dashboards. Open [[dashboard-trips]] to see fish per water, per clarity, per month, per lure and per technique. Trip logs are private and never go to git.

## 4. Tackle tasks

Run **Fishing: tackle task**, type the task, done. It is saved with the `#hooks` tag by default. Edit the line to use `#photo` or `#restock` instead, or add a due date with the calendar emoji and a date. [[dashboard-tasks]] groups them: due or overdue, hooks and rings, photos and identification, restock ideas, and recently done. A restock idea is only a note to self; the shopping list lives in [[dashboard-shopping-gaps|Shopping gaps]].

## 5. Charts

Open [[dashboard-charts]] for models by category, colorways by color family, depth knowledge, buoyancy, techniques by family and models per season. These are counts from your notes, not fish behavior.

## 6. From the command line (optional)

- `python 99-scripts/fishing-rag/ask.py "your question"` - same answer without Obsidian.
- Add `--verify` for the citation check, `--no-llm` to see the conditions it read, the shortlist and the note sections it would give the model (good for understanding why it picked something).
- `--model qwen3:8b-q4_K_M` uses a smaller, faster model; answers are shorter and less careful.

## 7. When something goes wrong

| What you see | Likely cause | Fix |
|---|---|---|
| "Vault helper did not start" | the helper could not launch (index not built, or Python problem) | run `python 99-scripts/fishing-rag/server.py` in a terminal and read the error; build the index first if needed |
| Long wait, then nothing | Ollama busy or model loading; another long job using the GPU | wait, or retry after the other job ends; try the smaller model in the command line |
| "Empty answer from the model" | model returned nothing | run it again; shorten the question |
| Answer mentions a lure you do not own | it can name catalog or technique notes | check the "owned" number in the pick |
| Citation looks wrong | model mis-cited | use Verified; open the source link |
| QuickAdd command missing | QuickAdd settings reset | see [[guide-plugin-workflows]] for how to rebuild the choices |
| Charts empty, text shows instead | Charts plugin off | Settings > Community plugins > enable Charts |
| Tasks show as plain code | Tasks plugin off | enable Tasks |

## 8. How the guide's AI text is kept honest

- Cited claims carry a source link and a quote that was checked word for word against the page.
- AI-written sections are generated by one local model and checked by a different one; sections the checker doubts are dropped. They always sit in a callout labelled "AI-generated - NOT source material".
- A script blocks numbers that were not in the input and any regulation wording.
- None of this replaces your own notes from the water. Update the model notes and trip logs after you fish; that is the most reliable information in the system.
