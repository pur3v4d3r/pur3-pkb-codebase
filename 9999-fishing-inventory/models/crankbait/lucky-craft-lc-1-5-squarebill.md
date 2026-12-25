---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/crankbait/squarebill
- fishing/brand/lucky-craft
aliases:
- Lucky Craft LC 1.5 Silent Squarebill
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-crankbait]]'
link-related:
- '[[moc-brand-lucky-craft]]'
- '[[lucky-craft-lc-1-5-drs]]'
model_slug: lucky-craft-lc-1-5-squarebill
brand: Lucky Craft
model: LC 1.5 Silent Squarebill
size_label: '1.5'
category: crankbait
subcategory: squarebill
colorways_in_inventory: 9
total_quantity: 10
length_in: 2.4
weight_oz: 0.5
depth_min_ft: 3
depth_max_ft: 4
buoyancy: floating
sound_profile: silent
seasons:
- pre-spawn
- post-spawn
- fall
clarities:
- clear
- stained
cover:
- wood
- laydowns
- stumps
- riprap
- chunk-rock
depth_mode: fixed-dive
regional_fit_tannic: situational
regional_fit_stained: good
regional_fit_clear: good
---
# Lucky Craft LC 1.5 Silent Squarebill

> [!abstract] Overview
> Lucky Craft's LC 1.5 is the small, floating, 3-4 ft squarebill; the retailer listing gives 2-2/5 in and 1/2 oz and sells it as the Silent version. Nine items in the inventory were filed under this slug, but NONE of the crops carries a legible model stamp (the one stamped bait, 'LC 1.5DRS', is split into the DRS record). Identity as plain LC 1.5 versus MR/SR/DR variants is therefore unconfirmed and rests on body shape and the short clear bill. Treat the specs as the standard LC 1.5 and flag the variant for human review.

[**Inventory**:: 9 colorways, 10 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          squarebill                                     │
│ Length        2.4 in                                         │
│ Weight        0.5 oz                                         │
│ Buoyancy      floating                                       │
│ Seasons       ● pre-spawn ○ spawn ● post-spawn ○ summer ●    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ In my box     10 lures, 9 colorways                          │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ···█················
            3 to 4 ft
```

### Colors I carry

```chart
type: bar
labels: ["chrome-flash", "bluegill-green", "chartreuse-bright", "custom-specialty", "translucent-ghost", "black-blue"]
series:
  - title: "Lures"
    data: [3, 2, 2, 1, 1, 1]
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
| length_in | 2.4 | retailer | [source](https://www.tacklewarehouse.com/Lucky_Craft_LC_Silent_Squarebill_15__25_/descpage-LC15.html) |
| weight_oz | 0.5 | retailer | [source](https://www.tacklewarehouse.com/Lucky_Craft_LC_Silent_Squarebill_15__25_/descpage-LC15.html) |
| depth_min_ft | 3 | retailer | [source](https://www.tacklewarehouse.com/Lucky_Craft_LC_Silent_Squarebill_15__25_/descpage-LC15.html) |
| depth_max_ft | 4 | retailer | [source](https://www.tacklewarehouse.com/Lucky_Craft_LC_Silent_Squarebill_15__25_/descpage-LC15.html) |
| buoyancy | floating | retailer | [source](https://www.tacklewarehouse.com/Lucky_Craft_LC_Silent_Squarebill_15__25_/descpage-LC15.html) |
| sound_profile | silent | retailer | [source](https://www.tacklewarehouse.com/Lucky_Craft_LC_Silent_Squarebill_15__25_/descpage-LC15.html) |

## How it works

Short, stubby body with a clear square bill gives a tight, fast-ticking wobble that stays in the strike zone at slow speeds and kicks hard when it contacts cover. The shallow bill and floating buoyancy mean it backs out of snags the moment you stop reeling, which is why it earns its keep around wood. Being the 'silent' build, it pushes water without a rattle, so the fish feel only the hull; that is general practice for silent crankbaits and matters on pressured water.

## Conditions and forage

Reach for it when bass are on shad or bluegill in water from the high 50s to the low 70s and the fish are pressured or a bit tentative: pre-spawn staging banks, post-spawn shad flats, and fall creek arms. Natural shad and bluegill patterns do the most work in clear water; chartreuse-back or craw colors come out in stain. Sources checked list over twenty colors on the retailer page, so the inventory spans a wide range of forage matches.

| Tactic profile | |
|---|---|
| Water clarity | clear, stained |
| Season | pre-spawn, post-spawn, fall |
| Cover | wood, laydowns, stumps, riprap, chunk-rock |

## Cover tactics

Throw it at the edge of cover rather than over it: laydown trunks, dock pilings, riprap and chunk rock in 3-4 ft. Cast past the target, get the bill down in two cranks, and make contact. The pause after contact is the bite. Where it fails: grass thicker than a few inches, and anything deeper than about 4 ft, where a deeper-diving crank or a lipless is the right call.

## Retrieves

### Steady crank
[**Retrieve-Steady-crank**:: Medium-speed retrieve holding bill just touching bottom or cover; keep rod tip low.]

*When:* Active fish, open flats or riprap

### Stop-and-go deflection
[**Retrieve-Stop-and-go-deflection**:: Crank into the object, stop for a beat so it floats up, then resume; most strikes come on the restart.]

*When:* Wood, docks, rock

### Burn and bump
[**Retrieve-Burn-and-bump**:: Fast reel with rod tip high to keep it just under the surface and bump riprap.]

*When:* Warm water, post-spawn aggression

## Gear and knots

[**Line**:: 12-15 lb fluorocarbon or 10-12 lb mono (general practice)]
[**Rod**:: 6'6-7' medium-power crankbait rod, fiberglass or composite (general practice)]
[**Reel ratio**:: 6.x:1 (general practice)]

General practice: 12-15 lb fluorocarbon on a 6'6-7' medium crankbait rod with a moderate tip; a loop knot such as a Rapala/non-slip loop lets the small body roll freely. Hook-size spec was not cited from a manufacturer or retailer so none is recorded; verify stock trebles before use.

## Hardware and tuning

Stock bait ships with a split-ring attached clear bill. If it runs off line, bend the line tie with pliers a hair in the opposite direction; tune with the bait in the water at boat speed. Sharpen or upgrade trebles after snag contact; the retailer sells an upgrade treble option.

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 9 colorways, 10 lures |
| Cited depth | 3 to 4 ft |
| Depth rank in category | 17 of 22 models with a cited depth (1 = deepest) |
| Similar depth | [[13-fishing-jabber-jaw-60\|13 Fishing Jabber Jaw 60]], [[13-fishing-scamp-1-5\|13 Fishing Scamp 1.5]], [[6th-sense-crush-100x\|6th Sense Crush 100X Squarebill]], [[lucky-craft-lc-1-5-drs\|Lucky Craft LC 1.5 DRS]], [[rapala-bx-brat-06\|Rapala BX Brat 06]] |
| Buoyancy | floating; 8 other crankbaits share it |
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

Versus the DRS (single deep rattle) the plain LC 1.5 is the quiet option. Versus the larger LC 2.5 and the bigger inventory squarebills (e.g. 1.5 class models from other brands) it is a finesse-size option: smaller profile, shallower reach, better in clear or pressured water.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[lucky-craft-lc-1-5-drs\|Lucky Craft LC 1.5 DRS]] | same type (crankbait); same subtype (squarebill); depth overlap (3 to 4 ft vs 3 to 4 ft); both floating; shared cover: chunk-rock, riprap, wood; shared season: post-spawn, pre-spawn; shared clarity: clear, stained | 1 |
| [[13-fishing-scamp-60\|13 Fishing Scamp 60]] | same type (crankbait); same subtype (squarebill); shared cover: chunk-rock, laydowns, riprap, stumps; shared season: fall, post-spawn, pre-spawn; shared clarity: clear, stained | 7 |
| [[strike-king-kvd-1-0-squarebill\|Strike King KVD 1.0 HC Squarebill (Silent)]] | same type (crankbait); same subtype (squarebill); depth overlap (3 to 4 ft vs 2 to 4 ft); both quiet; shared cover: riprap, stumps, wood; shared season: fall, post-spawn; shared clarity: clear, stained | 11 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Running off line.** If the lure veers left or right, adjust the line tie. Use pliers to bend it slightly in the opposite direction of the drift. Always tune while the bait is submerged and moving at your typical boat speed to ensure accuracy.

**Problem: Snagged hooks.** Contact with wood or rock dulls treble hooks. Sharpen them immediately after a snag to maintain hook-up ratios. Consider upgrading to stronger trebles if you frequently fish heavy cover like laydowns or chunk-rock, as stock hardware may bend under pressure.

**Problem: Lost in debris.** This floating squarebill backs out of snags when you stop reeling. If it gets hung up, pause your retrieve rather than jerking hard. The shallow bill design helps it escape wood and stumps quickly, preserving the lure for future casts.

**FAQ: Best line type?** *(general practice)* Use twelve to fifteen pound fluorocarbon or ten to twelve pound monofilament. Fluorocarbon offers better abrasion resistance around rock and wood, while mono provides more stretch for shock absorption when bass strike hard near cover.

**FAQ: When to use it?** Deploy this silent crankbait during pre-spawn, post-spawn, and fall seasons. It works well in clear or stained water around wood, stumps, and riprap. The lack of rattle makes it effective when fish are pressured and wary of noisy lures.

**pre-spawn.** Target bass holding near wood, laydowns, or chunk-rock as they move shallow. The tight wobble and silent profile work well in clear or stained water. Use a steady retrieve with deflection pauses to mimic prey navigating cover. The floating action helps it back out of snags instantly.

**post-spawn.** Fish riprap and stumps where bass feed after spawning. The shallow running depth keeps the bait in the strike zone without diving too deep. Maintain a steady retrieve, pausing when it deflects off structure to trigger reaction strikes from wary fish.

**fall.** As water cools, bass often hold near cover like wood and stumps. The silent build reduces spooking pressured fish in clear or stained conditions. Retrieve steadily through chunk-rock areas, using pauses to let the bait settle slightly before moving again.

**When not to throw it.** *(general practice)* Avoid this lure in deep water beyond its maximum depth range or when targeting fish that require loud rattling sounds. It is less effective in open water without cover, as bass rely on structure for ambush points. Do not use if you need a diving crankbait.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## All catalog colorways

> [!example]- 22 colorways listed by the retailer (1 marked as in my box)
> Reference thumbnails from the retailer's colorway list (private, local files; source page linked below). An 'in my box' tag means a confirmed colorway of mine has the same name.
>
> | | | | |
> |---|---|---|---|
> | ![[catalog-lucky-craft-lc-1-5-squarebill-01-american-shad.webp\|110]]<br>American Shad (mine) | ![[catalog-lucky-craft-lc-1-5-squarebill-02-be-gill.webp\|110]]<br>BE Gill | ![[catalog-lucky-craft-lc-1-5-squarebill-03-blue-bream.webp\|110]]<br>Blue Bream | ![[catalog-lucky-craft-lc-1-5-squarebill-04-cf-flake-flake-be-gill.webp\|110]]<br>CF Flake Flake BE Gill |
> | ![[catalog-lucky-craft-lc-1-5-squarebill-05-cf-flake-flake-chartreuse-shad.webp\|110]]<br>CF Flake Flake Chartreuse Shad | ![[catalog-lucky-craft-lc-1-5-squarebill-06-chartreuse-shad.webp\|110]]<br>Chartreuse Shad | ![[catalog-lucky-craft-lc-1-5-squarebill-07-copper-green-shad.webp\|110]]<br>Copper Green Shad | ![[catalog-lucky-craft-lc-1-5-squarebill-08-cowboy-gill.webp\|110]]<br>Cowboy Gill |
> | ![[catalog-lucky-craft-lc-1-5-squarebill-09-cowgirl-gill.webp\|110]]<br>Cowgirl Gill | ![[catalog-lucky-craft-lc-1-5-squarebill-10-ghost-minnow.webp\|110]]<br>Ghost Minnow | ![[catalog-lucky-craft-lc-1-5-squarebill-11-gold-pumpkin-seed.webp\|110]]<br>Gold Pumpkin Seed | ![[catalog-lucky-craft-lc-1-5-squarebill-12-gold-threadfin-shad.webp\|110]]<br>Gold Threadfin Shad |
> | ![[catalog-lucky-craft-lc-1-5-squarebill-13-gorgeous-purple-chart-gill.webp\|110]]<br>Gorgeous Purple Chart Gill | ![[catalog-lucky-craft-lc-1-5-squarebill-14-gun-metal-shad.webp\|110]]<br>Gun Metal Shad | ![[catalog-lucky-craft-lc-1-5-squarebill-15-live-brown-craw.webp\|110]]<br>Live Brown Craw | ![[catalog-lucky-craft-lc-1-5-squarebill-16-magma-heat-up-gill.webp\|110]]<br>Magma Heat Up Gill |
> | ![[catalog-lucky-craft-lc-1-5-squarebill-17-magma-peacock.webp\|110]]<br>Magma Peacock | ![[catalog-lucky-craft-lc-1-5-squarebill-18-ms-impulse-shad.webp\|110]]<br>MS Impulse Shad | ![[catalog-lucky-craft-lc-1-5-squarebill-19-pink-dragon-gill.webp\|110]]<br>Pink Dragon Gill | ![[catalog-lucky-craft-lc-1-5-squarebill-20-sexy-chartreuse-shad.webp\|110]]<br>Sexy Chartreuse Shad |
> | ![[catalog-lucky-craft-lc-1-5-squarebill-21-to-craw.webp\|110]]<br>TO Craw | ![[catalog-lucky-craft-lc-1-5-squarebill-22-to-green-craw.webp\|110]]<br>TO Green Craw |  |  |

### Best fits by water type (name-based, general practice)

| Water | Colorways (strongest first) |
|---|---|
| tannic | CF Flake Flake Chartreuse Shad, Chartreuse Shad, Copper Green Shad, Gold Pumpkin Seed, Gorgeous Purple Chart Gill, Live Brown Craw |
| stained | CF Flake Flake Chartreuse Shad, Chartreuse Shad, Copper Green Shad, Gold Pumpkin Seed, Gorgeous Purple Chart Gill, Live Brown Craw |
| clear | American Shad (mine), Blue Bream, Ghost Minnow, Gold Threadfin Shad, Gun Metal Shad, MS Impulse Shad |

*Family is inferred from each colorway name by keyword rules, then rated for each water type with the same rule table used for my own lures (see [[guide-north-florida-water-types|North Florida water types]]). It is not a popularity ranking: no sales or catch data is used. Source: [retailer page](https://www.tacklewarehouse.com/Lucky_Craft_LC_Silent_Squarebill_15__25_/descpage-LC15.html).*

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[lucky-craft-lc-1-5-squarebill-dark-back-holo-scale-flash\|American Shad]] | 1 | low |
| [[lucky-craft-lc-1-5-squarebill-black-crackle-chartreuse-belly\|black crackle chartreuse belly]] | 1 | low |
| [[lucky-craft-lc-1-5-squarebill-blue-back-olive-gold-sides\|blue back olive gold sides]] | 1 | low |
| [[lucky-craft-lc-1-5-squarebill-chartreuse-black-back-no-spot\|chartreuse black back no spot]] | 1 | low |
| [[lucky-craft-lc-1-5-squarebill-chartreuse-black-back-spot\|chartreuse black back spot]] | 1 | low |
| [[lucky-craft-lc-1-5-squarebill-chrome-black-back-red-gill\|chrome black back red gill]] | 2 | low |
| [[lucky-craft-lc-1-5-squarebill-clear-ghost-shad\|clear ghost shad]] | 1 | low |
| [[lucky-craft-lc-1-5-squarebill-olive-blue-back-bluegill\|olive blue back bluegill]] | 1 | low |
| [[lucky-craft-lc-1-5-squarebill-pearl-white-gold-head-hologram\|pearl white gold head hologram]] | 1 | low |

> [!methodology-and-sources]- Sources
> - https://www.tacklewarehouse.com/Lucky_Craft_LC_Silent_Squarebill_15__25_/descpage-LC15.html
> - Color chart: https://www.tacklewarehouse.com/Lucky_Craft_LC_Silent_Squarebill_15__25_/descpage-LC15.html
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

1. **[[lucky-craft-lc-1-5-drs|Lucky Craft LC 1.5 DRS]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

2. **[[moc-brand-lucky-craft|Lucky Craft brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

3. **[[moc-category-crankbait|Crankbaits]]**
   - *Connection*: How this bait fits next to other crankbaits.

4. **[[moc-color-bluegill-green|Bluegill / Green]]**
   - *Connection*: Dominant color family among these colorways.

