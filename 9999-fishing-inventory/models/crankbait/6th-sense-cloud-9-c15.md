---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/crankbait/deep-diver
- fishing/brand/6th-sense
aliases:
- 6th Sense Cloud 9 C15
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-crankbait]]'
link-related:
- '[[moc-brand-6th-sense]]'
- '[[6th-sense-cloud-9-c10]]'
model_slug: 6th-sense-cloud-9-c15
brand: 6th Sense
model: Cloud 9 C15
size_label: C15
category: crankbait
subcategory: deep-diver
colorways_in_inventory: 2
total_quantity: 2
length_in: 2.99
weight_oz: 1.0
depth_min_ft: 13
depth_max_ft: 17
sound_profile: rattle
seasons:
- pre-spawn
- summer
- fall
- winter
clarities:
- clear
cover:
- ledges
- points
- rock
- stumps
- bluff-walls
depth_mode: fixed-dive
regional_fit_tannic: good
regional_fit_stained: good
regional_fit_clear: good
---
# 6th Sense Cloud 9 C15

> [!abstract] Overview
> The C15 is the offshore tool of the Cloud 9 family in this inventory: 76mm, a full 1 oz, rated 13-17 ft, with #1 black nickel trebles. You have two examples, a blue-back pearl with a pink gill blush and a green-back orange perch (the latter photographed from above as well as the side); official color names are unconfirmed. This bait is for ledges, deeper points and channel breaks, the water where the C10 stops touching bottom. Pick it up when you know where the fish are and need to reach them.

[**Inventory**:: 2 colorways, 2 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          deep-diver                                     │
│ Length        2.99 in                                        │
│ Weight        1.0 oz                                         │
│ Buoyancy      unknown                                        │
│ Seasons       ● pre-spawn ○ spawn ○ post-spawn ● summer ●    │
│               fall ● winter                                  │
│ Water         ○ tannic ○ stained ○ muddy ● clear             │
│ In my box     2 lures, 2 colorways                           │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ·············████···
            13 to 17 ft
```

### Colors I carry

```chart
type: bar
labels: ["shad-natural", "perch-firetiger"]
series:
  - title: "Lures"
    data: [1, 1]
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
| length_in | 2.99 | manufacturer | [source](https://6thsensefishing.com/products/cloud-series) |
| weight_oz | 1.0 | manufacturer | [source](https://6thsensefishing.com/products/cloud-series) |
| depth_min_ft | 13 | manufacturer | [source](https://6thsensefishing.com/products/cloud-series) |
| depth_max_ft | 17 | manufacturer | [source](https://6thsensefishing.com/products/cloud-series) |
| hook_size | #1 | manufacturer | [source](https://6thsensefishing.com/products/cloud-series) |
| hook_type | black nickel treble | manufacturer | [source](https://6thsensefishing.com/products/cloud-series) |
| sound_profile | rattle | retailer | [source](https://www.tacklewarehouse.com/6th_Sense_Cloud_9_Series_C15_Crankbaits/descpage-6SC15.html) |

## How it works

At an ounce the C15 behaves differently from the lighter C-series baits. The mass gives it momentum, so the wobble is wider and slower and the recovery after a bottom hit is a heavier kick you feel in the rod. The long bill sets running depth, and the 1 oz body gets down with less line out, so you load the rod and feel the bill's vibration clearly. The weight also casts far, which matters when you need to reach past a ledge and bring the bait up the slope. The flip side is that any weed or debris on the hooks kills the action, so check after each snag.

## Conditions and forage

Summer and early fall are prime: bass hold on offshore ledges and brush piles at 14-18 ft, feeding on shad that cruise the drop. It also works pre-spawn on deep points in clear reservoirs, and in winter when fish sit heavy on bottom at 15 ft or more and you drag it slowly. Forage is shad first; the orange-barred perch pattern imitates bluegill or perch along rock bluffs. It fails when fish suspend above 12 ft or when wind and current keep you from holding depth. (General practice, not sourced to 6th Sense.)

| Tactic profile | |
|---|---|
| Water clarity | clear |
| Season | pre-spawn, summer, fall, winter |
| Cover | ledges, points, rock, stumps, bluff-walls |
| Forage | shad, bluegill, perch |
| Target species | bass |

## Cover tactics

Deep structure is the cover: ledge edges, rock piles, hump tops, channel-bend brush, stump rows at 15 ft. The best cast tracks along the structure so the bait stays at depth for the whole retrieve instead of crossing it; use electronics to find the edge and cast parallel. When the bill touches, pause and let the bait rise a foot, since fish often hit as it floats up. Over shell and gravel, a medium speed that keeps the bill ticking prevents it burying.

## Retrieves

### Ledge crawl
[**Retrieve-Ledge-crawl**:: Crank fast to reach depth, then slow to a drag along the ledge with the bill on bottom; pause when you feel brush or rock.]

*When:* Fish on deep ledge, bright sky or post-front

### Burn and pause
[**Retrieve-Burn-and-pause**:: Reel hard for 5-10 turns, stop a beat, resume. The pause lets the weight settle and the bait rises on the restart.]

*When:* Summer fish chasing shad on points

### Sweep and slack
[**Retrieve-Sweep-and-slack**:: Sweep the rod to the side to move the bait, then reel up the slack. Deflection strikes are common as the pace changes.]

*When:* Heavier cover at 14 ft and deeper

## Gear and knots

[**Line**:: 12-15 lb fluorocarbon or lighter]
[**Rod**:: 7'6" to 8' heavy crankbait rod in glass or composite]
[**Reel ratio**:: 5.x:1 big-capacity baitcaster]
[**Knot**:: Loop knot at the nose]

General practice, not manufacturer guidance: a 7'6" to 8' heavy crankbait rod in glass or composite with a big-capacity 5.x:1 baitcaster that can handle a 1 oz load, and 12-15 lb fluorocarbon or lighter to chase depth. Light line approaches 17 ft; heavy line caps it nearer 13. Loop knot at the nose.

## Hardware and tuning

Manufacturer spec: #1 black nickel trebles, which are stout and rarely need upgrading; sharpen after rocky contact. The line tie sets the track, so if the bait rolls or veers, bend it back with pliers. If you replace hooks, replace split rings with equally strong ones, since the heavy body stresses cheap rings.

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 2 colorways, 2 lures |
| Cited depth | 13 to 17 ft |
| Depth rank in category | 2 of 22 models with a cited depth (1 = deepest) |
| Similar depth | [[strike-king-5xd\|Strike King Pro Model 5XD]], [[strike-king-6xd\|Strike King Pro Model 6XD]], [[tactical-bassin-dd-crank-75\|Tactical Bassin DD Crank 75]] |
| Sound | rattle; 3 other crankbaits share it |

Built from cited specs only; see [[guide-depth-coverage|Depth coverage]] and [[guide-pick-a-bait|Pick a bait]] for the whole box.

## Regional fit: North Florida

[**Depth-Mode**:: fixed-dive (sourced max depth present)]

| Water type | Fit |
|---|---|
| tannic | good |
| stained | good |
| clear | good |

*Basis: general practice, rule-derived from this bait's traits (sound, depth, category); see [[guide-north-florida-water-types|North Florida water types]]. Adjust after you fish it.*

- rattle/sound helps in low visibility
- dives 17 ft: most North Florida tannic grass/river edges are shallower

## Compared with other models in this inventory

The C10 is the shallower, lighter sibling (8-12 ft, 5/8 oz); the C20 (89mm, 1.6 oz, 16-22 ft) and C25 (95mm, 1.9 oz, 23-27 ft) go deeper. The C15 is the first in the line that needs a stout rod because of the weight, and next to the lipped squarebills in this inventory it is not a cover bait at all but a bottom-contact structure crank.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[tactical-bassin-dd-crank-75\|Tactical Bassin DD Crank 75]] | same type (crankbait); same subtype (deep-diver); both loud; shared cover: ledges, points, rock; shared forage: bluegill, shad; shared season: fall, summer; shared clarity: clear | 2 |
| [[13-fishing-cliff-banger-70\|13 Fishing Cliff Banger 70]] | same type (crankbait); same subtype (deep-diver); shared cover: bluff-walls, ledges, points; shared forage: bluegill, shad; shared season: fall, pre-spawn, summer; shared clarity: clear | 15 |
| [[6th-sense-cloud-9-c10\|6th Sense Cloud 9 C10]] | same type (crankbait); same subtype (deep-diver); both loud; shared forage: bluegill, perch, shad; shared season: fall, pre-spawn, summer | 9 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Hook fouling.** Weeds or debris on the trebles kills the wide wobble action. Check hooks after every snag to restore proper movement. The heavy body stresses cheap split rings, so replace them with equally strong hardware if you swap out the black nickel trebles.

**Problem: Veering or rolling.** If the bait rolls or veers off track, bend the line tie back with pliers to correct the path. The mass gives it momentum, so a misaligned nose causes significant deviation. Ensure the loop knot at the nose is secure and centered to maintain straight tracking through clear water.

**Problem: Dull hooks.** Black nickel trebles are stout but lose sharpness after rocky contact. Sharpen them regularly to ensure solid hooksets when dragging along ledges or bluff-walls. The heavy kick upon recovery helps feel bottom structure, so keep points keen for maximum retention on bass hiding near rock cover.

**FAQ: How deep does it run?** The long bill sets a running depth between thirteen and seventeen feet. The one-ounce body gets down with less line out, allowing you to load the rod and feel vibration clearly. This makes it effective for reaching past ledges and bringing the bait up slopes without excessive line stretch.

**FAQ: What line should I use?** Use twelve to fifteen pound fluorocarbon or lighter line for best performance. A loop knot at the nose is recommended to allow natural wobble. Pair this with a seven-foot-six-inch to eight-foot heavy crankbait rod in glass or composite to feel the bill's vibration clearly through the water column.

**pre-spawn.** Target bass holding near ledges and points before they move shallow. Cast past the break and retrieve slowly along the bottom contour. The heavy body maintains momentum through the wobble, allowing you to cover water efficiently while keeping the bill in contact with structure.

**summer.** Fish deep bluff-walls and rock piles where bass seek cooler temperatures. Use a slow drag retrieve to keep the lure near the bottom without spooking fish in clear water. Pause briefly when the bill hits hard structure to trigger reaction strikes from lethargic predators hiding in cover.

**fall.** Focus on stumps and rocky points as bass follow shad and bluegill into deeper channels. Maintain a steady retrieve speed that keeps the crankbait within its maximum depth range. The wide wobble imitates injured forage, attracting attention from fish feeding aggressively before winter dormancy sets in.

**winter.** Slow down the retrieve significantly to match sluggish bass metabolism. Target deep ledges and rock structures where fish hold tight to cover. Let the lure sink fully before beginning a minimal drag along the bottom. The heavy kick upon recovery helps detect subtle bites in cold, clear water conditions.

**When not to throw it.** *(general practice)* Avoid using this deep-diver in shallow weed beds or around heavy timber where the long bill will snag frequently. The heavy body and stout hooks make it unsuitable for finesse presentations in tight quarters. Do not cast into dense vegetation as debris on the trebles will ruin the action and require constant cleaning.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[6th-sense-cloud-9-c15-blue-back-pearl-pink-gill\|blue back pearl pink gill]] | 1 | low |
| [[6th-sense-cloud-9-c15-green-back-orange-perch\|green back orange perch]] | 1 | medium |

> [!methodology-and-sources]- Sources
> - https://6thsensefishing.com/products/cloud-series
> - https://www.tacklewarehouse.com/6th_Sense_Cloud_9_Series_C15_Crankbaits/descpage-6SC15.html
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

1. **[[6th-sense-cloud-9-c10|6th Sense Cloud 9 C10]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

2. **[[moc-brand-6th-sense|6th Sense brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

3. **[[moc-category-crankbait|Crankbaits]]**
   - *Connection*: How this bait fits next to other crankbaits.

4. **[[moc-color-perch-firetiger|Perch / Fire Tiger]]**
   - *Connection*: Dominant color family among these colorways.

