---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/crankbait/squarebill
- fishing/brand/6th-sense
aliases:
- 6th Sense Crush 100X Squarebill
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-crankbait]]'
link-related:
- '[[moc-brand-6th-sense]]'
- '[[6th-sense-curve-55]]'
- '[[6th-sense-cloud-9-c10]]'
model_slug: 6th-sense-crush-100x
brand: 6th Sense
model: Crush 100X Squarebill
size_label: 100X
category: crankbait
subcategory: squarebill
colorways_in_inventory: 16
total_quantity: 16
length_in: 2.68
weight_oz: 0.625
depth_min_ft: 2
depth_max_ft: 5
buoyancy: floating
sound_profile: faint-rattle
seasons:
- pre-spawn
- spawn
- post-spawn
- fall
- winter
clarities:
- clear
- stained
cover:
- wood
- laydowns
- stumps
- rock
- riprap
- docks
depth_mode: fixed-dive
regional_fit_tannic: strong
regional_fit_stained: good
regional_fit_clear: good
---
# 6th Sense Crush 100X Squarebill

> [!abstract] Overview
> The Crush 100X is the largest 6th Sense squarebill: 68mm, 5/8 oz, rated 2-5 ft, with #2 trebles and a faint rattle (the 100S is the silent version). The inventory holds sixteen colorways, mostly shad patterns with holographic scales plus bluegill, perch and craw finishes. It is the bait for shallow wood, rock and riprap in spring and fall when bass are a long cast from the bank. The color names are unconfirmed, and several crops show owner hook mods (red front trebles, fiber or thread on the rear treble).

[**Inventory**:: 16 colorways, 16 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          squarebill                                     │
│ Length        2.68 in                                        │
│ Weight        0.625 oz                                       │
│ Buoyancy      floating                                       │
│ Seasons       ● pre-spawn ● spawn ● post-spawn ○ summer ●    │
│               fall ● winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ In my box     16 lures, 16 colorways                         │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ··███···············
            2 to 5 ft
```

### Colors I carry

```chart
type: bar
labels: ["shad-natural", "perch-firetiger", "chrome-flash", "bluegill-green", "chartreuse-bright", "craw-red"]
series:
  - title: "Lures"
    data: [5, 4, 3, 2, 1, 1]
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
| length_in | 2.68 | manufacturer | [source](https://6thsensefishing.com/products/crush-series) |
| weight_oz | 0.625 | manufacturer | [source](https://6thsensefishing.com/products/crush-series) |
| depth_min_ft | 2 | manufacturer | [source](https://6thsensefishing.com/products/crush-series) |
| depth_max_ft | 5 | manufacturer | [source](https://6thsensefishing.com/products/crush-series) |
| hook_size | #2 | manufacturer | [source](https://6thsensefishing.com/products/crush-series) |
| sound_profile | faint-rattle | manufacturer | [source](https://6thsensefishing.com/products/crush-series) |
| buoyancy | floating | retailer | [source](https://www.tacklewarehouse.com/6th_Sense_Crush_Squarebill_100X_Crankbait/descpage-6SC100X.html) |

## How it works

A squarebill's job is contact. The Crush's boxy lip deflects off wood and rock, and the buoyant body rises and backs away after a collision, which lets you fish stumps and laydowns without constant snags. The action is a hard, erratic wobble with a side-to-side roll; on contact it stalls, kicks, then recovers. The faint rattle adds a light knock that carries in stained water without spooking fish in clear water. At 5/8 oz it casts well on a baitcaster but wind can push it on long casts.

## Conditions and forage

Prime time is pre-spawn through post-spawn as bass cruise shallow banks at 50-70F, and again in fall when shad and crawfish move shallow. It can also work on warm winter days at the back of creeks. Stained water favors chartreuse, orange-belly and craw patterns; clear water favors translucent shad and ghost finishes. Forage matches are shad (holographic scales), bluegill (olive or green with orange belly) and crawfish (red or orange). It fails in deep water (it only reaches 5 ft), in heavy grass where the lip fouls, and in very cold water when bass will not chase. (Conditions guidance is general practice, not sourced to 6th Sense.)

| Tactic profile | |
|---|---|
| Water clarity | clear, stained |
| Season | pre-spawn, spawn, post-spawn, fall, winter |
| Cover | wood, laydowns, stumps, rock, riprap, docks |
| Forage | shad, bluegill, crawfish |
| Target species | bass |
| Water temp (F) | 50 to 70 |

## Cover tactics

Cast past the target and crank the bait down until it bumps a rock, stump or dock piling; the contact is the whole point. Work laydowns with parallel casts along the limbs so the bait ticks every branch, skip it under docks, and cast along riprap keeping the rod tip low so the bait stays on the deflection angle. Pause after contact so the buoyant body rises in front of the fish. In grass, use it only where grass is short or sparse, since the lip will collect weeds.

## Retrieves

### Crank and bump
[**Retrieve-Crank-and-bump**:: Medium-fast retrieve ticking the cover on every cast. Let the bait run into limbs; do not steer around them.]

*When:* Active fish, wood or rock banks

### Stall and float
[**Retrieve-Stall-and-float**:: Crank until contact, stop dead for 1-2 seconds so it floats up, then resume slowly. Bites usually come on the pause or the first turn.]

*When:* Cold water or pressured fish

### Burn it
[**Retrieve-Burn-it**:: Reel as fast as the reel allows in the top foot of water, imitating a fleeing baitfish.]

*When:* Summer or fall shallow shad schools

## Gear and knots

[**Line**:: 12-15 lb fluorocarbon or 12 lb mono]
[**Rod**:: 6'8" to 7'2" medium-heavy glass or composite crank rod]
[**Reel ratio**:: 6.x:1 to 7.x:1 baitcaster]
[**Knot**:: Rapala loop or small round snap; avoid a tight cinch knot]

General practice, not manufacturer guidance: a 6'8" to 7'2" medium-heavy glass or composite crank rod, a 6.x:1 to 7.x:1 baitcaster for speed, and 12-15 lb fluorocarbon or 12 lb mono for friendlier floating action. A Rapala loop or small round snap lets the bait swing; avoid a tight cinch knot, which dampens the wobble.

## Hardware and tuning

Manufacturer spec: #2 trebles and a faint rattle chamber (do not expect a loud knock). Check that the bait tracks straight and bend the line tie slightly if it veers. Squarebills pound their hooks on every cast, so keep points sharp after rock contact. The red front trebles and rear-hook fiber seen on several inventory crops are owner modifications used for flash and a trigger; they are optional.

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 16 colorways, 16 lures |
| Cited depth | 2 to 5 ft |
| Depth rank in category | 14 of 22 models with a cited depth (1 = deepest) |
| Similar depth | [[13-fishing-jabber-jaw-60\|13 Fishing Jabber Jaw 60]], [[13-fishing-scamp-1-5\|13 Fishing Scamp 1.5]], [[lucky-craft-lc-1-5-drs\|Lucky Craft LC 1.5 DRS]], [[lucky-craft-lc-1-5-squarebill\|Lucky Craft LC 1.5 Silent Squarebill]], [[rapala-bx-brat-06\|Rapala BX Brat 06]] |
| Buoyancy | floating; 8 other crankbaits share it |
| Sound | faint-rattle; 0 other crankbaits share it |

Built from cited specs only; see [[guide-depth-coverage|Depth coverage]] and [[guide-pick-a-bait|Pick a bait]] for the whole box.

## Regional fit: North Florida

[**Depth-Mode**:: fixed-dive (sourced max depth present)]

| Water type | Fit |
|---|---|
| tannic | strong |
| stained | good |
| clear | good |

*Basis: general practice, rule-derived from this bait's traits (sound, depth, category); see [[guide-north-florida-water-types|North Florida water types]]. Adjust after you fish it.*

- rattle/sound helps in low visibility
- shallow diver: fits grass lines and wood

## Compared with other models in this inventory

The Crush 50X/50S (60mm, 3/8 oz, 2-5 ft, #4) and 25X (50mm, 1/4 oz, 2-4 ft) are the smaller versions; the 100X is the power size. Versus the Curve 55 (5-9 ft, round bill) it is shallower and more cover-oriented, and versus the Cloud 9 divers it is a cover bait rather than a structure bait.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[rapala-bx-brat-06\|Rapala BX Brat 06]] | same type (crankbait); same subtype (squarebill); depth overlap (2 to 5 ft vs 0 to 6 ft); both floating; shared cover: docks, laydowns, riprap, rock; shared forage: bluegill, crawfish, shad; shared season: fall, post-spawn, pre-spawn, spawn; shared clarity: clear, stained | 2 |
| [[13-fishing-scamp-60\|13 Fishing Scamp 60]] | same type (crankbait); same subtype (squarebill); shared cover: docks, laydowns, riprap, stumps; shared forage: bluegill, crawfish, shad; shared season: fall, post-spawn, pre-spawn, spawn; shared clarity: clear, stained | 7 |
| [[13-fishing-jabber-jaw-60\|13 Fishing Jabber Jaw 60]] | same type (crankbait); same subtype (squarebill); both floating; shared cover: docks, laydowns, riprap, stumps; shared forage: bluegill, crawfish, shad; shared season: fall, post-spawn, pre-spawn, spawn; shared clarity: clear, stained | 15 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Hook dullness.** Squarebills pound their hooks on wood and rock with every cast. This constant impact dulls the points quickly, reducing hook-up rates. Inspect the trebles frequently after fishing heavy cover like stumps or riprap. Replace or sharpen them immediately if they feel rounded to ensure solid penetration when bass strike.

**Problem: Tracking drift.** If the lure veers left or right instead of running straight, bend the line tie slightly at the eyelet. Adjust in small increments until it tracks true. A drifting squarebill wastes energy and misses cover edges. Proper tuning ensures the boxy lip deflects correctly off structure without pulling the rod tip.

**Problem: Wind drift.** At five-eighths of an ounce, this bait is light enough for good casting but susceptible to wind push on long casts. Use a medium-heavy glass or composite rod with moderate action to absorb the load. Keep retrieves tight and direct to maintain control over the lure's path through the water column.

**FAQ: Best line type?** Use twelve to fifteen pound fluorocarbon or twelve pound monofilament. Fluorocarbon offers better abrasion resistance against rock and wood, while mono provides more stretch to absorb sudden impacts from hard structures. Avoid braided line directly tied to the lure; use a Rapala loop knot or small round snap instead.

**FAQ: How to fish cover?** Crank at a medium-fast pace, ticking wood or rock on every cast. When the lure hits structure, it will stall and float upward due to its buoyant body. Let it rise and back away from the obstacle before resuming the retrieve. This technique minimizes snags while keeping the bait in the strike zone.

**pre-spawn.** Target bass holding near wood or rock as water warms. Crank the lure medium-fast to tick cover, then stall it after contact with structure. The buoyant body rises away from snags, allowing repeated presentations on stumps and laydowns without losing bait.

**spawn.** Fish docks and riprap where bass guard nests. Use a medium-fast retrieve to keep the squarebill shallow and erratic near cover edges. Stall the lure after it hits structure to let it float back, triggering reaction strikes from aggressive fish.

**post-spawn.** Bass move to forage on shad and crawfish near laydowns. Maintain a steady medium-fast crank speed while ticking over wood and rock. Pause the retrieve after contact with cover to let the bait rise and wobble, imitating injured prey.

**fall.** As water cools, target bass feeding on bluegill near stumps. Crank steadily through stained or clear water, using the faint rattle to locate fish. Stall the lure after hitting cover to let it float back into strike zones.

**winter.** In colder water, slow down slightly but maintain contact with structure. The squarebill deflects off rock and wood, reducing snags. Stall after each cast to let the buoyant body rise, presenting a vulnerable profile to lethargic bass.

**When not to throw it.** *(general practice)* Avoid this lure in heavy weeds or thick vegetation where the squarebill lip cannot deflect effectively. It is also less effective in deep, open water beyond its maximum depth rating, as it lacks the diving capability to reach bottom quickly.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## All catalog colorways

> [!example]- 6 colorways listed by the retailer (0 marked as in my box)
> Reference thumbnails from the retailer's colorway list (private, local files; source page linked below). An 'in my box' tag means a confirmed colorway of mine has the same name.
>
> | | | | |
> |---|---|---|---|
> | ![[catalog-6th-sense-crush-100x-01-25x-silent.webp\|110]]<br>25X (Silent) | ![[catalog-6th-sense-crush-100x-02-50s-silent.webp\|110]]<br>50S (Silent) | ![[catalog-6th-sense-crush-100x-03-50x-faint-rattle.webp\|110]]<br>50X (Faint Rattle) | ![[catalog-6th-sense-crush-100x-04-50xr-extra-rattle.webp\|110]]<br>50XR (Extra Rattle) |
> | ![[catalog-6th-sense-crush-100x-05-100s-silent.webp\|110]]<br>100S (Silent) | ![[catalog-6th-sense-crush-100x-06-100x-faint-rattle.webp\|110]]<br>100X (Faint Rattle) |  |  |

### Best fits by water type (name-based, general practice)

| Water | Colorways (strongest first) |
|---|---|
| tannic | - |
| stained | - |
| clear | - |

*Family is inferred from each colorway name by keyword rules, then rated for each water type with the same rule table used for my own lures (see [[guide-north-florida-water-types|North Florida water types]]). It is not a popularity ranking: no sales or catch data is used. Source: [retailer page](https://6thsensefishing.com/products/crush-series).*

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[6th-sense-crush-100x-black-back-perch-orange-belly\|black back perch orange belly]] | 1 | medium |
| [[6th-sense-crush-100x-black-chrome-holo-shad\|black chrome holo shad]] | 1 | medium |
| [[6th-sense-crush-100x-black-holo-shad-red-treble\|black holo shad red treble]] | 1 | medium |
| [[6th-sense-crush-100x-blue-back-holo-white-yellow-throat\|blue back holo white yellow throat]] | 1 | medium |
| [[6th-sense-crush-100x-blue-back-pearl-orange-gill\|blue back pearl orange gill]] | 1 | medium |
| [[6th-sense-crush-100x-blue-bluegill-orange-belly\|blue bluegill orange belly]] | 1 | medium |
| [[6th-sense-crush-100x-black-back-chartreuse\|Chartreuse Black-Back]] | 1 | high |
| [[6th-sense-crush-100x-chartreuse-red-craw-ribs\|chartreuse red craw ribs]] | 1 | medium |
| [[6th-sense-crush-100x-gray-barred-orange-belly-red-treble\|gray barred orange belly red treble]] | 1 | medium |
| [[6th-sense-crush-100x-green-perch-bars-red-treble\|green perch bars red treble]] | 1 | medium |
| [[6th-sense-crush-100x-navy-back-yellow-dot-shad\|navy back yellow dot shad]] | 1 | medium |
| [[6th-sense-crush-100x-olive-black-back-holo-shad-chartreuse\|olive black back holo shad chartreuse]] | 1 | medium |
| [[6th-sense-crush-100x-olive-gold-bluegill\|olive gold bluegill]] | 1 | medium |
| [[6th-sense-crush-100x-olive-green-perch\|olive green perch]] | 1 | medium |
| [[6th-sense-crush-100x-black-holo-pearl-chartreuse-belly\|Shad-Treuse Scales]] | 1 | high |
| [[6th-sense-crush-100x-teal-back-pearl-olive-holo\|teal back pearl olive holo]] | 1 | medium |

> [!methodology-and-sources]- Sources
> - https://6thsensefishing.com/products/crush-series
> - https://www.tacklewarehouse.com/6th_Sense_Crush_Squarebill_100X_Crankbait/descpage-6SC100X.html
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

1. **[[6th-sense-curve-55|6th Sense Curve 55]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

2. **[[6th-sense-cloud-9-c10|6th Sense Cloud 9 C10]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

3. **[[moc-brand-6th-sense|6th Sense brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

4. **[[moc-category-crankbait|Crankbaits]]**
   - *Connection*: How this bait fits next to other crankbaits.

