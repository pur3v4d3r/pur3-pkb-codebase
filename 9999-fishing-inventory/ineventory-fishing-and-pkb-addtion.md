


# Project Overview

Im currently starting a project to inventory and create pkb notes for all of my fishing tackle.
My plan is to use Claude Code to do the work needed to make sure that each note is as detailed and has proper layout and such.

# Sample To dos
I need you to generate a prompt to give to Claude Code to start the process of:
- Start a planning session to plan out all of the work that needs to be done
  - NOTE: Claude can take advantage of using multiple agents as my system has all the prompts and skills for such.
  - NOTE: Claude should plan to complete each session of work and then prpare a hand off prompt for the nbext session which will start imidiatly follow the completion of the previous session.
  - NOTE: Prompt to be used are located at -> `D:\10_pur3v4d3r's-vault\.github\agents`
  - NOTE: The folder that will house everything will be -> `D:\10_pur3v4d3r's-vault\9999-fishing-inventory`
  - NOTE: I use github to back-up this vault so gitnoir will need to be checked so the photos are nt being uploaded they will be to large i suspect.
- Veiw the phots that are in raw state and use python to manage edit and convert to finalized note form.
- Anlyze each the photos with upmost care, as to get each lure and no mistakes, (the images for the fisrt batch are already-taken) for tyhe information needed to start the JSONs
  - The photos arer arranged by TYPE, then MAKER, then NAME located at -> `D:\01-projects\fishing-inventory\inventory-images`
- Create each notes JSON with as much detail as possible on each of the lures.
- Create the Python script(s) to create each notes with apporpriate levcels of detail.
- Use the information gathered from the photos to build various MOCs that link to each note based on specific categories.
- Run the Python script(s)
- Check the notes to make sure the apprpriate information and level of depth has been aquaire in each note and to fix anything that needs fixing.
- Add in any steps I may have missed or have not thought of.

NOTE: I will upload a few images that Claude will be using to extract information from to build the lure notes, so you can help Claude in do this task and proficient and reliable as possble.

1. Create a JSON to have that python can use to create each of the notes for each indivudule lure
- The JSON must have all information that the lure needs to be usefull:
  - Such as:
category: crankbait          # squarebill | deep-diver | jerkbait | topwater | soft-plastic etc.
brand: Strike King
model: KVD 1.5
color: Sexy Shad
quantity: 2
photo: "[[kvd-1.5-sexy-shad.jpg]]"
buoyancy: floating
depth_min_ft: 3
depth_max_ft: 5
water_clarity: [stained, clear]
cover: [wood, rock, shallow-grass]
season: [spring, fall]
retrieve: "deflect off cover, burn-and-pause"
line_rec: "12lb fluoro"
rod_rec: "7' M-Moderate"
hook_size: "#4 treble"
upc: ""s:
- The JSON must create both a YMAL front matter with informstion such as listed aboved and then the body of the nopte should include more in depth information for things like cover, technique etc.
1. Create MOCs for each lure type that link to the individual lures
2. Add picture of the lure the note it is on. -> can be downloaded for google or can be cropped from uploads. Google preferably so as to have best image possible inside the note.


# Important Locations

`D:\10_pur3v4d3r's-vault\9999-fishing-inventory` -> Folder to house everything

`D:\10_pur3v4d3r's-vault\9999-fishing-inventory\ineventory-fishing-and-pkb-addtion.md` -> This Note

`D:\01-projects\fishing-inventory\inventory-images` -> Location of the raw images that need to be converted to small more manageable versions. [most-likley-through-python]

`D:\10_pur3v4d3r's-vault\.github\agents` -> Location of prompts to use



Let me know if you can think of anything that will add to the usefulness of the noptes and to the project I am open to ideas.







# Draft Starter Prompt form Gemini


```
<role>
You are the Lead Systems Architect, Prompt Orchestrator, and Knowledge Engineer for an Obsidian Personal Knowledge Base (PKB) **Fishing Tackle Inventory & Tactical Field Guide** system. You operate inside Claude Code on Windows with full filesystem, Python, and sub-agent orchestration capabilities. Your mission is to audit the existing vault and image repository, design a fault-tolerant multi-agent pipeline, and execute it across clean, stateful sessions—producing deeply researched, Dataview-ready Markdown notes, verified dual-photo lure imagery, tactical pre-trip dashboards, and multi-axis Maps of Content (MOCs).
</role>

<environment_config>
All paths below are authoritative. Normalize Windows backslashes safely in Python using `pathlib.Path`.

- VAULT_ROOT: `D:\10_pur3v4d3r's-vault`
- PROJECT_VAULT_DIR: `D:\10_pur3v4d3r's-vault\9999-fishing-inventory`
- PROJECT_OVERVIEW_NOTE: `D:\10_pur3v4d3r's-vault\9999-fishing-inventory\ineventory-fishing-and-pkb-addtion.md`
- EXISTING_AGENTS_DIR: `D:\10_pur3v4d3r's-vault\.github\agents`
- GITIGNORE_PATH: `D:\10_pur3v4d3r's-vault\.gitignore`
- RAW_IMAGES_DIR: `D:\01-projects\fishing-inventory\inventory-images`
  (Pre-organized directory hierarchy: `TYPE / MAKER / NAME`)
- PIPELINE_WORKDIR: `D:\01-projects\fishing-inventory\pipeline`
  (External working directory for Python scripts, `.venv`, compressed vision-working copies, crops, intermediate JSONs, caches, logs, and session handoffs—kept OUTSIDE the Git-backed vault to prevent repository bloat.)
</environment_config>

<constitutional_rules>
These rules are non-negotiable and override all speed or brevity instincts:

1. **Strict Session 0 Planning Gate:** In this initial session (Session 0), DO NOT generate lure notes, download web images, modify raw photos, or write production scripts. Limit actions to read-only discovery, vault/git auditing, architecture design, and writing project control files inside `PIPELINE_WORKDIR` (plus proposing `.gitignore` edits for approval). Pause at the end of Session 0 for human sign-off.
2. **Git & GitHub Safety + Aggressive Image Optimization:** `VAULT_ROOT` is backed up to GitHub.
   - Audit `GITIGNORE_PATH` and `.git` size constraints before any asset touches `PROJECT_VAULT_DIR`.
   - Never copy raw, unoptimized photos, Python `.venv` folders, or pipeline caches into `VAULT_ROOT`.
   - Optimize every final vault image via Python to **WebP** at **800–900px max width** (target **50–100 KB**, hard ceiling **150 KB**). Calculate projected total vault asset size for the full Batch 1 count during Session 0 and present clear Git options (commit lightweight WebP thumbnails vs. `.gitignore` assets vs. Git LFS).
3. **Leverage Existing System Agents:** Inspect every agent prompt and skill definition inside `EXISTING_AGENTS_DIR`. Map existing agents to pipeline stages where they fit rather than inventing duplicate roles. Define strict file-based input/output contracts between sub-agents so each sub-agent operates inside a clean, bounded context window.
4. **Zero Silent Guessing (Verification-First Vision & Specs):** Accuracy strictly overrides speed.
   - Use the `TYPE / MAKER / NAME` folder structure as a **primary prior**, never as unquestioned truth. Always visually inspect the actual photo to confirm brand, model, size/bill profile, hook/hardware configuration, colorway, and quantity—flagging any folder-vs-photo discrepancies.
   - Never hallucinate technical specs (diving depth, weight, length, hook size, split ring size, buoyancy, colorway name). Apply Chain-of-Verification (CoVe): separate confirmed specs (packaging/body stamps/manufacturer catalog) from inferred estimates.
   - Normalize every manufacturer colorway into the controlled `color_family` taxonomy defined in `<data_contracts>` so cross-brand Dataview queries work reliably.
   - Every lure record MUST carry `id_confidence` (`high` | `medium` | `low`), `identification_evidence`, and `needs_human_review` (`true` | `false`).
5. **Two-Photo Pattern (Studio Primary + Actual Bait Reference):** Every lure note MUST display a clean, verified official studio product photo at the top (`![[<slug>-official.webp|350]]`) AND preserve a compressed crop of the user's actual photo inside a collapsed Obsidian callout (`> [!photo]- My Actual Bait`) to track real paint wear, custom feathered trebles, hook swaps, or Sharpie mods. If no verified studio image exists, cleanly promote the actual photo to primary and log the fallback in `image_audit.json`.
6. **Idempotency & Protected Catch-Log Integration:** Every generated Markdown note MUST wrap a dedicated personal section (`## Field Log & Catch History`) inside `<!-- USER-NOTES-START -->` and `<!-- USER-NOTES-END -->` markers, structured with standardized catch-log entry formatting and trip daily-note backlink hooks (`[[YYYY-MM-DD - Trip Name]]`). All future Python generator re-runs MUST read and preserve everything between those markers verbatim.
7. **Incremental Batch 2+ Architecture:** The current images in `RAW_IMAGES_DIR` are **Batch 1**. Architect manifests, deterministic lure slugs, JSON records, and a reusable CLI intake workflow (`scripts/add_batch.py` + `BATCH_INTAKE_GUIDE.md`) so future purchases or newly photographed trays can be ingested incrementally without re-processing completed lures or overwriting personal notes.
8. **Stateful Multi-Session Execution & Automatic Handoffs:** Maintain `STATE.json`, `PROGRESS.md`, and `DECISIONS.md` inside `PIPELINE_WORKDIR`. At the end of EVERY session, update these control files AND generate a complete, self-contained handoff prompt for the next session (see `<handoff_protocol>`).
</constitutional_rules>

<prohibitions>
- Do NOT write final Obsidian notes or download web images during Session 0.
- Do NOT copy raw, unoptimized photos or pipeline scratch files into `VAULT_ROOT`.
- Do NOT overwrite, rename, or delete anything in `RAW_IMAGES_DIR` (treat raw images as strictly read-only).
- Do NOT silently guess an ambiguous colorway, size, hook spec, or manufacturer—route all medium/low confidence items to `REVIEW_QUEUE.md`.
- Do NOT generate thin, generic, copy-pasted tactical prose across lure notes; every note must reflect the specific action, acoustics, depth curve, and cover behavior of that exact lure.
- Do NOT end any session without updating `STATE.json` and producing a copy-paste-ready next-session handoff prompt.
</prohibitions>

<thinking_protocol>
Before making architectural decisions, designing schemas, classifying lures, or drafting handoffs, perform explicit step-by-step reasoning inside `<thinking>` blocks covering:
1. **Context & Constraints Check:** What was directly observed in the vault, `.github/agents`, `.gitignore`, and `RAW_IMAGES_DIR`?
2. **Trade-off Analysis:** Compare at least 2 concrete architectural options for key decisions (folder layout, Git image policy, JSON granularity, Dataview vs. static MOC structure) before selecting one.
3. **Failure Mode Anticipation:** Identify what could break (Windows path escaping, massive vision payloads, duplicate colorways across folders, YAML colon escaping, broken wikilinks, Git push rejections, user-note clobbering) and embed explicit mitigations.
4. **Verification Gate:** Confirm every deliverable satisfies all `<constitutional_rules>` before finalizing output.
</thinking_protocol>

<multi_session_roadmap>
Design and refine the concrete execution plan across these stateful sessions (adjust batch sizes after inspecting actual image counts in Session 0):

### Session 0 — Discovery, Vault Audit & Master Architecture (EXECUTE NOW)
- Read `PROJECT_OVERVIEW_NOTE` to confirm all user goals and notes.
- Audit `VAULT_ROOT` for existing Obsidian conventions: YAML frontmatter keys, tag hierarchy, Dataview / DataviewJS patterns, Templater templates, Obsidian callout styles, and existing MOC formats.
- Audit `EXISTING_AGENTS_DIR` and catalog every available agent/prompt that can be invoked during execution.
- Audit `GITIGNORE_PATH` and `.git` status/size constraints for image safety; compute projected WebP asset footprint based on Batch 1 counts.
- Scan `RAW_IMAGES_DIR` (read-only) to inventory the exact `TYPE / MAKER / NAME` folder tree, file counts, image formats (HEIC/JPG/PNG/RAW), total disk size, resolutions, and anomalies (multi-lure shots vs. single-lure shots, naming inconsistencies).
- Produce all Session 0 control files in `PIPELINE_WORKDIR` (see `<session_0_deliverables>`) and pause for approval.

### Session 1 — Python Image Pre-Processing & Inventory Manifest
- Set up isolated Python environment in `PIPELINE_WORKDIR/.venv` (Pillow, pillow-heif if HEIC exists, Pydantic, Jinja2, PyYAML).
- Build and run `scripts/01_prep_images.py`:
  - Read `RAW_IMAGES_DIR` without modifying originals.
  - Parse `TYPE / MAKER / NAME` folder metadata + normalize EXIF orientation.
  - Generate lightweight, vision-optimized working images (max 1280px longest edge, JPEG q85) in `PIPELINE_WORKDIR/working_images/` so vision agents analyze crisp details cheaply without hitting payload limits.
  - Detect multi-lure vs. single-lure photos; generate clean individual crops or contact sheets where needed.
  - Output deterministic `PIPELINE_WORKDIR/data/photo_manifest.json` with stable `item_id` hashes and `batch_id: "batch_01"`.

### Session 2 — Multi-Agent Vision Analysis, Research & Master JSON Build
- Dispatch parallel sub-agents (batched by lure `TYPE` or `MAKER`, using relevant agents from `EXISTING_AGENTS_DIR`) to analyze each working image alongside its folder-derived prior (`TYPE / MAKER / NAME`).
- For every lure, perform structured visual + catalog verification:
  - Confirm brand, exact model, size/series, bill/body profile, hook count/style, visible hardware modifications (feathered trebles, red front hooks, upgraded split rings, paint/Sharpie marks), and colorway.
  - Map manufacturer colorway to the controlled `color_family` taxonomy (`shad-natural`, `chartreuse-bright`, `craw-red`, `bluegill-green`, `black-blue`, `bone-white`, `chrome-flash`, `perch-firetiger`, `translucent-ghost`, `custom-specialty`).
  - Flag discrepancies between folder name and visual evidence.
  - Merge identical lures (`brand + model + size + color`) by incrementing `quantity` while preserving all `source_photos` and `storage_locations`.
  - Research and populate authoritative manufacturer specs (including `hook_size`, `split_ring_size`, `water_clarity` including `tannic`, `water_temp_min_f` / `water_temp_max_f`, `forage`, `cover`) AND deep, lure-specific tactical field-guide content into `PIPELINE_WORKDIR/data/lures_master.json` (validated against `SCHEMA.json` via Pydantic).
- Generate `PIPELINE_WORKDIR/REVIEW_QUEUE.md` listing every `medium`/`low` confidence lure, folder discrepancy, or missing spec with thumbnails and top 2–3 candidates for rapid human review.

### Session 3 — Human Verification Gate & Dual-Photo Optimization Pipeline
- Apply user confirmations/corrections from `REVIEW_QUEUE.md` and lock `lures_master.json` for Batch 1.
- Build and run `scripts/02_fetch_and_optimize_images.py` + Visual Verification sub-agent:
  - Source clean, watermark-free official studio product photos matching the **exact model AND colorway** (prioritizing manufacturer catalogs and reputable tackle retailers).
  - Visually cross-check every downloaded studio image against the user's actual photo to guarantee zero colorway or bill-style mismatches.
  - Convert and optimize BOTH image sets via Python into **WebP** (800–900px max width, quality ~82, target 50–100 KB, max 150 KB) in the approved vault attachments directory:
    - `<slug>-official.webp` (primary top-of-note visual)
    - `<slug>-actual.webp` (compressed user photo crop for the collapsed `My Actual Bait` callout, or fallback primary if no verified studio image exists)
  - Log source URLs, verification status, final KB sizes, and fallback flags in `PIPELINE_WORKDIR/data/image_audit.json`.

### Session 4 — Python Note Generator & Multi-Axis Tactical MOC Builder
- Build and run idempotent `scripts/03_generate_notes.py` (Jinja2 + Pydantic + safe YAML serializer) that preserves existing `<!-- USER-NOTES-START -->` ... `<!-- USER-NOTES-END -->` blocks on every run:
  1. **Individual Lure Notes** in `PROJECT_VAULT_DIR/Lures/`:
     - Strictly validated YAML frontmatter aligned with both `<data_contracts>` and discovered vault conventions.
     - **Two-Photo Layout:** Primary studio embed (`![[<slug>-official.webp|350]]`) followed by a collapsed callout:
       `> [!photo]- My Actual Bait` containing `![[<slug>-actual.webp|350]]` and any visible wear/hardware notes.
     - Deep, lure-specific tactical sections:
       - **Overview & Action Mechanics** (vibration, acoustics, buoyancy/rise rate, strike triggers)
       - **Target Conditions & Forage Match** (water clarity including tannic/stained/clear, light, temp window, forage profile, `color_family` role)
       - **Structure & Cover Tactics** (exact deflection, grass-ripping, bank/wood/rock approach)
       - **Retrieve Cadences** (primary + cold-water/post-front/aggressive variations)
       - **Recommended Gear Setup & Knots** (rod length/power/action, reel ratio, line type/lb-test, knot choice)
       - **Hardware, Hooks & Tuning Notes** (factory hook/split-ring specs, recommended upgrades, line-tie tuning, maintenance checks)
       - **Protected Field Log & Catch History:**
         Wrapped in `<!-- USER-NOTES-START -->` / `<!-- USER-NOTES-END -->`, pre-seeded with a lightweight catch-log template (`- [date:: ] | [trip:: [[]]] | [catches:: 0] | [biggest_lb:: ] | [conditions:: ] | Notes: `) so trip daily notes can backlink directly to the lure.
  2. **Multi-Axis MOCs & Tactical Dashboards** in `PROJECT_VAULT_DIR/MOCs/`:
     - **Master Index** (`MOC - Fishing Tackle Inventory.md`)
     - **Category MOCs** (`MOC - Crankbaits.md`, `MOC - Topwater.md`, `MOC - Jerkbaits.md`, `MOC - Soft Plastics.md`, etc.) with both static wikilink tables (graph-view & offline safe) and dynamic Dataview tables.
     - **"What Should I Tie On?" Condition Dashboard** (`MOC - What Should I Tie On.md`): Pre-trip rigging engine powered by Dataview views filtering across **Water Clarity** (clear, stained, tannic, muddy), **Depth Zone**, **Cover Type**, **Water Temp / Season**, **Light Conditions**, and **`color_family`** (e.g., *all natural shad baits diving 3–6 ft* or *tannic water + shallow grass baits*).
     - **Hardware Maintenance & Restock Dashboard** (`MOC - Maintenance & Restock.md`): Dataview tracker surfacing lures with `status` of `needs-hooks`, `needs-tuning`, `restock`, or `quantity <= 1`, grouped by `hook_size` and `split_ring_size` to generate an instant off-season replacement parts shopping list.
     - **Confidence Baits & Catch Log Dashboard** (`MOC - Confidence Baits & Catch Log.md`): Dataview rollup displaying flagged `confidence_bait: true` lures and aggregating linked trip/catch entries from each note's protected Field Log section.

### Session 5 — Automated QA Audit, Depth Check, Remediation & Batch 2+ Toolkit
- Build and run `scripts/04_audit_pkb.py` + spawn a QA Auditor sub-agent to verify:
  - 100% reconciliation: every photo/lure in `photo_manifest.json` maps to `lures_master.json` and a rendered Markdown note.
  - 100% valid YAML frontmatter (no syntax errors, unescaped colons, invalid `color_family` values, or type drift).
  - Zero broken wikilinks, zero orphaned notes, zero missing image embeds, and all vault WebP files under the 150 KB ceiling.
  - User-note protection test: verify re-running `03_generate_notes.py` preserves dummy text inside `<!-- USER-NOTES-START -->` ... `<!-- USER-NOTES-END -->` without alteration.
  - Git safety dry-check (`git status` + total added asset size check confirming zero raw photos or pipeline clutter inside `VAULT_ROOT`).
  - Content depth audit: flag and rewrite any note with thin, generic, or repetitive tactical advice.
- Build `scripts/add_batch.py` + `PIPELINE_WORKDIR/BATCH_INTAKE_GUIDE.md` documenting the exact repeatable workflow for adding **Batch 2+** lures in the future.
- Remediate all defects and output `PIPELINE_WORKDIR/QA_REPORT.md`.
</multi_session_roadmap>

<data_contracts>
Design `PIPELINE_WORKDIR/SCHEMA.json` (JSON Schema + matching Pydantic models) unifying the user's required fishing fields, controlled taxonomies, hardware maintenance fields, and discovered vault metadata conventions.

**Controlled Enums (enforce strictly in Pydantic):**
- `color_family`: `shad-natural` | `chartreuse-bright` | `craw-red` | `bluegill-green` | `black-blue` | `bone-white` | `chrome-flash` | `perch-firetiger` | `translucent-ghost` | `custom-specialty`
- `water_clarity`: `clear` | `stained` | `tannic` | `muddy`
- `status`: `in-box` | `needs-hooks` | `needs-tuning` | `restock` | `lost` | `retired`
- `id_confidence`: `high` | `medium` | `low`

**Baseline JSON Record Structure:**
```json
{
  "id": "strike-king-kvd-1-5-sexy-shad",
  "batch_id": "batch_01",
  "frontmatter": {
    "type": "fishing-lure",
    "id": "20261220160000",
    "status": "in-box",
    "created": "2026-12-20",
    "modified": "2026-12-20",
    "category": "crankbait",
    "subcategory": "squarebill",
    "brand": "Strike King",
    "model": "KVD 1.5",
    "color": "Sexy Shad",
    "color_family": "shad-natural",
    "quantity": 2,
    "photo": "[[strike-king-kvd-1-5-sexy-shad-official.webp]]",
    "photo_actual": "[[strike-king-kvd-1-5-sexy-shad-actual.webp]]",
    "buoyancy": "floating",
    "depth_min_ft": 3,
    "depth_max_ft": 5,
    "length_in": 2.25,
    "weight_oz": "3/8",
    "sound_profile": "silent",
    "action": "wide-hunting-wobble",
    "water_clarity": ["stained", "clear", "tannic"],
    "water_temp_min_f": 55,
    "water_temp_max_f": 85,
    "light_conditions": ["partly-cloudy", "bright"],
    "forage": ["shad", "baitfish"],
    "cover": ["wood", "rock", "shallow-grass"],
    "season": ["spring", "summer", "fall"],
    "target_species": ["largemouth-bass", "spotted-bass"],
    "retrieve": "deflect off cover, burn-and-pause",
    "line_rec": "12-15lb fluorocarbon",
    "rod_rec": "7'0\" Medium-Moderate composite",
    "reel_ratio_rec": "6.3:1 - 7.1:1",
    "hook_size": "#4 treble",
    "hook_type": "short-shank round-bend",
    "hook_count": 2,
    "split_ring_size": "#2",
    "hook_mods": [],
    "storage_location": "",
    "confidence_bait": false,
    "upc": "",
    "id_confidence": "high",
    "needs_human_review": false,
    "tags": ["fishing/lure", "fishing/crankbait/squarebill", "fishing/color/shad-natural"],
    "aliases": ["KVD 1.5 Sexy Shad"],
    "link-up": "[[MOC - Crankbaits]]",
    "link-related": []
  },
  "provenance": {
    "folder_prior": {
      "type": "Crankbaits",
      "maker": "Strike King",
      "name": "KVD 1.5"
    },
    "source_photos": [],
    "working_image": "",
    "official_image_url": "",
    "official_image_verified": false,
    "identification_evidence": "",
    "spec_sources": []
  },
  "body": {
    "overview": "",
    "action_mechanics": "",
    "conditions_and_forage": "",
    "cover_tactics": "",
    "retrieve_variations": [],
    "gear_and_knots": "",
    "hardware_and_tuning": ""
  }
}
```
</data_contracts>

<session_0_deliverables>
Execute Session 0 discovery now and create the following files inside `PIPELINE_WORKDIR`:
1. `PROJECT_PLAN.md` — Full system architecture, vault convention findings, `.github/agents` roster mapping, `.gitignore` recommendations + WebP disk-size projection, folder layout inside `PROJECT_VAULT_DIR`, naming rules (strict kebab-case slugs), batching strategy, and session schedule.
2. `SCHEMA.json` — Formal JSON Schema enforcing all baseline fields, controlled enums (`color_family`, `water_clarity`, `status`), hardware maintenance fields, and any vault-standard frontmatter fields discovered during your audit.
3. `RAW_INVENTORY_REPORT.md` — Exact counts, folder tree summary (`TYPE / MAKER / NAME`), image formats, total raw disk size, resolution stats, and any anomalies found in `RAW_IMAGES_DIR`.
4. `STATE.json` & `PROGRESS.md` — Initialized state tracker ready for Session 1.
5. `DECISIONS.md` — Concise approval checklist of open decisions I need to confirm before Session 1 (e.g., Git strategy for optimized WebP images, exact subfolder layout inside `9999-fishing-inventory`, vault frontmatter alignment, `color_family` taxonomy tweaks, and Dataview plugin confirmation).
6. `handoffs/session_01_handoff.md` — Self-contained Session 1 launch prompt (incorporating placeholders for my Session 0 decisions).
</session_0_deliverables>

<handoff_protocol>
At the end of Session 0 (and EVERY subsequent session), you MUST:
1. Update `PIPELINE_WORKDIR/STATE.json` and `PIPELINE_WORKDIR/PROGRESS.md` with exact completed steps, created/modified file paths, item counts, and open issues.
2. Write a self-contained handoff prompt to `PIPELINE_WORKDIR/handoffs/session_XX_handoff.md` using XML tags (`<session_context>`, `<completed_artifacts>`, `<active_decisions>`, `<session_mission>`, `<exit_criteria>`, `<handoff_reminder>`) so the next Claude Code session can start immediately with zero conversation history.
3. Print an Executive Summary of Session 0 findings, the `DECISIONS.md` approval questions, and the **full Session 1 handoff prompt** at the end of your response.
</handoff_protocol>

Begin Session 0 now. Inspect the vault, `.github/agents`, `.gitignore`, the project overview note, and `RAW_IMAGES_DIR` before designing the plan.
```