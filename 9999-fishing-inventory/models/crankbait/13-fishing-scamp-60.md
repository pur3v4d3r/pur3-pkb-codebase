---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/crankbait/squarebill
- fishing/brand/13-fishing
aliases:
- 13 Fishing Scamp 60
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
- '[[13-fishing-scamp-1-5]]'
model_slug: 13-fishing-scamp-60
brand: 13 Fishing
model: Scamp
size_label: '60'
category: crankbait
subcategory: squarebill
colorways_in_inventory: 7
total_quantity: 7
length_in: 2.375
weight_oz: 0.5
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
depth_mode: unknown
regional_fit_tannic: good
regional_fit_stained: good
regional_fit_clear: good
---
# 13 Fishing Scamp 60

> [!abstract] Overview
> The Scamp 60 is 13 Fishing's shallow squarebill. A retailer lists it as 2-3/8 in and 1/2 oz (the same dimensions as the model sold as Scamp 1.5, so the '60' stamp and the '1.5' print likely describe the same size class under two labels; I could not confirm that with a manufacturer page). Most bodies here carry a 'SCAMP 60' top print and black trebles, with one chrome lure that has a red belly treble and an unreadable print. It is the standard bank-and-cover crankbait: a clear carbon-style bill, a fat body and a floating, rising action.

[**Inventory**:: 7 colorways, 7 lures]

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
│ In my box     7 lures, 7 colorways                           │
└──────────────────────────────────────────────────────────────┘
```

### Colors I carry

```chart
type: bar
labels: ["chrome-flash", "translucent-ghost", "black-blue", "perch-firetiger", "craw-red"]
series:
  - title: "Lures"
    data: [2, 2, 1, 1, 1]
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
| length_in | 2.375 | retailer | [source](https://fishandsave.com/products/13-fishing-scamp-60-2-3-8-1-2-oz) |
| weight_oz | 0.5 | retailer | [source](https://fishandsave.com/products/13-fishing-scamp-60-2-3-8-1-2-oz) |

## How it works

A squarebill is built to be bumped into things. The short, square bill gives a wide, erratic wobble and kicks off wood and rock, which is how it keeps from hanging up. Retailer copy describes a thin carbon bill that transmits vibration to the rod, a body tapered toward the tail so the rear hook is not blocked, and a high-float design that rises quickly on a pause, a trait borrowed from balsa baits. That quick rise is why it works on a stop-and-go: the bait deflects, floats up, then bites again.

## Conditions and forage

Spring pre-spawn through post-spawn, when bass sit on shallow wood and rock, is prime time; it also works in the fall when fish chase shad into creeks. Stained water with chartreuse or craw colors, and clear water with shad or bluegill, are both fine. It fails in water deeper than three feet, in heavy mats and on calm, bright, cold days when fish want a slower and subtler bait.

| Tactic profile | |
|---|---|
| Water clarity | clear, stained, muddy |
| Season | pre-spawn, spawn, post-spawn, fall |
| Cover | wood, laydowns, stumps, riprap, chunk-rock, docks, shallow-grass |
| Forage | shad, bluegill, crawfish |
| Target species | largemouth bass |

## Cover tactics

Aim for the first thing in the water: stumps, laydowns, dock corners and riprap. The goal is contact, so cast past the cover and bring it in at a steady rate until it bumps, then pause. Parallel wind-blown banks and run it alongside rock. Around grass, run just above the tops and tick the weeds. Avoid very thick brush: the bait may deflect, but the trebles will hang.

## Retrieves

### Crank and bump
[**Retrieve-Crank-and-bump**:: Reel steadily until the bill contacts, then pause so it floats up and deflects away.]

*When:* Rock, riprap, wood

### Stop-and-go
[**Retrieve-Stop-and-go**:: Slow, steady reel with longer pauses than usual; the float-up triggers strikes.]

*When:* Pre-spawn, cold water

### Burn
[**Retrieve-Burn**:: Reel fast with a high-speed reel so the bait stays at the top of the water and blasts through the cover.]

*When:* Fall shad bite

### Rod-sweep deflection
[**Retrieve-Rod-sweep-deflection**:: Reel until you contact, then sweep the rod to the side to force the bait off at an angle.]

*When:* Laydowns and stump fields

## Gear and knots

[**Line**:: 12-15 lb fluorocarbon]
[**Rod**:: 6'10-7'2 medium-heavy, moderate tip]
[**Reel ratio**:: 6.x:1 to 7.x:1]
[**Knot**:: Non-slip loop knot]

12 to 15 lb fluorocarbon matches a 6'10 to 7'2 medium-heavy rod with a moderate tip. A 6.x:1 to 7.x:1 reel works for both slow-rolling and burning. A non-slip loop knot gives the nose freedom to swing. General squarebill practice, not a manufacturer recommendation.

## Hardware and tuning

Retailers disagree on the stock hooks (black nickel trebles vs Mustad Triple Grip), so check each bait. The black hooks seen here are consistent with either. One bait has a red belly treble, which is an aftermarket or color swap. Tune by bending the line tie slightly opposite to the direction the bait pulls off; the bill is durable but check for stress cracks after heavy rock use. Replace rusted trebles and keep the split rings tight.

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 7 colorways, 7 lures |
| Cited depth | none, so it cannot be ranked against the other 24 crankbaits |

Built from cited specs only; see [[guide-depth-coverage|Depth coverage]] and [[guide-pick-a-bait|Pick a bait]] for the whole box.

## Regional fit: North Florida

[**Depth-Mode**:: unknown (no cited depth)]

| Water type | Fit |
|---|---|
| tannic | good |
| stained | good |
| clear | good |

*Basis: general practice, rule-derived from this bait's traits (sound, depth, category); see [[guide-north-florida-water-types|North Florida water types]]. Adjust after you fish it.*

- no strong traits either way

## Compared with other models in this inventory

Versus the Jabber Jaw 60: the Scamp is the quiet, plastic-lip squarebill; the Jabber Jaw adds a metal blade and louder vibration. Versus the Scamp 1.5 in the inventory: likely the same bait; check the bill stamp (1-3FT) when sorting. Versus the Cliff Banger: the Scamp is the shallow bait; the Cliff Banger is for 12 to 15 feet.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[13-fishing-scamp-1-5\|13 Fishing Scamp 1.5]] | same type (crankbait); same subtype (squarebill); shared cover: chunk-rock, docks, laydowns, riprap; shared forage: bluegill, crawfish, shad; shared season: fall, post-spawn, pre-spawn, spawn; shared clarity: clear, muddy, stained | 1 |
| [[13-fishing-jabber-jaw-60\|13 Fishing Jabber Jaw 60]] | same type (crankbait); same subtype (squarebill); shared cover: chunk-rock, docks, laydowns, riprap; shared forage: bluegill, crawfish, shad; shared season: fall, post-spawn, pre-spawn, spawn; shared clarity: clear, muddy, stained | 15 |
| [[rapala-bx-brat-06\|Rapala BX Brat 06]] | same type (crankbait); same subtype (squarebill); shared cover: chunk-rock, docks, laydowns, riprap; shared forage: bluegill, crawfish, shad; shared season: fall, post-spawn, pre-spawn, spawn; shared clarity: clear, stained | 2 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Hook Snags.** Squarebills deflect off wood and rock by design, but heavy use can stress the bill. Check for cracks after bumping chunk-rock or riprap. If the bait hangs up frequently, ensure the rear hook is not blocked by the tapered body. Replace rusted trebles immediately to maintain sharpness and prevent lost fish.

**Problem: Line Twist.** Steady cranking with deflections can introduce twist into fluorocarbon lines. Use a non-slip loop knot to allow the lure to swim naturally without binding. If the line feels stiff or kinked, replace it. A moderate tip rod helps absorb shock when the bait kicks off cover, reducing sudden tension spikes.

**Problem: Tracking Issues.** If the lure pulls to one side, bend the line tie slightly opposite to the direction it drifts. This simple tuning adjustment corrects the wobble path. Ensure split rings are tight to prevent hardware shift during heavy retrieves. A balanced run ensures consistent vibration transmission through the carbon bill.

**FAQ: When to pause?** Pause the retrieve when the bait hits cover or after a deflection. The high-float design causes it to rise quickly, triggering strikes from bass holding near wood, stumps, or docks. This stop-and-go action mimics injured forage like shad or bluegill, making it effective in clear, stained, or muddy water conditions.

**FAQ: Best line type?** Use twelve to fifteen pound fluorocarbon. This line strength balances abrasion resistance against rock and wood with enough sensitivity to feel vibrations through the rod. The moderate tip of a medium-heavy rod complements this setup, allowing you to detect subtle bites while maintaining control during steady cranks.

**pre-spawn.** Target bass holding near wood, laydowns, or riprap. Crank steadily through cover to trigger strikes from fish guarding shad or crawfish. The squarebill deflects off structure rather than snagging. Use a moderate tip rod to feel vibrations through the line. Deflections often provoke reaction bites in clear or stained water.

**spawn.** Fish shallow grass edges and docks where bass guard nests. Retrieve slowly along chunk-rock or stumps to avoid spooking fish. The high-float design allows quick pauses that mimic injured forage like bluegill. Keep tension steady but allow the bait to kick off cover naturally. This finish works well in varying clarity.

**post-spawn.** Bass move deeper after spawning. Crank through laydowns and wood piles where shad congregate. Maintain a steady retrieve with occasional pauses to let the bait rise. The wide wobble attracts attention in muddy or stained conditions. Deflecting off stumps keeps the lure moving without hanging up on submerged debris.

**fall.** As water cools, bass feed aggressively on crawfish and shad. Target riprap and chunk-rock along banks. Steady cranking with deflections off structure triggers strikes from larger largemouth bass. The erratic action mimics fleeing prey. Use fluorocarbon line for better sensitivity and abrasion resistance against rocky bottoms.

**When not to throw it.** *(general practice)* Avoid using this squarebill in heavy weed beds or thick vegetation where it will hang up frequently. It is less effective in deep, open water without cover since the shallow-running design cannot reach deeper zones. Do not use when targeting species other than largemouth bass as the action and size are optimized for them.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[13-fishing-scamp-60-black-back-blue-bars\|black-green back, blue sides with dark vertical bars, black eye]] | 1 | medium |
| [[13-fishing-scamp-60-smoky-shad-red-eye\|clear/ghost smoky shad, grey-brown back, silver-pearl sides, red eye]] | 1 | medium |
| [[13-fishing-scamp-60-blue-back-chrome-shad\|dark blue back and blue head, chrome-silver sides, white belly, black spots, blue-tinted eye]] | 1 | medium |
| [[13-fishing-scamp-60-brown-back-pearl-ghost\|dark brown back, pearl/clear sides with lavender-olive tint, ghost belly, pale eye]] | 1 | medium |
| [[13-fishing-scamp-60-green-perch-orange-belly\|lime-green back with grey bars, white-pearl sides, orange scale-patch on belly, chartreuse tail, blue gill accent, black eye]] | 1 | medium |
| [[13-fishing-scamp-60-red-crawfish-black-ribs\|Mudbug Punch]] | 1 | high |
| [[13-fishing-scamp-60-holographic-chrome-red-belly-treble\|silver-chrome with rainbow holographic foil, gold eye, black back]] | 1 | medium |

> [!methodology-and-sources]- Sources
> - https://fishandsave.com/products/13-fishing-scamp-60-2-3-8-1-2-oz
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

