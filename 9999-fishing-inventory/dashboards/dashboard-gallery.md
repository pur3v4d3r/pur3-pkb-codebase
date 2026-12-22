---
type: dashboard
tags:
- fishing
- dashboard
aliases:
- Lure gallery
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-fishing-tackle-inventory]]'
filter_gallery_category: any
filter_gallery_family: any
---
# Lure gallery

Back to [[moc-fishing-tackle-inventory|Fishing Tackle Inventory]]. See also [[dashboard-tie-on|What should I tie on]] and [[dashboard-inventory|Inventory]].

> [!info] How this works
> Pick a bait type and color family; thumbnails show my own photo of each colorway. Click a thumbnail to open the lure note. Photos are local files (not in the public repo), so thumbnails only show on a device that has the attachments folder.

```meta-bind
INPUT[select(option(any, All bait types), option(crankbait, Crankbait), option(jerkbait, Jerkbait), option(lipless-crankbait, Lipless Crankbait), option(topwater, Topwater), title(Bait type)):filter_gallery_category]
```

```meta-bind
INPUT[select(option(any, All color families), option(black-blue, Black Blue), option(bluegill-green, Bluegill Green), option(bone-white, Bone White), option(chartreuse-bright, Chartreuse Bright), option(chrome-flash, Chrome Flash), option(craw-red, Craw Red), option(custom-specialty, Custom Specialty), option(perch-firetiger, Perch Firetiger), option(shad-natural, Shad Natural), option(translucent-ghost, Translucent Ghost), title(Color family)):filter_gallery_family]
```

```dataviewjs
const cur = dv.current();
const cat = cur.filter_gallery_category || "any";
const fam = cur.filter_gallery_family || "any";
const pages = dv.pages("#fishing/lure")
  .where(p => (cat === "any" || p.category === cat) && (fam === "any" || p.color_family === fam))
  .sort(p => p.file.name);
dv.paragraph(pages.length + " colorways shown.");
const grid = dv.el("div", "", { attr: { style: "display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:8px;" } });
let missing = 0;
for (const p of pages) {
  const tf = p.image ? app.metadataCache.getFirstLinkpathDest(String(p.image), p.file.path) : null;
  if (!tf) { missing++; continue; }
  const a = document.createElement("a");
  a.className = "internal-link";
  a.setAttribute("data-href", p.file.path);
  a.setAttribute("href", p.file.path);
  a.style.cssText = "display:block;text-align:center;font-size:0.75em;text-decoration:none;";
  const img = document.createElement("img");
  img.src = app.vault.getResourcePath(tf);
  img.loading = "lazy";
  img.style.cssText = "width:100%;aspect-ratio:1/1;object-fit:contain;border-radius:4px;";
  a.appendChild(img);
  const cap = document.createElement("div");
  cap.textContent = (p.model || "") + (p.size_label ? " " + p.size_label : "") + " - " + (p.display_title || p.color || "");
  a.appendChild(cap);
  grid.appendChild(a);
}
if (missing) dv.paragraph(missing + " colorways have no photo file on this device.");
```
