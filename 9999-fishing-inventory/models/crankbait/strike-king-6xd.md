---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/crankbait/deep-diver
- fishing/brand/strike-king
aliases:
- Strike King Pro Model 6XD
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-crankbait]]'
link-related:
- '[[moc-brand-strike-king]]'
- '[[strike-king-5xd]]'
- '[[strike-king-3xd]]'
model_slug: strike-king-6xd
brand: Strike King
model: Pro Model 6XD
size_label: 6XD
category: crankbait
subcategory: deep-diver
colorways_in_inventory: 16
total_quantity: 18
length_in: 3
weight_oz: 1
depth_min_ft: 17
depth_max_ft: 17
seasons:
- summer
- fall
clarities:
- clear
- stained
cover:
- ledges
- rock
depth_mode: fixed-dive
regional_fit_tannic: situational
regional_fit_stained: good
regional_fit_clear: good
---
# Strike King Pro Model 6XD

> [!abstract] Overview
> The 6XD is the big deep diver in this set: 3 inches, 1 oz, listed at 17 ft+ by Tackle Warehouse, with a long clear bill and a long, sloping body. It is what you throw when the fish are on the deepest ledges of a reservoir and the bait must get down and stay there. Identity note: the 16 inventory items in this folder were identified by folder prior and size, with no legible stamp on any item; _SKP6456/_SKP6889 duplicate the paint of the 5XD item _SKP6890. In the photos, the 6XD items have a long, streamlined body and long bill compared with the rounder _SKP6890 frame; this is a weak visual cue, not a stamp.

[**Inventory**:: 16 colorways, 18 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          deep-diver                                     │
│ Length        3 in                                           │
│ Weight        1 oz                                           │
│ Buoyancy      unknown                                        │
│ Seasons       ○ pre-spawn ○ spawn ○ post-spawn ● summer ●    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ In my box     18 lures, 16 colorways                         │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ····················
            17 to 17 ft
```

### Colors I carry

```chart
type: bar
labels: ["chartreuse-bright", "shad-natural", "bluegill-green", "custom-specialty", "chrome-flash", "translucent-ghost", "craw-red"]
series:
  - title: "Lures"
    data: [5, 5, 3, 2, 1, 1, 1]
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
| length_in | 3 | retailer | [source](https://www.tacklewarehouse.com/descpage-SK6XD.html) |
| weight_oz | 1 | retailer | [source](https://www.tacklewarehouse.com/descpage-SK6XD.html) |
| depth_max_ft | 17 | retailer | [source](https://www.tacklewarehouse.com/descpage-SK6XD.html) |
| depth_min_ft | 17 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_Pro_Model_6XD_Crankbaits/descpage-SK6XD.html) |

## How it works

General practice for the largest XD-style crank: a slower, wider, heavier wobble than the 3XD/5XD, with a lot of vibration the fish feel through a lateral line even in off-color water. The bait has enough weight to reach depth on a long cast but also enough momentum to pull the rod tip down, which makes rod choice matter. Exact depth depends on line diameter and cast distance. Where it fails: casting in wind with light rods, sustained fishing on short rods, and when fish want a small bait. (General bass-fishing practice, not a Strike King claim.)

## Conditions and forage

Hot-summer and early-fall main-lake: 15-20 ft ledges, deep river bends, offshore shell and rock humps. Best in the 70-85F water band where shad are deep and bass follow. The big profile imitates adult shad, big bluegill, and big crawfish on rock. Water clarity is flexible, since the vibration works in stained water and the natural patterns in clear water: Sexy Shad, Citrus Shad, Powder Blue Back Char, and craw colors match the shad and crawfish forage. It fails in the shallows and when fish want finesse. (General bass-fishing practice, not a Strike King claim.)

| Tactic profile | |
|---|---|
| Water clarity | clear, stained |
| Season | summer, fall |
| Cover | ledges, rock |
| Forage | adult shad, big bluegill, big crawfish |
| Target species | bass |
| Water temp (F) | 70 to 85 |

## Cover tactics

Cast long over the deepest ledge, crank down, and drag the bait up the shelf so it hits the bottom contour. Look for the 15-20 ft transition from sand/mud to rock, brush on a drop, bridge pilings, and channel swing banks. Always keep contact with the bottom or the cover, then pause. Where it fails: in stumps and brush, where the exposed treble hangs; in standing timber, use a small-bill square-bill instead. (General bass-fishing practice, not a Strike King claim.)

## Retrieves

### Long-cast steady grind
[**Retrieve-Long-cast-steady-grind**:: Long cast, rod tip pointed at the bait, reel steadily so the bill digs and the body rubs rock.]

*When:* Deep ledge at 15-20 ft

### Dive-and-hold
[**Retrieve-Dive-and-hold**:: Crank down, stop, let it float up; hold the pause until the line goes slack and then take two turns.]

*When:* Fish suspended over the ledge

### Hard-bump and pause
[**Retrieve-Hard-bump-and-pause**:: Crank until the bait hits, slow to a crawl, pause, and let the bait back up off the rock; most bites come on the pause.]

*When:* Rock bottom, cold front fish

## Gear and knots

[**Line**:: 10-12 lb fluorocarbon for max depth]
[**Rod**:: 7'6-8'6 glass or composite deep-crank rod]
[**Reel ratio**:: 5.0:1-6.2:1 low-speed reel]
[**Knot**:: free-swinging knots]

General practice: 7'6-8'6 glass or composite deep-crank rod (long rods have more casting distance and bend to protect the hooks), 5.0:1-6.2:1 low-speed reel (pulling a 1 oz bait is work), 10-12 lb fluorocarbon for max depth; use free-swinging knots. Use a reel with at least a 5.x gear ratio and a smooth drag; the bait can generate heavy fish-fight loads on short lines. (General bass-fishing practice, not a Strike King claim.)

## Hardware and tuning

Tackle Warehouse lists the 6XD with the standard trebles and recommends the hook upgrade. The inventory items mostly show silver/black treble sets and one with bronze-tinted trebles, so factory or replaced hooks cannot be told apart from photos. Tuning by line-tie bend, as for any crank; check the bill for stress cracks on the deepest-diving baits, as it is the most-flexed part of this bait. (General bass-fishing practice, not a Strike King claim.)

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 16 colorways, 18 lures |
| Cited depth | 17 to 17 ft |
| Depth rank in category | 2 of 22 models with a cited depth (1 = deepest) |
| Similar depth | [[6th-sense-cloud-9-c15\|6th Sense Cloud 9 C15]], [[strike-king-5xd\|Strike King Pro Model 5XD]], [[tactical-bassin-dd-crank-75\|Tactical Bassin DD Crank 75]] |

Built from cited specs only; see [[guide-depth-coverage|Depth coverage]] and [[guide-pick-a-bait|Pick a bait]] for the whole box.

## Regional fit: North Florida

[**Depth-Mode**:: fixed-dive (sourced max depth present)]

| Water type | Fit |
|---|---|
| tannic | situational |
| stained | good |
| clear | good |

*Basis: general practice, rule-derived from this bait's traits (sound, depth, category); see [[guide-north-florida-water-types|North Florida water types]]. Adjust after you fish it.*

- dives 17 ft: most North Florida tannic grass/river edges are shallower

## Compared with other models in this inventory

Versus the 3XD (2 in, 7/16 oz, 10-12 ft) and 5XD (2.5 in, 5/8 oz, 15 ft) per Tackle Warehouse: the 6XD is the deepest and heaviest, the pick for 17 ft+ fish and for heavy vibration. It is also the hardest to fish all day. In this inventory it has the widest color spread after the 3XD, mostly natural shad, chrome, and craw patterns.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[strike-king-5xd\|Strike King Pro Model 5XD]] | same type (crankbait); same subtype (deep-diver); shared cover: ledges, rock; shared season: fall, summer; shared clarity: clear, stained | 1 |
| [[strike-king-3xd\|Strike King Pro Model 3XD]] | same type (crankbait); same subtype (deep-diver); shared season: fall; shared clarity: clear, stained | 28 |
| [[13-fishing-cliff-banger-70\|13 Fishing Cliff Banger 70]] | same type (crankbait); same subtype (deep-diver); shared season: fall, summer; shared clarity: clear, stained | 15 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Bill Stress Cracks.** The bill flexes significantly on this deep-diver design. Inspect it for stress cracks before every trip, as a compromised bill will fail to reach the maximum depth or maintain proper action. This is standard maintenance for any large crankbait that dives into heavy cover or rock structures.

**Problem: Hook Identification.** Factory silver and replaced bronze-tinted trebles look similar in photos. Verify hook condition by physical inspection rather than visual assumption. Upgrade to stronger hooks if fishing heavy cover like rock ledges, as standard trebles may bend under pressure from large bass.

**Problem: Rod Tip Pull.** The bait's weight and diving force pull the rod tip down aggressively. Using a short or stiff rod can cause fatigue or loss of control. A longer glass or composite rod absorbs this pressure better, allowing you to feel bottom structure without snapping the line.

**FAQ: How do I tune it?** *(general practice)* Adjust the line-tie bend slightly left or right to correct any lateral drift. This ensures the bait tracks straight during a steady grind retrieve. Proper tuning is essential for maintaining consistent depth and vibration, especially when fishing clear water where fish are more pressured.

**FAQ: What line works best?** Use ten to twelve pound fluorocarbon. This diameter balances strength with minimal stretch, helping the bill dig deeper and transmit vibration better than braided line. Thinner lines may not provide enough resistance for maximum depth in windy conditions.

**summer.** Target bass holding near ledges and rock in water between seventy and eighty-five degrees. Cast long over the deepest structure and retrieve steadily so the bill digs deep enough to rub stone. Pause occasionally to trigger strikes from shad or crawfish imitators.

**fall.** Fish this lure in clear or stained water as temperatures remain within the effective range. Focus on rocky cover where bass ambush forage like big bluegill. Use a steady grind with pauses to let the bait settle near the bottom structure.

**When not to throw it.** Avoid this heavy deep-diver when wind makes long casts difficult or when using short rods that cannot handle the pull. It is also ineffective if bass are targeting smaller prey, as the large profile and wide wobble may be too conspicuous for finicky fish.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## All catalog colorways

> [!example]- 34 colorways listed by the retailer (9 marked as in my box)
> Reference thumbnails from the retailer's colorway list (private, local files; source page linked below). An 'in my box' tag means a confirmed colorway of mine has the same name.
>
> | | | | |
> |---|---|---|---|
> | ![[catalog-strike-king-6xd-01-sexy-shad.webp\|110]]<br>Sexy Shad (mine) | ![[catalog-strike-king-6xd-02-powder-blue-back-char.webp\|110]]<br>Powder Blue Back Char (mine) | ![[catalog-strike-king-6xd-03-bone-craw.webp\|110]]<br>Bone Craw | ![[catalog-strike-king-6xd-04-chart-spring-craw.webp\|110]]<br>Chart Spring Craw |
> | ![[catalog-strike-king-6xd-05-demon-craw.webp\|110]]<br>Demon Craw | ![[catalog-strike-king-6xd-06-phantom-brown-craw.webp\|110]]<br>Phantom Brown Craw | ![[catalog-strike-king-6xd-07-barfish.webp\|110]]<br>Barfish | ![[catalog-strike-king-6xd-08-black-back-chart.webp\|110]]<br>Black Back/Chart |
> | ![[catalog-strike-king-6xd-09-blue-gizzard-shad.webp\|110]]<br>Blue Gizzard Shad | ![[catalog-strike-king-6xd-10-chart-blue-black-splatterback.webp\|110]]<br>Chart Blue Black Splatterback | ![[catalog-strike-king-6xd-11-chart-perch.webp\|110]]<br>Chart Perch | ![[catalog-strike-king-6xd-12-chart-belly-craw.webp\|110]]<br>Chart Belly Craw |
> | ![[catalog-strike-king-6xd-13-chartreuse-sexy-shad.webp\|110]]<br>Chartreuse Sexy Shad | ![[catalog-strike-king-6xd-14-chartreuse-shad.webp\|110]]<br>Chartreuse Shad | ![[catalog-strike-king-6xd-15-crystal-shad.webp\|110]]<br>Crystal Shad | ![[catalog-strike-king-6xd-16-gizzard-shad.webp\|110]]<br>Gizzard Shad (mine) |
> | ![[catalog-strike-king-6xd-17-green-back-chart.webp\|110]]<br>Green Back/Chart (mine) | ![[catalog-strike-king-6xd-18-green-gizzard-shad.webp\|110]]<br>Green Gizzard Shad | ![[catalog-strike-king-6xd-19-natural-bream.webp\|110]]<br>Natural Bream (mine) | ![[catalog-strike-king-6xd-20-natural-shad.webp\|110]]<br>Natural Shad (mine) |
> | ![[catalog-strike-king-6xd-21-nude.webp\|110]]<br>Nude | ![[catalog-strike-king-6xd-22-olive-shad.webp\|110]]<br>Olive Shad | ![[catalog-strike-king-6xd-23-oyster.webp\|110]]<br>Oyster | ![[catalog-strike-king-6xd-24-pearl-black-splatter-w-char.webp\|110]]<br>Pearl/Black Splatter w/Char |
> | ![[catalog-strike-king-6xd-25-pro-blue.webp\|110]]<br>Pro Blue | ![[catalog-strike-king-6xd-26-summer-sexy-shad.webp\|110]]<br>Summer Sexy Shad | ![[catalog-strike-king-6xd-27-tennessee-shad.webp\|110]]<br>Tennessee Shad | ![[catalog-strike-king-6xd-28-the-shizzle.webp\|110]]<br>The Shizzle |
> | ![[catalog-strike-king-6xd-29-tn-shad-2-0.webp\|110]]<br>TN Shad 2.0 (mine) | ![[catalog-strike-king-6xd-30-yellow-perch.webp\|110]]<br>Yellow Perch | ![[catalog-strike-king-6xd-31-chili-craw.webp\|110]]<br>Chili Craw (mine) | ![[catalog-strike-king-6xd-32-citrus-shad.webp\|110]]<br>Citrus Shad (mine) |
> | ![[catalog-strike-king-6xd-33-delta-red.webp\|110]]<br>Delta Red | ![[catalog-strike-king-6xd-34-sexy-blue-back-herring.webp\|110]]<br>Sexy Blue Back Herring |  |  |

### Best fits by water type (name-based, general practice)

| Water | Colorways (strongest first) |
|---|---|
| tannic | Chili Craw (mine), Citrus Shad (mine), Green Back/Chart (mine), Powder Blue Back Char (mine), Black Back/Chart, Blue Gizzard Shad |
| stained | Chili Craw (mine), Citrus Shad (mine), Green Back/Chart (mine), Powder Blue Back Char (mine), Black Back/Chart, Blue Gizzard Shad |
| clear | Gizzard Shad (mine), Natural Bream (mine), Natural Shad (mine), Sexy Shad (mine), TN Shad 2.0 (mine), Crystal Shad |

*Family is inferred from each colorway name by keyword rules, then rated for each water type with the same rule table used for my own lures (see [[guide-north-florida-water-types|North Florida water types]]). It is not a popularity ranking: no sales or catch data is used. Source: [retailer page](https://www.tacklewarehouse.com/descpage-SK6XD.html).*

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[strike-king-6xd-black-gold-olive-back-top-view\|black gold olive back top view]] | 1 | low |
| [[strike-king-6xd-chartreuse-olive-back-red-gill\|chartreuse olive back red gill]] | 1 | medium |
| [[strike-king-6xd-red-black-craw\|Chili Craw]] | 1 | medium |
| [[strike-king-6xd-chrome-holographic-blue-tint\|chrome holographic blue tint]] | 1 | medium |
| [[strike-king-6xd-blue-back-white-chartreuse-belly\|Citrus Shad]] | 1 | high |
| [[strike-king-6xd-clear-belly-gray-back-yellow-line\|clear belly gray back yellow line]] | 1 | medium |
| [[strike-king-6xd-gray-back-pearl-white-spot\|Gizzard Shad]] | 1 | medium |
| [[strike-king-6xd-gold-olive-back-black-spot\|gold olive back black spot]] | 1 | medium |
| [[strike-king-6xd-lime-green-back-yellow-belly\|Green Back/Chart]] | 1 | medium |
| [[strike-king-6xd-realistic-olive-orange-belly-red-eye\|Natural Bream]] | 2 | medium |
| [[strike-king-6xd-dark-green-back-silver-yellow-line\|Natural Shad]] | 1 | medium |
| [[strike-king-6xd-olive-tan-back-pearl-white-pink-chin\|olive tan back pearl white pink chin]] | 1 | medium |
| [[strike-king-6xd-blue-back-chartreuse-orange-throat\|Powder Blue Back Char]] | 2 | high |
| [[strike-king-6xd-gray-silver-yellow-line-white-belly\|Sexy Shad]] | 1 | medium |
| [[strike-king-6xd-silver-bluegill-olive-bars-purple-tail\|silver bluegill olive bars purple tail]] | 1 | medium |
| [[strike-king-6xd-tan-orange-back-white-belly\|TN Shad 2.0]] | 1 | medium |

> [!methodology-and-sources]- Sources
> - https://www.tacklewarehouse.com/descpage-SK6XD.html
> - https://www.tacklewarehouse.com/Strike_King_Pro_Model_6XD_Crankbaits/descpage-SK6XD.html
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

1. **[[strike-king-5xd|Strike King Pro Model 5XD]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

2. **[[strike-king-3xd|Strike King Pro Model 3XD]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

3. **[[moc-brand-strike-king|Strike King brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

4. **[[moc-category-crankbait|Crankbaits]]**
   - *Connection*: How this bait fits next to other crankbaits.

