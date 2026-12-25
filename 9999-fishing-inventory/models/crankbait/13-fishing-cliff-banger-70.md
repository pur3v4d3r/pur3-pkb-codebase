---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/crankbait/deep-diver
- fishing/brand/13-fishing
aliases:
- 13 Fishing Cliff Banger 70
- 13 Fishing Cliff Banger
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-crankbait]]'
link-related:
- '[[moc-brand-13-fishing]]'
- '[[13-fishing-jabber-jaw-60]]'
- '[[13-fishing-magic-man-m65]]'
- '[[13-fishing-scamp-60]]'
- '[[13-fishing-scamp-1-5]]'
model_slug: 13-fishing-cliff-banger-70
brand: 13 Fishing
model: Cliff Banger
size_label: '70'
category: crankbait
subcategory: deep-diver
colorways_in_inventory: 12
total_quantity: 15
buoyancy: floating
seasons:
- pre-spawn
- summer
- fall
clarities:
- clear
- stained
cover:
- ledges
- points
- chunk-rock
- bluff-walls
- submerged-grass
depth_mode: unknown
regional_fit_tannic: good
regional_fit_stained: good
regional_fit_clear: good
---
# 13 Fishing Cliff Banger 70

> [!abstract] Overview
> The Cliff Banger is 13 Fishing's deep-diving square-lip crankbait. The bodies in this inventory print 'CLIFF BANGER 70' on the back, and the clear bills are stamped either 12FT or 15FT, so two depth-class bills share one body print. Retailer listings sort the line into 8ft, 12ft and 15ft versions (2.5 in and 3 in bodies); I could not find a retailer or manufacturer page that lists a '70' size or states weights for it, so no length or weight is cited here and the '70' is treated as the printed model/size label only. Treat the bill stamp on each lure as the real depth class. This is a short, fat-bodied bait meant for ledges, rock points and channel swings where a standard medium-diver never gets down.

[**Inventory**:: 12 colorways, 15 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          deep-diver                                     │
│ Length        unknown                                        │
│ Weight        unknown                                        │
│ Buoyancy      floating                                       │
│ Seasons       ● pre-spawn ○ spawn ○ post-spawn ● summer ●    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ In my box     15 lures, 12 colorways                         │
└──────────────────────────────────────────────────────────────┘
```

### Colors I carry

```chart
type: bar
labels: ["shad-natural", "black-blue", "chrome-flash", "bluegill-green", "chartreuse-bright"]
series:
  - title: "Lures"
    data: [4, 3, 3, 3, 2]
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
| hook_type | Mustad KVD Elite Triple Grip treble (line-wide retailer claim from the 8ft listing; size-70 packaging not seen) | retailer | [source](https://www.campsaver.com/13-fishing-cliff-banger-crankbait-1-2oz-8ft.html) |
| buoyancy | floating | retailer | [source](https://campsaver.com/13-fishing-cliff-banger-crankbait-1-2oz-8ft.html) |

## How it works

The bulbous body and long, angled bill give a wide, tight-to-medium wobble that stays stable at speed; the carbon-style clear bill digs fast and deflects off rock with a short hunting kick. A weight-transfer system is advertised on the line, which is why it casts well into the wind despite the wide lip. On the pause it floats back up slowly, so a stop-and-go retrieve lets it back off the bottom and creates the 'fleeing then hesitating' moment that triggers strikes. I could not source a rattle spec, so do not assume it is silent or loud; check by shaking each bait.

## Conditions and forage

Think of it first as a summer and early-fall structure bait: fish are off the bank on ledges, hard-bottom points and creek-channel bends, feeding on shad and bluegill. It also produces in pre-spawn when bass stage on the first deeper rock after winter and the water is still cold enough that a slower deflecting crank gets bit. Cold-front postfront days favor slow cadence and subtle natural colors; bright, windy, stained days favor chartreuse and fire tiger accents. It fails in heavy submerged vegetation (the lip fouls) and in very shallow water where it simply cannot get its bill clear of the bottom.

| Tactic profile | |
|---|---|
| Water clarity | clear, stained |
| Season | pre-spawn, summer, fall |
| Cover | ledges, points, chunk-rock, bluff-walls, submerged-grass |
| Forage | shad, bluegill, crawfish |
| Target species | largemouth bass, smallmouth bass |

## Cover tactics

Cast past the target and crank hard for the first few feet to reach depth, then keep the rod low and make contact. Rock is the primary target: chunk rock, bluff walls and the point of a main-lake bank. Once the lip hits, stop the reel or pull the rod to the side to let the bait float up and then resume; most strikes come at the deflection. Work it parallel to a ledge edge so it stays in the strike zone longer, and run it along brush piles only as far as it will survive; the clear bill is durable but the hooks will hang. Docks and laydowns are mostly out of range unless they sit in deeper water.

## Retrieves

### Dig and deflect
[**Retrieve-Dig-and-deflect**:: Long cast, fast reel for several turns to dig, then bump bottom steadily; let the bill bounce rather than burying.]

*When:* Rock points and chunk rock in 8-15 ft

### Stop-and-float
[**Retrieve-Stop-and-float**:: Crank to depth, stop the reel for one to three seconds so the body rises, then restart; slow with a pause each time you feel contact.]

*When:* Cold or post-front, sluggish fish

### Burn and kill
[**Retrieve-Burn-and-kill**:: Burn it to depth, then kill it with a pause and a sweep; works when fish follow but will not commit.]

*When:* Aggressive shad-chasing fish over open points

### Ledge drag
[**Retrieve-Ledge-drag**:: Drag it with the rod pointed away from the boat and reel slowly so the bait ticks bottom along the ledge face.]

*When:* Summer ledges with scattered shad

## Gear and knots

[**Line**:: 10-14 lb fluorocarbon]
[**Rod**:: 7'0-7'6 medium-heavy cranking rod, moderate/parabolic tip]
[**Reel ratio**:: 6.x:1 to 7.x:1]
[**Knot**:: Non-slip loop knot or small split-ring-free snap]

Fluorocarbon in 10 to 14 lb is the practical choice: it sinks, which helps the bait reach depth, and it stretches enough to cushion hooks on a squarebill-style deflection. Use a longer (7'0 to 7'6) medium-heavy cranking rod with a slower, parabolic action so the bait does not pull free on a short strike. A lower gear ratio is comfortable if you retrieve slowly; a higher ratio helps when burning to depth. Tie with a non-slip loop knot so the nose can swing freely. These are general deep-crank practices, not a 13 Fishing recommendation.

## Hardware and tuning

The retailer line lists Mustad KVD Elite Triple Grip trebles; this inventory's baits mostly carry a red front treble with a black rear treble, which suggests a factory or owner color swap, so confirm per lure. Check that the split rings are not bent and that the line tie is centered on the bill; a deep-diving crank that tracks to one side should be tuned by bending the tie a hair opposite the direction it runs. Sharpen or swap trebles when rust shows; the clear bill rarely needs repair but check for hairline stress at the screw-eye. Bill stamp (12FT vs 15FT) should guide line size: lighter line digs deeper, heavier line runs a bit shallower.

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 12 colorways, 15 lures |
| Cited depth | none, so it cannot be ranked against the other 24 crankbaits |
| Buoyancy | floating; 8 other crankbaits share it |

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

Within this inventory it is the deep specialist: the Scamp and Jabber Jaw 60 are shallow-water squarebill-style baits (1-4 ft), while the Cliff Banger lives from roughly 12 to 15 ft depending on the bill stamp. Choose it when a Scamp or Jabber Jaw will not reach the fish; choose the Magic Man lipless when the fish are over grass or suspended and you need a fast sinking cast-and-rip instead of a diving crank.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[rapala-og-slim-06\|Rapala OG Slim 06 (Ott's Garage Slim)]] | same type (crankbait); both floating; shared forage: bluegill, crawfish, shad; shared season: fall, pre-spawn, summer; shared clarity: clear, stained | 10 |
| [[strike-king-5xd\|Strike King Pro Model 5XD]] | same type (crankbait); same subtype (deep-diver); shared cover: chunk-rock, ledges, points; shared forage: bluegill, crawfish; shared season: fall, summer; shared clarity: clear, stained | 1 |
| [[tactical-bassin-dd-crank-75\|Tactical Bassin DD Crank 75]] | same type (crankbait); same subtype (deep-diver); both floating; shared forage: bluegill, shad; shared season: fall, summer; shared clarity: clear | 2 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Tracking Drift.** If the lure pulls left or right during retrieval, adjust the line tie on the bill. Bend it slightly opposite the drift direction to center the action. This tuning ensures the deep-diver maintains its intended depth and wobble pattern without fighting the rod tip.

**Problem: Hook Integrity.** Inspect treble hooks for rust or dullness before each trip. The inventory notes mixed front and rear hook colors, so verify sharpness individually. Replace worn Mustad KVD Elite Triple Grip trebles to ensure secure hooksets when bass strike during the pause phase.

**Problem: Split Ring Stress.** Check split rings for bends or deformation after hitting chunk-rock or bluff-walls. A compromised ring can cause line failure or lure loss. Ensure the tie is centered on the bill to prevent uneven stress distribution during high-speed cranking retrieves.

**FAQ: How deep does it run?** The exact depth depends on line diameter and retrieve speed. Lighter fluorocarbon allows the carbon-style bill to dig deeper, while heavier line restricts depth slightly. Adjust your reel ratio and rod tip position to hold the lure near ledges or submerged grass.

**FAQ: Is it noisy?** Rattle specifications are not confirmed for this specific inventory. Shake each bait individually before casting to determine its internal noise level. The wide wobble action works in clear or stained water regardless of sound, but knowing the rattle helps match forage behavior.

**pre-spawn.** Target ledges and points where bass hold before moving shallow. Cast long and crank down to depth, then stall and deflect off bottom cover like chunk-rock or bluff-walls. The wide wobble imitates shad or bluegill in clear or stained water. Use a moderate tip rod to absorb deflections.

**summer.** Fish deep structure such as submerged-grass edges or steep walls during low-light periods. Retrieve steadily then pause to let the lure float back up slowly, creating a fleeing hesitation. This stop-and-go action triggers strikes from largemouth or smallmouth bass holding near cover in stained water.

**fall.** Focus on bluff-walls and points where forage like crawfish and shad concentrate. Cast long, crank down to depth, then stall and deflect off bottom cover. The tight wobble and carbon-style bill maintain stability at speed. Adjust retrieve pace based on water clarity and bass activity.

**When not to throw it.** *(general practice)* Avoid using this deep-diver in shallow, weedy flats where the long bill will snag immediately. Do not cast into heavy timber or thick brush without a clear path to the bottom structure. Skip it if bass are strictly holding in very shallow water less than three feet deep.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[13-fishing-cliff-banger-70-blue-speckle-chartreuse-belly\|Chicken of the Sea]] | 2 | high |
| [[13-fishing-cliff-banger-70-holo-shad-pearl-red-eye\|dark blue-grey back with holographic sheen, pearl/tan sides, copper-red eye and orange-brown gill accent]] | 1 | medium |
| [[13-fishing-cliff-banger-70-brown-olive-back-silver\|dark brown/olive back, silver-white sides with faint lavender tint, white belly, grey-purple gill plate]] | 1 | medium |
| [[13-fishing-cliff-banger-70-blue-back-silver-shad-spot\|deep blue back and head, silver-white sides with faint chartreuse tint, white belly, black spot behind gill, gold eye]] | 1 | medium |
| [[13-fishing-cliff-banger-70-holographic-chrome-scale\|Disco Shad]] | 2 | high |
| [[13-fishing-cliff-banger-70-green-bluegill-orange-belly\|Dream Gill]] | 2 | high |
| [[13-fishing-cliff-banger-70-blue-back-pearl-shad\|Fantasy Shad]] | 1 | high |
| [[13-fishing-cliff-banger-70-black-purple-back-clear\|glossy black back with green/purple sheen, purple-violet shoulder, clear-pearl belly, silver gill plate, red eye, orange throat]] | 1 | medium |
| [[13-fishing-cliff-banger-70-black-back-blue-crackle\|Old Gregg]] | 1 | high |
| [[13-fishing-cliff-banger-70-olive-speckle-chartreuse-belly\|Olive Crush]] | 1 | high |
| [[13-fishing-cliff-banger-70-purple-back-silver-gold-stripe\|Purple Nurple]] | 1 | high |
| [[13-fishing-cliff-banger-70-black-back-blue-perch-bars\|Rusty Bream]] | 1 | high |

> [!methodology-and-sources]- Sources
> - https://www.campsaver.com/13-fishing-cliff-banger-crankbait-1-2oz-8ft.html
> - https://campsaver.com/13-fishing-cliff-banger-crankbait-1-2oz-8ft.html
> - Color chart: https://www.campsaver.com/13-fishing-cliff-banger-crankbait-1-2oz-8ft.html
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

1. **[[13-fishing-jabber-jaw-60|13 Fishing Jabber Jaw 60]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

2. **[[13-fishing-magic-man-m65|13 Fishing Magic Man 65]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

3. **[[moc-brand-13-fishing|13 Fishing brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

4. **[[moc-category-crankbait|Crankbaits]]**
   - *Connection*: How this bait fits next to other crankbaits.

