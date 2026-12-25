---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/crankbait/medium-diver
- fishing/brand/strike-king
aliases:
- Strike King Hybrid Hunter Jr. 3
- Strike King Hybrid Hunter Jr.
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-crankbait]]'
link-related:
- '[[moc-brand-strike-king]]'
- '[[strike-king-hybrid-hunter]]'
model_slug: strike-king-hybrid-hunter-jr
brand: Strike King
model: Hybrid Hunter Jr.
size_label: '3'
category: crankbait
subcategory: medium-diver
colorways_in_inventory: 4
total_quantity: 4
length_in: 3
weight_oz: 0.5
depth_min_ft: 2
depth_max_ft: 4
sound_profile: multi-rattle-high
clarities:
- clear
- stained
cover:
- laydowns
- docks
- wood
- rock
- grass-edges
- flats
depth_mode: fixed-dive
regional_fit_tannic: good
regional_fit_stained: good
regional_fit_clear: good
---
# Strike King Hybrid Hunter Jr. 3

> [!abstract] Overview
> The Hybrid Hunter Jr. is the downsized version of the Hybrid Hunter: Tackle Warehouse lists 3 inches, 1/2 oz, 2-4 ft. It keeps the flat-sided, dorsal-finned profile and the L-bill but is easier to throw all day and runs a foot shallower. The four items in inventory (_SKP6891 blue/black chrome, _SKP6892 clear/purple ghost, _SKP6893 gold holographic, _SKP6894 red craw) are on the smaller body in photos, and were filed as Jr. from folder prior and body size, with no stamp visible.

[**Inventory**:: 4 colorways, 4 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          medium-diver                                   │
│ Length        3 in                                           │
│ Weight        0.5 oz                                         │
│ Buoyancy      unknown                                        │
│ Seasons       ○ pre-spawn ○ spawn ○ post-spawn ○ summer ○    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ In my box     4 lures, 4 colorways                           │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ··██················
            2 to 4 ft
```

### Colors I carry

```chart
type: bar
labels: ["chrome-flash", "translucent-ghost", "custom-specialty", "craw-red"]
series:
  - title: "Lures"
    data: [1, 1, 1, 1]
beginAtZero: true
width: 80%
```

### Colorways

```dataviewjs
const me = dv.current().model_slug;
const items = dv.pages("#fishing/lure").where(p => p.model_slug === me);
dv.table(["Colorway", "Family", "Qty", "Tannic", "Stained", "Clear"], items.sort(p => p.color_family).map(p =>
  [p.file.link, p.color_family, p.quantity, p.regional_fit_tannic, p.regional_fit_stained, p.regional_fit_clear]));
```
<!-- VISUALS-END -->

## Specs

| Spec | Value | Basis | Source |
|---|---|---|---|
| length_in | 3 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_Hybrid_Hunter_Jr_Crankbait/descpage-SKHHJR.html) |
| weight_oz | 0.5 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_Hybrid_Hunter_Jr_Crankbait/descpage-SKHHJR.html) |
| depth_min_ft | 2 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_Hybrid_Hunter_Jr_Crankbait/descpage-SKHHJR.html) |
| depth_max_ft | 4 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_Hybrid_Hunter_Jr_Crankbait/descpage-SKHHJR.html) |
| sound_profile | multi-rattle-high | retailer | [source](https://www.tacklewarehouse.com/Strike_King_Hybrid_Hunter_Jr_Crankbait/descpage-SKHHJR.html) |

## How it works

Practice-based: a faster, tighter wobble than the full-size because the smaller body and the same-style bill create higher-frequency movement. At 1/2 oz it can be fished on 12-14 lb line with a standard crankbait rod; it also stays more active on a slow retrieve. It deflects off cover the same way as its big brother. Where it fails: in wind and when you need to reach fish below 4 ft; the bait will not get there. (General bass-fishing practice, not a Strike King claim.)

## Conditions and forage

Clear to lightly stained water, 55-80F, shallow cover, pressured lakes. Smaller profile imitates juvenile bluegill and shad: the ghost purple and chrome-blue match shad in clear water, the gold holographic matches bluegill/bream in sun, and the red craw is the default spring crawfish pattern. It fails in muddy water, where the small vibration is hard to detect, and in deeper-than-4 ft structure. (General bass-fishing practice, not a Strike King claim.)

| Tactic profile | |
|---|---|
| Water clarity | clear, stained |
| Cover | laydowns, docks, wood, rock, grass-edges, flats |
| Forage | juvenile bluegill, shad, crawfish |
| Target species | bass |
| Water temp (F) | 55 to 80 |

## Cover tactics

Same targets as the full-size, with a lighter touch: laydowns, dock pilings, shoreline wood and rock, grass edges, and shallow flats. The lighter weight comes through grass more gently, so it works on grass edges that a heavier bait would plow through. Cast past the cover and bump it, then pause. Where it fails: where the bite is deeper than 4 ft; also in very thick cover. (General bass-fishing practice, not a Strike King claim.)

## Retrieves

### Steady shallow crank
[**Retrieve-Steady-shallow-crank**:: Cast and reel at a medium pace with the rod tip up so the bait stays near the top of its range.]

*When:* Clear water, shallow flats

### Deflect-and-pause
[**Retrieve-Deflect-and-pause**:: Bump cover, pause for a second, then resume.]

*When:* Docks, wood, rock

### Twitch-pause
[**Retrieve-Twitch-pause**:: Short twitches with a long pause between them to mimic a stunned baitfish.]

*When:* Pressured fish, cool water

## Gear and knots

[**Line**:: 10-14 lb fluorocarbon]
[**Rod**:: 6'10-7'3 medium rod]
[**Reel ratio**:: 6.x:1]
[**Knot**:: non-slip loop knot]

General practice: 6'10-7'3 medium rod, 6.x:1 reel, 10-14 lb fluorocarbon, non-slip loop knot. (General bass-fishing practice, not a Strike King claim.)

## Hardware and tuning

Tackle Warehouse recommends upgrading treble hooks. Photos show a mix of silver and black trebles with a red-tinted rear treble on the craw item. Tune with line-tie bends in small steps; check the L-bill alignment. (General bass-fishing practice, not a Strike King claim.)

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 4 colorways, 4 lures |
| Cited depth | 2 to 4 ft |
| Depth rank in category | 17 of 22 models with a cited depth (1 = deepest) |
| Similar depth | [[13-fishing-jabber-jaw-60\|13 Fishing Jabber Jaw 60]], [[13-fishing-scamp-1-5\|13 Fishing Scamp 1.5]], [[6th-sense-crush-100x\|6th Sense Crush 100X Squarebill]], [[lucky-craft-lc-1-5-drs\|Lucky Craft LC 1.5 DRS]], [[lucky-craft-lc-1-5-squarebill\|Lucky Craft LC 1.5 Silent Squarebill]] |
| Sound | multi-rattle-high; 1 other crankbaits share it |

Built from cited specs only; see [[guide-depth-coverage|Depth coverage]] and [[guide-pick-a-bait|Pick a bait]] for the whole box.

## Regional fit: North Florida

[**Depth-Mode**:: fixed-dive (sourced max depth present)]

| Water type | Fit |
|---|---|
| tannic | good |
| stained | good |
| clear | good |

*Basis: general practice, rule-derived from this bait's traits (sound, depth, category); see [[guide-north-florida-water-types|North Florida water types]]. Adjust after you fish it.*

- shallow diver: fits grass lines and wood

## Compared with other models in this inventory

Versus the full-size Hybrid Hunter (3.5 in, 1 oz, 3-5 ft per Tackle Warehouse): the Jr. is half the weight and 1 ft shallower, quieter and easier to fish on lighter gear. Pick the Jr. for clear water and pressured fish; the full-size when you need distance, depth, and a bigger bite.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[strike-king-hybrid-hunter\|Strike King Hybrid Hunter 3.5]] | same type (crankbait); same subtype (medium-diver); both loud; shared cover: docks, grass-edges, laydowns, rock; shared clarity: clear, stained | 3 |
| [[6th-sense-crush-100x\|6th Sense Crush 100X Squarebill]] | same type (crankbait); depth overlap (2 to 4 ft vs 2 to 5 ft); both loud; shared cover: docks, laydowns, rock, wood; shared forage: crawfish, shad; shared clarity: clear, stained | 16 |
| [[livetarget-bluegill-crankbait\|LiveTarget Bluegill Crankbait]] | same type (crankbait); same subtype (medium-diver); shared cover: docks, grass-edges, laydowns, rock; shared clarity: clear, stained | 1 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Hook Failure.** Stock trebles often lack holding power on hard strikes. Upgrade to heavier-duty replacements as recommended by tackle retailers. Ensure the new hooks match the original size to maintain proper action and balance. This prevents lost fish when bass slam into cover like laydowns or docks.

**Problem: Bill Misalignment.** The L-bill may shift after impacts with wood or rock. Check alignment before each cast. If the lure walks sideways, adjust line-tie bends in small increments. Proper tuning ensures the medium-diver tracks straight and maintains its intended depth range of two to four feet.

**Problem: Depth Limitations.** This bait cannot reach fish below four feet. It fails in deep water or strong wind that pushes it off course. Use it strictly for shallow flats, grass edges, and docks. If targets are deeper, switch to a larger crankbait with a longer bill designed for greater diving capability.

**FAQ: Best Line Type?** Use ten to fourteen pound fluorocarbon line. This strength handles the deflection off cover while remaining sensitive enough to feel subtle bites. Fluorocarbon sinks slightly, helping maintain depth control in clear or stained water. It also offers better abrasion resistance against rock and wood structures.

**FAQ: How to Retrieve?** Crank at a steady medium pace with the rod tip up. Bump cover like laydowns or docks, then pause for a second before resuming. This technique triggers strikes from bass hiding near structure. The smaller body creates a faster wobble than full-size models, keeping it active even on slower retrieves.

**Spring.** Target bass holding near laydowns and docks as water warms. Use a steady medium-pace retrieve with the rod tip up to keep the lure shallow. Bump cover, pause briefly, then resume. This finish works well in clear or stained water when fish are feeding on juvenile bluegill or crawfish.

**Summer.** Fish flats and grass-edges during early morning or late evening. The medium-diver action stays active even on a slow retrieve, mimicking shad or crawfish. Keep the rod tip up to maintain shallow depth. Avoid windy conditions as the small body struggles with long casts.

**Fall.** As water cools toward fifty-five degrees, focus on rock and wood cover. Bass follow forage like shad into shallower zones. Use a non-slip loop knot with fluorocarbon line to allow natural wobble. Bump structure gently and pause to trigger strikes from holding fish.

**Winter.** This lure is not suitable for winter fishing when water temperatures drop below fifty-five degrees. Bass retreat to deeper water beyond the four-foot maximum depth of this medium-diver. Switch to slower, deeper-running baits or vertical presentations during cold months.

**When not to throw it.** Avoid using this bait in windy conditions due to its small size and light weight. Do not attempt to reach fish holding below four feet, as the bill design limits depth. It also performs poorly in heavy current or when targeting deep-water structures that require faster sinking lures.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## All catalog colorways

> [!example]- 23 colorways listed by the retailer (4 marked as in my box)
> Reference thumbnails from the retailer's colorway list (private, local files; source page linked below). An 'in my box' tag means a confirmed colorway of mine has the same name.
>
> | | | | |
> |---|---|---|---|
> | ![[catalog-strike-king-hybrid-hunter-jr-01-ghost-gill.webp\|110]]<br>Ghost Gill | ![[catalog-strike-king-hybrid-hunter-jr-02-blue-craw.webp\|110]]<br>Blue Craw | ![[catalog-strike-king-hybrid-hunter-jr-03-bully.webp\|110]]<br>Bully | ![[catalog-strike-king-hybrid-hunter-jr-04-chart-black-back.webp\|110]]<br>Chart Black Back |
> | ![[catalog-strike-king-hybrid-hunter-jr-05-chart-perch.webp\|110]]<br>Chart Perch | ![[catalog-strike-king-hybrid-hunter-jr-06-chili-craw.webp\|110]]<br>Chili Craw | ![[catalog-strike-king-hybrid-hunter-jr-07-chrome-blue-back.webp\|110]]<br>Chrome Blue Back (mine) | ![[catalog-strike-king-hybrid-hunter-jr-08-citrus-shad.webp\|110]]<br>Citrus Shad |
> | ![[catalog-strike-king-hybrid-hunter-jr-09-clearwater-minnow.webp\|110]]<br>Clearwater Minnow | ![[catalog-strike-king-hybrid-hunter-jr-10-delta-red.webp\|110]]<br>Delta Red (mine) | ![[catalog-strike-king-hybrid-hunter-jr-11-fire-craw.webp\|110]]<br>Fire Craw | ![[catalog-strike-king-hybrid-hunter-jr-12-ghost-herring.webp\|110]]<br>Ghost Herring |
> | ![[catalog-strike-king-hybrid-hunter-jr-13-ghost-purple.webp\|110]]<br>Ghost Purple (mine) | ![[catalog-strike-king-hybrid-hunter-jr-14-gold-black.webp\|110]]<br>Gold Black (mine) | ![[catalog-strike-king-hybrid-hunter-jr-15-gold-craw.webp\|110]]<br>Gold Craw | ![[catalog-strike-king-hybrid-hunter-jr-16-green-gizzard-shad.webp\|110]]<br>Green Gizzard Shad |
> | ![[catalog-strike-king-hybrid-hunter-jr-17-muh-knee-shad.webp\|110]]<br>Muh Knee Shad | ![[catalog-strike-king-hybrid-hunter-jr-18-phantom-perch.webp\|110]]<br>Phantom Perch | ![[catalog-strike-king-hybrid-hunter-jr-19-phantom-watermelon-red-craw.webp\|110]]<br>Phantom Watermelon Red Craw | ![[catalog-strike-king-hybrid-hunter-jr-20-sexy-shad-2-0.webp\|110]]<br>Sexy Shad 2.0 |
> | ![[catalog-strike-king-hybrid-hunter-jr-21-smooth.webp\|110]]<br>Smooth | ![[catalog-strike-king-hybrid-hunter-jr-22-sweet-shad.webp\|110]]<br>Sweet Shad | ![[catalog-strike-king-hybrid-hunter-jr-23-tannic-gill.webp\|110]]<br>Tannic Gill |  |

### Best fits by water type (name-based, general practice)

| Water | Colorways (strongest first) |
|---|---|
| tannic | Delta Red (mine), Gold Black (mine), Blue Craw, Chart Black Back, Chart Perch, Chili Craw |
| stained | Delta Red (mine), Gold Black (mine), Blue Craw, Chart Black Back, Chart Perch, Chili Craw |
| clear | Chrome Blue Back (mine), Ghost Purple (mine), Clearwater Minnow, Ghost Gill, Ghost Herring, Green Gizzard Shad |

*Family is inferred from each colorway name by keyword rules, then rated for each water type with the same rule table used for my own lures (see [[guide-north-florida-water-types|North Florida water types]]). It is not a popularity ranking: no sales or catch data is used. Source: [retailer page](https://www.tacklewarehouse.com/Strike_King_Hybrid_Hunter_Jr_Crankbait/descpage-SKHHJR.html).*

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[strike-king-hybrid-hunter-jr-blue-black-chrome-baitfish\|Chrome Blue Back]] | 1 | medium |
| [[strike-king-hybrid-hunter-jr-red-craw-black-bars\|Delta Red]] | 1 | medium |
| [[strike-king-hybrid-hunter-jr-clear-purple-back-ghost\|Ghost Purple]] | 1 | high |
| [[strike-king-hybrid-hunter-jr-gold-holographic\|Gold Black]] | 1 | medium |

> [!methodology-and-sources]- Sources
> - https://www.tacklewarehouse.com/Strike_King_Hybrid_Hunter_Jr_Crankbait/descpage-SKHHJR.html
> Researched 2026-12-20 (research-agent-session-4).

## Techniques for this bait

- [[tech-squarebill-crankbait|Squarebill Crankbait]]
- [[tech-shallow-crankbait|Shallow Crankbait]]
- [[tech-mid-depth-crankbait|Mid-Depth Crankbait]]
- [[tech-deep-diving-crankbait|Deep-Diving Crankbait]]

## My notes

<!-- USER-NOTES-START -->

<!-- USER-NOTES-END -->

---

# Related Topics for PKB Expansion

1. **[[strike-king-hybrid-hunter|Strike King Hybrid Hunter 3.5]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

2. **[[moc-brand-strike-king|Strike King brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

3. **[[moc-category-crankbait|Crankbaits]]**
   - *Connection*: How this bait fits next to other crankbaits.

4. **[[moc-color-chrome-flash|Chrome / Flash]]**
   - *Connection*: Dominant color family among these colorways.

