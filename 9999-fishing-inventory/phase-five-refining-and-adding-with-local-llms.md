# PHASE FIVE -> REFINING/ADDING WITH LOCAL LLMS
## GOAL
I have a project that I am working on that is both a fishing tackle inventory and a guidence Mini-Vault for fishing. Currently Im at a point were I want add to all that I have created. I have a gaming pc with a *4090, i9-14000k, plenty of RAM, and storage*. This allows me to run some of the top open source LLMs out atm. I would like to use this resource to potentially refine and add to the Mini-Vault for fishing. I would like to figure out a way of having the local LLMs to conduct research to add to the depth of each of the notes.
- **NOTE**: The main goal is to use you Claude Code to create the Python, Prompts, Etc to facilatate the use of lacal LLMs to do the majority of the work. You will need to review the entries, as they are much more prone to making mistakes, etc than you and your agents are.
## NOTES
- Need to check if all technique notes have been crerated for the planned techniques from Phase Four. 
- Then to have the local up-to-date models generate and the judge text to be added to the notes. 
- Brainstorm ideas for adding to the mini-vault as it is.
- I also would like to add in additional features from additional community plugins such as:
  - Commander
  - Calander
  - Tasks
  - Dataview
  - Charts -> Works well with Dataview to visualiz4e information and such.
  - Metabind
  - Quickadd -> Potential for full macros, quickadd, etc.
  - Templater -> Potential for custom templater templates that can be opened and fill out, among other usefull templater options.
  - Maybe even Text Generator
  - Any you think of that I may have missed
## SOME PROMPT THAT CAN BE USED
**NOTE**: You will need to barinstrom and plan out the next additonions and the steps to do so, you can find prompts to aid in the process here, review these prompts for the optimal ones to use.
### OBSIDIAN SPECIALISTS
- `D:\10_pur3v4d3r's-vault\.github\agents\prompt-tot-research-then-generate-reference-note-20260107023640.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\report-visual-aids-agent.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\vader-comprehensive-reference-note-generator-v2.0.0.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\pkb-speacialist-v1.0.0.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\pkb-specialist-agent-v2.0.0.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\__practitioners-field-guide-house-voice-generator-v3.0.0.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\obsidian-automations.agent.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\PKB_Metadata_Architect_v1.0.0.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\moc-specialist-agent-v1.0.0.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\prompt-pkb-speacialist-v100-20260107021464.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\prompt-comprehenisive-reference-note-generator-v200-20260107028078.md`
### CODEBASE SPECIALISTS
- `D:\10_pur3v4d3r's-vault\.github\agents\document-generation-master-prompt.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\prompt-codebase-archaeologist-agent-v200-20260107022678.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\codebase-document-generation-master-v1.0.0.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\codebase-archaeologist-agent-v2.0.0.md`
### PYTHON SPEACIALISTS
- `D:\10_pur3v4d3r's-vault\.github\agents\pkb-script-builder-agent.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\pkb-scripting-architect.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\_python-script-generator-expert-v1.0.0.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\python-data-scientist.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\python-script-generator-expert-v1.0.0.md`
### PROMPT ENGINEERING AND LLM OPERATIONS
- `D:\10_pur3v4d3r's-vault\.github\agents\_prompt-engineer-agent.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\llmops-engineer.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\machine-learning-engineer.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\mcp-expert.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\nlp-llm-integration-expert.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\prompt-engineering-agent-cot+tot-v4.0.0.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\prompt-engineering-agent-v200-20260107023216.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\prompt-engineering-agent-v300-1-20260107029916.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\prompt-engineering-agent-v300-20260107023510.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\prompt-engineering-specialist-v1.0.0.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\prompt-engineering-specialist.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\prompt-generator-prompt-engineering-task-decomp-20260107028289.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\cot-prompt-starter-for-exemplar-claude-project.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\rag-architecture-expert.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\prompt-multiple-agents-prompt-engineering-20260107025078.md`
### BRAINSTORMING AND PLANNING PROMPTS
- `D:\10_pur3v4d3r's-vault\.github\agents\task-decomposition+planning-sequential-prompting.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\prompt-tot-comprehensive-reference-note-generator-v200-20260107022434.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\vader-prompt-task-planning-and-decomp-v1.0.0.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\vscode-copilot-taskmaster-agent-tot-self-con-adv-reasoning.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\comprehensive-reasoning-prompt-clean.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\advanced-reasoning-brainstorming-prompt-engineer-v2.0..0.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\advanced-reasoning-brainstorming-system-v2.md`
- `D:\10_pur3v4d3r's-vault\.github\agents\brainstorming-prompt-clean.md`
## KEY LOCATIONS
- `D:\10_pur3v4d3r's-vault\9999-fishing-inventory` -> The Mini-Vault itself
- `D:\10_pur3v4d3r's-vault\9999-fishing-inventory\__fishing-inventory-mini-vault-codebase-packs` -> Location of both the current up to date codebase packs
- `D:\01-projects\fishing-inventory` -> Outside of the main vault, the location of the project files -> Logs, Workflows, Etc.
  - `D:\01-projects\fishing-inventory\pipeline` -> Location of the pipeline for working
## FOLDER STRUCTERS
### MINI-VAULT 
````
📁 9999-fishing-inventory
⏱️  Generated in 4 ms
──────────────────────────────────────────────────
├── __fishing-inventory-mini-vault-codebase-packs
│   ├── 01-fishing-inventory-packed-2026-12-23.md
│   └── 02-fishing-inventory-packed-2026-12-23.md
├── _attachments
│   ├── catalog
│   └── lures
├── _private
│   ├── spots
│   ├── trips
│   ├── hook_checks.json
│   └── purchases.json
├── catalog
│   ├── buzzbait
│   ├── chatterbait
│   ├── frog
│   ├── jig
│   ├── soft-plastic
│   ├── spinnerbait
│   └── swimbait
├── dashboards
│   ├── dashboard-bite-now.md
│   ├── dashboard-box-maintenance.md
│   ├── dashboard-color-picker.md
│   ├── dashboard-gallery.md
│   ├── dashboard-hook-checks.md
│   ├── dashboard-inventory-pending.md
│   ├── dashboard-inventory-value.md
│   ├── dashboard-inventory.md
│   ├── dashboard-needs-review.md
│   ├── dashboard-shopping-gaps.md
│   ├── dashboard-technique-baits.md
│   ├── dashboard-tie-on.md
│   ├── dashboard-trip-planner.md
│   ├── dashboard-trips.md
│   ├── dashboard-water-explorer.md
│   └── dashboard-which-technique.md
├── guides
│   ├── glossary-fishing-terms.md
│   ├── guide-box-analytics.md
│   ├── guide-color-coverage.md
│   ├── guide-conditions-matrix.md
│   ├── guide-depth-coverage.md
│   ├── guide-north-florida-hydrology.md
│   ├── guide-north-florida-water-types.md
│   ├── guide-pick-a-bait.md
│   ├── guide-sound-and-buoyancy.md
│   ├── guide-technique-by-conditions.md
│   ├── guide-technique-glossary.md
│   ├── guide-tray-loadouts.md
│   ├── guide-waters-by-type.md
│   └── template-trip-log.md
├── locations
│   ├── alachua-county
│   ├── clay-county
│   ├── duval-county
│   └── putnam-county
├── lures
│   ├── crankbait
│   ├── jerkbait
│   ├── lipless-crankbait
│   └── topwater
├── mocs
│   ├── moc-brand-6th-sense.md
│   ├── moc-brand-13-fishing.md
│   ├── moc-brand-bill-lewis.md
│   ├── moc-brand-heddon.md
│   ├── moc-brand-livetarget.md
│   ├── moc-brand-lucky-craft.md
│   ├── moc-brand-megabass.md
│   ├── moc-brand-mirrolure.md
│   ├── moc-brand-rapala.md
│   ├── moc-brand-rebel.md
│   ├── moc-brand-river2sea.md
│   ├── moc-brand-strike-king.md
│   ├── moc-brand-tactical-bassin.md
│   ├── moc-catalog-baits.md
│   ├── moc-catalog-buzzbait.md
│   ├── moc-catalog-chatterbait.md
│   ├── moc-catalog-frog.md
│   ├── moc-catalog-jig.md
│   ├── moc-catalog-soft-plastic.md
│   ├── moc-catalog-spinnerbait.md
│   ├── moc-catalog-swimbait.md
│   ├── moc-category-crankbait.md
│   ├── moc-category-jerkbait.md
│   ├── moc-category-lipless-crankbait.md
│   ├── moc-category-topwater.md
│   ├── moc-color-black-blue.md
│   ├── moc-color-bluegill-green.md
│   ├── moc-color-bone-white.md
│   ├── moc-color-chartreuse-bright.md
│   ├── moc-color-chrome-flash.md
│   ├── moc-color-craw-red.md
│   ├── moc-color-custom-specialty.md
│   ├── moc-color-perch-firetiger.md
│   ├── moc-color-shad-natural.md
│   ├── moc-color-translucent-ghost.md
│   ├── moc-fishing-techniques.md
│   ├── moc-technique-creature-craw-small-baits.md
│   ├── moc-technique-hard-baits.md
│   ├── moc-technique-jigs-heavy-cover.md
│   ├── moc-technique-swimbaits-flukes.md
│   ├── moc-technique-wire-baits-frogs.md
│   └── moc-technique-worm-rigs.md
├── models
│   ├── crankbait
│   ├── jerkbait
│   ├── lipless-crankbait
│   └── topwater
├── seasons
│   ├── moc-season-fall.md
│   ├── moc-season-post-spawn.md
│   ├── moc-season-pre-spawn.md
│   ├── moc-season-spawn.md
│   ├── moc-season-summer.md
│   └── moc-season-winter.md
├── techniques
│   ├── creature-craw-small-baits
│   ├── hard-baits
│   ├── jigs-heavy-cover
│   ├── swimbaits-flukes
│   ├── wire-baits-frogs
│   └── worm-rigs
├── moc-fishing-tackle-inventory.md
├── moc-region-north-florida.md
├── phase-four-adding-technique-guidence.md
└── PORTABLE.md
````
### PIPELINE FOLDER -> WORKFLOWS, LOGS, ETC.
````
📁 pipeline
⏱️  Generated in 4 ms
──────────────────────────────────────────────────
├── _session0_samples
│   ├── all_fallback_mosaic.jpg
│   ├── all_ok_mosaic.jpg
│   ├── all_ok_order.json
│   ├── bad_full.jpg
│   ├── CONTACT__cliff-banger.jpg
│   ├── CONTACT__kvd-1.5-squarebill.jpg
│   ├── crop_edge.jpg
│   ├── crop_trial.jpg
│   ├── fail_montage.jpg
│   ├── fallbacks.jpg
│   ├── hardbait-lures__crank-bait__13-fishing__cliff-banger___SKP6458.jpg
│   ├── hardbait-lures__crank-bait__13-fishing__cliff-banger___SKP6459.jpg
│   ├── hardbait-lures__crank-bait__13-fishing__cliff-banger___SKP6460.jpg
│   ├── hardbait-lures__crank-bait__13-fishing__cliff-banger___SKP6473.jpg
│   ├── hardbait-lures__crank-bait__lucky-craft___SKP6709.jpg
│   ├── hardbait-lures__crank-bait__lucky-craft___SKP6737.jpg
│   ├── hardbait-lures__crank-bait__lucky-craft___SKP6738.jpg
│   ├── hardbait-lures__crank-bait__lucky-craft___SKP6742.jpg
│   ├── hardbait-lures__crank-bait__strike-king__kvd-1.5-squarebill___SKP6535.jpg
│   ├── hardbait-lures__crank-bait__strike-king__kvd-1.5-squarebill___SKP6536.jpg
│   ├── hardbait-lures__crank-bait__strike-king__kvd-1.5-squarebill___SKP6537.jpg
│   ├── hardbait-lures__crank-bait__strike-king__kvd-1.5-squarebill___SKP6580.jpg
│   ├── hardbait-lures__top-water__heddon__zara-spook___SKP6393.jpg
│   ├── hardbait-lures__top-water__heddon__zara-spook___SKP6394.jpg
│   ├── hardbait-lures__top-water__heddon__zara-spook___SKP6395.jpg
│   ├── hardbait-lures__top-water__heddon__zara-spook___SKP6404.jpg
│   ├── mask__SKP6365.png
│   ├── mask__SKP6535.png
│   ├── mask__SKP6840.png
│   ├── mask__SKP6913.png
│   ├── mask_montage.png
│   ├── recheck.jpg
│   ├── roi_check2.jpg
│   ├── roi_crops.jpg
│   └── roi_small_full.jpg
├── _session2_samples
│   ├── spotcheck_items.json
│   └── spotcheck.jpg
├── _session3_samples
│   └── spotcheck.jpg
├── config
│   ├── crop_overrides.yaml
│   └── normalization.yaml
├── data
│   ├── _assignments
│   ├── bakeoff
│   ├── catalog
│   ├── catalog_cache
│   ├── catalog_colors
│   ├── chart_verification
│   ├── color_match
│   ├── depth_staging
│   ├── derived
│   ├── items
│   ├── items_staging
│   ├── models
│   ├── region_cache
│   ├── region_depth
│   ├── spec_research_p3
│   ├── swatches
│   ├── technique_cache
│   ├── techniques
│   ├── vision
│   ├── _s3_stats.json
│   ├── image_audit.json
│   ├── judge_v2_report.json
│   ├── merge_report.json
│   ├── photo_manifest.json
│   ├── session2_summary.md
│   ├── session3_summary.md
│   ├── session4_changes.json
│   └── session4_summary.md
├── handoffs
│   ├── session_01_handoff.md
│   ├── session_02_handoff.md
│   ├── session_03_handoff.md
│   ├── session_04_handoff.md
│   ├── session_05_handoff.md
│   ├── session_06_handoff.md
│   └── session_07_handoff.md
├── logs
│   ├── 01_prep_images.log
│   ├── bakeoff.log
│   ├── color_match.log
│   ├── depth_items_v2.log
│   ├── depth_items.log
│   ├── depth_models.log
│   ├── judge2.log
│   ├── pull_gemma4.log
│   └── pull_qwen38.log
├── prompts
│   ├── vision_id_agent.md
│   └── vision_orchestrator_overrides.md
├── scratch
│   ├── __pycache__
│   ├── charts
│   ├── cm
│   ├── cropsheets
│   ├── cv_backup_s6
│   ├── data_backup_judge2_20261221145932
│   ├── data_backup_judge2_20261221150004
│   ├── data_backup_kvd25_20261221203337
│   ├── data_backup_kvd25_20261221204311
│   ├── data_backup_p2_20261221090133
│   ├── data_backup_p2_20261221125350
│   ├── data_backup_p3_0
│   ├── data_backup_s5
│   ├── gen
│   ├── h
│   ├── items_backup_colormatch_20261221145926
│   ├── items_backup_s6
│   ├── items_staging_backup_s4
│   ├── items_staging_backup_s6
│   ├── judge_v2_backup_20261221185441
│   ├── judge_v2_backup_20261221210339
│   ├── models_backup_p3_20261221185730
│   ├── models_backup_s7
│   ├── p4_0_backup_20261222090218
│   ├── pages
│   ├── rename21_backup_20261221190120
│   ├── rename21_backup_20261221190346
│   ├── s4wp
│   ├── s7_tactics
│   ├── scratch
│   ├── sheets
│   ├── t13
│   ├── tw
│   ├── vault_backup_p3_0
│   ├── vision_backup_s6
│   ├── web
│   ├── _gen_vision_D.py
│   ├── 08_generate_notes.pre_phase2.py
│   ├── 08_generate_notes.pre_s7.py
│   ├── build_s4_megabass.py
│   ├── cat.html
│   ├── crops_a.jpg
│   ├── crops_b.jpg
│   ├── gen_chart_s4.py
│   ├── gen_models_s4.py
│   ├── gen_models.py
│   ├── gen_vision_C.py
│   ├── MB110.html
│   ├── MBDS.html
│   ├── MBFXTP.html
│   ├── MBPOPX.html
│   ├── montage.py
│   ├── s_oth.jpg
│   ├── s_td.jpg
│   ├── s_zs1.jpg
│   ├── s_zs2.jpg
│   ├── s4_lucky.py
│   ├── sess4_6s_dl.py
│   ├── sess4_6s_models.py
│   ├── sess4_6s_sheet.py
│   ├── sess4_6s_verif.py
│   ├── sheet_cb_chart.jpg
│   ├── sheet_cb_items.jpg
│   ├── sheet_jj_chart.jpg
│   ├── sheet_jj_items.jpg
│   ├── sheet_mm_items.jpg
│   ├── sheet_sc_chart.jpg
│   ├── sheet_sc_items.jpg
│   ├── sheet13.py
│   ├── spot_high_items.json
│   ├── spot_high.jpg
│   ├── strike-king-kvd-2-5-wake-bait.model.removed.json
│   ├── tactics_assign.json
│   ├── tight_fix.jpg
│   ├── tight_qa_0.jpg
│   ├── tight_qa_1.jpg
│   ├── tight_qa_2.jpg
│   ├── tight_qa_3.jpg
│   ├── tw_dl.py
│   ├── tw_extract.py
│   ├── twfetch.py
│   ├── twspec.py
│   ├── v.html
│   └── wv.py
├── working
│   ├── contact
│   ├── crops
│   ├── crops_tight
│   └── full
├── BATCH_INTAKE_GUIDE.md
├── DECISIONS.md
├── PHASE4_COVERAGE.md
├── PHASE4_STARTER_PROMPT.md
├── PROGRESS.md
├── PROJECT_PLAN_PHASE2.md
├── PROJECT_PLAN_PHASE3.md
├── PROJECT_PLAN.md
├── QA_REPORT.md
├── RAW_INVENTORY_REPORT.md
├── REVIEW_QUEUE.md
├── SCHEMA.json
├── STATE.json
└── structure_2026-12-21T23-11-19-586Z.txt
````
### PROJECT BRIEFS
````
📁 briefs
⏱️  Generated in 0 ms
──────────────────────────────────────────────────
├── adding-increased-depth-to-fiushing-inventory-notes.md
├── ineventory-fishing-and-pkb-addtion.md
├── phase-three-adding-to-the-fishing-inventory-and-guidence-mini-vault.md
└── water-bodies-and-locations-to-potentially-add.md
````

**NOTE**: Let me know if you cant find anything or need anything else Im here to help.