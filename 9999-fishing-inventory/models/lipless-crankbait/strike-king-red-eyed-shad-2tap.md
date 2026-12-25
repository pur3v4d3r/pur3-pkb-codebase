---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/lipless-crankbait/lipless
- fishing/brand/strike-king
aliases:
- Strike King Red Eyed Shad 2-TAP
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-lipless-crankbait]]'
link-related:
- '[[moc-brand-strike-king]]'
model_slug: strike-king-red-eyed-shad-2tap
brand: Strike King
model: Red Eyed Shad 2-TAP
category: lipless-crankbait
subcategory: lipless
colorways_in_inventory: 7
total_quantity: 7
buoyancy: sinking
sound_profile: rattle
seasons:
- pre-spawn
- summer
- fall
clarities:
- clear
- stained
cover:
- submerged-grass
- grass-edges
- flats
- riprap
- points
depth_mode: variable-countdown
regional_fit_tannic: strong
regional_fit_stained: good
regional_fit_clear: good
---
# Strike King Red Eyed Shad 2-TAP

> [!abstract] Overview
> Inventory variant: Red Eyed Shad bodies stamped "2-TAP" (2-TAP on the top/back). Specs, tactics and text below are inherited from the standard Red Eyed Shad record and are NOT verified for the 2-TAP version; confirm the 2-TAP variant details before relying on them. The Red Eyed Shad (Tackle Warehouse lists it as 'Red Eye Shad') is Strike King's sinking lipless crankbait with 3D red eyes, free-floating rattles, and VMC vanadium cone-cut trebles. It is sold in four sizes: 2 in 1/4 oz, 2.25 in 3/8 oz, 2.5 in 1/2 oz, and 3 in 3/4 oz (all sinking). Tackle Warehouse also says pro staff have had success letting it fall. IDENTITY CAVEATS: (1) The 28 items in this folder mix at least two things: items with no stamp (the standard Red Eyed Shad) and items stamped '2-TAP' on the body (_SKP6819, 6820, 6821, 6822, 6823, 6824, 6799), which appear to be the Red Eyed Shad Tungsten 2-Tap variant. I could not verify the 2-Tap specs from a fetchable source, so no 2-Tap spec is cited. (2) _SKP6835 is a visibly smaller, slimmer chrome/blue-back lipless that could be a different size of this bait or a different lipless (for example, a Bitsy Shad); the model is uncertain. (3) Individual sizes are not measurable from the crops (several have no mat grid), so length and weight are not asserted.

[**Inventory**:: 7 colorways, 7 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          lipless                                        │
│ Length        unknown                                        │
│ Weight        unknown                                        │
│ Buoyancy      sinking                                        │
│ Seasons       ● pre-spawn ○ spawn ○ post-spawn ● summer ●    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ In my box     7 lures, 7 colorways                           │
└──────────────────────────────────────────────────────────────┘
```

### Colors I carry

```chart
type: bar
labels: ["shad-natural", "chrome-flash", "custom-specialty", "bluegill-green"]
series:
  - title: "Lures"
    data: [2, 2, 2, 1]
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
| buoyancy | sinking | retailer | [source](https://www.tacklewarehouse.com/descpage-SKRES.html) |
| hook_type | VMC vanadium cone-cut treble | retailer | [source](https://www.tacklewarehouse.com/descpage-SKRES.html) |
| sound_profile | rattle | retailer | [source](https://www.landbigfish.com/StrikeKing/Strike-King-Red-Eye-Shad-Tungsten-2-Tap) |

## How it works

General lipless practice: the bait has no lip; the line tie is on the back and the body shape creates a tight, high-frequency vibration from the moment it moves. It sinks, so the bait can be fished at any depth by counting down. The rattles are free-floating, so they hit on the fall and on the pause as well as during the retrieve. The tight shimmy is most apparent at medium retrieve speed and the bait will roll over if cranked too fast. Where it fails: in heavy weed mats (it fouls and the hooks collect grass, though it can be ripped free), and very cold water where fish ignore fast, loud baits. (General bass-fishing practice, not a Strike King claim.)

## Conditions and forage

Wide use: pre-spawn through fall, 45-85F, in stained to clear water. The sinking, loud profile covers water. Match forage: shad patterns (Sexy Shad, Chrome, Gizzard) over open flats, craw patterns (red, orange, brown) in spring around rock, and bluegill patterns in summer. The inventory has all three groups: chrome/black-back (_SKP6803, 6804, 6819), craws (6810, 6813, 6814, 6815), and bluegill prints (6809, 6824). It fails in dead calm gin-clear water with high pressure, where a quieter bait works better, and in muddy water where color matters less than rattle. (General bass-fishing practice, not a Strike King claim.)

| Tactic profile | |
|---|---|
| Water clarity | clear, stained |
| Season | pre-spawn, summer, fall |
| Cover | submerged-grass, grass-edges, flats, riprap, points |
| Forage | shad, crawfish, bluegill |
| Target species | bass |
| Water temp (F) | 45 to 85 |

## Cover tactics

Fish it over the tops of submerged grass, along grass edges, over flats, along riprap and shorelines in spring, and off the edges of points. Lipless baits are a search bait that can be made to fish shallow (rip and tick) or deep (count down and yo-yo). Fouling on grass is the downside; rip the bait to free it, since the strike often comes then. Where it fails: heavy matted vegetation, brush, and timber, where the exposed trebles hang. (General bass-fishing practice, not a Strike King claim.)

## Retrieves

### Steady retrieve
[**Retrieve-Steady-retrieve**:: Cast, count it down to the depth you want, then reel steadily.]

*When:* Open flats, shad schools

### Rip and pause
[**Retrieve-Rip-and-pause**:: Rip the bait free of grass with a sharp upward sweep, then let it fall on a semi-slack line; most strikes come on the fall.]

*When:* Grass tops

### Yo-yo
[**Retrieve-Yo-yo**:: Let it sink, lift the rod to 10-11 o'clock, drop it back, and keep contact with the line as it falls.]

*When:* Cold water or deeper fish

### Free fall
[**Retrieve-Free-fall**:: Cast, let it fall on a slack line to depth, and watch the line for a tick.]

*When:* Suspended fish; Tackle Warehouse notes the pro staff use it this way

## Gear and knots

[**Line**:: 12-17 lb fluorocarbon or 15-20 lb braid with a fluorocarbon leader]
[**Rod**:: 7' medium or medium-heavy rod with moderate action]
[**Reel ratio**:: 6.x:1 or 7.x:1]
[**Knot**:: snap or loop knot for a full swing]

General practice: 7' medium or medium-heavy rod with moderate action (a parabolic rod keeps the small treble hooks pinned), 6.x:1 or 7.x:1 reel, 12-17 lb fluorocarbon or 15-20 lb braid with a fluorocarbon leader; use a snap or loop knot for a full swing. (General bass-fishing practice, not a Strike King claim.)

## Hardware and tuning

Tackle Warehouse lists VMC vanadium cone-cut trebles and recommends upgrading. Photos show black trebles, with some having a red-tinted or silver treble, so replacement hooks may be present. The bait has no lip; to tune it, bend the line tie slightly if it rolls over to one side. A bait that does not vibrate properly may have a bent line tie or a damaged eye; the 3D eyes are glued on. Check hooks for dulling on rock.

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 7 colorways, 7 lures |
| Cited depth | none, so it cannot be ranked against the other 5 lipless crankbaits |
| Buoyancy | sinking; 4 other lipless crankbaits share it |
| Sound | rattle; 3 other lipless crankbaits share it |

Built from cited specs only; see [[guide-depth-coverage|Depth coverage]] and [[guide-pick-a-bait|Pick a bait]] for the whole box.

## Regional fit: North Florida

[**Depth-Mode**:: variable-countdown (category rule: lipless baits have no lip; depth set by count-down and retrieve)]

| Water type | Fit |
|---|---|
| tannic | strong |
| stained | good |
| clear | good |

*Basis: general practice, rule-derived from this bait's traits (sound, depth, category); see [[guide-north-florida-water-types|North Florida water types]]. Adjust after you fish it.*

- rattle/sound helps in low visibility

## Compared with other models in this inventory

Within this inventory, the Red Eyed Shad is the only lipless; the others in this batch (3XD/5XD/6XD, Hybrid Hunter) are lipped crankbaits. Use the lipless for covering open water quickly and for grass tops, and the lipped baits for deflecting cover at set depths.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[strike-king-red-eyed-shad\|Strike King Red Eyed Shad]] | same type (lipless-crankbait); same subtype (lipless); both sinking; both loud; shared cover: flats, grass-edges, points, riprap; shared forage: bluegill, crawfish, shad; shared season: fall, pre-spawn, summer; shared clarity: clear, stained | 21 |
| [[bill-lewis-rat-l-trap\|Bill Lewis Rat-L-Trap]] | same type (lipless-crankbait); same subtype (lipless); both sinking; both loud; shared season: fall, pre-spawn, summer; shared clarity: clear, stained | 2 |
| [[6th-sense-quake\|6th Sense Quake Lipless Crankbait]] | same type (lipless-crankbait); same subtype (lipless); both sinking; shared cover: flats, grass-edges, points, submerged-grass; shared season: fall, pre-spawn, summer; shared clarity: clear, stained | 30 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Rolling Over.** This lipless crankbait may roll to one side during the retrieve, causing erratic action and reduced vibration. The fix is simple tuning: gently bend the line tie point on the back of the body in the opposite direction of the roll. This adjustment restores the tight, high-frequency shimmy essential for attracting bass in clear or stained water.

**Problem: Hook Dulling.** The VMC vanadium cone-cut trebles can dull quickly when fishing around riprap or points. Check each hook point regularly for nicks or wear. If the hooks feel smooth rather than sharp, replace them immediately to ensure solid hooksets. Dull hooks lead to missed strikes, especially when bass are holding tight to cover like submerged grass edges.

**Problem: Weed Fouling.** This sinking bait fouls easily in heavy weed mats because the treble hooks collect grass. While it can be ripped free from lighter vegetation, thick cover often results in lost lures. Avoid casting directly into dense mats. Instead, target grass edges or flats where bass ambush forage like shad and crawfish without getting tangled.

**FAQ: How deep can I fish this?** Since the lure is sinking and lacks a diving lip, you control depth by counting down after the cast. Let it sink to the desired level before reeling steadily. You can also use a yo-yo technique or free-fall method to reach deeper bass. This versatility allows effective fishing across various depths in pre-spawn, summer, or fall conditions.

**FAQ: What line should I use?** Use twelve to seventeen pound fluorocarbon for better sensitivity and invisibility, or fifteen to twenty pound braid with a fluorocarbon leader for added strength. Tie the lure using a snap or loop knot to allow full swing and proper vibration. This setup handles the moderate action rod recommendations well while protecting against abrasion from rock cover.

**pre-spawn.** Fish this sinking lipless crankbait over points and riprap where bass hold in water between forty-five and eighty-five degrees. Cast, count down to the desired depth, then reel steadily. The high-frequency vibration attracts fish in clear or stained water. Use a loop knot for full action.

**summer.** Target bass near submerged grass and flats during warm months. Rip and pause the bait to mimic shad or crawfish. If fish are deeper, yo-yo or let it free fall. The rattles hit on the drop. Avoid heavy weed mats where hooks foul easily.

**fall.** Retrieve steadily along grass edges as water cools. This finish imitates bluegill and shad, triggering strikes from bass feeding aggressively. Count down to depth before reeling. The bait sinks, allowing precise depth control without a lip.

**When not to throw it.** Avoid this lure in very cold water where bass ignore fast, noisy baits. Do not cast into heavy weed mats; the treble hooks will collect grass and foul frequently. It also fails if retrieved too quickly, causing the bait to roll over instead of shimmying.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[strike-king-red-eyed-shad-2tap-bluegill-realistic-print\|bluegill realistic print 2tap]] | 1 | medium |
| [[strike-king-red-eyed-shad-2tap-chartreuse-shad-pearl-glitter\|chartreuse shad pearl glitter]] | 1 | medium |
| [[strike-king-red-eyed-shad-2tap-chrome-black-scaled-back\|chrome black scaled back 2tap]] | 1 | medium |
| [[strike-king-red-eyed-shad-2tap-gold-chrome-black-back-holo-eye\|gold chrome black back holo eye 2tap]] | 1 | medium |
| [[strike-king-red-eyed-shad-2tap-pearl-black-fleck-pink-dots\|pearl black fleck pink dots 2tap]] | 1 | medium |
| [[strike-king-red-eyed-shad-2tap-red-purple-back-glitter\|red purple back glitter 2tap]] | 1 | medium |
| [[strike-king-red-eyed-shad-2tap-white-purple-back-red-gill-black-spot\|white purple back red gill black spot 2tap]] | 1 | medium |

> [!methodology-and-sources]- Sources
> - https://www.tacklewarehouse.com/descpage-SKRES.html
> - https://www.landbigfish.com/StrikeKing/Strike-King-Red-Eye-Shad-Tungsten-2-Tap
> Researched 2026-12-20 (research-agent-session-4).

## Techniques for this bait

- [[tech-lipless-crankbait|Lipless Crankbait / Rattle Trap]]

## My notes

<!-- USER-NOTES-START -->

<!-- USER-NOTES-END -->

---

# Related Topics for PKB Expansion

1. **[[moc-brand-strike-king|Strike King brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

2. **[[moc-category-lipless-crankbait|Lipless Crankbaits]]**
   - *Connection*: How this bait fits next to other lipless crankbaits.

3. **[[moc-color-chrome-flash|Chrome / Flash]]**
   - *Connection*: Dominant color family among these colorways.

4. **[[moc-color-custom-specialty|Custom / Specialty]]**
   - *Connection*: Dominant color family among these colorways.

