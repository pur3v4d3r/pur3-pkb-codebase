---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/hard-baits
- fishing/bass
- fishing/jerkbait
aliases:
- Floating Minnow Twitching
- floating jerkbait
- Rapala Original Floater
- floating minnow
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-hard-baits]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-suspending-jerkbait]]'
- '[[tech-jerkbait-cadence]]'
- '[[tech-slow-sink-shad]]'
technique_slug: floating-minnow-twitch
family: hard-baits
flagship: false
seasons:
- pre-spawn
- spawn
- post-spawn
- summer
- fall
clarities:
- stained
depth_min_ft: 0
depth_max_ft: 10
cover: []
forage:
- minnow
target_species:
- largemouth bass
bait_classes:
- floating-jerkbait
model_categories:
- jerkbait
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 4
claim_count: 56
ai_claim_count: 11
source_count: 7
filter_season: pre-spawn
filter_clarity: stained
---
# Floating Minnow Twitching

> [!abstract] Overview
> Floating minnow baits (e.g. Rapala Original Floater) are cast past a target and brought back with wrist twitches and pauses, letting the bait float still until the rings fade. Sources agree on varying cadence and pause length; they can be fished at the surface or just under it.
> Part of [[moc-technique-hard-baits|the Hard Baits family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Floating Minnow Twitching]
[**Family**:: Hard Baits]
[**Baits-in-vault**:: 4]
[**Cited-claims**:: 56]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-spawn|spawn]], [[moc-season-post-spawn|post-spawn]], [[moc-season-summer|summer]], [[moc-season-fall|fall]]
> - water: stained
> - depth: 0 to 10 ft
> - forage: minnow

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ● spawn ● post-spawn ● summer ●    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ○ muddy ○ clear             │
│ Cover         -                                              │
│ Forage        minnow                                         │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ██████████··········
            0 to 10 ft
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Fish follows the lure but does not strike"| A0["Keep reeling rather than slowing down to maintain the chase."]
  Q -->|"Fish swipes at the bait without taking it"| A1["Do not pull the bait out; pop it again to let the fish eat it."]
  Q -->|"Bait is near grass or cover in shallow water"| A2["Use a smaller diving bill to keep the bait shallow and avoid snags."]
  Q -->|"Water is stained or forage has a gold cast"| A3["Switch to a lure with gold sides and a black back."]
  Q -->|"Casting a surface lure into spooky fish territory"| A4["Wait at least 30 seconds before starting the retrieve."]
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

- Iaconelli adds a split ring or snap to the nose eye for a better shimmy. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2017/05/rapalas-original-floater/)
- He swaps the rear treble for a feathered treble of the same size. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2017/05/rapalas-original-floater/)
- The size of the jerkbait bill should be selected to match the depth of the water, typically aiming for the bait to run at half the water depth. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/how-to-fish-a-jerkbait-for-bass-includes-basic-tips-for-beginners)

> [!evidence]- Source wording (verbatim, verified against the page)
> - First, I add a split ring or a snap to the nose eye. I think that gives it a better shimmy on the jerk. (blog.mikeiaconelli.com)
> - Second, I replace the rear treble hook with a feathered one, same size. (blog.mikeiaconelli.com)
> - So if I'm fishing six foot of water, I'll fish a three foot diving jerkbait. If I'm fishing 10 foot of water, I want one that dive, is around five foot. (monsterbass.com)

## Gear and specs

- Iaconelli's outfit: a 7 ft 6 in medium-action spinning rod. (7.5 ft) [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2017/05/rapalas-original-floater/)
- His preferred bass sizes are F09, F11 or F13. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2017/05/rapalas-original-floater/)
- Use a mono leader on a floating bait because fluorocarbon sinks and draws it down. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2017/05/rapalas-original-floater/)
- Two color choices: gold sides/black back for stained water or gold forage. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2017/05/rapalas-original-floater/)
- Silver and black is the top color choice as it imitates a wide variety of baitfish like shad. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5243/classic-lures-rapala-original-floating-minnow)
- Lure sizes can range from smaller than a thumb for trout to 7-inch versions for pike, muskies, and big largemouths. (7 inch) [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5243/classic-lures-rapala-original-floating-minnow)
- A size 30 spinning reel is paired with the rod for this technique. (30 size) [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2017/05/rapalas-original-floater/)
- Monofilament leader is preferred over fluorocarbon because it helps keep the floating bait at the surface. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2017/05/rapalas-original-floater/)
- A six or seven-speed reel is preferred, but the specific speed is less important because the rod is used to work the bait rather than the reel. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/hitting-grass-tops-and-edges-with-a-jerkbait)
- A medium power baitcasting rod between six feet six inches and seven feet long with a fast action is recommended for controlling the bait and setting hooks. (6.5-7 feet) [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/how-to-fish-a-jerkbait-for-bass-includes-basic-tips-for-beginners)
- Fluorocarbon line with a test strength of 10 to 12 pounds is the recommended line type and weight for this technique. (10-12 pounds) [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/how-to-fish-a-jerkbait-for-bass-includes-basic-tips-for-beginners)
- Using lighter line allows the jerkbait to dive deeper, while heavier line causes it to run shallower, allowing anglers to adjust depth. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/how-to-fish-a-jerkbait-for-bass-includes-basic-tips-for-beginners)
- A Heddon Torpedo propeller bait is recommended for creating significant surface disturbance to attract schooling fish. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5357/topwater-tactics-spring-bass)
- An ideal setup for this technique uses a medium-light baitcasting rod and reel spooled with 10 or 12 pound test line. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5357/topwater-tactics-spring-bass)
- A suitable alternative rig is a medium action spinning rod and reel combo using 10-pound test fishing line. (10 pound) [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5357/topwater-tactics-spring-bass)

> [!evidence]- Source wording (verbatim, verified against the page)
> - I start with a 7 foot, 6 inch medium action spinning rod. (blog.mikeiaconelli.com)
> - My preference for bass fishing is the F09, F11 or F13. (blog.mikeiaconelli.com)
> - Fluorocarbon would draw it down. (blog.mikeiaconelli.com)
> - I switch to gold sides and a black back. (blog.mikeiaconelli.com)
> - Silver and black is the top color and imitates a wide variety of baitfish like shad well. (1source.basspro.com)
> - Sizes to use can range from lures smaller than you thumb for trout to 7-inch versions for pike, muskies and big largemouths. (1source.basspro.com)
> - I add a 30 size spinning reel to that rod. (blog.mikeiaconelli.com)
> - The mono is critical. This is a floating bait. The monofilament helps keep it up. Fluorocarbon would draw it down. (blog.mikeiaconelli.com)
> - And then for me, I like a six or seven speed reel. Doesn't really matter because again, I'm working the bait with the rod, not the reel, so it's whatever you're comfortable with. (monsterbass.com)
> - most often it's a six foot six to a seven foot bait casting rod medium. I like a fast action rod just to standard tape around the rod (monsterbass.com)
> - and then 10 to 12 pound fluorocarbon line. If I want that bait to dive deeper, I'm going to go with lighter line. (monsterbass.com)
> - If I want that bait to dive deeper, I'm going to go with lighter line. If I want that big to dive shallower, I'm going to go with heavier line. (monsterbass.com)
> - A legendary topwater lure, Heddon Torpedo propeller baits create a tremendous splashing disturbance that;s great for schooling fish feeding on or near the water's surface. (1source.basspro.com)
> - An ideal rig would be a medium-light baitcasting rod/reel spooled with 10 or 12 lb. fishing line. (1source.basspro.com)
> - A suitable alternate would be a medium action spinning rod / reel fishing combo like the Bass Pro Shops Johnny Morris CarbonLit 2.0 Spinning Combo with 10-pound test fishing line. (1source.basspro.com)

## Retrieve and presentation

- Cast past the target and bring the bait back with twitches, pausing every so often. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2017/05/rapalas-original-floater/)
- During pauses let the bait float up and sit motionless until rings disappear. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2017/05/rapalas-original-floater/)
- Vary speed and cadence until you find what the fish want; it changes through the day. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2017/05/rapalas-original-floater/)
- Let the bait rest until ripples vanish, give a couple of quick twitches, then rest again. [themeateater.com](https://www.themeateater.com/fish/general/how-to-catch-more-fish-on-jerkbaits)
- The splash on landing can attract fish and the following twitches trigger the strike. [themeateater.com](https://www.themeateater.com/fish/general/how-to-catch-more-fish-on-jerkbaits)
- Floating action is often used for pauses, but many strikes also come from not letting the lure sink. [themeateater.com](https://www.themeateater.com/fish/general/how-to-catch-more-fish-on-jerkbaits)
- Pros commonly favor twitch, twitch, pause for twitched baits, adjusting intensity and pause to conditions and mood. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/twitch-twitch-pause)
- Twitch intensity and pause length vary with water, weather and fish mood. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/twitch-twitch-pause)
- Speed-fishing: reel as fast as you can once it lands. [themeateater.com](https://www.themeateater.com/fish/general/how-to-catch-more-fish-on-jerkbaits)
- Twitching the lure in place is an effective presentation that drives bass to strike. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5243/classic-lures-rapala-original-floating-minnow)
- Violent jerking followed by long pauses is effective for goading strikes from northern pike and muskies. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5243/classic-lures-rapala-original-floating-minnow)
- V-waking the lure slowly on the surface without diving is deadly on striped bass in both freshwater and saltwater. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5243/classic-lures-rapala-original-floating-minnow)
- During pauses, the lure should be allowed to float to the surface and lie still until the rings disappear. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2017/05/rapalas-original-floater/)
- Anglers should vary the speed and cadence of twitches to match what the fish want during the day. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2017/05/rapalas-original-floater/)
- The bait should be kept just subsurface, diving about a foot and a half with 12-pound line, to stay above deeper grass and avoid snags. (1.5 foot) [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/hitting-grass-tops-and-edges-with-a-jerkbait)
- Anglers should wait for the fish to pull the bait down and feel tension before setting the hook, rather than jerking immediately upon seeing a strike. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5357/topwater-tactics-spring-bass)
- The retrieve involves twitching the bait with the rod tip to bob the head down with minimal forward movement, then waiting for ripples to spread. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5357/topwater-tactics-spring-bass)
- The rod is held near the water's surface, and the rodtip is jerked in a steady cadence with the wrists to create a zigzag action. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5357/topwater-tactics-spring-bass)
- A continuous retrieve is usually most effective, but pausing the bait beside cover and restarting the walking action can trigger a strike. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5357/topwater-tactics-spring-bass)
- After casting a surface lure, an angler should wait at least 30 seconds before starting the retrieve to let spooky fish settle. (30 seconds) [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5357/topwater-tactics-spring-bass)
- When working long linear structure like banks or weedlines, position the boat to make long casts parallel to the structure to keep the bait in the strike zone. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5357/topwater-tactics-spring-bass)
- When targeting single objects like stumps on sunny days, position the boat to cast specifically to the shadowed side where bass are likely to hold. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5357/topwater-tactics-spring-bass)

> [!evidence]- Source wording (verbatim, verified against the page)
> - all you really have to do is throw past your target and bring the bait back with twitches (blog.mikeiaconelli.com)
> - let it float up to the surface and lie perfectly still until the rings disappear. (blog.mikeiaconelli.com)
> - Vary your speed and cadence until you find what the fish want. (blog.mikeiaconelli.com)
> - Let it rest on the water for a few seconds until the ripples around it completely disappear. Once the ripples fade, give the lure a couple of quick twitches, and then let it rest again. (themeateater.com)
> - Often, the initial splash from the lure hitting the water will attract fish to the floating jerkbait, and the following twitches will trigger a strike. (themeateater.com)
> - Most anglers utilize this floating action to pause during the retrieve, but you can also get a lot of strikes by not allowing the lure to sink at all. (themeateater.com)
> - the pros favor the twitch, twitch, pause cadence for triggering strikes. (mysterytacklebox.com)
> - the intensity of the twitch and length of pause varies with each lure depending on water and weather conditions and the mood of the fish. (mysterytacklebox.com)
> - To speed fish a jerkbait, cast the lure towards your target and then start reeling as fast as you can as soon as it hits the water. (themeateater.com)
> - Twitching the lure in place drives bass crazy. (1source.basspro.com)
> - Violent jerking followed by long pauses will goad strikes from northern pike and muskies. (1source.basspro.com)
> - V-waking the lure slowly on top so it creases the surface but doesn't dive under it is deadly on striped bass in both freshwater and the brine. (1source.basspro.com)
> - While it’s in the pause let it float up to the surface and lie perfectly still until the rings disappear. (blog.mikeiaconelli.com)
> - Vary your speed and cadence until you find what the fish want. And remember, that’ll change as the day wears along. (blog.mikeiaconelli.com)
> - Since this is a rising jerkbait, I want to keep it just subsurface. So this is only diving down about a foot and a half with this 12-pound line. Could probably get it to go a little bit deeper, but this is working out perfect because then I'm not getting all the way down into that deeper grass (monsterbass.com)
> - When the strike came, I stifled my jerk reflex and waited for the fish to pull the bait down. Then, when I felt tension, I set back, and in short order a surprised three-pounder was flopping in my net. (1source.basspro.com)
> - Then, simply twitch the bait with the rodtip, bobbing the head down with a minimum of forward movement. Next, wait for these new ripples to spread away, then repeat this process. (1source.basspro.com)
> - The rod is held near the water's surface, and the rodtip is jerked in a steady cadence with the wrists. When done properly, this causes the bait to walk back and forth through the water with a pronounced zigzag action. (1source.basspro.com)
> - Normally, a continuous retrieve is most effective on bass. However, if some object lies along its path, the angler might pause the bait momentarily beside the cover, then start the walking action again. (1source.basspro.com)
> - After casting a surface lure, an angler should wait at least 30 seconds before starting his retrieve. This allows spooky fish to get over the intrusion of the bait in their territory (1source.basspro.com)
> - a fisherman working long linear structure (banks, weedlines, docks) should position his boat so he can make long casts parallel to the structure. This allows him to keep his bait in the prime strike zone through most of the retrieve. (1source.basspro.com)
> - on sunny days bass like to hang in shadows next to stumps or logs, so this fisherman should hold that first cast until he can hit the shadowed side. (1source.basspro.com)

## Common mistakes

- If a fish follows, keep reeling rather than slowing. [themeateater.com](https://www.themeateater.com/fish/general/how-to-catch-more-fish-on-jerkbaits)
- Using braid line is a mistake because it is too supple and moves around, causing the lure to stick out poorly and resulting in frequent hook snags. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/hitting-grass-tops-and-edges-with-a-jerkbait)
- Do not pull the bait out when a fish swipes at it; instead, pop it again a couple of times to allow the fish to come up and eat it. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/hitting-grass-tops-and-edges-with-a-jerkbait)
- Using a deep-diving bill in shallow water with grass or cover can cause the bait to snag, so a smaller bill should be used in such areas. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/how-to-fish-a-jerkbait-for-bass-includes-basic-tips-for-beginners)
- Anglers must maintain constant eye contact with the bait because bass often suck floating minnows under rather than smashing them, making visual detection critical. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5357/topwater-tactics-spring-bass)

> [!evidence]- Source wording (verbatim, verified against the page)
> - If you spot a fish chasing your lure, keep reeling. If you slow down, that fish might lose interest and quit chasing. (themeateater.com)
> - If you go with braid, it's just so supple and moves around, it doesn't stick out in front of that bait very well. And you're going to get snagged in the hooks a lot. So monofilament or Fluorocarbon, you'll be a lot better off. (monsterbass.com)
> - And like I said before, don't pull your bait out when they swipe it. I had multiple fish come up and swipe and flash on this bait, pop it again a couple times and they come up and ate it. (monsterbass.com)
> - I'm obviously going to go with the smaller diving bill. I want that bait to dive shallower because I don't want to snag up in the grass. (monsterbass.com)
> - when fishing topwaters, it is imperative for anglers to keep constant eye contact with their baits and to concentrate on working it as effectively as possible. Sometimes, especially with floating minnows, bass suck the bait under instead of smashing it. (1source.basspro.com)

## Conditions: season, clarity, depth, temperature

- Original Floater catches bass from early spring to late fall. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2017/05/rapalas-original-floater/)
- Silver/black for clear water with silver forage; gold for stained water. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2017/05/rapalas-original-floater/)
- Most jerkbaits are fished in 3-10 ft unless weighted. (3-10 ft) [themeateater.com](https://www.themeateater.com/fish/general/how-to-catch-more-fish-on-jerkbaits)
- The lure works well trolled on flatlines, using downriggers, and cast and retrieved for virtually all gamefish species. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5243/classic-lures-rapala-original-floating-minnow)
- The lure is effective for catching bass from early spring into late fall. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2017/05/rapalas-original-floater/)
- Silver-colored lures are recommended for clear water with silver forage, while gold is used for stained water or gold forage. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2017/05/rapalas-original-floater/)
- The technique is effective on cloudy days with clear water, allowing fish to see the jerkbait on the edges of weeds. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/hitting-grass-tops-and-edges-with-a-jerkbait)
- The method works well around submerged brushpiles, especially those located near docks or other structures. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5357/topwater-tactics-spring-bass)
- Bass are more likely to strike during the twitching phase of the retrieve rather than when the lure first enters their range. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5357/topwater-tactics-spring-bass)
- Slender minnows are best for the pre-spawn period when water is calm and relatively clear. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5357/topwater-tactics-spring-bass)
- Surface activity begins up to two weeks earlier on smaller, shallower waters like stock ponds and oxbows than on large reservoirs. (two weeks) [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5357/topwater-tactics-spring-bass)

> [!evidence]- Source wording (verbatim, verified against the page)
> - catch bass from early spring into late fall. (blog.mikeiaconelli.com)
> - I switch to gold sides and a black back. (blog.mikeiaconelli.com)
> - Most anglers only fish jerkbaits in three to 10 feet of water (themeateater.com)
> - Extremely versatile, the Rapala lures work well trolled on flatlines, using downriggers, and cast and retrieved for virtually all gamefish species. (1source.basspro.com)
> - They’ll catch bass from early spring into late fall. (blog.mikeiaconelli.com)
> - If the water’s clear and the forge is silver, I go with silver sides and a black back. Rapala calls it Silver. If the water’s stained or the forage has a gold cast to it, I switch to gold sides and a black back. (blog.mikeiaconelli.com)
> - Nice cloudy day like today, the spot here, this little lake, it's pretty, pretty clear. So they can see this jerkbait on the edges of these weeds. (monsterbass.com)
> - I tied on a Heddon Torpedo topwater lure , then idled into a line of docks whose owners had sunken brushpiles around these structures to attract crappie. (1source.basspro.com)
> - Those fish never hit when the lure first gurgled into range. Instead, it was the twitching that changed their mood from neutral to aggressive. (1source.basspro.com)
> - Again, slender minnows are tops for the pre-spawn period when water is calm and relatively clear. (1source.basspro.com)
> - Therefore, surface activity normally begins up to two weeks earlier on stock ponds, watershed lakes, oxbows and sloughs than it does on large reservoirs in the same region. (1source.basspro.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The floating minnow mimics a distressed baitfish, triggering a predatory response in bass that are holding near the surface. By casting past your target and retrieving with short, sharp twitches, you create a zigzag action that resembles a wounded minnow darting away from danger. This movement is critical because bass often strike during the twitching phase rather than when the lure first enters their range. The visual cues are amplified in clear to slightly stained water, where the fish can track the bait's erratic path. You should let the bait float up and sit motionless until the rings disappear, presenting a vulnerable profile that invites a strike. This pause allows the fish to come up and eat the bait, rather than just swiping at it. The splash on landing can also attract fish, setting the stage for the following twitches to trigger the final attack.
>
> Understanding the bait's behavior is key to success. The lure should be kept just subsurface, diving about a foot and a half with 12-pound line, to stay above deeper grass and avoid snags. This depth control is essential for maintaining the floating action that defines the technique. If you use a deep-diving bill in shallow water, the bait may snag, so a smaller bill is better suited for such areas. The bait's internal ballast is designed for precise floating action, so avoid adding external weights that could disrupt this balance. By keeping the bait in the strike zone, you increase your chances of connecting with fish that are actively feeding on minnows.
>
> The feeding behavior of bass is influenced by the bait's movement and the environment. In calm, relatively clear water during pre-spawn, slender minnows are particularly effective. The bait's ability to mimic a wide variety of baitfish, such as shad, makes it a versatile choice. When working long linear structure like banks or weedlines, position the boat to make long casts parallel to the structure to keep the bait in the strike zone. This approach ensures that the bait remains in the area where bass are likely to hold. By varying the speed and cadence of your twitches, you can match what the fish want during the day, increasing your success rate.
>
> ### Building the setup
>
> Start by selecting a medium-action spinning rod, roughly seven and a half feet long, paired with a size thirty spinning reel. This combination provides the necessary leverage for controlling the bait and setting hooks without excessive strain on your wrist. Spool the reel with monofilament line, specifically a test strength between ten and twelve pounds. Monofilament is preferred over fluorocarbon because the latter sinks and draws the floating bait down, whereas mono helps keep the lure at the surface. If you prefer a baitcasting setup, a medium-light rod between six and a half and seven feet works well, but the spinning outfit remains a reliable choice for this presentation. The line choice directly impacts depth; lighter line allows the jerkbait to dive deeper, while heavier line causes it to run shallower, giving you a tool to adjust the bait's position in the water column.
>
> For the lure itself, choose a size that matches your target species, ranging from smaller than a thumb for trout to seven-inch versions for larger bass. When rigging, consider adding a split ring or snap to the nose eye to improve the shimmy action. You might also swap the rear treble for a feathered treble of the same size to add attraction. Color selection depends on water clarity; in stained water, gold sides with a black back or gold forage colors work well, while silver and black imitate a wide variety of baitfish like shad in clearer conditions. Avoid using braid line, as its suppleness causes the lure to stick out poorly and results in frequent hook snags. Do not add external weights, as the bait's internal ballast is designed for precise floating action, and adding lead can disrupt this balance.
>
> Before casting, check that the bait runs true by observing its movement in a bucket or calm water. The bill size should match the depth of the water, typically aiming for the bait to run at half the water depth. In shallow areas with grass or cover, use a smaller bill to prevent snags, as a deep-diving bill can tangle in vegetation. Ensure the treble hooks are sharp and free to move, and verify that the line is tied securely to the nose ring. A quick test cast will reveal if the bait wobbles or dives unpredictably, allowing you to make adjustments before heading to the water. This preparation ensures that your twitches translate into a natural, zigzag action rather than a chaotic tumble, which is critical for triggering strikes from wary bass.
>
> Finally, position your boat to make long casts parallel to linear structure like banks or weedlines, keeping the bait in the strike zone. When targeting single objects like stumps on sunny days, cast specifically to the shadowed side where bass are likely to hold. This strategic positioning, combined with a properly rigged and balanced bait, sets the stage for effective twitching. The goal is to present a minnow that mimics a wounded baitfish darting away from danger, and a well-prepared setup is the foundation for that success.
>
> ### Choosing the gear
>
> Selecting the right gear is fundamental to mastering the floating minnow technique. A medium-action spinning rod between six feet six inches and seven feet long is ideal for controlling the bait and setting hooks. This rod length provides the necessary leverage and sensitivity to feel the subtle movements of the bait. Pairing this rod with a size 30 spinning reel ensures a balanced setup that allows for smooth casting and retrieval. The reel's speed is less important because the rod is used to work the bait rather than the reel. This setup is well-suited for the precise twitches and pauses required to trigger strikes from bass.
>
> Line choice plays a significant role in depth control and feel. Monofilament line with a test strength of 10 to 12 pounds is recommended for this technique. This line type is preferred over fluorocarbon because it helps keep the floating bait at the surface. Using lighter line allows the jerkbait to dive deeper, while heavier line causes it to run shallower, giving you the ability to adjust the bait's depth as needed. This flexibility is crucial for adapting to different water conditions and fish behavior. The stretch in monofilament also provides a softer presentation, which can be more appealing to wary fish.
>
> The combination of rod, reel, and line affects the overall feel and hookup efficiency. A medium-light baitcasting rod and reel spooled with 10 or 12 pound test line is another suitable option for this technique. This setup offers excellent control and sensitivity, making it easier to detect and react to strikes. When a fish follows, keep reeling rather than slowing, as this can help maintain tension and increase the likelihood of a successful hookup. By choosing the right gear, you can enhance your ability to present the bait effectively and connect with more fish.
>
> ### Working the bait
>
> Hold your rod tip near the water's surface and use your wrists to jerk the line in a steady cadence. This creates a zigzag action that mimics a distressed baitfish darting away from danger. You can vary the intensity of these twitches based on the fish's mood, ranging from subtle nudges to more aggressive pulls. After each twitch, let the bait drift sideways to present a vulnerable profile. The key is to pause long enough for the bait to float up and sit motionless until the rings disappear completely. This stillness is often what triggers the strike, as bass are more likely to attack during the twitching phase rather than when the lure first enters their range.
>
> Depth control is critical for avoiding snags and staying in the strike zone. With a twelve-pound test line, the bait typically runs about a foot and a half deep, which keeps it above deeper grass. If you need to adjust this depth, remember that lighter line allows the bait to dive deeper, while heavier line keeps it shallower. You must maintain constant eye contact with the bait because bass often suck floating minnows under rather than smashing them. Visual detection is critical here. If you see a fish follow, keep reeling rather than slowing down to maintain pressure.
>
> When a strike occurs, wait for the fish to pull the bait down and feel tension before setting the hook. Jerking immediately upon seeing a strike can result in missed opportunities. Instead, feel for a distinct thump or heavy drag on the line to distinguish a real strike from a snag. If a fish swipes at the bait but does not commit, do not pull it out. Pop it again a couple of times to allow the fish to come up and eat it. This persistence often converts a hesitant swipe into a solid hookup. The splash on landing can also attract fish, so the initial presentation is just as important as the retrieve.
>
> ### Reading conditions
>
> This technique is effective from early spring into late fall, covering pre-spawn, spawn, post-spawn, summer, and fall periods. In pre-spawn conditions, when water is calm and relatively clear, slender minnows are the best choice. Surface activity begins up to two weeks earlier on smaller, shallower waters like stock ponds and oxbows than on large reservoirs. This timing allows you to target fish that are becoming active earlier in the day. The method works well on cloudy days with clear water, allowing fish to see the jerkbait on the edges of weeds. Light conditions play a significant role in how the bait is perceived, so adjust your presentation accordingly.
>
> Water clarity dictates your color choice. For stained water or gold forage, a lure with gold sides and a black back is ideal. In clear water with silver forage, such as shad, silver and black is the top color choice. This imitation of a wide variety of baitfish makes the lure versatile across different conditions. The technique excels in clear to slightly stained water where visual cues trigger predatory responses. You should target areas with scattered brush or timber where bass ambush prey moving through open water.
>
> Wind and light also influence your approach. On sunny days, position your boat to cast specifically to the shadowed side of stumps where bass are likely to hold. This strategic placement increases your chances of finding fish that are using the shade for cover. The retrieve speed and cadence should vary with water, weather, and fish mood. It changes through the day, so you must be willing to adjust your presentation. Speed-fishing by reeling as fast as you can once the bait lands can be effective in certain conditions, but a more controlled twitch and pause is often more productive. Listen to the water and let the fish dictate your rhythm.
>
> ### Cover and structure
>
> The method works well around submerged brushpiles, especially those located near docks or other structures. These areas provide the ambush points that bass prefer. When working long linear structure like banks or weedlines, position the boat to make long casts parallel to the structure. This keeps the bait in the strike zone for a longer duration, increasing your odds of a hit. The bait should be kept just subsurface to stay above deeper grass and avoid snags. This depth control is essential when fishing near cover that extends close to the surface.
>
> When targeting single objects like stumps on sunny days, position the boat to cast specifically to the shadowed side where bass are likely to hold. This approach takes advantage of the fish's natural behavior to seek cover from the sun. The lure's floating action is often used for pauses, but many strikes also come from not letting the lure sink. This subtle movement can be deadly in these scenarios. You should avoid casting directly over heavy cover, as this risks tangling the treble hook in branches or weeds. Instead, aim for the open water adjacent to the cover where fish are lying in wait.
>
> Using a deep-diving bill in shallow water with grass or cover can cause the bait to snag, so a smaller bill should be used in such areas. This adjustment ensures the bait runs at the correct depth for the conditions. The size of the jerkbait bill should be selected to match the depth of the water, typically aiming for the bait to run at half the water depth. This precision helps you present the bait in the exact zone where fish are holding. Skip areas with heavy vegetation that cannot be navigated without constant snags, and focus on the open water edges where the bait can move freely. This selective approach maximizes your efficiency and keeps your presentation clean.
>
> ### Mistakes and fixes
>
> One frequent error involves line selection, where anglers often reach for braid due to its sensitivity. However, braid is too supple for this presentation, causing the lure to stick out poorly and resulting in frequent hook snags. The solution is to switch to monofilament, which helps keep the floating bait at the surface and provides the necessary stretch for soft presentations. If you are using a fluorocarbon leader, note that it sinks and draws the bait down, so a mono leader is preferred to maintain that critical floating action. Another common mistake is using a deep-diving bill in shallow water with grass or cover. This causes the bait to snag, so you should select a smaller bill that matches the depth of the water, typically aiming for the bait to run at half the water depth. This adjustment keeps the lure above deeper grass and avoids the frustration of constant tangles.
>
> Visual oversight is another significant pitfall. Many anglers lose focus on the bait, assuming they will feel a strike. Bass often suck floating minnows under rather than smashing them, making visual detection critical. You must maintain constant eye contact to see the subtle movement that indicates a fish has the bait. If you miss this cue, you might pull the bait out when a fish swipes at it. Instead of reeling in immediately, pop it again a couple of times to allow the fish to come up and eat it. This patience transforms a missed opportunity into a successful catch by giving the predator the chance it needs to commit.
>
> Twitch intensity is a third area where errors creep in. Twitching too aggressively can spook wary fish that prefer a subtle, natural movement pattern. The goal is to mimic a wounded baitfish darting away from danger, not a panicked creature. Execute short, sharp twitches with the rod tip to bob the head down with minimal forward movement. Then, let the bait rest until ripples vanish. This pause allows the bait to drift sideways, creating a realistic, vulnerable profile. If a fish follows, keep reeling rather than slowing down. This consistent pressure prevents the fish from losing interest and ensures you are ready to set the hook when the moment arrives.
>
> Finally, casting directly over heavy cover risks tangling the treble hook in branches or weeds. Position the boat to make long casts parallel to the structure, keeping the bait in the strike zone without risking a tangle. When targeting single objects like stumps on sunny days, cast specifically to the shadowed side where bass are likely to hold. This strategic positioning reduces the chance of snags and increases your odds of a strike. By avoiding these common errors and adjusting your approach, you can refine your technique and improve your success rate on the water.
>
> ### Adjusting when it is not working
>
> When strikes stop, the first adjustment should involve the speed and cadence of your retrieve. Vary speed and cadence until you find what the fish want, as their mood changes through the day. Try a continuous retrieve first, then pause the bait beside cover and restart the walking action to trigger a strike. If the fish are not engaging, adjust the pause length. Let the bait rest until ripples vanish, give a couple of quick twitches, then rest again. This sequence of twitch, twitch, pause is commonly favored, but you must adjust the intensity and pause to match the specific conditions and fish mood.
>
> If speed changes do not yield results, consider the color of your lure. For stained water, gold sides with a black back are effective, imitating gold forage. In clearer water, silver and black is the top choice as it imitates a wide variety of baitfish like shad. Switching colors can make the bait more visible or less conspicuous depending on the light and water clarity. Next, adjust the size of the lure. Lure sizes can range from smaller than a thumb to 7-inch versions for big largemouths. If the fish are ignoring a larger bait, try a smaller one that resembles a slender minnow, which is best for the pre-spawn period when water is calm.
>
> If the bait is still not producing, modify your location. When working long linear structure like banks or weedlines, position the boat to make long casts parallel to the structure to keep the bait in the strike zone. If you are targeting single objects like stumps on sunny days, position the boat to cast specifically to the shadowed side where bass are likely to hold. This ensures the bait is presented in the exact spot where the fish are holding, increasing the likelihood of a strike. By systematically adjusting speed, color, size, and location, you can adapt your presentation to the changing conditions and fish behavior.
>
> ### Adapting it to stained, grassy and tannic waters
>
> In stained or tannic waters, visibility is reduced, so the lure's color and movement become more critical. Gold-colored lures are recommended for stained water or gold forage, as they provide the necessary contrast to be seen by fish. Silver-colored lures are better suited for clear water with silver forage, so switching to gold can help the bait stand out in tea-colored water. The movement of the lure is also crucial in these conditions. Twitching the lure in place is an effective presentation that drives bass to strike, as the erratic action mimics a struggling prey item. This movement is particularly effective in stained water where fish rely more on lateral line cues than visual cues.
>
> Grassy edges and wood present unique challenges in stained water. Using a deep-diving bill in shallow water with grass or cover can cause the bait to snag, so a smaller bill should be used in such areas. This keeps the lure running shallow, above the grass and wood, reducing the risk of tangling. The bait should be kept just subsurface, diving about a foot and a half with 12-pound line, to stay above deeper grass and avoid snags. This depth adjustment is crucial in grassy waters where the bait must remain accessible to fish without getting stuck in the vegetation.
>
> Tannic waters often have a tea-colored appearance, which can affect how light penetrates the water. In these conditions, the lure's action should be adjusted to match the reduced visibility. Slower twitches and longer pauses can be effective, as they allow the fish more time to detect the lure's movement. The splash on landing can attract fish, and the following twitches trigger the strike, so maintaining a consistent rhythm is important. By adapting the lure's color, depth, and movement to the specific conditions of stained, grassy, and tannic waters, you can increase your chances of attracting and catching bass.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Gear**
> - Pair the rod with a 2500 to 3000 series spinning reel for balanced leverage during fights. *(judge: plausible)*
> - Choose 8 to 12 lb monofilament line to provide the stretch needed for soft presentations. *(judge: plausible)*
> - Avoid adding external weights because the bait's internal ballast is designed for precise floating action. *(judge: plausible)*
> **Retrieve**
> - Execute short, sharp twitches to mimic a wounded baitfish darting away from danger. *(judge: plausible)*
> - Allow the bait to drift sideways during pauses to create a realistic, vulnerable profile. *(judge: plausible)*
> - Feel for a distinct thump or heavy drag on the line to distinguish a strike from snagging. *(judge: plausible)*
> - Set the hook immediately upon feeling resistance to ensure the treble hook penetrates the jaw. *(judge: plausible)*
> **Mistakes**
> - Twitching too aggressively can spook wary fish that prefer a subtle, natural movement pattern. *(judge: plausible)*
> - Casting directly over heavy cover risks tangling the treble hook in branches or weeds. *(judge: plausible)*
> **Conditions**
> - This technique excels in clear to slightly stained water where visual cues trigger predatory responses. *(judge: supported)*
> - Target areas with scattered brush or timber where bass ambush prey moving through open water. *(judge: plausible)*

## Baits for this technique in my vault

- [[6th-sense-jerkbait|6th Sense Jerkbait (unidentified; Provoke 106 family candidate)]] x2 (Jerkbaits)
- [[lucky-craft-pointer|Lucky Craft Pointer (SP / Deep Diver)]] x17 (Jerkbaits)
- [[megabass-vision-110|Megabass Ito Vision 110]] x3 (Jerkbaits)
- [[megabass-vision-110-fx-tour-premium|Megabass Ito Vision 110 FX Tour Premium]] x1 (Jerkbaits)

## Field protocols (AI-generated)

- [[proto-floating-jerkbait|Floating Jerkbait protocols]]
- [[proto-shallow-jerkbait|Shallow Jerkbait protocols]]

## Related techniques

- [[tech-suspending-jerkbait|Suspending Jerkbait]]
- [[tech-jerkbait-cadence|Twitch-and-Pause Cadence]]
- [[tech-slow-sink-shad|Slow-Sink Shad (Suicide Shad Style)]]
- [[tech-stickbait-slow-sink|Slow-Sink Stickbait]]
- [[tech-buzzing-topwater|Buzzing Topwater (Pop-R Style)]]

> [!attention]- Not found / dropped
> - Cover-specific guidance for floating minnows
> - North Florida relevance
> - Water temperature range
> - Manufacturer Rapala page (SSL failure)

> [!methodology-and-sources]- Sources
> - Mike Iaconelli - Rapala's Original Floater: https://blog.mikeiaconelli.com/2017/05/rapalas-original-floater/ (quality: medium)
> - MeatEater - How to Catch More Fish on Jerkbaits: https://www.themeateater.com/fish/general/how-to-catch-more-fish-on-jerkbaits (quality: medium)
> - Mystery Tackle Box - Twitch, Twitch, Pause: https://mysterytacklebox.com/blogs/fish-tales/twitch-twitch-pause (quality: low)
> - 1source.basspro.com: https://1source.basspro.com/news-tips/fishing-tackle/5243/classic-lures-rapala-original-floating-minnow (quality: medium)
> - monsterbass.com: https://monsterbass.com/blogs/fishing-tips/hitting-grass-tops-and-edges-with-a-jerkbait (quality: medium)
> - monsterbass.com: https://monsterbass.com/blogs/fishing-tips/how-to-fish-a-jerkbait-for-bass-includes-basic-tips-for-beginners (quality: medium)
> - 1source.basspro.com: https://1source.basspro.com/news-tips/bass/5357/topwater-tactics-spring-bass (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-suspending-jerkbait|Suspending Jerkbait]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-jerkbait-cadence|Twitch-and-Pause Cadence]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-hard-baits|Hard Baits]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

