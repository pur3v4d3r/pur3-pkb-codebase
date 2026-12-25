---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/crankbait/squarebill
- fishing/brand/strike-king
aliases:
- Strike King KVD 2.5 HC Squarebill (Silent)
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-crankbait]]'
link-related:
- '[[moc-brand-strike-king]]'
- '[[strike-king-kvd-1-5-squarebill]]'
- '[[strike-king-kvd-1-5-hard-knock-squarebill]]'
model_slug: strike-king-kvd-2-5-squarebill
brand: Strike King
model: KVD 2.5 HC Squarebill (Silent)
size_label: '2.5'
category: crankbait
subcategory: squarebill
colorways_in_inventory: 38
total_quantity: 44
length_in: 2.75
weight_oz: 0.625
depth_min_ft: 3
depth_max_ft: 6
sound_profile: silent
clarities:
- clear
- stained
- muddy
cover:
- wood
- riprap
- bluff-walls
- grass-edges
- docks
- points
- rock
depth_mode: fixed-dive
regional_fit_tannic: situational
regional_fit_stained: good
regional_fit_clear: good
---
# Strike King KVD 2.5 HC Squarebill (Silent)

> [!abstract] Overview
> The 2.5 is the full-size member of Strike King's HC Silent Squarebill line: Tackle Warehouse lists it at 2-3/4 inches, 5/8 ounce and 3-6 feet, and calls it the most robust of the line. I choose it when I want more mass for casting into wind, more vibration in stained water, and a bigger profile for big bass in shallow cover. This inventory has 38 colorways; seven match official swatches closely and a number are clear or unpainted translucent baits without a chart match.

[**Inventory**:: 38 colorways, 44 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          squarebill                                     │
│ Length        2.75 in                                        │
│ Weight        0.625 oz                                       │
│ Buoyancy      unknown                                        │
│ Seasons       ○ pre-spawn ○ spawn ○ post-spawn ○ summer ○    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ● muddy ● clear             │
│ In my box     44 lures, 38 colorways                         │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ···███··············
            3 to 6 ft
```

### Colors I carry

```chart
type: bar
labels: ["shad-natural", "chartreuse-bright", "perch-firetiger", "craw-red", "translucent-ghost", "bluegill-green", "bone-white", "black-blue", "chrome-flash"]
series:
  - title: "Lures"
    data: [9, 8, 7, 7, 4, 3, 3, 2, 1]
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
| length_in | 2.75 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_KVD_25_HC_Squarebill_Silent_Crankbait/descpage-SKKVD25.html) |
| weight_oz | 0.625 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_KVD_25_HC_Squarebill_Silent_Crankbait/descpage-SKKVD25.html) |
| depth_min_ft | 3 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_KVD_25_HC_Squarebill_Silent_Crankbait/descpage-SKKVD25.html) |
| depth_max_ft | 6 | retailer | [source](https://www.tacklewarehouse.com/Strike_King_KVD_25_HC_Squarebill_Silent_Crankbait/descpage-SKKVD25.html) |
| sound_profile | silent | retailer | [source](https://www.tacklewarehouse.com/Strike_King_KVD_25_HC_Squarebill_Silent_Crankbait/descpage-SKKVD25.html) |

## How it works

At 5/8 ounce the 2.5 hits cover with more momentum than the 1.5 and bulls through twigs. The wobble is slower and wider than the 1.5 (general practice), which is better in murky water where a tight vibration is lost. Because the body is solid and silent, the water displacement is what attracts fish; larger body, larger push. It reaches roughly the same 3-6 foot band as the 1.5, but the heavier body recovers more slowly from deflections.

## Conditions and forage

Best in stained to muddy water, 55-80 degrees, and when fish are feeding on larger shad or crawfish. Red craw and firetiger, black/chart and chartreuse bluegill colors do well in stain. Chartreuse Sexy Shad and Powder Blue Back Char suit clear to stained water. In cold, clear water or on spooky fish, step down to the 1.5.

| Tactic profile | |
|---|---|
| Water clarity | clear, stained, muddy |
| Cover | wood, riprap, bluff-walls, grass-edges, docks, points, rock |
| Forage | larger shad, crawfish |
| Target species | bass |
| Water temp (F) | 55 to 80 |

## Cover tactics

Use it on big wood, riprap, bluff walls, and the outside edge of grass, where the extra weight allows long casts and the bigger lip can power through. Fish it parallel to seawalls and docks so the bait contacts each piling. Its limits: fish in very shallow, clear water may find it oversized, and thick vegetation will foul the hooks.

## Retrieves

### Power crank
[**Retrieve-Power-crank**:: Reel at a steady medium-fast speed on a longer rod so the bait digs and bounces off the cover.]

*When:* Stained water, aggressive fish

### Pause on contact
[**Retrieve-Pause-on-contact**:: After the bait bumps something, stop reeling for a count of two and let the body slowly rise.]

*When:* Fish following but not committing

### Wind-blown points
[**Retrieve-Wind-blown-points**:: Cast across the wind and crank down; the heavier body holds line tension.]

*When:* Windy days with baitfish pushed shallow

### Slow roll
[**Retrieve-Slow-roll**:: Use a lower reel speed to keep the bait just touching bottom.]

*When:* Cooler water around rock

## Gear and knots

[**Line**:: 12-15 lb fluorocarbon]
[**Rod**:: 7'-7'6" medium-heavy rod with a moderate tip]
[**Reel ratio**:: 6.4:1]
[**Knot**:: loop knot]

A 7'-7'6" medium-heavy rod with a moderate tip, 6.4:1 reel, and 12-15 lb fluorocarbon match the heavier body; general practice, not a manufacturer spec. Larger bodies tolerate heavier line with a modest loss of depth. A loop knot keeps the wobble free.

## Hardware and tuning

Heavier baits stress split rings and hook hangers more; check them after hits on rock. Several baits in the inventory have rear blades or feathers, which add drag and may change the running depth. Tune by bending the line-tie slightly in small increments and retest. Upgrade trebles when fishing big fish.

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 38 colorways, 44 lures |
| Cited depth | 3 to 6 ft |
| Depth rank in category | 10 of 22 models with a cited depth (1 = deepest) |
| Similar depth | [[13-fishing-jabber-jaw-60\|13 Fishing Jabber Jaw 60]], [[6th-sense-crush-100x\|6th Sense Crush 100X Squarebill]], [[lucky-craft-lc-1-5-drs\|Lucky Craft LC 1.5 DRS]], [[lucky-craft-lc-1-5-squarebill\|Lucky Craft LC 1.5 Silent Squarebill]], [[rapala-bx-brat-06\|Rapala BX Brat 06]] |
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

The 2.5 is wider and heavier than the 1.5 at the same listed depth, so it is a better wind and stain bait but a less natural one in clear water. Against the 2.5 Wake Bait, which shares its body shape, the squarebill dives and the wake bait does not.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[strike-king-kvd-1-5-squarebill\|Strike King KVD 1.5 HC Squarebill (Silent)]] | same type (crankbait); same subtype (squarebill); depth overlap (3 to 6 ft vs 3 to 6 ft); both quiet; shared clarity: clear, muddy, stained | 52 |
| [[strike-king-kvd-1-0-squarebill\|Strike King KVD 1.0 HC Squarebill (Silent)]] | same type (crankbait); same subtype (squarebill); both quiet; shared clarity: clear, stained | 11 |
| [[13-fishing-scamp-60\|13 Fishing Scamp 60]] | same type (crankbait); same subtype (squarebill); shared clarity: clear, muddy, stained | 7 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Split Ring Fatigue.** The heavy body stresses hardware when bouncing off rock or wood. Check split rings for oval deformation after every session on hard cover. Replace worn rings immediately to prevent hook loss. This silent squarebill relies on momentum, so secure connections are critical for maintaining action and holding fish during power retrieves.

**Problem: Depth Tuning.** Rear attachments like feathers add drag, altering the three to six foot running depth. If the bait runs too deep or shallow, bend the line-tie eyelet in small increments. Test in clear water to verify the wobble pattern remains wide and slow. Adjust until the lure tracks consistently off cover without diving unexpectedly.

**Problem: Hook Sharpness.** Fishing around riprap and docks dulls treble hooks quickly. Dull points fail to penetrate bass mouths, especially when pausing on contact. Upgrade to sharper, heavier-duty trebles when targeting larger fish in heavy cover. Regularly inspect hook hangers for stress fractures caused by the bait's momentum against obstacles.

**FAQ: Line Choice.** Use twelve to fifteen pound fluorocarbon line. This diameter provides enough abrasion resistance for wood and rock while allowing the silent body to displace water effectively. A loop knot preserves the natural wobble action better than a fixed knot, ensuring the lure maintains its wide, slow vibration in stained or muddy conditions.

**FAQ: Rod Setup.** Pair this crankbait with a seven to seven-foot-six-inch medium-heavy rod featuring a moderate tip. This setup allows the bait to dig and bounce off cover without breaking the line. The moderate action absorbs shocks from deflections, helping maintain control during steady, medium-fast power retrieves through heavy structure.

**Spring.** Target bass holding near wood or riprap as water warms into the fifties. Use a medium-heavy rod to power through cover, letting the silent body displace water against structure. Pause when it hits rock or docks to trigger strikes from fish guarding crawfish.

**Summer.** Fish bluff walls and grass edges where bass seek shade in warmer water. The wider wobble pattern works well in stained conditions. Maintain a steady retrieve along points, allowing the bait to bounce off cover before pausing for aggressive bites.

**Fall.** As temperatures drop toward fifty-five degrees, focus on shad migration routes near docks. The heavier body recovers slowly from deflections, making it effective around rock piles. Use fluorocarbon line to handle the momentum needed to bull through twigs.

**Winter.** *(general practice)* This lure is generally ineffective when water stays below fifty-five degrees. Bass metabolism slows, reducing interest in fast-moving squarebills. Switch to slower presentations or deeper diving baits that match the reduced activity levels of cold-water fish.

**When not to throw it.** *(general practice)* Avoid using this bait in very clear water where its lack of sound becomes a disadvantage compared to rattling crankbaits. It is also unsuitable for open-water fishing without nearby cover, as bass rarely chase squarebills far from structure or hiding spots.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## All catalog colorways

> [!example]- 34 colorways listed by the retailer (7 marked as in my box)
> Reference thumbnails from the retailer's colorway list (private, local files; source page linked below). An 'in my box' tag means a confirmed colorway of mine has the same name.
>
> | | | | |
> |---|---|---|---|
> | ![[catalog-strike-king-kvd-2-5-squarebill-01-black-back-chart.webp\|110]]<br>Black Back/Chart | ![[catalog-strike-king-kvd-2-5-squarebill-02-bluegill.webp\|110]]<br>Bluegill | ![[catalog-strike-king-kvd-2-5-squarebill-03-bone-craw.webp\|110]]<br>Bone Craw | ![[catalog-strike-king-kvd-2-5-squarebill-04-brown-gourd.webp\|110]]<br>Brown Gourd |
> | ![[catalog-strike-king-kvd-2-5-squarebill-05-brown-org-belly-craw.webp\|110]]<br>Brown Org Belly Craw | ![[catalog-strike-king-kvd-2-5-squarebill-06-chart-perch.webp\|110]]<br>Chart Perch | ![[catalog-strike-king-kvd-2-5-squarebill-07-chart-shad.webp\|110]]<br>Chart Shad | ![[catalog-strike-king-kvd-2-5-squarebill-08-chart-spring-craw.webp\|110]]<br>Chart Spring Craw |
> | ![[catalog-strike-king-kvd-2-5-squarebill-09-chartreuse-sexy-shad.webp\|110]]<br>Chartreuse Sexy Shad | ![[catalog-strike-king-kvd-2-5-squarebill-10-chili-craw.webp\|110]]<br>Chili Craw (mine) | ![[catalog-strike-king-kvd-2-5-squarebill-11-chrome-sexy-shad.webp\|110]]<br>Chrome Sexy Shad | ![[catalog-strike-king-kvd-2-5-squarebill-12-citrus-shad.webp\|110]]<br>Citrus Shad |
> | ![[catalog-strike-king-kvd-2-5-squarebill-13-delta-red.webp\|110]]<br>Delta Red | ![[catalog-strike-king-kvd-2-5-squarebill-14-demon-craw.webp\|110]]<br>Demon Craw | ![[catalog-strike-king-kvd-2-5-squarebill-15-fire-craw.webp\|110]]<br>Fire Craw | ![[catalog-strike-king-kvd-2-5-squarebill-16-firetiger.webp\|110]]<br>Firetiger (mine) |
> | ![[catalog-strike-king-kvd-2-5-squarebill-17-gizzard-shad.webp\|110]]<br>Gizzard Shad | ![[catalog-strike-king-kvd-2-5-squarebill-18-green-gizzard-shad.webp\|110]]<br>Green Gizzard Shad | ![[catalog-strike-king-kvd-2-5-squarebill-19-green-gourd.webp\|110]]<br>Green Gourd | ![[catalog-strike-king-kvd-2-5-squarebill-20-green-pump-craw.webp\|110]]<br>Green Pump Craw |
> | ![[catalog-strike-king-kvd-2-5-squarebill-21-natural-bream.webp\|110]]<br>Natural Bream | ![[catalog-strike-king-kvd-2-5-squarebill-22-natural-shad.webp\|110]]<br>Natural Shad | ![[catalog-strike-king-kvd-2-5-squarebill-23-neon-bluegill.webp\|110]]<br>Neon Bluegill (mine) | ![[catalog-strike-king-kvd-2-5-squarebill-24-olive-shad.webp\|110]]<br>Olive Shad (mine) |
> | ![[catalog-strike-king-kvd-2-5-squarebill-25-phantom-brown-craw.webp\|110]]<br>Phantom Brown Craw | ![[catalog-strike-king-kvd-2-5-squarebill-26-powder-blue-back-char.webp\|110]]<br>Powder Blue Back Char (mine) | ![[catalog-strike-king-kvd-2-5-squarebill-27-sam-rayburn-red-craw.webp\|110]]<br>Sam Rayburn Red Craw | ![[catalog-strike-king-kvd-2-5-squarebill-28-sexy-shad.webp\|110]]<br>Sexy Shad (mine) |
> | ![[catalog-strike-king-kvd-2-5-squarebill-29-sexy-sunfish.webp\|110]]<br>Sexy Sunfish | ![[catalog-strike-king-kvd-2-5-squarebill-30-table-rock-craw.webp\|110]]<br>Table Rock Craw | ![[catalog-strike-king-kvd-2-5-squarebill-31-tennessee-shad.webp\|110]]<br>Tennessee Shad | ![[catalog-strike-king-kvd-2-5-squarebill-32-tn-shad-2-0.webp\|110]]<br>TN Shad 2.0 |
> | ![[catalog-strike-king-kvd-2-5-squarebill-33-wicked-firetiger.webp\|110]]<br>Wicked Firetiger (mine) | ![[catalog-strike-king-kvd-2-5-squarebill-34-yellow-perch.webp\|110]]<br>Yellow Perch |  |  |

### Best fits by water type (name-based, general practice)

| Water | Colorways (strongest first) |
|---|---|
| tannic | Chili Craw (mine), Firetiger (mine), Powder Blue Back Char (mine), Wicked Firetiger (mine), Black Back/Chart, Bone Craw |
| stained | Chili Craw (mine), Firetiger (mine), Powder Blue Back Char (mine), Wicked Firetiger (mine), Black Back/Chart, Bone Craw |
| clear | Neon Bluegill (mine), Olive Shad (mine), Sexy Shad (mine), Bluegill, Chrome Sexy Shad, Gizzard Shad |

*Family is inferred from each colorway name by keyword rules, then rated for each water type with the same rule table used for my own lures (see [[guide-north-florida-water-types|North Florida water types]]). It is not a popularity ranking: no sales or catch data is used. Source: [retailer page](https://www.tacklewarehouse.com/Strike_King_KVD_25_HC_Squarebill_Silent_Crankbait/descpage-SKKVD25.html).*

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[strike-king-kvd-2-5-squarebill-black-back-gold-chrome\|Black back with scale pattern]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-black-blue-ribs\|Black body with pale blue rib bars on back]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-black-back-perch-orange-spot\|Black head/back]] | 3 | medium |
| [[strike-king-kvd-2-5-squarebill-black-blue-back-tan-belly\|Black head/back fading to blue-gray scaled back]] | 2 | medium |
| [[strike-king-kvd-2-5-squarebill-blue-white-black-bars\|Blue-gray/pearl body with bold black vertical bars on back and sides]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-chartreuse-black-flake\|Chartreuse-yellow body with green back and fine black flake speckling]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-chartreuse-perch-bars\|Chartreuse-yellow body with green perch bars and scale pattern]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-red-craw-black-speckle\|Chili Craw]] | 2 | high |
| [[strike-king-kvd-2-5-squarebill-clear-shad-back-print\|Clear translucent belly with visible rattle chambers]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-brown-orange-dots\|Dark brown/chocolate body with copper-orange spots on sides]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-chartreuse-green-back-belly-blade\|Dark green mottled back over chartreuse-yellow sides and belly]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-pearl-copper-craw\|Dark red-brown back fading to copper/orange flanks]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-dark-red-craw-black-ribs\|Deep burgundy-red back and sides with heavy black rib bars]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-fire-tiger-green\|Firetiger]] | 1 | high |
| [[strike-king-kvd-2-5-squarebill-clear-unpainted\|Fully clear unpainted translucent body with visible internal rattle chambers]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-gold-orange-yellow\|Gold-yellow body with orange-copper scaled back]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-ghost-gray-back-pearl-yellow\|Gray scaled back]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-tan-gray-back-yellow-stripe-pearl\|Gray-tan scaled back]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-bluegill-gray-green-bars\|Neon Bluegill]] | 1 | high |
| [[strike-king-kvd-2-5-squarebill-green-back-yellow-stripe-chartreuse\|Olive Shad]] | 1 | high |
| [[strike-king-kvd-2-5-squarebill-olive-green-flake\|Olive-green back with blue/green flake]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-orange-white-craw\|Orange back with black scale-pattern marks and ribs]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-chartreuse-olive-spots\|Pale chartreuse-yellow body with olive vertical spots/bars on sides]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-pearl-white-blue-sheen-yellow-stripe\|Pearl-white body with blue sheen]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-pearl-olive-back\|Pearl-white body with olive-green wash on back and tail]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-chartreuse-blue-back\|Powder Blue Back Char]] | 1 | high |
| [[strike-king-kvd-2-5-squarebill-realistic-bluegill-print\|Realistic printed bluegill finish: olive-brown scaled back]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-realistic-green-perch-print\|Realistic printed finish: olive-green perch scale pattern with dark vertical bars]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-red-back-chartreuse-belly\|Red back with black rib bars and dots]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-chrome-red-back-shad-stripe\|Red-brown back]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-blue-back-yellow-stripe-pearl\|Sexy Shad]] | 2 | high |
| [[strike-king-kvd-2-5-squarebill-chartreuse-red-gill\|Solid bright chartreuse-yellow body with scale pattern]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-ghost-pearl-purple-sheen\|Translucent pearl/gray body with violet sheen and yellow wash near gill]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-white-black-speckle-red-gill\|White body with fine black speckle on back]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-pearl-sheen-yellow-stripe-white\|White-pearl body with blue/violet sheen]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-black-green-ribs\|Wicked Firetiger]] | 1 | high |
| [[strike-king-kvd-2-5-squarebill-yellow-perch-orange-spot\|Yellow-olive back with dark vertical perch bars and scale pattern]] | 1 | medium |
| [[strike-king-kvd-2-5-squarebill-orange-yellow-tiger\|Yellow-orange body with black tiger-stripe ribs and scale pattern]] | 2 | medium |

> [!methodology-and-sources]- Sources
> - https://www.tacklewarehouse.com/Strike_King_KVD_25_HC_Squarebill_Silent_Crankbait/descpage-SKKVD25.html
> - Color chart: https://www.tacklewarehouse.com/Strike_King_KVD_25_HC_Squarebill_Silent_Crankbait/descpage-SKKVD25.html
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

2. **[[strike-king-kvd-1-5-hard-knock-squarebill|Strike King KVD 1.5 Hard Knock Squarebill]]**
   - *Connection*: Sibling model in this inventory; compare action, depth and size.

3. **[[moc-brand-strike-king|Strike King brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

4. **[[moc-category-crankbait|Crankbaits]]**
   - *Connection*: How this bait fits next to other crankbaits.

