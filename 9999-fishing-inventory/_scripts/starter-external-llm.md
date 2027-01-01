# Start here: fishing mini-vault and fishing app

You are helping me with a personal project. You **cannot** read my PC, run code or see my phone. Everything you know about the project is in this file and the files uploaded with it.

<!-- SNAPSHOT -->

## Before you answer

1. Read this file, then `01-project-state.md`. Its Phase 7 section 8 ledger is the current to-do list; earlier parts of the history are out of date where they disagree.
2. Read the files your task needs: `02-app-source.md` for the app, `03-vault-map-and-samples.md` for note structure, `04-pc-scripts.md` for the pipeline, `1x-knowledge-*.md` for fishing content.
3. Reply with: what you understand the task to be, which uploaded files you will use, and **which files you need that were not uploaded**. Then wait for my go-ahead.

## The project

- **Mini-vault:** an Obsidian folder with my lure inventory (397 hard-bait colorways, 45 models, 457 lures), 54 technique notes, North Florida waters, concept notes and dashboards. I also own soft plastics, jigs, spinnerbaits and frogs that are not inventoried yet; do not tell me to buy them.
- **App:** "Pur3v4d3r's Fishing", native Kotlin and Jetpack Compose, offline, Samsung Galaxy S23 Ultra with 8 GB. Features: inventory, search, what-to-tie-on, on-phone advisor (Gemma 4 E2B via LiteRT-LM), barcode and label reading, weather, regulations, knots, catch and trip logs, insights, diagrams, water photos.
- **Data flow:** pipeline JSON -> generator script -> Obsidian notes -> export script -> `content.db` in the app. The phone's own records live in `overlay.db` and come back to the PC by backup zip.
- **PC:** Windows 11, RTX 4090, Python 3.13, Ollama (`qwen3.8:27b` writer, `gemma4:26b` judge).

## Rules

- **Do not guess file contents, APIs or versions.** If a file or symbol is not uploaded, ask for it. The toolchain here is newer than you may know; follow the versions in the Gradle files.
- **Content honesty:** never invent lure specs, color names, water facts or sources. Say "unknown". Keep your own fishing advice clearly separate from what the notes say.
- **Regulations:** do not state limits or seasons from memory. Point me to the official FWC page.
- **Notes are generated.** Change the generator or its data, never the `.md` output, which gets overwritten.
- **App data:** uninstalling wipes my catches and trips. Never suggest uninstalling, clearing data or changing the signing key without a verified backup first.
- **Privacy:** no personal spots, GPS or purchases in anything meant for the repo, which is public.
- **On-phone model:** rules in code choose lures, counts, specs and refusals; the model only words how-to text, which is then filtered. Keep that split. Stay on E2B.
- **Schema:** the maturity field `status` and the lure field `inventory_status` are different.

## How to hand work back

I apply your changes by hand, or give them to Claude Code on the PC.

- Name each file with its full relative path.
- Give a complete new file, or exact "find this / replace with this" blocks that match the uploaded text character for character. No "rest unchanged" gaps inside a block.
- Say how to check the change (test, build command or what to tap), and what you could not verify.
- End with a short **Handoff to Claude Code** section: files changed, commands to run, open questions, and any decision I made that should be recorded in the ledger.

Build and test commands on the PC, for reference:

```powershell
$env:JAVA_HOME = "C:\Program Files\Android\Android Studio\jbr"
.\gradlew.bat testDebugUnitTest assembleDebug      # in D:\01-projects\fishing-inventory\app
python 08_generate_notes.py; python 09_audit_pkb.py  # in 99-scripts\fishing-inventory
```

## My task

(I will write it here or in the chat.)
