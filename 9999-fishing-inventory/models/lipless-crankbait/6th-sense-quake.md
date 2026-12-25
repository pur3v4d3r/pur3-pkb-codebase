---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/lipless-crankbait/lipless
- fishing/brand/6th-sense
aliases:
- 6th Sense Quake Lipless Crankbait
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-lipless-crankbait]]'
link-related:
- '[[moc-brand-6th-sense]]'
model_slug: 6th-sense-quake
brand: 6th Sense
model: Quake Lipless Crankbait
category: lipless-crankbait
subcategory: lipless
colorways_in_inventory: 12
total_quantity: 30
buoyancy: sinking
seasons:
- pre-spawn
- post-spawn
- summer
- fall
- winter
clarities:
- clear
- stained
cover:
- grass-edges
- submerged-grass
- flats
- points
- ledges
depth_mode: variable-countdown
regional_fit_tannic: strong
regional_fit_stained: good
regional_fit_clear: good
---
# 6th Sense Quake Lipless Crankbait

> [!abstract] Overview
> The Quake is 6th Sense's lipless crankbait line. The manufacturer describes a dual flat-back body that displaces water aggressively for strong vibration and a distinct thump. The line spans 70mm (3/8 or 5/8 oz) and 80mm (1/2, 5/8 or 7/8 oz) bodies in sinking, slow-sink and suspending versions. The twelve colorways in this inventory (chrome shads, perch, orange and pink craws, a firetiger-style perch, bluegill) are unconfirmed, and the exact size and sink variant cannot be read from the photos, so no length, weight or buoyancy is claimed here. If a stamp exists on a belly, update this record.

[**Inventory**:: 12 colorways, 30 lures]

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
│ Seasons       ● pre-spawn ○ spawn ● post-spawn ● summer ●    │
│               fall ● winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ In my box     30 lures, 12 colorways                         │
└──────────────────────────────────────────────────────────────┘
```

### Colors I carry

```chart
type: bar
labels: ["black-blue", "bluegill-green", "shad-natural", "perch-firetiger", "craw-red", "chrome-flash", "custom-specialty"]
series:
  - title: "Lures"
    data: [7, 7, 5, 5, 4, 1, 1]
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
| hook_type | black nickel treble | manufacturer | [source](https://6thsensefishing.com/products/quake-series-new-final) |
| buoyancy | sinking | retailer | [source](https://www.tacklewarehouse.com/6th_Sense_Quake_Lipless_Crankbait/descpage-6SQ70.html) |

## How it works

A lipless crankbait gets its action from the back-mounted line tie and a flat face, not a bill. The Quake's flat-back body creates a tight, high-frequency vibration you feel through the rod, and the belly-heavy body falls headfirst when you pause, so every stop is a strike opportunity. Standard-sinking models fall faster for deeper water and grass-ripping, slow-sink models spend longer in the strike zone for pressured fish, and the suspending 80 stalls at depth for cold water (sink-rate descriptions from the manufacturer's line page).

## Conditions and forage

Lipless baits are search baits. Spring, post-spawn and fall are prime, when bass follow shad around grass, flats and points. Rip it through emerging hydrilla pre-spawn, yo-yo it along ledges in summer, burn it over flats with fall shad schools, and slow-sink or suspend it for lethargic winter fish. Chrome and shad finishes suit clear water, orange or red craw and firetiger suit stained water, and perch or bluegill suit spawn banks. The manufacturer lists burning, steady, grass-ripping and yo-yo retrieves. It fails in thick mats, heavy wood and when fish are inactive and ignoring reaction baits.

| Tactic profile | |
|---|---|
| Water clarity | clear, stained |
| Season | pre-spawn, post-spawn, summer, fall, winter |
| Cover | grass-edges, submerged-grass, flats, points, ledges |
| Forage | shad |
| Target species | bass |

## Cover tactics

Fish the edges of grass: cast across the grass line and retrieve so the bait ticks the tops; when it snags, rip it free sharply, because the pop triggers bites. Over flats cast long and fish it steady or fast. On points and ledges count the bait down and yo-yo. Avoid wood and rock with many snags, since exposed trebles hang up easily. Fish often hit on the fall after a rip, so keep a firm hookset and sharp hooks.

## Retrieves

### Steady retrieve
[**Retrieve-Steady-retrieve**:: Medium speed, keeping contact with the tops of vegetation.]

*When:* Open flats, clear grass lines

### Rip and fall
[**Retrieve-Rip-and-fall**:: Reel to the grass, sweep the rod sharply to free the bait, then let it flutter down. Most strikes come on the fall.]

*When:* Submerged grass

### Yo-yo
[**Retrieve-Yo-yo**:: Lift the rod tip, let the bait fall on a semi-tight line, repeat; count down to the strike depth.]

*When:* Ledges and deeper points

### Burn
[**Retrieve-Burn**:: Fast reel just under the surface to match fleeing shad.]

*When:* Fall shad schools

## Gear and knots

[**Line**:: 12-15 lb fluorocarbon (or 15-20 lb braid with a fluoro leader for ripping grass)]
[**Rod**:: 7' medium-heavy moderate-fast rod in glass or composite]
[**Reel ratio**:: 6.x:1 to 7.x:1 baitcaster]
[**Knot**:: Loop knot or small snap]

General practice, not manufacturer guidance: a 7' medium-heavy moderate-fast rod in glass or composite to absorb head shakes so trebles stay pinned, a 6.x:1 to 7.x:1 baitcaster, and 12-15 lb fluorocarbon (or 15-20 lb braid with a fluoro leader for ripping grass). Use a loop knot or a small snap.

## Hardware and tuning

Manufacturer: black nickel trebles, 3D eyes, detailed gill plates and durable hardware. Lipless baits are not tuned like billed cranks, but check that the line tie is straight and the bait does not roll. Heavier trebles are a common upgrade for big fish in grass (general practice). Keep hooks sharp, since a lipless bait lives or dies on the hookset.

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 12 colorways, 30 lures |
| Cited depth | none, so it cannot be ranked against the other 5 lipless crankbaits |
| Buoyancy | sinking; 4 other lipless crankbaits share it |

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

The Quake is the only 6th Sense lipless in this inventory; the Snatch 70X (5/8 oz, high-pitched rattle) and Duke (55/65mm) are other lipless options in the brand's lineup. Versus the billed crankbaits here it covers water faster and works at any depth, but is less snag-resistant in wood and rock.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[13-fishing-magic-man-m65\|13 Fishing Magic Man 65]] | same type (lipless-crankbait); same subtype (lipless); shared cover: flats, grass-edges, ledges, points; shared forage: shad; shared season: fall, post-spawn, pre-spawn, summer; shared clarity: clear, stained | 3 |
| [[strike-king-red-eyed-shad\|Strike King Red Eyed Shad]] | same type (lipless-crankbait); same subtype (lipless); both sinking; shared cover: flats, grass-edges, points, submerged-grass; shared season: fall, pre-spawn, summer; shared clarity: clear, stained | 21 |
| [[lucky-craft-lv-500\|Lucky Craft LV-500 Max]] | same type (lipless-crankbait); same subtype (lipless); both sinking; shared cover: flats, grass-edges, ledges, points; shared season: fall, pre-spawn, winter; shared clarity: clear, stained | 8 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Rolling Action.** Lipless cranks roll if the line tie is misaligned. Check that the back-mounted tie sits straight relative to the flat face. If it wobbles excessively, adjust the knot or snap position until the vibration feels tight and consistent through the rod.

**Problem: Hook Failure.** *(general practice)* Black nickel trebles can dull quickly when ripping through submerged grass. Keep hooks razor-sharp to ensure solid hooksets, as this bait type relies on immediate penetration. Consider upgrading to heavier trebles if targeting large bass in heavy cover for added durability.

**Problem: Line Abrasion.** *(general practice)* Ripping through grass edges or ledges wears down standard lines fast. Use fluorocarbon leaders when fishing braid to prevent cutting the line on submerged structure. This setup maintains strength while allowing the bait to reach deeper flats and points without snapping.

**FAQ: Best Retrieve Style.** Vary your speed based on conditions. Use steady retrieves for searching, rip-and-fall motions through grass, or yo-yo techniques on ledges. The belly-heavy design ensures a headfirst fall during pauses, creating strike opportunities every time you stop the retrieve.

**FAQ: When to Fish It.** This lure works year-round in clear or stained water. Target pre-spawn and post-spawn periods, summer flats, fall points, and winter ledges. Match the retrieve speed to the forage activity, focusing on shad patterns near grass edges and submerged structure.

**pre-spawn.** Target bass holding near points and ledges as they move toward spawning flats. Use a steady retrieve or burn the bait to cover water quickly. The high-frequency vibration attracts fish in clear or stained conditions. Pause occasionally to let the belly-heavy body fall headfirst, triggering strikes from hesitant predators.

**post-spawn.** Fish follow shad along grass edges and submerged vegetation. Rip the bait through cover using a moderate-fast rod to absorb shock. A yo-yo retrieve on ledges mimics injured prey. Keep hooks sharp for solid hooksets, as lipless baits rely heavily on penetration power when bass strike aggressively.

**summer.** Bass often hold deeper near ledges or in stained water. Burn the bait fast to trigger reaction strikes from lethargic fish. Use a steady retrieve through grass edges, pausing briefly to let the lure sink. The tight vibration helps locate scattered bass without needing precise depth control.

**fall.** As water cools, target shad congregating near flats and points. A rip-and-fall retrieve through grass imitates fleeing baitfish. Yo-yo the lure on ledges to keep it in the strike zone longer. The black nickel trebles provide durability when fishing heavy cover during this active feeding period.

**winter.** Slow down retrieves significantly in cold water. Use a suspending model if available to hold depth near ledges or points. A subtle yo-yo motion keeps the bait moving without spooking pressured fish. The headfirst fall during pauses is critical for triggering bites when bass are less active.

**When not to throw it.** *(general practice)* Avoid using this lure in extremely shallow, clear water where its vibration and flash may spook wary bass. It is less effective in heavy timber or thick brush where snagging is frequent. Do not use when targeting species other than bass, as the action and size are optimized specifically for largemouth behavior.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## All catalog colorways

> [!example]- 5 colorways listed by the retailer (0 marked as in my box)
> Reference thumbnails from the retailer's colorway list (private, local files; source page linked below). An 'in my box' tag means a confirmed colorway of mine has the same name.
>
> | | | | |
> |---|---|---|---|
> | ![[catalog-6th-sense-quake-01-70mm-3-8oz.webp\|110]]<br>70mm (3/8oz.) | ![[catalog-6th-sense-quake-02-70mm-5-8oz.webp\|110]]<br>70mm (5/8oz.) | ![[catalog-6th-sense-quake-03-80mm-1-2oz.webp\|110]]<br>80mm (1/2oz.) | ![[catalog-6th-sense-quake-04-80mm-5-8oz.webp\|110]]<br>80mm (5/8oz.) |
> | ![[catalog-6th-sense-quake-05-80mm-7-8oz.webp\|110]]<br>80mm (7/8oz.) |  |  |  |

### Best fits by water type (name-based, general practice)

| Water | Colorways (strongest first) |
|---|---|
| tannic | - |
| stained | - |
| clear | - |

*Family is inferred from each colorway name by keyword rules, then rated for each water type with the same rule table used for my own lures (see [[guide-north-florida-water-types|North Florida water types]]). It is not a popularity ranking: no sales or catch data is used. Source: [retailer page](https://6thsensefishing.com/products/quake-series-new-final).*

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[6th-sense-quake-pearl-perch-bars-orange-belly\|4K Bluegill]] | 7 | high |
| [[6th-sense-quake-black-back-chrome\|black back chrome]] | 5 | medium |
| [[6th-sense-quake-blue-back-chrome-hex-scale\|blue back chrome hex scale]] | 1 | medium |
| [[6th-sense-quake-bright-orange-craw-black-bars\|Boiled Crawfish]] | 3 | high |
| [[6th-sense-quake-dark-red-craw\|dark red craw]] | 1 | medium |
| [[6th-sense-quake-gold-yellow-perch-bars\|gold yellow perch bars]] | 1 | medium |
| [[6th-sense-quake-holographic-olive-back-chrome\|holographic olive back chrome]] | 1 | medium |
| [[6th-sense-quake-blue-gray-back-yellow-stripe-chrome\|Live Shiner]] | 1 | high |
| [[6th-sense-quake-green-back-yellow-perch-firetiger\|Mud Gill]] | 4 | high |
| [[6th-sense-quake-pearl-shad-gold-back-blue-tail\|pearl shad gold back blue tail]] | 4 | medium |
| [[6th-sense-quake-pink-craw-black-bars\|pink craw black bars]] | 1 | medium |
| [[6th-sense-quake-blue-back-chrome-orange-belly\|Shad Surge]] | 1 | high |

> [!methodology-and-sources]- Sources
> - https://6thsensefishing.com/products/quake-series-new-final
> - https://www.tacklewarehouse.com/6th_Sense_Quake_Lipless_Crankbait/descpage-6SQ70.html
> Researched 2026-12-20 (research-agent-session-4).

## Techniques for this bait

- [[tech-lipless-crankbait|Lipless Crankbait / Rattle Trap]]

## My notes

<!-- USER-NOTES-START -->

<!-- USER-NOTES-END -->

---

# Related Topics for PKB Expansion

1. **[[moc-brand-6th-sense|6th Sense brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

2. **[[moc-category-lipless-crankbait|Lipless Crankbaits]]**
   - *Connection*: How this bait fits next to other lipless crankbaits.

3. **[[moc-color-black-blue|Black / Blue]]**
   - *Connection*: Dominant color family among these colorways.

4. **[[moc-color-craw-red|Craw / Red]]**
   - *Connection*: Dominant color family among these colorways.

