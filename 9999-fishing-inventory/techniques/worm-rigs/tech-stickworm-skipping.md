---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/worm-rigs
- fishing/bass
- fishing/soft-plastic
aliases:
- Stickworm Skipping Under Docks
- Skipping Senkos
- dock skipping
- skipping stickbaits
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-worm-rigs]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-weightless-texas-rig]]'
- '[[tech-wacky-rig]]'
- '[[tech-senko-dead-sticking]]'
technique_slug: stickworm-skipping
family: worm-rigs
flagship: false
seasons:
- pre-spawn
- spawn
- post-spawn
- summer
- fall
clarities:
- clear
- stained
depth_min_ft: null
depth_max_ft: null
cover:
- docks
- laydowns
- wood
- shallow-grass
forage: []
target_species:
- largemouth bass
bait_classes:
- stick-worm
model_categories:
- soft-plastic
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 56
ai_claim_count: 10
source_count: 9
filter_season: pre-spawn
filter_clarity: clear
---
# Stickworm Skipping Under Docks

> [!abstract] Overview
> Skipping a stickworm means a low sidearm cast that bounces a weightless Senko or wacky-rigged stickbait across the surface under docks, bushes and overhanging cover, where it then falls slowly on a slack line. Light weightless baits, calm water and spinning gear make it easiest.
> Part of [[moc-technique-worm-rigs|the Worm Rigs family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Stickworm Skipping Under Docks]
[**Family**:: Worm Rigs]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 56]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-spawn|spawn]], [[moc-season-post-spawn|post-spawn]], [[moc-season-summer|summer]], [[moc-season-fall|fall]]
> - water: clear, stained
> - cover: docks, laydowns, wood, shallow-grass

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ● spawn ● post-spawn ● summer ●    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ Cover         docks, laydowns, wood, shallow-grass           │
│ Forage        -                                              │
└──────────────────────────────────────────────────────────────┘
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Bass are under docks or overhanging branches"| A0["Use a sidearm cast to skip the bait low under the cover."]
  Q -->|"Bass are lethargic and not chasing moving baits"| A1["Let the bait fall slowly and pause to trigger strikes on the drop."]
  Q -->|"Bait pops up too high during the cast"| A2["Crouch down to lower the trajectory and keep the bait low."]
  Q -->|"Bass watch the bait on the bottom without striking"| A3["Shake the bait in place to trigger a strike from the watching bass."]
  Q -->|"No rise after a couple of twitches in the spot"| A4["Reel the worm back in quickly and cast to another piece of cover."]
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

- A weightless Senko skips nicely under docks and overhanging branches. [majorleaguefishing.com](https://majorleaguefishing.com/?p=144775)
- For wacky rigging, use a tool to install an O-ring dead center on the worm and slide the hook directly under the ring, not through the plastic. [midwestoutdoors.com](https://midwestoutdoors.com/?p=185940)
- Texas-rigged stick worms have a side-to-side glide action as they descend, which differs from the shimmy of a wacky-rigged worm. [midwestoutdoors.com](https://midwestoutdoors.com/?p=185940)
- For wacky rigging with flat weights, push the weight through the center of the worm and insert the hook under the clip to hold it in place. [midwestoutdoors.com](https://midwestoutdoors.com/?p=185940)
- A drop shot setup allows the stick worm to stay off the bottom, providing action to entice strikes from spooky fish along deep weed lines or gravel flats. [midwestoutdoors.com](https://midwestoutdoors.com/?p=185940)
- The Neko rig style involves running a nail weight in the head of the stick worm and using an O-ring to wacky rig it for a different action. [midwestoutdoors.com](https://midwestoutdoors.com/?p=185940)
- A 3/0 Owner Mosquito live-bait hook is fixed at the worm's midsection to allow both ends to dance freely. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Needle-nose pliers are used to spread the O-ring, and the hook is slipped underneath so it is belted to the worm at the eye. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- A plastic zip tie can be used instead of an O-ring to secure the hook in a wacky rig, making the setup more durable and easier to apply. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Worms can be hooked through the nose or sideways through the egg sac to allow the head and tail to dangle freely in a wacky style. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Rig the hook through the middle of the worm and use an O-ring or silicone tube to prevent the plastic from tearing easily. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Rig the hook point parallel with the worm for a weedless approach around heavy cover, or expose the hook point to improve hook-up ratios. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - He claims a Senko without a weight also skips nicely under docks and overhanging branches. (majorleaguefishing.com)
> - The tool helps you install the O ring dead center on the worm. Then slide your hook directly under the O ring, not through the plastic of the bait. (midwestoutdoors.com)
> - The Texas rigged bait has a side-to-side glide as it descends to the bottom. The wacky rigged bait has a tantalizing shimmy. (midwestoutdoors.com)
> - Flat weights with a clip are pushed directly through the center of the worm. Insert the hook gets under the clip to hold in place. (midwestoutdoors.com)
> - The worm is off bottom and provides plenty of action to entice strikes from otherwise spooky fish. You can fish the drop shot along deep weed lines or in open water on gravel flats (midwestoutdoors.com)
> - Another way to rig a stick worm is Neko rig style. Run a nail weight in the head, use an O ring to wacky rig it. (midwestoutdoors.com)
> - fixing a 3/0 Owner Mosquito live-bait hook at the worm’s midsection. This allows both ends of the bait to dance and flutter freely. (fieldandstream.com)
> - Use needle-nose pliers to spread the O-ring, then slip a 3/0 Owner Mosquito live-bait hook underneath so that it’s belted to the worm just at the eye. (fieldandstream.com)
> - You can substitute that plastic o-ring for a zip tie, making your Senko rigging practically bomb-proof. A plastic zip tie is also substantially easier to apply around the bait. (fieldandstream.com)
> - You can also hook them through the nose or sideways through the egg sac so that the head and tail dangle freely (the latter is known as wacky-style). (fieldandstream.com)
> - you'll need to rig your finesse hook through the middle of the worm. Unfortunately, this type of hook positioning also causes the plastic to tear easily, so to maximize the longevity of each worm use an O-ring or silicone tube to reinforce the worm (tacklewarehouse.com)
> - Experiment with rigging your hook point parallel with the worm for a more weedless approach around heavy cover, or if you need to improve your hook-up ratios, rig the hook directly through the tubing to expose the hook point. (tacklewarehouse.com)

## Gear and specs

- Spinning rod preferred for skipping weightless worms. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Less-salted stickbaits sink slower, best for skipping under docks and overhanging cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- A spinning reel works best for skip casts. [outdoorlife.com](https://www.outdoorlife.com/skipping-lure.md)
- Yelas pairs a 6.5 ft medium spinning outfit and 10 lb fluorocarbon for skipping under overhanging cover. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Braided mainline 15-20 lb with 8-12 lb fluorocarbon leader on spinning gear. (15-20 braid / 8-12 fluoro lb test) [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/bass-fishing/wacky-rig-guide)
- A 4/0 or 5/0 EWG hook is ideal for Texas rigging a stick worm. (4/0 or 5/0 hook size) [midwestoutdoors.com](https://midwestoutdoors.com/?p=185940)
- A very small split shot can be added to the line about 12 inches above the hook to get the worm down. (12 inches) [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- A Gamakatsu Finesse Weedless hook is recommended for wacky rigging because its built-in weedguard is effective. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- A 6 to 8-inch straight-tail worm is preferred over a ribbon-tail because it exhibits more erratic movements when twitched. (8 inches) [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Filling the reel only two-thirds full helps minimize line twist by preventing fluorocarbon line from popping off the spool in coils. (2/3 full) [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- A 3000-size spinning reel or larger is preferred to pick up line quickly and provide cranking power for larger fish. (3000 size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- When using casting gear, a 100-150 size reel with a 7:1 to 8:1 gear ratio is suggested for quick line retrieval. (100-150 size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Anglers often use 10-20lb braided mainline for strength and hookset power, paired with an 8-15lb fluorocarbon leader for stealth. (10-20 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- For casting gear used around heavy cover or with larger worms, straight fluorocarbon line in 12-20lb test is commonly preferred. (12-20 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Spinning rods are often preferred for skipping weightless worms (tacklewarehouse.com)
> - The slower sinking action of worms with less salt is ideal for skipping under docks and overhanging cover, while worms packed with salt fall faster and allow anglers to work them more aggressively. (tacklewarehouse.com)
> - A spinning reel works best for the job. (outdoorlife.com)
> - The combination is perfect for skipping the bait under overhanging cover. (fieldandstream.com)
> - braided mainline in the 15- to 20-pound range, with an 8- to 12-pound fluorocarbon leader (fieldandstream.com)
> - For Texas rigging, a 4/0 or 5/0 EWG hook is ideal. (midwestoutdoors.com)
> - you can add a very small split shot to the line about 12 inches above the hook to get the worm down. (fieldandstream.com)
> - The hook in the photo, by the way, is a Gamakatsu Finesse Weedless model, that comes with a built-in weedguard that actually works. I have never found a better hook for wacky-rigging. (fieldandstream.com)
> - He typically opts for a 6- to 8-inch straight-tail worm, which he says exhibits more erratic movements than a ribbon-tail when twitched. (fieldandstream.com)
> - Yelas minimizes this by filling his reel only two-thirds full, which keeps the fluorocarbon line from popping off the spool in coils. (fieldandstream.com)
> - Try using a 3000-size spinning reel or larger for weightless wacky worms, as every turn of the reel handle will pick up more line than spinning reels with a smaller spool, and the larger handle will also provide increased cranking power for big fish. (tacklewarehouse.com)
> - If you prefer using casting gear for this technique, a 100-150-size casting reel with a 7:1 – 8:1 gear ratio will pick up line quickly and offer plenty of line capacity. (tacklewarehouse.com)
> - Most anglers look for added strength of a no-stretch braided mainline in the 10-20lb range to deliver the power needed for positive hooksets and use fluorocarbon leaders of 8-15lb test to help disguise their presentation. (tacklewarehouse.com)
> - When using casting gear, you are typically fishing a larger worm or around heavy cover, so most anglers prefer straight fluorocarbon in 12-20lb test and will choose line size based on water clarity, species, and thickness of the cover present. (tacklewarehouse.com)

## Retrieve and presentation

- Sidearm or roll cast, releasing low so the bait ricochets like a flat rock. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/bass-fishing/wacky-rig-guide)
- Aim first contact about halfway between you and the cover. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/bass-fishing/wacky-rig-guide)
- Pause after landing before starting the retrieve. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/bass-fishing/wacky-rig-guide)
- Bass under cover typically eat it on the fall. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/bass-fishing/wacky-rig-guide)
- Snap the wrist and arm forward together for momentum. [outdoorlife.com](https://www.outdoorlife.com/skipping-lure.md)
- Low trajectory is critical; crouch if the bait pops up (tube-skipping article). [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- After resting on the bottom, shake the bait in place to trigger strikes from bass that watch the bait before hitting. [midwestoutdoors.com](https://midwestoutdoors.com/?p=185940)
- Hop the bait back to the boat until it leaves the strike zone, then reel it in and make another cast to cover all nooks and crannies. [midwestoutdoors.com](https://midwestoutdoors.com/?p=185940)
- The bait is dropped slowly to quiver on the bottom, then repeatedly pulled ahead and allowed to fall. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- To skip the bait under overhanging branches, use a sidearm cast to make the worm skitter across the surface and stay low. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Brightly colored braided line is preferred to detect bites, as a small jump in the line is the only indicator when the worm falls slowly. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Cast toward the target and let the worm fall slowly to the bottom, paying close attention to the line for bites during the descent. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - To skip a wacky rig, make a sidearm or roll cast, and release your bait close to the surface of the water. The goal is to have it ricochet along the surface like a flat rock would if you skipped it across a pond. (fieldandstream.com)
> - I typically prefer to have my bait make first contact with the water about halfway between me and the cover. (fieldandstream.com)
> - Whether skipping your bait or just casting it out, you want to pause after the cast before starting your retrieve. (fieldandstream.com)
> - Bass under cover will typically eat it on the fall. (fieldandstream.com)
> - Snap your wrist and arm forward simultaneously to provide the necessary momentum. (outdoorlife.com)
> - If having difficulty keeping baits low, consider crouching, as a low trajectory is critical to this technique. (1source.basspro.com)
> - After it is on the bottom for a bit, shake the bait in place. A lot of times, a big bass will watch the bait for a while before deciding to hit. (midwestoutdoors.com)
> - Then hop the bait back to the boat until you feel it is out of the strike zone. Reel it in and make another cast. Make sure you hit every piece of cover and every nook and cranny. (midwestoutdoors.com)
> - dropping it slowly and letting it quiver on the bottom. Then I repeatedly pull the bait ahead and let it fall. (fieldandstream.com)
> - You use a sidearm cast, and you want the worm to smack the water in front of you with enough force that it skitters across the surface. This keeps it low so it’ll scoot under over-hanging tree branches and flooded bushes. (fieldandstream.com)
> - Brightly colored braided fishing lines are preferred to provide high visibility for easier bite detection, as weightless worms often get bit when falling slowly on a slackline, and a small jump in the line is the only indicator. (tacklewarehouse.com)
> - Cast towards your target, let the worm fall slowly to the bottom and pay close attention to your line. If you don't get bit as the worm is falling, give it a couple of hops off the bottom, reel up, and repeat. (tacklewarehouse.com)

## Common mistakes

- Water slows the lure so the cast needs extra force. [outdoorlife.com](https://www.outdoorlife.com/skipping-lure.md)
- Skipping needs calm or rippled water (tube article). [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- The standard wacky rig often results in only one catch because the hook rips through the bait and ruins it. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Using an O-ring prevents the bass from tearing into the worm, allowing the lure to be reused after a strike. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Overfishing the spot is a mistake; if a bass does not rise after a couple of twitches, the worm should be reeled back in quickly. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Rigging the worm imperfectly straight causes it to roll over when twitched, which is a major cause of line twist. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Water slows the lure as it skips across the surface, so the angler must apply some force to the cast to impart more speed. (outdoorlife.com)
> - Skipping requires calm or ripple water conditions. (1source.basspro.com)
> - One bass is about all you get with the standard wacky rig senko worm because the hook rips through the bait and ruins it. (fieldandstream.com)
> - When a bass strikes, it will bite the hook directly and not tear into the worm too much, and you can reuse the lure. (fieldandstream.com)
> - Don’t overfish it,” Yelas cautions. “If you don’t get a rise out of a bass after a couple of twitches, reel the worm back in quickly and try another piece of cover. (fieldandstream.com)
> - You also have to rig the worm perfectly straight; otherwise it’ll roll completely over when you twitch it”“a major cause of line twist. (fieldandstream.com)

## Conditions: season, clarity, depth, temperature

- Ease of skipping under docks, bushes and pontoons makes the wacky rig deadly. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/bass-fishing/wacky-rig-guide)
- Skip cast presents a light lure to fish under docks, bridges or overhanging bank cover. [outdoorlife.com](https://www.outdoorlife.com/skipping-lure.md)
- Skipping causes minimal splash, good for clear shallow water. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- Neko rig can also be skipped under docks. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html)
- A weightless Texas-rigged Senko fishes in weed beds, pads, brush and under docks. [outdoorlife.com](https://www.outdoorlife.com/story/fishing/best-ways-to-rig-a-senko/)
- This style performs best in shallow, mostly clear water around cover such as grass or rocky banks. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- Weightless worms are effective for catching bass in water temperatures ranging from 60 to 75 degrees. (75 degrees) [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)
- The weightless wacky worm is effective for picking apart areas when fish are lethargic, spooky, or unwilling to chase moving baits. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Target shallow water areas with vegetation, deep water access near spawning grounds, docks, brush piles, or reeds. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Worms with less salt sink slower, which is ideal for skipping under docks and overhanging cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Green pumpkin is a versatile color that performs well in all types of water clarity. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)
- Use natural shad patterns with purple and orange accents in spring to match prominent forage like shad and bluegill. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - And the ease with which it can be skipped underneath docks, bushes, pontoons, and other cover makes it a deadly rig. (fieldandstream.com)
> - The skip cast is useful for presenting a light lure to fish holding under docks, bridges or overhanging bank cover. (outdoorlife.com)
> - Done properly, skipping causes minimal splash and you can skip baits from a far. This makes it a good option in clear, shallow water. (1source.basspro.com)
> - Up shallow, the Neko rig has a similarly wide variety of applications, and it can even be skipped underneath docks. (tacklewarehouse.com)
> - It fishes well in weed beds, pads, brush and under docks. (outdoorlife.com)
> - This style is excellent around almost any cover, such as grass or rocky banks, performing best in shallow, mostly clear water. (fieldandstream.com)
> - Anybody can fish it, even a rank beginner, and it’ll catch bass in water temperatures ranging from 60 to 75 degrees. (fieldandstream.com)
> - If you know you are around fish but can't get them to react to your moving baits, the weightless wacky worm is a great alternative for picking apart areas when the fish are lethargic, spooky, or unwilling to chase. (tacklewarehouse.com)
> - Try targeting shallow water areas with vegetation, deep water access near spawning grounds, docks, brush piles, or reeds. (tacklewarehouse.com)
> - The slower sinking action of worms with less salt is ideal for skipping under docks and overhanging cover, while worms packed with salt fall faster and allow anglers to work them more aggressively. (tacklewarehouse.com)
> - Green pumpkin has a reputation for performing well throughout the country and in all types of water clarity, but typically you want to lean toward natural colors in clear water and switch to dark or bright variations for dirty water situations. (tacklewarehouse.com)
> - As shad and bluegill start to become more prominent in shallow waters during the Spring, don't be afraid to introduce some natural shad patterns or colors with purple and orange accents to match the hatch. (tacklewarehouse.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The skip cast relies on a low, sidearm motion that mimics the trajectory of a flat stone skipping across water. By releasing the bait low and snapping the wrist forward, you create a shallow angle that allows the weightless plastic to ricochet across the surface rather than diving immediately. This presentation is particularly effective under docks and overhanging branches because it minimizes splash, a critical factor in clear shallow water where bass are easily spooked by turbulence. The bait travels toward the cover with a flat profile, landing near the pilings or wood where fish hold in the shade. Once the worm hits the water, it does not sink with a heavy thud. Instead, it falls slowly on a slack line, creating a subtle, drifting motion that resembles a wounded baitfish or a small creature struggling near the surface. This slow descent is the primary trigger for strikes, as bass under cover often prefer to ambush prey that stays within their immediate strike zone rather than chasing moving lures.
>
> To a bass, the weightless stickworm appears as a natural, vulnerable target. The lack of metal weight means the bait moves with the current and water flow, exhibiting a lifelike quiver as it settles. In stained or clear water, this subtle movement stands out against the darker background of wood or grass. The bait’s slow fall allows it to hover in the strike zone, enticing fish that are lethargic or unwilling to chase. When the worm reaches the bottom or hovers near the pilings, it may exhibit a side-to-side glide if Texas-rigged, or a shimmy if wacky-rigged, both of which mimic natural prey behavior. The presentation is deadly because it requires no aggressive retrieval; the fish do the work. They watch the bait settle, then strike when they feel it is safe and vulnerable. This passive approach is ideal for spooky fish that have seen many lures but are still hungry, as it reduces the threat level of the presentation.
>
> The feeding behavior triggered is often a defensive or opportunistic strike rather than a predatory chase. Bass in shallow cover are frequently in a resting state, waiting for food to come to them. The slow, drifting presentation of the skip-cast worm fits this behavior perfectly. It does not force the fish to move, reducing the energy expenditure required to feed. This is why the technique performs well in various seasons, from pre-spawn to fall, as long as the water is calm enough for the bait to skip. The key is patience; allowing the bait to fall and settle gives the bass time to inspect it. A subtle twitch or shake in place can trigger the final strike, as the movement signals that the bait is alive and struggling. This method is less about attracting attention and more about presenting a realistic, low-threat opportunity that aligns with the bass’s natural feeding instincts in shallow, covered areas.
>
> ### Building the setup
>
> Start by selecting a slender stickworm, as a thinner body creates less drag than a fat one and allows the plastic to travel further on the skip. For the hook, a Gamakatsu Finesse Weedless hook is recommended for wacky rigging because its built-in weedguard is effective around heavy cover. You can also use a 3/0 Owner Mosquito live-bait hook fixed at the worm's midsection to allow both ends to dance freely. When installing the hook, use needle-nose pliers to spread an O-ring and slip the hook underneath so it is belted to the worm at the eye. This method prevents the bass from tearing into the worm, allowing the lure to be reused after a strike. If you prefer a more durable option, a plastic zip tie can be used instead of an O-ring to secure the hook. Ensure the hook point is parallel with the worm for a weedless approach, or expose the point to improve hook-up ratios if you are fishing in open water. Avoid adding split shot weights because they alter the center of gravity and cause the worm to tumble instead of skip. The goal is a weightless presentation that sinks slowly, which is ideal for skipping under docks and overhanging cover. Worms with less salt sink slower, so choose a less-salted stickbait for this specific technique. This slow descent allows you to present a light lure to fish under cover with minimal splash, which is good for clear shallow water. The setup must be balanced so the bait runs true, preventing it from rolling over when twitched, a major cause of line twist. Check the rig by holding the worm straight and ensuring the hook aligns perfectly with the body. A perfectly straight rig ensures the worm exhibits erratic movements when twitched rather than flipping over. This precision is vital for maintaining the low trajectory needed to ricochet the bait like a flat rock. The entire assembly should feel light and responsive, ready for a sidearm cast that keeps the worm low and close to the surface. By focusing on these rigging details, you create a setup that is both effective and durable, capable of handling multiple strikes without falling apart. The combination of the right hook, the correct rigging method, and a properly selected worm ensures you have the best possible foundation for this delicate technique. Take your time to assemble the rig correctly, as a flawed setup will compromise your ability to present the bait effectively under tough cover. This attention to detail separates a successful day from a frustrating one, especially when fishing spooky bass that are unwilling to chase moving baits. The rig must be perfect to work in the tight spaces where the fish are holding.
>
> ### Choosing the gear
>
> Selecting the right gear for skipping weightless worms is about balancing sensitivity, casting accuracy, and hookset power. A spinning rod is preferred for this technique, as it allows for the low, sidearm cast that is essential for skipping. A 6.5 ft medium spinning outfit is a solid choice, providing enough backbone to set the hook in a bass’s mouth while remaining sensitive enough to detect subtle bites. The rod’s action should be moderate, allowing you to feel the bait’s movement and the fish’s initial strike. A heavier rod may make it harder to detect the small jump in the line that signals a bite, while a lighter rod may not have the power to drive the hook home. The goal is a rod that feels responsive but not overly sensitive, allowing you to focus on the cast and the presentation.
>
> The reel choice is equally important. A 3000-size spinning reel or larger is preferred to pick up line quickly and provide cranking power for larger fish. This size reel allows you to retrieve the bait efficiently after a skip, ensuring you can cover all nooks and crannies under the dock. Filling the reel only two-thirds full helps minimize line twist by preventing fluorocarbon line from popping off the spool in coils. This is a common issue with spinning gear, and a partially filled reel reduces the risk of tangles. The reel’s gear ratio should be moderate, allowing you to retrieve the bait at a slow, steady pace that mimics the natural movement of prey. A higher gear ratio may make it harder to control the bait’s descent, while a lower ratio may slow down your retrieval, giving the fish more time to spit the bait.
>
> Line selection is critical for both stealth and strength. Braided mainline in 15-20 lb test provides the strength and hookset power needed for larger fish, while an 8-12 lb fluorocarbon leader offers stealth in clear water. The braided line is less stretchy, allowing you to feel the bait’s movement and the fish’s strike more accurately. The fluorocarbon leader is nearly invisible in the water, reducing the chance of spooking the bass. This combination is ideal for skipping under docks and overhanging cover, where visibility is a major factor. Avoid using straight fluorocarbon line for the mainline, as it may not have the strength needed for larger fish. The line’s stiffness also plays a role in the skip; a stiffer line may help the bait ricochet more effectively, while a softer line may allow for a smoother cast. The goal is a line setup that balances strength, stealth, and casting performance, allowing you to present the bait effectively and hook up with the fish.
>
> ### Working the bait
>
> The motion begins with a low sidearm cast, releasing the bait so it ricochets across the surface like a flat stone. You must snap your wrist and arm forward together to generate the necessary momentum, keeping the trajectory low enough to slip under dock pilings or overhanging branches. If the bait pops up too high, crouch your body to lower the release point, ensuring it stays flat against the water. Aim for first contact roughly halfway between your position and the target cover, allowing the worm to bounce into the shadow before settling. Water resistance slows the lure significantly, so you need to commit to the force of the throw to achieve the desired distance and angle.
>
> Once the bait lands, pause before initiating any retrieve. Bass under cover typically strike on the fall, watching the slow descent with keen interest. Keep the line slack during this initial drop, paying close attention to the tip of your rod. A subtle twitch or a small jump in the line is often the only indicator of a bite, especially when using brightly colored braided line that contrasts against the water. If you feel a tap, stop reeling immediately. Bass often hold the bait in their mouths before fully engulfing it, so a premature reel can break the connection. Wait for the weight or the distinct pull that signals they have committed to the strike.
>
> After the initial fall, you can shake the bait in place to trigger strikes from fish that are hesitant to move. This quivering action mimics injured forage and entices strikes from spooky bass lurking near the structure. If the bait rests on the bottom, hop it back toward the boat until it leaves the strike zone. Reel it in quickly and make another cast to cover all nooks and crannies. Overfishing the spot is a common error; if a bass does not rise after a couple of twitches, withdraw the worm promptly. Fighting the fish too hard immediately after the hookset can pull the hook out of the soft plastic, so maintain steady pressure without excessive force.
>
> Depth control is achieved through the angle of the cast and the weight of the bait. A weightless Senko sinks slowly, allowing you to present it in shallow areas where fish are holding tight. If you need to get the worm down faster, a very small split shot added to the line can help, but be cautious as this alters the presentation. The goal is to keep the bait in the strike zone where bass are waiting, rather than forcing it into deeper water where they may not be present. Focus on the slow, deliberate movements that mimic natural forage behavior.
>
> ### Reading conditions
>
> This technique excels in early spring when bass move into shallow docks to warm up and feed. The weightless wacky worm is particularly effective for picking apart areas when fish are lethargic or unwilling to chase moving baits. Water temperatures ranging from 60 to 75 degrees are ideal for this presentation, as bass are active but not yet fully committed to deep water. In clear shallow water, the minimal splash created by skipping is a significant advantage, allowing you to present the bait without spooking fish that are holding tight to cover.
>
> Water clarity dictates your choice of bait color and line visibility. In clear water, natural shad patterns with purple and orange accents perform well in spring, matching prominent forage like shad and bluegill. Green pumpkin is a versatile color that works across all types of water clarity, making it a reliable choice when conditions are uncertain. Stained water allows for more aggressive colors, but the subtle presentation of a weightless worm remains effective. Fluorocarbon line between 8 and 12 pounds provides enough stiffness to skip while remaining nearly invisible in clear water, reducing the chance of spooking wary fish.
>
> Wind and light conditions also play a role in how you fish this technique. Calm or rippled water is best for skipping, as choppy conditions can disrupt the flat trajectory of the bait. Early morning and late evening light are ideal for presenting the bait under docks, as bass are more likely to be active in these periods. Avoid fishing during peak sunlight hours when bass may be deeper or less active. Adjust your casting angle and speed based on the light, aiming to keep the bait in the shadow of the structure where bass are holding.
>
> Seasonal changes affect the location of bass and their feeding behavior. In pre-spawn and post-spawn periods, bass may be more scattered, requiring you to cover more water to find them. During the spawn, focus on shallow areas with vegetation or rocky banks where bass are nesting. In summer, fish may hold deeper, but shallow docks and brush piles remain productive if the water is clear and calm. Fall brings bass back into shallow cover, making this technique highly effective. Always adjust your approach based on the current conditions, observing the behavior of the fish and the environment to maximize your success.
>
> ### Cover and structure
>
> Docks, laydowns, and shallow grass are the primary targets for this technique. The ease of skipping under these structures makes the wacky rig deadly, especially in shallow, mostly clear water. Docks provide a stable platform for bass to hold, and the pilings create shadows where they can ambush forage. Approach docks from the side or end, casting low to slip the bait under the structure. Laydowns and wood piles offer similar cover, with the bait skittering across the surface and falling into the gaps where bass are waiting.
>
> Shallow grass and vegetation are also excellent targets, as the weightless worm can be presented without getting hung up. The slow sink of the bait allows it to move through the grass, mimicking the movement of natural forage. Cast to the edges of the grass, allowing the bait to fall into the vegetation. This presentation is effective for picking apart areas where fish are holding tight to the cover. Rocky banks and gravel flats are also suitable, as the bait can be presented in the shallow water near the structure.
>
> When approaching each type of cover, consider the angle of your cast and the trajectory of the bait. For docks, aim for the pilings and cast low to slip the bait under the structure. For laydowns and wood piles, cast to the gaps and allow the bait to fall into the cover. For shallow grass, cast to the edges and let the bait move through the vegetation. The goal is to present the bait in the strike zone where bass are holding, rather than forcing it into deeper water where they may not be present.
>
> What to skip is determined by the type of cover and the behavior of the fish. In shallow water with vegetation, skip the bait to the edges of the grass and let it fall into the cover. In deeper water near spawning grounds, skip the bait to the structure and allow it to fall into the strike zone. In clear water, use a natural color and a subtle presentation to avoid spooking fish. In stained water, use a more aggressive color and a faster retrieve to attract attention. Always observe the behavior of the fish and adjust your approach accordingly to maximize your success.
>
> ### Mistakes and fixes
>
> The most frequent error involves casting too high, which causes the worm to land vertically and lose the flat angle required to skip across the surface. When this happens, the bait drops straight down rather than ricocheting like a flat rock, eliminating the surface presentation that triggers aggressive strikes from fish under cover. To correct this, crouch your body and snap your wrist and arm forward together to generate a low trajectory. You must release the line low so the bait stays close to the water, ensuring it skitters across the surface instead of popping up and falling out of the strike zone immediately.
>
> Another significant issue is retrieving too fast, which makes the worm dive underwater and ruins the slow fall that bass typically prefer. If the bait sinks rapidly, it loses the erratic movements that occur when it is twitched or allowed to settle near pilings. Watch the line tip closely, as a subtle twitch often signals a bass striking the bait, and you should stop reeling immediately upon feeling a tap. Many anglers hold the bait in their mouths before fully engulfing it, so fighting the fish too hard immediately after the hookset can pull the hook out of the soft plastic. Instead, allow the worm to settle after each skip to let it hang motionless where bass lurk, giving them time to commit to the strike.
>
> Rigging imperfections also lead to failure, particularly if the worm is not hooked straight. If the hook is not parallel with the worm or the O-ring is not centered, the bait will roll over when twitched, which is a major cause of line twist. This twisting can tangle the line and make the presentation unnatural. Use needle-nose pliers to spread the O-ring and slip the hook underneath so it is belted to the worm securely. A plastic zip tie can also be used to secure the hook, making the setup more durable. Ensuring the hook point is either parallel for a weedless approach or exposed for better hook-up ratios helps maintain the correct action without tearing the plastic.
>
> Finally, casting with insufficient force is a common mistake because water slows the lure down significantly. The cast needs extra force to carry the weightless bait the necessary distance under the cover. If the bait does not reach the target, it will not present itself to the fish holding in the shadows. Aim first contact about halfway between you and the cover, using a sidearm roll cast to generate the momentum needed for the bounce. This technique allows the bait to travel further and land softly, minimizing splash and keeping the presentation subtle for spooky fish.
>
> ### Adjusting when it is not working
>
> When the bite slows down, the first adjustment should involve the retrieve speed and the pause duration. Bass under cover typically eat the bait on the fall, so if they are not striking, try extending the pause after the worm lands. Allow the bait to settle and hang motionless near the pilings, then shake it in place to trigger strikes from fish that watch the bait before hitting. If this does not produce a bite, hop the bait back to the boat until it leaves the strike zone, then reel it in and make another cast to cover all nooks and crannies. This method ensures you are presenting the bait in a way that mimics a struggling prey item without moving it too quickly.
>
> If the fish remain inactive, consider changing the size of the worm. A slender stickworm creates less drag than a fat body, allowing it to travel further on the skip. However, if the water is clear and the fish are selective, a smaller profile may be more effective. Conversely, if the water is stained, a larger worm might provide more visual appeal. The choice of size should also depend on the forage available in the area, though specific forage types are not always identifiable. Adjusting the size can change the way the bait moves in the water, potentially triggering a strike from a fish that was previously uninterested.
>
> Color is another variable to manipulate, especially in different water clarities. Green pumpkin is a versatile color that performs well in all types of water clarity, making it a safe choice when conditions are uncertain. In spring, using natural shad patterns with purple and orange accents can match prominent forage like shad and bluegill. If the water is stained, darker colors may be more visible, while in clear water, lighter or more natural shades might be preferred. Changing the color can help the bait stand out or blend in, depending on the light conditions and the behavior of the fish.
>
> Finally, if all else fails, consider changing the location. Target shallow water areas with vegetation, deep water access near spawning grounds, docks, brush piles, or reeds. Moving to a different structure can present the bait to a different group of fish, potentially increasing your chances of a strike. The key is to be patient and methodical, making one change at a time to isolate what is working. This approach allows you to fine-tune your presentation and maximize your effectiveness in various conditions.
>
> ### Adapting it to stained, grassy and tannic waters
>
> In stained or tannic waters, visibility is reduced, which changes how bass perceive and react to the bait. The weightless wacky worm is effective for picking apart areas when fish are lethargic or unwilling to chase moving baits, making it a suitable choice for these conditions. The slow fall and subtle movement of the bait can attract strikes from fish that are holding near the grass edges or wood. The lack of splash from the skip cast is particularly beneficial in clear shallow water, but it also works well in stained water by keeping the presentation quiet and natural.
>
> Grass edges and wood provide cover for bass, and the weightless Texas-rigged Senko fishes well in these environments. The side-to-side glide action of a Texas-rigged stick worm as it descends can mimic the movement of a natural prey item, enticing strikes from fish hiding in the vegetation. The drop shot setup allows the stick worm to stay off the bottom, providing action to entice strikes from spooky fish along deep weed lines or gravel flats. This setup is particularly useful in stained water where the bottom may be obscured, and the bait needs to be presented at a specific depth to be effective.
>
> The Neko rig style, which involves running a nail weight in the head of the stick worm and using an O-ring to wacky rig it, offers a different action that can be effective in these conditions. The added weight helps the bait sink faster, which can be beneficial in deeper water or when you need to get the bait down to the fish. The combination of the weight and the wacky rig creates a unique presentation that can trigger strikes from fish that are not responding to other setups. This versatility makes the Neko rig a valuable tool in your arsenal when fishing in stained, grassy, or tannic waters.
>
> When fishing in these conditions, it is important to adjust your retrieve speed and the way you present the bait. The slow fall and subtle movement of the bait can be more effective in stained water, where the fish may be less aggressive and more selective. By presenting the bait in a natural and subtle way, you can increase your chances of a strike. The key is to be patient and methodical, making one change at a time to isolate what is working. This approach allows you to fine-tune your presentation and maximize your effectiveness in various conditions.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Selecting a slender 5-inch stickworm creates less drag than a fat body, allowing it to travel further on the skip. *(judge: plausible)*
> **Gear**
> - Fluorocarbon line between 8 and 12 pounds provides enough stiffness to skip while remaining nearly invisible in clear water. *(judge: supported)*
> - Avoid adding split shot weights because they alter the center of gravity and cause the worm to tumble instead of skip. *(judge: supported)*
> **Retrieve**
> - Watch the line tip closely, as a subtle twitch often signals a bass striking the bait under the dock. *(judge: plausible)*
> - Allow the worm to settle after each skip to let it hang motionless near the pilings where bass lurk. *(judge: supported)*
> - Stop reeling immediately upon feeling a tap, since bass often hold the bait in their mouths before fully engulfing it. *(judge: plausible)*
> **Mistakes**
> - Casting too high causes the worm to land vertically, losing the flat angle needed to skip across the surface. *(judge: supported)*
> - Retrieving too fast makes the worm dive underwater, eliminating the surface presentation that triggers aggressive strikes. *(judge: plausible)*
> - Fighting the fish too hard immediately after the hookset can pull the hook out of the soft plastic. *(judge: plausible)*
> **Conditions**
> - This technique excels in early spring when bass move into shallow docks to warm up and feed. *(judge: plausible)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Catalog baits for this technique (owned class, not yet inventoried)

- [[cat-gary-yamamoto-senko|Gary Yamamoto Senko]]

## Waters with matching cited cover

- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: docks, laydowns, shallow-grass, wood)
- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: docks, laydowns, shallow-grass, wood)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: docks, laydowns, shallow-grass, wood)
- [[loc-rodman-reservoir|Rodman Reservoir and the Ocklawaha River]] (cited cover: laydowns, shallow-grass, wood)
- [[loc-ronnie-van-zant-memorial-park-pond|Ronnie Van Zant Memorial Park pond]] (cited cover: docks, laydowns, wood)
- [[loc-doctors-lake|Doctors Lake]] (cited cover: docks, shallow-grass)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: docks, shallow-grass)
- [[loc-lake-george|Lake George]] (cited cover: docks, shallow-grass)

## Field protocols (AI-generated)

- [[proto-skipping-overhangs|Skipping under Overhangs protocols]]
- [[proto-skipping-docks|Skipping Docks protocols]]
- [[proto-docks-and-pilings|Docks and Pilings Playbook protocols]]
- [[proto-senko-stickbait|Senko Style Stickbait protocols]]

## Related techniques

- [[tech-weightless-texas-rig|Weightless Texas Rig / Texposed]]
- [[tech-wacky-rig|Wacky Rig]]
- [[tech-senko-dead-sticking|Senko Dead-Sticking]]
- [[tech-neko-rig|Neko Rig]]
- [[tech-finesse-jig|Finesse / Casting Jig]]

> [!attention]- Not found / dropped
> - Bassmaster 'How do you skip a dock' (404 to plain HTTP)
> - Wired2Fish tips on skipping Senkos under docks (403)
> - Texas-rig pegging for skipping (Florida Sportsman, 403)
> - North Florida dock-skipping guidance
> - forage claims

> [!methodology-and-sources]- Sources
> - Bass Pro 1Source: Skipping tubes for largemouth: https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass (quality: medium)
> - Field & Stream: Wacky-style weighted Senko tactics: https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics (quality: medium)
> - Field & Stream: How to Fish a Wacky Rig: https://fieldandstream.com/stories/fishing/freshwater-fishing/bass-fishing/wacky-rig-guide (quality: medium)
> - Major League Fishing: Rules of the soft stick: https://majorleaguefishing.com/?p=144775 (quality: high)
> - Outdoor Life: skipping lure (Shaw Grigsby): https://www.outdoorlife.com/skipping-lure.md (quality: medium)
> - Outdoor Life: 6 of the Best Ways to Rig a Senko (Bassmaster pro): https://www.outdoorlife.com/story/fishing/best-ways-to-rig-a-senko/ (quality: medium)
> - Tackle Warehouse: Neko Rig Gear Guide: https://www.tacklewarehouse.com/bass-fishing/gear-guides/neko-rig-patterns-techniques-for-bass-fishing.html (quality: high)
> - Tackle Warehouse: Weightless Wacky Worm Gear Guide: https://www.tacklewarehouse.com/bass-fishing/gear-guides/weightless-wacky-worm-patterns-techniques-for-bass-fishing.html (quality: high)
> - midwestoutdoors.com: https://midwestoutdoors.com/?p=185940 (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-weightless-texas-rig|Weightless Texas Rig / Texposed]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-wacky-rig|Wacky Rig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-worm-rigs|Worm Rigs]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

