"""phase5_features.py - Phase 5 plugin layer, called from 08_generate_notes.py.
Returns {relative_path: text} for: Templater trip-log template, QuickAdd user script (ask local LLM), Charts dashboard,
Tasks dashboard, plugin-workflow guide. Global plugin config was edited once by hand (with backups); setup is documented in guide-plugin-workflows. Private data never lands in these notes."""

TRIP_TPL = r'''<%*
// Fishing trip log (Templater). Creates a private trip log next to the other logs and fills the frontmatter that
// dashboard-trips reads. Run it from QuickAdd (Template choice, "create note", folder blank) or Templater's
// "Create new note from template" with this file copied into the Templater template folder.
const rootFile = app.metadataCache.getFirstLinkpathDest("moc-fishing-tackle-inventory", "");
const root = rootFile && rootFile.parent ? (rootFile.parent.path === "/" ? "" : rootFile.parent.path + "/") : "";
const fmOf = (f) => (app.metadataCache.getFileCache(f) || {}).frontmatter || {};
const all = app.vault.getMarkdownFiles();
const models = all.map(f => fmOf(f)).filter(x => x.type === "fishing-lure-model").map(x => x.model_slug).sort();
const techs = all.map(f => fmOf(f)).filter(x => x.type === "fishing-technique").map(x => x.technique_slug).sort();
const waters = all.map(f => ({ f, y: fmOf(f) })).filter(o => o.f.basename.startsWith("loc-")).map(o => o.f.basename).sort();
const pickMany = async (label, pool) => {
  const chosen = [];
  while (true) {
    const rest = pool.filter(x => !chosen.includes(x));
    const v = await tp.system.suggester(["(done)"].concat(rest), [""].concat(rest), false, label + " (" + chosen.length + " picked)");
    if (!v) break;
    chosen.push(v);
  }
  return chosen;
};
const water = (await tp.system.suggester(["(type other water)"].concat(waters), [""].concat(waters), false, "Water")) || (await tp.system.prompt("Water name"));
const clarity = await tp.system.suggester(["tannic", "stained", "clear"], ["tannic", "stained", "clear"], false, "Clarity");
const tod = await tp.system.suggester(["dawn", "morning", "midday", "afternoon", "dusk", "night"], ["dawn", "morning", "midday", "afternoon", "dusk", "night"], false, "Time of day");
const temp = await tp.system.prompt("Water temp F (blank = unknown)", "");
const fish = await tp.system.prompt("Fish caught", "0");
const big = await tp.system.prompt("Biggest lb (blank = none)", "");
const lures = await pickMany("Lures used", models);
const best = lures.length ? await tp.system.suggester(lures, lures, false, "Best lure") : "";
const used = await pickMany("Techniques used", techs);
const bestT = used.length ? await tp.system.suggester(used, used, false, "Best technique") : "";
const slug = String(water || "water").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
const day = tp.date.now("YYYY-MM-DD");
await tp.file.rename(day + "-" + slug);
await tp.file.move(root + "_private/trips/" + day + "-" + slug);
const yl = (a) => a.length ? "\n" + a.map(x => "  - " + x).join("\n") : " []";
-%>
---
type: fishing-trip
tags:
  - fishing/trip/private
date: <% day %>
water: <% water %>
time_of_day: <% tod %>
clarity: <% clarity %>
water_temp_f: <% temp ? Number(temp) : "null" %>
wind: ''
front_or_weather: ''
fish_caught: <% Number(fish) || 0 %>
biggest_lb: <% big ? Number(big) : "null" %>
lures_used:<% yl(lures) %>
best_lure: <% best || "''" %>
techniques_used:<% yl(used) %>
best_technique: <% bestT || "''" %>
what_worked: ''
what_did_not: ''
verify_next: ''
---

# Trip: <% water %>, <% day %>

## Conditions

## What worked

## What did not

## Verify next trip
'''

ASK_JS = r'''// QuickAdd user script: ask the LOCAL model (Ollama) a question about the current note and insert the answer
// as a labelled callout. Local models make mistakes: treat the answer as a draft to check, never as source material.
// Setup: QuickAdd > Manage Macros > add a macro with this script (User Script), then add a Macro choice that runs it.
// Needs Ollama running on this PC (http://localhost:11434). Edit MODEL if you prefer another installed model.
const MODEL = "qwen3.8:27b";
const URL_ = "http://localhost:11434/api/chat";
const MAX_CHARS = 14000;

module.exports = async (params) => {
  const { app, quickAddApi: qa, obsidian } = params;
  const file = app.workspace.getActiveFile();
  if (!file) { new obsidian.Notice("Open a note first."); return; }
  const mode = await qa.suggester(
    ["Summarize this note", "Find gaps and questions this note leaves open", "Turn this trip log into 'what worked' bullets", "Ask my own question"],
    ["summarize", "gaps", "trip", "ask"]);
  if (!mode) return;
  let ask = {
    summarize: "Summarize this note in 6 bullets. Use only what the note says.",
    gaps: "List up to 8 specific gaps, missing numbers or unverified claims in this note, as questions to research. Do not invent answers.",
    trip: "From this trip log, write 'what worked', 'what did not' and 'verify next trip' as short bullets. Use only what the log says.",
  }[mode];
  if (mode === "ask") { ask = await qa.inputPrompt("Question about this note"); if (!ask) return; }
  const text = (await app.vault.read(file)).slice(0, MAX_CHARS);
  new obsidian.Notice("Asking " + MODEL + " ...");
  const res = await obsidian.requestUrl({
    url: URL_, method: "POST", contentType: "application/json",
    body: JSON.stringify({ model: MODEL, stream: false, think: false, options: { temperature: 0.3, num_ctx: 12288 },
      messages: [
        { role: "system", content: "You are a careful bass-fishing note assistant. Use only the note text provided; say 'not in the note' when unsure. No regulations, no invented numbers." },
        { role: "user", content: ask + "\n\nNOTE:\n" + text }] }),
  });
  const answer = (res.json && res.json.message && res.json.message.content || "").trim();
  if (!answer) { new obsidian.Notice("Empty answer from the model."); return; }
  const day = new Date().toISOString().slice(0, 10);
  const body = answer.split("\n").map(l => "> " + l).join("\n");
  const callout = "\n> [!ai-generated] Local model answer (" + MODEL + ", " + day + ") - NOT source material, may be wrong\n> **Q:** " + ask.replace(/\n/g, " ") + "\n>\n" + body + "\n";
  const view = app.workspace.getActiveViewOfType(obsidian.MarkdownView);
  if (view && view.editor) view.editor.replaceSelection(callout);
  else await app.vault.append(file, callout);
};
'''

ASK_VAULT_JS = r'''// QuickAdd user script: ask the fishing vault (RAG over your notes + local model) a question.
// Needs the local server running:  python 99-scripts/fishing-rag/server.py   (127.0.0.1:8765, this PC only).
// The answer is inserted as a labelled callout with citations; check the sources, local models make mistakes.
module.exports = async (params) => {
  const { app, quickAddApi: qa, obsidian } = params;
  const q = await qa.inputPrompt("Ask the fishing vault (e.g. best lure for a tannic lake in May around docks?)");
  if (!q) return;
  const mode = await qa.suggester(["Fast", "Verified (second model checks citations, slower)"], [false, true]);
  if (mode === undefined || mode === null) return;
  new obsidian.Notice("Asking the vault ...");
  let res;
  try {
    res = await obsidian.requestUrl({ url: "http://127.0.0.1:8765/ask", method: "POST", contentType: "application/json", body: JSON.stringify({ question: q, verify: mode }) });
  } catch (e) { new obsidian.Notice("Vault server not reachable. Start: python 99-scripts/fishing-rag/server.py"); return; }
  const j = res.json || {};
  if (j.error) { new obsidian.Notice("Vault error: " + j.error); return; }
  const day = new Date().toISOString().slice(0, 10);
  const flags = (j.flags || []).length ? "\n>\n> **Flags:** " + j.flags.join("; ") : "";
  const body = String(j.answer_md || "").split("\n").map(l => "> " + l).join("\n");
  const callout = "\n> [!ai-generated] Vault advisor (" + day + ") - answers from your notes by a local model, may be wrong\n> **Q:** " + q.replace(/\n/g, " ") + "\n>\n" + body + flags + "\n";
  const view = app.workspace.getActiveViewOfType(obsidian.MarkdownView);
  if (view && view.editor) view.editor.replaceSelection(callout);
  else { const f = app.workspace.getActiveFile(); if (f) await app.vault.append(f, callout); else new obsidian.Notice(String(j.answer_md).slice(0, 300)); }
};
'''

CHARTS = r'''# Charts

Back to @@ROOT@@. Related: [[dashboard-tasks|Tackle tasks]], [[guide-plugin-workflows|Plugin workflows]], [[guide-box-analytics]], [[dashboard-inventory|Inventory]], [[moc-fishing-techniques|Fishing Techniques]].

> [!info] Needs the Charts plugin
> These charts use the Charts plugin through Dataview JS. Enable both Dataview and Charts in Settings > Community plugins. Without Charts you get a plain count table instead of a graph.

```dataviewjs
const PAL = ["#4c78a8", "#f58518", "#54a24b", "#e45756", "#72b7b2", "#b279a2", "#eeca3b", "#9d755d", "#bab0ac", "#ff9da6"];
const draw = (title, type, labels, data, label) => {
  dv.header(3, title);
  if (!window.renderChart) { dv.table([label, "Count"], labels.map((l, i) => [l, data[i]])); return; }
  const cfg = { type, data: { labels, datasets: [{ label, data, backgroundColor: labels.map((_, i) => PAL[i % PAL.length]), borderWidth: 1 }] },
    options: type === "bar" ? { plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true } } } : {} };
  window.renderChart(cfg, this.container);
};
const tally = (pages, fn) => { const m = {}; for (const p of pages) { const k = fn(p) || "unknown"; m[k] = (m[k] || 0) + 1; } return Object.entries(m).sort((a, b) => b[1] - a[1]); };
const models = dv.pages("#fishing/lure-model");
const items = dv.pages("#fishing/lure");
const techs = dv.pages("#fishing/technique").where(p => p.type === "fishing-technique");
let r = tally(models, p => p.category); draw("Models by category", "bar", r.map(x => x[0]), r.map(x => x[1]), "Models");
r = tally(items, p => p.color_family); draw("Colorways by color family", "doughnut", r.map(x => x[0]), r.map(x => x[1]), "Colorways");
r = tally(models, p => p.depth_mode); draw("Models by depth knowledge", "bar", r.map(x => x[0]), r.map(x => x[1]), "Models");
r = tally(models, p => p.buoyancy); draw("Models by buoyancy", "doughnut", r.map(x => x[0]), r.map(x => x[1]), "Models");
r = tally(techs, p => p.family); draw("Techniques by family", "bar", r.map(x => x[0]), r.map(x => x[1]), "Techniques");
const sc = {}; for (const m of models) for (const s of (Array.isArray(m.seasons) ? m.seasons : [])) sc[s] = (sc[s] || 0) + 1;
const order = ["winter", "pre-spawn", "spawn", "post-spawn", "summer", "fall"];
const sl = order.filter(s => sc[s]); draw("Models suited to each season", "bar", sl, sl.map(s => sc[s]), "Models");
```

> [!note] About these numbers
> Counts come from note frontmatter (models, colorways, techniques). They describe your inventory and the guide, not fish behaviour.
'''

TASKS = r'''# Tackle tasks

Back to @@ROOT@@. Related: [[dashboard-charts|Charts]], [[guide-plugin-workflows|Plugin workflows]], [[dashboard-hook-checks|Hook and ring checks]], [[dashboard-inventory-pending|Inventory pending]].

> [!info] Needs the Tasks plugin
> Tasks live in `_private/tasks/` (gitignored). Create `_private/tasks/tackle-tasks.md` and add lines such as
> `- [ ] Re-sharpen hooks on tray 2 #hooks 📅 2027-01-15`, `- [ ] Photograph the new jigs #photo`, `- [ ] Replace split rings on topwater tray #hooks #restock`.
> Enable Tasks in Settings > Community plugins; without it the queries below show as plain text. The QuickAdd capture in [[guide-plugin-workflows]] adds a task from anywhere.

## Due or overdue

```tasks
not done
path includes _private/tasks
due before tomorrow
sort by due
```

## Hooks and rings

```tasks
not done
path includes _private/tasks
tags include #hooks
sort by due
```

## Photos and identification

```tasks
not done
path includes _private/tasks
tags include #photo
```

## Restock ideas (not a shopping list: see [[dashboard-shopping-gaps|Shopping gaps]])

```tasks
not done
path includes _private/tasks
tags include #restock
```

## Recently done

```tasks
done
path includes _private/tasks
sort by done reverse
limit 15
```
'''

GUIDE = r'''# Plugin workflows

Back to @@ROOT@@. Related: [[dashboard-charts|Charts]], [[dashboard-tasks|Tackle tasks]], [[dashboard-trips|Trip logs]], [[template-trip-log]], [[dashboard-which-technique|Which technique]].

> [!abstract] What this adds
> Phase 5 adds a plugin layer on top of the inventory and technique notes: a guided trip log (Templater), a local-model helper (QuickAdd script), charts (Charts + Dataview), a private task list (Tasks), and optional one-click buttons (Commander). Phase 5 already added three QuickAdd choices ("Fishing: trip log", "Fishing: ask local model", "Fishing: tackle task") and enabled Charts and Tasks; backups of the old settings are `quickadd/data.json.bak_p5` and `community-plugins.json.bak_p5` in `.obsidian`. The steps below say what each choice does and how to rebuild it if you move this folder.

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
2. Start the bridge: `python 99-scripts/fishing-rag/server.py` (listens on 127.0.0.1 only).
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
'''


def build(ctx):
    wl, fm_block, TODAY, ROOT = ctx["wl"], ctx["fm_block"], ctx["TODAY"], ctx["ROOT_MOC"]
    root = wl(ROOT, "Fishing Tackle Inventory")
    out = {}
    out["_templates/tpl-trip-log.md"] = TRIP_TPL
    out["_scripts/ask-local-llm.js"] = ASK_JS
    out["_scripts/ask-vault.js"] = ASK_VAULT_JS

    def note(rel, kind, alias, up, related, body):
        out[rel] = fm_block({"type": kind, "tags": ["fishing", kind], "aliases": [alias], "status": "seedling", "certainty": "provisional",
                             "created": TODAY, "modified": TODAY, "link-up": "[[%s]]" % ROOT, "link-related": related}) + body.replace("@@ROOT@@", root)

    note("dashboards/dashboard-charts.md", "dashboard", "Charts", ROOT, ["[[dashboard-tasks]]", "[[guide-plugin-workflows]]"], CHARTS)
    note("dashboards/dashboard-tasks.md", "dashboard", "Tackle tasks", ROOT, ["[[dashboard-charts]]", "[[guide-plugin-workflows]]"], TASKS)
    note("guides/guide-plugin-workflows.md", "guide", "Plugin workflows", ROOT, ["[[dashboard-charts]]", "[[dashboard-tasks]]"], GUIDE)
    return out
