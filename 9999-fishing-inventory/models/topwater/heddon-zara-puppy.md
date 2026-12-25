---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/topwater/walking-bait
- fishing/brand/heddon
aliases:
- Heddon Zara Puppy 3
- Heddon Zara Puppy
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-topwater]]'
link-related:
- '[[moc-brand-heddon]]'
- '[[heddon-zara-spook]]'
- '[[heddon-chug-n-spook]]'
model_slug: heddon-zara-puppy
brand: Heddon
model: Zara Puppy
size_label: '3'
category: topwater
subcategory: walking-bait
colorways_in_inventory: 2
total_quantity: 2
length_in: 3
weight_oz: 0.25
seasons:
- post-spawn
clarities:
- clear
cover:
- points
- submerged-grass
- flats
- docks
depth_mode: surface
regional_fit_tannic: strong
regional_fit_stained: good
regional_fit_clear: good
---
# Heddon Zara Puppy 3

> [!abstract] Overview
> The Zara Puppy is the 3 in, 1/4 oz scale-down of the Zara Spook, with two treble hooks (Tackle Warehouse lists it at 3 in, 1/4 oz, topwater, two trebles). It is made for the day the full-size Spook gets refused: clear water, pressured fish, spinning tackle, smallmouth and spotted bass, and small baitfish. The four items in this inventory carry a body stamp 'HEDDON / ZARA PUPPY' or 'Zara Puppy' script, and visibly smaller hooks and bodies in proportion than the Spook crops, which is why they are grouped under the Puppy rather than the Spook.

[**Inventory**:: 2 colorways, 2 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          walking-bait                                   │
│ Length        3 in                                           │
│ Weight        0.25 oz                                        │
│ Buoyancy      unknown                                        │
│ Seasons       ○ pre-spawn ○ spawn ● post-spawn ○ summer ○    │
│               fall ○ winter                                  │
│ Water         ○ tannic ○ stained ○ muddy ● clear             │
│ In my box     2 lures, 2 colorways                           │
└──────────────────────────────────────────────────────────────┘
```

### Colors I carry

```chart
type: bar
labels: ["black-blue", "shad-natural"]
series:
  - title: "Lures"
    data: [1, 1]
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
| length_in | 3 | retailer | [source](https://www.tacklewarehouse.com/Heddon_Zara_Puppy_Walking_Bait/descpage-HZP3.html) |
| weight_oz | 0.25 | retailer | [source](https://www.tacklewarehouse.com/Heddon_Zara_Puppy_Walking_Bait/descpage-HZP3.html) |
| hook_count | 2 | retailer | [source](https://www.tacklewarehouse.com/Heddon_Zara_Puppy_Walking_Bait/descpage-HZP3.html) |

## How it works

The Puppy has the same lip-free, tail-weighted, pencil shape as the Spook, scaled down. The line tie sits at the nose; when you twitch and give slack, the nose pivots and the tail slides the opposite way, so the bait zig-zags across the surface. At 1/4 oz it is lighter and quicker than the Spook: the swings are shorter (about 8-12 in), the cadence is faster, and the bait is easier to stop and restart. Light weight means shorter casts into wind, and a loop knot or small snap makes a noticeable difference in how wide it walks.

## Conditions and forage

The Puppy shines when bass are keyed on small forage: juvenile shad, minnows, and small bluegill. It is a first choice on bright, flat-calm mornings in clear lakes, on river smallmouth, on shallow spawning flats after the spawn, and anywhere that fish have been seeing 5 in topwaters all season. Water temperature in the 60s-80s F is best. In rough water or a heavy chop its light weight and low profile can be hard for fish to see or for you to feel, so go to the bigger Spook. General practice: use natural patterns (baby bass, black shiner, shad prints) in clear water and bone or white on cloudy days.

| Tactic profile | |
|---|---|
| Water clarity | clear |
| Season | post-spawn |
| Cover | points, submerged-grass, flats, docks |
| Forage | juvenile shad, minnows, small bluegill |
| Target species | bass, smallmouth, spotted bass |
| Water temp (F) | 60 to ? |

## Cover tactics

Walk it across shallow points, over submerged grass and pea gravel flats, along shaded banks and under overhanging limbs, and in the pockets between docks. The small size lets you thread tight pockets where a Spook would be too intrusive. Throw past a visible target, walk the bait to it, and pause when the bait is within a couple of feet. Avoid heavy vegetation since the exposed trebles will foul quickly.

## Retrieves

### Finesse walk
[**Retrieve-Finesse-walk**:: Light twitches on slack line, short swings; pause 3-4 seconds every few steps.]

*When:* Clear, calm water, pressured fish

### Cadence walk
[**Retrieve-Cadence-walk**:: Fast, rhythmic twitches that skate the bait; keep it moving so it stays on the surface.]

*When:* Schooling shad or minnows

### Stop-and-go
[**Retrieve-Stop-and-go**:: Walk, stop, let rings dissipate, walk again; the pause often triggers the strike.]

*When:* Fish following but not committing

### Shallow skitter
[**Retrieve-Shallow-skitter**:: Short sharp twitches that make a small splash; let it sit beside cover.]

*When:* Spawn flats, wood in 1-3 ft

## Gear and knots

[**Line**:: 8-12 lb mono, or 10-15 lb braid with a 12-15 lb fluorocarbon or mono leader of about 2-3 ft]
[**Rod**:: 6'6" to 7' medium-power spinning or light baitcasting rod with a fast tip]
[**Reel ratio**:: 5.x-6.x:1 spinning reel]
[**Knot**:: Small loop knot or #2-#4 split ring at the nose]

General practice, not manufacturer guidance: a 6'6" to 7' medium-power spinning or light baitcasting rod with a fast tip, 8-12 lb mono, or 10-15 lb braid with a 12-15 lb fluorocarbon or mono leader of about 2-3 ft. A small loop knot or a #2-#4 split ring at the nose keeps the walk loose. A 5.x-6.x:1 spinning reel is fine; line management is more important than reel speed. Set the hook on weight.

## Hardware and tuning

Two treble hooks are specified by the retailer; hook sizes are not listed on the page cited, so check the packaging. The inventory crops show black trebles; some factory Puppies come with feathered rear trebles. Replace with a treble the same weight if you change hooks. If the Puppy only walks one way, check the eye for bending, and tie a looser knot. A too-heavy rear treble sinks the tail and kills the walk.

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 2 colorways, 2 lures |
| Cited depth | none, so it cannot be ranked against the other 9 topwater baits |

Built from cited specs only; see [[guide-depth-coverage|Depth coverage]] and [[guide-pick-a-bait|Pick a bait]] for the whole box.

## Regional fit: North Florida

[**Depth-Mode**:: surface (category rule: topwater runs at the surface)]

| Water type | Fit |
|---|---|
| tannic | strong |
| stained | good |
| clear | good |

*Basis: general practice, rule-derived from this bait's traits (sound, depth, category); see [[guide-north-florida-water-types|North Florida water types]]. Adjust after you fish it.*

- surface strike silhouette and noise work in dark water

## Compared with other models in this inventory

Versus the Zara Spook (4.5 in, 3/4 oz): the Puppy is easier to cast on spinning gear, makes a smaller wake and swing, and gets more strikes from smaller or finicky fish; the Spook is a casting-gear bait with more water displacement. Versus the Chug'N Spook Jr.: the Jr. has a cupped face that pops and chugs; the Puppy just glides.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[heddon-zara-spook\|Heddon Zara Spook 4.5]] | same type (topwater); same subtype (walking-bait); shared cover: docks, flats, points, submerged-grass; shared season: post-spawn | 23 |
| [[megabass-dog-x-diamante\|Megabass Dog-X Diamante 4-3/4]] | same type (topwater); same subtype (walking-bait); shared clarity: clear | 1 |
| [[river2sea-whopper-plopper-75\|River2Sea Whopper Plopper 75]] | same type (topwater); shared cover: docks, flats, points; shared clarity: clear | 3 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: One-sided walk.** If the lure only moves in one direction, inspect the nose eye for bending. A bent eye restricts pivot movement. Loosening the knot or switching to a small split ring can also restore balance.

**Problem: Tail sinks.** A heavy rear treble hook pulls the tail down, killing the surface action. Replace it with a lighter treble of the same size to maintain buoyancy. The bait must stay level to zig-zag effectively across the water.

**Problem: Poor casting distance.** The light weight reduces cast distance, especially in wind. Use a fast-tip rod and ensure the line tie is secure. A loop knot or small snap at the nose helps preserve the walking action without adding excessive drag.

**FAQ: How to retrieve?** Use a finesse walk with light twitches on a slack line. Pause every few steps to let the bait settle. This mimics injured forage and triggers strikes from bass holding near cover like docks or submerged grass.

**FAQ: Best line setup?** Pair eight to twelve pound mono with a medium-power spinning rod. Alternatively, use ten to fifteen pound braid with a fluorocarbon leader. This combination offers sensitivity and abrasion resistance for walking baits in clear water.

**post-spawn.** Target bass holding near points, submerged grass, flats, or docks in clear water above sixty degrees. Use a finesse walk with light twitches on slack line, pausing every few steps to mimic juvenile shad or minnows. The lighter weight allows quick restarts and precise placement around cover without spooking fish.

**When not to throw it.** *(general practice)* Avoid this lure in water below sixty degrees, as bass metabolism slows and they ignore surface commotion. It is also ineffective in heavy cover where the two treble hooks will snag frequently. Do not use in extremely murky water where visual strikes are unlikely, or when wind makes casting a light three-inch bait difficult.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## All catalog colorways

> [!example]- 7 colorways listed by the retailer (2 marked as in my box)
> Reference thumbnails from the retailer's colorway list (private, local files; source page linked below). An 'in my box' tag means a confirmed colorway of mine has the same name.
>
> | | | | |
> |---|---|---|---|
> | ![[catalog-heddon-zara-puppy-01-baby-bass.webp\|110]]<br>Baby Bass | ![[catalog-heddon-zara-puppy-02-black-shiner.webp\|110]]<br>Black Shiner (mine) | ![[catalog-heddon-zara-puppy-03-black-shore-minnow.webp\|110]]<br>Black Shore Minnow | ![[catalog-heddon-zara-puppy-04-bone.webp\|110]]<br>Bone |
> | ![[catalog-heddon-zara-puppy-05-clear.webp\|110]]<br>Clear | ![[catalog-heddon-zara-puppy-06-flitter-shad.webp\|110]]<br>Flitter Shad | ![[catalog-heddon-zara-puppy-07-g-finish-shad.webp\|110]]<br>G-Finish Shad (mine) |  |

### Best fits by water type (name-based, general practice)

| Water | Colorways (strongest first) |
|---|---|
| tannic | Black Shiner (mine), Black Shore Minnow |
| stained | Black Shiner (mine), Black Shore Minnow |
| clear | G-Finish Shad (mine), Bone, Clear, Flitter Shad |

*Family is inferred from each colorway name by keyword rules, then rated for each water type with the same rule table used for my own lures (see [[guide-north-florida-water-types|North Florida water types]]). It is not a popularity ranking: no sales or catch data is used. Source: [retailer page](https://www.tacklewarehouse.com/Heddon_Zara_Puppy_Walking_Bait/descpage-HZP3.html).*

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[heddon-zara-puppy-black-back-chrome-scale\|Black Shiner]] | 1 | high |
| [[heddon-zara-puppy-white-shad-print\|G-Finish Shad]] | 1 | medium |

> [!methodology-and-sources]- Sources
> - https://www.tacklewarehouse.com/Heddon_Zara_Puppy_Walking_Bait/descpage-HZP3.html
> - Color chart: https://www.tacklewarehouse.com/Heddon_Zara_Puppy_Walking_Bait/descpage-HZP3.html
> Researched 2026-12-20 (research-agent-session-4).

## Techniques for this bait

- [[tech-walking-dog|Walking the Dog]]
- [[tech-popper|Popper]]
- [[tech-chugger|Chugger]]
- [[tech-prop-bait|Prop Bait / Wopper Plopper]]
- [[tech-buzzing-topwater|Buzzing Topwater (Pop-R Style)]]
- [[tech-stickbait-slow-sink|Slow-Sink Stickbait]]

## My notes

<!-- USER-NOTES-START -->

<!-- USER-NOTES-END -->

---

# Related Topics for PKB Expansion

1. **[[heddon-zara-spook|Heddon Zara Spook 4.5]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

2. **[[heddon-chug-n-spook|Heddon Chug'N Spook]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

3. **[[moc-brand-heddon|Heddon brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

4. **[[moc-category-topwater|Topwater Baits]]**
   - *Connection*: How this bait fits next to other topwater baits.

