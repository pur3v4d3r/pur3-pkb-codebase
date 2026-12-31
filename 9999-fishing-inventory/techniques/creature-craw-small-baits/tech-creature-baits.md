---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/creature-craw-small-baits
- fishing/bass
- fishing/soft-plastic
aliases:
- Creature Baits
- creature bait
- Brush Hog style
- flipping creature
- Rage Bug style
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-creature-craw-small-baits]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-flipping]]'
- '[[tech-pitching]]'
- '[[tech-punching]]'
technique_slug: creature-baits
family: creature-craw-small-baits
flagship: false
seasons:
- pre-spawn
- spawn
clarities: []
depth_min_ft: null
depth_max_ft: null
cover:
- grass-edges
- lily-pads
- docks
- submerged-grass
forage:
- crawfish
target_species:
- largemouth bass
bait_classes:
- creature-bait
model_categories:
- soft-plastic
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 144
ai_claim_count: 15
source_count: 17
filter_season: pre-spawn
filter_clarity: stained
---
# Creature Baits

> [!abstract] Overview
> Creature baits are bulky soft plastics with claws, legs, wings or tails that do not copy one animal, rigged Texas-style for flipping and pitching, on Carolina rigs, or as jig trailers. They are most associated with shallow heavy cover, especially around the spawn and in cold-front conditions, and benefit from heavy gear and a pegged weight.
> Part of [[moc-technique-creature-craw-small-baits|the Creature, Craw and Small Baits family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Creature Baits]
[**Family**:: Creature, Craw and Small Baits]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 144]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-spawn|spawn]]
> - cover: grass-edges, lily-pads, docks, submerged-grass
> - forage: crawfish

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ● spawn ○ post-spawn ○ summer ○    │
│               fall ○ winter                                  │
│ Water         ○ tannic ○ stained ○ muddy ○ clear             │
│ Cover         grass-edges, lily-pads, docks, submerged-grass │
│ Forage        crawfish                                       │
└──────────────────────────────────────────────────────────────┘
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Bass are in heavy cover like lily pads or grass"| A0["Use flipping or pitching to get the rig in quietly and accurately"]
  Q -->|"Bass are suspended in the water column"| A1["Count the lure down to a specific depth and swim it back steadily"]
  Q -->|"Bass are following the bait but not striking"| A2["Stop the drag to make the bait stationary and trigger a strike"]
  Q -->|"Bass are buried under thick grass mats"| A3["Punch the bait through the mat ceiling to reach shaded water"]
  Q -->|"Bass are in shallow cover during the spawn"| A4["Flip plastic worms or crawfish imitations into thick cover"]
```

*AI-drawn from this note's claims and checked by a second model.*

### Is today a match?

```meta-bind
INPUT[select(option(pre-spawn), option(spawn), option(post-spawn), option(summer), option(fall), option(winter), title(Season)):filter_season]
```

```meta-bind
INPUT[select(option(tannic), option(stained), option(muddy), option(clear), title(Water)):filter_clarity]
```

```dataviewjs
const c = dv.current();
const has = (a, v) => Array.from(a || []).includes(v);
const s = has(c.seasons, c.filter_season), w = has(c.clarities, c.filter_clarity);
dv.paragraph(`Season ${c.filter_season}: **${s ? "listed" : "not listed"}** | Water ${c.filter_clarity}: **${w ? "listed" : "not listed"}** for this technique.`);
```

### Lures I own for it

```dataviewjs
const cats = Array.from(dv.current().model_categories || []);
const models = dv.pages("#fishing/lure-model").where(p => cats.includes(p.subcategory) || cats.includes(p.category));
if (!models.length) dv.paragraph("No photographed models for this technique yet.");
else dv.table(["Model", "Lures", "Depth ft", "Buoyancy"], models.sort(p => p.total_quantity, "desc").map(p =>
  [p.file.link, p.total_quantity, `${p.depth_min_ft ?? "?"}-${p.depth_max_ft ?? "?"}`, p.buoyancy]));
```
<!-- VISUALS-END -->

## Rigging and setup

- Their unusual design suits pressured water where bass are conditioned to worms and lizards. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5090/guide-soft-baits-bass-love)
- Brush Hogs are bulky baits with tails, wings and arms for lots of motion and water movement. [tacklewarehouse.com](https://www.tacklewarehouse.com/Zoom_Brush_Hogs/descpage-ZBBH.html)
- Retailer calls them premier flip baits; also used on Carolina rigs and anywhere you would use a lizard. [tacklewarehouse.com](https://www.tacklewarehouse.com/Zoom_Brush_Hogs/descpage-ZBBH.html)
- Can be a jig trailer, whole or cut down. [tacklewarehouse.com](https://www.tacklewarehouse.com/Zoom_Brush_Hogs/descpage-ZBBH.html)
- Rage Bug: streamlined body slips in and out of tiny holes in cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/Strike_King_Rage_Bug/descpage-RGBUG.html)
- Flipping rig = conical (typically pegged) weight and a medium-to-heavy hook; creature baits among the baits listed. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-patterns-techniques.html)
- Peg the weight when Texas-rigging flip baits so bait and weight stay together. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Ringed offset EWG bent-shank worm hooks for creature baits. [themeateater.com](https://themeateater.com/fish/bass/video-how-to-flip-and-pitch-creature-baits)
- Rig the hook point level with the top of the bait, straight down the middle. [themeateater.com](https://themeateater.com/fish/bass/video-how-to-flip-and-pitch-creature-baits)
- On a Carolina rig use an EWG hook for creature baits. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/carolina-rig-fishing-for-bass)
- Creature baits like the Zoom Brush Hog feature legs, tails, and flippers and are effective soft plastics for flipping. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- When using soft plastic trailers, the hook must be exposed all the way to the head with a keeper to prevent the trailer from covering the point. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- A creature bait should be combined with a 1/2-ounce or heavier jig to ensure the combo sinks properly. (1/2 ounce) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- After driving the hook through the bottom rear, the point is skin hooked on the top of the bait's body. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- The standard Texas rig consists of a bullet weight and an EWG hook with a soft plastic rigged onto the hook to make it weedless. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Adding a small rubber peg or bobber stopper above the bullet weight helps keep the weight and bait in contact to reduce weeds on the line. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- The author prefers an unpegged Texas rig in most scenarios to maximize the action of the soft plastic. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- To assemble the rig, thread the bullet weight onto the line and then tie the line to the hook using a Palomar knot. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Using a bobber stopper above the bullet weight keeps the rig together for easier passage through grass holes but reduces bait action. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Avoid using a bobber stopper in younger, emergent grasses to maximize bait action and prevent reeling in too many weeds. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- A bobber stopper may be necessary in thick summer grass to help the bait pass through holes and reach the bottom where bass lie. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- A Zoom Baby Brush Hog creature bait is effective for enticing bass holding tight to tree limbs in early summer. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- A 7-inch Berkley PowerBait Power Worm is suitable for fishing in younger, emergent grasses where tail action drives bass to strike. (7 inch) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- A 3/0 Berkley Fusion19 Superline EWG hook is a reliable choice for Texas rigging due to its sharpness and durability. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- The hook point should be rigged level with the top of the bait and straight down the middle to prevent corkscrewing. [themeateater.com](https://themeateater.com/fish/bass/video-how-to-flip-and-pitch-creature-baits)
- Texas rigging a worm involves using a worm hook and a bullet weight placed directly at the worm's nose for a uniform profile. [1source.basspro.com](https://1source.basspro.com/index.php/component/k2/238-fishing-tackle/887-soft-baits-for-bass)
- Tubes between 3 and 5 inches are most often rigged with a tube jig inserted into the bait's body. (3 to 5 inches) [1source.basspro.com](https://1source.basspro.com/index.php/component/k2/238-fishing-tackle/887-soft-baits-for-bass)
- The weight must be pegged to the line using a bobber stopper or plastic T-peg insert. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- A snell knot is used to attach a stout 3/0 or 4/0 flipping hook to the line. (3/0 or 4/0 hook_size) [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- A weedless Texas or Carolina rig is recommended for using plastic worms in Florida lakes with heavy plant cover. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Jerk worms are rigged without sinkers for use in dense underwater vegetation. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- The creature bait is rigged Texas-style for punching through thick vegetation. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Creature baits are recommended to be rigged Texas-style when fishing artificial fish attractors. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Creature baits are commonly used on punching rigs with heavy tungsten weights and straight-shank hooks. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Creature baits are often rigged Texas-style for pitching along hydrilla edges in Florida lakes. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Compact creature baits are rigged on 1 to 1.5 ounces of tungsten weights for punching through vegetation. (1-1.5 oz) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- For punching, use a compact bait pegged tight to the weight to navigate through dense vegetation. (1-1.5 oz) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - The unique design of creatures makes them a great option for fishing high pressure waters where bass might have become conditioned to more popular baits like worms and lizards. (1source.basspro.com)
> - The Zoom Brush Hogs are big, bulky baits with tails, wings and arms for lots of motion and water movement. (tacklewarehouse.com)
> - these are premier flip baits and a lot of anglers use them on Carolina rigs or anywhere you would use a lizard (tacklewarehouse.com)
> - You can also try them as jig trailers, either whole or cut down for a really big presentation (tacklewarehouse.com)
> - its streamlined body allows it to slip in and out of tiny holes in cover (tacklewarehouse.com)
> - Consisting of a conical shaped weight (typically pegged) and a medium-to-heavy gauge hook (tacklewarehouse.com)
> - Most anglers will peg the weight when Texas-rigging their flip baits so the bait and the weight will not end up on different sides of a branch (tacklewarehouse.com)
> - ringed offset extra-wide gap bent shank worm hooks for my creature baits (themeateater.com)
> - Make sure to rig the hook point level with the top of the bait and straight down the middle (themeateater.com)
> - Use an offset worm hook for thin baits like finesse worms; switch to EWG for grubs or creature baits. (fieldandstream.com)
> - the whole new crop of 'creature baits' like the Zoom Brush Hog and other soft plastics that feature legs and tails and flippers are very effective as well. (tacklewarehouse.com)
> - you need to make sure the hook is exposed all the way to the head and there is a good 'keeper' or collar to keep the plastic trailer up on the shank of the hook. (tacklewarehouse.com)
> - Combine the creature bait with a 1/2-ounce or heavier jig; the creature bait will overpower a lighter jig causing the combo to hardly sink (mysterytacklebox.com)
> - The hook point is driven through the bottom rear of the bait and then skin hooked on the top of its body. (mysterytacklebox.com)
> - The standard Texas rig consists of a bullet weight and an EWG hook with a soft plastic rigged onto the hook to make it weedless. (outdoorlife.com)
> - sometimes it can help to add a small rubber peg, also known as a bobber stopper, on the line above the bullet weight to keep the weight and bait in contact to reduce the amount of weeds that could get stuck on your line (outdoorlife.com)
> - In most scenarios, however, I prefer to go with an unpegged Texas rig to maximize the action of my soft plastic. (outdoorlife.com)
> - Thread your bullet weight onto your line. Then, using a Palomar knot , tie your line to the Texas rig hook. (outdoorlife.com)
> - Putting a bobber stopper above your bullet weight can keep the entire rig together, allowing it to slip in and out of holes in the grass more easily. The downside is that you don’t get nearly as much action from your soft plastic. (outdoorlife.com)
> - I wouldn’t recommend using a bobber stopper when you’re fishing younger, emergent grasses. You’ll see much more benefit having the increased action in your bait and you shouldn’t reel back too many weeds. (outdoorlife.com)
> - But as the summer wanes on and the grass gets thicker, a bobber stopper might be necessary to get your bait through the holes in the grass and to the bottom where the bass lie in wait. (outdoorlife.com)
> - When fishing around laydowns in the early summer, I often find myself reaching for some type of creature bait like a Zoom Baby Brush Hog . The Baby Brush Hog offers just enough action to entice bass holding tight to the tree limbs into biting. (outdoorlife.com)
> - When fishing in younger, emergent grasses, I tend to rig up a 7-inch Berkley PowerBait Power Worm . The action in the tail is unbeatable, and when I put on a smaller bullet weight, this worm dances through the water column just above the grass and drives bass nuts. (outdoorlife.com)
> - My choice is almost always a 3/0 Berkley Fusion19 Superline EWG Hook . These hooks are sharp and have never let me down. (outdoorlife.com)
> - Make sure to rig the hook point level with the top of the bait and straight down the middle so it doesn’t corkscrew coming through the water. (themeateater.com)
> - Texas rigging a worm requires a worm hook and a bullet weight placed directly at the worm's nose, which gives the presentation a uniform profile. (1source.basspro.com)
> - Tubes between 3 to 5 inches are most often rigged with tube jig inserted into the bait's body. (1source.basspro.com)
> - which needs to be pegged to the line using a bobber stopper or plastic T-peg insert (myfwc.com)
> - Next you will want to use a snell knot to attach a very stout 3/0 or 4/0 flipping hook (myfwc.com)
> - A weedless "Texas- or Carolina-rigged" worm is effective for fishing Florida lakes with heavy plant cover. (myfwc.com)
> - With active bass and dense underwater vegetation, "jerk worms" are an excellent bait. Rigged without sinkers, these worms are jigged rapidly over vegetation (myfwc.com)
> - When cold fronts move through, anglers should focus on punching thick mats of hyacinth, pennywort, or hydrilla with Texas-rigged creature baits. (myfwc.com)
> - When fishing these artificial trees, crankbaits or Texas-rigged worms and creature baits are recommended. (myfwc.com)
> - Punching Rigs: Heavy tungsten weights (1–2 oz), creature baits , straight-shank hooks. (fishusa.com)
> - The go-to pattern in January–March is pitching a Texas-rigged creature bait along hydrilla edges in Shingle Creek or Goblets Cove. (fishusa.com)
> - Rig compact creatures and beavers on 1–1.5 oz tungsten with 65 lb braid on a 7'6"–8' heavy rod. (fishusa.com)
> - Punch with 1–1.5 oz tungsten and a compact bait, pegged tight. (fishusa.com)

## Gear and specs

- Rage Bug is a 4 inch flipping bait designed with Denny Brauer. (4 in) [tacklewarehouse.com](https://www.tacklewarehouse.com/Strike_King_Rage_Bug/descpage-RGBUG.html)
- Flipping rods: Heavy to Extra Heavy power with Fast/Extra Fast tip. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-patterns-techniques.html)
- Line: heavy fluorocarbon 15-25 lb, or 50-65 lb braid around unforgiving cover. (15-25 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-patterns-techniques.html)
- Flipping/pitching reels should be high speed, about 6:1. (6:1 gear ratio) [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Pitching rods are slightly shorter, around 7 feet, for the underhand delivery. (7 ft) [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Pitching setup: stout pitching stick, 300-size reel, 65 lb braid. (65 lb) [themeateater.com](https://themeateater.com/fish/bass/video-how-to-flip-and-pitch-creature-baits)
- Thick fluorocarbon leader for abrasion resistance. [themeateater.com](https://themeateater.com/fish/bass/video-how-to-flip-and-pitch-creature-baits)
- 1 oz tungsten bullet sinker with a bobber stop in front. (1 oz) [themeateater.com](https://themeateater.com/fish/bass/video-how-to-flip-and-pitch-creature-baits)
- Deep weed-edge variant: 3/8-3/4 oz Texas rig, 4/0 hook, craw or creature-style plastic. (3/8-3/4 oz) [si.com](https://www.si.com/onsi/fishing/bass-fishing/texas-rigged-soft-plastic-lure-weedline-summer-bass-fishing)
- Flipping rods are generally stout and designed to handle line in the 20 to 30 pound class to ensure solid hooksets and pull fish from thick cover. (20-30 pound) [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Pitching rods are typically shorter than flipping rods, with a popular range of 6 feet 8 inches to 7 feet 3 inches to facilitate the underhanded delivery. (6'8"-7'3" length) [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Fishing lines must be strong and tough, and should be frequently checked for nicks and scratches when throwing into line-damaging cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Premium hooks should be used with soft plastics, and their points must be checked regularly to ensure they are sharp and not bent. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Round bend hooks are preferred by experienced flippers because they have a wider gap than O'Shaugnessy or Sproat bend hooks. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Heavy wire hooks like the Gamakatsu Superline or Owner Extra Wide Gap Plus are recommended for extra wide gap hooks to prevent springing open. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- A long rod is advantageous for flipping because it allows reaching 8 or 9 feet from the boat without casting, enabling quieter lure entry. (8 or 9 feet) [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Creature baits typically range in size from 4 to 6 inches, though 3-inch versions exist for finesse fishing. (4 to 6 inches) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- A strong offset wide gap hook sized between 3/0 and 5/0 is required to pierce the bulky body of a creature bait. (3/0 to 5/0 hook size) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- Recommended line for this tactic is 17 to 30-pound test fluorocarbon or 50 to 65-pound braid. (17-30 / 50-65 pound test) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- Typical bullet weights for a Texas rig range from 1/8-ounce to 1/2-ounce, made of lead or tungsten. (1/8 to 1/2 ounce) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Recommended soft plastics for the Texas rig include stick baits, ribbontail worms, creature baits, or crawfish imitators. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- A low-profile baitcasting reel with a solid drag is preferred for controlling casts and fighting bass out of thick grass. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Bullet weights between 1/8-ounce and 1/2-ounce are typically used for Texas rig setups. (0.125-0.5 ounce) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- 12-pound fluorocarbon line is recommended because its slow-sinking nature helps maintain bait action as it falls through the water column. (12 pound) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- A thick fluorocarbon leader is used at the end of the braid primarily for abrasion resistance. [themeateater.com](https://themeateater.com/fish/bass/video-how-to-flip-and-pitch-creature-baits)
- Supersized worms, such as the 12-inch Squirmin' Super Worm, are considered time-honored offerings for catching large largemouth bass. (12 inches) [1source.basspro.com](https://1source.basspro.com/index.php/component/k2/238-fishing-tackle/887-soft-baits-for-bass)
- Smaller finesse worms ranging from 3 to 5 inches can be used for any bass species using a drop-shot rig or shaky-head jig. (3 to 5 inches) [1source.basspro.com](https://1source.basspro.com/index.php/component/k2/238-fishing-tackle/887-soft-baits-for-bass)
- Bass-sized tubes range from 3 to 6 inches, while trophy hunters often use larger tubes around 8 inches. (3 to 6 inches) [1source.basspro.com](https://1source.basspro.com/index.php/component/k2/238-fishing-tackle/887-soft-baits-for-bass)
- Common trailer styles for bass jigs include legs, twister tails, chunk legs, and claws. [1source.basspro.com](https://1source.basspro.com/index.php/component/k2/238-fishing-tackle/887-soft-baits-for-bass)
- A high-speed 7:1 reel is necessary to gather line quickly when punching mats. (7:1 gear_ratio) [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- The suggested line for this frog fishing setup is 50 to 65 pound test braided line. (50-65 lb) [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Tapered worm weights ranging from one-eighth to one ounce are used for rigging plastic worms. (1/8 to 1 ounce) [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- For punching creature baits in heavy cover like hyacinth mats, use 65 lb braid with 1 to 1.5 oz tungsten weights. (1-1.5 oz) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Compact creature baits are paired with 1 to 1.5 oz tungsten weights for punching through dense vegetation. (1 to 1.5 oz) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Anglers should use 65 lb braided line to handle the resistance of heavy cover. (65 lb) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Carolina-rigged soft plastics, specifically worms, lizards, and crawfish, are preferred for catching bass in deeper water. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/rodman-reservoir)
- Texas-rigged worms are an effective bait option for bass fishing in this reservoir. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/rodman-reservoir)
- One angler used a weightless Berkley PowerBait Speed Boss as a hybrid stick bait and speed craw setup. [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)
- Shane LeHew utilized a Stank Bug Craw paired with a 1/8-ounce bullet weight for his Texas rig. (1/8 ounce) [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)
- Brock Mosley fished a Yamamoto Flappin’ Hog creature bait with a 1-ounce punch weight. (1 ounce) [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)

> [!evidence]- Source wording (verbatim, verified against the page)
> - the Strike King Rage Bug was designed with the help of bass fishing legend, Denny Brauer (tacklewarehouse.com)
> - somewhere between Heavy to Extra Heavy in power with a Fast or Extra Fast tip (tacklewarehouse.com)
> - anglers default to heavier fluorocarbon ranging from 15-25lbs in most cases, and braided line from 50-65lbs when fish are hunkering down around unforgiving cover (tacklewarehouse.com)
> - they should be high speed, around 6:1 (tacklewarehouse.com)
> - For pitching, most anglers opt for slightly shorter rods, around 7 feet (tacklewarehouse.com)
> - I use a 300-series reel with a stout pitching stick, paired with 65-pound braid for my mainline. (themeateater.com)
> - I run a thick fluorocarbon leader mostly for abrasion resistance. (themeateater.com)
> - I also set a bobber stop in front of my 1-ounce Tungsten bullet sinker to keep the whole rig together as it punches through cover. (themeateater.com)
> - Texas-rigs utilizing a range of weights from 3/8 up to 3/4 of an ounce, with a 4/0 hook rigged with the point just slightly buried in a craw or creature-style soft plastic (si.com)
> - They are able to handle line in the 20-30 pound class, and sometimes more. This helps ensure a good solid hookset, but more importantly, it enables the angler to dig a big bass out of some tough, thick, line-cutting cover (tacklewarehouse.com)
> - For pitching, most anglers opt for slightly shorter rods, around 7 feet, 6'8"-7'3" being the popular range. The shorter length will help the underhanded delivery necessary for the technique. (tacklewarehouse.com)
> - lines for these techniques should be strong and tough and frequently checked for nicks and scratches throughout the day since you'll be throwing into line damaging cover. (tacklewarehouse.com)
> - When using soft plastic baits buy premium hooks and make sure you check the points from time to time through out the day to ensure they are sharp and haven't been bent (tacklewarehouse.com)
> - Round bend hooks have a wider gap than O'Shaugnessy or Sproat bend hooks and are preferred by most experienced flippers. (tacklewarehouse.com)
> - When using extra wide gap hooks choose heavy wire hooks such as the Gamakatsu Superline or the Owner Extra Wide Gap Plus hooks to be sure the hook will not spring open (tacklewarehouse.com)
> - Now you see the advantage of the long rod; you can reach 8 or 9 feet from the boat without swinging the lure or casting which will make you more efficient in covering water and give the lure a quieter entry. (tacklewarehouse.com)
> - Creature baits range in size from 4 to 6 inches, although some lure makers are producing 3-inch versions for finesse fishing (mysterytacklebox.com)
> - A strong offset wide gap hook ranging in size from 3/0 to 5/0 is required for piercing through the bulky body of a freak bait. (mysterytacklebox.com)
> - filled with 17- to 30-pound test fluorocarbon or 50- to 65-pound braid. (mysterytacklebox.com)
> - Typically a lead or tungsten bullet weight from ⅛-ounce to ½-ounce. (outdoorlife.com)
> - I recommend using a stick bait, a ribbontail worm, a creature bait, or a crawfish imitator. (outdoorlife.com)
> - As for the baitcasting reel, I prefer a low-profile reel with a solid drag. The low-profile reel gives me even more control when I’m casting or pitching the Texas rig in and around the grass. (outdoorlife.com)
> - Typically, I stay within ⅛-ounce to ½-ounce for my bullet weights. (outdoorlife.com)
> - look no further than 12-pound Sunline Super FC Sniper Fluorocarbon Line . The fluorocarbon line will be the best option for your Texas rig as the line is slow sinking in and of itself, helping the action of your bait as it falls through the water column. (outdoorlife.com)
> - At the end of that, I run a thick fluorocarbon leader mostly for abrasion resistance. (themeateater.com)
> - Supersized worms like Bass Pro Shops 12" Squirmin' Super Worm are time-honored lunker largemouth offerings. (1source.basspro.com)
> - Smaller finesse worms from 3 to 5 inches can be used for any bass species using a drop-shot rig or shaky-head jig . (1source.basspro.com)
> - Bass sized tubes range from 3 to 6 inches; trophy hunters will use larger tubes, often around 8 inches. (1source.basspro.com)
> - most feature legs, twister tails, chunk legs or claws for action. (1source.basspro.com)
> - A high speed 7:1 Bass Pro Shops Pro Qualifier Reel or something similar is necessary to gather in line quickly (myfwc.com)
> - I like a seven-foot four-inch, medium-heavy to heavy action rod with a high speed reel loaded with 50 to 65 lb braided line for frog fishing. (myfwc.com)
> - be sure to have both light and dark colors available, as well as several sizes of tapered worm weights from 1/8 to ounce. (myfwc.com)
> - Punch hyacinth mats with 1–1.5 oz tungsten and compact baits on 65 lb braid. (fishusa.com)
> - Compact creature baits and beavers on 1 to 1.5 oz tungsten weights punched through hyacinth, pennywort, and mixed-mat combinations are the go-to setup. (fishusa.com)
> - Use 65 lb braid and a heavy 7'6" to 8' rod — you need the power to pull fish up through the mat ceiling quickly. (fishusa.com)
> - Deep diving crank baits and Carolina-rigged soft plastics (worms, lizards, and crawfish) are preferred in the deeper water. (myfwc.com)
> - Texas-rigged worms, spinner baits and lipless crankbaits also work well, while golden shiners are the go-to for the live-bait enthusiasts. (myfwc.com)
> - John Cox’s weightless Berkley PowerBait Speed Boss (kind of a hybrid soft plastic stick bait/speed craw), to his craw with a 1/4-ounce weight (si.com)
> - to LeHew’s Stank Bug Craw with 1/8-ounce bullet, to Brock Mosley’s Yamamoto Flappin’ Hog with a 1-ounce punch weight. (si.com)
> - to Brock Mosley’s Yamamoto Flappin’ Hog with a 1-ounce punch weight. (si.com)

## Retrieve and presentation

- Tune weight and bait size to find the best rate of fall. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-patterns-techniques.html)
- Flipping and pitching are rod and line handling techniques used to effectively work shallow cover from short distances quickly and quietly. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Strike detection while flipping often relies on watching the line closely for jumping or moving, as bites may not be felt as a pull. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- During a pitch, let line out as the bait falls through the water to ensure it drops straight down rather than penduluming back toward the boat. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- The primary advantage of pitching over sidearm or overhand casting is the ability to make the lure enter the water virtually without a splash while maintaining high accuracy. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- A steady retrieve works best for Carolina-rigged creatures from spring through fall, keeping the bait crawling on the bottom. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- Selecting different bullet weight sizes allows the angler to control the bait's fall rate, either sinking slowly or rocketing to the bottom. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Without a bobber stopper, the weight sinks to the bottom while the soft plastic glides slowly, creating enticing action for bass. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Hopping the weight along the bottom causes the soft plastic to dance behind it, creating unique action that is hard to replicate with other techniques. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Jigging the rig involves sinking it into cover, lifting it out, dropping it back down, and repeating the cycle to trigger feeding responses. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Stopping the slow drag causes following bass to strike immediately as they feel compelled to eat the stationary bait. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- The hook placement in the roof of the mouth provides control during the fight and makes it difficult for the bass to shake the hook. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Grubs fished near the bottom can be retrieved with quick hops or slow-dragging along the bottom. [1source.basspro.com](https://1source.basspro.com/index.php/component/k2/238-fishing-tackle/887-soft-baits-for-bass)
- An effective presentation for suspended fish involves counting the lure down to a specific depth and swimming it back with a steady retrieve. [1source.basspro.com](https://1source.basspro.com/index.php/component/k2/238-fishing-tackle/887-soft-baits-for-bass)
- To create strikes in open water or under overhangs, the angler uses a technique to walk the frog. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Plastic worms are worked slowly along the bottom or through cover by raising the rod tip a few feet and letting the worm sink. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Anglers should keep the line fairly tight to feel the strike, which is typically a light tap on the worm. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Jerk worms are worked by jigging rapidly over vegetation with brief pauses to allow the worm to sink slowly. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- An instant hookset is recommended when fishing jerk worms because bass hit these baits hard. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Anglers should cover lots of area first, then slow down to fish a general area thoroughly once a few fish are caught. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- The goal is to punch the bait through the mat ceiling to reach the shaded water beneath where fish wait. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Many bites occur on the initial drop through the mat ceiling, requiring immediate rod movement on resistance. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Let a creature bait soak in dark spots like root balls, laydowns, or reed clumps when the sun is high. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Many bites occur during the initial drop of the bait, so anglers must be ready to strike immediately. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - play around with weight and bait size to find the optimal rate-of-fall. (tacklewarehouse.com)
> - Flipping and pitching are rod and line handling techniques that enable the angler to effectively and efficiently work shallow cover from short distances. When applied properly the techniques are very fast and quiet (tacklewarehouse.com)
> - Watch your line closely; sometimes the only indication you'll have that you've been bit is the line jumping or moving. Shake or hop the lure for a second or two and repeat. (tacklewarehouse.com)
> - Let line out as the bait falls through the water so it will drop straight down instead of penduluming back toward you. Reel in until the lure is about equal with the reel and pitch again. (tacklewarehouse.com)
> - The advantage of this technique over sidearm or overhand casting is that you can learn to make the lure enter the water virtually without a splash, and your accuracy can be fantastic. (tacklewarehouse.com)
> - A steady retrieve works best for Carolina-rigged creatures from spring through fall. It’s always better to keep it crawling on the bottom (mysterytacklebox.com)
> - With the ability to select any size bullet weight, you have all of the power to have your soft plastic slowly sink through the water column, or have it rocket to the bottom. (outdoorlife.com)
> - Without a bobber stopper, on a slack line, your bullet weight will sink to the bottom, but your soft plastic will slowly glide towards the bottom while enticing hungry bass into biting. (outdoorlife.com)
> - As you hop the weight along, the soft plastic will dance behind it, leaving space between the weight and the bait, causing action in the soft plastic that’s hard to replicate using any other technique. (outdoorlife.com)
> - My favorite way to work a Texas rig is jigging it. In the same way I would work a football jig in and around cover, allowing the bait to sink down into the cover and then lifting it out, dropping it back down in, and repeating that cycle seems to trigger their predatory feeding response. (outdoorlife.com)
> - As the bass is following the slow moving rig they’re looking for an opportunity to strike, but once you stop the drag, they’ll suddenly be right on top of the bait and feel like they have to eat it. (outdoorlife.com)
> - It seems like nine out of ten times, when you set the hook with a Texas rig, the hook is buried right where you want it, in the roof of their mouth. This location allows you the most control over the bass during the fight, and once the hook is in there, it’s not easy for the bass to shake it. (outdoorlife.com)
> - Once baits have sunk to the floor retrieves can range from quick hops to slow-dragging along bottom. (1source.basspro.com)
> - An often overlooked but effective presentation for suspended fish is counting lures down to a specific depth and then swimming them back with a steady retrieve with or without occasional pauses. (1source.basspro.com)
> - With this setup I can “walk the frog” to create numerous strikes in open water, underneath overhanging trees, next to brush or under docks. (myfwc.com)
> - Most plastic worms are worked slowly along the bottom or through cover by raising the rod tip a few feet, then allowing the worm to sink. (myfwc.com)
> - The line should be kept fairly tight to feel the strike. Typically an angler will feel the bass "tap" the worm once or twice lightly. (myfwc.com)
> - Rigged without sinkers, these worms are jigged rapidly over vegetation, with brief pauses to let the worm sink slowly. (myfwc.com)
> - Bass hit these baits hard, and an instant hookset is recommended. (myfwc.com)
> - Once anglers catch a few fish in a general area, it’s time to slow down and fish the area thoroughly. (myfwc.com)
> - The goal is punching through the mat ceiling and getting your bait to the shaded water beneath — that's where the big fish wait. (fishusa.com)
> - Many bites come on the initial drop through the mat ceiling — have your rod up and ready to swing immediately on any resistance. (fishusa.com)
> - When the sun gets high, pitch to dark spots — root balls, laydowns, reed clumps — and let a creature bait soak. (fishusa.com)
> - Many bites come on the initial drop, so be ready. (fishusa.com)

## Common mistakes

- Creature baits are a vague, vast category (no single natural model). [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5090/guide-soft-baits-bass-love)
- Baits with long ribbon-like tails/arms can wrap sticks and reeds and fail to reach fish. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Soft plastic baits with long ribbon-like tails or arms can wrap around sticks and reeds, preventing them from reaching the fish. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Missed fish often occur when the trailer pulls down and covers the hook point, so the hook must remain exposed. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- When pitching, avoid allowing the line to go slack or letting the lure hit the water during the swing, as this causes backlash. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Using a lighter jig with a creature bait is a mistake because the bait overpowers the weight and the combo hardly sinks. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- Losing fish in thick grass is common, but the Texas rig technique generally results in fewer lost fish compared to other grass fishing options. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Creature baits make up a vague but vast category of soft baits. (1source.basspro.com)
> - lures with long ribbon-like tails and arms can wrap around sticks, tules, and reeds and not get to where the fish live (tacklewarehouse.com)
> - lures with long ribbon-like tails and arms can wrap around sticks, tules, and reeds and not get to where the fish live. (tacklewarehouse.com)
> - More than one fish has been missed when the trailer pulled down and covered the hook point. (tacklewarehouse.com)
> - Don't allow the line to go slack, you're not trying to throw the lure forward but swing it, and don't allow the lure to hit the water during the swing, you'll get a nasty backlash. (tacklewarehouse.com)
> - the creature bait will overpower a lighter jig causing the combo to hardly sink (mysterytacklebox.com)
> - The Texas rig, however, seems to be a technique that leads to fewer lost fish than other popular grass fishing options. (outdoorlife.com)

## Conditions: season, clarity, depth, temperature

- During the spawn bass hang tight to shallow cover and flipping becomes one of the most effective methods. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-patterns-techniques.html)
- Flipping and pitching target bass in shallow-water cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Used when fish are up in heavy cover like lily pads, grass edges, cypress roots or dock pilings. [themeateater.com](https://themeateater.com/fish/bass/video-how-to-flip-and-pitch-creature-baits)
- In Florida spring cold fronts push bass tighter to cover (flipping time). [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- These techniques are primarily used for catching bass in cover in shallow water, such as banks loaded with submerged grass, trees, brush, and rocks. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Pitching is particularly efficient for targeting isolated cover such as stumps, clumps of grass, or bushes in shallow areas. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Green pumpkin, watermelon, or pumpkinseed colors are recommended for clear water situations. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- Black-and-blue, black neon, June bug, and red shad are recommended colors for stained to murky water. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- Casting a Texas-rigged creature bait through deep brush piles is effective for catching bass in summer and fall. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- The rig shines when fished in and around underwater vegetation or in laydowns along the bank. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- This technique is used when fish are in heavy cover such as lily pads, grass edges, cypress roots, or dock pilings. [themeateater.com](https://themeateater.com/fish/bass/video-how-to-flip-and-pitch-creature-baits)
- Creature baits are effective in high-pressure waters where bass may be conditioned to more popular baits like worms and lizards. [1source.basspro.com](https://1source.basspro.com/index.php/component/k2/238-fishing-tackle/887-soft-baits-for-bass)
- Anglers should fine-tune their color selection and rigging to match what works best in their specific waters. [1source.basspro.com](https://1source.basspro.com/index.php/component/k2/238-fishing-tackle/887-soft-baits-for-bass)
- Punching grass mats is a popular technique with Florida bass anglers. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Bass in Florida love to bury themselves in and under grass mats. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- The grass mats can consist of hydrilla, hyacinths, chopped up Kissimmee grass, or water lettuce. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Frogs are effective in Florida waters year-round, including in open water without heavy cover. (12 months) [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Spring is the best time to catch bass when they move into shallow water to spawn. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Soft plastics are effective for bass when flipped into emergent pads and floating vegetation mats during the spring spawn. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Soft plastics work well when targeted at submerged vegetation such as coontail and hydrilla beds. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Creature baits work well around FWC-installed artificial trees in Lake Dora. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- During spring, flipping plastic worms or crawfish imitation baits into thick cover often produces larger largemouth bass. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Anglers fishing submersed islands or sandbars off points will often find good concentrations of bass. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Flipping creature baits is effective year-round, particularly during spring spawn and summer midday heat. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Targeting the shady side of vegetation in summer helps find cooler bass with higher oxygen levels. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Creature baits are effective when punched into hyacinth, pennywort, mixed mats, and vertical wood. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Smaller creature baits are recommended for use after frontal weather systems pass through. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Big bass are generally caught in deep water along the river channel and Barge Canal in the Kenwood to Kirkpatrick Dam area. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/rodman-reservoir)
- The Texas-rigged creature bait was noted as versatile and effective specifically in heavy cover. [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)
- The fishing conditions involved a mix of pre-spawn, spawn, and post-spawn bass behavior. [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)

> [!evidence]- Source wording (verbatim, verified against the page)
> - During the Spawn, when bass head shallow and hang tight to cover, Flipping quickly becomes one of the most effective ways to fill your livewell. (tacklewarehouse.com)
> - Flipping and pitching are techniques used primarily for catching bass in cover in shallow water. (tacklewarehouse.com)
> - when the fish are up in heavy cover like lily pads, grass edges, cypress roots, or dock pilings and you have to get your rig in there with them (themeateater.com)
> - bass move tighter to cover when there are cold fronts and cooler temperatures (myfwc.com)
> - Flipping and pitching are techniques used primarily for catching bass in cover in shallow water. Some bass anglers look at a bank loaded with submerged grass, trees, brush and rocks and think "what a nightmare" (tacklewarehouse.com)
> - Now suppose you are in a shallow area with scattered cover and you want to flip to stumps, isolated clumps of grass, or bushes. It may be more efficient to move the boat in a straight line and pitch your lure to the isolated cover instead of moving from spot to spot. (tacklewarehouse.com)
> - For clear-water situations, try green pumpkin, watermelon or pumpkinseed (mysterytacklebox.com)
> - The choice hues for stained to murky water include black-and-blue, black neon, June bug and red shad (mysterytacklebox.com)
> - Casting a Texas-rigged freak bait and working it through deep brush piles similar to a plastic worm catches bass in the summer and fall. (mysterytacklebox.com)
> - it truly shines in and around underwater vegetation or in laydowns along the bank (outdoorlife.com)
> - It’s what you do when the fish are up in heavy cover like lily pads, grass edges, cypress roots, or dock pilings and you have to get your rig in there with them. (themeateater.com)
> - The unique design of creatures makes them a great option for fishing high pressure waters where bass might have become conditioned to more popular baits like worms and lizards. (1source.basspro.com)
> - You'll simply need to fine-tune your color selection and rigging for what works best in your waters. (1source.basspro.com)
> - A popular technique with Florida bass anglers is punching grass mats. (myfwc.com)
> - Bass in Florida love to bury themselves in and under these grass mats. (myfwc.com)
> - The grass can be anything, including hydrilla, hyacinths, chopped up Kissimmee grass or water lettuce. (myfwc.com)
> - I catch bass on frogs 12 months out of the year here in Florida. Although they certainly work great in the heavy stuff, you really don’t need matted grass or lilly pads—you really don’t need any type of cover at all. (myfwc.com)
> - Spring is the best time of year to catch bass, when fish move into shallow water to spawn. (myfwc.com)
> - Bass anglers on Orange Lake typically do well flipping soft plastics in and around emergent pads and floating vegetation mats, especially during the springtime spawn. (myfwc.com)
> - Anglers should also target submerged vegetation such as coontail and hydrilla beds with bladed jigs, spinnerbaits, lipless crankbaits, soft plastics, and topwater lures. (myfwc.com)
> - In addition, anglers may target FWC-installed fish attractors in Lake Dora. When fishing these artificial trees, crankbaits or Texas-rigged worms and creature baits are recommended. (myfwc.com)
> - During the spring, flipping plastic worms or crawfish imitation baits in thick cover will often produce some bigger largemouth bass. (myfwc.com)
> - Anglers who fish submersed islands or sandbars off points will often find good concentrations of bass. (myfwc.com)
> - When: Year-round, but especially effective in spring spawn and summer midday heat. (fishusa.com)
> - In summer, target the shady side of vegetation where oxygen is higher and bass are cooler. (fishusa.com)
> - Target hyacinth, pennywort, and mixed mats, plus vertical wood. (fishusa.com)
> - After fronts and heavy pressure: Downsize your presentations — speed worms, smaller creature baits — lengthen your leaders, and slow your fall rate. (fishusa.com)
> - Generally, the biggest bass are caught in deep water along the river channel and Barge Canal in the Kenwood to Kirkpatrick Dam area. (myfwc.com)
> - 4. Texas-Rigged Creature/Craw – Versatile and Effective in Heavy Cover (si.com)
> - The 2025 Bassmaster Elite at St. Johns River showcased a wide mix of proven pre-spawn, spawn and post-spawn bass fishing techniques (si.com)

## Florida notes

- FLW pro Sean Hoernke (on FWC): in Florida heavy cover, a heavy sinker with a Texas-rigged soft plastic; June bug and other dark plastics. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Thickest Florida cover for cold-front flipping: hyacinth mats, reed clumps, heavy hydrilla mats. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Spawning in Florida may occur as early as January in extreme south Florida and as late as May in the panhandle. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- The Withlacoochee River is located in Florida and is known as the Crooked River. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- The guide identifies Rodman Reservoir in north-central Florida as a location where these tactics are applied. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- The tournament took place in Florida during early spring with colder than normal temperatures. [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)

> [!evidence]- Source wording (verbatim, verified against the page)
> - A heavy sinker with a Texas rigged soft plastic bait is the rig of choice. June bug and other dark colored soft plastics are usually the ticket in heavy cover in Florida. (myfwc.com)
> - Try to locate the thickest cover available, such as hyacinth mats, reed clumps, and heavy hydrilla mats. (myfwc.com)
> - Spawning may occur as early as January in extreme south Florida and as late as May in the panhandle, but March and April are peak months. (myfwc.com)
> - The Withlacoochee River in Florida, also known as the Crooked River, is the state’s fourth-largest river. (myfwc.com)
> - Rodman Reservoir is a flooded river swamp impounded on the Ocklawaha River in north-central Florida. (fishusa.com)
> - With early spring, colder than normal Florida temps, it looks like there was some scrambling and plan changing going on. (si.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> Creature baits do not mimic a single species of prey, which is precisely why they succeed in pressured water. Their bulky bodies, equipped with claws, legs, wings, or tails, create a chaotic silhouette that bass have not learned to ignore. While a standard worm might be recognized as a non-threatening snack, the erratic motion of a creature bait’s appendages triggers a predatory response rooted in confusion and instinct. This design is particularly effective when bass are conditioned to reject standard lizards or worms, as the unique profile forces the fish to re-evaluate the object. The visual noise generated by the flippers and arms compensates for poor visibility, making the bait stand out even in stained water where clarity is limited. The goal is not to imitate a specific crawfish or minnow, but to present a large, moving target that demands an immediate reaction from a passive predator holding tight to cover.
>
> The mechanics of the presentation rely heavily on the bait's interaction with the water column and structure. When rigged Texas-style, the bait moves with a distinct, rolling action that differs from the subtle sway of a stick bait. This motion is amplified by the weight, which can be allowed to sink freely or pegged to the line depending on the density of the cover. In shallow, heavy cover such as grass edges or lily pads, the bait’s ability to slip through tiny holes in the vegetation is critical. The streamlined body of certain models allows them to navigate tight spaces without getting hung up, ensuring the appendages remain active and visible to the bass. The feeding behavior triggered is often a strike during the initial drop or a reaction to the bait pausing in a dark spot, such as a root ball or laydown, where the fish feels compelled to eat the stationary, moving object.
>
> Understanding the cause-and-effect relationship between the bait's movement and the bass's strike is essential for success. The bait's natural fall time creates a window of opportunity where the fish are most likely to attack. By allowing the bait to settle and then moving it with short, sharp twitches, you create bursts of motion that mimic a distressed prey item. This technique is particularly effective when fishing in dense vegetation, where the bass are holding close to the cover and require a direct presentation to trigger a strike. The key is to let the bait do the work, using its inherent design to generate the necessary water movement and visual appeal that draws the fish out of the safety of the grass or docks.
>
> ### Building the setup
>
> Assembling the rig begins with selecting the appropriate hook, which must be large enough to accommodate the bulky body of the creature bait without tangling. A strong offset wide gap hook, sized between 3/0 and 5/0, is required to pierce the plastic securely and prevent the appendages from covering the point. The hook point should be rigged level with the top of the bait and straight down the middle to ensure the bait runs true and does not corkscrew during the drop. This alignment is critical for maintaining the bait's natural action and ensuring that the weight and bait stay together as they move through the water. The hook must be exposed all the way to the head, with a keeper if necessary, to prevent the trailer from covering the point and reducing hooking efficiency.
>
> The weight selection depends on the density of the cover and the desired fall rate. For flipping and pitching, a conical weight, typically pegged, is used to keep the bait and weight in contact, reducing weeds on the line and ensuring the bait reaches the bottom where the bass lie. A bobber stopper or plastic T-peg insert can be added above the bullet weight to achieve this, though it may reduce the bait's action. In younger, emergent grasses, an unpegged rig is often preferred to maximize the soft plastic's movement, allowing the weight to sink to the bottom while the bait glides slowly. For punching through thick vegetation, compact creature baits are paired with 1 to 1.5 ounces of tungsten weights to navigate dense mats. The choice of weight directly influences the bait's penetration speed and its ability to reach the shaded water beneath the cover.
>
> Checking that the bait runs true involves observing its movement in the water before casting. The appendages should move freely, creating the desired water movement without tangling with the hook or weight. If the bait spins or drags, the hook placement may be off, or the weight may be too heavy for the bait's size. Adjusting the hook position or switching to a lighter weight can resolve these issues. The goal is to ensure that the bait presents a natural, erratic profile that triggers strikes from bass holding in cover. By carefully selecting the hook and weight, and checking the bait's action, you create a setup that is both effective and reliable in the demanding conditions of shallow, heavy cover.
>
> ### Choosing the gear
>
> Selecting the right rod and reel is fundamental to the success of creature bait fishing, as the gear must handle the resistance of heavy cover and provide the necessary control for hooking fish. Flipping rods are generally stout, with heavy to extra-heavy power and a fast or extra-fast tip, designed to handle line in the 20 to 30 pound class. This setup ensures solid hooksets and the ability to pull fish from thick cover. Pitching rods are slightly shorter, typically ranging from 6 feet 8 inches to 7 feet 3 inches, to facilitate the underhanded delivery that allows the lure to enter the water with minimal splash. The length of the rod also provides reach, enabling the angler to cast 8 or 9 feet from the boat without moving, which is crucial for quiet presentations near sensitive cover.
>
> The reel choice should complement the rod's power, with a low-profile baitcasting reel preferred for its solid drag and control. A high-speed reel, with a gear ratio of about 6:1, is necessary to gather line quickly when punching mats or retrieving from dense vegetation. The line selection is critical for abrasion resistance and strength, with 50 to 65 pound test braid being a common choice for its ability to handle the resistance of heavy cover. A thick fluorocarbon leader is often added at the end of the braid to provide additional abrasion resistance and low visibility. The combination of strong line and a durable reel ensures that the angler can maintain tension during the fight, preventing the fish from shaking the hook or breaking the line in the cover.
>
> The weight and line choices directly influence the feel and depth control of the presentation. Heavier weights allow the bait to sink quickly through dense vegetation, reaching the bottom where the bass lie, while lighter weights provide a slower fall rate that can be more enticing in clearer water. The line's diameter and strength affect the sensitivity of the setup, with heavier lines providing better feedback and control but potentially reducing the bait's action. By carefully selecting the rod, reel, and line, you create a setup that is both powerful and sensitive, allowing you to detect subtle strikes and make solid hooksets in the demanding conditions of shallow, heavy cover. The goal is to balance power and sensitivity, ensuring that the gear supports the bait's presentation and the angler's ability to catch fish.
>
> ### Working the bait
>
> The primary method for working a creature bait involves a steady retrieve, particularly when rigged on a Carolina setup to keep the plastic crawling along the bottom. This consistent motion mimics the natural movement of crawfish and other forage, enticing bass to strike. When using a Texas rig, the approach shifts to manipulating the weight and bait interaction. You can hop the weight along the bottom, causing the soft plastic to dance behind it, creating a unique action that is difficult to replicate with other techniques. Alternatively, a slow drag allows the bait to sink slowly, generating enticing action for bass that are holding tight to cover. The choice between these methods depends on the specific situation and the behavior of the fish.
>
> Depth control is achieved by adjusting the weight size and the presence of a bobber stopper. A heavier weight sinks faster, while a lighter one allows for a slower, more enticing presentation. Adding a bobber stopper keeps the weight and bait in contact, which is beneficial in thick vegetation where the bait needs to pass through holes and reach the bottom. However, this reduces the bait's action, so it should be avoided in younger, emergent grasses to maximize movement. Without a stopper, the weight sinks to the bottom while the plastic glides slowly, creating a different type of attraction. You must tune the weight and bait size to find the best rate of fall for the conditions.
>
> Reading bites in heavy cover requires close attention to the line. Bites may not be felt as a pull, so watching the line for jumping or moving is essential. The line tip should be watched closely because heavy cover can dampen the subtle vibration of a light strike. Once a bite is detected, an instant hookset is recommended. Bass hit these baits hard, and a quick, sharp motion ensures the hook penetrates the roof of the mouth. This placement provides control during the fight and makes it difficult for the bass to shake the hook. The goal is to cover lots of area first, then slow down to fish a general area thoroughly once a few fish are caught.
>
> ### Reading conditions
>
> The pre-spawn and spawn periods define the primary window for this technique, as bass concentrate around heavy cover to prepare for or complete nesting. During these phases, you target grass edges, lily pads, docks, and submerged grass where crawfish activity peaks. The bulky design of creature baits like the Brush Hog or Rage Bug creates significant water movement, which is essential when fish are holding tight to structure. You should focus your efforts on these shallow, heavy cover zones because the erratic motion of the legs and tails triggers aggressive responses from bass that are conditioned to other plastics. The presence of crawfish as the primary forage base means the bait’s profile and action align with what the fish are actively seeking in these specific seasonal conditions.
>
> Water clarity plays a subtle but important role in how you present the bait, even though specific temperature ranges are not fixed. In stained water, the erratic movement of the creature bait compensates for poor visibility, allowing the fish to locate the prey through lateral line detection. If the water is clear, you might need to slow down your presentation and potentially use smaller versions of the bait to avoid spooking wary fish near the surface. The goal is to let the bait settle and move naturally, so adjusting your speed based on the visual environment helps maintain the illusion of a live crawfish. This adjustment ensures that the bait remains attractive without becoming an obvious artificial object in the water column.
>
> Light conditions and wind further influence where you place your bait and how you retrieve it. When the sun is high, bass often seek darker spots such as root balls, laydowns, or reed clumps to avoid the glare. In these instances, letting the bait soak in these dark areas can trigger strikes that might not occur during active movement. Wind can create surface chop that helps mask the entry of your bait, making it easier to approach wary fish in shallow cover. You should observe the line closely for subtle movements, as bites in heavy cover may not feel like a strong pull but rather a jump or shift in the line. These environmental factors work together to dictate the precise timing and location of your presentation.
>
> The interaction between these conditions determines the success of your fishing strategy. You must adapt your approach to the specific combination of season, clarity, and light to maximize your chances of a strike. By understanding how bass behave in these environments, you can make informed decisions about bait placement and retrieve speed. The key is to remain flexible and responsive to the changing conditions, ensuring that your presentation remains effective throughout the day. This holistic approach to reading conditions allows you to stay ahead of the fish and maintain consistent action in challenging shallow cover scenarios.
>
> ### Cover and structure
>
> Creature baits are most associated with shallow, heavy cover, especially around grass edges, lily pads, docks, and submerged grass. These areas provide the ideal environment for the bait's bulky design and motion to work effectively. The bait's ability to navigate through tight spaces makes it perfect for fishing around tree limbs, root balls, and other structure where bass hold tight. The use of a heavy weight and a pegged Texas rig helps the bait pass through dense vegetation and reach the bottom where bass lie. This setup is particularly effective in thick summer grass, where a bobber stopper may be necessary to keep the rig together.
>
> Approaching these areas requires a careful and quiet presentation. Flipping and pitching are rod and line handling techniques used to effectively work shallow cover from short distances quickly and quietly. The primary advantage of pitching is the ability to make the lure enter the water virtually without a splash while maintaining high accuracy. This is crucial in heavy cover where a loud entry can spook fish. Using a long rod allows reaching 8 or 9 feet from the boat without casting, enabling quieter lure entry. This technique is particularly useful when fishing around docks and other structure where space is limited.
>
> When selecting cover to fish, focus on areas with dense vegetation and structure where bass are likely to hold. Skip open water areas and deep, clear water where the bait's motion is less effective. Instead, target shallow, heavy cover where the bait's design and presentation can work to their advantage. By focusing on the right cover and using the appropriate techniques, you can maximize your success with creature baits.
>
> ### Mistakes and fixes
>
> The first error often stems from using a hook that is too small for the bulky body of the bait. When the gap is insufficient, the numerous appendages of the creature bait tangle with the point during the drop, creating a messy presentation that fails to move freely in the water. This tangling prevents the legs and tails from generating the necessary water movement to attract attention. To correct this, select a strong offset wide gap hook sized between 3/0 and 5/0. This larger gap ensures the bulky body does not interfere with the point, allowing the arms and legs to swing naturally as the bait sinks. You must pierce the bait securely against the hook bend to keep it anchored while maintaining that free motion.
>
> A second frequent mistake is retrieving too quickly, which prevents the bait from sinking deep enough to reach bass hiding in thick grass. If you reel with haste, the plastic remains suspended in the upper water column where it is visible but out of reach for fish holding tight to the bottom structure. The bait never settles into the dark spots or laydowns where the bass are waiting. The fix is to slow your retrieve significantly, allowing the weight to drop the bait into the cover. You should let the bait settle to the bottom before beginning any retrieve to mimic a resting prey item. This patience ensures the presentation reaches the exact zone where the fish are positioned.
>
> Ignoring the bait's natural fall time is another critical error that misses the window when bass are most likely to strike. Many anglers reel immediately after the bait hits the water, skipping the critical moment of descent. In reality, the slow glide of the soft plastic behind the sinking weight creates enticing action that triggers feeding responses. To correct this, watch the line tip closely because heavy cover can dampen the subtle vibration of a light bite. You must allow the bait to drop through the water column without interference. This pause lets the plastic drift naturally near the structure, giving the bass a clear opportunity to attack the stationary or slowly moving profile.
>
> ### Adjusting when it is not working
>
> When the bite stops, the first adjustment should be to the weight to control the bait's fall rate. Selecting different bullet weight sizes allows you to dictate whether the bait sinks slowly or rockets to the bottom. If the fish are not striking, try a lighter weight to extend the time the bait spends in the water column. This slower descent creates a longer window of enticing action for passive bass. Conversely, if you are losing fish to weeds or need to reach deeper structure, increase the weight to ensure the bait reaches the bottom quickly. Tuning the weight to find the best rate of fall is the primary method for managing the presentation.
>
> Next, adjust the size of the bait to match the forage or the aggression of the fish. Creature baits typically range in size from 4 to 6 inches, though smaller versions exist for finesse fishing. If the water is clear and the fish are wary, switch to a smaller bait to avoid spooking them. In stained water, a larger, bulkier bait with more motion can compensate for poor visibility. The size change alters the profile and the amount of water displacement, which can trigger a strike from a bass that was ignoring the previous offering. This adjustment changes the fundamental nature of the presentation.
>
> Finally, alter the speed and location of your presentation. If the bait is being ignored, slow down your retrieve to let the bait crawl on the bottom or drift near the structure. A steady retrieve works best for keeping the bait in the strike zone. If slowing down does not produce results, move to a different location, such as a different grass edge or laydown. The goal is to find the specific spot where the bass are holding. By changing the speed and the location, you can isolate the variable that is causing the lack of action. This systematic approach ensures you are not missing a subtle signal from the fish.
>
> ### Adapting it to stained, grassy and tannic waters
>
> In stained or tannic waters, visibility is reduced, which changes how bass locate their prey. Creature baits excel in these conditions because their erratic movement compensates for poor visibility. The bulky design with claws, legs, and tails generates significant water movement and vibration, which bass can detect even when they cannot see the bait clearly. This makes the bait an ideal choice for tea-colored water where visual cues are limited. The motion of the appendages creates a sensory trail that attracts the attention of nearby fish, allowing them to zero in on the source of the disturbance.
>
> Grassy edges and submerged wood are prime locations in these waters, as bass often hold tight to these structures to ambush forage. The creature bait's ability to slip in and out of tiny holes in cover makes it perfect for working these areas. The streamlined body of some designs allows them to navigate through dense vegetation without getting hung up. This capability is crucial when fishing around grass edges or laydowns where the cover is thick and unforgiving. The bait can be presented effectively in these tight spaces, reaching the fish that are hiding just below the surface or within the grass.
>
> The combination of stained water and heavy cover requires a presentation that relies on feel and motion rather than sight. The heavy gear and pegged weight recommended for this technique ensure the bait can be delivered accurately into the cover and retrieved without excessive line drag. The vibration of the bait as it moves through the water column provides the necessary stimulus for the bass to strike. This approach is particularly effective during the pre-spawn and spawn seasons when bass are actively foraging in these shallow, heavy cover areas. The bait's design and the angler's technique work together to create a presentation that is irresistible to bass in these challenging conditions.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Thread the hook point through the bait's head first to anchor the plastic securely against the hook bend. *(judge: supported)*
> - Using a larger gap hook prevents the bulky body from tangling with the point during the drop. *(judge: plausible)*
> - Punching the hook through the bait's centerline ensures the arms and legs move freely in the water. *(judge: supported)*
> **Gear**
> - Typical line choices include 15 to 20 pound fluorocarbon for its low visibility and moderate stretch. *(judge: supported)*
> - Weights ranging from 1/4 to 3/4 ounce allow anglers to adjust penetration speed through dense vegetation mats. *(judge: supported)*
> **Retrieve**
> - Let the bait settle to the bottom before beginning any retrieve to mimic a resting prey item. *(judge: plausible)*
> - Short, sharp twitches create a burst of motion that often triggers a strike from a passive bass. *(judge: plausible)*
> - Watch the line tip closely because heavy cover can dampen the subtle vibration of a light bite. *(judge: plausible)*
> - Pause the bait in the water column after a twitch to let it drift naturally near the structure. *(judge: plausible)*
> **Mistakes**
> - Using a hook that is too small causes frequent tangling with the bait's numerous appendages. *(judge: plausible)*
> - Retrieving too quickly prevents the bait from sinking deep enough to reach bass hiding in thick grass. *(judge: plausible)*
> - Ignoring the bait's natural fall time misses the window when bass are most likely to strike. *(judge: supported)*
> **Conditions**
> - Creature baits excel in stained water where their erratic movement compensates for poor visibility. *(judge: plausible)*
> - During late summer, bass often hold in dense grass where these baits can be presented effectively. *(judge: plausible)*
> - Clear water requires slower presentations and smaller baits to avoid spooking wary fish near the surface. *(judge: plausible)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Catalog baits for this technique (owned class, not yet inventoried)

- [[cat-strike-king-rage-hawg|Strike King Rage Hawg]]
- [[cat-zoom-brush-hog|Zoom Brush Hog]]

## Example baits (private reference photos)

> [!info]- Photos of catalog baits fished with this technique
> Retailer or maker thumbnails kept in a gitignored local folder; not republished. Each links to its catalog note.
>
> | | | |
> |---|---|---|
> | ![[cat-strike-king-rage-hawg-01-green-pumpkin.webp\|140]]<br>[[cat-strike-king-rage-hawg|Strike King Rage Hawg]] |  |  |

## Waters with matching cited cover

- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: docks, grass-edges, lily-pads, submerged-grass)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: docks, grass-edges, lily-pads, submerged-grass)
- [[loc-orange-lake|Orange Lake]] (cited cover: docks, grass-edges, lily-pads, submerged-grass)
- [[loc-doctors-lake|Doctors Lake]] (cited cover: docks, grass-edges, submerged-grass)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: docks, grass-edges, submerged-grass)
- [[loc-lake-george|Lake George]] (cited cover: docks, grass-edges, submerged-grass)
- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: docks, grass-edges, submerged-grass)
- [[loc-lower-st-johns-river|Lower St. Johns River (Jacksonville to Palatka)]] (cited cover: docks, grass-edges, submerged-grass)

## Field protocols (AI-generated)

- [[proto-creature-bait|Creature Bait protocols]]

## Related techniques

- [[tech-flipping|Flipping]]
- [[tech-pitching|Pitching]]
- [[tech-punching|Punching]]
- [[tech-texas-rig|Texas Rig]]
- [[tech-carolina-rig|Carolina Rig]]
- [[tech-lizards|Lizards]]
- [[tech-craw-baits|Craw / Crawdad Baits]]
- [[tech-jig-trailers|Jig Trailer Pairing]]

> [!attention]- Not found / dropped
> - temperature ranges
> - clarity guidance (no source)
> - Bassmaster creature-bait how-to (not found)
> - bassresource creature bait (403)

> [!methodology-and-sources]- Sources
> - Bass Pro Shops 1Source: A Guide to Soft Baits That Bass Love: https://1source.basspro.com/news-tips/fishing-tackle/5090/guide-soft-baits-bass-love (quality: medium)
> - Field & Stream: Carolina Rig Fishing for Bass: https://www.fieldandstream.com/stories/fishing/freshwater-fishing/carolina-rig-fishing-for-bass (quality: medium)
> - FWC: Pro tips for bass (Florida guides and pros): https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/ (quality: high)
> - MeatEater: How to Flip and Pitch Creature Baits: https://themeateater.com/fish/bass/video-how-to-flip-and-pitch-creature-baits (quality: medium)
> - Sports Illustrated Outdoors: Texas-rigged soft plastics on the weedline: https://www.si.com/onsi/fishing/bass-fishing/texas-rigged-soft-plastic-lure-weedline-summer-bass-fishing (quality: medium)
> - Tackle Warehouse: Zoom Brush Hogs (product page): https://www.tacklewarehouse.com/Zoom_Brush_Hogs/descpage-ZBBH.html (quality: medium)
> - Tackle Warehouse: Flipping Patterns & Techniques: https://www.tacklewarehouse.com/bass-fishing/flipping-patterns-techniques.html (quality: high)
> - Tackle Warehouse: Flipping and Pitching guide: https://www.tacklewarehouse.com/guides/flippitch.html (quality: high)
> - Tackle Warehouse: Strike King Rage Bug (product page): https://www.tacklewarehouse.com/Strike_King_Rage_Bug/descpage-RGBUG.html (quality: medium)
> - mysterytacklebox.com: https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs (quality: medium)
> - www.outdoorlife.com: https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/ (quality: medium)
> - 1source.basspro.com: https://1source.basspro.com/index.php/component/k2/238-fishing-tackle/887-soft-baits-for-bass (quality: medium)
> - myfwc.com: https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/ (quality: medium)
> - www.fishusa.com: https://www.fishusa.com/learn/florida-bass-fishing/ (quality: medium)
> - www.fishusa.com: https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/ (quality: medium)
> - myfwc.com: https://myfwc.com/fishing/freshwater/sites-forecasts/ne/rodman-reservoir (quality: medium)
> - www.si.com: https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-flipping|Flipping]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-pitching|Pitching]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-creature-craw-small-baits|Creature, Craw and Small Baits]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

