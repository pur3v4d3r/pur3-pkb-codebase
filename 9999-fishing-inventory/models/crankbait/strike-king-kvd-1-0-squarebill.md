---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/crankbait/squarebill
- fishing/brand/strike-king
aliases:
- Strike King KVD 1.0 HC Squarebill (Silent)
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-crankbait]]'
link-related:
- '[[moc-brand-strike-king]]'
- '[[strike-king-kvd-1-5-squarebill]]'
- '[[strike-king-kvd-2-5-squarebill]]'
model_slug: strike-king-kvd-1-0-squarebill
brand: Strike King
model: KVD 1.0 HC Squarebill (Silent)
size_label: '1.0'
category: crankbait
subcategory: squarebill
colorways_in_inventory: 8
total_quantity: 11
length_in: 2.0
weight_oz: 0.25
depth_min_ft: 2
depth_max_ft: 4
sound_profile: silent
seasons:
- post-spawn
- fall
clarities:
- clear
- stained
cover:
- flats
- stumps
- docks
- shallow-grass
- riprap
- wood
depth_mode: fixed-dive
regional_fit_tannic: situational
regional_fit_stained: good
regional_fit_clear: good
---
# Strike King KVD 1.0 HC Squarebill (Silent)

> [!abstract] Overview
> The KVD 1.0 is the smallest bait in Strike King's HC Squarebill Silent line. Tackle Warehouse lists it at 2 inches, 1/4 ounce and 2-4 feet, with a solid, rattle-free body. I reach for it when the bass are in less than four feet of water, the water has been pounded, and the standard 1.5 looks like too much bait. The eight colorways in this inventory are photographed with clear or metal-look bills, and only two match the official chart with confidence. Several look like Sexy Shad, Gizzard Shad and craw patterns from that chart, but the swatches only support candidates.

[**Inventory**:: 8 colorways, 11 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          squarebill                                     │
│ Length        2.0 in                                         │
│ Weight        0.25 oz                                        │
│ Buoyancy      unknown                                        │
│ Seasons       ○ pre-spawn ○ spawn ● post-spawn ○ summer ●    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ In my box     11 lures, 8 colorways                          │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ··██················
            2 to 4 ft
```

### Colors I carry

```chart
type: bar
labels: ["shad-natural", "chartreuse-bright", "craw-red", "perch-firetiger", "bluegill-green"]
series:
  - title: "Lures"
    data: [3, 3, 2, 2, 1]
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
| length_in | 2.0 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_KVD_10_HC_Squarebill_Silent_Crankbait/descpage-SKVD1.html) |
| weight_oz | 0.25 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_KVD_10_HC_Squarebill_Silent_Crankbait/descpage-SKVD1.html) |
| depth_min_ft | 2 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_KVD_10_HC_Squarebill_Silent_Crankbait/descpage-SKVD1.html) |
| depth_max_ft | 4 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_KVD_10_HC_Squarebill_Silent_Crankbait/descpage-SKVD1.html) |
| sound_profile | silent | retailer | [source](https://www.tacklewarehouse.com/Strike_King_KVD_10_HC_Squarebill_Silent_Crankbait/descpage-SKVD1.html) |

## How it works

The thin squarebill lip grabs water immediately and drives the body into a tight, erratic wobble that kicks sideways off whatever it touches. The lip is short, so the bait reaches its running depth within a few feet of the cast and spends almost no time in the transition zone where bass can't reach it. At 1/4 ounce the body has little inertia, so deflections are quick and the bait recovers fast after a hit. The cost is casting distance and wind performance. Because it is silent, all the attraction is visual and vibrational. General practice: a lighter body also pulls out of snags more easily with a slight rod snap.

## Conditions and forage

Think shallow, clear to lightly stained water, 50-70 degrees, with bass keyed on small bluegill, young shad or crawfish. It excels where fish are pressured or finicky, because the small size and silence read as a natural prey item rather than a lure. Post-spawn bass guarding bluegill fry and early fall fish chasing small shad are the clearest windows. In dirty water or heavy wind the 1.0 gets lost and the larger 1.5 or 2.5 is the better call. General practice: match the dominant forage first, then adjust brightness for clarity.

| Tactic profile | |
|---|---|
| Water clarity | clear, stained |
| Season | post-spawn, fall |
| Cover | flats, stumps, docks, shallow-grass, riprap, wood |
| Forage | small bluegill, young shad, crawfish |
| Target species | bass |
| Water temp (F) | 50 to 70 |

## Cover tactics

Work it over shallow flats, around isolated stumps, along dock pilings, over the tops of sparse grass and tight to riprap. Because it only runs 2-4 feet it is a poor choice for deeper laydowns, but it shines on the shallow end of a wood pile where a bigger bait would hang. Aim casts to land past the target and rip the bait into contact; the first contact is the strike trigger. Where it fails: heavy weeds that foul the front treble, and any cover deeper than about four feet.

## Retrieves

### Steady shallow crank
[**Retrieve-Steady-shallow-crank**:: Cast past the cover, reel just fast enough to keep the lip bumping bottom or wood, and let deflections do the work.]

*When:* Bass are active over a flat or along a bank

### Stop-and-go
[**Retrieve-Stop-and-go**:: Crank down, then pause one to two seconds after bumping a stump or rock. The slow float-up of a floating squarebill (general practice) triggers followers.]

*When:* Cold front or pressured fish, 55-65 degrees

### Slow roll over grass tops
[**Retrieve-Slow-roll-over-grass-tops**:: Hold the rod tip high and ease the bait over the tips, ripping free when it catches.]

*When:* Sparse submerged grass at 2-3 feet

### Burn-and-pause on points
[**Retrieve-Burn-and-pause-on-points**:: Use a faster retrieve to maximize deflection, then pause when you feel contact.]

*When:* Aggressive fish on wind-blown points

## Gear and knots

[**Line**:: 10-14 lb fluorocarbon]
[**Rod**:: 6'10"-7'2" medium-power moderate-action fiberglass or composite crankbait rod]
[**Reel ratio**:: 6.2:1 to 7.1:1]
[**Knot**:: non-slip loop knot; a snap is a reasonable alternative]

A 6'10"-7'2" medium-power moderate-action fiberglass or composite crankbait rod, a 6.2:1 to 7.1:1 reel and 10-14 lb fluorocarbon are a practical match; this is general practice, not a Strike King spec. Lighter line improves the wobble on such a small, light bait. A non-slip loop knot gives the body freedom to swing, and a snap is a reasonable alternative.

## Hardware and tuning

The treble hooks hang from split rings on a solid-body bait. Several of the baits I photographed carry feathered rear trebles or a blade, which adds drag and lift and slightly shortens the running depth. If the bait runs off-center, bend the line-tie slightly toward the side it veers away from in tiny increments; confirm it in a bucket or at the dock before fishing. Swap to sharper, stronger trebles when the factory hooks dull.

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 8 colorways, 11 lures |
| Cited depth | 2 to 4 ft |
| Depth rank in category | 17 of 22 models with a cited depth (1 = deepest) |
| Similar depth | [[13-fishing-jabber-jaw-60\|13 Fishing Jabber Jaw 60]], [[13-fishing-scamp-1-5\|13 Fishing Scamp 1.5]], [[6th-sense-crush-100x\|6th Sense Crush 100X Squarebill]], [[lucky-craft-lc-1-5-drs\|Lucky Craft LC 1.5 DRS]], [[lucky-craft-lc-1-5-squarebill\|Lucky Craft LC 1.5 Silent Squarebill]] |
| Sound | silent; 5 other crankbaits share it |

Built from cited specs only; see [[guide-depth-coverage|Depth coverage]] and [[guide-pick-a-bait|Pick a bait]] for the whole box.

## Regional fit: North Florida

[**Depth-Mode**:: fixed-dive (sourced max depth present)]

| Water type | Fit |
|---|---|
| tannic | situational |
| stained | good |
| clear | good |

*Basis: general practice, rule-derived from this bait's traits (sound, depth, category); see [[guide-north-florida-water-types|North Florida water types]]. Adjust after you fish it.*

- silent: less sound to draw fish in tannic water
- shallow diver: fits grass lines and wood

## Compared with other models in this inventory

The 1.0 runs shallower and smaller than the 1.5 (2-1/4 inch, 3-6 ft) and 2.5 (2-3/4 inch, 5/8 oz, 3-6 ft) in this inventory. Pick it for pressured, clear, shallow water; move to the 1.5 for the all-round bait and the 2.5 for dirty water and heavier cover.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[lucky-craft-lc-1-5-squarebill\|Lucky Craft LC 1.5 Silent Squarebill]] | same type (crankbait); same subtype (squarebill); depth overlap (2 to 4 ft vs 3 to 4 ft); both quiet; shared cover: riprap, stumps, wood; shared season: fall, post-spawn; shared clarity: clear, stained | 10 |
| [[13-fishing-scamp-60\|13 Fishing Scamp 60]] | same type (crankbait); same subtype (squarebill); shared cover: docks, riprap, shallow-grass, stumps; shared season: fall, post-spawn; shared clarity: clear, stained | 7 |
| [[strike-king-kvd-1-5-squarebill\|Strike King KVD 1.5 HC Squarebill (Silent)]] | same type (crankbait); same subtype (squarebill); both quiet; shared cover: docks, flats, riprap, shallow-grass; shared clarity: clear, stained | 52 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Veering off course.** If this squarebill pulls to one side, adjust the line tie. Bend it slightly toward the direction opposite the drift. Make tiny increments and test in a bucket before casting. This mechanical tweak corrects the wobble without altering the lure's inherent action or depth profile.

**Problem: Dull factory hooks.** The original trebles lose sharpness over time, reducing hook-up ratios on bass hiding in wood or riprap. Replace them with stronger, sharper aftermarket hooks to ensure penetration when the bait deflects off cover. This maintains the high strike conversion rate expected from a tight-wobbling squarebill.

**Problem: Snagging in heavy cover.** The short lip allows quick depth recovery, but the bait can still hang up on stumps or docks. A slight snap of the rod tip often frees it due to the low inertia of the quarter-ounce body. Avoid jerking hard, which bends hooks or breaks line. Let the deflection work naturally.

**FAQ: What line works best?** Ten to fourteen pound fluorocarbon is recommended for this lure. It provides enough abrasion resistance for wood and rock while maintaining sensitivity to feel deflections. The non-slip loop knot preserves the erratic wobble action better than a fixed knot, allowing the lip to move freely in the water.

**FAQ: When should I fish this?** Target post-spawn and fall seasons when water temperatures range from fifty to seventy degrees. Use it in clear or stained water near flats, stumps, docks, and shallow grass. The silent profile relies on visual attraction, making it effective when bass are holding close to cover structures.

**post-spawn.** Target bass holding near flats, stumps, or docks as they transition from spawning beds. Retrieve steadily along the cover edges, allowing the squarebill lip to deflect off wood or rock. The silent profile works well in clear water where fish are pressured. Let the bait bump bottom to trigger reaction strikes.

**fall.** Fish shallow grass, riprap, and wood as bass feed on small bluegill and crawfish before winter. Maintain a steady retrieve that keeps the lure in the strike zone without spooking wary fish. The tight wobble mimics injured forage. Deflections off cover often produce more hits than straight-line retrieves.

**When not to throw it.** Avoid this lure in heavy wind or when long casting distance is required, as the light body lacks inertia. It is less effective in deep water beyond four feet or in extremely murky conditions where visual attraction fails. Do not use if you need a loud rattling sound to locate scattered fish.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## All catalog colorways

> [!example]- 30 colorways listed by the retailer (4 marked as in my box)
> Reference thumbnails from the retailer's colorway list (private, local files; source page linked below). An 'in my box' tag means a confirmed colorway of mine has the same name.
>
> | | | | |
> |---|---|---|---|
> | ![[catalog-strike-king-kvd-1-0-squarebill-01-black-back-chart.webp\|110]]<br>Black Back/Chart (mine) | ![[catalog-strike-king-kvd-1-0-squarebill-02-blue-craw.webp\|110]]<br>Blue Craw | ![[catalog-strike-king-kvd-1-0-squarebill-03-bone-craw.webp\|110]]<br>Bone Craw | ![[catalog-strike-king-kvd-1-0-squarebill-04-brown-gourd.webp\|110]]<br>Brown Gourd |
> | ![[catalog-strike-king-kvd-1-0-squarebill-05-chart-perch.webp\|110]]<br>Chart Perch (mine) | ![[catalog-strike-king-kvd-1-0-squarebill-06-chartreuse-sexy-shad.webp\|110]]<br>Chartreuse Sexy Shad | ![[catalog-strike-king-kvd-1-0-squarebill-07-chart-spring-craw.webp\|110]]<br>Chart Spring Craw | ![[catalog-strike-king-kvd-1-0-squarebill-08-chili-craw.webp\|110]]<br>Chili Craw |
> | ![[catalog-strike-king-kvd-1-0-squarebill-09-chrome-sexy-shad.webp\|110]]<br>Chrome Sexy Shad | ![[catalog-strike-king-kvd-1-0-squarebill-10-delta-red.webp\|110]]<br>Delta Red | ![[catalog-strike-king-kvd-1-0-squarebill-11-demon-craw.webp\|110]]<br>Demon Craw | ![[catalog-strike-king-kvd-1-0-squarebill-12-fire-craw.webp\|110]]<br>Fire Craw |
> | ![[catalog-strike-king-kvd-1-0-squarebill-13-gizzard-shad.webp\|110]]<br>Gizzard Shad (mine) | ![[catalog-strike-king-kvd-1-0-squarebill-14-green-gourd.webp\|110]]<br>Green Gourd | ![[catalog-strike-king-kvd-1-0-squarebill-15-green-pump-craw.webp\|110]]<br>Green Pump Craw | ![[catalog-strike-king-kvd-1-0-squarebill-16-natural-bream.webp\|110]]<br>Natural Bream |
> | ![[catalog-strike-king-kvd-1-0-squarebill-17-natural-shad.webp\|110]]<br>Natural Shad | ![[catalog-strike-king-kvd-1-0-squarebill-18-neon-bluegill.webp\|110]]<br>Neon Bluegill | ![[catalog-strike-king-kvd-1-0-squarebill-19-orange-bream.webp\|110]]<br>Orange Bream | ![[catalog-strike-king-kvd-1-0-squarebill-20-brown-org-belly-craw.webp\|110]]<br>Brown Org Belly Craw |
> | ![[catalog-strike-king-kvd-1-0-squarebill-21-phantom-brown-craw.webp\|110]]<br>Phantom Brown Craw | ![[catalog-strike-king-kvd-1-0-squarebill-22-phantom-watermelon-red-craw.webp\|110]]<br>Phantom Watermelon Red Craw | ![[catalog-strike-king-kvd-1-0-squarebill-23-sexy-shad.webp\|110]]<br>Sexy Shad | ![[catalog-strike-king-kvd-1-0-squarebill-24-summer-sexy-shad.webp\|110]]<br>Summer Sexy Shad |
> | ![[catalog-strike-king-kvd-1-0-squarebill-25-table-rock-craw.webp\|110]]<br>Table Rock Craw | ![[catalog-strike-king-kvd-1-0-squarebill-26-tennessee-shad.webp\|110]]<br>Tennessee Shad (mine) | ![[catalog-strike-king-kvd-1-0-squarebill-27-the-shizzle.webp\|110]]<br>The Shizzle | ![[catalog-strike-king-kvd-1-0-squarebill-28-tn-shad-2-0.webp\|110]]<br>TN Shad 2.0 |
> | ![[catalog-strike-king-kvd-1-0-squarebill-29-wicked-firetiger.webp\|110]]<br>Wicked Firetiger | ![[catalog-strike-king-kvd-1-0-squarebill-30-yellow-perch.webp\|110]]<br>Yellow Perch |  |  |

### Best fits by water type (name-based, general practice)

| Water | Colorways (strongest first) |
|---|---|
| tannic | Black Back/Chart (mine), Chart Perch (mine), Blue Craw, Bone Craw, Brown Gourd, Brown Org Belly Craw |
| stained | Black Back/Chart (mine), Chart Perch (mine), Blue Craw, Bone Craw, Brown Gourd, Brown Org Belly Craw |
| clear | Gizzard Shad (mine), Tennessee Shad (mine), Chrome Sexy Shad, Green Gourd, Natural Bream, Natural Shad |

*Family is inferred from each colorway name by keyword rules, then rated for each water type with the same rule table used for my own lures (see [[guide-north-florida-water-types|North Florida water types]]). It is not a popularity ranking: no sales or catch data is used. Source: [retailer page](https://www.tacklewarehouse.com/Strike_King_KVD_10_HC_Squarebill_Silent_Crankbait/descpage-SKVD1.html).*

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[strike-king-kvd-1-0-squarebill-chartreuse-black-back-red-gill\|Black Back/Chart]] | 2 | high |
| [[strike-king-kvd-1-0-squarebill-blue-gray-back-chartreuse-line-white-belly\|blue-gray back, chartreuse lateral line, white belly]] | 1 | medium |
| [[strike-king-kvd-1-0-squarebill-olive-bluegill-pale-belly-bars\|Chart Perch]] | 1 | medium |
| [[strike-king-kvd-1-0-squarebill-green-back-chartreuse-sides-orange-belly\|dark green back, chartreuse sides, orange belly]] | 1 | medium |
| [[strike-king-kvd-1-0-squarebill-dark-red-craw-orange-belly\|dark red craw back with black bars, orange belly]] | 2 | medium |
| [[strike-king-kvd-1-0-squarebill-gray-back-pearl-white-black-spot\|Gizzard Shad]] | 1 | high |
| [[strike-king-kvd-1-0-squarebill-orange-tiger-black-bars-olive-back\|olive/yellow back, black tiger bars, orange belly and throat]] | 2 | medium |
| [[strike-king-kvd-1-0-squarebill-olive-back-pearl-belly-black-spot\|Tennessee Shad]] | 1 | medium |

> [!methodology-and-sources]- Sources
> - https://www.tacklewarehouse.com/Strike_King_KVD_10_HC_Squarebill_Silent_Crankbait/descpage-SKVD1.html
> - Color chart: https://www.tacklewarehouse.com/Strike_King_KVD_10_HC_Squarebill_Silent_Crankbait/descpage-SKVD1.html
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

