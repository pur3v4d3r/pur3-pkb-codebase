# CREATING A COLLECTION OF APPLICATION PROTOCOLS FOR NORTHEASTERN FLORIDA LARGEMOUTH BASS FISHING
## GOAL
- I want to create a collection of protocols, guidence, decsion trees, sops, etc. for Northeastern Florida Largemouth Bass fishing [multiple-for-each-lure-type-and-technique].
- This is for both my Mini-Vault and will be entered into my Fishing Application for my smartphone.
- I have a 4090, plenty of RAM, and a i9-1400k CPU -> We can use local models.

## SESSION STARTER PROMPT / INFORMATION
````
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

````




## NOTES
- I have a 4090 GPU, pletly of RAM and a 19-1400k CPU, so we can use local models, you can create SEED JSONS for the local model to create from [so-the-information-is-good-to-go]
- Each techniques MUST have in depth coverage, meaning multiple different guides / walkthroughs / descion-trees / sops / protocols / etc. for fishing for Northeastern Florida Largemouth Bass. [usually-from-a-kayak]
- You will need PLAN OUT everything before begining as there are alot of baits and techniques to cover.
- This information will be eventually insertted into the Fishing Application Project I have, so that it can be used effectivley on / at the water.

# LURES AND TECHNIQUES
## LURES
### Crankbait
- [ ] Squarebill Crankbait
- [ ] Lipless Crankbait
- [ ] Medium Diving Crankbait
- [ ] Deep Diving Crankbait
- [ ] Flat-Sided Crankbait
- [ ] Shad Pattern Crankbait
- [ ] Bluegill Pattern Crankbait

### Jigs
- [ ] Swim Jig
- [ ] Football Jig
- [ ] Finesse Jig
- [ ] Casting Jig
- [ ] Structure Jig
- [ ] Hack Attack Jig
- [ ] Chatterbait (Bladed Jig)
- [ ] Punching Jig
- [ ] Flipping Jig
- [ ] Arkie Jig
- [ ] Grass Jig
- [ ] Skipping Jig
- [ ] Jig Trailers
- [ ] Jig Skirt Colors

### Jerkbait
- [ ] Vision 110
- [ ] SP Pointer
- [ ] Suspending Jerkbait
- [ ] Floating Jerkbait
- [ ] Sinking Jerkbait
- [ ] Shallow Jerkbait
- [ ] Deep Diving Jerkbait
- [ ] Soft Jerkbait (Fluke)

### Topwater
- [ ] Hollow Body Frog
- [ ] Popping Frog
- [ ] Walking Bait
- [ ] Popper
- [ ] Buzzbait
- [ ] Wake Bait
- [ ] Weightless Fluke on Top

### Swimbait / Glidebait
- [ ] Paddle Tail Swimbait
- [ ] Weighted Hook Swimbait
- [ ] Swimbait on a Jighead
- [ ] Glide Bait

### Spinnerbaits and Bladed Baits
- [ ] Spinnerbait
- [ ] Colorado Blade Spinnerbait
- [ ] Willow Blade Spinnerbait
- [ ] Night Spinnerbait
- [ ] Buzz Bait

### Soft Plastic Baits
- [ ] Senko Style Stickbait
- [ ] Ribbon Tail Worm
- [ ] Speed Worm
- [ ] Finesse Worm
- [ ] Trick Worm
- [ ] Creature Bait
- [ ] Crawfish Imitation
- [ ] Beaver Style Bait
- [ ] Lizard
- [ ] Grub
- [ ] Fluke
- [ ] Soft Plastic Color Selection


## TECHNIQUES
### Worms and Creature Baits
- [ ] Texas Rig
- [ ] Dead Sticking
- [ ] Wacky Worm
- [ ] Shaky Head
- [ ] Weightless Texas Rig
- [ ] Carolina Rig
- [ ] Drop Shot
- [ ] Neko Rig
- [ ] Ned Rig
- [ ] Punch Rig
- [ ] Flipping
- [ ] Pitching
- [ ] Skipping Docks
- [ ] Swimming a Worm

### Crankbaits
- [ ] Deflecting off Cover
- [ ] Ripping from Grass
- [ ] Burning
- [ ] Stop and Go
- [ ] Slow Rolling
- [ ] Long Lining (Trolling from a Kayak)
- [ ] Matching Dive Depth to Cover
- [ ] Crankbait Color in Tannic Water

### Jerkbaits
- [ ] Twitch Twitch Pause
- [ ] Long Pause in Cold Water
- [ ] Aggressive Warm Water Cadence
- [ ] Jerking over Submerged Grass
- [ ] Matching Suspension to Water Temperature

### Jigs
- [ ] Dragging
- [ ] Hopping
- [ ] Swimming
- [ ] Stroking
- [ ] Punching Mats
- [ ] Pitching to Cypress Knees
- [ ] Skipping under Overhangs
- [ ] Bite Detection
- [ ] Hook Setting

### Topwater
- [ ] Walking the Dog
- [ ] Frogging Matted Vegetation
- [ ] Frogging Lily Pads
- [ ] Buzzing Flats
- [ ] Follow-Up Baits for Missed Strikes

### Search and Locating
- [ ] Search Bait Rotation
- [ ] Pattern Fishing
- [ ] Fan Casting
- [ ] Power Fishing
- [ ] Finesse Fishing
- [ ] Sight Fishing
- [ ] Reaction Strike Triggers
- [ ] Fishing Pressured Bass


## EXAMPLES OF PROTOCOLS / SOP / GUIDENCE [feel-free-to-create-additional-guides/walkthroughs/descion-trees/sops/protocols/etc-to-add-to-the-depth-of-each-topic]

````
## LIPLESS CRANKBAIT
### Practical Application Protocols

> [!protocol] **Northeastern Florida Lipless Crankbait Field Calibration Protocol**
> **Purpose:** Systematically calibrate lure weight, acoustic profile, color contrast, and retrieve cadence during the first thirty minutes on any Northeastern Florida river, reservoir, or grass pond rather than guessing randomly.
> **Steps:**
> 1. **Diagnose Optical & Botanical Baseline:** Visually measure approximate [[secchi-depth]] (tannic dark vs. spring-clear) and identify the dominant submerged plant species ([[hydrilla]], [[eelgrass]], [[coontail]], or bare [[shell-bars]]) along the first littoral contour.
> 2. **Verify Thermal & Hydrological Vector:** Check the 48-hour air/water temperature trend (warming vs. post-frontal drop) and—on the St. Johns or connected creeks—confirm tidal phase and current direction (incoming, outgoing, or slack).
> 3. **Select Initial Acoustic Tier:** Start with a single-knocker tungsten profile as the balanced regional control; step up to loud multi-BB only in heavy wind or dark, low-pressure water, and drop to a silent body immediately if water is clear, calm, or heavily pressured.
> 4. **Match Spectral Contrast to Optics:** Select red, crawfish-orange, gold-black, or chartreuse-black in dark [[tannic-water]]; select chrome-blue, translucent shad, or bone-silver in spring-influenced clarity or active surface shad feeds.
> 5. **Calibrate Sink Weight to Canopy Clearance:** Cast across the target flat and count seconds until the lure lightly ticks grass tops. If it buries immediately, drop from 1/2 oz to 3/8 oz or 1/4 oz (or raise rod angle); if it never touches cover against current, step up to 5/8 oz or 3/4 oz.
> 6. **Test Rip-Out Mechanics on Plant Morphology:** When the first blade catches, execute one sharp, short-stroke wrist snap. Confirm the lure clears cleanly and returns to immediate vibration; if it fouls repeatedly, lighten the snap or shift to sweeping outer [[grass-edges]] rather than interiors.
> 7. **Align Cast Geometry to Current:** On moving tides or wind-driven points, position down-current or cross-current and cast up-current so the lure sweeps naturally downstream past ambush edges into the predator's forward visual cone.
> 8. **Run the Three-Cadence Diagnostic Sweep:** Dedicate ten casts each to (a) steady retrieve with grass-rips, (b) rhythmic [[yo-yo-retrieve]] along the outer drop, and (c) low-altitude bottom slow-roll; commit to the cadence that triggers initial contact or strikes.
> 9. **Verify Hook-Retention Mechanics After First Bite:** Assess how the fish was pinned (deep back treble vs. outer skin of lip); if fish are slapping or throwing the bait, check drag smoothness, inspect treble sharpness, and verify you are using a low lateral sweep rather than an overhead hookset.
> 10. **Log Parametric Outcome:** Record date, 48-hour temperature delta, tide stage, grass type, acoustic profile, color family, strike cadence, and landing conversion rate in your [[fishing-log-keeping|fishing log]].
> **Use Cases:** Opening any unfamiliar Northeast Florida outing, adjusting after a sudden weather front, or troubleshooting a slow morning on normally productive flats.
> **Example:** Arriving at a Green Cove Springs flat on a sunny, post-frontal afternoon with an outgoing tide, following Steps 1–8 rapidly rules out a loud 1/2 oz chrome bait burned high and converges within twenty minutes on a silent gold-black 3/8 oz model ticked gently down-current along the warmed outer eelgrass edge.
> 
> 

> [!checklist] **Pre-Launch Terminal Hardware & Compliance Audit**
> **Purpose:** Eliminate preventable mechanical failures and treble-hook fish loss before casting into heavy Northeastern Florida grass.
> **Items:**
> * [ ] **Composite / Moderate-Fast Rod Verified:** Rod blank is 7'0"–7'4" medium-heavy moderate-fast (or soft-tipped cranking taper) matched inversely to line stiffness.
> * [ ] **Line Condition & Modulus Checked:** Fresh 15–17 lb [[fluorocarbon-line]] checked for grass/shell nicks, OR 30–40 lb [[braided-line]] properly joined to a 4–6 ft fluorocarbon shock leader via clean [[braid-to-leader-knot]].
> * [ ] **Drag Calibrated Under Load:** Smooth startup inertia tested by hand-pulling line directly off the rod tip so hard boatside surges yield steadily without locking up.
> * [ ] **Treble Hooks Inspected & Upgraded:** Factory hooks upgraded to needle-sharp, short-shank, round-bend or inward-turned trebles; verify belly and tail trebles cannot tangle together in flight.
> * [ ] **Split Rings & Knot Integrity Verified:** Rated stainless [[split-rings]] checked for gapping; fresh [[palomar-knot]] or [[uni-knot]] retied after any heavy snag or landed trophy bass.
> * [ ] **Ethical Unhooking & Landing Kit Staged:** Rubberized [[landing-net]], long-nose hemostats, and side-cutters accessible within arm's reach to minimize air exposure and [[hooking-mortality]].
> **Use Cases:** Evening-before tackle prep or morning ramp rigging before fishing Rodman Reservoir, Crescent Lake, or St. Johns flats.
> **Example:** Catching a slightly rolled point on a front treble and a frayed leader knot during a two-minute morning audit prevents losing a 7-pound pre-spawn female on the very first grass-rip surge.
> 
> 

> [!decision-tree] **In-Field Lipless Tactical Adjustment Decision Tree**
> **Purpose:** Rapidly diagnose and correct non-productive patterns or lost-fish failures during an active outing.
> **Branches:**
> * If **no strikes occur after 30 minutes on known grass structure during a post-frontal morning**, then shift from horizontal ripping to a slow bottom crawl or pause-heavy [[yo-yo-retrieve]] along the deepest adjacent contour—or switch temporarily to a [[follow-up-bait]] soft plastic until the afternoon [[solar-warming-window]] raises flat temperatures by 2+ degrees.
> * If **bass follow the lure visibly or swipe with repeated [[short-strikes]] without engulfing it**, then either downsize acoustic output (multi-BB → single-knocker or silent), adjust spectral contrast to better match prevailing [[tannic-water-optics]], or insert a deliberate 1-second pause immediately after grass contact to open the vulnerability window.
> * If **hooks foul on vegetation on more than 30% of casts**, then step down one weight class (e.g., 1/2 oz → 3/8 oz), elevate rod tip to 11 o'clock, switch from pulling to crisp short-stroke wrist snaps, or verify whether the cover is un-shearable loose [[coontail]]/algae requiring a weedless alternative.
> * If **hooked bass repeatedly throw the bait mid-fight or at boatside**, then immediately switch from overhead hooksets to a low lateral sweep, bury the rod tip near the water to prevent jumps, back off drag slightly, and inspect treble sharpness and rod-line stiffness pairing.
> * If **tidal water goes completely slack on the St. Johns or feeder creeks and strikes vanish**, then reposition to wind-blown shorelines where [[wind-driven-current]] maintains localized water movement, or work isolated hard vertical cover (dock pilings, laydowns) until the next tidal ebb initiates.
> **Use Cases:** Real-time troubleshooting during changing weather, tides, or fish moods.
> **Example:** Experiencing three consecutive half-second pull-offs in clear Rodman hydrilla triggers Branch 2 (drop from loud multi-BB to silent profile + lengthen post-rip drop) and Branch 4 (lower rod tip + back off drag slightly), immediately converting short strikes into deep back-treble hookups.
> 
> 

---

## CRANKBAIT
### 8.7 Practical Application Protocols

> [!protocol] **Protocol: Systematic Crankbait Calibration Upon Arriving at a Northeast Florida Waterway**
> **Purpose:** Replace aimless lure-box cycling with a disciplined, ten-step diagnostic sequence that aligns lure hydrodynamics, sensory output, and retrieve cadence with live hydrological conditions.
> **Steps:**
> 1. **Assess Optical Chemistry First:** Scoop water or inspect a shallow pale surface to separate clean amber [[tannic-water|tannic stain]] from suspended clay [[turbidity|turbidity]] or green algae bloom; estimate effective [[secchi-depth|Secchi depth]].
> 2. **Verify Current Direction & Tidal Stage:** Check grass tilt, floating debris, and piling wakes rather than ocean tide charts to establish whether flow is outgoing, incoming, or dead slack.
> 3. **Read the Thermal Derivative:** Compare current water temperature against the previous 48 hours (warming trend vs. cooling front) to set baseline wobble tightness and pause duration.
> 4. **Identify Dominant Cover Compliance:** Classify target structure as rigid deflection cover ([[shell-bars|shell bars]], [[cypress-knees|cypress knees]], docks) versus compliant vegetative cover ([[hydrilla|hydrilla]], [[eelgrass|eelgrass]], [[coontail|coontail]]).
> 5. **Select Archetype by Cover & Temp:** Deploy wide-wobbling squarebills for warm wood/shell, tight flat-sides for cold or pressured clear-tannic water, and lipless vibrators for grass flats.
> 6. **Match Acoustic Profile to Ambient Noise:** Start silent or subtle in calm, pressured water; step up to one-knocker or multi-bead rattles if wind chop, current roar, or muddy runoff degrades detection.
> 7. **Align Color to Optical Filter:** Choose translucent/natural shad in clear spring/sandhill water; shift to red crawfish, burnt orange, chartreuse-black, or bold matte silhouettes in amber tannic water.
> 8. **Optimize Casting Geometry:** Cast up-current on tidal seams so the lure sweeps naturally past ambush noses, and cast parallel along seawalls, dock rows, and cypress margins to maximize strike-zone dwell time.
> 9. **Verify Deflection Contact:** Adjust line diameter, rod angle, or dive rating until the lip makes intentional, intermittent contact with shell, wood, or grass tops on at least half of every retrieve.
> 10. **Iterate One Variable Every 30 Minutes:** If strikes fail to materialize after thoroughly probing compound intersections, alter *one* parameter at a time (cadence/pause -> acoustic profile -> depth/contact -> color) and record outcomes in a [[fishing-log-keeping|fishing log]].
> **Use Cases:** First-light launch on the St. Johns River, tributary exploration along Dunns or Julington Creek, or bank scouting at unfamiliar Clay County ponds.
> **Example:** Arriving at [[crescent-lake|Crescent Lake]] after a warm rain with 18 inches of wind-churned stained visibility and a brisk north breeze, Steps 1–7 quickly converge on a rattling chartreuse-and-black squarebill cast parallel to wind-blown cypress points rather than a silent translucent shad plug cast blindly into open water.
> 
> 

> [!checklist] **Pre-Launch Crankbait Hardware & Conservation Readiness Checklist**
> **Purpose:** Ensure mechanical integrity, tuned lure action, and rapid low-trauma fish release before making the first cast.
> **Items:**
> * [ ] **Line-Tie True Tracking Check:** Test each primary crankbait boat-side; bend line-tie eyelet microscopically *away* from the side it veers toward until it tracks straight (or hunts gently by design).
> * [ ] **Treble Hook Sharpness & Strength Audit:** Check every point against a fingernail ([[hook-sharpening|hook sharpening]]); swap bent, rusted, or under-strength factory hooks to 1X-strong short-shank trebles.
> * [ ] **Buoyancy & Weight Calibration:** Verify desired rise speed; pack adhesive [[suspend-strips|suspend strips]] for winter slow-rise tuning.
> * [ ] **Abrasion Inspection on Terminal Leader:** Run fingers along the final six feet of [[fluorocarbon-line|fluorocarbon]] or mono; retie immediately if shell or wood nicks are felt.
> * [ ] **Drag & Rod-Match Verification:** Confirm reel drag pays out smoothly under steady pressure matched to composite rod flex.
> * [ ] **Fish-Care & Safety Kit Staged:** Rubberized [[landing-net|landing net]], long-nose hemostats, heavy-duty hook cutters, bump board (for [[trophycatch-program|TrophyCatch]] verification), and accessible [[personal-flotation-device|PFD]].
> **Use Cases:** Night-before tackle preparation or morning ramp staging prior to every Northeast Florida crankbait trip.
> **Example:** Catching a slightly frayed leader and one dull front treble hook during pre-launch inspection prevents losing an eight-pound spring female on her first surge around a St. Johns piling.
> 
> 

> [!decision-tree] **Live On-Water Crankbait Troubleshooting Decision Tree**
> **Purpose:** Rapidly diagnose and correct stalled bites or lost fish during an active Northeastern Florida session.
> **Branches:**
> * If bass are **not striking at all** AND the bait never ticks wood, shell, or grass -> Increase dive depth (upsize bill, downsize line diameter, lower rod tip) until deliberate intermittent contact begins.
> * If bass are **short-striking or swiping** behind the lure without solid hookups -> Check acoustic/speed mismatch: in cold or pressured water, drop to a silent tight-rolling flat-side and insert a 2-second pause after deflection; in warm water, burn faster or snap-rip harder to compress decision time.
> * If bites **stopped abruptly after 60–90 minutes** on a tidal river -> Inspect current flow; if dead slack tide has arrived, switch temporarily to a slow bottom [[follow-up-bait|follow-up bait]] or relocate upriver/downriver to intercept moving water rather than abandoning the lure pattern.
> * If bass are **hooked solidly yet throwing the lure** mid-fight -> Diagnose mechanical stiffness: soften drag slightly, keep rod tip low near the surface to suppress jumping, and verify that rod action is moderate/composite rather than an overly stiff fast-action jig blank.
> * If the lure is **fouling constantly with stringy grass** -> Transition from a wide-wobbling round lip to a knife-edged lipless crankbait on braid-to-fluorocarbon, popping stems cleanly free the instant vibration dampens.
> **Use Cases:** Real-time tactical adjustments during changing tidal phases, frontal passages, or frustrating streak of lost fish.
> **Example:** When two consecutive four-pounders jump and throw a squarebill off a [[julington-creek|Julington Creek]] bulkhead, the decision tree immediately flags rod stiffness and high rod-tip angle rather than blaming hook color.
> 
> 

---
````