---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/crankbait/squarebill
- fishing/brand/13-fishing
aliases:
- 13 Fishing Scamp 1.5
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-crankbait]]'
link-related:
- '[[moc-brand-13-fishing]]'
- '[[13-fishing-cliff-banger-70]]'
- '[[13-fishing-jabber-jaw-60]]'
- '[[13-fishing-magic-man-m65]]'
- '[[13-fishing-scamp-60]]'
model_slug: 13-fishing-scamp-1-5
brand: 13 Fishing
model: Scamp
size_label: '1.5'
category: crankbait
subcategory: squarebill
colorways_in_inventory: 1
total_quantity: 1
length_in: 2.375
weight_oz: 0.5
depth_min_ft: 1
depth_max_ft: 3
seasons:
- pre-spawn
- spawn
- post-spawn
- fall
clarities:
- clear
- stained
- muddy
cover:
- wood
- laydowns
- stumps
- riprap
- chunk-rock
- docks
- shallow-grass
depth_mode: fixed-dive
regional_fit_tannic: good
regional_fit_stained: good
regional_fit_clear: good
---
# 13 Fishing Scamp 1.5

> [!abstract] Overview
> The Scamp 1.5 is the shallow size of 13 Fishing's squarebill line; the other size is the 2.5. The one lure here is printed 'SCAMP 1.5' and carries a bill stamp of 1-3FT, which matches the retailer rating of 1 to 3 feet. Retailer data puts it at 2-3/8 in and 1/2 oz, but one retailer lists the size as 2-1/2 in, so check by measuring. It was found filed in the Scamp 60 folder, and may be the same bait as the 60-stamped lures; the print is the only difference.

[**Inventory**:: 1 colorways, 1 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          squarebill                                     │
│ Length        2.375 in                                       │
│ Weight        0.5 oz                                         │
│ Buoyancy      unknown                                        │
│ Seasons       ● pre-spawn ● spawn ● post-spawn ○ summer ●    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ● muddy ● clear             │
│ In my box     1 lures, 1 colorways                           │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ·██·················
            1 to 3 ft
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
| length_in | 2.375 | retailer | [source](https://discounttackle.com/products/13-fishing-scamp-1-5-2-5-squarebill-crankbait) |
| weight_oz | 0.5 | retailer | [source](https://discounttackle.com/products/13-fishing-scamp-1-5-2-5-squarebill-crankbait) |
| depth_min_ft | 1 | retailer | [source](https://discounttackle.com/products/13-fishing-scamp-1-5-2-5-squarebill-crankbait) |
| depth_max_ft | 3 | retailer | [source](https://discounttackle.com/products/13-fishing-scamp-1-5-2-5-squarebill-crankbait) |

## How it works

A thin carbon bill and a fat, tapered body give a wide, erratic wobble that kicks off cover. The bill is tied so the line tie contacts it directly, so vibration reaches the rod, and the body floats with the quick rise of a balsa crank. On a pause it rises rather than hanging, which reshapes the cadence of a bump-and-pause retrieve. The 1 to 3 foot rating means it digs just enough to hit shallow cover, not deep structure.

## Conditions and forage

Shallow cover in spring and fall: wood and rock in less than three feet with bass chasing shad or bluegill. Works in stained or clear water; use bright colors in stain and natural shad or gill colors in clear. It fails below three feet, in dense grass and on calm cold days when fish want a smaller or slower bait.

| Tactic profile | |
|---|---|
| Water clarity | clear, stained, muddy |
| Season | pre-spawn, spawn, post-spawn, fall |
| Cover | wood, laydowns, stumps, riprap, chunk-rock, docks, shallow-grass |
| Forage | shad, bluegill, crawfish |
| Target species | largemouth bass |

## Cover tactics

Make short, accurate casts at wood, stumps, riprap, dock pilings and grass edges. The bait works best when it touches the cover, so aim a little beyond and reel in until contact. Parallel a rocky bank and let it tick. Pause after each bump to let it float up, then continue. Skip thick brush and heavy grass mats.

## Retrieves

### Crank and bump
[**Retrieve-Crank-and-bump**:: Reel steadily until contact, then pause and resume.]

*When:* Hard cover

### Slow-roll
[**Retrieve-Slow-roll**:: Reel slowly, almost dead slow, with pauses to let it float.]

*When:* Cold water

### Burn and deflect
[**Retrieve-Burn-and-deflect**:: Reel fast to keep the bait high in the water column and bounce it off cover.]

*When:* Active fall fish

### Sweep
[**Retrieve-Sweep**:: Reel to contact, sweep the rod to the side to deflect the bait at an angle.]

*When:* Laydowns and docks

## Gear and knots

[**Line**:: 12-15 lb fluorocarbon]
[**Rod**:: 6'10-7'2 medium-heavy, moderate tip]
[**Reel ratio**:: 6.x:1 to 7.x:1]
[**Knot**:: Non-slip loop knot]

Same as other squarebills: 12 to 15 lb fluorocarbon on a 6'10 to 7'2 medium-heavy rod with a moderate tip, and a non-slip loop knot. General practice, not a manufacturer spec.

## Hardware and tuning

Retailers list either black nickel trebles or Mustad Triple Grip trebles, so check the hooks on each bait. Tune by bending the line tie opposite to the direction the bait runs. Check for a bent bill, cracked paint at the bill edge and rust on the trebles.

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 1 colorways, 1 lures |
| Cited depth | 1 to 3 ft |
| Depth rank in category | 22 of 22 models with a cited depth (1 = deepest) |
| Similar depth | [[13-fishing-jabber-jaw-60\|13 Fishing Jabber Jaw 60]], [[6th-sense-crush-100x\|6th Sense Crush 100X Squarebill]], [[lucky-craft-lc-1-5-drs\|Lucky Craft LC 1.5 DRS]], [[lucky-craft-lc-1-5-squarebill\|Lucky Craft LC 1.5 Silent Squarebill]], [[strike-king-hybrid-hunter\|Strike King Hybrid Hunter 3.5]] |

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

Likely the same bait as the Scamp 60; the 2.5 (2-3/4 in, 3/4 oz, 3 to 5 ft per a retailer) is the larger, deeper sibling not in this inventory. Versus the Jabber Jaw 60: this is the quiet plastic-lip squarebill; the Jabber Jaw is the louder bladed hybrid.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[13-fishing-scamp-60\|13 Fishing Scamp 60]] | same type (crankbait); same subtype (squarebill); shared cover: chunk-rock, docks, laydowns, riprap; shared forage: bluegill, crawfish, shad; shared season: fall, post-spawn, pre-spawn, spawn; shared clarity: clear, muddy, stained | 7 |
| [[13-fishing-jabber-jaw-60\|13 Fishing Jabber Jaw 60]] | same type (crankbait); same subtype (squarebill); depth overlap (1 to 3 ft vs 0 to 4 ft); shared cover: chunk-rock, docks, laydowns, riprap; shared forage: bluegill, crawfish, shad; shared season: fall, post-spawn, pre-spawn, spawn; shared clarity: clear, muddy, stained | 15 |
| [[rapala-bx-brat-06\|Rapala BX Brat 06]] | same type (crankbait); same subtype (squarebill); shared cover: chunk-rock, docks, laydowns, riprap; shared forage: bluegill, crawfish, shad; shared season: fall, post-spawn, pre-spawn, spawn; shared clarity: clear, stained | 2 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Bill Damage.** Squarebills strike wood and rock frequently. Inspect the thin carbon bill for bends after every cast. A bent bill alters the wobble pattern and reduces vibration transfer to the rod. Check paint at the bill edge for cracks that weaken structural integrity. Replace damaged bills immediately to maintain erratic action.

**Problem: Hook Integrity.** Retailers list either black nickel or Mustad Triple Grip trebles. Verify the hook type on each individual bait before fishing. Rust weakens steel and dulls points. Inspect trebles for corrosion after use in stained or muddy water. Replace hooks if they show signs of wear to ensure solid hooksets.

**Problem: Running Depth.** If the lure runs too deep or shallow, tune it by bending the line tie opposite to the direction the bait runs. This adjustment changes the angle of attack. The bill is tied so the line contacts it directly, making this tuning method effective for dialing in the one to three foot range.

**FAQ: How do I retrieve it?** Use a steady crank with deflection and pauses. The bait kicks off cover like wood or stumps. On a pause, the body floats up rather than hanging. This rise reshapes the cadence of a bump-and-pause retrieve. It works well in clear, stained, or muddy water across multiple seasons.

**FAQ: What line should I use?** Recommendations suggest twelve to fifteen pound fluorocarbon. Tie the lure using a non-slip loop knot. This setup allows the bill to articulate freely while providing abrasion resistance against chunk-rock and riprap. The moderate tip rod helps transmit vibration from the direct line tie contact.

**pre-spawn.** Target bass holding near wood or riprap as they move shallow. The squarebill design deflects off stumps and laydowns, triggering strikes from fish guarding cover. Use a steady retrieve with pauses to let the bait rise slightly, mimicking injured forage like shad or crawfish in clear to muddy water.

**spawn.** Fish along chunk-rock beds and shallow grass edges where bass are nesting. The erratic wobble attracts aggressive defenders without spooking them too early. Deflect off docks and stumps, then pause to let the bait float up, enticing strikes from fish protecting their territory in stained or clear conditions.

**post-spawn.** Bass feed actively on bluegill and shad near cover. Crank steadily through laydowns and riprap, using the bill to kick off structure. Pauses allow the bait to rise, creating a natural presentation. The wide wobble draws attention in muddy or stained water, making it effective for post-spawn feeding patterns.

**fall.** As water cools, bass target shad and crawfish near wood and docks. Retrieve steadily with occasional deflections off stumps and riprap. The erratic action mimics fleeing prey, triggering strikes in clear or stained water. Pauses enhance the bait's rise, appealing to less active fish during cooler temperatures.

**When not to throw it.** *(general practice)* Avoid using this lure in deep water beyond three feet, as its shallow-running design limits effectiveness. It is also unsuitable for open-water scenarios lacking cover, where bass rely on structure. In extremely clear water with pressured fish, the bright finish may spook them rather than attract strikes.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[13-fishing-scamp-1-5-olive-speckle-white-belly\|olive-yellow back with black speckle, white belly, black spot and gold eye]] | 1 | medium |

> [!methodology-and-sources]- Sources
> - https://discounttackle.com/products/13-fishing-scamp-1-5-2-5-squarebill-crankbait
> - https://www.sportsmans.com/fishing-gear-supplies/lures-bait/hard-baits/13-fishing-scamp-square-bill-crankbait/p/p200506
> - Color chart: https://www.sportsmans.com/fishing-gear-supplies/lures-bait/hard-baits/13-fishing-scamp-square-bill-crankbait/p/p200506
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

1. **[[13-fishing-cliff-banger-70|13 Fishing Cliff Banger 70]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

2. **[[13-fishing-jabber-jaw-60|13 Fishing Jabber Jaw 60]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

3. **[[moc-brand-13-fishing|13 Fishing brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

4. **[[moc-category-crankbait|Crankbaits]]**
   - *Connection*: How this bait fits next to other crankbaits.

