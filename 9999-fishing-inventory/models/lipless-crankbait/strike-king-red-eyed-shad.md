---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/lipless-crankbait/lipless
- fishing/brand/strike-king
aliases:
- Strike King Red Eyed Shad
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-lipless-crankbait]]'
link-related:
- '[[moc-brand-strike-king]]'
model_slug: strike-king-red-eyed-shad
brand: Strike King
model: Red Eyed Shad
category: lipless-crankbait
subcategory: lipless
colorways_in_inventory: 21
total_quantity: 21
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
# Strike King Red Eyed Shad

> [!abstract] Overview
> The Red Eyed Shad (Tackle Warehouse lists it as 'Red Eye Shad') is Strike King's sinking lipless crankbait with 3D red eyes, free-floating rattles, and VMC vanadium cone-cut trebles. It is sold in four sizes: 2 in 1/4 oz, 2.25 in 3/8 oz, 2.5 in 1/2 oz, and 3 in 3/4 oz (all sinking). Tackle Warehouse also says pro staff have had success letting it fall. IDENTITY CAVEATS: (1) The 28 items in this folder mix at least two things: items with no stamp (the standard Red Eyed Shad) and items stamped '2-TAP' on the body (_SKP6819, 6820, 6821, 6822, 6823, 6824, 6799), which appear to be the Red Eyed Shad Tungsten 2-Tap variant. I could not verify the 2-Tap specs from a fetchable source, so no 2-Tap spec is cited. (2) _SKP6835 is a visibly smaller, slimmer chrome/blue-back lipless that could be a different size of this bait or a different lipless (for example, a Bitsy Shad); the model is uncertain. (3) Individual sizes are not measurable from the crops (several have no mat grid), so length and weight are not asserted.

[**Inventory**:: 21 colorways, 21 lures]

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
│ In my box     21 lures, 21 colorways                         │
└──────────────────────────────────────────────────────────────┘
```

### Colors I carry

```chart
type: bar
labels: ["craw-red", "custom-specialty", "chrome-flash", "shad-natural", "bluegill-green", "translucent-ghost", "chartreuse-bright", "perch-firetiger"]
series:
  - title: "Lures"
    data: [6, 3, 3, 3, 2, 2, 1, 1]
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
| sound_profile | rattle | retailer | [source](https://www.tacklewarehouse.com/Strike_King_Red_Eye_Shad/descpage-SKRES.html) |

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
| Owned | 21 colorways, 21 lures |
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
| [[strike-king-red-eyed-shad-2tap\|Strike King Red Eyed Shad 2-TAP]] | same type (lipless-crankbait); same subtype (lipless); both sinking; both loud; shared cover: flats, grass-edges, points, riprap; shared forage: bluegill, crawfish, shad; shared season: fall, pre-spawn, summer; shared clarity: clear, stained | 7 |
| [[bill-lewis-rat-l-trap\|Bill Lewis Rat-L-Trap]] | same type (lipless-crankbait); same subtype (lipless); both sinking; both loud; shared season: fall, pre-spawn, summer; shared clarity: clear, stained | 2 |
| [[6th-sense-quake\|6th Sense Quake Lipless Crankbait]] | same type (lipless-crankbait); same subtype (lipless); both sinking; shared cover: flats, grass-edges, points, submerged-grass; shared season: fall, pre-spawn, summer; shared clarity: clear, stained | 30 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Rolling Over.** If the lure rolls to one side during the retrieve, the line tie is likely bent. This issue arises because the bait lacks a lip to stabilize it. To fix this, gently bend the eyelet back into alignment using pliers. A straight tie ensures the body creates that tight, high-frequency vibration essential for attracting bass in clear or stained water.

**Problem: Hook Fouling.** The VMC vanadium cone-cut trebles can collect grass when fishing submerged vegetation or edges. This happens because the bait is designed to be ripped through cover rather than pulled slowly. If hooks foul, give a sharp jerk of the rod tip to dislodge weeds. Check for dulling after hitting rock or riprap.

**Problem: Dead Vibration.** A lack of vibration often indicates a damaged eye or bent line tie, not just loose rattles. Since the action comes from the body shape and line tension, inspect the hardware closely. If the bait feels sluggish or silent despite correct speed, replace the trebles or straighten the tie to restore the tight shimmy.

**FAQ: Best Line Setup?** Use twelve to seventeen pound fluorocarbon for sensitivity and invisibility, or fifteen to twenty pound braid with a fluorocarbon leader for distance. Tie the lure directly to the line using a loop knot or snap to allow full swing. This setup handles the vibration well and provides enough strength for bass in cover.

**FAQ: When to Fish It?** This sinking lipless crankbait works from forty-five to eighty-five degrees Fahrenheit. Target pre-spawn, summer, and fall periods. Cast near flats, points, or riprap. Count it down to depth then reel steadily. Use rip-and-pause retrieves over grass or free-fall techniques for deeper holding fish.

**pre-spawn.** Fish this sinking lipless crankbait over points and riprap where bass hold before spawning. Cast out, count the descent to target depth, then retrieve steadily. The high-frequency vibration attracts fish in clear or stained water. Use a medium-heavy rod for control around structure.

**summer.** Target bass hiding in submerged grass or along edges during hot months. Rip the bait through vegetation to trigger strikes, then pause to let it sink and rattle. Free-falling techniques work well for deeper holding fish. The sinking action allows precise depth control without a lip.

**fall.** As water cools, bass follow shad and bluegill to flats and grass lines. Yo-yo the lure or let it free-fall to mimic fleeing prey. The rattles activate on the drop, enticing strikes from lethargic fish. Adjust retrieve speed based on water clarity and temperature changes.

**When not to throw it.** Avoid heavy weed mats where treble hooks will foul repeatedly despite ripping potential. Skip this loud, fast-moving bait in very cold water when bass ignore aggressive presentations. Do not crank too quickly, as the body shape causes rolling rather than stable vibration.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## All catalog colorways

> [!example]- 60 colorways listed by the retailer (4 marked as in my box)
> Reference thumbnails from the retailer's colorway list (private, local files; source page linked below). An 'in my box' tag means a confirmed colorway of mine has the same name.
>
> | | | | |
> |---|---|---|---|
> | ![[catalog-strike-king-red-eyed-shad-01-natural-shad.webp\|110]]<br>Natural Shad | ![[catalog-strike-king-red-eyed-shad-02-chrome-sexy-shad.webp\|110]]<br>Chrome Sexy Shad | ![[catalog-strike-king-red-eyed-shad-03-green-gourd.webp\|110]]<br>Green Gourd | ![[catalog-strike-king-red-eyed-shad-04-blue-gizzard-shad.webp\|110]]<br>Blue Gizzard Shad |
> | ![[catalog-strike-king-red-eyed-shad-05-bone-craw.webp\|110]]<br>Bone Craw | ![[catalog-strike-king-red-eyed-shad-06-brown-gourd.webp\|110]]<br>Brown Gourd | ![[catalog-strike-king-red-eyed-shad-07-chart-spring-craw.webp\|110]]<br>Chart Spring Craw | ![[catalog-strike-king-red-eyed-shad-08-chartreuse-baitfish.webp\|110]]<br>Chartreuse Baitfish |
> | ![[catalog-strike-king-red-eyed-shad-09-chartreuse-sexy-shad.webp\|110]]<br>Chartreuse Sexy Shad | ![[catalog-strike-king-red-eyed-shad-10-chartreuse-shad.webp\|110]]<br>Chartreuse Shad | ![[catalog-strike-king-red-eyed-shad-11-chili-craw.webp\|110]]<br>Chili Craw | ![[catalog-strike-king-red-eyed-shad-12-chrome-black-back.webp\|110]]<br>Chrome Black Back (mine) |
> | ![[catalog-strike-king-red-eyed-shad-13-demon-craw.webp\|110]]<br>Demon Craw | ![[catalog-strike-king-red-eyed-shad-14-fire-craw.webp\|110]]<br>Fire Craw | ![[catalog-strike-king-red-eyed-shad-15-gizzard-shad.webp\|110]]<br>Gizzard Shad | ![[catalog-strike-king-red-eyed-shad-16-gold-black.webp\|110]]<br>Gold Black |
> | ![[catalog-strike-king-red-eyed-shad-17-gold-sexy-shad.webp\|110]]<br>Gold Sexy Shad | ![[catalog-strike-king-red-eyed-shad-18-green-gizzard-shad.webp\|110]]<br>Green Gizzard Shad | ![[catalog-strike-king-red-eyed-shad-19-orange-craw.webp\|110]]<br>Orange Craw | ![[catalog-strike-king-red-eyed-shad-20-phantom-watermelon-red-craw.webp\|110]]<br>Phantom Watermelon Red Craw |
> | ![[catalog-strike-king-red-eyed-shad-21-red-craw-chart.webp\|110]]<br>Red Craw Chart. | ![[catalog-strike-king-red-eyed-shad-22-sexy-shad.webp\|110]]<br>Sexy Shad | ![[catalog-strike-king-red-eyed-shad-23-smokey-chrome-blue.webp\|110]]<br>Smokey Chrome Blue | ![[catalog-strike-king-red-eyed-shad-24-tn-shad-2-0.webp\|110]]<br>TN Shad 2.0 |
> | ![[catalog-strike-king-red-eyed-shad-25-baby-carp.webp\|110]]<br>Baby Carp | ![[catalog-strike-king-red-eyed-shad-26-bleeding-chrome-black-back.webp\|110]]<br>Bleeding Chrome Black Back (mine) | ![[catalog-strike-king-red-eyed-shad-27-bleeding-chrome-blue-back.webp\|110]]<br>Bleeding Chrome Blue Back | ![[catalog-strike-king-red-eyed-shad-28-bleeding-fire-tiger.webp\|110]]<br>Bleeding Fire Tiger (mine) |
> | ![[catalog-strike-king-red-eyed-shad-29-bleeding-gizzard-shad.webp\|110]]<br>Bleeding Gizzard Shad | ![[catalog-strike-king-red-eyed-shad-30-blue-craw.webp\|110]]<br>Blue Craw | ![[catalog-strike-king-red-eyed-shad-31-brown-craw.webp\|110]]<br>Brown Craw | ![[catalog-strike-king-red-eyed-shad-32-bully.webp\|110]]<br>Bully |
> | ![[catalog-strike-king-red-eyed-shad-33-chart-belly-craw.webp\|110]]<br>Chart Belly Craw | ![[catalog-strike-king-red-eyed-shad-34-chart-perch.webp\|110]]<br>Chart Perch | ![[catalog-strike-king-red-eyed-shad-35-chrome-blue-back.webp\|110]]<br>Chrome Blue Back | ![[catalog-strike-king-red-eyed-shad-36-citrus-shad.webp\|110]]<br>Citrus Shad |
> | ![[catalog-strike-king-red-eyed-shad-37-clear-sexy-shad.webp\|110]]<br>Clear Sexy Shad | ![[catalog-strike-king-red-eyed-shad-38-db-craw.webp\|110]]<br>DB Craw (mine) | ![[catalog-strike-king-red-eyed-shad-39-delta-red.webp\|110]]<br>Delta Red | ![[catalog-strike-king-red-eyed-shad-40-east-texas-special.webp\|110]]<br>East Texas Special |
> | ![[catalog-strike-king-red-eyed-shad-41-green-pump-craw.webp\|110]]<br>Green Pump Craw | ![[catalog-strike-king-red-eyed-shad-42-natural-bream.webp\|110]]<br>Natural Bream | ![[catalog-strike-king-red-eyed-shad-43-neon-bluegill.webp\|110]]<br>Neon Bluegill | ![[catalog-strike-king-red-eyed-shad-44-olive-shad.webp\|110]]<br>Olive Shad |
> | ![[catalog-strike-king-red-eyed-shad-45-brown-org-belly-craw.webp\|110]]<br>Brown Org Belly Craw | ![[catalog-strike-king-red-eyed-shad-46-pro-blue.webp\|110]]<br>Pro Blue | ![[catalog-strike-king-red-eyed-shad-47-red-blk-back-gold-prl-belly.webp\|110]]<br>Red Blk Back Gold Prl Belly | ![[catalog-strike-king-red-eyed-shad-48-royal-purple.webp\|110]]<br>Royal Purple |
> | ![[catalog-strike-king-red-eyed-shad-49-royal-red.webp\|110]]<br>Royal Red | ![[catalog-strike-king-red-eyed-shad-50-sam-rayburn-red-craw.webp\|110]]<br>Sam Rayburn Red Craw | ![[catalog-strike-king-red-eyed-shad-51-sexy-blue-back-herring.webp\|110]]<br>Sexy Blue Back Herring | ![[catalog-strike-king-red-eyed-shad-52-sexy-lavender-shad.webp\|110]]<br>Sexy Lavender Shad |
> | ![[catalog-strike-king-red-eyed-shad-53-sexy-sunfish.webp\|110]]<br>Sexy Sunfish | ![[catalog-strike-king-red-eyed-shad-54-sugar-daddy.webp\|110]]<br>Sugar Daddy | ![[catalog-strike-king-red-eyed-shad-55-wicked.webp\|110]]<br>Wicked | ![[catalog-strike-king-red-eyed-shad-56-blue-gill.webp\|110]]<br>Blue Gill |
> | ![[catalog-strike-king-red-eyed-shad-57-orange-bream.webp\|110]]<br>Orange Bream | ![[catalog-strike-king-red-eyed-shad-58-oyster.webp\|110]]<br>Oyster | ![[catalog-strike-king-red-eyed-shad-59-pearl.webp\|110]]<br>Pearl | ![[catalog-strike-king-red-eyed-shad-60-the-shizzle.webp\|110]]<br>The Shizzle |

### Best fits by water type (name-based, general practice)

| Water | Colorways (strongest first) |
|---|---|
| tannic | Bleeding Fire Tiger (mine), DB Craw (mine), Blue Craw, Blue Gizzard Shad, Bone Craw, Brown Craw |
| stained | Bleeding Fire Tiger (mine), DB Craw (mine), Blue Craw, Blue Gizzard Shad, Bone Craw, Brown Craw |
| clear | Bleeding Chrome Black Back (mine), Chrome Black Back (mine), Bleeding Chrome Blue Back, Bleeding Gizzard Shad, Blue Gill, Chrome Blue Back |

*Family is inferred from each colorway name by keyword rules, then rated for each water type with the same rule table used for my own lures (see [[guide-north-florida-water-types|North Florida water types]]). It is not a popularity ranking: no sales or catch data is used. Source: [retailer page](https://www.tacklewarehouse.com/descpage-SKRES.html).*

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[strike-king-red-eyed-shad-black-back-chartreuse-belly\|black back chartreuse belly]] | 1 | medium |
| [[strike-king-red-eyed-shad-chrome-black-back-red-gill-spots\|Bleeding Chrome Black Back]] | 1 | high |
| [[strike-king-red-eyed-shad-firetiger-green-chartreuse\|Bleeding Fire Tiger]] | 1 | high |
| [[strike-king-red-eyed-shad-blue-head-gold-body\|blue head gold body]] | 1 | medium |
| [[strike-king-red-eyed-shad-bluegill-green-scaled-yellow-belly\|bluegill green scaled yellow belly]] | 1 | medium |
| [[strike-king-red-eyed-shad-bluegill-realistic-print\|bluegill realistic print]] | 1 | medium |
| [[strike-king-red-eyed-shad-bright-red-craw-orange-belly\|bright red craw orange belly]] | 1 | medium |
| [[strike-king-red-eyed-shad-chrome-black-back-red-lip\|Chrome Black Back]] | 1 | high |
| [[strike-king-red-eyed-shad-chrome-blue-back-textured\|chrome blue back textured]] | 1 | low |
| [[strike-king-red-eyed-shad-clear-body-black-back-chartreuse-stripe\|clear body black back chartreuse stripe]] | 1 | medium |
| [[strike-king-red-eyed-shad-dark-red-craw-black-bars\|dark red craw black bars]] | 1 | medium |
| [[strike-king-red-eyed-shad-orange-craw-cream-belly\|DB Craw]] | 1 | high |
| [[strike-king-red-eyed-shad-gold-black-back-orange-nose\|gold black back orange nose]] | 1 | medium |
| [[strike-king-red-eyed-shad-olive-smoke-translucent-green\|olive smoke translucent green]] | 1 | medium |
| [[strike-king-red-eyed-shad-orange-copper-black-back-yellow-marks\|orange copper black back yellow marks]] | 1 | medium |
| [[strike-king-red-eyed-shad-pearl-blue-sheen-sexy-shad-style\|pearl blue sheen sexy shad style]] | 1 | medium |
| [[strike-king-red-eyed-shad-pearl-white-black-purple-back-scales\|pearl white black purple back scales]] | 1 | medium |
| [[strike-king-red-eyed-shad-purple-back-red-body-yellow-belly\|purple back red body yellow belly]] | 1 | medium |
| [[strike-king-red-eyed-shad-red-black-crackle-top-view\|red black crackle top view]] | 1 | medium |
| [[strike-king-red-eyed-shad-red-black-fleck-craw\|red black fleck craw]] | 1 | medium |
| [[strike-king-red-eyed-shad-white-purple-back-red-gill-gold-spot\|white purple back red gill gold spot]] | 1 | medium |

> [!methodology-and-sources]- Sources
> - https://www.tacklewarehouse.com/descpage-SKRES.html
> - https://www.tacklewarehouse.com/Strike_King_Red_Eye_Shad/descpage-SKRES.html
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

3. **[[moc-color-craw-red|Craw / Red]]**
   - *Connection*: Dominant color family among these colorways.

4. **[[moc-color-chrome-flash|Chrome / Flash]]**
   - *Connection*: Dominant color family among these colorways.

