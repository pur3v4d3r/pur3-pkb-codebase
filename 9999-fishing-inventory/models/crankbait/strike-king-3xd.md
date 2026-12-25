---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/crankbait/deep-diver
- fishing/brand/strike-king
aliases:
- Strike King Pro Model 3XD
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-crankbait]]'
link-related:
- '[[moc-brand-strike-king]]'
- '[[strike-king-5xd]]'
- '[[strike-king-6xd]]'
model_slug: strike-king-3xd
brand: Strike King
model: Pro Model 3XD
size_label: 3XD
category: crankbait
subcategory: deep-diver
colorways_in_inventory: 23
total_quantity: 28
length_in: 2
weight_oz: 0.4375
depth_min_ft: 10
depth_max_ft: 12
seasons:
- fall
clarities:
- clear
- stained
cover:
- points
- ledges
- chunk-rock
- rock
- grass-edges
- stumps
depth_mode: fixed-dive
regional_fit_tannic: situational
regional_fit_stained: good
regional_fit_clear: good
---
# Strike King Pro Model 3XD

> [!abstract] Overview
> The 3XD is the smallest of Strike King's XD deep-diving series: a 2 inch, 7/16 oz fat-bodied crank with a long clear bill, listed by Tackle Warehouse at 10-12 ft. Reach for it when fish are holding on the 8-12 foot band and a full-size 6XD would be overkill or spooky: pressured ledges, early-fall transition banks, clear water where fish want a compact profile. It is the 'finesse deep crank' of the family. Identity note: the 23 inventory items filed here were identified by folder and body size only; no stamp was legible, so every one is a 3XD by folder prior and relative size, not by marking.

[**Inventory**:: 23 colorways, 28 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          deep-diver                                     │
│ Length        2 in                                           │
│ Weight        0.4375 oz                                      │
│ Buoyancy      unknown                                        │
│ Seasons       ○ pre-spawn ○ spawn ○ post-spawn ○ summer ●    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ In my box     28 lures, 23 colorways                         │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ··········██········
            10 to 12 ft
```

### Colors I carry

```chart
type: bar
labels: ["chartreuse-bright", "craw-red", "perch-firetiger", "bluegill-green", "shad-natural", "custom-specialty", "bone-white", "chrome-flash", "black-blue"]
series:
  - title: "Lures"
    data: [6, 4, 4, 4, 3, 3, 2, 1, 1]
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
| length_in | 2 | retailer | [source](https://www.tacklewarehouse.com/descpage-SK3XD.html) |
| weight_oz | 0.4375 | retailer | [source](https://www.tacklewarehouse.com/descpage-SK3XD.html) |
| depth_min_ft | 10 | retailer | [source](https://www.tacklewarehouse.com/descpage-SK3XD.html) |
| depth_max_ft | 12 | retailer | [source](https://www.tacklewarehouse.com/descpage-SK3XD.html) |

## How it works

General practice for short, wide-bodied deep divers: a tight, high-frequency wobble that stays active at slow speed because the body is small and the bill is long relative to it. The long bill does the work of getting to depth on a short cast, and a short bait reaches rated depth faster than a bigger one on the same line, so you waste less of the cast diving. The bill digs and then deflects off bottom; the bait kicks up and over rock rather than hanging. Where it fails: it will not reach rated depth on heavy line or with a long, high-rod-angle retrieve, and in heavy current the small body gets pushed off its line. (General bass-fishing practice, not a Strike King claim.)

## Conditions and forage

Fits clear to lightly stained water, 55-75F, when fish are suspended or staged just off cover on points, ledges, and channel swings. The small profile matches bluegill, young-of-year shad, and small perch and crawfish. In my read of the color range in hand (natural shad, craws, chartreuse/blue), match the 3XD to the clarity: translucent shad patterns in clear water, chartreuse and firetiger when stained. It fails in cold water below roughly 50F, where bass will not chase a moving bait and a crank needs to be bounced very slowly, and in heavy mud where the small vibration is not felt. (General bass-fishing practice, not a Strike King claim.)

| Tactic profile | |
|---|---|
| Water clarity | clear, stained |
| Season | fall |
| Cover | points, ledges, chunk-rock, rock, grass-edges, stumps |
| Forage | bluegill, shad, perch, crawfish |
| Target species | bass |
| Water temp (F) | 55 to 75 |

## Cover tactics

Fish it on the first drop-off past visible cover: gravel and chunk-rock points, rock ledges, the outside edge of grass lines, brush-pile tops at 8-12 ft. The point is contact: let the bill tick rock and stumps, then pause when it hangs so it floats up a few inches. Cast past the target and bring it through the strike zone at an angle, so the bait spends as long as possible at depth. Avoid dense brush and hard wood with this bait; the exposed bill and two trebles will hang on anything with limbs. Where it fails: in 14+ ft, it is under-gunned, go to a 5XD or 6XD. (General bass-fishing practice, not a Strike King claim.)

## Retrieves

### Steady slow-roll
[**Retrieve-Steady-slow-roll**:: Cast long, reel at a pace that keeps the rod loaded with a bit of bill pressure; keep the rod tip low to hold depth.]

*When:* Cool-to-moderate water, fish on points

### Stop-and-go through contact
[**Retrieve-Stop-and-go-through-contact**:: Reel until the bill hits cover, stop for a one-count so the bait floats up, then resume. Most bites come on the restart.]

*When:* Bottom is rock or stumps; fish are neutral

### Rod-sweep with pause
[**Retrieve-Rod-sweep-with-pause**:: Sweep the rod sideways in 2-3 foot pulls and pause, letting the bait suspend slightly higher than it dives.]

*When:* Fish are tight to a ledge and short-striking

## Gear and knots

[**Line**:: 10-12 lb fluorocarbon for max depth, 12-15 lb around rock]
[**Rod**:: 7-7'6 medium or medium-heavy glass or composite crankbait rod with a parabolic bend]
[**Reel ratio**:: 5.x:1 to 6.x:1]
[**Knot**:: Palomar or loop knot (non-slip/Rapala)]

General practice: 7-7'6 medium or medium-heavy glass or composite crankbait rod with a parabolic bend; 5.x:1 to 6.x:1 reel; 10-12 lb fluorocarbon for max depth, 12-15 lb if fishing around rock. Thinner line gets deeper, so line diameter is the first variable to change. A Palomar or a loop knot (non-slip/Rapala knot) lets the bait swing freely and is a common choice for cranks. (General bass-fishing practice, not a Strike King claim.)

## Hardware and tuning

Stock hooks on the retail listing are described only as upgradeable trebles; Tackle Warehouse recommends upgrading. In practice, swap to sharper, stronger trebles one size up in gauge only if the bait's balance still allows it, and check that the bait swims straight out of the box: if it tracks to one side, bend the line tie slightly the opposite direction in tiny increments. Replace split rings that show rust before fishing saltwater-adjacent or brackish water. The inventory items show a mix of silver/black and red-painted front trebles; the red is cosmetic. (General bass-fishing practice, not a Strike King claim.)

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 23 colorways, 28 lures |
| Cited depth | 10 to 12 ft |
| Depth rank in category | 5 of 22 models with a cited depth (1 = deepest) |
| Similar depth | [[6th-sense-cloud-9-c10\|6th Sense Cloud 9 C10]], [[strike-king-kvd-1-5-deep-squarebill\|Strike King KVD 1.5 Deep Diver Squarebill]], [[strike-king-kvd-1-5-flat-side\|Strike King KVD 1.5 HC Flat Side Crankbait]] |

Built from cited specs only; see [[guide-depth-coverage|Depth coverage]] and [[guide-pick-a-bait|Pick a bait]] for the whole box.

## Regional fit: North Florida

[**Depth-Mode**:: fixed-dive (sourced max depth present)]

| Water type | Fit |
|---|---|
| tannic | situational |
| stained | good |
| clear | good |

*Basis: general practice, rule-derived from this bait's traits (sound, depth, category); see [[guide-north-florida-water-types|North Florida water types]]. Adjust after you fish it.*

- dives 12 ft: most North Florida tannic grass/river edges are shallower

## Compared with other models in this inventory

Versus the 5XD (2.5 in, 5/8 oz, 15 ft) and 6XD (3 in, 1 oz, 17 ft+) per the same retailer's pages: the 3XD is about half the weight of the 5XD and trades 3-5 feet of depth for a smaller profile and an easier retrieve. Choose 3XD at 8-12 ft in clear water, 5XD for the 12-15 ft ledge, 6XD only when fish are truly deep, since it requires heavier gear and more arm to fish all day.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[strike-king-5xd\|Strike King Pro Model 5XD]] | same type (crankbait); same subtype (deep-diver); shared cover: chunk-rock, ledges, points, rock; shared forage: bluegill, crawfish; shared season: fall; shared clarity: clear, stained | 1 |
| [[13-fishing-cliff-banger-70\|13 Fishing Cliff Banger 70]] | same type (crankbait); same subtype (deep-diver); shared cover: chunk-rock, ledges, points; shared forage: bluegill, crawfish, shad; shared clarity: clear, stained | 15 |
| [[strike-king-6xd\|Strike King Pro Model 6XD]] | same type (crankbait); same subtype (deep-diver); shared season: fall; shared clarity: clear, stained | 18 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Side-tracking.** If the lure pulls left or right out of the box, adjust the line tie. Bend it slightly in the opposite direction using tiny increments until it runs straight. This ensures the bill digs correctly and the bait reaches its rated depth without wasting cast distance fighting lateral drift.

**Problem: Hook dullness.** Stock trebles are often soft or dull from manufacturing. Upgrade to sharper, stronger hooks one size up in gauge if the bait's balance allows. This improves hook-up ratios when bass strike hard near rock or stumps, ensuring penetration rather than deflection.

**Problem: Corrosion.** Inspect split rings for rust before fishing brackish or saltwater-adjacent areas. Replace any corroded hardware immediately to prevent failure during a fight. Fresh connections maintain structural integrity when the bait deflects off bottom cover like chunk-rock or ledges.

**FAQ: Why use lighter line?** Heavier line increases drag and prevents the bill from reaching rated depth. Use ten to twelve pound fluorocarbon for maximum penetration. The small body reaches depth faster on light line, allowing you to fish more of the cast rather than just the tail end.

**FAQ: How to handle cover?** The long bill deflects off bottom contact. Use a steady slow-roll or stop-and-go retrieve through rock and stumps. The bait kicks up over obstacles rather than hanging. This action keeps it active near points, ledges, and grass-edges where bass hold.

**fall.** Target points, ledges, and rock structures where bass hold during cooling water. Use a steady slow-roll or stop-and-go retrieve to mimic bluegill or shad moving along chunk-rock and stump edges. The bait deflects off bottom contact rather than hanging. Pair with fluorocarbon line for depth penetration in clear or stained water.

**When not to throw it.** Avoid this lure in heavy current, as the small body gets pushed off its intended path. Do not use heavy line if you need maximum depth, as it restricts diving ability. Skip high-rod-angle retrieves that prevent the bill from reaching rated depth. It is less effective when bass are targeting forage outside the bluegill, shad, perch, or crawfish profile.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## All catalog colorways

> [!example]- 32 colorways listed by the retailer (8 marked as in my box)
> Reference thumbnails from the retailer's colorway list (private, local files; source page linked below). An 'in my box' tag means a confirmed colorway of mine has the same name.
>
> | | | | |
> |---|---|---|---|
> | ![[catalog-strike-king-3xd-01-gizzard-shad.webp\|110]]<br>Gizzard Shad | ![[catalog-strike-king-3xd-02-green-gizzard-shad.webp\|110]]<br>Green Gizzard Shad | ![[catalog-strike-king-3xd-03-powder-blue-back-char.webp\|110]]<br>Powder Blue Back Char (mine) | ![[catalog-strike-king-3xd-04-black-back-chart.webp\|110]]<br>Black Back/Chart |
> | ![[catalog-strike-king-3xd-05-blue-gill.webp\|110]]<br>Blue Gill (mine) | ![[catalog-strike-king-3xd-06-blue-gizzard-shad.webp\|110]]<br>Blue Gizzard Shad | ![[catalog-strike-king-3xd-07-bone-craw.webp\|110]]<br>Bone Craw | ![[catalog-strike-king-3xd-08-brown-gourd.webp\|110]]<br>Brown Gourd |
> | ![[catalog-strike-king-3xd-09-chart-belly-craw.webp\|110]]<br>Chart Belly Craw | ![[catalog-strike-king-3xd-10-chart-perch.webp\|110]]<br>Chart Perch | ![[catalog-strike-king-3xd-11-chart-spring-craw.webp\|110]]<br>Chart Spring Craw | ![[catalog-strike-king-3xd-12-chartreuse-sexy-shad.webp\|110]]<br>Chartreuse Sexy Shad |
> | ![[catalog-strike-king-3xd-13-chartreuse-shad.webp\|110]]<br>Chartreuse Shad (mine) | ![[catalog-strike-king-3xd-14-chili-craw.webp\|110]]<br>Chili Craw (mine) | ![[catalog-strike-king-3xd-15-citrus-shad.webp\|110]]<br>Citrus Shad | ![[catalog-strike-king-3xd-16-delta-red.webp\|110]]<br>Delta Red (mine) |
> | ![[catalog-strike-king-3xd-17-demon-craw.webp\|110]]<br>Demon Craw | ![[catalog-strike-king-3xd-18-fire-craw.webp\|110]]<br>Fire Craw | ![[catalog-strike-king-3xd-19-firetiger.webp\|110]]<br>Firetiger (mine) | ![[catalog-strike-king-3xd-20-green-tomato.webp\|110]]<br>Green Tomato |
> | ![[catalog-strike-king-3xd-21-brown-org-belly-craw.webp\|110]]<br>Brown Org Belly Craw | ![[catalog-strike-king-3xd-22-pearl-chart-belly.webp\|110]]<br>Pearl Chart Belly (mine) | ![[catalog-strike-king-3xd-23-phantom-brown-craw.webp\|110]]<br>Phantom Brown Craw | ![[catalog-strike-king-3xd-24-phantom-watermelon-red-craw.webp\|110]]<br>Phantom Watermelon Red Craw |
> | ![[catalog-strike-king-3xd-25-rootbeer.webp\|110]]<br>Rootbeer | ![[catalog-strike-king-3xd-26-sexy-shad.webp\|110]]<br>Sexy Shad | ![[catalog-strike-king-3xd-27-summer-sexy-shad.webp\|110]]<br>Summer Sexy Shad | ![[catalog-strike-king-3xd-28-tennessee-shad.webp\|110]]<br>Tennessee Shad |
> | ![[catalog-strike-king-3xd-29-the-shizzle.webp\|110]]<br>The Shizzle | ![[catalog-strike-king-3xd-30-tn-shad-2-0.webp\|110]]<br>TN Shad 2.0 | ![[catalog-strike-king-3xd-31-wicked-firetiger.webp\|110]]<br>Wicked Firetiger (mine) | ![[catalog-strike-king-3xd-32-yellow-perch.webp\|110]]<br>Yellow Perch |

### Best fits by water type (name-based, general practice)

| Water | Colorways (strongest first) |
|---|---|
| tannic | Chartreuse Shad (mine), Chili Craw (mine), Delta Red (mine), Firetiger (mine), Pearl Chart Belly (mine), Powder Blue Back Char (mine) |
| stained | Chartreuse Shad (mine), Chili Craw (mine), Delta Red (mine), Firetiger (mine), Pearl Chart Belly (mine), Powder Blue Back Char (mine) |
| clear | Blue Gill (mine), Gizzard Shad, Green Gizzard Shad, Green Tomato, Sexy Shad, Summer Sexy Shad |

*Family is inferred from each colorway name by keyword rules, then rated for each water type with the same rule table used for my own lures (see [[guide-north-florida-water-types|North Florida water types]]). It is not a popularity ranking: no sales or catch data is used. Source: [retailer page](https://www.tacklewarehouse.com/descpage-SK3XD.html).*

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[strike-king-3xd-black-back-chrome-yellow-line\|black back chrome yellow line]] | 1 | medium |
| [[strike-king-3xd-black-back-pearl-yellow-line\|black back pearl yellow line]] | 1 | medium |
| [[strike-king-3xd-black-blue-bars-red-eye\|black blue bars red eye]] | 1 | medium |
| [[strike-king-3xd-black-gold-orange-scale\|black gold orange scale]] | 2 | medium |
| [[strike-king-3xd-blue-back-gold-brown-belly\|Blue Gill]] | 1 | high |
| [[strike-king-3xd-chartreuse-green-back-black-fleck\|chartreuse green back black fleck]] | 1 | medium |
| [[strike-king-3xd-lavender-gray-back-pearl-white\|Chartreuse Shad]] | 1 | medium |
| [[strike-king-3xd-chartreuse-yellow-red-gill\|chartreuse yellow red gill]] | 1 | medium |
| [[strike-king-3xd-bright-orange-red-black-craw\|Chili Craw]] | 1 | medium |
| [[strike-king-3xd-cream-olive-back-red-eye-purple-spot\|cream olive back red eye purple spot]] | 1 | medium |
| [[strike-king-3xd-dark-red-black-tiger-craw\|Delta Red]] | 1 | medium |
| [[strike-king-3xd-fire-tiger-black-bars\|Firetiger]] | 4 | high |
| [[strike-king-3xd-gray-back-purple-tail-yellow-belly\|gray back purple tail yellow belly]] | 1 | medium |
| [[strike-king-3xd-green-back-black-fleck-yellow-belly\|green back black fleck yellow belly]] | 1 | medium |
| [[strike-king-3xd-lime-back-yellow-belly-spot\|lime back yellow belly spot]] | 1 | medium |
| [[strike-king-3xd-olive-back-white-belly-red-gill\|olive back white belly red gill]] | 2 | medium |
| [[strike-king-3xd-pearl-white-translucent-two-spots\|Pearl Chart Belly]] | 1 | medium |
| [[strike-king-3xd-pearl-white-tan-back-spot\|pearl white tan back spot]] | 1 | medium |
| [[strike-king-3xd-blue-back-chartreuse-orange-throat\|Powder Blue Back Char]] | 1 | high |
| [[strike-king-3xd-silver-bluegill-olive-bars-purple-tail\|silver bluegill olive bars purple tail]] | 1 | medium |
| [[strike-king-3xd-white-black-fleck-red-gill-yellow-belly\|white black fleck red gill yellow belly]] | 1 | medium |
| [[strike-king-3xd-black-green-bars\|Wicked Firetiger]] | 1 | high |
| [[strike-king-3xd-yellow-orange-black-fleck\|yellow orange black fleck]] | 1 | medium |

> [!methodology-and-sources]- Sources
> - https://www.tacklewarehouse.com/descpage-SK3XD.html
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

2. **[[strike-king-6xd|Strike King Pro Model 6XD]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

3. **[[moc-brand-strike-king|Strike King brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

4. **[[moc-category-crankbait|Crankbaits]]**
   - *Connection*: How this bait fits next to other crankbaits.

