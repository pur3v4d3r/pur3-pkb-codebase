<%*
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
