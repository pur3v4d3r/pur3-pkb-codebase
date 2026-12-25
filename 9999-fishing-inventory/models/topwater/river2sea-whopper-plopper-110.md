---
type: fishing-lure-model
tags:
- fishing/lure-model
- fishing/topwater/plopper
- fishing/brand/river2sea
aliases:
- River2Sea Whopper Plopper 110
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-category-topwater]]'
link-related:
- '[[moc-brand-river2sea]]'
model_slug: river2sea-whopper-plopper-110
brand: River2Sea
model: Whopper Plopper 110
size_label: '110'
category: topwater
subcategory: plopper
colorways_in_inventory: 7
total_quantity: 7
length_in: 4.375
weight_oz: 1
seasons:
- pre-spawn
- spawn
- post-spawn
- summer
- fall
clarities:
- clear
- stained
- muddy
- tannic
cover:
- shallow-grass
- submerged-grass
- lily-pads
- docks
- laydowns
- points
- flats
- open-water
depth_mode: surface
regional_fit_tannic: strong
regional_fit_stained: good
regional_fit_clear: good
---
# River2Sea Whopper Plopper 110

> [!abstract] Overview
> The 110 is the big Whopper Plopper: 4 3/8 in and one ounce per retailer listings, with a deep gurgle, wide wake and lots of surface disturbance. Reach for it when you want big bass, long casts, or shallow-water search where finesse is a waste. It fills the slot of a large buzzbait: cover a lot of water fast and force reaction strikes. In this inventory the 110s are Chrome Black (matched to the chart), Loon, Perch, I Know It, Powder and Bone, plus one pearl-cream candidate. Specs are retailer-sourced; the hook size is disputed between retailers (#2 vs #4), and only #2 from one named retailer is recorded.

[**Inventory**:: 7 colorways, 7 lures]

<!-- VISUALS-START -->
## Visual summary

### Spec card

```text
┌──────────────────────────────────────────────────────────────┐
│ SPEC CARD                                                    │
├──────────────────────────────────────────────────────────────┤
│ Type          plopper                                        │
│ Length        4.375 in                                       │
│ Weight        1 oz                                           │
│ Buoyancy      unknown                                        │
│ Seasons       ● pre-spawn ● spawn ● post-spawn ● summer ●    │
│               fall ○ winter                                  │
│ Water         ● tannic ● stained ● muddy ● clear             │
│ In my box     7 lures, 7 colorways                           │
└──────────────────────────────────────────────────────────────┘
```

### Colors I carry

```chart
type: bar
labels: ["bone-white", "black-blue", "chrome-flash", "perch-firetiger", "shad-natural", "chartreuse-bright"]
series:
  - title: "Lures"
    data: [2, 1, 1, 1, 1, 1]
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
| length_in | 4.375 | retailer | [source](https://www.fishermanswarehouse.com/www/site/web/product/river2sea-whopper-plopper-110/127513) |
| weight_oz | 1 | retailer | [source](https://www.fishermanswarehouse.com/www/site/web/product/river2sea-whopper-plopper-110/127513) |
| hook_size | #2 | retailer | [source](https://www.modernoutdoortackle.com/whopper-plopper-110.html) |

## How it works

A floating hollow two-piece body with a molded rear tail on a wire axle. The mass lets it launch farther than the 75 and 90 and push a larger bow wave. General practice: the larger tail moves more water, so the sound is a lower, deeper gurgle, and the heavier body needs a little more retrieve speed to plane but then holds the surface across a very wide range of speeds, including a slow crawl. It can run slightly nose-down at slow speeds, so lift the rod tip. The big tail resists bending unless you slam it into rock. On long casts it lands with an audible smack, which can call fish or spook them in very clear water.

## Conditions and forage

General practice: the 110 shines when bass feed on larger forage (4-6 in shad, bluegill) and when big females are in the shallows in spring and post-spawn. It is the best choice in stained or muddy water because sound and silhouette work when visibility is limited, and in warm water from the 70s up through summer evenings and nights. In clear, calm, bright-sun conditions it can overwhelm fish, so drop to the 90 or 75. Powder or Bone suit low light and shad schools, Chrome Black or I Know It suit bright clear days, Loon and dark patterns suit night and stained water, Perch suits spawn beds.

| Tactic profile | |
|---|---|
| Water clarity | clear, stained, muddy, tannic |
| Season | pre-spawn, spawn, post-spawn, summer, fall |
| Cover | shallow-grass, submerged-grass, lily-pads, docks, laydowns, points, flats, open-water |
| Forage | shad, bluegill, large shiners, gizzard shad |
| Target species | largemouth bass, smallmouth bass, pike |

## Cover tactics

A search bait for shallow flats, grass tops, lily pad fields, wood, docks and points. In thick hydrilla the one-ounce body helps keep the prop above the stalks; in pads fish it across the tops and along edges. Cast long and reel immediately so the prop engages as soon as it lands. Around laydowns and stumps, run it right past the cover and pause at the thickest part. It fails in dense matted vegetation (the tail fouls), in tight areas where the large trebles snag, and in heavy current where it washes out of the zone.

## Retrieves

### Wake and burn
[**Retrieve-Wake-and-burn**:: Cast long, start reeling at once, and hold a steady speed that keeps a visible wake; this is the default.]

*When:* Covering water, big fish, low light

### Slow crawl
[**Retrieve-Slow-crawl**:: Reel very slowly with the rod tip high so the tail barely turns; bites come as a quiet slurp.]

*When:* Cool-water or post-front mornings

### Pause at the cover
[**Retrieve-Pause-at-the-cover**:: Reel to the cover edge, stop for 2-3 seconds, then resume; the sudden silence is the trigger.]

*When:* Docks, laydowns and pad edges

## Gear and knots

[**Line**:: 30-50 lb braid]
[**Rod**:: 7'3"-7'11" medium-heavy to heavy, fast]
[**Reel ratio**:: 6.3:1-7.4:1]
[**Knot**:: Loop knot or Palomar with snap]

General practice: a 7'3"-7'11" medium-heavy to heavy rod with a fast tip, 30-50 lb braid and a 6.3:1-7.4:1 reel handle the one-ounce body and large hooks. A loop knot or snap lets the bait swing; tight knots can quiet the head. Keep the rod low on the retrieve to stop the bait pulling skyward, and set the hook after the fish turns.

## Hardware and tuning

Retail text lists two #2 trebles (another source says #4; verify on your own bait). The line tie is on the nose, the front treble hangs beneath the belly and the rear off the tail. General practice: if it rides crooked or rolls, bend the line tie a hair away from the lean; straighten the tail shaft if it stalls; a sturdier #2 improves hooking on 4+ lb bass but can slow the tail slightly, so test boatside.

## Role in my tackle box

| Fact | Value |
|---|---|
| Owned | 7 colorways, 7 lures |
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

Versus the 90 and 75: the 110 is bigger and heavier (1 oz vs about 1/2 oz) and casts farther with a deeper, louder note and a larger bow wave; best on big water, heavy cover and big bass. The 90 is the everyday size and the 75 the finesse option on pressured water. In this inventory the 110 set leans toward bone/white and chrome finishes for shad forage, with Loon and Perch for contrast.

## If this one is not working: closest substitutes in my box

| Substitute | Why (from recorded specs and tactics) | Lures |
|---|---|---|
| [[river2sea-whopper-plopper-90\|River2Sea Whopper Plopper 90]] | same type (topwater); same subtype (plopper); shared cover: docks, flats, laydowns, lily-pads; shared forage: bluegill, shad; shared season: fall, post-spawn, summer; shared clarity: clear, stained, tannic | 9 |
| [[river2sea-whopper-plopper-75\|River2Sea Whopper Plopper 75]] | same type (topwater); same subtype (plopper); shared cover: docks, flats, open-water, points; shared season: fall, post-spawn, summer; shared clarity: clear, stained | 3 |
| [[rebel-pop-r\|Rebel Pop-R (P60) 2.5]] | same type (topwater); shared cover: docks, flats, laydowns, lily-pads; shared season: fall, post-spawn, pre-spawn, spawn; shared clarity: clear, stained | 9 |

*Computed: ranking blends a text-similarity score (bge-m3, a local embedding model) with overlap of recorded depth, buoyancy, sound and tactics. Only the structured overlaps are listed as reasons. A starting point, not a fishing guarantee.*

## Field notes

<!-- AI-DEPTH-START -->
**Problem: Nose-diving.** The heavy body may run nose-down during slow retrieves. Lift the rod tip to keep the lure on the surface. If it persists, check the line tie alignment.

**Problem: Crooked running.** If the bait rolls or leans, bend the nose line tie slightly away from the lean direction. Straighten the rear tail shaft if it stalls during the retrieve. Test adjustments in calm water before casting.

**Problem: Hook penetration.** Stock trebles may bend on large bass. Upgrading to sturdier hooks improves hooking efficiency but can slow the tail action slightly. Verify hook size compatibility and test boatside for balance changes.

**FAQ: Retrieve speed?** Use a steady burn with pauses during blowups. The heavy body requires moderate speed to plane initially but holds surface position across a wide range, including slow crawls. Adjust pace based on water clarity and fish activity.

**FAQ: Line choice?** Pair with thirty to fifty pound braid for long casts and durability. Use a loop knot or Palomar with a snap to maintain action. Braid helps transmit subtle vibrations and supports the heavy lure weight effectively.

**pre-spawn.** Target bass holding near points and flats as they move shallow. Cast long to cover water quickly. Use a steady burn with pauses on blowups to trigger reaction strikes. The heavy body pushes a large bow wave, drawing attention from fish in clear or stained water.

**spawn.** Fish around docks and laydowns where bass guard nests. Keep the lure moving with a steady retrieve to avoid snagging grass. Pause briefly on blowups to let fish commit. The loud surface disturbance can spook wary fish, so cast beyond cover and work back slowly.

**post-spawn.** Bass feed aggressively on shad and bluegill near shallow grass and lily pads. Throw long casts to open water or edges of cover. Maintain a steady burn with occasional pauses. The lure’s size mimics large forage, appealing to hungry post-spawn bass in muddy or tannic conditions.

**summer.** Focus on submerged grass and open water during low-light hours. Retrieve steadily with pauses on blowups to trigger strikes from lethargic bass. The heavy body holds surface plane even at slower speeds. Lift the rod tip if it runs nose-down in calm water.

**fall.** Target schools of bass feeding on gizzard shad and large shiners near points and flats. Cast long to cover water efficiently. Use a steady burn with pauses on blowups. The loud gurgle draws fish from deeper water, especially in stained or muddy conditions.

**When not to throw it.** *(general practice)* Avoid using this lure in very clear water during midday when bass are pressured. The loud surface noise can spook fish rather than attract them. Also skip it in heavy cover where the large tail may snag easily. Stick to slower, quieter presentations if fish are wary.

> [!methodology-and-sources]- How this section was made
> Drafted by a local model (qwen3.6:27b) from this note's own recorded fields, then fact-checked by a second model (gemma3:27b-it-qat). Entries marked general practice are generic technique, not facts about this specific lure.

<!-- AI-DEPTH-END -->

## Colorways in inventory

| Colorway | Qty | Confidence |
|---|---|---|
| [[river2sea-whopper-plopper-110-yellow-red-gill\|Bone]] | 1 | high |
| [[river2sea-whopper-plopper-110-chrome-black-back\|Chrome Black]] | 1 | high |
| [[river2sea-whopper-plopper-110-white-blue-back-chartreuse-stripe\|I Know It]] | 1 | high |
| [[river2sea-whopper-plopper-110-black-white-scale\|Loon]] | 1 | high |
| [[river2sea-whopper-plopper-110-pearl-cream-white\|Pearlescent cream-white body with faint pale-yellow tint]] | 1 | medium |
| [[river2sea-whopper-plopper-110-perch-green-orange-fin\|Perch]] | 1 | high |
| [[river2sea-whopper-plopper-110-solid-white\|Powder]] | 1 | high |

> [!methodology-and-sources]- Sources
> - https://www.fishermanswarehouse.com/www/site/web/product/river2sea-whopper-plopper-110/127513
> - https://www.modernoutdoortackle.com/whopper-plopper-110.html
> - Color chart: https://www.fishermanswarehouse.com/www/site/web/product/river2sea-whopper-plopper-110/127513
> Researched 2026-12-20 (claude-session4-research-agent).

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

1. **[[moc-brand-river2sea|River2Sea brand map]]**
   - *Connection*: Every model and colorway from this maker in the inventory.

2. **[[moc-category-topwater|Topwater Baits]]**
   - *Connection*: How this bait fits next to other topwater baits.

3. **[[moc-color-bone-white|Bone / White]]**
   - *Connection*: Dominant color family among these colorways.

4. **[[moc-color-black-blue|Black / Blue]]**
   - *Connection*: Dominant color family among these colorways.

