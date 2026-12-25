---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/lipless-crankbait/lipless
- fishing/brand/13-fishing
aliases:
- 13 Fishing Magic Man 65
- 13 Fishing Magic Man
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-lipless-crankbait]]'
link-related:
- '[[moc-brand-13-fishing]]'
- '[[13-fishing-cliff-banger-70]]'
- '[[13-fishing-jabber-jaw-60]]'
- '[[13-fishing-scamp-60]]'
- '[[13-fishing-scamp-1-5]]'
model_slug: 13-fishing-magic-man-m65
brand: 13 Fishing
model: Magic Man
size_label: '65'
category: lipless-crankbait
subcategory: lipless
colorways_in_inventory: 3
total_quantity: 3
length_in: 2.5
weight_oz: 0.5
seasons:
- pre-spawn
- post-spawn
- summer
- fall
- winter
clarities:
- clear
- stained
- muddy
cover:
- submerged-grass
- grass-edges
- flats
- points
- ledges
- open-water
depth_mode: variable-countdown
regional_fit_tannic: good
regional_fit_stained: good
regional_fit_clear: good
---
# 13 Fishing Magic Man 65

> [!abstract] Overview
> The inventory's Magic Man is not a crankbait: it is 13 Fishing's lipless crankbait, a sinking vibrating bait. The top prints read 'MAGIC MAN-M 65' with the 13 Fishing logo, and the shape (deep ribbed body, line tie on top of the head) is a classic lipless. Retailers list a Magic Man 65 as 2-1/2 in and 1/2 oz in Single Pitch or Multi-Pitch (the Multi-Pitch is the former Pro-V lipless with a rattle chamber); the 'M' in the stamp is most likely Multi-Pitch but that is an inference, not a sourced fact, so check by shaking the bait.

[**Inventory**:: 3 colorways, 3 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          lipless                                        │
│ Length        2.5 in                                         │
│ Weight        0.5 oz                                         │
│ Buoyancy      unknown                                        │
│ Seasons       ● pre-spawn ○ spawn ● post-spawn ● summer ●    │
│               fall ● winter                                  │
│ Water         ○ tannic ● stained ● muddy ● clear             │
│ In my box     3 lures, 3 colorways                           │
└──────────────────────────────────────────────────────────────┘
```

### Colors I carry

```chart
type: bar
labels: ["shad-natural", "chrome-flash"]
series:
  - title: "Lures"
    data: [2, 1]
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
| length_in | 2.5 | retailer | [source](https://fishandsave.com/a/s/products/13-fishing-magic-man-65-2-1-2-1-2-oz) |
| weight_oz | 0.5 | retailer | [source](https://fishandsave.com/a/s/products/13-fishing-magic-man-65-2-1-2-1-2-oz) |
| hook_type | VMC treble (Multi-Pitch version, pre-rigged) | retailer | [source](https://discounttackle.com/collections/lipless-crankbaits/products/13-fishing-magic-man-multi-pitch-lipless-crankbait) |

## How it works

A tight, nose-down shimmy that stays stable at speed, with a body that is streamlined so grass slides off. On a vertical drop it shimmies down; when yo-yoed, the nose-down angle makes it flutter on the fall, which is when most strikes happen. The Multi-Pitch rattle chamber is said to produce varying tones, so it gives a mixed-pitch click rather than a single rattle. A top-mounted line tie keeps the bait running level and lets you rip it free of weeds.

## Conditions and forage

A fast-water, fast-search bait for pre-spawn grass edges, summer submerged grass and fall shad migrations. In stained or muddy water the rattle helps fish find it; in clear water use a natural shad color and a faster pace. In winter a slow yo-yo along bottom on points and ledges works. It is poor in heavy mats and trash, and fails when fish are completely inactive and want something that stays in place.

| Tactic profile | |
|---|---|
| Water clarity | clear, stained, muddy |
| Season | pre-spawn, post-spawn, summer, fall, winter |
| Cover | submerged-grass, grass-edges, flats, points, ledges, open-water |
| Forage | shad, bluegill |
| Target species | largemouth bass |

## Cover tactics

Over submerged grass, count it down to the tops of the weeds and rip it free; most strikes happen right after the bait breaks loose. Along grass edges, fan-cast and hit the outside turns. On points and ledges, work it with long lifts and slow falls. It is not made for wood or heavy brush because the front treble hangs; avoid stumps unless the water is very clear and you can see the snags.

## Retrieves

### Rip and fall
[**Retrieve-Rip-and-fall**:: Cast, count down until it touches the tops, then rip it with a sweeping rod and let it flutter back.]

*When:* Submerged grass

### Steady swim
[**Retrieve-Steady-swim**:: Count it down to the desired depth and reel at a medium speed, keeping contact with the grass tops.]

*When:* Open flats and fall shad

### Yo-yo
[**Retrieve-Yo-yo**:: Lift the rod to 11 o'clock, let it fall on a semi-slack line, repeat; hits come on the fall.]

*When:* Winter points and ledges

### Burn
[**Retrieve-Burn**:: Count it down a second or two and burn it back so it vibrates constantly.]

*When:* Aggressive fall fish

## Gear and knots

[**Line**:: 15-17 lb fluorocarbon or 30 lb braid with leader]
[**Rod**:: 7'0 medium-heavy, moderate-fast]
[**Reel ratio**:: 6.x:1 to 7.x:1]
[**Knot**:: Loop or Palomar to a split ring; no snap]

Fluorocarbon in 15 to 17 lb is the standard; braid with a leader works for heavy grass. A 7'0 medium-heavy rod with a moderate-fast tip protects the hooks, since a lipless bait pulls free if you horse it. Tie directly to the line tie with a loop or Palomar; do not use a snap, which kills the action. General lipless practice, not a manufacturer spec.

## Hardware and tuning

Retailer copy says VMC trebles are pre-rigged on the Multi-Pitch version; this inventory's baits carry black trebles. Check the line tie for alignment: a bent tie makes the bait roll. Upgrade to a larger or round-bend treble if you want better hooking in grass. Stiffen the rod and sharpen hooks regularly since lipless baits get fouled and dull in grass.

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 3 colorways, 3 lures |
| Cited depth | none, so it cannot be ranked against the other 5 lipless crankbaits |

Built from cited specs only; see [[guide-depth-coverage|Depth coverage]] and [[guide-pick-a-bait|Pick a bait]] for the whole box.

## Regional fit: North Florida

[**Depth-Mode**:: variable-countdown (category rule: lipless baits have no lip; depth set by count-down and retrieve)]

| Water type | Fit |
|---|---|
| tannic | good |
| stained | good |
| clear | good |

*Basis: general practice, rule-derived from this bait's traits (sound, depth, category); see [[guide-north-florida-water-types|North Florida water types]]. Adjust after you fish it.*

- no strong traits either way

## Compared with other models in this inventory

Versus the Cliff Banger and the squarebills: the Magic Man has no lip, sinks, and is a search bait you can fish at any depth by counting it down; the crankbaits in this inventory float and run at a set depth. Use the Magic Man over grass, fall shad and open points; use a squarebill when you need a floating bait that deflects off wood and rock.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[6th-sense-quake\|6th Sense Quake Lipless Crankbait]] | same type (lipless-crankbait); same subtype (lipless); shared cover: flats, grass-edges, ledges, points; shared forage: shad; shared season: fall, post-spawn, pre-spawn, summer; shared clarity: clear, stained | 30 |
| [[strike-king-red-eyed-shad\|Strike King Red Eyed Shad]] | same type (lipless-crankbait); same subtype (lipless); shared cover: flats, grass-edges, points, submerged-grass; shared forage: bluegill, shad; shared season: fall, pre-spawn, summer; shared clarity: clear, stained | 21 |
| [[strike-king-red-eyed-shad-2tap\|Strike King Red Eyed Shad 2-TAP]] | same type (lipless-crankbait); same subtype (lipless); shared cover: flats, grass-edges, points, submerged-grass; shared forage: bluegill, shad; shared season: fall, pre-spawn, summer; shared clarity: clear, stained | 7 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Bent Line Tie.** A misaligned top-mounted line tie causes the bait to roll instead of shimmying. Inspect the eyelet before casting. If it is bent, replace the hardware or straighten it carefully. This ensures the lure runs level and maintains its stable nose-down action in clear or stained water.

**Problem: Hook Fouling.** Lipless crankbaits snag easily in submerged grass. Upgrade to larger, round-bend trebles for better penetration and self-cleaning ability. Sharpen hooks regularly as they dull quickly against vegetation. Using a fluorocarbon leader can also reduce friction when ripping through heavy cover.

**Problem: Split Ring Failure.** Avoid using snaps with this lure. Tie directly to a split ring using a loop or Palomar knot. Snaps can interfere with the tight shimmy action and may fail under heavy loads when ripping through grass edges or ledges. Direct tying preserves the intended vibration and stability.

**FAQ: Best Retrieve Technique?** Cast and rip through grass, yo-yo vertically, or slow-roll along the bottom. Most strikes occur during the fluttering fall of a yo-yo retrieve. The nose-down angle creates this enticing action. Adjust speed based on water clarity and bass activity levels for optimal results.

**FAQ: Recommended Line Setup?** Use fifteen to seventeen pound fluorocarbon or thirty pound braid with a leader. Braid offers sensitivity and casting distance, while fluorocarbon provides abrasion resistance. Pair with a seven-foot medium-heavy rod featuring a moderate-fast action for proper hook sets.

**pre-spawn.** Target bass holding on flats or points near submerged grass. Cast the lure and rip it through vegetation to mimic shad or bluegill. The nose-down shimmy stays stable at speed, allowing you to cover water efficiently while the mixed-pitch click attracts fish in clear or stained conditions.

**post-spawn.** Fish ledges and open water where bass follow forage. Use a slow-roll retrieve along the bottom to trigger strikes from wary fish. The streamlined body slides off grass edges, while the vertical drop action creates a fluttering fall that often provokes reaction bites.

**summer.** Retrieve quickly through submerged grass or yo-yo the bait to create erratic movement. The tight shimmy remains stable at high speeds, making it effective for covering large areas of open water or grass edges where bass ambush shad and bluegill.

**fall.** Focus on points and ledges as bass feed heavily. Cast and rip through grass or use a yo-yo technique to imitate fleeing forage. The varying tones from the rattle chamber help locate fish in muddy or stained water during this active feeding period.

**winter.** Slow down your retrieve along the bottom near cover. Use a gentle yo-yo motion to let the nose-down angle flutter on the fall. This subtle presentation works well in clear water when bass are less active and holding near submerged grass or open-water structures.

**When not to throw it.** *(general practice)* Avoid using this lure in heavy timber or thick brush where the treble hooks will foul frequently. It is also less effective in extremely shallow water with rocky bottoms, as the lipless design can skip and bounce unpredictably, reducing control over depth and presentation.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[13-fishing-magic-man-m65-blue-purple-back-pearl\|blue-purple back, pearl belly]] | 1 | medium |
| [[13-fishing-magic-man-m65-olive-back-silver-sides\|olive back, silver sides]] | 1 | medium |
| [[13-fishing-magic-man-m65-silver-holographic-shad\|silver holographic]] | 1 | medium |

> [!methodology-and-sources]- Sources
> - https://discounttackle.com/collections/lipless-crankbaits/products/13-fishing-magic-man-multi-pitch-lipless-crankbait
> - https://finfeatherfur.com/13-fishing-magic-man-lipless-crankbaits
> - https://fishandsave.com/a/s/products/13-fishing-magic-man-65-2-1-2-1-2-oz
> Researched 2026-12-20 (research-agent-session-4).

## Techniques for this bait

- [[tech-lipless-crankbait|Lipless Crankbait / Rattle Trap]]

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

4. **[[moc-category-lipless-crankbait|Lipless Crankbaits]]**
   - *Connection*: How this bait fits next to other lipless crankbaits.

