---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/crankbait/squarebill
- fishing/brand/lucky-craft
aliases:
- Lucky Craft LC 1.5 DRS
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-crankbait]]'
link-related:
- '[[moc-brand-lucky-craft]]'
- '[[lucky-craft-lc-1-5-squarebill]]'
model_slug: lucky-craft-lc-1-5-drs
brand: Lucky Craft
model: LC 1.5 DRS
size_label: '1.5'
category: crankbait
subcategory: squarebill
colorways_in_inventory: 1
total_quantity: 1
length_in: 2
weight_oz: 0.5
depth_min_ft: 3
depth_max_ft: 4
buoyancy: floating
sound_profile: single-knocker
seasons:
- pre-spawn
- post-spawn
- summer
clarities:
- stained
- clear
cover:
- wood
- riprap
- chunk-rock
- docks
depth_mode: fixed-dive
regional_fit_tannic: good
regional_fit_stained: good
regional_fit_clear: good
---
# Lucky Craft LC 1.5 DRS

> [!abstract] Overview
> Identity confirmed by body print: the single inventory item carries 'LC 1.5DRS' on its back (photo _SKP6742). DRS stands for the rattle-equipped version of the LC 1.5; the Tackle Warehouse listing gives 3-4 ft, floating and 1/2 oz (its length figure reads 2 in, whereas the sibling listing says 2-2/5 in; recorded as listed). Only one item, a gold/olive-gold hologram finish.

[**Inventory**:: 1 colorways, 1 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          squarebill                                     │
│ Length        2 in                                           │
│ Weight        0.5 oz                                         │
│ Buoyancy      floating                                       │
│ Seasons       ● pre-spawn ○ spawn ● post-spawn ● summer ○    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ In my box     1 lures, 1 colorways                           │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ···█················
            3 to 4 ft
```

### Colors I carry

```chart
type: bar
labels: ["custom-specialty"]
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
| length_in | 2 | retailer | [source](https://www.tacklewarehouse.com/Lucky_Craft_LC_15_DRS_Squarebill_Crankbaits/descpage-LCLCDRS.html) |
| weight_oz | 0.5 | retailer | [source](https://www.tacklewarehouse.com/Lucky_Craft_LC_15_DRS_Squarebill_Crankbaits/descpage-LCLCDRS.html) |
| depth_min_ft | 3 | retailer | [source](https://www.tacklewarehouse.com/Lucky_Craft_LC_15_DRS_Squarebill_Crankbaits/descpage-LCLCDRS.html) |
| depth_max_ft | 4 | retailer | [source](https://www.tacklewarehouse.com/Lucky_Craft_LC_15_DRS_Squarebill_Crankbaits/descpage-LCLCDRS.html) |
| buoyancy | floating | retailer | [source](https://www.tacklewarehouse.com/Lucky_Craft_LC_15_DRS_Squarebill_Crankbaits/descpage-LCLCDRS.html) |
| sound_profile | single-knocker | retailer | [source](https://www.tacklewarehouse.com/Lucky_Craft_LC_15_DRS_Squarebill_Crankbaits/descpage-LCLCDRS.html) |

## How it works

The DRS shares the LC 1.5 hull: a compact, wide wobble and square bill that deflects off cover. The 'rattle' version adds sound to the same profile, so it calls fish from farther in stained water where the silent version may go unnoticed. The amount and type of rattle is not cited from a manufacturer or retailer source here, so no sound_profile is recorded.

## Conditions and forage

Choose it over the silent LC 1.5 when visibility drops: stain, overcast, wind-blown banks, or a post-spawn bite where fish need a reason to commit. The gold-olive hologram in hand is a bluegill/golden shiner style look, best in stained water and low to moderate light; general practice rather than a sourced color claim.

| Tactic profile | |
|---|---|
| Water clarity | stained, clear |
| Season | pre-spawn, post-spawn, summer |
| Cover | wood, riprap, chunk-rock, docks |

## Cover tactics

Fish it like any shallow squarebill: lay-downs, rock, dock posts at 3-4 ft. The added noise lets you make longer pauses without losing the fish's attention. Fails in heavy grass and past its depth range, and in very clear, pressured water where the quiet version is better.

## Retrieves

### Rattle crank
[**Retrieve-Rattle-crank**:: Steady medium retrieve letting the sound carry; keep bill ticking bottom.]

*When:* Stained water, wind

### Deflect and pause
[**Retrieve-Deflect-and-pause**:: Hit cover, stop, let it rise, then restart.]

*When:* Wood and rock

## Gear and knots

[**Line**:: 12-15 lb fluorocarbon (general practice)]

General practice: 12-15 lb fluorocarbon, medium-power 6'6-7' crankbait rod, loop knot. No hook spec was cited.

## Hardware and tuning

Check that the rattle moves freely before fishing; the item shows a clear removable-style bill and split rings with two trebles. Tune the line tie if the bait tracks off center.

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 1 colorways, 1 lures |
| Cited depth | 3 to 4 ft |
| Depth rank in category | 17 of 22 models with a cited depth (1 = deepest) |
| Similar depth | [[13-fishing-jabber-jaw-60\|13 Fishing Jabber Jaw 60]], [[13-fishing-scamp-1-5\|13 Fishing Scamp 1.5]], [[6th-sense-crush-100x\|6th Sense Crush 100X Squarebill]], [[lucky-craft-lc-1-5-squarebill\|Lucky Craft LC 1.5 Silent Squarebill]], [[rapala-bx-brat-06\|Rapala BX Brat 06]] |
| Buoyancy | floating; 8 other crankbaits share it |
| Sound | single-knocker; 0 other crankbaits share it |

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

Versus the silent LC 1.5: same size and depth, adds sound. Versus other inventory squarebills it is the small, loud option.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[lucky-craft-lc-1-5-squarebill\|Lucky Craft LC 1.5 Silent Squarebill]] | same type (crankbait); same subtype (squarebill); depth overlap (3 to 4 ft vs 3 to 4 ft); both floating; shared cover: chunk-rock, riprap, wood; shared season: post-spawn, pre-spawn; shared clarity: clear, stained | 10 |
| [[6th-sense-crush-100x\|6th Sense Crush 100X Squarebill]] | same type (crankbait); same subtype (squarebill); both floating; both loud; shared cover: docks, riprap, wood; shared clarity: clear, stained | 16 |
| [[livetarget-bluegill-crankbait\|LiveTarget Bluegill Crankbait]] | same type (crankbait); both floating; shared season: post-spawn, pre-spawn, summer; shared clarity: clear, stained | 1 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Rattle Silence.** *(general practice)* The rattle chamber may become loose or silent over time, reducing effectiveness in stained water. Check that the internal components move freely before casting. If the sound is muted, inspect the seal and ensure no debris blocks the movement. This fix relies on general maintenance practice for rattling baits.

**Problem: Tracking Drift.** *(general practice)* Squarebill crankbaits often track off-center due to line twist or improper tie. Adjust the line tie position on the eyelet to correct the wobble path. Ensure the bill is not bent and that the split rings allow free rotation. This adjustment follows standard tuning methods for hard baits.

**Problem: Hook Snags.** *(general practice)* Fishing near wood, riprap, or chunk-rock increases snag risk on treble hooks. Replace bent hooks immediately to maintain hook-up ratio. Consider using split rings that allow the bait to pivot away from cover. This hardware check is standard for squarebill use in heavy cover.

**FAQ: Best Line Type?** Use fluorocarbon line between twelve and fifteen pounds test. This provides abrasion resistance against rock and wood while maintaining sensitivity for detecting pauses. The general recommendation supports the lure's action in both clear and stained water conditions.

**FAQ: When to Use?** Deploy during pre-spawn, post-spawn, and summer seasons. Target structure like docks, wood, and riprap. The floating design allows pauses that trigger strikes when bass hold near cover. This timing aligns with typical bass activity patterns for squarebill crankbaits.

**pre-spawn.** Target bass holding near wood or riprap as water warms. The squarebill deflects off cover effectively, allowing you to work docks and chunk-rock without snagging. Use a steady retrieve with pauses to let the bait sink slightly into strikes. This finish works in both stained and clear conditions.

**post-spawn.** Fish move toward cover after spawning. Throw this lure along chunk-rock and wood edges. The compact hull provides a wide wobble that triggers reaction strikes. Pause the retrieve to mimic injured prey. Fluorocarbon line helps maintain sensitivity when detecting subtle bites near structure.

**summer.** Bass often seek shade under docks or around deep wood. The floating action allows you to pause the bait in these shaded areas. Steady retrieves with intermittent stops keep the lure in the strike zone. This finish remains visible in clear water while the rattle aids detection in stained conditions.

**When not to throw it.** *(general practice)* Avoid using this squarebill in extremely shallow, weed-heavy flats where the bill will constantly snag. It is less effective for targeting suspended fish in open water without nearby cover. Do not use if you need a deep-diving lure for bottom-hugging bass far from structure.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## All catalog colorways

> [!example]- 5 colorways listed by the retailer (0 marked as in my box)
> Reference thumbnails from the retailer's colorway list (private, local files; source page linked below). An 'in my box' tag means a confirmed colorway of mine has the same name.
>
> | | | | |
> |---|---|---|---|
> | ![[catalog-lucky-craft-lc-1-5-drs-01-american-shad.webp\|110]]<br>American Shad | ![[catalog-lucky-craft-lc-1-5-drs-02-be-gill.webp\|110]]<br>BE Gill | ![[catalog-lucky-craft-lc-1-5-drs-03-pearl-threadfin.webp\|110]]<br>Pearl Threadfin | ![[catalog-lucky-craft-lc-1-5-drs-04-to-chart.webp\|110]]<br>TO Chart |
> | ![[catalog-lucky-craft-lc-1-5-drs-05-to-shad.webp\|110]]<br>TO Shad |  |  |  |

### Best fits by water type (name-based, general practice)

| Water | Colorways (strongest first) |
|---|---|
| tannic | TO Chart |
| stained | TO Chart |
| clear | American Shad, Pearl Threadfin, TO Shad |

*Family is inferred from each colorway name by keyword rules, then rated for each water type with the same rule table used for my own lures (see [[guide-north-florida-water-types|North Florida water types]]). It is not a popularity ranking: no sales or catch data is used. Source: [retailer page](https://www.tacklewarehouse.com/Lucky_Craft_LC_15_DRS_Squarebill_Crankbaits/descpage-LCLCDRS.html).*

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[lucky-craft-lc-1-5-drs-gold-black-hologram\|gold black hologram]] | 1 | medium |

> [!methodology-and-sources]- Sources
> - https://www.tacklewarehouse.com/Lucky_Craft_LC_15_DRS_Squarebill_Crankbaits/descpage-LCLCDRS.html
> - Color chart: https://www.tacklewarehouse.com/Lucky_Craft_LC_15_DRS_Squarebill_Crankbaits/descpage-LCLCDRS.html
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

1. **[[lucky-craft-lc-1-5-squarebill|Lucky Craft LC 1.5 Silent Squarebill]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

2. **[[moc-brand-lucky-craft|Lucky Craft brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

3. **[[moc-category-crankbait|Crankbaits]]**
   - *Connection*: How this bait fits next to other crankbaits.

4. **[[moc-color-custom-specialty|Custom / Specialty]]**
   - *Connection*: Dominant color family among these colorways.

