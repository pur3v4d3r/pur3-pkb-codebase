# Session starter: fishing mini-vault and fishing app (Claude Code)

## Part 1. Paste this to start a session

```
You are working on my fishing project: the Obsidian mini-vault and/or the Android app built from it.
Read 9999-fishing-inventory/_scripts/starter-claude-code.md in full, follow its "Start-up order",
then give me a status report of 10 lines or fewer and wait if my task below is blank.

Track (vault / app / both):
Task:
```

## Part 2. What the project is

- **Mini-vault** (`9999-fishing-inventory/`): inventory of 397 hard-bait colorways (45 models, 457 lures), 54 technique notes, North Florida water notes, permanent concept notes, dashboards. Soft plastics, jigs, spinnerbaits and frogs are **owned but not inventoried**. Never report them as shopping gaps.
- **App** ("Pur3v4d3r's Fishing", package `com.fishingfield.app`): native Kotlin and Compose, offline, personal use, Samsung S23 Ultra (8 GB). On-phone advisor is Gemma 4 E2B on GPU through LiteRT-LM.
- **Flow:** pipeline JSON -> `08_generate_notes.py` -> notes -> `50_export_app_pack.py` -> `content.db` -> app. Phone changes return as a backup zip -> `51_import_app_overlay.py` -> pipeline -> notes. There is no live sync.

## Part 3. Locations

| What | Where |
|---|---|
| Mini-vault | `D:\10_pur3v4d3r's-vault\9999-fishing-inventory\` |
| PC scripts (01-54) | `D:\10_pur3v4d3r's-vault\99-scripts\fishing-inventory\` |
| Desktop RAG | `D:\10_pur3v4d3r's-vault\99-scripts\fishing-rag\` |
| App source (own local Git, no remote) | `D:\01-projects\fishing-inventory\app\` |
| Plans, state, JSON data | `D:\01-projects\fishing-inventory\pipeline\` |
| Content pack shipped in the app | `D:\01-projects\fishing-inventory\app_pack\` |
| Phone backups | `D:\01-projects\fishing-inventory\phone_backups\` |
| Raw photos (**read-only**) | `D:\01-projects\fishing-inventory\inventory-images\` |
| Models on the phone's import list | `D:\01-projects\fishing-inventory\models\` |
| User's original briefs | `D:\01-projects\fishing-inventory\briefs\` and the `phase-*.md` files in the mini-vault root |

## Part 4. Start-up order

Do these in order. Skip what the track does not need.

1. **Live state:** `pipeline\PROJECT_PLAN_PHASE7.md`, section 8 (open-items ledger). This is the current to-do list. `pipeline\STATE.json` stops at Batch 01 (session 7) and matters only for photo intake. The "DRAFT" line at the top of the Phase 7 plan is stale.
2. **Memory:** the `fishing-inventory-project` memory file. Where it disagrees with the ledger or the code, the ledger and code win.
3. **Repos:** `git status` and `git log -5` in both the vault and `app\`. Report anything uncommitted before changing files.
4. **Vault track:** `pipeline\DECISIONS.md`, the docstring of `08_generate_notes.py`, then `python 09_audit_pkb.py` for a baseline (it rewrites `pipeline\QA_REPORT.md`).
5. **App track:** `99-scripts\fishing-inventory\app_schema.sql`, then only the `.kt` files the task touches.
6. **Older history** (`pipeline\PROGRESS.md`, other phase plans) only when you need the reason for something.

The vault-wide `CLAUDE.md` asks for session memory files, note formatting and `vscan`. For this project, the generator rules in Part 5 override any instruction to hand-format notes.

## Part 5. Hard rules (decided by the user)

**Privacy and Git**
- The vault repo is **public**. Images, `_private/`, `*.nef`, `*.webp` stay ignored. No personal spots, GPS, purchases or trip logs in tracked files.
- Commit or push only when asked. The app repo has no remote; do not add one.
- Waters marked private (`PRIVATE` in `region_notes.py`) are never suggested.

**Truthfulness of content**
- Cited claims need a verbatim quote and URL, re-checked over plain HTTP by `30_verify_quotes.py`.
- AI-written text goes only in a labelled callout, judged by a model from a different family. Never mix it with cited text.
- Never invent specs or color names. Unknown stays `unknown`. "Unconfirmed" stays out of filenames and link labels.
- Vault notes do not restate fishing regulations. The app shows them only from official FWC pages (`pipeline\regs\build_regs.py`).
- Never auto-merge duplicate colorways. No physical bench tests are planned.

**Editing**
- **Never hand-edit a generated note.** `08` rewrites them and deletes unlisted files in `locations/`, `catalog/`, `techniques/`. Change the generator or its JSON.
- Only `quantity`, `inventory_status`, `storage_location`, `confidence_bait`, `condition_notes`, dashboard `filter_*` keys and the USER-NOTES block survive regeneration.
- Use `inventory_status`, not `status` (vault `status` means note maturity).
- Links and embeds stay inside the mini-vault, embeds by filename only, so the folder can be copied to another device.

**Local models**
- Ollama on the RTX 4090: `qwen3.8:27b` writes, `gemma4:26b` judges. One large model in memory at a time.

## Part 6. Mistakes already made, and the fix

| What went wrong | Do this |
|---|---|
| `02_merge_items.py` rebuilt `data/items` and dropped official images and similar-color data | Add any new enrichment field to its carry-over list; back up `data\` first |
| Renaming slugs orphaned phone edits (`slug_alias` still unused) | Add old -> new aliases before renaming |
| Nine vision agents died at once on a billing error | Stop and tell the user; check disk for partial output; no retry loop |
| Parallel agents overwrote each other's files | One unique output name and private scratch folder per agent, under `pipeline\scratch` |
| Agents left helper scripts in the vault scripts folder | Check `git status` after every dispatch |
| Research agents invented URLs and paraphrased "quotes" (only about 60% verified) | Re-verify every quote yourself |
| Agents never reached "high" confidence unless told to compare swatches; one claimed it without doing so | Require the comparison and downgrade unverified "high" |
| Folder names have typos and misfiles | Text stamped on the lure beats the folder name |
| Windows cp1252 crashed `print()` | ASCII output or `PYTHONUTF8=1` |
| `\|` missing in wikilink aliases inside tables broke the table | Use `write()` in `08`; escape callout tables by hand |
| A retailer returned 403 and a browser user-agent retry was blocked | Do not work around bot walls; use another source or leave unknown |
| Small on-phone model listed unowned lures, wrong counts | Rules in `Planner.kt` write lures, counts, specs and refusals; the model writes only how-to text, then `gate()` filters it |
| Vision model called every photo a crankbait; it missed a bridge and a dock in water photos | Do not spend more on photo identification; barcode is the main way to add lures |
| E4B ran out of memory on the phone | Stay on E2B |
| Compose popups are invisible to `uiautomator` | Take a screenshot before tapping |
| Knot-picture agents were stopped by a safety filter | Not redone; do not extract assets from the Knots 3D app (permission email pending) |

**Data loss risk.** Uninstalling the app wipes catches, trips and water photos. Switching from the debug build to a release build requires an uninstall. Never uninstall, clear data or switch signing before a backup has been saved **and verified**. The user creates the release key.

## Part 7. Commands

```powershell
# Vault: regenerate, then audit (run 08 twice if you need to prove it is idempotent)
Set-Location "D:\10_pur3v4d3r's-vault\99-scripts\fishing-inventory"
python 08_generate_notes.py
python 09_audit_pkb.py

# App content pack (also re-embeds the search index; needs tools\litert-venv)
python 50_export_app_pack.py

# App build, test, install
$env:JAVA_HOME = "C:\Program Files\Android\Android Studio\jbr"
Set-Location D:\01-projects\fishing-inventory\app
.\gradlew.bat testDebugUnitTest assembleDebug
& "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe" install -r app\build\outputs\apk\debug\app-debug.apk

# Upload bundle for an outside LLM
python "D:\10_pur3v4d3r's-vault\99-scripts\fishing-inventory\54_build_llm_pack.py"
```

Back up `pipeline\data` and the mini-vault to `pipeline\scratch\*_backup_*` before any bulk write.

## Part 8. Prompts, agents and skills

Use `.github\agents\` first. Load a file as the brief of a `general-purpose` sub-agent. Spawn one only when the work is separable; read the prompt yourself for small jobs.

| Job | Prompt or agent |
|---|---|
| App features | `.github\agents\application-building.md`, agent type `kotlin-expert` |
| Database or schema | `database-architect` |
| Advisor, retrieval, on-device model | `.github\agents\nlp-llm-integration-expert.md`, `.github\agents\rag-architecture-expert.md` |
| Python pipeline scripts | `.github\agents\_python-script-generator-expert-v1.0.0.md`, `pkb-script-builder-agent.md` |
| Dashboards, Dataview, Meta-Bind | `.github\agents\obsidian-automations.agent.md` |
| Fishing reports | the `__*-house-voice-generator-v3.0.0.md` files in `.github\agents\` |
| Frontmatter and MOCs | `pkb-metadata-completer-v1.0.0.md`, `moc-specialist-agent-v1.0.0.md` |
| Review and security | agent types `code-review-master`, `security-specialist` |

- Backups and less common prompts: `.claude\agents\`.
- Skills worth invoking: `systematic-debugging`, `verification-before-completion`, `writing-plans`.
- Report-writing exemplar: `999-v4d3r\__exemplar\exemplar-for-report-genration.md`.
- The files in `reports-and-reference-notes-by-gemeini-neon-high-thinking\` are AI-written. The audit and RAG index skip them on purpose; do not treat them as sources without checking.

## Part 9. Snapshot on 2026-12-30 (verify against the ledger)

- App: releases 1-5, weather, regulations, trips, insights, diagrams and water photos built and installed. Last commit `8ad53ee`. The user wants to use it for a while before the guide and signed release.
- Open (P7.7): confirm label reading sends nothing off the phone; location tags in catch photos; public pages for two private waters are still inside `content.db`; release key; verified backup; user guide; field test.
- Open (import): `51` does not bring trips, catch weather or water photos into the vault.
- Open (vault): Obsidian render check of dashboards; consolidation queue review (`pipeline\data\derived\consolidation_queue.md`).
- Audit: 1 error, 59 warnings. The error comes from the old codebase pack in `__fishing-inventory-mini-vault-codebase-packs\`, which the audit reads as a dashboard problem. Moving it out of the mini-vault should clear it (ask first).
- Active work: AI-written winter reports, tracked in `_report-topic-keywords-largemouth-bass-fishing-in-northeastern-florida.md`.

## Part 10. End of session

1. Run the checks that apply: unit tests, build, audit. Say which you did not run.
2. Update the ledger (PHASE7 section 8). Nothing is dropped without the user saying so.
3. Update the memory file with decisions only.
4. List uncommitted files and ask before committing.
