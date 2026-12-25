---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/lipless-crankbait/lipless
- fishing/brand/bill-lewis
aliases:
- Bill Lewis Rat-L-Trap
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-lipless-crankbait]]'
link-related:
- '[[moc-brand-bill-lewis]]'
model_slug: bill-lewis-rat-l-trap
brand: Bill Lewis
model: Rat-L-Trap
category: lipless-crankbait
subcategory: lipless
colorways_in_inventory: 2
total_quantity: 2
buoyancy: sinking
sound_profile: rattle
seasons:
- pre-spawn
- summer
- fall
clarities:
- clear
- stained
- muddy
cover:
- shallow-grass
- flats
- points
- rock
depth_mode: variable-countdown
regional_fit_tannic: strong
regional_fit_stained: good
regional_fit_clear: good
---
# Bill Lewis Rat-L-Trap

> [!abstract] Overview
> The Rat-L-Trap is the original rattling lipless crankbait; Tackle Warehouse lists four sinking sizes: 2.5 in/1/4 oz, 3 in/1/2 oz, 3.5 in/3/4 oz and 4 in/1 oz. The two items filed here have no body stamp or ruler visible to fix the size, so length and weight are omitted until measured. Identity is uncertain: the item with a black back and blue edge (SKP6872) shows the line-tie fin on top and the dark spot behind the gill that matches the Chrome Blue Back / Chrome Black Back swatches, so it is plausibly a Rat-L-Trap. The chartreuse-edge chrome item (SKP6871) has no visible top fin or tie, hook hangers and a different eye, so it may be another brand's lipless bait; the folder name was a guess and neither item is confirmed.

[**Inventory**:: 2 colorways, 2 lures]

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
│ Water         ○ tannic ● stained ● muddy ● clear             │
│ In my box     2 lures, 2 colorways                           │
└──────────────────────────────────────────────────────────────┘
```

### Colors I carry

```chart
type: bar
labels: ["chartreuse-bright", "black-blue"]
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
| buoyancy | sinking | retailer | [source](https://www.tacklewarehouse.com/Bill_Lewis_Rat-L-Trap/descpage-RT5.html) |
| sound_profile | rattle | retailer | [source](https://www.tacklewarehouse.com/Bill_Lewis_Rat-L-Trap/descpage-RT5.html) |

## How it works

A lipless, flat-sided, sinking bait with a line tie on the back ties to a tight, high-frequency wobble and shimmer on a steady retrieve, and the internal rattles produce a loud, constant rattle. The bait has no lip so it can be fished at any depth by counting it down; the line tie position gives it a tight vibration that can be felt on the rod. On the fall it drops nearly vertically with a head-down attitude and little shimmy (reviewers on the retailer page note it does not shimmy on the fall like newer lipless baits).

## Conditions and forage

Lipless rattle baits shine when bass are on shad, herring and small baitfish: pre-spawn, in clear to stained water in the 50-70F range, over shallow flats and grass beds, and in fall when baitfish are pushed into creek mouths. General practice: use the bait in clear water with chrome and natural shad patterns, in stained water with chartreuse and gold, and in muddy water with red or bright colors. It is less effective in very cold water below the mid-40s when fish will not chase, and in heavy mats where it fouls.

| Tactic profile | |
|---|---|
| Water clarity | clear, stained, muddy |
| Season | pre-spawn, summer, fall |
| Cover | shallow-grass, flats, points, rock |
| Forage | shad, herring, small baitfish |
| Target species | bass |
| Water temp (F) | 50 to 70 |

## Cover tactics

The Rat-L-Trap is best known for ripping through shallow grass: let it tick the top of the grass, then rip it free and let it fall back. Also effective on hard-bottom flats, points and humps and over rock, where it can be cast far and burned back down the slope (Tackle Warehouse describes casting out, letting the bait sink to the bottom and retrieving up the slope). Avoid wood and brush piles where trebles hang.

## Retrieves

### Steady retrieve
[**Retrieve-Steady-retrieve**:: Cast and reel at medium speed to keep the bait just above the cover; adjust speed to depth.]

*When:* Open flats, search mode

### Rip and fall
[**Retrieve-Rip-and-fall**:: Tick the grass, rip the bait free with a sharp sweep, let it fall on a slack line, then reel.]

*When:* Grass beds

### Burn
[**Retrieve-Burn**:: Fast retrieve just under the surface.]

*When:* Aggressive fish, summer or fall

### Yo-yo
[**Retrieve-Yo-yo**:: Lift the rod to raise the bait, then lower and reel up slack while it falls; most strikes occur on the fall.]

*When:* Deep structure or cold water

### Stop-and-go
[**Retrieve-Stop-and-go**:: Reel, stop, let it fall, then resume.]

*When:* Lethargic fish

## Gear and knots

[**Line**:: 10-15 lb fluorocarbon or 12-17 lb mono, or braid with a leader for ripping grass]
[**Rod**:: 7' medium-heavy, moderate-action rod (or fiberglass-composite)]
[**Reel ratio**:: 6.x-7.x:1]
[**Knot**:: Loop knot or split ring; snap for faster swapping]

General practice, not manufacturer guidance: a 7' medium-heavy, moderate-action rod (or fiberglass-composite) helps absorb the bite, since lipless baits are easy to pull out of a fish's mouth; 10-15 lb fluorocarbon or 12-17 lb mono, or braid with a leader for ripping grass. A 6.x-7.x:1 reel works for most retrieves. A loop knot or split ring improves action on the fall and a snap increases swapping speed.

## Hardware and tuning

Retailer says premium trebles and a rattle; the sizes of the hooks are not documented here. The inventory items carry silver-nickel or black trebles. Tune the bait by bending the line tie slightly toward the side it runs toward if it rolls or pulls off to one side; use the line tie holes (the bait has more than one in some versions) to change the depth and speed. Check the belly and tail split rings for rust.

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 2 colorways, 2 lures |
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

Versus a Bill Lewis Floating Rat-L-Trap (3 in, 1/3 oz): the floating version is for slow retrieves above shallow grass. Versus a Hammer Trap or Super Natural Trap: those are other Bill Lewis lipless models. Versus other brands' lipless crankbaits: the Rat-L-Trap has a tight, high-frequency wobble.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[strike-king-red-eyed-shad\|Strike King Red Eyed Shad]] | same type (lipless-crankbait); same subtype (lipless); both sinking; both loud; shared season: fall, pre-spawn, summer; shared clarity: clear, stained | 21 |
| [[strike-king-red-eyed-shad-2tap\|Strike King Red Eyed Shad 2-TAP]] | same type (lipless-crankbait); same subtype (lipless); both sinking; both loud; shared season: fall, pre-spawn, summer; shared clarity: clear, stained | 7 |
| [[lucky-craft-lv-500\|Lucky Craft LV-500 Max]] | same type (lipless-crankbait); same subtype (lipless); both sinking; both loud; shared season: fall, pre-spawn; shared clarity: clear, stained | 8 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Side-to-side rolling.** If the bait pulls hard to one side, bend the rear line tie slightly toward the opposite direction. This adjustment centers the vibration and stabilizes the run. The basis for this fix is derived from the hardware tuning notes which specify bending the tie to correct lateral drift.

**Problem: Rust on split rings.** Inspect the belly and tail split rings regularly for corrosion. Saltwater exposure or humidity can degrade these components, leading to hook loss. Replace any compromised rings immediately to maintain retention strength. This maintenance step is derived from the hardware inspection guidelines provided in the input data.

**Problem: Inconsistent depth control.** Use the multiple line tie holes available on some versions to adjust running depth and speed. Tying higher or lower changes the angle of attack. This allows precise placement without changing retrieve speed. The basis for this technique is derived from the existing notes regarding line tie versatility.

**FAQ: How does it fall?** The bait drops nearly vertically with a head-down attitude and minimal shimmy. Unlike newer lipless designs that flutter, this model maintains a tight, direct descent. This vertical drop is effective for triggering strikes during the pause phase of a retrieve. The basis for this description is derived from the action mechanics section.

**FAQ: What line works best?** Fluorocarbon or mono in the ten to seventeen pound range works well for general use. When ripping through heavy grass, braid with a fluorocarbon leader provides necessary abrasion resistance and sensitivity. The basis for these recommendations is derived from the specific line suggestions listed in the tactics section.

**pre-spawn.** Fish this sinking lipless crankbait over flats and points as bass move shallow. Use a steady retrieve to mimic shad or herring, letting the internal rattles attract attention in clear to muddy water. The tight wobble works well in temperatures between fifty and seventy degrees.

**summer.** Target bass hiding in shallow grass or near rock cover during warmer months. Rip the bait through vegetation then let it fall vertically to trigger strikes on the drop. Adjust retrieve speed based on water clarity, using braid with a leader for heavy cover penetration.

**fall.** As baitfish school up, yo-yo or burn this lure over points and flats to imitate fleeing shad. The high-frequency vibration helps locate active bass in stained water. Count down the sinking bait to various depths before initiating a fast retrieve to trigger reaction strikes.

**When not to throw it.** *(general practice)* Avoid using this loud, rattling lure in extremely cold water below fifty degrees when bass are lethargic and less likely to chase fast-moving targets. It is also ineffective in deep, open water without structure where the vertical fall cannot be utilized effectively near cover or bottom features.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## All catalog colorways

> [!example]- 54 colorways listed by the retailer (1 marked as in my box)
> Reference thumbnails from the retailer's colorway list (private, local files; source page linked below). An 'in my box' tag means a confirmed colorway of mine has the same name.
>
> | | | | |
> |---|---|---|---|
> | ![[catalog-bill-lewis-rat-l-trap-01-fire-craw.webp\|110]]<br>Fire Craw | ![[catalog-bill-lewis-rat-l-trap-02-chrome-black-back.webp\|110]]<br>Chrome Black Back (mine) | ![[catalog-bill-lewis-rat-l-trap-03-chrome-blue-back.webp\|110]]<br>Chrome Blue Back | ![[catalog-bill-lewis-rat-l-trap-04-chrome-shad.webp\|110]]<br>Chrome Shad |
> | ![[catalog-bill-lewis-rat-l-trap-05-gold.webp\|110]]<br>Gold | ![[catalog-bill-lewis-rat-l-trap-06-oyster.webp\|110]]<br>Oyster | ![[catalog-bill-lewis-rat-l-trap-07-chartreuse-flash.webp\|110]]<br>Chartreuse Flash | ![[catalog-bill-lewis-rat-l-trap-08-gracie-s-goldfish.webp\|110]]<br>Gracie's Goldfish |
> | ![[catalog-bill-lewis-rat-l-trap-09-lectric-silver.webp\|110]]<br>Lectric Silver | ![[catalog-bill-lewis-rat-l-trap-10-red-craw.webp\|110]]<br>Red Craw | ![[catalog-bill-lewis-rat-l-trap-11-american-shad.webp\|110]]<br>American Shad | ![[catalog-bill-lewis-rat-l-trap-12-bleeding-shiner-chrome.webp\|110]]<br>Bleeding Shiner Chrome |
> | ![[catalog-bill-lewis-rat-l-trap-13-bnb-chrome.webp\|110]]<br>BNB Chrome | ![[catalog-bill-lewis-rat-l-trap-14-bnb-minnow.webp\|110]]<br>BNB Minnow | ![[catalog-bill-lewis-rat-l-trap-15-bone-org-belly.webp\|110]]<br>Bone Org Belly | ![[catalog-bill-lewis-rat-l-trap-16-chartreuse-crawdad.webp\|110]]<br>Chartreuse Crawdad |
> | ![[catalog-bill-lewis-rat-l-trap-17-chartreuse-shad.webp\|110]]<br>Chartreuse Shad | ![[catalog-bill-lewis-rat-l-trap-18-chartreuse-shiner.webp\|110]]<br>Chartreuse Shiner | ![[catalog-bill-lewis-rat-l-trap-19-chrome-half-blk-half-blue.webp\|110]]<br>Chrome/Half Blk Half Blue | ![[catalog-bill-lewis-rat-l-trap-20-chrome-chartreuse.webp\|110]]<br>Chrome Chartreuse |
> | ![[catalog-bill-lewis-rat-l-trap-21-chrome-side-gold-side.webp\|110]]<br>Chrome Side/Gold Side | ![[catalog-bill-lewis-rat-l-trap-22-emerald-shiner.webp\|110]]<br>Emerald Shiner | ![[catalog-bill-lewis-rat-l-trap-23-firetiger.webp\|110]]<br>Firetiger | ![[catalog-bill-lewis-rat-l-trap-24-guacamole.webp\|110]]<br>Guacamole |
> | ![[catalog-bill-lewis-rat-l-trap-25-honey-craw.webp\|110]]<br>Honey Craw | ![[catalog-bill-lewis-rat-l-trap-26-liv-n-chrome.webp\|110]]<br>Liv-N-Chrome | ![[catalog-bill-lewis-rat-l-trap-27-natural-craw.webp\|110]]<br>Natural Craw | ![[catalog-bill-lewis-rat-l-trap-28-newberry-craw.webp\|110]]<br>Newberry Craw |
> | ![[catalog-bill-lewis-rat-l-trap-29-orange-crawfish.webp\|110]]<br>Orange Crawfish | ![[catalog-bill-lewis-rat-l-trap-30-pumpkin-perch.webp\|110]]<br>Pumpkin Perch | ![[catalog-bill-lewis-rat-l-trap-31-purple-nurple.webp\|110]]<br>Purple Nurple | ![[catalog-bill-lewis-rat-l-trap-32-rayburn-red-craw.webp\|110]]<br>Rayburn Red Craw |
> | ![[catalog-bill-lewis-rat-l-trap-33-red-belly.webp\|110]]<br>Red Belly | ![[catalog-bill-lewis-rat-l-trap-34-red-chrome.webp\|110]]<br>Red Chrome | ![[catalog-bill-lewis-rat-l-trap-35-red-shad.webp\|110]]<br>Red Shad | ![[catalog-bill-lewis-rat-l-trap-36-red-side-gold-side-splatter.webp\|110]]<br>Red Side/Gold Side/Splatter |
> | ![[catalog-bill-lewis-rat-l-trap-37-retro-red-bones.webp\|110]]<br>Retro Red Bones | ![[catalog-bill-lewis-rat-l-trap-38-royal-red-shad.webp\|110]]<br>Royal Red Shad | ![[catalog-bill-lewis-rat-l-trap-39-sexy-gold.webp\|110]]<br>Sexy Gold | ![[catalog-bill-lewis-rat-l-trap-40-sexy-west.webp\|110]]<br>Sexy West |
> | ![[catalog-bill-lewis-rat-l-trap-41-silver-shad.webp\|110]]<br>Silver Shad | ![[catalog-bill-lewis-rat-l-trap-42-smallie-magic.webp\|110]]<br>Smallie Magic | ![[catalog-bill-lewis-rat-l-trap-43-strawberry-craw.webp\|110]]<br>Strawberry Craw | ![[catalog-bill-lewis-rat-l-trap-44-sunny-gill.webp\|110]]<br>Sunny Gill |
> | ![[catalog-bill-lewis-rat-l-trap-45-tennessee-shad-gold.webp\|110]]<br>Tennessee Shad Gold | ![[catalog-bill-lewis-rat-l-trap-46-threadfin-shad.webp\|110]]<br>Threadfin Shad | ![[catalog-bill-lewis-rat-l-trap-47-toledo-gold.webp\|110]]<br>Toledo Gold | ![[catalog-bill-lewis-rat-l-trap-48-transparent.webp\|110]]<br>Transparent |
> | ![[catalog-bill-lewis-rat-l-trap-49-violet-flash.webp\|110]]<br>Violet Flash | ![[catalog-bill-lewis-rat-l-trap-50-white-zombie.webp\|110]]<br>White Zombie | ![[catalog-bill-lewis-rat-l-trap-51-cali-craw.webp\|110]]<br>Cali Craw | ![[catalog-bill-lewis-rat-l-trap-52-diamond-dust.webp\|110]]<br>Diamond Dust |
> | ![[catalog-bill-lewis-rat-l-trap-53-rayburn-gold-bones.webp\|110]]<br>Rayburn Gold Bones | ![[catalog-bill-lewis-rat-l-trap-54-swamp-craw.webp\|110]]<br>Swamp Craw |  |  |

### Best fits by water type (name-based, general practice)

| Water | Colorways (strongest first) |
|---|---|
| tannic | Cali Craw, Chartreuse Crawdad, Chartreuse Flash, Chartreuse Shad, Chartreuse Shiner, Chrome Chartreuse |
| stained | Cali Craw, Chartreuse Crawdad, Chartreuse Flash, Chartreuse Shad, Chartreuse Shiner, Chrome Chartreuse |
| clear | Chrome Black Back (mine), American Shad, Bleeding Shiner Chrome, BNB Chrome, BNB Minnow, Bone Org Belly |

*Family is inferred from each colorway name by keyword rules, then rated for each water type with the same rule table used for my own lures (see [[guide-north-florida-water-types|North Florida water types]]). It is not a popularity ranking: no sales or catch data is used. Source: [retailer page](https://www.tacklewarehouse.com/Bill_Lewis_Rat-L-Trap/descpage-RT5.html).*

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[bill-lewis-rat-l-trap-chrome-black-back-blue-stripe\|Chrome Black Back]] | 1 | medium |
| [[bill-lewis-rat-l-trap-chartreuse-edge-chrome\|chrome with chartreuse edge]] | 1 | medium |

> [!methodology-and-sources]- Sources
> - https://www.tacklewarehouse.com/Bill_Lewis_Rat-L-Trap/descpage-RT5.html
> - Color chart: https://www.tacklewarehouse.com/Bill_Lewis_Rat-L-Trap/descpage-RT5.html
> Researched 2026-12-20 (research-agent-session-4).

## Techniques for this bait

- [[tech-lipless-crankbait|Lipless Crankbait / Rattle Trap]]

## My notes

<!-- USER-NOTES-START -->

<!-- USER-NOTES-END -->

---

# Related Topics for PKB Expansion

1. **[[moc-brand-bill-lewis|Bill Lewis brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

2. **[[moc-category-lipless-crankbait|Lipless Crankbaits]]**
   - *Connection*: How this bait fits next to other lipless crankbaits.

3. **[[moc-color-black-blue|Black / Blue]]**
   - *Connection*: Dominant color family among these colorways.

4. **[[moc-color-chartreuse-bright|Chartreuse / Bright]]**
   - *Connection*: Dominant color family among these colorways.

