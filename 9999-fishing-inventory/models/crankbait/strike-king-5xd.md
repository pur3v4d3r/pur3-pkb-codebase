---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/crankbait/deep-diver
- fishing/brand/strike-king
aliases:
- Strike King Pro Model 5XD
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-crankbait]]'
link-related:
- '[[moc-brand-strike-king]]'
- '[[strike-king-3xd]]'
- '[[strike-king-6xd]]'
model_slug: strike-king-5xd
brand: Strike King
model: Pro Model 5XD
size_label: 5XD
category: crankbait
subcategory: deep-diver
colorways_in_inventory: 1
total_quantity: 1
length_in: 2.5
weight_oz: 0.625
depth_max_ft: 15
seasons:
- summer
- fall
clarities:
- clear
- stained
cover:
- ledges
- points
- rock
- chunk-rock
depth_mode: fixed-dive
regional_fit_tannic: situational
regional_fit_stained: good
regional_fit_clear: good
---
# Strike King Pro Model 5XD

> [!abstract] Overview
> The 5XD is the middle of Strike King's XD deep-diving series: Tackle Warehouse lists it at 2.5 inches, 5/8 oz, running about 15 ft. It is the working ledge crank: heavy enough to cast on a spinning-width crankbait rod, deep enough for most summer ledges. IDENTITY WARNING: the single item filed here (_SKP6890, a blue-back/chartreuse/orange-throat) has no legible stamp and is identical in paint to items filed under 6XD (_SKP6456, _SKP6889). My weak shape observation: in the photo it has a rounder, shorter-billed profile than the 6889 frame but this is a weak visual cue and not conclusive and I have kept the folder prior (5XD). Confirm by checking the bill/body for a printed '5XD' or measuring length against the 2.5 in spec.

[**Inventory**:: 1 colorways, 1 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          deep-diver                                     │
│ Length        2.5 in                                         │
│ Weight        0.625 oz                                       │
│ Buoyancy      unknown                                        │
│ Seasons       ○ pre-spawn ○ spawn ○ post-spawn ● summer ●    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ In my box     1 lures, 1 colorways                           │
└──────────────────────────────────────────────────────────────┘
```

### Colors I carry

```chart
type: bar
labels: ["chartreuse-bright"]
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
| length_in | 2.5 | retailer | [source](https://www.tacklewarehouse.com/descpage-SK5XD.html) |
| weight_oz | 0.625 | retailer | [source](https://www.tacklewarehouse.com/descpage-SK5XD.html) |
| depth_max_ft | 15 | retailer | [source](https://www.tacklewarehouse.com/descpage-SK5XD.html) |

## How it works

General practice for mid-size XD cranks: a broad, medium-frequency wobble that deflects well off hard cover and still runs true at faster speed. The 5/8 oz body has enough mass to throw into wind and to keep the bait tracking when it hits rock. It reaches the 12-15 ft zone mainly through bill angle; with the line tie in the stock position the bait dives steeply and quickly. Where it fails: fish holding above 8-10 ft, where it must be fished with a long cast to make depth and tends to crash into the bottom, and very weedy lakes where the bill fouls. (General bass-fishing practice, not a Strike King claim.)

## Conditions and forage

Summer and early-fall ledge fishing, 12-15 ft, water temps 65-85F, with fish relating to shad schools, crawfish on chunk rock, or bluegill on deeper brush. The inventory piece is a Powder Blue Back Char-style paint (matches the retailer's color of that name at the 5XD page), a chartreuse-and-blue pattern that works in stained water and low light, and as a baitfish/bluegill-spawning-area flash color in clearer water. It fails in cold (under 50F), where a lipless or jig is better, and when fish are in the top 6 ft. (General bass-fishing practice, not a Strike King claim.)

| Tactic profile | |
|---|---|
| Water clarity | clear, stained |
| Season | summer, fall |
| Cover | ledges, points, rock, chunk-rock |
| Forage | shad schools, crawfish, bluegill |
| Target species | bass |
| Water temp (F) | 65 to 85 |

## Cover tactics

Fish it on the first deep break: the edge of a main-lake point at 10-14 ft, ledges with scattered rock, channel swing banks, and offshore humps. Cast across, not up the break, so the bait stays in the depth zone longer. Deflection is the whole game: bounce off rock or stumps, then pause. Where it fails: heavy brush, thick hydrilla, and snaggy wood, where the exposed bill and treble hooks will hang; use it over clean rock and sand-gravel bottoms. (General bass-fishing practice, not a Strike King claim.)

## Retrieves

### Fast crank to depth, then slow
[**Retrieve-Fast-crank-to-depth-then-slow**:: Crank hard for the first 6-8 turns to dive, then slow so the bait grinds bottom.]

*When:* Making depth on a long cast

### Bounce-and-pause
[**Retrieve-Bounce-and-pause**:: Let the bill hit a rock, stop, let the bait float up an inch or two, then resume.]

*When:* Rocky ledges with neutral fish

### Burn-and-kill
[**Retrieve-Burn-and-kill**:: Burn the bait for several turns, then kill it for a one-count so it hangs and backs up.]

*When:* Schooling shad, active fish at depth

## Gear and knots

[**Line**:: 10-14 lb fluorocarbon (10 lb for maximum depth, 12-14 lb around rock)]
[**Rod**:: 7'6-8' glass or composite crankbait rod]
[**Reel ratio**:: 5.3:1-6.4:1]
[**Knot**:: free-swinging knot such as a Palomar or non-slip loop knot]

General practice: 7'6-8' glass or composite crankbait rod, 5.3:1-6.4:1 reel, 10-14 lb fluorocarbon (10 lb for maximum depth, 12-14 lb around rock). Use a free-swinging knot such as a Palomar or non-slip loop knot. (General bass-fishing practice, not a Strike King claim.)

## Hardware and tuning

The retailer page recommends upgrading the stock trebles. The inventory item carries a red front treble and a black rear treble (mixed), so at least one hook was replaced; treat the hooks as a condition note, not a factory spec. Tune by bending the line tie in tiny increments toward the side the bait runs away from, testing at boat-side speed each time. Check split rings; deep cranks absorb a lot of rock contact. (General bass-fishing practice, not a Strike King claim.)

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 1 colorways, 1 lures |
| Cited depth | ? to 15 ft |
| Depth rank in category | 4 of 22 models with a cited depth (1 = deepest) |
| Similar depth | [[6th-sense-cloud-9-c15\|6th Sense Cloud 9 C15]], [[strike-king-6xd\|Strike King Pro Model 6XD]] |

Built from cited specs only; see [[guide-depth-coverage|Depth coverage]] and [[guide-pick-a-bait|Pick a bait]] for the whole box.

## Regional fit: North Florida

[**Depth-Mode**:: fixed-dive (sourced max depth present)]

| Water type | Fit |
|---|---|
| tannic | situational |
| stained | good |
| clear | good |

*Basis: general practice, rule-derived from this bait's traits (sound, depth, category); see [[guide-north-florida-water-types|North Florida water types]]. Adjust after you fish it.*

- dives 15 ft: most North Florida tannic grass/river edges are shallower

## Compared with other models in this inventory

Between the 3XD (2 in, 7/16 oz, 10-12 ft) and 6XD (3 in, 1 oz, 17 ft+) per Tackle Warehouse: the 5XD is the pick when the 3XD will not reach and the 6XD is too much bait to cast all day. In-hand, body shape is the only available discriminator and it is subtle; stamps and length measurement are the only reliable ways to separate it from a 6XD.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[strike-king-3xd\|Strike King Pro Model 3XD]] | same type (crankbait); same subtype (deep-diver); shared cover: chunk-rock, ledges, points, rock; shared forage: bluegill, crawfish; shared season: fall; shared clarity: clear, stained | 28 |
| [[13-fishing-cliff-banger-70\|13 Fishing Cliff Banger 70]] | same type (crankbait); same subtype (deep-diver); shared cover: chunk-rock, ledges, points; shared forage: bluegill, crawfish; shared season: fall, summer; shared clarity: clear, stained | 15 |
| [[tactical-bassin-dd-crank-75\|Tactical Bassin DD Crank 75]] | same type (crankbait); same subtype (deep-diver); depth overlap (0 to 15 ft vs 0 to 18 ft); shared cover: ledges, points, rock; shared season: fall, summer; shared clarity: clear | 2 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Bill Fouling in Weeds.** The bill design is optimized for hard cover like rock and ledges, not vegetation. In weedy lakes, the bill will snag frequently. Avoid casting into heavy grass or lily pads. Stick to open water near points or chunk-rock structures where the bait can deflect off hard surfaces without getting hung up.

**Problem: Split Ring Wear.** Deep-diving cranks absorb significant impact when bouncing off rock bottoms. This stress accelerates wear on the split ring connecting the line to the lure. Inspect the ring regularly for stretching or opening. Replace it immediately if deformed to prevent losing the bait during a strike or bottom contact.

**Problem: Running Away.** If the bait pulls to one side, adjust the line tie. Bend the eyelet slightly toward the direction it runs away from. Test at boat-side speed after each tiny adjustment. This tuning ensures the lure tracks straight and maintains its intended depth profile without drifting off course during retrieval.

**FAQ: What line strength works best?** Use ten to fourteen pound fluorocarbon. Ten pound allows maximum diving depth by reducing drag, while twelve to fourteen pound provides better abrasion resistance around rocky cover. The heavier line helps keep the bait on target when bouncing off hard structures without sacrificing too much depth penetration.

**FAQ: How should I tie it?** Use a free-swinging knot like a Palomar or non-slip loop knot. These knots allow the lure to rotate freely, preserving its natural wobble and action. A fixed knot can restrict movement, altering the bait's presentation and reducing its effectiveness in triggering strikes from bass holding near structure.

**summer.** Target shad schools and bluegill near ledges or chunk-rock. Use fluorocarbon line to reach maximum depth quickly. Crank fast initially, then slow the retrieve so the bait grinds the bottom. Bounce off rock structures and pause occasionally to trigger strikes from bass holding in deeper water during warm months.

**fall.** Focus on points and rocky cover where crawfish congregate. Maintain a steady retrieve that allows the lure to deflect off hard structure without snagging. The broad wobble helps locate fish in stained or clear water. Keep tension consistent while bouncing off rock to mimic natural forage movement.

**When not to throw it.** Avoid using this deep-diver in very weedy lakes where the bill will foul on vegetation. It is also ineffective when bass hold above ten feet, as the lure requires long casts to achieve depth and may crash into the bottom unnecessarily. Skip it in shallow water or heavy cover.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## All catalog colorways

> [!example]- 29 colorways listed by the retailer (1 marked as in my box)
> Reference thumbnails from the retailer's colorway list (private, local files; source page linked below). An 'in my box' tag means a confirmed colorway of mine has the same name.
>
> | | | | |
> |---|---|---|---|
> | ![[catalog-strike-king-5xd-01-green-gizzard-shad.webp\|110]]<br>Green Gizzard Shad | ![[catalog-strike-king-5xd-02-powder-blue-back-char.webp\|110]]<br>Powder Blue Back Char (mine) | ![[catalog-strike-king-5xd-03-sexy-shad.webp\|110]]<br>Sexy Shad | ![[catalog-strike-king-5xd-04-bone-craw.webp\|110]]<br>Bone Craw |
> | ![[catalog-strike-king-5xd-05-chart-spring-craw.webp\|110]]<br>Chart Spring Craw | ![[catalog-strike-king-5xd-06-demon-craw.webp\|110]]<br>Demon Craw | ![[catalog-strike-king-5xd-07-phantom-brown-craw.webp\|110]]<br>Phantom Brown Craw | ![[catalog-strike-king-5xd-08-barfish.webp\|110]]<br>Barfish |
> | ![[catalog-strike-king-5xd-09-black-back-chart.webp\|110]]<br>Black Back/Chart | ![[catalog-strike-king-5xd-10-blue-gizzard-shad.webp\|110]]<br>Blue Gizzard Shad | ![[catalog-strike-king-5xd-11-chart-belly-craw.webp\|110]]<br>Chart Belly Craw | ![[catalog-strike-king-5xd-12-chart-perch.webp\|110]]<br>Chart Perch |
> | ![[catalog-strike-king-5xd-13-chart-shad.webp\|110]]<br>Chart Shad | ![[catalog-strike-king-5xd-14-citrus-shad.webp\|110]]<br>Citrus Shad | ![[catalog-strike-king-5xd-15-gizzard-shad.webp\|110]]<br>Gizzard Shad | ![[catalog-strike-king-5xd-16-green-back-chart.webp\|110]]<br>Green Back/Chart |
> | ![[catalog-strike-king-5xd-17-natural-bream.webp\|110]]<br>Natural Bream | ![[catalog-strike-king-5xd-18-natural-shad.webp\|110]]<br>Natural Shad | ![[catalog-strike-king-5xd-19-olive-shad.webp\|110]]<br>Olive Shad | ![[catalog-strike-king-5xd-20-oyster.webp\|110]]<br>Oyster |
> | ![[catalog-strike-king-5xd-21-pro-blue.webp\|110]]<br>Pro Blue | ![[catalog-strike-king-5xd-22-rootbeer.webp\|110]]<br>Rootbeer | ![[catalog-strike-king-5xd-23-sexy-blue-back-herring.webp\|110]]<br>Sexy Blue Back Herring | ![[catalog-strike-king-5xd-24-summer-sexy-shad.webp\|110]]<br>Summer Sexy Shad |
> | ![[catalog-strike-king-5xd-25-chartreuse-sexy-shad.webp\|110]]<br>Chartreuse Sexy Shad | ![[catalog-strike-king-5xd-26-chili-craw.webp\|110]]<br>Chili Craw | ![[catalog-strike-king-5xd-27-delta-red.webp\|110]]<br>Delta Red | ![[catalog-strike-king-5xd-28-tn-shad-2-0.webp\|110]]<br>TN Shad 2.0 |
> | ![[catalog-strike-king-5xd-29-yellow-perch.webp\|110]]<br>Yellow Perch |  |  |  |

### Best fits by water type (name-based, general practice)

| Water | Colorways (strongest first) |
|---|---|
| tannic | Powder Blue Back Char (mine), Black Back/Chart, Blue Gizzard Shad, Bone Craw, Chart Belly Craw, Chart Perch |
| stained | Powder Blue Back Char (mine), Black Back/Chart, Blue Gizzard Shad, Bone Craw, Chart Belly Craw, Chart Perch |
| clear | Gizzard Shad, Green Gizzard Shad, Natural Bream, Natural Shad, Olive Shad, Oyster |

*Family is inferred from each colorway name by keyword rules, then rated for each water type with the same rule table used for my own lures (see [[guide-north-florida-water-types|North Florida water types]]). It is not a popularity ranking: no sales or catch data is used. Source: [retailer page](https://www.tacklewarehouse.com/descpage-SK5XD.html).*

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[strike-king-5xd-blue-back-chartreuse-orange-throat\|Powder Blue Back Char]] | 1 | high |

> [!methodology-and-sources]- Sources
> - https://www.tacklewarehouse.com/descpage-SK5XD.html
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

1. **[[strike-king-3xd|Strike King Pro Model 3XD]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

2. **[[strike-king-6xd|Strike King Pro Model 6XD]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

3. **[[moc-brand-strike-king|Strike King brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

4. **[[moc-category-crankbait|Crankbaits]]**
   - *Connection*: How this bait fits next to other crankbaits.

