---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/crankbait/medium-diver
- fishing/brand/livetarget
aliases:
- LiveTarget Bluegill Crankbait
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-crankbait]]'
link-related:
- '[[moc-brand-livetarget]]'
model_slug: livetarget-bluegill-crankbait
brand: LiveTarget
model: Bluegill Crankbait
category: crankbait
subcategory: medium-diver
colorways_in_inventory: 1
total_quantity: 1
buoyancy: floating
seasons:
- pre-spawn
- spawn
- post-spawn
- summer
clarities:
- clear
- stained
cover:
- rock
- wood
- grass-edges
- stumps
- docks
- laydowns
depth_mode: fixed-dive
regional_fit_tannic: good
regional_fit_stained: good
regional_fit_clear: good
---
# LiveTarget Bluegill Crankbait

> [!abstract] Overview
> Model uncertain. LiveTarget's Bluegill Crankbait is listed in three floating sizes: Shallow 57S (2-1/4 in, 1/4 oz, 3-4 ft), Medium 57M (2-1/4 in, 1/4 oz, 5-6 ft) and Medium 70M (2-3/4 in, 1/2 oz, 5-6 ft), in two finishes, Metallic Gloss and Natural Matte. The item here has a long clear lip, so it may be the Medium (5-6 ft) or a deeper variant; with no stamp or ruler that identifies the size, length and weight are not recorded. The tank-like bluegill body shape with a blue gill spot, painted fins and yellow belly matches the Natural Matte finish.

[**Inventory**:: 1 colorways, 1 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          medium-diver                                   │
│ Length        unknown                                        │
│ Weight        unknown                                        │
│ Buoyancy      floating                                       │
│ Seasons       ● pre-spawn ● spawn ● post-spawn ● summer ○    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ In my box     1 lures, 1 colorways                           │
└──────────────────────────────────────────────────────────────┘
```

### Colors I carry

```chart
type: bar
labels: ["bluegill-green"]
series:
  - title: "Lures"
    data: [1]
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
| buoyancy | floating | retailer | [source](https://www.tacklewarehouse.com/LIVETARGET_Bluegill_Crankbait/descpage-KLTPUMP.html) |

## How it works

A round, deep-bodied crankbait with a lip angled to run at the listed depth. The wide body gives a tight wobble and some deflection. Retailers describe the realistic bluegill profile and a rattle-free (listing does not mention rattles) hard bait. General practice: the wide body bounces off cover and recovers with a quick wobble.

## Conditions and forage

Bluegill-imitating baits are most useful when bass are feeding on sunfish: spring pre-spawn through post-spawn, late summer on shallow flats and around docks and grass edges, in clear to lightly stained water in the 60-80F range. Natural matte finishes are best in clear water; in stained water a gloss or brighter finish may show better.

| Tactic profile | |
|---|---|
| Water clarity | clear, stained |
| Season | pre-spawn, spawn, post-spawn, summer |
| Cover | rock, wood, grass-edges, stumps, docks, laydowns |
| Forage | bluegill, sunfish |
| Target species | bass |
| Water temp (F) | 60 to 80 |

## Cover tactics

Crawl it over rock, wood and the edges of grass in 4-6 ft, and deflect it off stumps, docks and laydowns. A bluegill pattern is also effective around spawning beds and shallow grass lines. Avoid thick vegetation.

## Retrieves

### Slow roll
[**Retrieve-Slow-roll**:: Reel slowly so the bait bumps bottom or cover.]

*When:* Cool water, pre-spawn

### Stop and go
[**Retrieve-Stop-and-go**:: Reel, stop, let it float up, reel again.]

*When:* Fish following

### Medium steady
[**Retrieve-Medium-steady**:: Reel at a moderate pace at the target depth.]

*When:* Search mode

## Gear and knots

[**Line**:: 10-12 lb fluorocarbon]
[**Rod**:: 6'6"-7' medium-power crankbait rod, moderate action]
[**Reel ratio**:: 6.x:1]
[**Knot**:: Loop knot or snap for free action]

General practice, not manufacturer guidance: a 6'6"-7' medium-power crankbait rod with a moderate action, 10-12 lb fluorocarbon, a 6.x:1 reel; a loop knot or snap for free action.

## Hardware and tuning

The items carry black trebles. If the bait runs off-center, bend the line tie slightly in the direction opposite to the drift. Replace dull hooks with the same size and weight.

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 1 colorways, 1 lures |
| Cited depth | none, so it cannot be ranked against the other 24 crankbaits |
| Buoyancy | floating; 8 other crankbaits share it |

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

Versus the LiveTarget Bluegill Flat Side Squarebill: the squarebill is flatter and deflects more; this round crank wobbles tighter and runs a different depth. Versus a Tactical DD crank: this is much shallower.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[6th-sense-crush-100x\|6th Sense Crush 100X Squarebill]] | same type (crankbait); both floating; shared cover: docks, laydowns, rock, stumps; shared season: post-spawn, pre-spawn, spawn; shared clarity: clear, stained | 16 |
| [[rapala-bx-brat-06\|Rapala BX Brat 06]] | same type (crankbait); both floating; shared cover: docks, laydowns, rock, stumps; shared season: post-spawn, pre-spawn, spawn; shared clarity: clear, stained | 2 |
| [[strike-king-hybrid-hunter\|Strike King Hybrid Hunter 3.5]] | same type (crankbait); same subtype (medium-diver); shared cover: docks, grass-edges, laydowns, rock; shared season: pre-spawn, summer; shared clarity: clear, stained | 3 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Off-center running.** If this floating medium-diver drifts left or right during a steady retrieve, adjust the line tie. Bend the knot slightly in the direction opposite to the drift. This simple tuning corrects the wobble path without altering the lip angle.

**Problem: Dull hooks.** *(general practice)* Black trebles lose sharpness after repeated strikes or snagging on wood and rock. Replace dull hooks with new ones of the same size and weight to maintain penetration power. Using mismatched weights can alter the buoyancy and diving depth of this floating bait.

**Problem: Restricted action.** Tying directly to the line can dampen the tight wobble of this wide-bodied crankbait. Use a loop knot or a snap to allow free movement. This preserves the deflection off cover and ensures the realistic bluegill profile works effectively in clear or stained water.

**FAQ: How deep does it run?** *(general practice)* This is a medium-diver with a lip angled to reach its listed depth. It floats when paused, making it ideal for slow rolling near bottom structure like stumps and docks. Adjust your retrieve speed to keep it in the strike zone without burying it too deep.

**FAQ: What line should I use?** Ten to twelve pound fluorocarbon is recommended for this lure. It offers good abrasion resistance against rock and wood while maintaining sensitivity. Pair it with a medium-power rod and a six-point-something-to-one reel ratio for optimal control during stop-and-go retrieves.

**pre-spawn.** Target bass holding near rock, wood, or grass edges as water warms. Use a slow roll to bump the bottom, letting the wide body deflect off cover. The realistic bluegill profile triggers strikes from fish guarding pre-spawn beds. Stop and go retrieves help locate hesitant fish in stained or clear water.

**spawn.** Fish around docks, stumps, and laydowns where bass protect nests. Cast near cover and use a medium steady retrieve to hold target depth. The floating action allows you to pause the bait just off the bottom. Avoid dragging directly over beds; let the wobble attract nearby predators without spooking them.

**post-spawn.** Bass move to forage on bluegill and sunfish after spawning. Retrieve slowly along grass edges and wood cover. The tight wobble mimics injured prey, enticing post-spawn bass that are actively feeding. Use fluorocarbon line for better sensitivity when bumping bottom structures like rocks and stumps.

**summer.** In warmer months, fish deeper cover like laydowns and docks during low-light periods. A slow roll helps maintain contact with the bottom in clear or stained water. The medium-diving lip keeps the bait at an effective depth. Stop-and-go techniques can trigger reaction strikes from lethargic summer bass.

**When not to throw it.** *(general practice)* Avoid using this lure in water temperatures below sixty degrees or above eighty degrees, as bass activity may decline. Do not fish in heavy weed lines where the wide body might snag excessively. Skip this bait if targeting species other than bass, as the bluegill profile is specifically tuned for largemouth and smallmouth preferences.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## All catalog colorways

> [!example]- 2 colorways listed by the retailer (0 marked as in my box)
> Reference thumbnails from the retailer's colorway list (private, local files; source page linked below). An 'in my box' tag means a confirmed colorway of mine has the same name.
>
> | | | | |
> |---|---|---|---|
> | ![[catalog-livetarget-bluegill-crankbait-01-metallic-gloss.webp\|110]]<br>Metallic Gloss | ![[catalog-livetarget-bluegill-crankbait-02-natural-matte.webp\|110]]<br>Natural Matte |  |  |

### Best fits by water type (name-based, general practice)

| Water | Colorways (strongest first) |
|---|---|
| tannic | - |
| stained | - |
| clear | Natural Matte |

*Family is inferred from each colorway name by keyword rules, then rated for each water type with the same rule table used for my own lures (see [[guide-north-florida-water-types|North Florida water types]]). It is not a popularity ranking: no sales or catch data is used. Source: [retailer page](https://www.tacklewarehouse.com/LIVETARGET_Bluegill_Crankbait/descpage-KLTPUMP.html).*

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[livetarget-bluegill-crankbait-olive-barred-yellow-belly\|olive barred back, yellow belly]] | 1 | low |

> [!methodology-and-sources]- Sources
> - https://www.tacklewarehouse.com/LIVETARGET_Bluegill_Crankbait/descpage-KLTPUMP.html
> - Color chart: https://www.tacklewarehouse.com/LIVETARGET_Bluegill_Crankbait/descpage-KLTPUMP.html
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

1. **[[moc-brand-livetarget|LiveTarget brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

2. **[[moc-category-crankbait|Crankbaits]]**
   - *Connection*: How this bait fits next to other crankbaits.

3. **[[moc-color-bluegill-green|Bluegill / Green]]**
   - *Connection*: Dominant color family among these colorways.

