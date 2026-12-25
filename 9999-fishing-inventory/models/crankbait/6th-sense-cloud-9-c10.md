---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/crankbait/deep-diver
- fishing/brand/6th-sense
aliases:
- 6th Sense Cloud 9 C10
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-crankbait]]'
link-related:
- '[[moc-brand-6th-sense]]'
- '[[6th-sense-cloud-9-c15]]'
- '[[6th-sense-curve-55]]'
- '[[6th-sense-crush-100x]]'
model_slug: 6th-sense-cloud-9-c10
brand: 6th Sense
model: Cloud 9 C10
size_label: C10
category: crankbait
subcategory: deep-diver
colorways_in_inventory: 9
total_quantity: 9
length_in: 2.64
weight_oz: 0.625
depth_min_ft: 8
depth_max_ft: 12
sound_profile: rattle
seasons:
- pre-spawn
- post-spawn
- summer
- fall
cover:
- points
- flats
- rock
- chunk-rock
- riprap
- wood
depth_mode: fixed-dive
regional_fit_tannic: good
regional_fit_stained: good
regional_fit_clear: good
---
# 6th Sense Cloud 9 C10

> [!abstract] Overview
> The C10 is the middle diver in the five-model Cloud 9 line: 67mm, 5/8 oz, rated 8-12 ft by the manufacturer, with #2 black nickel trebles. It is what you tie on when the fish have left the 4-8 ft shelf (C6 territory) but are not yet on the 15-ft-plus ledges that call for a C15 or C20. The nine colorways in this inventory (chartreuse and blue-back patterns, pearl holographic shads, a perch, a bluegill, a purple-back chartreuse) cover most clarity situations. Their official color names are unconfirmed; see the chart verification file.

[**Inventory**:: 9 colorways, 9 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          deep-diver                                     │
│ Length        2.64 in                                        │
│ Weight        0.625 oz                                       │
│ Buoyancy      unknown                                        │
│ Seasons       ● pre-spawn ○ spawn ● post-spawn ● summer ●    │
│               fall ○ winter                                  │
│ Water         ○ tannic ○ stained ○ muddy ○ clear             │
│ In my box     9 lures, 9 colorways                           │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ········████········
            8 to 12 ft
```

### Colors I carry

```chart
type: bar
labels: ["chartreuse-bright", "shad-natural", "perch-firetiger", "bluegill-green"]
series:
  - title: "Lures"
    data: [3, 3, 2, 1]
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
| length_in | 2.64 | manufacturer | [source](https://6thsensefishing.com/products/cloud-series) |
| weight_oz | 0.625 | manufacturer | [source](https://6thsensefishing.com/products/cloud-series) |
| depth_min_ft | 8 | manufacturer | [source](https://6thsensefishing.com/products/cloud-series) |
| depth_max_ft | 12 | manufacturer | [source](https://6thsensefishing.com/products/cloud-series) |
| hook_size | #2 | manufacturer | [source](https://6thsensefishing.com/products/cloud-series) |
| hook_type | black nickel treble | manufacturer | [source](https://6thsensefishing.com/products/cloud-series) |
| sound_profile | rattle | retailer | [source](https://www.tacklewarehouse.com/6th_Sense_Cloud_9_Series_C10_Crankbaits/descpage-6SC10.html) |

## How it works

The C10 is a short, fat, clear-billed body whose long lip does the work: it gets down quickly and stays down, so the action is a moderately wide, steady wobble instead of a tight shimmy. When the bill hits bottom or rock it stalls, the body kicks up and sideways, then resumes running. That stall-and-recover moment is the trigger, so the bait's value is the number of contacts you can arrange per cast. 6th Sense markets the series on consistent action and extra bottom contact. At 5/8 oz it casts well on a baitcaster yet is light enough to feel the bill through the rod tip, so you notice when weeds or a hung hook have fouled the action.

## Conditions and forage

Reach for the C10 when bass are on mid-depth structure: secondary points, channel swings, shell and gravel flats at 8-12 ft, and the first drop off a bank. It shines in late pre-spawn and post-spawn when fish stage on the first deep structure off spawning flats, and in fall when shad push into creek mouths. In cold water slow the retrieve to a crawl; in summer burn it past brush piles where baitfish stack. Forage match is shad first, then bluegill, and with the perch and orange patterns, perch or craw. (General practice, not sourced to 6th Sense.) It fails when fish are suspended high over deep water, because an 8-12 ft diver runs under them, and when the bite is in 2-4 ft, where it is too deep and will foul.

| Tactic profile | |
|---|---|
| Season | pre-spawn, post-spawn, summer, fall |
| Cover | points, flats, rock, chunk-rock, riprap, wood |
| Forage | shad, bluegill, perch, craw |
| Target species | bass |

## Cover tactics

The C10 is a structure bait first and a cover bait second. Cast beyond a hard-bottom point or hump and bring the bait over it so it reaches full depth just before the high spot, then let it ride up and over, banging rock or shell. Around standing timber and brush piles the clear bill ticks limbs and deflects at an angle; keep the rod tip low, reel steadily to feel contact, then pause to float it up and off if it hangs. Chunk rock and riprap at the right depth are where it earns its keep: the bill hits first and shields the trebles. Avoid heavy submerged grass; where grass tops out at 8 ft the C10 will pick it up constantly.

## Retrieves

### Steady deep crank
[**Retrieve-Steady-deep-crank**:: Long cast, rod low, medium reel speed until full depth, then hold speed constant so the bait wobbles evenly and bumps whatever it crosses.]

*When:* Mid-depth points and flats with baitfish, bass active

### Stop-and-go deflection
[**Retrieve-Stop-and-go-deflection**:: Crank into cover, stop reeling the instant you feel contact, let the buoyant body rise a few inches, then resume. Most bites come on the restart.]

*When:* Hard cover (rock, shell, wood) with pressured or neutral fish

### Dragging contact
[**Retrieve-Dragging-contact**:: Slow the reel nearly to a crawl with a long rod, keeping the bill on the bottom and pausing on contact. The long bill acts as a guard, so hang-ups are fewer than you expect.]

*When:* Cold front, cold water, fish tight to bottom

## Gear and knots

[**Line**:: 10-14 lb fluorocarbon]
[**Rod**:: 7' to 7'6" medium-heavy crankbait rod in glass or composite]
[**Reel ratio**:: 5.x:1 to 6.x:1 baitcaster]
[**Knot**:: Loop knot (Non-Slip or Rapala loop); small round snap if a snap is used]

General practice, not manufacturer guidance: a 7' to 7'6" medium-heavy crankbait rod in glass or composite (the parabolic bend keeps trebles pinned and absorbs head shakes), a 5.x:1 to 6.x:1 baitcaster for steady cranking, and 10-14 lb fluorocarbon. Lighter line gets the C10 to or past its 12-ft rating; heavier line holds it shallower. A loop knot (Non-Slip or Rapala loop) lets the nose swing free and keeps the wobble open; if you use a snap, make it a small round one.

## Hardware and tuning

Manufacturer spec: #2 black nickel trebles. Out of the pack the bait should run straight; pull it through water beside the boat and if it veers, nudge the line tie a hair the opposite way with pliers. A heavier treble can slow the roll and deaden the action on a body this light, so stay at #2. Swap split rings for stronger ones if you replace hooks; keep hooks sharp, since bottom contact dulls points quickly.

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 9 colorways, 9 lures |
| Cited depth | 8 to 12 ft |
| Depth rank in category | 5 of 22 models with a cited depth (1 = deepest) |
| Similar depth | [[strike-king-3xd\|Strike King Pro Model 3XD]], [[strike-king-kvd-1-5-deep-squarebill\|Strike King KVD 1.5 Deep Diver Squarebill]], [[strike-king-kvd-1-5-flat-side\|Strike King KVD 1.5 HC Flat Side Crankbait]] |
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
- dives 12 ft: most North Florida tannic grass/river edges are shallower

## Compared with other models in this inventory

The C6 (65mm, 1/2 oz, 4-8 ft) is the shallower sibling and the C15 (76mm, 1 oz, 13-17 ft) runs deeper and heavier; the C10 sits where most day-to-day crankbait fishing happens. Versus the Crush squarebills in this inventory it is a structure tool rather than a cover tool; versus the Curve 55 (5-9 ft) it is deeper, bigger-billed and wobbles wider and more rhythmically.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[6th-sense-cloud-9-c15\|6th Sense Cloud 9 C15]] | same type (crankbait); same subtype (deep-diver); both loud; shared forage: bluegill, perch, shad; shared season: fall, pre-spawn, summer | 2 |
| [[13-fishing-cliff-banger-70\|13 Fishing Cliff Banger 70]] | same type (crankbait); same subtype (deep-diver); shared forage: bluegill, shad; shared season: fall, pre-spawn, summer | 15 |
| [[tactical-bassin-dd-crank-75\|Tactical Bassin DD Crank 75]] | same type (crankbait); same subtype (deep-diver); both loud; shared forage: bluegill, shad; shared season: fall, summer | 2 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Veering Action.** If the lure pulls left or right in the water, adjust the line tie. Use pliers to nudge the eyelet slightly opposite the drift direction. This simple tuning ensures a straight run, which is critical for maintaining consistent depth and wobble pattern during steady retrieves.

**Problem: Dull Hooks.** Bottom contact on rock or wood dulls treble points quickly. Check sharpness frequently by dragging a hook across your thumbnail; it should catch, not slide. Replace or sharpen hooks as needed to ensure proper penetration when bass strike during the stall-and-recover phase.

**Problem: Heavy Hardware.** Avoid upgrading to heavier treble hooks. On this light body, extra weight slows the roll and deadens the wobble action. Stick with the specified hook size to preserve the moderately wide, steady vibration that triggers strikes from bass holding near cover.

**FAQ: How do I tie this lure?** Use a loop knot such as a Non-Slip or Rapala loop to allow the bill to articulate freely. If you must use a snap, choose a small round snap to minimize interference with the diving angle and action mechanics.

**FAQ: What line should I use?** Ten to fourteen pound fluorocarbon is recommended. This line type offers good abrasion resistance against rock and wood while providing sufficient sensitivity to feel the bill contact bottom structure through a medium-heavy glass or composite rod.

**pre-spawn.** Target bass holding near rock or chunk-rock on points and flats. Crank the lure to full depth using a steady retrieve. When the bill contacts structure, pause briefly to let the body kick up, triggering strikes from fish guarding their pre-nesting sites. Use fluorocarbon line to feel bottom contact clearly through the rod tip.

**post-spawn.** Fish along riprap and wood cover where bass follow shad or bluegill. Maintain a consistent deep run, slowing the retrieve to a crawl if water remains cool. The stop-and-go technique near structure mimics injured forage. Keep hooks sharp as bottom contact dulls points quickly during heavy use.

**summer.** Focus on deep flats and rock ledges where bass seek cooler water. Crank steadily to maximum depth, allowing the long bill to hold position. Use a stop-and-go retrieve when hitting cover to create pauses that trigger reaction strikes. The wide wobble appeals to lethargic fish holding tight to structure.

**fall.** Target bass feeding on perch and craws near points and wood. Retrieve steadily to full depth, then slow to a crawl as water cools. The stall-and-recover action when hitting bottom or rock is key. Use a medium-heavy rod to feel the bill navigate through heavy cover without snagging.

**When not to throw it.** *(general practice)* Avoid this deep-diver in shallow water where the long bill will hit bottom prematurely, causing unnecessary snags. Do not use it when bass are holding tight to heavy vegetation that a crankbait cannot penetrate effectively. Skip it if fish are ignoring hard baits and preferring soft plastics or live bait presentations.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[6th-sense-cloud-9-c10-blue-back-chartreuse-sides\|blue back chartreuse sides]] | 1 | medium |
| [[6th-sense-cloud-9-c10-lime-back-white-belly\|Candy Citrus Shad]] | 1 | high |
| [[6th-sense-cloud-9-c10-purple-back-chartreuse\|Jaint Juice]] | 1 | high |
| [[6th-sense-cloud-9-c10-olive-gray-back-shad-bars\|olive gray back shad bars]] | 1 | medium |
| [[6th-sense-cloud-9-c10-olive-green-bluegill-blue-tail\|olive green bluegill blue tail]] | 1 | medium |
| [[6th-sense-cloud-9-c10-orange-gold-perch-green-head\|orange gold perch green head]] | 1 | medium |
| [[6th-sense-cloud-9-c10-pearl-holo-shad-gold-eye\|pearl holo shad gold eye]] | 1 | medium |
| [[6th-sense-cloud-9-c10-pearl-holo-shad-red-eye\|pearl holo shad red eye]] | 1 | medium |
| [[6th-sense-cloud-9-c10-yellow-green-perch-bars\|yellow green perch bars]] | 1 | medium |

> [!methodology-and-sources]- Sources
> - https://6thsensefishing.com/products/cloud-series
> - https://www.tacklewarehouse.com/6th_Sense_Cloud_9_Series_C10_Crankbaits/descpage-6SC10.html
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

1. **[[6th-sense-cloud-9-c15|6th Sense Cloud 9 C15]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

2. **[[6th-sense-curve-55|6th Sense Curve 55]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

3. **[[moc-brand-6th-sense|6th Sense brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

4. **[[moc-category-crankbait|Crankbaits]]**
   - *Connection*: How this bait fits next to other crankbaits.

