---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/crankbait/medium-diver
- fishing/brand/strike-king
aliases:
- Strike King Hybrid Hunter 3.5
- Strike King Hybrid Hunter
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-crankbait]]'
link-related:
- '[[moc-brand-strike-king]]'
- '[[strike-king-hybrid-hunter-jr]]'
model_slug: strike-king-hybrid-hunter
brand: Strike King
model: Hybrid Hunter
size_label: '3.5'
category: crankbait
subcategory: medium-diver
colorways_in_inventory: 3
total_quantity: 3
length_in: 3.5
weight_oz: 1
depth_min_ft: 3
depth_max_ft: 5
sound_profile: multi-rattle-high
seasons:
- pre-spawn
- summer
- fall
clarities:
- clear
- stained
cover:
- grass-edges
- laydowns
- docks
- riprap
- rock
depth_mode: fixed-dive
regional_fit_tannic: good
regional_fit_stained: good
regional_fit_clear: good
---
# Strike King Hybrid Hunter 3.5

> [!abstract] Overview
> The Hybrid Hunter is Strike King's big, fat, flat-sided shallow-to-mid crank with a molded dorsal fin and an L-shaped bill; Tackle Warehouse lists it at 3 1/2 inches, 1 oz, 3-5 ft. It is a 'hybrid' of a squarebill-style deflector and a wake-style body, and it is described in retailer listings as meant for heavy line and as coming through grass well. Use it when bass are on shallow-to-mid-depth cover and you want a bigger, louder bait than a standard 1.5 squarebill. The three items in inventory are the full-size 3.5 in version: _SKP6895 (chartreuse/black back/red gill), _SKP6897 (lilac pearl/chartreuse belly), _SKP6896 (red craw with black bars).

[**Inventory**:: 3 colorways, 3 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          medium-diver                                   │
│ Length        3.5 in                                         │
│ Weight        1 oz                                           │
│ Buoyancy      unknown                                        │
│ Seasons       ● pre-spawn ○ spawn ○ post-spawn ● summer ●    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ In my box     3 lures, 3 colorways                           │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ···██···············
            3 to 5 ft
```

### Colors I carry

```chart
type: bar
labels: ["chartreuse-bright", "shad-natural", "craw-red"]
series:
  - title: "Lures"
    data: [1, 1, 1]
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
| length_in | 3.5 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_Hybrid_Hunter_Crankbait/descpage-SKHH.html) |
| weight_oz | 1 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_Hybrid_Hunter_Crankbait/descpage-SKHH.html) |
| depth_min_ft | 3 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_Hybrid_Hunter_Crankbait/descpage-SKHH.html) |
| depth_max_ft | 5 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_Hybrid_Hunter_Crankbait/descpage-SKHH.html) |
| sound_profile | multi-rattle-high | retailer | [source](https://www.tacklewarehouse.com/Strike_King_Hybrid_Hunter_Crankbait/descpage-SKHH.html) |

## How it works

Practice-based: a wide, slow-to-medium wobble with a lot of body roll from the flat sides and the L-bill. The heavy 1 oz body is built for casting distance and driving through grass: the bill lets it deflect rather than dig. The pronounced dorsal fin is cosmetic and also adds a slight stability. It is a deflection bait: bump cover, then pause so it comes up. Where it fails: in deep water, as depth is limited to about 5 ft by the retailer spec, and on light line, where the bait will not reach the specified depth and will tire the rod. (General bass-fishing practice, not a Strike King claim.)

## Conditions and forage

Spring pre-spawn through fall in stained to clear water, 50-80F. The fat profile imitates a bluegill, big shad, or a crawfish. The three items in hand are a chartreuse/black-back (stained water, low light), a lilac-pearl shad (clear water, a Sweet Shad-style swimmer), and a red craw (spring crawfish, around rock and wood). It fails in cold water under 50F because the bait needs a faster retrieve than cold fish will chase, and on bright days in gin-clear water, where it is too loud. (General bass-fishing practice, not a Strike King claim.)

| Tactic profile | |
|---|---|
| Water clarity | clear, stained |
| Season | pre-spawn, summer, fall |
| Cover | grass-edges, laydowns, docks, riprap, rock |
| Forage | bluegill, big shad, crawfish |
| Target species | bass |
| Water temp (F) | 50 to 80 |

## Cover tactics

Fish it around grass edges, laydowns, docks, riprap, and boat-ramp rock. The L-bill lets the bait deflect out of cover and come through grass with fewer foul-ups than a standard lipped crank (per retailer descriptions, not verified on the cited page). Cast to the cover, crank down until contact, stop, then twitch. Where it fails: in dense hydrilla mats and in very thick brush; also not a good fit in open water where there is no cover to deflect off. (General bass-fishing practice, not a Strike King claim.)

## Retrieves

### Slow-roll through grass
[**Retrieve-Slow-roll-through-grass**:: Reel steadily, ripping the bait free when it touches grass, then resume.]

*When:* Grass edges, 3-5 ft

### Stop-and-go on rock
[**Retrieve-Stop-and-go-on-rock**:: Crank into contact, pause, resume at a medium pace.]

*When:* Riprap, rock points

### Fast burn
[**Retrieve-Fast-burn**:: Burn the bait just below the surface, then kill it at cover.]

*When:* Warm water, active fish

## Gear and knots

[**Line**:: 14-17 lb fluorocarbon or 30 lb braid with a fluoro leader around grass]
[**Rod**:: 7'-7'6 medium-heavy cranking rod]
[**Reel ratio**:: 6.x:1]
[**Knot**:: non-slip loop knot]

Retailer listings (not verified on the cited page) suggest heavy line. General practice: 7'-7'6 medium-heavy cranking rod, 6.x:1 reel, 14-17 lb fluorocarbon or 30 lb braid with a fluoro leader around grass; non-slip loop knot. (General bass-fishing practice, not a Strike King claim.)

## Hardware and tuning

Tackle Warehouse recommends upgrading trebles on this bait. Inventory shows a rear treble on the red-craw and others with a red or mixed front treble. Tune with line-tie bends if it runs off. The bill is an L-shape: check that it has not been bent back before blaming the bait. (General bass-fishing practice, not a Strike King claim.)

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 3 colorways, 3 lures |
| Cited depth | 3 to 5 ft |
| Depth rank in category | 14 of 22 models with a cited depth (1 = deepest) |
| Similar depth | [[13-fishing-jabber-jaw-60\|13 Fishing Jabber Jaw 60]], [[13-fishing-scamp-1-5\|13 Fishing Scamp 1.5]], [[6th-sense-crush-100x\|6th Sense Crush 100X Squarebill]], [[lucky-craft-lc-1-5-drs\|Lucky Craft LC 1.5 DRS]], [[lucky-craft-lc-1-5-squarebill\|Lucky Craft LC 1.5 Silent Squarebill]] |
| Sound | multi-rattle-high; 1 other crankbaits share it |

Built from cited specs only; see [[guide-depth-coverage|Depth coverage]] and [[guide-pick-a-bait|Pick a bait]] for the whole box.

## Regional fit: North Florida

[**Depth-Mode**:: fixed-dive (sourced max depth present)]

| Water type | Fit |
|---|---|
| tannic | good |
| stained | good |
| clear | good |

*Basis: general practice, rule-derived from this bait's traits (sound, depth, category); see [[guide-north-florida-water-types|North Florida water types]]. Adjust after you fish it.*

- shallow diver: fits grass lines and wood

## Compared with other models in this inventory

Versus the Hybrid Hunter Jr (3 in, 1/2 oz, 2-4 ft per Tackle Warehouse): the full-size is double the weight and 1 ft deeper, throws farther, and pushes more water. Choose the full-size for stained water, heavy cover, and big fish; the Jr for clear water and pressured fish. Versus a standard squarebill, the Hybrid Hunter is wider with a different bill and runs a few inches deeper.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[strike-king-hybrid-hunter-jr\|Strike King Hybrid Hunter Jr. 3]] | same type (crankbait); same subtype (medium-diver); both loud; shared cover: docks, grass-edges, laydowns, rock; shared clarity: clear, stained | 4 |
| [[6th-sense-crush-100x\|6th Sense Crush 100X Squarebill]] | same type (crankbait); depth overlap (3 to 5 ft vs 2 to 5 ft); both loud; shared cover: docks, laydowns, riprap, rock; shared forage: bluegill, crawfish; shared clarity: clear, stained | 16 |
| [[13-fishing-cliff-banger-70\|13 Fishing Cliff Banger 70]] | same type (crankbait); shared forage: bluegill, crawfish; shared season: fall, pre-spawn, summer; shared clarity: clear, stained | 15 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Bill Deflection.** The L-bill is designed to deflect off cover rather than dig in. If the lure runs erratically or fails to reach depth, check for a bent bill first. Do not assume the action is faulty; straighten the metal carefully. This deflection trait allows bumping docks and rock without snagging, provided the hardware remains true.

**Problem: Line Failure in Grass.** Casting through grass-edges or laydowns requires abrasion resistance. The heavy body drives through vegetation, but monofilament may cut. Use fluorocarbon leaders when targeting cover like docks or riprap. This prevents line failure during the slow-roll retrieve where the bait rips free from submerged obstacles.

**Problem: Tracking Issues.** If the lure pulls to one side, adjust the line-tie bend on the front treble hook. Do not blame the bill shape immediately. The wide wobble and body roll can exaggerate minor hardware misalignments. Correcting the tie point restores neutral buoyancy and ensures the flat sides generate consistent vibration in stained water.

**FAQ: Depth Limitations.** This medium-diver operates between three and five feet. It will not reach deeper structures regardless of retrieve speed. Use it for pre-spawn or summer fishing near shallow cover like grass-edges. If bass hold deeper, switch to a low-bouncer or lipless crankbait instead of forcing this lure beyond its design range.

**FAQ: Hook Upgrades.** Stock trebles may lack holding power for large bass targeting bluegill or crawfish. Upgrading to heavier gauge hooks improves hooksets, especially when bumping hard cover like rock. Ensure new hardware matches the original spacing to maintain the lure's balance and deflection characteristics during the pause-and-twitch retrieve.

**pre-spawn.** Target bass holding near grass edges or laydowns as water warms. Crank down until the bait contacts cover, then stop to let it rise. This pause triggers strikes from fish guarding bluegill or crawfish. Use a medium-heavy rod to drive through vegetation and maintain control during deflections.

**summer.** Fish docks and riprap where bass seek shade. Slow-roll through grass, ripping the lure free when it touches structure. The heavy body casts far, reaching distant cover. Retrieve steadily in clear or stained water, keeping tension to feel subtle bites from wary fish.

**fall.** Locate bass feeding on big shad near rock piles. Crank down to contact cover, then twitch the line to mimic injured prey. The wide wobble attracts attention in cooler water. Pause after each deflection to allow the bait to suspend and trigger reaction strikes.

**When not to throw it.** Avoid deep water beyond five feet, as the bill limits depth. Do not use light line; the heavy body requires strength to reach target zones and prevent rod fatigue. Skip this lure in open water without cover, where its deflection-based action offers little advantage over other presentations.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## All catalog colorways

> [!example]- 23 colorways listed by the retailer (3 marked as in my box)
> Reference thumbnails from the retailer's colorway list (private, local files; source page linked below). An 'in my box' tag means a confirmed colorway of mine has the same name.
>
> | | | | |
> |---|---|---|---|
> | ![[catalog-strike-king-hybrid-hunter-01-sweet-shad.webp\|110]]<br>Sweet Shad (mine) | ![[catalog-strike-king-hybrid-hunter-02-chili-craw.webp\|110]]<br>Chili Craw | ![[catalog-strike-king-hybrid-hunter-03-citrus-shad.webp\|110]]<br>Citrus Shad | ![[catalog-strike-king-hybrid-hunter-04-ghost-gill.webp\|110]]<br>Ghost Gill |
> | ![[catalog-strike-king-hybrid-hunter-05-gold-craw.webp\|110]]<br>Gold Craw | ![[catalog-strike-king-hybrid-hunter-06-muh-knee-shad.webp\|110]]<br>Muh Knee Shad | ![[catalog-strike-king-hybrid-hunter-07-phantom-perch.webp\|110]]<br>Phantom Perch | ![[catalog-strike-king-hybrid-hunter-08-phantom-watermelon-red-craw.webp\|110]]<br>Phantom Watermelon Red Craw |
> | ![[catalog-strike-king-hybrid-hunter-09-sexy-shad-2-0.webp\|110]]<br>Sexy Shad 2.0 | ![[catalog-strike-king-hybrid-hunter-10-tannic-gill.webp\|110]]<br>Tannic Gill | ![[catalog-strike-king-hybrid-hunter-11-ghost-herring.webp\|110]]<br>Ghost Herring | ![[catalog-strike-king-hybrid-hunter-12-blue-craw.webp\|110]]<br>Blue Craw |
> | ![[catalog-strike-king-hybrid-hunter-13-bully.webp\|110]]<br>Bully | ![[catalog-strike-king-hybrid-hunter-14-chart-black-back.webp\|110]]<br>Chart Black Back (mine) | ![[catalog-strike-king-hybrid-hunter-15-chart-perch.webp\|110]]<br>Chart Perch | ![[catalog-strike-king-hybrid-hunter-16-chrome-blue-back.webp\|110]]<br>Chrome Blue Back |
> | ![[catalog-strike-king-hybrid-hunter-17-clearwater-minnow.webp\|110]]<br>Clearwater Minnow | ![[catalog-strike-king-hybrid-hunter-18-fire-craw.webp\|110]]<br>Fire Craw | ![[catalog-strike-king-hybrid-hunter-19-gold-black.webp\|110]]<br>Gold Black | ![[catalog-strike-king-hybrid-hunter-20-green-gizzard-shad.webp\|110]]<br>Green Gizzard Shad |
> | ![[catalog-strike-king-hybrid-hunter-21-oyster.webp\|110]]<br>Oyster | ![[catalog-strike-king-hybrid-hunter-22-smooth.webp\|110]]<br>Smooth | ![[catalog-strike-king-hybrid-hunter-23-delta-red.webp\|110]]<br>Delta Red (mine) |  |

### Best fits by water type (name-based, general practice)

| Water | Colorways (strongest first) |
|---|---|
| tannic | Chart Black Back (mine), Delta Red (mine), Blue Craw, Chart Perch, Chili Craw, Citrus Shad |
| stained | Chart Black Back (mine), Delta Red (mine), Blue Craw, Chart Perch, Chili Craw, Citrus Shad |
| clear | Sweet Shad (mine), Chrome Blue Back, Clearwater Minnow, Ghost Gill, Ghost Herring, Green Gizzard Shad |

*Family is inferred from each colorway name by keyword rules, then rated for each water type with the same rule table used for my own lures (see [[guide-north-florida-water-types|North Florida water types]]). It is not a popularity ranking: no sales or catch data is used. Source: [retailer page](https://www.tacklewarehouse.com/Strike_King_Hybrid_Hunter_Crankbait/descpage-SKHH.html).*

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[strike-king-hybrid-hunter-chartreuse-black-back-red-gill\|Chart Black Back]] | 1 | high |
| [[strike-king-hybrid-hunter-red-craw-black-bars\|Delta Red]] | 1 | medium |
| [[strike-king-hybrid-hunter-lilac-pearl-chartreuse-belly\|Sweet Shad]] | 1 | high |

> [!methodology-and-sources]- Sources
> - https://www.tacklewarehouse.com/Strike_King_Hybrid_Hunter_Crankbait/descpage-SKHH.html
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

1. **[[strike-king-hybrid-hunter-jr|Strike King Hybrid Hunter Jr. 3]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

2. **[[moc-brand-strike-king|Strike King brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

3. **[[moc-category-crankbait|Crankbaits]]**
   - *Connection*: How this bait fits next to other crankbaits.

4. **[[moc-color-chartreuse-bright|Chartreuse / Bright]]**
   - *Connection*: Dominant color family among these colorways.

