---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/jigs-heavy-cover
- fishing/bass
- fishing/jig
- fishing/soft-plastic
aliases:
- Pitching
- pitch
- pitching jigs
- pitch cast
- underhand pitch
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-jigs-heavy-cover]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-football-jig]]'
- '[[tech-hack-attack-heavy-jig]]'
- '[[tech-flipping]]'
technique_slug: pitching
family: jigs-heavy-cover
flagship: false
seasons:
- pre-spawn
- summer
- fall
- winter
clarities: []
depth_min_ft: null
depth_max_ft: null
cover:
- docks
- stumps
- wood
- laydowns
- shallow-grass
- submerged-grass
- lily-pads
forage:
- bluegill
- crawfish
target_species:
- largemouth bass
bait_classes:
- flipping-jig
- creature-bait
model_categories:
- jig
- soft-plastic
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 124
ai_claim_count: 15
source_count: 17
filter_season: pre-spawn
filter_clarity: stained
---
# Pitching

> [!abstract] Overview
> Pitching is a low underhand cast that puts a jig or Texas-rigged plastic quietly into tight cover such as dock pilings, stumps, brush and laydowns, typically 10-30 feet from the boat. The bait travels just above the surface and enters with little splash, which is why it works on pressured shallow bass. Baitcasting gear and short rods around 7 ft help with accuracy.
> Part of [[moc-technique-jigs-heavy-cover|the Jigs and Heavy Cover family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Pitching]
[**Family**:: Jigs and Heavy Cover]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 124]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-summer|summer]], [[moc-season-fall|fall]], [[moc-season-winter|winter]]
> - cover: docks, stumps, wood, laydowns, shallow-grass, submerged-grass, lily-pads
> - forage: bluegill, crawfish

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ○ spawn ○ post-spawn ● summer ●    │
│               fall ● winter                                  │
│ Water         ○ tannic ○ stained ○ muddy ○ clear             │
│ Cover         docks, stumps, wood, laydowns, shallow-grass,  │
│               submerged-grass, lily-pads                     │
│ Forage        bluegill, crawfish                             │
└──────────────────────────────────────────────────────────────┘
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Bass holding near isolated cover like stumps"| A0["Pitch bait quietly into tight cover 10-30 ft away"]
  Q -->|"Bass under dock shade in hot weather"| A1["Work dock front first, then sides, then back"]
  Q -->|"Bass in thick mats or pencil reeds"| A2["Punch through mat ceiling to shaded water beneath"]
  Q -->|"Lethargic bass not biting"| A3["Yo-yo bait up and down a dozen times"]
  Q -->|"Partner fishing with you"| A4["Front angler flips closest cover; backseater works farther in"]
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

- For laydowns, dock posts and bushes use a compact jig. [googansquad.com](https://googansquad.com/blogs/bass-fishing-guide/how-to-pitch-for-bass)
- For dense grass or matted vegetation use a Texas rig. [googansquad.com](https://googansquad.com/blogs/bass-fishing-guide/how-to-pitch-for-bass)
- Pitch a pegged tungsten-weighted Texas-rigged craw or creature bait around docks and slop. [si.com](https://www.si.com/onsi/fishing/bass-fishing/dock-fishing-for-largemouth-bass-best-baits-catch-more-fish)
- Faster-falling plastics behind a tungsten weight penetrate cover. [themeateater.com](https://www.themeateater.com/fish/freshwater/skip-flip-pitch-how-to-catch-big-bass-under-cover)
- Jigs used for flipping typically feature sharply pointed noses, a good weedguard, full skirts, a big sharp thick wire hook, and a rattle. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- When using soft plastic trailers, the hook must be exposed to the head with a keeper or collar to prevent the trailer from covering the hook point. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Anglers should peg the weight when Texas-rigging flip baits to prevent the bait and weight from ending up on different sides of a branch. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Pitching typically utilizes a Texas-rigged soft plastic or a jig to target bass near cover. [fieldandstream.com](https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching)
- A recommended bait for pitching is a 3/8-ounce compact jig. (0.375 ounces) [fieldandstream.com](https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching)
- For pitching into wood and brush, a compact jig with a weed guard is recommended to slide through branches without hanging up. [googansquad.com](https://googansquad.com/blogs/bass-fishing-guide/how-to-pitch-for-bass)
- For dense grass or matted vegetation, a Texas rig using a flippin' weight and compact soft plastic is recommended to punch through the canopy. [googansquad.com](https://googansquad.com/blogs/bass-fishing-guide/how-to-pitch-for-bass)
- Anglers use snell knots to tie heavy hooks to the line, which causes the hook to kick out at a 45-degree angle for better hooksets. [outdoorcanada.ca](https://www.outdoorcanada.ca/largemouth-lobs-2)
- Common lure setups include a compact bullet-shaped tungsten sinker pegged with a bobber stop or a silicone-skirted jig with a weed guard. [outdoorcanada.ca](https://www.outdoorcanada.ca/largemouth-lobs-2)
- Thread a 1-inch section of a stick worm up the hook shank before adding a chunk trailer to position it correctly. (1 inch) [tacklewarehouse.com](https://www.tacklewarehouse.com/learning-center/gear-guides/flipping-jig-patterns-techniques-for-bass-fishing.html)
- A bulky beaver or chunk-style trailer slows the bait's fall and imparts a more subtle action for this technique. [tacklewarehouse.com](https://www.tacklewarehouse.com/learning-center/gear-guides/flipping-jig-patterns-techniques-for-bass-fishing.html)
- Using a horizontal line tie helps the jig navigate snaggy sticks and brushy cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/learning-center/gear-guides/flipping-jig-patterns-techniques-for-bass-fishing.html)
- Pitching involves using a pegged tungsten weight with creature baits to target vegetation. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Cory Johnston used a 6-inch Yamamoto Senko with a 4/0 straight shank worm hook and 3/8-ounce weight for pitching. (6 inch) [develop.bassmaster.com](https://develop.bassmaster.com/slideshow/top-lures-at-st-johns-2019)
- Chris Johnston used a 5.5-inch Zoom Speed Worm on a 3/0 Gamakatsu Heavy Cover Flippin' Hook with 1/8-ounce tungsten. (5.5 inch) [develop.bassmaster.com](https://develop.bassmaster.com/slideshow/top-lures-at-st-johns-2019)

> [!evidence]- Source wording (verbatim, verified against the page)
> - When you are pitching laydowns, dock posts, or bushes, go with a compact jig. (googansquad.com)
> - If the cover is dense grass or matted vegetation, switch to a Texas rig. (googansquad.com)
> - Pitch a plastic when slop is present, vegetation is thick around the dock or moored boat (si.com)
> - a Brush Hog, tube, worm, or lizard behind an appropriately sized tungsten weight penetrates cover and gets to the bottom faster (themeateater.com)
> - Most flipping jigs feature sharply pointed noses, a good weedguard, full skirts, a big, sharp, thick wire hook and a rattle. (tacklewarehouse.com)
> - Unless you are using pork or plastic chunk trailers you need to make sure the hook is exposed all the way to the head and there is a good 'keeper' or collar to keep the plastic trailer up on the shank of the hook. (tacklewarehouse.com)
> - Most anglers will peg the weight when Texas-rigging their flip baits so the bait and the weight will not end up on different sides of a branch, which will keep the bait from reaching the fish (tacklewarehouse.com)
> - This method involves some type of Texas-rigged soft plastic or jig that is pitched using an underhanded cast to some type of cover a short distance from the boat (fieldandstream.com)
> - Bait: 3/8-ounce Dirty Jigs Luke Clausen Compact Pitchin’ Jig (fieldandstream.com)
> - When you are pitching laydowns, dock posts, or bushes, go with a compact jig. The Thicc Jig is built for this. Its head shape and weed guard help it slide through branches instead of hanging up. (googansquad.com)
> - If the cover is dense grass or matted vegetation, switch to a Texas rig. Use: Flippin’ Weight Bandito Flippin’ Hook Compact soft plastic like the Googan Baits Bandito Bug That streamlined setup punches through the canopy and gets to the fish below. (googansquad.com)
> - For these techniques, the best bassers always use snell knots to tie the heavy 3/0 to 6/0 hooks to their lines. This isn't just for the knot's strength, as you might first suspect, but also because the line pressure causes the hook to kick out at a 45-degree angle, making for superb hooksets. (outdoorcanada.ca)
> - most anglers stick with two lure styles: a compact, bullet-shaped tungsten sinker pegged to the line using a bobber stop (above left), or a silicone-skirted jig with a weed guard (above right). (outdoorcanada.ca)
> - try threading a 1-inch section of a stick worm up the shank of the hook before adding your chunk (tacklewarehouse.com)
> - this technique greatly benefits from a bulky beaver/chunk-style trailer to slow down your bait's rate of fall and impart a more subtle action (tacklewarehouse.com)
> - utilizing a horizontal line tie can aid in your jig's ability to navigate the snaggy sticks and brushy cover where most flips are made (tacklewarehouse.com)
> - Use a 7'6"–8' heavy-power rod , 50–65 lb braid, and a pegged 1/2–1 oz tungsten weight. Pitch creature baits into pad stems, mats, and cane holes. (fishusa.com)
> - Cory Johnston flipped and pitched to bedding fish with a 6-inch Yamamoto Senko rigged with 4/0 straight shank worm hook and 3/8-ounce weight. (develop.bassmaster.com)
> - Chris Johnston used a 5.5-inch Zoom Speed Worm on 3/0 Gamakatsu Heavy Cover Flippin’ Hook and 1/8-ounce tungsten weight. (develop.bassmaster.com)

## Gear and specs

- Pitching rods run shorter than flipping sticks, around 7 ft (6'8"-7'3"). (6.67-7.25 ft) [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Baitcasting gear allows more pitches than spinning. [themeateater.com](https://www.themeateater.com/fish/freshwater/skip-flip-pitch-how-to-catch-big-bass-under-cover)
- Flipping/pitching rods in the 7'0" to 7'8" range suit most heavy cover. (7.0-7.67 ft) [mudhole.com](https://mudhole.com/blogs/product-reviews/flipping-and-pitching-around-docks-a-complete-guide-to-catching-bass)
- Anglers often use abrasion-resistant lines like fluorocarbon or super lines with high breaking strengths. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Fishing lines must be strong and tough, and should be frequently checked for nicks and scratches due to contact with damaging cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Round bend hooks are preferred by experienced flippers because they have a wider gap than O'Shaugnessy or Sproat bend hooks. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Extra wide gap hooks should be made of heavy wire to prevent them from springing open and losing large fish. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Recommended lures for pitching include jigs, Texas-rigged worms, tubes, and creature baits. [fieldandstream.com](https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching)
- A suitable starting setup includes a strong baitcaster and a 7-foot medium heavy to 7-foot 3-inch medium heavy action rod. (7 feet) [fieldandstream.com](https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching)
- A recommended rod for pitching is a 7-foot medium-heavy casting rod. (7 feet) [fieldandstream.com](https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching)
- A recommended reel for pitching is a low-profile casting reel with a 7.3:1 gear ratio. (7.3 gear ratio) [fieldandstream.com](https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching)
- A recommended line for pitching is 17-pound test fluorocarbon. (17 pounds) [fieldandstream.com](https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching)
- A heavy or extra heavy rod between 7 feet 3 inches and 7 feet 6 inches is recommended for pitching to provide leverage for moving fish. [googansquad.com](https://googansquad.com/blogs/bass-fishing-guide/how-to-pitch-for-bass)
- Braid line with a test strength of 50 to 65 pounds is recommended for pitching to provide no stretch and maximum control. (50 to 65 lb) [googansquad.com](https://googansquad.com/blogs/bass-fishing-guide/how-to-pitch-for-bass)
- A high-speed baitcaster with a gear ratio of 7.1 or faster is recommended for pitching to quickly turn the head of a bass in cover. (7.1 gear ratio) [googansquad.com](https://googansquad.com/blogs/bass-fishing-guide/how-to-pitch-for-bass)
- A stout setup is required for heavy cover, ideally using a rod longer than seven feet for better control and accuracy during the pitching process. (7 feet) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- An ideal setup includes a seven and a half foot, heavy power, fast action rod paired with a high-speed reel to quickly retrieve the line when a fish swims toward you. (7.5 foot) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- The reel should be spooled with heavy twenty-pound fluorocarbon line or fifty-pound braid to handle the demands of pitching in heavy cover. (20 lb) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- Most anglers use jigs and sinkers weighing between half an ounce and one and a half ounces for these techniques. (0.5-1.5 ounces) [outdoorcanada.ca](https://www.outdoorcanada.ca/largemouth-lobs-2)
- In heavily stained or off-colored water, switching to 50lb braid can be advantageous if conditions allow. (50 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/learning-center/gear-guides/flipping-jig-patterns-techniques-for-bass-fishing.html)
- An Arkie style jig head is preferred for its skipability and glide on the fall. [tacklewarehouse.com](https://www.tacklewarehouse.com/learning-center/gear-guides/flipping-jig-patterns-techniques-for-bass-fishing.html)
- A big beefy hook with a large barb is recommended for pulling big bass from thick vegetation. [tacklewarehouse.com](https://www.tacklewarehouse.com/learning-center/gear-guides/flipping-jig-patterns-techniques-for-bass-fishing.html)
- High-speed baitcasting reels with a ratio of 7:1 or higher are recommended for pitching. (7:1+ ratio) [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- For pitching in heavy cover, the guide recommends using 65 lb braid paired with 1 to 1.5 oz tungsten weights. (65 lb) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- For punching through mats, use 1 to 1.5 ounces of tungsten weight with a compact bait. (1-1.5 oz) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Rig compact creatures and beavers on 1 to 1.5 ounces of tungsten with 65-pound braid on a 7'6" to 8' heavy rod. (1-1.5 oz) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Use a 4/0 to 5/0 circle or kahle hook on a 20 to 30-pound fluorocarbon or mono leader tied to 40 to 50-pound braid mainline. (4/0-5/0 hook size) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Use 65 lb braid and a heavy 7'6" to 8' rod for punching through hyacinth mats. (65 lb) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Compact creature baits and beavers on 1 to 1.5 oz tungsten weights are recommended for punching. (1.5 oz) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- For flipping and punching techniques, use 65 lb braid line. (65 lb) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- For worms and jigs on channel edges, use 17 to 25 lb fluorocarbon line for abrasion resistance and low visibility. (17-25 lb) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- When using live shiners around timber, use a braid mainline with a 20 to 30 lb mono or fluoro leader. (20-30 lb) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- A light 1/4-ounce Texas rig is recommended for fishing soft plastic stick baits like Senkos in shallow areas. (1/4 ounce) [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Punching through mats often requires a 1-ounce or heavier weight with a straight shank hook and soft plastic. (1 ounce) [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- 65- or 80-pound braided line is recommended for punching and flipping jigs in really thick cover. (80 pound) [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)

> [!evidence]- Source wording (verbatim, verified against the page)
> - For pitching, most anglers opt for slightly shorter rods, around 7 feet, 6'8"-7'3" being the popular range. (tacklewarehouse.com)
> - You can use spinning gear for this technique, but baitcasting tackle will allow you to make more pitches. (themeateater.com)
> - Rod lengths between 7’0” and 7’8” balance leverage, accuracy, and maneuverability for most heavy-cover situations (mudhole.com)
> - More and more anglers are using extremely abrasion resistant lines made with fluorocarbon and super lines with high breaking strengths like Power Pro and Spiderwire. (tacklewarehouse.com)
> - lines for these techniques should be strong and tough and frequently checked for nicks and scratches throughout the day since you'll be throwing into line damaging cover. (tacklewarehouse.com)
> - Round bend hooks have a wider gap than O'Shaugnessy or Sproat bend hooks and are preferred by most experienced flippers. (tacklewarehouse.com)
> - When using extra wide gap hooks choose heavy wire hooks such as the Gamakatsu Superline or the Owner Extra Wide Gap Plus hooks to be sure the hook will not spring open and lose a big fish when you really need one. (tacklewarehouse.com)
> - Jigs are great for pitching, and so are Texas-rigged worms, tubes, and creature baits. (fieldandstream.com)
> - A good place to start is a quality fluorocarbon line in the 17-pound test range with a strong baitcaster and a 7-foot medium heavy to 7-foot, 3-inch medium heavy action rod. (fieldandstream.com)
> - Rod: Abu Revo X Casting Rod 7′ Medium Heavy (fieldandstream.com)
> - Reel: Abu Garcia Revo X LP Casting Reels 7.3:1 (fieldandstream.com)
> - Line: 17-pound Seaguar InvizX Fluorocarbon (fieldandstream.com)
> - Rod 7 foot 3 inch to 7 foot 6 inch heavy or extra heavy rod. This gives you leverage to move fish immediately. (googansquad.com)
> - Line 50 to 65 lb braid . No stretch. Maximum control. (googansquad.com)
> - Reel High-speed baitcaster, 7.1 gear ratio or faster. When a bass eats in a brush pile, you have seconds to turn its head. (googansquad.com)
> - Because flipping and pitching are designed for big fish in heavy cover, you need a stout setup to get it done. Longer rods (over 7 feet) are ideal, as they give you more control and accuracy during the process. (mysterytacklebox.com)
> - An ideal setup for most applications would be a 7 ½ foot, heavy power, fast action flipping stick, paired to a high speed reel (you need to reel fast to catch up to a fish that’s swimming toward you) (mysterytacklebox.com)
> - spooled with heavy (20lb) fluorocarbon or (50 pound) braid (mysterytacklebox.com)
> - As for sizes, a 3/8-ounce bait is considered light, with most flippers and pitchers relying on a range of jigs and sinkers weighing between ½ and 1½ ounces. (outdoorcanada.ca)
> - If the water is heavily stained or off colored, a switch to 50lb braid can be advantageous if you can get away with it (tacklewarehouse.com)
> - we usually prefer the Arkie style for its "skipability" and glide on the fall (tacklewarehouse.com)
> - A Flipping Jig with a big beefy hook with a big barb is the way to go for horsing big bass from thick vegetation (tacklewarehouse.com)
> - Flipping/Pitching: 7'6"–8' heavy-power, fast-action baitcasting rods ; high-speed reels (7:1+). (fishusa.com)
> - for artificials, commit to the flip/punch program (65 lb braid, 1–1.5 oz tungsten) in heavy cover (fishusa.com)
> - Punch with 1–1.5 oz tungsten and a compact bait, pegged tight. (fishusa.com)
> - Rig compact creatures and beavers on 1–1.5 oz tungsten with 65 lb braid on a 7'6"–8' heavy rod. (fishusa.com)
> - Use a 4/0–5/0 circle or kahle hook on a 20–30 lb fluorocarbon or mono leader tied to 40–50 lb braid mainline. (fishusa.com)
> - Use 65 lb braid and a heavy 7'6" to 8' rod — you need the power to pull fish up through the mat ceiling quickly. (fishusa.com)
> - Compact creature baits and beavers on 1 to 1.5 oz tungsten weights punched through hyacinth, pennywort, and mixed-mat combinations are the go-to setup. (fishusa.com)
> - For flipping and punching, 65 lb braid — no exceptions. (fishusa.com)
> - For worms and jigs on channel edges, 17 to 25 lb fluorocarbon gives you the abrasion resistance and low visibility you need in cleaner water. (fishusa.com)
> - For live shiners around timber, run braid mainline with a 20 to 30 lb mono or fluoro leader — that combination balances toughness with stealth. (fishusa.com)
> - Rigging a Senko on a light, ¼-ounce Texas rig and fishing it through shallow areas can be extremely effective. (fieldandstream.com)
> - Sometimes, punching through mats with a 1-ounce (or even heavier) weight trailed by a straight shank hook and a soft plastic creature bait is the only way to get a bite. (fieldandstream.com)
> - Then use the 65- or 80-pound braid for really thick cover applications, like punching, flipping a jig, or bombing a Gambler Big EZ Swimbait around a shallow flat. (fieldandstream.com)

## Retrieve and presentation

- Pitching is an underhand cast for quiet, accurate delivery to targets about 10-30 ft away. (10-30 ft) [googansquad.com](https://googansquad.com/blogs/bass-fishing-guide/how-to-pitch-for-bass)
- Keep the bait low so it enters quietly. [googansquad.com](https://googansquad.com/blogs/bass-fishing-guide/how-to-pitch-for-bass)
- The advantage over sidearm casting is near-splashless entry and accuracy. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Feed line as the bait falls so it drops straight instead of pendulum back. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- A good pitch skims the surface and lands in a coffee-cup-sized spot. [themeateater.com](https://www.themeateater.com/fish/freshwater/skip-flip-pitch-how-to-catch-big-bass-under-cover)
- Work a dock front first, then each side, then the back. [si.com](https://www.si.com/onsi/fishing/bass-fishing/dock-fishing-for-largemouth-bass-best-baits-catch-more-fish)
- Pitch up under clearance and work slop edges first if present. [si.com](https://www.si.com/onsi/fishing/bass-fishing/dock-fishing-for-largemouth-bass-best-baits-catch-more-fish)
- The shorter pitching rod length facilitates the underhanded delivery required for the technique. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- When applied properly, these techniques allow for fast and quiet presentations that do not spook bass in skinny water. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- When fishing with a partner, the front angler should flip the cover closest to the boat while the backseater works the cover farther in to cover more water efficiently. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- When pitching, the lure should be released and the rod tip lifted simultaneously so the lure accelerates through a downward swing toward the target. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- The lure should be positioned just above the water surface when it reaches the bottom of the downward swing during a pitch. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Anglers should let line out as the bait falls through the water to ensure it drops straight down instead of penduluming back toward the boat. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Strike detection while pitching requires watching the line closely, as the only indication of a bite may be the line jumping or moving. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- The cast is executed underhanded to cover a short distance, requiring the angler to release the spool on each cast. [fieldandstream.com](https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching)
- Pitching is an underhand casting technique designed to deliver bait quietly into tight cover at medium distances. [googansquad.com](https://googansquad.com/blogs/bass-fishing-guide/how-to-pitch-for-bass)
- To execute a pitch, let out enough line so the bait hangs even with the reel, lower the rod tip, and swing the bait underhand toward the target. [googansquad.com](https://googansquad.com/blogs/bass-fishing-guide/how-to-pitch-for-bass)
- The angler should feather the spool with their thumb to ensure the bait enters the water low and quietly. [googansquad.com](https://googansquad.com/blogs/bass-fishing-guide/how-to-pitch-for-bass)
- Pitching involves letting out enough line so the bait hangs at hip level before casting. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- The rod tip should be held vertically at the 12 o'clock position while preparing to pitch. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- Pitching keeps the bait low to the water's surface to place lures accurately in shallow cover. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- Many bites occur when the bait drops through the mat ceiling, so keep the rod ready to swing immediately on resistance. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- The goal is to punch through the mat ceiling to get the bait into the shaded water beneath where big fish wait. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- A yo-yo motion of bobbing the bait up and down a dozen times can trigger strikes from lethargic bass. (12 times) [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Chris Johnston eased a worm through pencil reeds to drag it across a spawning bed. [develop.bassmaster.com](https://develop.bassmaster.com/slideshow/top-lures-at-st-johns-2019)
- Pitching allows for careful placement of lures near underwater coverage, which is vital in areas with dense foliage. [bassonline.com](https://bassonline.com/?p=225598)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Pitching for bass is an underhand casting technique used to deliver a bait quietly and accurately into tight cover. It is designed for targets 10 to 30 feet away (googansquad.com)
> - Pitching keeps the bait low to the water so it slips in quietly. (googansquad.com)
> - The advantage of this technique over sidearm or overhand casting is that you can learn to make the lure enter the water virtually without a splash, and your accuracy can be fantastic. (tacklewarehouse.com)
> - Let line out as the bait falls through the water so it will drop straight down instead of penduluming back toward you. (tacklewarehouse.com)
> - The perfect pitch skims above the surface then drops quietly into the spot of the anglers’ choice, often smaller than a coffee cup. (themeateater.com)
> - Always work the front of the dock first, as this will pick off any fish positioned there (without spooking those further inside). (si.com)
> - If slop is present, and resting up against the dock, work this edge before anything else. (si.com)
> - The shorter length will help the underhanded delivery necessary for the technique. (tacklewarehouse.com)
> - When applied properly the techniques are very fast and quiet, enabling you to cover lots of water quickly without spooking skinny water bass. (tacklewarehouse.com)
> - It will probably be more efficient for the front angler to flip the cover closest to the boat and the backseater to work the cover farther in. (tacklewarehouse.com)
> - Release the lure and lift the rod tip at the same time so the lure accelerates through a downward swing toward your target (tacklewarehouse.com)
> - The lure should be just above the surface of the water when it reaches the bottom of the downward swing (tacklewarehouse.com)
> - Let line out as the bait falls through the water so it will drop straight down instead of penduluming back toward you (tacklewarehouse.com)
> - sometimes the only indication you'll have that you've been bit is the line jumping or moving (tacklewarehouse.com)
> - pitched using an underhanded cast to some type of cover a short distance from the boat, but far enough that you need to release the spool on the reel for each cast (fieldandstream.com)
> - Pitching for bass is an underhand casting technique used to deliver a bait quietly and accurately into tight cover. It is designed for targets 10 to 30 feet away where silent entry matters. (googansquad.com)
> - Let out enough line so the bait hangs even with your reel Hold the bait lightly Lower the rod tip Swing the bait underhand toward the target Feather the spool with your thumb (googansquad.com)
> - Feather the spool with your thumb The bait should enter low and quiet. (googansquad.com)
> - Let enough line out that the bait hangs about where your wrist falls at your hip. (mysterytacklebox.com)
> - Hold the rod tip up at 12 o clock, and let the bait rest in your off-hand. (mysterytacklebox.com)
> - Both techniques keep the bait low to the water’s surface, which allows you to conveniently place lures in and around shallow cover. (mysterytacklebox.com)
> - Many bites come on the initial drop through the mat ceiling — have your rod up and ready to swing immediately on any resistance. (fishusa.com)
> - The goal is punching through the mat ceiling and getting your bait to the shaded water beneath — that's where the big fish wait. (fishusa.com)
> - sometimes bob your bait up and down (or yo-yo it) a dozen times to get lethargic bass to bite. (fieldandstream.com)
> - “I pitched a worm, easing it through pencil reeds trying to drag it across a spawning bed.” (develop.bassmaster.com)
> - Techniques such as pitching and flipping allow careful placements near underwater coverage, which is vital amidst dense foliage. (bassonline.com)

## Common mistakes

- Getting too close to a dock is a common rookie error; stay about 20 ft back. (20 ft) [si.com](https://www.si.com/onsi/fishing/bass-fishing/dock-fishing-for-largemouth-bass-best-baits-catch-more-fish)
- Plan how to land the fish before pitching deep into cover. [themeateater.com](https://www.themeateater.com/fish/freshwater/skip-flip-pitch-how-to-catch-big-bass-under-cover)
- Soft plastic baits with long ribbon-like tails and arms can wrap around sticks and reeds, preventing them from reaching the fish. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Allowing the lure to hit the water during the swing causes a nasty backlash, so it must be kept above the surface until the stop. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Avoid over-casting or pulling back on the lure like archery; instead, let the weight of the falling bait propel the lure forward toward the target. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- Focus on thumb control rather than just the rod, as the thumb does most of the work and focusing too much on the rod causes trouble. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- To prevent deep backlashes while learning, make a short cast and place a small piece of scotch tape over the remaining spool before reeling back up. (25 yard) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- Avoid using overly stiff broomstick rods as they will impede the accuracy of your flips and pitches. [tacklewarehouse.com](https://www.tacklewarehouse.com/learning-center/gear-guides/flipping-jig-patterns-techniques-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Ideally, it is best to stay back 20 feet in order to not alert any hidden fish to your presence. (si.com)
> - First, always have an exit plan. (themeateater.com)
> - lures with long ribbon-like tails and arms can wrap around sticks, tules, and reeds and not get to where the fish live. (tacklewarehouse.com)
> - don't allow the lure to hit the water during the swing, you'll get a nasty backlash (tacklewarehouse.com)
> - Don’t over-cast, or pull back on the lure, it’s not archery. You want to let the weight of the bait falling propel the lure forward. (mysterytacklebox.com)
> - Practice thumb control, as it’s your thumb that does most of the work. It’s easy to focus too much on the rod, but doing so will cause you nothing but trouble. (mysterytacklebox.com)
> - If backlashes are a problem, make about a 25 yard cast, and then put a small piece of scotch tape over your remaining spool, then reel back up. Doing so will prevent backlashes from getting too deep as you learn. (mysterytacklebox.com)
> - Try to avoid any overly stiff, "broomstick" rods, as they will impede your accuracy (tacklewarehouse.com)

## Conditions: season, clarity, depth, temperature

- Pitch when bass hold near isolated cover like stumps, reed clumps or dock posts. [fieldandstream.com](https://www.fieldandstream.com/stories/a-guide-to-flipping-pitching-and-punching)
- Dock shade means notably cooler water beneath docks in hot weather. [si.com](https://www.si.com/onsi/fishing/bass-fishing/dock-fishing-for-largemouth-bass-best-baits-catch-more-fish)
- Docks low to the water offer most shade and concealment. [si.com](https://www.si.com/onsi/fishing/bass-fishing/dock-fishing-for-largemouth-bass-best-baits-catch-more-fish)
- Flipping and pitching are primarily used to catch bass in shallow water cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Pitching is effective when bass are holding near isolated cover during spawning, summer heat, or winter. [fieldandstream.com](https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching)
- The technique works well when bass are hanging close to stumps, reed clumps, dock posts, or other shallow cover. [fieldandstream.com](https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching)
- Pitching is described as a technique suitable for fishing shallow cover year-round. [fieldandstream.com](https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching)
- The technique is effective for targets located between 10 and 30 feet away where a silent entry is required. (10 to 30 feet) [googansquad.com](https://googansquad.com/blogs/bass-fishing-guide/how-to-pitch-for-bass)
- Pitching is suitable for fishing shallow cover, docks, shoreline bushes, and isolated grass clumps. [googansquad.com](https://googansquad.com/blogs/bass-fishing-guide/how-to-pitch-for-bass)
- This technique is most effective when targeting bass holding on shallow, heavy cover like grass or laydowns. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- Flipping and pitching are specifically designed for catching big fish in heavy cover, requiring a setup that can handle such environments. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- Flipping and pitching are effective for targeting largemouth bass in heavy cover and shallow water environments. [outdoorcanada.ca](https://www.outdoorcanada.ca/largemouth-lobs-2)
- Natural colors like Black, PB&J, and Green Pumpkin work well in nearly every scenario. [tacklewarehouse.com](https://www.tacklewarehouse.com/learning-center/gear-guides/flipping-jig-patterns-techniques-for-bass-fishing.html)
- Crawfish and bluegill are major bass forage during the Pre-Spawn season. [tacklewarehouse.com](https://www.tacklewarehouse.com/learning-center/gear-guides/flipping-jig-patterns-techniques-for-bass-fishing.html)
- A Green Pumpkin Candy trailer mimics a bluegill, while red flake mimics a crawfish. [tacklewarehouse.com](https://www.tacklewarehouse.com/learning-center/gear-guides/flipping-jig-patterns-techniques-for-bass-fishing.html)
- Pitching is effective year-round, particularly during spring spawn and summer midday heat. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Target areas include thick mats, pencil reeds, cattails, hyacinth edges, and isolated pads. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Pitching is a viable strategy for fishing lily pad fields in Florida year-round. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Pitching is highlighted as a key technique for fishing heavy cover like timber and hyacinth mats at Rodman Reservoir. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Pitching is effective for targeting dark spots like root balls, laydowns, and reed clumps when the sun is high. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Punching works well in hyacinth, pennywort, and mixed-mat combinations. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Drawdowns often improve fishing by consolidating bass into tighter areas and refreshing vegetation growth. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Lower water levels can concentrate fish in predictable holding spots, making them easier to find. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- The Florida strain of largemouth bass is particularly sensitive to cold fronts, which can drastically reduce bite rates. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Winter fishing in Florida is popular from November to February when bass are often bedding. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Anglers should target days with nightly lows stabilizing in the 60s during winter to maintain a good bite. (60 degrees) [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Largemouth bass in Florida generally prefer sunny weather conditions for optimal activity. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- High winds create rough fishing conditions on flat lakes in Florida due to a lack of terrain to block the wind. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Shallow water in Florida can experience drastic temperature drops after a single cold night, shutting down the bite. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Florida largemouth bass push very shallow, sometimes with their backs out of the water, especially during spring bedding. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- A pitching jig was the main bait for the eventual tournament winner on the first day of competition. [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)
- The pitching jig was used during early spring conditions with colder than normal temperatures in Florida. [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)
- A squall line of wind and rain caused fish to hit the spinnerbait near deeper pads inside the canal. [develop.bassmaster.com](https://develop.bassmaster.com/elite/news/my-finest-hour-crews-patience-leads-to-st-johns-win)
- The angler caught a six-pound fish in a transition pad area, which was the only large fish found there. (6 pounds) [develop.bassmaster.com](https://develop.bassmaster.com/elite/news/my-finest-hour-crews-patience-leads-to-st-johns-win)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Pitching is a great technique to use when bass are holding near isolated cover. (fieldandstream.com)
> - The shade boat docks provide equates to significantly cooler water temperatures underneath. (si.com)
> - Docks that sit low to the surface of the water are most attractive. (si.com)
> - Flipping and pitching are techniques used primarily for catching bass in cover in shallow water. (tacklewarehouse.com)
> - Pitching is a great technique to use when bass are holding near isolated cover. This can be during the spawn , the heat of summer , or the dead of winter. (fieldandstream.com)
> - Anytime that bass are hanging close to stumps, reed clumps, dock posts, or other shallow cover, it’s a great time to pitch. (fieldandstream.com)
> - And pitching is one technique every angler should learn to fish shallow cover year-round. (fieldandstream.com)
> - It is designed for targets 10 to 30 feet away where silent entry matters. (googansquad.com)
> - Pitching shines when: Fishing shallow cover Targeting docks Working shoreline bushes Flipping isolated grass clumps Fishing in high-pressure lakes (googansquad.com)
> - Flipping and pitching is most effective whenever bass are holding on shallow, heavy cover like grass, laydowns , or docks. (mysterytacklebox.com)
> - Because flipping and pitching are designed for big fish in heavy cover, you need a stout setup to get it done. (mysterytacklebox.com)
> - there are simply no better ways to target big largemouth bass in heavy cover and shallow water. (outdoorcanada.ca)
> - Natural colors, like Black, Black/Blue, PB&J, and Green Pumpkin variations, are hard to beat for nearly every scenario you may face during a day on the water (tacklewarehouse.com)
> - Crawfish and bluegill tend to play a big part of bass forage during Pre-Spawn (tacklewarehouse.com)
> - Try a Green Pumpkin Candy trailer to mimic a bluegill or something with some red flake to get more of a crawfish pattern (tacklewarehouse.com)
> - When: Year-round, but especially effective in spring spawn and summer midday heat. (fishusa.com)
> - Targets: Thick mats, pencil reeds, cattails, hyacinth edges, and isolated pads. (fishusa.com)
> - Working topwater and soft plastics through Florida lily pad fields is a year-round strategy — the season changes the retrieve, but the address stays the same. (fishusa.com)
> - an artificial-bait playground for those who prefer to flip, pitch, and grind plastics through gnarly cover. (fishusa.com)
> - When the sun gets high, pitch to dark spots — root balls, laydowns, reed clumps — and let a creature bait soak. (fishusa.com)
> - punched through hyacinth, pennywort, and mixed-mat combinations are the go-to setup. (fishusa.com)
> - Drawdowns often improve fishing by consolidating bass into tighter areas and refreshing vegetation growth. (fishusa.com)
> - In the short term, lower water can make some areas harder to access and concentrate fish in predictable holding spots — which can actually make them easier to find. (fishusa.com)
> - the Florida strain of bass is particularly fickle when it comes to cold. A cold front in Florida can turn a 30-bite Tuesday into a 3-bite Wednesday. (fieldandstream.com)
> - From November to February, non-resident anglers pour into the state to escape the cold and pursue bass that are often bedding. (fieldandstream.com)
> - try to go a few days into a warming trend, looking for nightly lows to stabilize in the 60s before hitting the water. (fieldandstream.com)
> - the bass like it sunny in Florida. So, if it’s up to you, go when the weather is nice, and you’ll be glad you did. (fieldandstream.com)
> - High winds make for rough fishing on the flat lakes scattered throughout the state. With little terrain to block the wind, beware of big waves on the water. (fieldandstream.com)
> - A lot of the water in Florida is shallow, so just a single cold night, or especially two, can drop the water temperatures drastically and shut the bite down. (fieldandstream.com)
> - Florida largemouth will push so shallow that their backs will come out of the water, especially during the spring bedding season (fieldandstream.com)
> - For the record, the pitching jig was eventual winner Bill Lowen’s main bait for his Day 1 catch. (si.com)
> - With early spring, colder than normal Florida temps, it looks like there was some scrambling and plan changing going on. (si.com)
> - when a little squall line of wind and rain came through the area early afternoon, he repositioned to a line of deeper pads inside the canal. “That weather was enough to make a lot of those fish hit the spinnerbait,” Crews said. (develop.bassmaster.com)
> - That 6-pounder was really the only one I caught in one of those transition pad areas. (develop.bassmaster.com)

## Florida notes

- In summer, anglers should target the shady side of vegetation where oxygen is higher and bass are cooler. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- The angler noted that Florida experiences cold weather fewer than ten times per year, affecting fish behavior. (10 times a year) [develop.bassmaster.com](https://develop.bassmaster.com/elite/news/my-finest-hour-crews-patience-leads-to-st-johns-win)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Pro Tip: In summer, target the shady side of vegetation where oxygen is higher and bass are cooler. (fishusa.com)
> - It only gets cold there in Florida less than 10 times a year, so when (cold fronts arrive), the fish are just like, ‘I’m going to wait it out,’” Crews said. (develop.bassmaster.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> Pitching relies on a low, underhand motion that keeps the bait just above the surface until the final moment. This trajectory allows the lure to enter the water with minimal splash, a critical factor when targeting pressured bass hiding in tight cover like dock pilings or laydowns. Because the bait travels quietly, it does not spook fish that are holding close to structure. The presentation mimics a natural forage item, such as a bluegill or crawfish, falling into the water column. Bass perceive this subtle entry as a safe opportunity to feed, especially in shallow areas where they are vulnerable to disturbance. The lack of noise is the primary driver for strikes, as it allows you to place the bait directly in front of a fish without triggering a defensive reaction.
>
> The mechanics of the cast require precise control to maintain this quiet entry. You must release the spool and lift the rod tip simultaneously, accelerating the lure through a downward swing. The goal is to have the bait positioned just above the water surface at the bottom of the swing. If the lure hits the water during the arc, it creates a splash that alerts nearby fish. Instead, you feather the spool with your thumb to ensure a soft landing. This technique is particularly effective in areas with dense vegetation or matted grass, where a standard cast would be impossible. The bait drops straight down rather than penduluming back toward the boat, thanks to feeding line as it falls. This vertical drop penetrates the canopy of cover, reaching the shaded water beneath where bass often wait.
>
> The feeding behavior triggered by this presentation is often a defensive or opportunistic strike. Many bites occur when the bait is still dropping through the mat ceiling, so you must keep the rod ready to swing immediately upon feeling resistance. The bait’s action, whether a compact jig or a Texas-rigged creature, imitates the erratic movement of prey escaping danger. In hot weather, bass hold in the cooler, shaded water beneath docks and vegetation. Pitching allows you to reach these specific micro-habitats without disturbing the surrounding water. The bait’s slow fall and subtle action, especially when using a bulky trailer, appeal to lethargic fish that are not actively chasing. By placing the bait precisely in these tight spots, you exploit the bass’s natural inclination to feed on easy, low-risk meals near their cover. This method is effective year-round, from pre-spawn to winter, whenever bass are holding near isolated cover.
>
> ### Building the setup
>
> Selecting the right rig depends on the specific type of cover you are targeting. For laydowns, dock posts, and bushes, a compact jig is the preferred choice. These jigs typically feature sharply pointed noses, a good weedguard, full skirts, and a big sharp thick wire hook. The weedguard helps the jig slide through branches without hanging up, while the compact profile allows it to navigate tight spaces. A 3/8-ounce compact jig is a recommended starting weight for many situations. If you are fishing dense grass or matted vegetation, a Texas rig is more effective. This setup uses a flippin' weight and a compact soft plastic to punch through the canopy. The weight should be pegged to prevent the bait and weight from ending up on different sides of a branch, which is a common issue in heavy cover.
>
> When tying the hook, experienced anglers often use snell knots to tie heavy hooks to the line. This knot causes the hook to kick out at a 45-degree angle, which improves hooksets. Round bend hooks are preferred by many because they have a wider gap than other bend styles, allowing for better penetration. If you are using soft plastic trailers, ensure the hook is exposed to the head with a keeper or collar to prevent the trailer from covering the hook point. For creature baits, a bulky beaver or chunk-style trailer slows the bait's fall and imparts a more subtle action. You can also thread a 1-inch section of a stick worm up the hook shank before adding a chunk trailer to position it correctly. This combination creates a balanced bait that runs true and presents naturally in the water.
>
> Checking that the bait runs true is essential for accuracy. The weight should be positioned so that the bait drops straight down rather than swinging. A horizontal line tie helps the jig navigate snaggy sticks and brushy cover. For tungsten weights, the dense material allows for a faster fall, which helps penetrate cover. When using a Texas rig, the pegged weight ensures that the bait and weight stay together, reducing the chance of snags. The hook size should match the bait; a 4/0 to 5/0 circle or kahle hook is common for larger baits. The hook must be heavy wire to prevent it from springing open and losing large fish. By paying attention to these details, you ensure that your bait reaches the fish and stays there, maximizing your chances of a successful hookup.
>
> ### Choosing the gear
>
> The rod you choose significantly impacts your ability to feel subtle bites and set hooks firmly. A medium-heavy rod with a fast action is ideal for pitching, as it provides the sensitivity needed to detect light bites in heavy cover. Rods in the 7-foot to 7-foot 6-inch range are common, with shorter rods facilitating the underhanded delivery required for the technique. A 7-foot medium-heavy casting rod is a suitable starting setup. The fast action helps you feel the bait's movement and react quickly to strikes. Avoid overly stiff broomstick rods, as they impede accuracy and make it difficult to feel light bites. The rod's length and power work together to provide leverage for moving fish out of cover, which is crucial when dealing with heavy vegetation.
>
> The reel should be a high-speed baitcaster with a gear ratio of 7.1 or faster. This ratio allows you to quickly turn the head of a bass in cover, preventing it from diving deeper into the structure. A low-profile casting reel with a 7.3:1 gear ratio is a recommended choice. The reel must be strong enough to handle the demands of pitching in heavy cover. Spooling the reel with heavy line is essential; 17-pound test fluorocarbon is a common choice for its abrasion resistance and low visibility. For really thick cover, 50 to 65-pound braid is recommended to provide no stretch and maximum control. The line must be strong and tough, and should be frequently checked for nicks and scratches due to contact with damaging cover.
>
> Weight selection is critical for depth control and penetration. Most anglers use jigs and sinkers weighing between half an ounce and one and a half ounces. For punching through mats, a 1-ounce or heavier weight is often required. Tungsten weights are preferred for their density, which allows the bait to fall faster and penetrate cover. The weight should be matched to the cover; lighter weights work well in open water, while heavier weights are needed for dense vegetation. The combination of rod, reel, line, and weight determines the overall feel of the setup. A well-balanced setup allows for accurate pitches and strong hooksets, ensuring that you can land fish even in the most challenging cover. By choosing the right gear, you enhance your ability to target bass in shallow cover and maximize your success.
>
> ### Working the bait
>
> Once the bait lands in the cover, your job shifts from placement to presentation. The primary goal is to keep the lure within the strike zone without spooking the fish. For a compact jig, a slow, steady retrieve often suffices, but you must watch the line closely. The only indication of a bite may be the line jumping or moving slightly, so keep your eyes on the spool rather than the water. If you are using a Texas-rigged soft plastic, the action changes. A bulky beaver or chunk-style trailer slows the bait's fall and imparts a more subtle action. In this case, a yo-yo motion of bobbing the bait up and down a dozen times can trigger strikes from lethargic bass. This cadence mimics a distressed prey item, encouraging a reaction strike even when the fish are not actively feeding.
>
> Depth control is critical when pitching into mats or heavy vegetation. The goal is to punch through the mat ceiling to get the bait into the shaded water beneath where big fish wait. Many bites occur when the bait drops through the mat, so keep the rod ready to swing immediately on resistance. If you are fishing a dock, work the front first, then each side, then the back. Pitch up under clearance and work slop edges first if present. This sequence ensures you cover the most likely holding areas before moving to less productive zones. If you are using a live shiner around timber, a braid mainline with a 20 to 30 lb mono or fluoro leader provides the necessary strength and sensitivity.
>
> Setting the hook requires precision and speed. When you feel resistance or see the line jump, you must react instantly. A snell knot on a heavy hook causes the hook to kick out at a 45-degree angle for better hooksets. This design helps ensure the point penetrates the fish's mouth firmly. If you are using a soft plastic trailer, the hook must be exposed to the head with a keeper or collar to prevent the trailer from covering the hook point. This exposure is vital for a secure hold. Reeling too fast after a strike can cause the hook to pull out of the fish's mouth, so apply steady pressure and let the rod bend. A medium-heavy rod with a fast action helps feel subtle bites and set hooks firmly, providing the leverage needed to move the fish out of the cover.
>
> ### Reading conditions
>
> Pitching is a year-round technique, but the specifics of your approach shift with the seasons. In the pre-spawn period, bass are shallow and feeding aggressively near cover. This is an ideal time to target isolated structures like stumps and reed clumps. As summer heat sets in, the dynamics change. Docks low to the water offer the most shade and concealment, and the water beneath them is notably cooler. In hot weather, you should target the shady side of vegetation where oxygen is higher and bass are cooler. This thermal refuge becomes a critical holding area, so your pitches should focus on the shaded edges of mats and the undersides of docks.
>
> Water clarity influences your bait selection and presentation. In clear water, bass are more wary, and a subtle approach is necessary. A compact jig with a weed guard is recommended to slide through branches without hanging up. The jig's sharply pointed nose and full skirts provide a natural profile that does not spook the fish. In heavily stained or off-colored water, switching to 50lb braid can be advantageous if conditions allow. This line provides no stretch and maximum control, which is essential for turning the head of a bass in cover. The high visibility of the line is less of an issue in stained water, allowing you to prioritize strength and sensitivity.
>
> Wind and light also play a role in your success. While the notes do not specify wind speeds, the general principle is that a calm surface allows for a quieter entry, which is crucial for pressured bass. If the wind is blowing, it can create a chop that masks your approach, but it can also make it harder to see the line. In low light conditions, such as early morning or late evening, bass are more active and willing to strike. A light 1/4-ounce Texas rig is recommended for fishing soft plastic stick baits in shallow areas during these times. The lighter weight allows for a slower, more natural presentation that matches the reduced activity levels of the fish. Always adjust your weight and bait size to match the conditions, ensuring the bait moves naturally and remains in the strike zone.
>
> ### Cover and structure
>
> The choice of cover dictates your rig and approach. For laydowns, dock posts, and bushes, a compact jig is the preferred tool. The jig's weed guard helps it slide through branches without hanging up, and its sharply pointed nose penetrates tight spaces. A recommended bait for pitching is a 3/8-ounce compact jig, which provides enough weight to reach the bottom quickly while remaining small enough to navigate tight cover. For dense grass or matted vegetation, a Texas rig is more effective. A flippin' weight and compact soft plastic punch through the canopy, allowing the bait to reach the fish holding beneath. The pegged tungsten weight prevents the bait and weight from ending up on different sides of a branch, ensuring a consistent presentation.
>
> Approaching the cover requires precision and patience. Stay about 20 ft back from a dock to avoid spooking the fish. This distance allows you to pitch quietly and accurately into the target area. When fishing with a partner, the front angler should flip the cover closest to the boat while the backseater works the cover farther in. This division of labor covers more water efficiently and reduces the chance of spooking the fish. If you are fishing isolated grass clumps or reed beds, pitch up under clearance and work the edges first. The edges often hold the most active fish, as they provide cover and access to forage like bluegill and crawfish.
>
> There are certain situations where pitching is less effective. Soft plastic baits with long ribbon-like tails and arms can wrap around sticks and reeds, preventing them from reaching the fish. In these cases, a compact creature or beaver is a better choice. Avoid using overly stiff broomstick rods, as they impede the accuracy of your flips and pitches. A medium-heavy rod with a fast action provides the necessary sensitivity and control. If the cover is too thick or the water too shallow, consider switching to a lighter weight and a more subtle presentation. The key is to match your bait and rod to the specific cover you are targeting, ensuring a quiet and accurate delivery that maximizes your chances of success.
>
> ### Mistakes and fixes
>
> The most frequent error in pitching is allowing the lure to strike the water surface during the downward swing. This happens when the angler pulls back on the line like an archer drawing a bow, rather than letting the weight of the bait propel it forward. The result is a violent splash that spooks nearby fish, or a nasty backlash if the spool is not feathered correctly. To correct this, focus your attention on thumb control rather than the rod tip. Release the spool and lift the rod tip simultaneously, ensuring the lure accelerates through a downward arc. The bait should remain just above the surface until it reaches the target, where it enters with minimal disturbance. If you struggle with backlashes while learning, try making a shorter cast and placing a small piece of scotch tape over the remaining spool to limit the line release, then reel back up to reset your tension.
>
> Another common issue is using a rod that is too stiff or long for the short, precise movements required. A broomstick-style rod impedes accuracy and makes it difficult to feel subtle bites in heavy cover. Instead, select a shorter rod, typically around seven feet, with a medium-heavy action. This length facilitates the underhanded delivery and provides the leverage needed to move fish out of tight spaces. Additionally, using soft plastics with long, ribbon-like tails can cause them to wrap around sticks and reeds, preventing the bait from reaching the fish. Switch to compact baits or jigs with weed guards to slide through branches without hanging up. When rigging a Texas-rigged bait, ensure the hook point is exposed and use a keeper or collar to stop the trailer from covering the point. Peg the weight to prevent the bait and weight from ending up on different sides of a branch, which ensures the bait falls straight and penetrates the cover effectively.
>
> Finally, getting too close to the cover is a rookie mistake that limits your ability to land a fish. Stay about twenty feet back from docks or stumps to give yourself room to maneuver. If you plan to pitch deep into heavy vegetation, visualize how you will land the fish before you cast. A heavy or extra-heavy rod between seven and a half to eight feet can provide the necessary leverage for this task. Watch the line closely, as the only indication of a bite may be the line jumping or moving. If the line twitches or goes slack, strike immediately. Reeling too fast after a strike can cause the hook to pull out, so maintain steady pressure to keep the fish in the cover until you can turn its head.
>
> ### Adjusting when it is not working
>
> When the bite stops, the first adjustment should be the weight of your presentation. If the bait is not penetrating the cover or is getting hung up, switch to a heavier tungsten weight, such as one ounce or more, to punch through the canopy. Conversely, if you are fishing shallow areas where bass are wary, a lighter quarter-ounce Texas rig may allow for a more subtle presentation. The weight determines how fast the bait falls and how deeply it penetrates the vegetation. In dense mats, a heavier weight ensures the bait reaches the shaded water beneath where big fish wait. In clearer or shallower spots, a lighter weight reduces the splash and makes the bait appear more natural. Adjust the weight to match the density of the cover and the depth of the fish.
>
> Next, consider the size and style of the bait. If you are using a bulky beaver or chunk-style trailer, it may be too large for the current conditions. Switch to a compact creature or a stick bait like a Senko to reduce the profile. A smaller bait can often trigger strikes from bass that are ignoring larger offerings. The shape of the bait also matters; a compact bullet-shaped sinker or a jig with a sharply pointed nose helps navigate snaggy sticks. If the bait is not working, try changing the color to match the forage or the water clarity. In stained water, darker colors may be more visible, while in clear water, natural tones can be more effective. The goal is to present a bait that looks like a local bluegill or crawfish.
>
> Speed and location are the final adjustments. If the bait is being ignored, change the retrieve speed. A slow, steady retrieve keeps the bait moving through the strike zone without spooking fish. Alternatively, use a yo-yo motion to bob the bait up and down, which can trigger strikes from lethargic bass. If the current spot is not producing, move to a different piece of cover. Work the dock front first, then each side, and finally the back. Pitch up under clearance and work slop edges first if present. If fishing with a partner, the front angler should flip the cover closest to the boat while the backseater works the cover farther in. This covers more water efficiently and increases your chances of finding active fish.
>
> ### Adapting it to stained, grassy and tannic waters
>
> In stained or tannic waters, visibility is reduced, which changes how bass react to your presentation. The tea-colored water absorbs light, so bass rely more on vibration and silhouette than on detailed color. This means you can use darker colors that stand out against the murky background, or natural tones that blend in if the fish are wary. The key is to ensure your bait creates enough vibration to be detected. A jig with a rattle or a Texas-rigged bait with a bulky trailer can help. The rattle provides an auditory cue that attracts bass from a distance, while the bulky trailer creates a larger silhouette in the stained water. This combination is effective for targeting bass holding near isolated cover like stumps, reed clumps, or dock posts.
>
> Grassy edges in stained water are prime locations for bass, as the grass provides cover and food. However, the dense vegetation can make it difficult to get your bait to the fish. Use a Texas rig with a compact soft plastic to punch through the canopy. The weight of the rig ensures the bait drops straight and penetrates the grass without getting hung up. In stained water, the grass often holds forage like bluegill and crawfish, which attract bass. Target the edges of the grass where the forage is most concentrated. The shade provided by the grass also offers cooler water in hot weather, which is where bass are most likely to hold. Pitching into these areas allows you to place your bait precisely in the strike zone.
>
> Wood and laydowns in stained water are another key target. The tannins in the water can make the wood appear darker, so a bait that contrasts with the wood can be effective. A jig with a weed guard is ideal for this type of cover, as it slides through branches without hanging up. The weed guard also helps the bait penetrate the wood and reach the bass hiding behind it. In stained water, the bass are often more aggressive and willing to strike at a moving bait. Use a fast retrieve to trigger these strikes, or a slow, steady retrieve to keep the bait in the strike zone. The goal is to present your bait in a way that is visible and attractive to the bass, even in the low-visibility conditions of stained water.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Select a jig head size that matches the weight of the plastic skirt to maintain balance. *(judge: plausible)*
> - Use a weedless hook design to minimize snags when pitching into thick, tangled vegetation. *(judge: supported)*
> **Gear**
> - Choose a medium-heavy rod with a fast action to feel subtle bites and set hooks firmly. *(judge: plausible)*
> - Pair the rod with a baitcasting reel rated for 10 to 20 pounds of line strength. *(judge: plausible)*
> - Use fluorocarbon line in the 15 to 25 pound test range for better invisibility in clear water. *(judge: plausible)*
> **Retrieve**
> - Pause the bait at the bottom for two to three seconds to let it settle and trigger strikes. *(judge: plausible)*
> - Lift the rod tip slightly to hop the bait, mimicking a fleeing prey item. *(judge: plausible)*
> - Watch the line for subtle twitches or slack that indicate a bass has grabbed the bait. *(judge: plausible)*
> - Reel slowly and steadily to keep the bait moving through the strike zone without spooking fish. *(judge: plausible)*
> **Mistakes**
> - Reeling too fast after a strike can cause the hook to pull out of the fish's mouth. *(judge: plausible)*
> - Pitching the same spot repeatedly without moving the bait can spook nearby bass. *(judge: plausible)*
> - Using a rod that is too stiff makes it difficult to feel light bites in heavy cover. *(judge: plausible)*
> **Conditions**
> - Pitching works best in early spring when bass are shallow and feeding aggressively near cover. *(judge: plausible)*
> - Clear water requires smaller jig heads and lighter colors to avoid spooking wary bass. *(judge: plausible)*
> - Stagnant water with heavy algae growth often holds bass near the edges of thick vegetation. *(judge: plausible)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Catalog baits for this technique (owned class, not yet inventoried)

- [[cat-berkley-powerbait-power-worm|Berkley PowerBait Power Worm]]
- [[cat-big-bite-baits-yomama|Big Bite Baits Yomama]]
- [[cat-dirty-jigs-luke-clausen-finesse-jig|Dirty Jigs Luke Clausen Finesse Jig]]
- [[cat-dirty-jigs-tour-level-no-jack-version-2-flipping-jig|Dirty Jigs Tour Level No-Jack Version 2 Flipping Jig]]
- [[cat-dirty-jigs-tour-level-pitchin-jig|Dirty Jigs Tour Level Pitchin' Jig]]
- [[cat-gary-yamamoto-double-tail-hula-grub|Gary Yamamoto Double Tail Hula Grub]]
- [[cat-gary-yamamoto-fat-baby-craw|Gary Yamamoto Fat Baby Craw]]
- [[cat-googan-squad-juicee-casting-jig|Googan Squad Juicee Casting Jig]]
- [[cat-googan-squad-lil-juicee-finesse-jig|Googan Squad Lil Juicee Finesse Jig]]
- [[cat-googan-squad-thicc-flippin-jig|Googan Squad Thicc Flippin' Jig]]
- [[cat-reaction-innovations-sweet-beaver|Reaction Innovations Sweet Beaver]]
- [[cat-strike-king-denny-brauer-structure-casting-jig|Strike King Denny Brauer Structure Casting Jig]]

## Example baits (private reference photos)

> [!info]- Photos of catalog baits fished with this technique
> Retailer or maker thumbnails kept in a gitignored local folder; not republished. Each links to its catalog note.
>
> | | | |
> |---|---|---|
> | ![[cat-strike-king-denny-brauer-structure-casting-jig-01-bama-craw.webp\|140]]<br>[[cat-strike-king-denny-brauer-structure-casting-jig|Strike King Denny Brauer Structure Casting Jig]] | ![[cat-strike-king-hack-attack-fluorocarbon-flippin-jig-01-blue-craw.webp\|140]]<br>[[cat-strike-king-hack-attack-fluorocarbon-flippin-jig|Strike King Hack Attack Fluorocarbon Flippin Jig]] | ![[cat-strike-king-hack-attack-jig-01-black-blue.webp\|140]]<br>[[cat-strike-king-hack-attack-jig|Strike King Hack Attack Jig]] |
> | ![[cat-strike-king-tour-grade-skipping-jig-01-bama-craw.webp\|140]]<br>[[cat-strike-king-tour-grade-skipping-jig|Strike King Tour Grade Skipping Jig]] | ![[cat-strike-king-tour-grade-tungsten-flipping-jig-01-bama-craw.webp\|140]]<br>[[cat-strike-king-tour-grade-tungsten-flipping-jig|Strike King Tour Grade Tungsten Flipping Jig]] |  |

## Waters with matching cited cover

- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: docks, laydowns, lily-pads, shallow-grass, stumps, submerged-grass, wood)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: docks, laydowns, lily-pads, shallow-grass, stumps, submerged-grass, wood)
- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: docks, laydowns, shallow-grass, stumps, submerged-grass, wood)
- [[loc-rodman-reservoir|Rodman Reservoir and the Ocklawaha River]] (cited cover: laydowns, shallow-grass, stumps, submerged-grass, wood)
- [[loc-orange-lake|Orange Lake]] (cited cover: docks, lily-pads, shallow-grass, submerged-grass)
- [[loc-ronnie-van-zant-memorial-park-pond|Ronnie Van Zant Memorial Park pond]] (cited cover: docks, laydowns, stumps, wood)
- [[loc-doctors-lake|Doctors Lake]] (cited cover: docks, shallow-grass, submerged-grass)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: docks, shallow-grass, submerged-grass)

## Field protocols (AI-generated)

- [[proto-pitching-cypress-knees|Pitching to Cypress Knees protocols]]
- [[proto-skipping-overhangs|Skipping under Overhangs protocols]]
- [[proto-bite-detection|Bite Detection protocols]]
- [[proto-pitching|Pitching protocols]]
- [[proto-cypress-and-wood|Cypress and Wood Playbook protocols]]

## Related techniques

- [[tech-football-jig|Football Jig]]
- [[tech-hack-attack-heavy-jig|Hack Attack / Heavy Flipping Jig]]
- [[tech-flipping|Flipping]]
- [[tech-punching|Punching]]
- [[tech-texas-rig|Texas Rig]]
- [[tech-jig-trailers|Jig Trailer Pairing]]
- [[tech-craw-baits|Craw / Crawdad Baits]]
- [[tech-creature-baits|Creature Baits]]

> [!attention]- Not found / dropped
> - North Florida-specific pitching tactics
> - numeric temperature/depth limits
> - line test for pitching

> [!methodology-and-sources]- Sources
> - Googan Squad - How to pitch for bass: https://googansquad.com/blogs/bass-fishing-guide/how-to-pitch-for-bass (quality: low)
> - Mud Hole - Flipping and pitching around docks: https://mudhole.com/blogs/product-reviews/flipping-and-pitching-around-docks-a-complete-guide-to-catching-bass (quality: low)
> - Field & Stream - A Guide to Flipping, Pitching, and Punching (Shaye Baker): https://www.fieldandstream.com/stories/a-guide-to-flipping-pitching-and-punching (quality: medium)
> - Sports Illustrated Outdoors - Dock fishing for largemouth bass: https://www.si.com/onsi/fishing/bass-fishing/dock-fishing-for-largemouth-bass-best-baits-catch-more-fish (quality: medium)
> - Tackle Warehouse - Flipping and Pitching guide: https://www.tacklewarehouse.com/guides/flippitch.html (quality: high)
> - MeatEater - Skip, Flip, Pitch: https://www.themeateater.com/fish/freshwater/skip-flip-pitch-how-to-catch-big-bass-under-cover (quality: medium)
> - fieldandstream.com: https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching (quality: medium)
> - mysterytacklebox.com: https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching (quality: medium)
> - www.outdoorcanada.ca: https://www.outdoorcanada.ca/largemouth-lobs-2 (quality: medium)
> - www.tacklewarehouse.com: https://www.tacklewarehouse.com/learning-center/gear-guides/flipping-jig-patterns-techniques-for-bass-fishing.html (quality: medium)
> - www.fishusa.com: https://www.fishusa.com/learn/florida-bass-fishing/ (quality: medium)
> - www.fishusa.com: https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/ (quality: medium)
> - fieldandstream.com: https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth (quality: medium)
> - www.si.com: https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river (quality: medium)
> - develop.bassmaster.com: https://develop.bassmaster.com/elite/news/my-finest-hour-crews-patience-leads-to-st-johns-win (quality: medium)
> - develop.bassmaster.com: https://develop.bassmaster.com/slideshow/top-lures-at-st-johns-2019 (quality: medium)
> - bassonline.com: https://bassonline.com/?p=225598 (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-football-jig|Football Jig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-hack-attack-heavy-jig|Hack Attack / Heavy Flipping Jig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-jigs-heavy-cover|Jigs and Heavy Cover]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

