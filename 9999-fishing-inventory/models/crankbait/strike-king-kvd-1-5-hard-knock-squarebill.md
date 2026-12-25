---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/crankbait/squarebill
- fishing/brand/strike-king
aliases:
- Strike King KVD 1.5 Hard Knock Squarebill
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-crankbait]]'
link-related:
- '[[moc-brand-strike-king]]'
- '[[strike-king-kvd-1-5-squarebill]]'
- '[[strike-king-kvd-2-5-squarebill]]'
model_slug: strike-king-kvd-1-5-hard-knock-squarebill
brand: Strike King
model: KVD 1.5 Hard Knock Squarebill
size_label: '1.5'
category: crankbait
subcategory: squarebill
colorways_in_inventory: 7
total_quantity: 7
length_in: 2.75
weight_oz: 0.375
depth_min_ft: 3
depth_max_ft: 5
sound_profile: rattle
clarities:
- stained
- muddy
cover:
- rock
- stumps
- laydowns
- shallow-grass
- docks
depth_mode: fixed-dive
regional_fit_tannic: strong
regional_fit_stained: good
regional_fit_clear: good
---
# Strike King KVD 1.5 Hard Knock Squarebill

> [!abstract] Overview
> The Hard Knock is the rattling version of the KVD 1.5 squarebill. Tackle Warehouse describes it as using the same proven size and shape as the original, with a Hard Knock rattle system; its spec row reads 2-3/4 inches, 3/8 ounce, 3-5 feet. That 2-3/4 inch figure is larger than the 2-1/4 inch listed for the silent 1.5, so I treat the length as a retailer listing that I could not cross-check against the body or packaging. The seven items here are almost all top-view photographs of baits with the HARD KNOCK stamp, so color matching is poor.

[**Inventory**:: 7 colorways, 7 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          squarebill                                     │
│ Length        2.75 in                                        │
│ Weight        0.375 oz                                       │
│ Buoyancy      unknown                                        │
│ Seasons       ○ pre-spawn ○ spawn ○ post-spawn ○ summer ○    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ● muddy ○ clear             │
│ In my box     7 lures, 7 colorways                           │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ···██···············
            3 to 5 ft
```

### Colors I carry

```chart
type: bar
labels: ["chartreuse-bright", "craw-red", "custom-specialty", "shad-natural"]
series:
  - title: "Lures"
    data: [2, 2, 2, 1]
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
| length_in | 2.75 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_KVD_15_Hard_Knock_Squarebill_Crankbait/descpage-SKHK15.html) |
| weight_oz | 0.375 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_KVD_15_Hard_Knock_Squarebill_Crankbait/descpage-SKHK15.html) |
| depth_min_ft | 3 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_KVD_15_Hard_Knock_Squarebill_Crankbait/descpage-SKHK15.html) |
| depth_max_ft | 5 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_KVD_15_Hard_Knock_Squarebill_Crankbait/descpage-SKHK15.html) |
| sound_profile | rattle | retailer | [source](https://www.tacklewarehouse.com/Strike_King_KVD_15_Hard_Knock_Squarebill_Crankbait/descpage-SKHK15.html) |

## How it works

The rattle system lets the bait knock as it deflects, adding a sound signature the silent HC models lack. The body shape and squarebill lip are the same family, so the wandering, searching action carries over, while the knocker adds noise on every contact. General practice: that noise carries farther and is useful in stained water, but may put off heavily pressured fish.

## Conditions and forage

Use it where the silent 1.5 would be too quiet: stained or muddy water, windy days, low light, and fish that need help finding the bait. In stained water, bright chartreuse and red craw patterns make sense. In ultra-clear water or on pressured lakes, step back to the silent version.

| Tactic profile | |
|---|---|
| Water clarity | stained, muddy |
| Cover | rock, stumps, laydowns, shallow-grass, docks |
| Target species | bass |

## Cover tactics

Same shallow targets as the 1.5: rock, stumps, laydowns, sparse grass, and docks, at 3-5 feet. The rattle is most useful around isolated cover, where a bass may not otherwise notice the bait, and least useful in already noisy places like boat traffic or heavy current.

## Retrieves

### Crank-and-deflect
[**Retrieve-Crank-and-deflect**:: Reel steadily so the bait contacts cover; the knocker clacks on contact.]

*When:* Stained water around rock or wood

### Pause and tick
[**Retrieve-Pause-and-tick**:: Stop the bait for a second after a deflection so the rattle settles, then resume (general practice).]

*When:* Fish following

### Fast shallow cover run
[**Retrieve-Fast-shallow-cover-run**:: Speed up to maximize noise and vibration.]

*When:* Aggressive spring fish

## Gear and knots

[**Line**:: 10-12 lb fluorocarbon]
[**Rod**:: 7' medium-power cranking rod]
[**Knot**:: loop knot]

A 7' medium-power cranking rod with 10-12 lb fluorocarbon, general practice, not manufacturer spec. A loop knot keeps the bait free to roll; a standard knot is acceptable on small baits.

## Hardware and tuning

The rattle is internal, so there is nothing to tune; verify that it still clacks, because a stuck or filled rattle chamber makes the bait silent. Standard hook and ring maintenance applies. Tune the line-tie as with any squarebill.

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 7 colorways, 7 lures |
| Cited depth | 3 to 5 ft |
| Depth rank in category | 14 of 22 models with a cited depth (1 = deepest) |
| Similar depth | [[13-fishing-jabber-jaw-60\|13 Fishing Jabber Jaw 60]], [[13-fishing-scamp-1-5\|13 Fishing Scamp 1.5]], [[6th-sense-crush-100x\|6th Sense Crush 100X Squarebill]], [[lucky-craft-lc-1-5-drs\|Lucky Craft LC 1.5 DRS]], [[lucky-craft-lc-1-5-squarebill\|Lucky Craft LC 1.5 Silent Squarebill]] |
| Sound | rattle; 3 other crankbaits share it |

Built from cited specs only; see [[guide-depth-coverage|Depth coverage]] and [[guide-pick-a-bait|Pick a bait]] for the whole box.

## Regional fit: North Florida

[**Depth-Mode**:: fixed-dive (sourced max depth present)]

| Water type | Fit |
|---|---|
| tannic | strong |
| stained | good |
| clear | good |

*Basis: general practice, rule-derived from this bait's traits (sound, depth, category); see [[guide-north-florida-water-types|North Florida water types]]. Adjust after you fish it.*

- rattle/sound helps in low visibility
- shallow diver: fits grass lines and wood

## Compared with other models in this inventory

Compared with the silent 1.5, the Hard Knock adds a knocker and, per TW, a longer 2-3/4 inch body and slightly shallower 3-5 ft depth. Choose it for stained or windy water; choose the silent 1.5 for clear or pressured water.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[lucky-craft-lc-1-5-drs\|Lucky Craft LC 1.5 DRS]] | same type (crankbait); same subtype (squarebill); depth overlap (3 to 5 ft vs 3 to 4 ft); both loud | 1 |
| [[6th-sense-crush-100x\|6th Sense Crush 100X Squarebill]] | same type (crankbait); same subtype (squarebill); depth overlap (3 to 5 ft vs 2 to 5 ft); both loud; shared cover: docks, laydowns, rock, stumps | 16 |
| [[strike-king-hybrid-hunter\|Strike King Hybrid Hunter 3.5]] | same type (crankbait); depth overlap (3 to 5 ft vs 3 to 5 ft); both loud; shared cover: docks, laydowns, rock | 3 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Silent Rattle.** The internal rattle may become stuck or fill with debris, rendering the lure silent. Verify the clacking sound before casting. If it fails to knock, the bait loses its primary advantage in stained water. This issue is specific to this model's design and requires inspection rather than tuning.

**Problem: Hook Snags.** *(general practice)* Squarebills are designed to deflect off cover like rocks and stumps, but hooks still snag on heavy laydowns or docks. Use a loop knot for better action and check split rings regularly. If the bait hangs up, jerk sharply to free it rather than pulling steadily.

**Problem: Line Wear.** Contact with rocks and docks abrades line quickly. Use ten to twelve pound fluorocarbon as recommended for durability and sensitivity. Inspect the leader after each session for nicks. Replace worn sections immediately to prevent break-offs during hard strikes from bass.

**FAQ: When to use this lure?** Use it in stained or muddy water where sound travels farther than sight. The knocker adds noise on deflection, helping locate bass near cover like stumps and docks. It works well when fish are pressured and need a louder signature to trigger strikes.

**FAQ: How to retrieve it?** Reel steadily so the bait contacts cover and the knocker clacks. Pause after a deflection to let bass strike. Use a seven-foot medium-power rod for control. The wandering action mimics baitfish searching for food, making pauses effective triggers.

**Spring.** Target shallow cover like docks and laydowns where bass hold during spawning. Reel steadily to let the squarebill deflect off structure, triggering the internal knocker. Pause after each deflection to let the bait settle. The noise attracts fish in stained water without spooking them in clear conditions.

**Summer.** Fish around rock piles and stumps in deeper zones. Maintain a steady retrieve to keep the bait within its operating depth range. The clacking sound helps locate fish in muddy water. Use a loop knot for natural action. Pause briefly after hitting cover to trigger strikes from wary bass.

**Fall.** Focus on shallow grass edges and stump fields as bass feed aggressively. The wandering action mimics fleeing baitfish. Reel steadily, allowing the squarebill to bump into cover. The added noise from the knocker draws attention in stained conditions. Pause after deflections to let the bait hover.

**Winter.** *(general practice)* Slow down the retrieve significantly near deep rock structures and docks. Bass are lethargic, so let the bait drift slightly after each pause. The sound signature helps locate inactive fish in cold, stained water. Keep tension light to feel subtle bites through the fluorocarbon line.

**When not to throw it.** Avoid using this lure in heavily pressured clear water where noise may deter cautious fish. Do not cast into tight spaces where the squarebill lip might snag excessively. Skip it if the internal rattle is stuck or silent, as the sound signature is key to its effectiveness in stained conditions.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## All catalog colorways

> [!example]- 23 colorways listed by the retailer (2 marked as in my box)
> Reference thumbnails from the retailer's colorway list (private, local files; source page linked below). An 'in my box' tag means a confirmed colorway of mine has the same name.
>
> | | | | |
> |---|---|---|---|
> | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-01-chart-black-back.webp\|110]]<br>Chart Black Back (mine) | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-02-chartreuse-sexy-shad.webp\|110]]<br>Chartreuse Sexy Shad | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-03-gizzard-shad.webp\|110]]<br>Gizzard Shad | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-04-natural-shad.webp\|110]]<br>Natural Shad |
> | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-05-sexy-shad.webp\|110]]<br>Sexy Shad | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-06-blue-craw.webp\|110]]<br>Blue Craw | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-07-bluegill.webp\|110]]<br>Bluegill | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-08-chart-blue-black-splatterback.webp\|110]]<br>Chart Blue Black Splatterback |
> | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-09-chart-perch.webp\|110]]<br>Chart Perch | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-10-green-gizzard-shad.webp\|110]]<br>Green Gizzard Shad | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-11-moon-juice.webp\|110]]<br>Moon Juice | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-12-oyster.webp\|110]]<br>Oyster |
> | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-13-tennessee-shad.webp\|110]]<br>Tennessee Shad | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-14-the-shizzle.webp\|110]]<br>The Shizzle | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-15-tn-shad-2-0.webp\|110]]<br>TN Shad 2.0 | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-16-brown-craw.webp\|110]]<br>Brown Craw |
> | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-17-chili-craw.webp\|110]]<br>Chili Craw (mine) | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-18-db-craw.webp\|110]]<br>DB Craw | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-19-delta-red.webp\|110]]<br>Delta Red | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-20-fire-craw.webp\|110]]<br>Fire Craw |
> | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-21-green-tomato.webp\|110]]<br>Green Tomato | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-22-brown-org-belly-craw.webp\|110]]<br>Brown Org Belly Craw | ![[catalog-strike-king-kvd-1-5-hard-knock-squarebill-23-phantom-watermelon-red-craw.webp\|110]]<br>Phantom Watermelon Red Craw |  |

### Best fits by water type (name-based, general practice)

| Water | Colorways (strongest first) |
|---|---|
| tannic | Chart Black Back (mine), Chili Craw (mine), Blue Craw, Brown Craw, Brown Org Belly Craw, Chart Blue Black Splatterback |
| stained | Chart Black Back (mine), Chili Craw (mine), Blue Craw, Brown Craw, Brown Org Belly Craw, Chart Blue Black Splatterback |
| clear | Bluegill, Gizzard Shad, Green Gizzard Shad, Green Tomato, Natural Shad, Oyster |

*Family is inferred from each colorway name by keyword rules, then rated for each water type with the same rule table used for my own lures (see [[guide-north-florida-water-types|North Florida water types]]). It is not a popularity ranking: no sales or catch data is used. Source: [retailer page](https://www.tacklewarehouse.com/Strike_King_KVD_15_Hard_Knock_Squarebill_Crankbait/descpage-SKHK15.html).*

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[strike-king-kvd-1-5-hard-knock-squarebill-chartreuse-gray-back-red-gill\|Chart Black Back]] | 1 | medium |
| [[strike-king-kvd-1-5-hard-knock-squarebill-red-orange-black-speckle-craw\|Chili Craw]] | 1 | medium |
| [[strike-king-kvd-1-5-hard-knock-squarebill-dark-red-black-bars-orange-belly\|dark red back with black bars, orange belly]] | 1 | medium |
| [[strike-king-kvd-1-5-hard-knock-squarebill-gray-silver-black-bars-copper-spots\|gray/silver body, black bars with blue sheen, copper spots, orange head]] | 1 | medium |
| [[strike-king-kvd-1-5-hard-knock-squarebill-gold-black-head-brown-scales\|metallic gold body, black head/back, brown scale print, black spot]] | 1 | medium |
| [[strike-king-kvd-1-5-hard-knock-squarebill-pearl-gray-back-chartreuse-line\|pearl white with blue glitter, gray back, yellow-chartreuse lateral line]] | 1 | medium |
| [[strike-king-kvd-1-5-hard-knock-squarebill-pearl-white-gray-back-black-spot\|pearl white, gray scaled back, black spot]] | 1 | medium |

> [!methodology-and-sources]- Sources
> - https://www.tacklewarehouse.com/Strike_King_KVD_15_Hard_Knock_Squarebill_Crankbait/descpage-SKHK15.html
> - Color chart: https://www.tacklewarehouse.com/Strike_King_KVD_15_Hard_Knock_Squarebill_Crankbait/descpage-SKHK15.html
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

1. **[[strike-king-kvd-1-5-squarebill|Strike King KVD 1.5 HC Squarebill (Silent)]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

2. **[[strike-king-kvd-2-5-squarebill|Strike King KVD 2.5 HC Squarebill (Silent)]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

3. **[[moc-brand-strike-king|Strike King brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

4. **[[moc-category-crankbait|Crankbaits]]**
   - *Connection*: How this bait fits next to other crankbaits.

