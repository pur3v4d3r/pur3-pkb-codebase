---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/worm-rigs
- fishing/bass
- fishing/soft-plastic
aliases:
- Drop Shot
- dropshot
- drop shot rig
- dropshotting
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-worm-rigs]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-neko-rig]]'
- '[[tech-ned-rig]]'
- '[[tech-shaky-head]]'
technique_slug: drop-shot
family: worm-rigs
flagship: true
seasons:
- post-spawn
- summer
- winter
clarities:
- clear
depth_min_ft: null
depth_max_ft: null
cover:
- ledges
- open-water
- rock
- submerged-grass
forage:
- crawfish
- shad
target_species:
- largemouth bass
bait_classes:
- finesse-worm
- drop-shot-weight
model_categories:
- soft-plastic
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 80
ai_claim_count: 15
source_count: 10
filter_season: post-spawn
filter_clarity: clear
---
# Drop Shot

> [!abstract] Overview
> The drop shot rig puts the hook on a tag line above a weight tied at the end of the line, so the bait floats off the bottom and can be held in place. It is a finesse presentation: shake or drag it slowly on a slack line near the bottom, or hold it vertically over fish marked on sonar. Tag length, weight and line are scaled to depth, cover and water clarity.
> Part of [[moc-technique-worm-rigs|the Worm Rigs family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Drop Shot]
[**Family**:: Worm Rigs]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 80]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-post-spawn|post-spawn]], [[moc-season-summer|summer]], [[moc-season-winter|winter]]
> - water: clear
> - cover: ledges, open-water, rock, submerged-grass
> - forage: crawfish, shad

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ○ pre-spawn ○ spawn ● post-spawn ● summer ○    │
│               fall ● winter                                  │
│ Water         ○ tannic ○ stained ○ muddy ● clear             │
│ Cover         ledges, open-water, rock, submerged-grass      │
│ Forage        crawfish, shad                                 │
└──────────────────────────────────────────────────────────────┘
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Bass are suspended in the water column"| A0["Drop the rig down to the suspended marks spotted on the fishfinder."]
  Q -->|"Bass are actively feeding and aggressive"| A1["Lift the rod tip and reel up slack to make the rig lift and fall a few feet."]
  Q -->|"Bass are on the bed during spawn"| A2["Cast close to the bed and shimmy the bait at eye level with slight twitches."]
  Q -->|"No bites are occurring after some time"| A3["Deadstick the lure by leaving it stationary, then reel in a few feet and repeat."]
  Q -->|"Fishing in dirty water or low light"| A4["Use baits with vibrant color accents like a chartreuse tail to help fish find it."]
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

- The Palomar knot is the recommended way to tie the drop shot hook. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- Passing the tag through the hook eye from the front keeps the point facing up. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- Tie the hook to the fluorocarbon leader with a Palomar knot, then attach the weight to the end of the tag. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-drop-shot-for-bass-fishing.html)
- Tag (hook-to-weight) distance is typically 12 to 24 inches. (12-24 in) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- A Texas Parks & Wildlife angler ties the hook roughly 14-16 inches above the end of the line. (14-16 in) [tpwmagazine.com](https://tpwmagazine.com/archive/2005/mar/skillbuilder/)
- Lengthen the leader in deep, clear water. [tpwmagazine.com](https://tpwmagazine.com/archive/2005/mar/skillbuilder/)
- Using a Palomar knot and passing the tag end through the hook eye before attaching the weight creates a livelier, horizontal presentation. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- Nose hooking is the most common method for drop shot fishing as it maximizes the tail action and movement of the bait. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- When using a craw-style lure, a shorter leader provides a more natural look by keeping the bait closer to the bottom. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- Anglers typically use a size 2 to size 1/0 drop shot hook for standard presentations. (2 to 1/0 hook size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- A size 1 to size 1/0 worm hook is an alternative choice depending on the bait used. (1 to 1/0 hook size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- The rig consists of a small lead or tungsten weight at the line's end with a hook and soft plastic bait positioned 8 to 12 inches above it. (8 to 12 inches) [outdoorlife.com](https://outdoorlife.com/fishing/drop-shot)
- When using braid with a fluorocarbon leader, attach the leader to the braid using an FG knot or an Alberto knot. [outdoorlife.com](https://outdoorlife.com/fishing/drop-shot)
- Tie the hook to the leader using a Palomar knot, threading the leader back through the hook eye to keep the hook oriented vertically. [outdoorlife.com](https://outdoorlife.com/fishing/drop-shot)
- Attach the drop shot weight to the bottom of the line using a line clip or a simple clinch knot. [outdoorlife.com](https://outdoorlife.com/fishing/drop-shot)
- Tie a size 1-2 drop shot hook to the line end with a Palomar knot, leaving about a foot of tag. (1-2 hook size) [dwr.virginia.gov](https://dwr.virginia.gov/blog/drop-shotting-in-virginia/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - The Palomar Knot is the easiest and best knot for rigging a drop shot. (tacklewarehouse.com)
> - Running your tag through the front of the hook and exiting out the back ensures that your hook point is point up (tacklewarehouse.com)
> - Attach a drop shot weight to the end of the tag line. (tacklewarehouse.com)
> - Typically, the distance between the hook and the weight on your drop shot rig should be somewhere between 12" and 24". (tacklewarehouse.com)
> - I usually tie a worm hook about 14 to 16 inches above the end of the line with a Palomar knot. (tpwmagazine.com)
> - In deep, clear water, I increase the leader length. (tpwmagazine.com)
> - When tying up your drop shot using the Palomar knot, pass the tag end of your line back through the hook-eye before attaching your drop shot weight for a livelier and more horizontal presentation (tacklewarehouse.com)
> - The most common rigging method for drop-shot fishing is nose hooking, as it provides the best way to maximize the tail action and movement of your bait. (tacklewarehouse.com)
> - When drop shotting a craw-style lure, a shorter leader will provide a more natural look by keeping the bait closer to the bottom (tacklewarehouse.com)
> - For a standard drop shot, most anglers will utilize a size 2 to size 1/0 drop shot hook (tacklewarehouse.com)
> - or a a size 1 to 1/0 worm hook, depending on the type of bait that is being used on the drop shot. (tacklewarehouse.com)
> - In essence, a drop shot is anchored by a small lead or tungsten weight at the end of the line. About 8 to 12 inches above the weight is a small hook and a soft plastic worm or minnow. (outdoorlife.com)
> - If you’re fishing with a braid to fluorocarbon leader, you’ll need to attach the fluorocarbon to the braid. Use either an FG knot , or an Alberto knot . (outdoorlife.com)
> - Thread your hook 8 to 12 inches above the bottom of your fluorocarbon leader, then using a Palomar knot , tie on the hook. A quick tip: thread the end of the leader back through the eye of the hook (top to bottom) before putting on the weight. This will keep the hook straight up and down. (outdoorlife.com)
> - Using the line clip, or a simple clinch knot , attach your drop shot weight to the bottom of the line. (outdoorlife.com)
> - Start with tying a size 1-2 drop shot hook on to the end of your line with a Palomar knot, leaving about a foot of tag on the knot (dwr.virginia.gov)

## Gear and specs

- Start with a 3/16 oz drop shot weight and adjust. (0.1875 oz) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- Use the lightest weight possible so bass don't feel it; the example is 1/8 oz with 6 lb mono or 8 lb fluorocarbon in clear water. (0.125 oz) [tpwmagazine.com](https://tpwmagazine.com/archive/2005/mar/skillbuilder/)
- Typical drop shot hook is size 2 to 1/0. (2-1/0 hook size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- Sensitive spinning rod, 6'10" to 7'3". (6'10"-7'3" ft) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- High-vis braid 12-15 lb mainline. (12-15 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- 6-10 lb fluorocarbon leader in the lightest size workable. (6-10 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- Chartreuse-tailed worms help when fish need help finding the lure. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- Favorite drop shot lures imitate a minnow. [outdoorlife.com](https://www.outdoorlife.com/fishing/drop-shot/)
- Anglers should use a sensitive spinning rod between 6 feet 10 inches and 7 feet 3 inches long for optimal control and leverage. (6'10" to 7'3" length) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- A medium-light or medium-powered rod blank is recommended for fighting fish and absorbing head shakes. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- A fast or extra-fast rod tip is preferred to deliver quick hooksets and increased penetration, even in deep water. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- A split grip handle may provide increased sensitivity due to additional blank exposure compared to a full handle. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- A braided mainline of 12 to 15 pounds is recommended to provide a visual strike indicator for subtle bites. (12-15 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- Anglers should start with a 3/16 ounce drop shot weight and adjust based on wind and depth. (3/16 oz) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- A recommended drop shot rod is approximately 7 feet long with a fast or extra-fast action and medium-light or medium power. (7 feet) [outdoorlife.com](https://outdoorlife.com/fishing/drop-shot)
- The rod should have plenty of bend to handle the finesse nature of the tactic and the use of light line. [outdoorlife.com](https://outdoorlife.com/fishing/drop-shot)
- A high-quality reel drag is essential for fighting and landing large bass on light line. [outdoorlife.com](https://outdoorlife.com/fishing/drop-shot)
- Cylindrical drop shot weights are recommended for fishing around grass because they slide through emergent vegetation without getting caught. [outdoorlife.com](https://outdoorlife.com/fishing/drop-shot)
- Teardrop weights are preferred for rocky structures as their shape prevents them from sticking between rocks, unlike cylindrical weights. [outdoorlife.com](https://outdoorlife.com/fishing/drop-shot)
- Ball-shaped weights are best for pea gravel or mud bottoms because they slide along the bottom to keep the bait in position. [outdoorlife.com](https://outdoorlife.com/fishing/drop-shot)
- Anglers often use spinning reels with a braid-to-fluorocarbon leader setup for drop shot fishing. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-drop-shot-rig-spawning-bass/)
- Use a quarter-ounce weight for shallow water and up to three-quarters ounce for deep water or current. (0.25-0.75 ounce) [dwr.virginia.gov](https://dwr.virginia.gov/blog/drop-shotting-in-virginia/)
- A five-inch straight worm in a green color is a recommended starting bait. (5 inch) [dwr.virginia.gov](https://dwr.virginia.gov/blog/drop-shotting-in-virginia/)
- Anglers often use six to ten pound test fluorocarbon line for this technique. (6-10 lb) [dwr.virginia.gov](https://dwr.virginia.gov/blog/drop-shotting-in-virginia/)
- Use spinning gear with a sensitive rod and light line to detect subtle bites. [dwr.virginia.gov](https://dwr.virginia.gov/blog/drop-shotting-in-virginia/)
- The angler used a finesse worm for the drop shot presentation. [develop.bassmaster.com](https://develop.bassmaster.com/elite/news/cory-johnston-crushes-the-competition-at-the-st-johns-river/)
- Jay Przekurat used a Strike King Baby Z-Too soft plastic bait on a drop shot rig to catch a key fish. [si.com](https://www.si.com/onsi/fishing/bass-fishing/final-day-bassmaster-elite-st-johns-river-bill-lowen-wins-second-elite-trophy)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Start with a drop shot weight around 3/16 oz in size and adjust from there (tacklewarehouse.com)
> - In clear water I use 6-pound monofilament or 8-pound fluorocarbon line with 1/8-ounce weights. (tpwmagazine.com)
> - For a standard drop shot, most anglers will utilize a size 2 to size 1/0 drop shot hook (tacklewarehouse.com)
> - Look for the most sensitive spinning rod you can get your hands on, and also one in the 6’10” to 7’3” range (tacklewarehouse.com)
> - Start with a high-vis braided mainline from 12- to 15-lb (tacklewarehouse.com)
> - Top it off with a 6- to 10-lb fluorocarbon leader in the lightest size you can get away with (tacklewarehouse.com)
> - worms with a chartreuse tail are often a deadly option when the fish need help finding the lure. (tacklewarehouse.com)
> - With that, my favorite drop shot lures typically imitate a minnow. (outdoorlife.com)
> - Look for the most sensitive spinning rod you can get your hands on, and also one in the 6’10” to 7’3” range, which will provide the perfect balance of control and leverage (tacklewarehouse.com)
> - A medium-light or medium-powered blank is excellent for fighting fish and absorbing angry head shakes (tacklewarehouse.com)
> - a fast or extra-fast tip delivers quick hooksets and increased penetration, even in deep water (tacklewarehouse.com)
> - some would argue that the additional blank exposure from a split grip handle can provide increased sensitivity (tacklewarehouse.com)
> - Start with a high-vis braided mainline from 12- to 15-lb to provide a visual strike indicator for slack line or subtle bites. (tacklewarehouse.com)
> - Start with a drop shot weight around 3/16 oz in size and adjust from there depending on how windy it is and the depth you are fishing. (tacklewarehouse.com)
> - look for a rod that’s about 7’ long, has a fast or extra-fast action, and a medium-light or medium power. (outdoorlife.com)
> - You want a rod that has plenty of bend since this is a finesse tactic that requires light line. (outdoorlife.com)
> - A high-quality drag is going to make a world of difference when it comes to fighting and landing big bass on light line. (outdoorlife.com)
> - Cylindrical weights work best when fishing a drop shot around grass. The cylinder weight seems to slide through young, emergent grass without getting caught up like a teardrop or ball weight does. (outdoorlife.com)
> - Teardrop weights are a go-to when fishing a drop shot around big rock structures, the teardrop shape helps keep the weight from sticking between rocks, where cylindrical weights tend to sink down in. (outdoorlife.com)
> - Ball shaped drop shot weights seem to work best when fishing around pea gravel or mud. In these areas, the weight will slide along the bottom well and help you keep your bait in position (outdoorlife.com)
> - Avid bass anglers often fish spinning reels with a braid-to-fluorocarbon leader. (outdoorlife.com)
> - we typically recommend ¼-ounce weight for shallower fishing and all the way up to ¾-ounce for deep water fishing or water with current (dwr.virginia.gov)
> - A good place to start would be a five-inch straight worm in a green (dwr.virginia.gov)
> - Anglers often target smallmouth and largemouth bass using six- to 10-lb fluorocarbon lines (dwr.virginia.gov)
> - Use spinning gear with a sensitive rod and light line to detect subtle bites (dwr.virginia.gov)
> - Johnston said he caught those fish by flipping various worms and creature baits and drop shotting a finesse worm. (develop.bassmaster.com)
> - On Day 4, Przekurat started in the canals, but later returned to Salt Springs and added a key fish on a dropshot with a Strike King Baby Z-Too. (si.com)

## Retrieve and presentation

- Shake on a slack line keeping the weight on the bottom. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- Treat it mostly as a stationary rig. [outdoorlife.com](https://www.outdoorlife.com/fishing/drop-shot/)
- Long pauses give sluggish bass time to find the bait. [tpwmagazine.com](https://tpwmagazine.com/archive/2005/mar/skillbuilder/)
- Drop to suspended marks spotted on the fishfinder. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- Post-spawn: long casts along a drop-off, slowly dragging or gently jigging. [outdoorlife.com](https://www.outdoorlife.com/fishing/drop-shot/)
- To impart action, hold the rod loose and shake the lure on a slack line while keeping the weight in constant contact with the bottom. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- If bites are not occurring, try deadsticking the lure by leaving it stationary in place, then reeling it in a few feet and repeating the process. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- When using a swimbait, pull the drop shot along the bottom to maximize the tail action of the lure. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- For actively feeding bass, use a jigging action by lifting the rod tip and reeling up slack to make the rig lift and fall a few feet. [outdoorlife.com](https://outdoorlife.com/fishing/drop-shot)
- During the spawn, cast close to the bed and shimmy the bait at eye level using slight twitches of the rod tip. [outdoorlife.com](https://outdoorlife.com/fishing/drop-shot)
- The drop shot should be worked slowly with patience, ensuring slack is kept out of the line to detect subtle bites. [outdoorlife.com](https://outdoorlife.com/fishing/drop-shot)
- The rig can be fished vertically or cast out and slowly worked back to the boat, similar to a Texas rig. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-drop-shot-rig-spawning-bass/)
- Strike detection involves watching the line for streaking to the left or right, as not every bite will jump the line or send a jolt down the rod. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-drop-shot-rig-spawning-bass/)
- Keep the weight on the bottom and gently shake the rod tip rather than dragging it. [dwr.virginia.gov](https://dwr.virginia.gov/blog/drop-shotting-in-virginia/)
- Adjust the leader length to match the fish's position in the water column. [dwr.virginia.gov](https://dwr.virginia.gov/blog/drop-shotting-in-virginia/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Generally speaking, you want to shake the drop shot on a slack line with the weight maintaining constant bottom contact (tacklewarehouse.com)
> - Most of the time, you can think of the drop shot as a fairly stationary rig. (outdoorlife.com)
> - Long pauses between hops gives sluggish bass time to find the bait and decide to eat it. (tpwmagazine.com)
> - unless you are dropping down to suspended marks that you have spotted on your fishfinder. (tacklewarehouse.com)
> - Make long casts along the drop off and slowly drag or gently jig the rig back to you. (outdoorlife.com)
> - Generally speaking, you want to shake the drop shot on a slack line with the weight maintaining constant bottom contact, unless you are dropping down to suspended marks that you have spotted on your fishfinder. (tacklewarehouse.com)
> - if you haven’t been bit in some time, try “deadsticking” your drop shot by leaving it in place without moving it, reeling it in a few feet and repeating. (tacklewarehouse.com)
> - with a swimbait, consider pulling the drop shot along the bottom to maximize the tail action. (tacklewarehouse.com)
> - I’ve found success by adding more of a jigging action to the rig when fishing a drop shot around actively feeding bass as well. With this, you can lift your rod tip and reel up the slack, causing your rig to lift off the bottom and fall back down a few feet from the initial cast. (outdoorlife.com)
> - you can cast it close to their bed and simply shimmy that bait at eye level with slight twitches of your rod tip. (outdoorlife.com)
> - Since it’s a finesse technique, remember to have patience, work it slow, and keep the slack out of your line. (outdoorlife.com)
> - The rig can be fished vertically, or cast out and slowly worked back to the boat similar to a Texas rig. (outdoorlife.com)
> - Not every bite will jump your line or be hard enough to send a jolt down your rod, but if your line starts streaking off to the right or left of where you cast it, it’s a safe bet that a hungry bass is on the other end. (outdoorlife.com)
> - Shake, don’t drag—let the weight sit on the bottom while gently shaking the rod tip (dwr.virginia.gov)
> - Adjust leader length depending on where the fish are positioned in the water column (dwr.virginia.gov)

## Common mistakes

- Over-working the lure. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- Moving it too fast gets it ignored. [tpwmagazine.com](https://tpwmagazine.com/archive/2005/mar/skillbuilder/)
- Keep slack and line control in check. [outdoorlife.com](https://www.outdoorlife.com/fishing/drop-shot/)
- Anglers should not expect every bite to send a jolt down the rod, as drop shot bites are often subtle. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-drop-shot-rig-spawning-bass/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - try not to get carried away with constantly shaking, twitching, and ultimately overworking your lure. (tacklewarehouse.com)
> - If you move it too fast, the bass will ignore it. (tpwmagazine.com)
> - Since it’s a finesse technique, remember to have patience, work it slow, and keep the slack out of your line. (outdoorlife.com)
> - Not every bite will send a jolt down your rod, but typically, when a bass bites a drop shot, you’ve got a great chance of getting a hook into the roof of their mouth. (outdoorlife.com)

## Conditions: season, clarity, depth, temperature

- Slow down in colder months. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- Clarity and local forage drive color choice. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- Most bass live along the bottom year-round. [outdoorlife.com](https://www.outdoorlife.com/fishing/drop-shot/)
- In vegetation, go more weedless. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- The drop shot is considered an excellent year-round technique that performs best in clear water and pressured fisheries. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- Wacky-rigging drop shot baits is recommended during warmer months when fish are active and feeding aggressively. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- During colder months, it is important to slow down the presentation and use scent markers to add attraction to the bait. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- In dirty water, low-light conditions, or overcast weather, use baits with vibrant color accents like a chartreuse tail to help fish find the lure. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- On bright days with bluebird skies, use soft-plastic baits with flake to capture sun reflection and attract fish attention. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html)
- The technique originated in clear water impoundments in California where bass had learned to avoid other lures due to high pressure. [outdoorlife.com](https://outdoorlife.com/fishing/drop-shot)
- The drop shot is effective year-round and works in various locations across the country, including Texas and New York. [outdoorlife.com](https://outdoorlife.com/fishing/drop-shot)
- Post-spawn drop shot fishing works well when water temperatures are in the high 60s to low 70s and bait fish stage in the middle water column. [outdoorlife.com](https://outdoorlife.com/fishing/drop-shot)
- The drop shot is effective for catching bass during the spawn period. [outdoorlife.com](https://outdoorlife.com/fishing/drop-shot)
- The technique works well around bottom cover such as boulders, laydowns, and ledges where bass ambush baitfish. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-drop-shot-rig-spawning-bass/)
- Small shad or minnow-style baits are effective in clearer lakes. [dwr.virginia.gov](https://dwr.virginia.gov/blog/drop-shotting-in-virginia/)
- Worm-style plastics perform better in stained or pressured environments. [dwr.virginia.gov](https://dwr.virginia.gov/blog/drop-shotting-in-virginia/)
- Cold temperatures in February on the St. Johns River in Florida made the expected bedding bite less productive for bass. [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)

> [!evidence]- Source wording (verbatim, verified against the page)
> - During the colder months, it becomes even more important to slow things down (tacklewarehouse.com)
> - As always, water clarity and your local forage will play a big role in determining the best color for each situation (tacklewarehouse.com)
> - Most bass live along the bottom throughout the year, that’s where the cover is. (outdoorlife.com)
> - When fishing areas with vegetation and other types of cover, you may need to adopt a more weedless approach (tacklewarehouse.com)
> - the drop shot is an excellent year-round technique that excels in clear water and pressured fisheries (tacklewarehouse.com)
> - Experiment with wacky-rigging your drop shot baits during the warmer months of the year. When the fish are active and feeding more aggressively, there are times when the added action of a wacky rig can outperform standard rigging methods. (tacklewarehouse.com)
> - During the colder months, it becomes even more important to slow things down, so many anglers will use scent markers to add some color and attraction to the belly or tail of their drop-shot bait (tacklewarehouse.com)
> - When fishing dirty water, low-light conditions, or overcast weather, try using drop-shot baits with vibrant color accents; worms with a chartreuse tail are often a deadly option when the fish need help finding the lure. (tacklewarehouse.com)
> - On bright days with bluebird skies, try using soft-plastic baits with flake to capture the reflection of the sun and the attention of the fish. (tacklewarehouse.com)
> - By most accounts, the drop shot got its start out West in the clear water impoundments of California. These highly pressured bodies of water have plenty of giant bass, but after years of seeing every jig, jerkbait, crankbait , and swimbait out there, they learned to avoid them. (outdoorlife.com)
> - The drop shot has since become a staple in most bass boat decks any time of year. It’s a technique that any serious bass angler knows how to rig and when to throw. I’ve thrown the drop shot all around the country, from Texas to New York, and I’ve found that it works everywhere. (outdoorlife.com)
> - this early-summer time frame brings water temperatures in the high 60’s to low 70’s and the bait fish will be staging in the middle of the water column (outdoorlife.com)
> - Learn how to rig and fish a drop shot to catch more bass during the spawn—learn tips on gear, technique, and timing for success. (outdoorlife.com)
> - Whether it’s a boulder, a laydown, or a ledge, these ambush predators are able to hide and attack unsuspecting bait fish as they swim by or are carried past in current. (outdoorlife.com)
> - Small shad or minnow-style baits work exceptionally well in clearer lakes (dwr.virginia.gov)
> - while worm-style plastics stand out in more stained or pressured environments (dwr.virginia.gov)
> - the tournament started as another “polar vortex’ blew through Florida. The fish were further along in their spawning cycle, but cold temperatures made the expected bedding bite less productive. (si.com)

## Florida notes

- The technique was employed during a tournament held on the St. Johns River in Florida. [develop.bassmaster.com](https://develop.bassmaster.com/elite/news/cory-johnston-crushes-the-competition-at-the-st-johns-river/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - PALATKA, Fla. — Cory Johnston fished a full tournament. But with all due respect to nine other talented and worthy Top 10 competitors, he could’ve slept in the final day and still won the MAXAM Tire Bassmaster Elite at St. Johns River. (develop.bassmaster.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The drop shot rig isolates the hook and bait from the weight, creating a separation that allows the plastic to hover naturally above the substrate. By tying the hook to a tag line that extends above the terminal weight, you position the bait in the strike zone without the visual distraction of lead. This finesse presentation mimics a foraging crawfish or a suspended shad, appealing to bass that have learned to avoid heavier, more conspicuous lures. The bait floats off the bottom, ready to be nudged into a curious fish's path, while the weight remains buried or resting on the ledge, rock, or submerged grass. This vertical alignment is critical because most bass live along the bottom year-round, scanning for easy meals rather than chasing active prey.
>
> To trigger a strike, you must manipulate the bait with subtle, deliberate movements. Holding the rod loose, you shake the lure on a slack line, keeping the weight in constant contact with the bottom. This vibration travels through the water column, signaling life to a nearby predator. In clear water, where bass inspect bait closely, this slow, stationary approach is often more effective than aggressive retrieves. The bait’s natural tail action, maximized by nose hooking, creates a lifelike profile that invites probing bites. If the fish are suspended over marked structure, you can drop the rig vertically and hold it in place, allowing the bait to drift gently with the current. This patience is key, as sluggish bass need time to locate and commit to the offering.
>
> The feeding behavior triggered by this rig is often predatory but cautious. Bass do not always inhale the bait with force; instead, they may bump it or hold it in their mouths. This subtle interaction requires keen line control to detect. The separation of weight and hook ensures that the bite is not masked by the drag of the lead. You are essentially offering a meal that requires minimal effort for the fish, reducing the risk of rejection. In pressured fisheries, where bass are wary of standard presentations, this method stands out. The bait appears as a natural, unthreatening entity, encouraging even the most selective fish to feed. By understanding this dynamic, you can adjust your retrieve to match the fish’s mood, whether they are actively feeding or holding tight to cover.
>
> ### Building the setup
>
> Start by selecting a fluorocarbon leader, ideally in the 6 to 10 pound test range, to maintain invisibility in clear water. Tie a size 2 to size 1/0 drop shot hook to the end of the leader using a Palomar knot. This knot is strong and reliable, ensuring the hook stays secure under pressure. Pass the tag line through the hook eye from the front, keeping the point facing up. This orientation creates a livelier, horizontal presentation that enhances the bait’s natural movement. Leave a tag length of 12 to 24 inches, adjusting based on depth and cover. In deep, clear water, lengthen the leader to keep the bait away from the weight’s shadow. For craw-style lures, a shorter leader keeps the bait closer to the bottom, providing a more natural look.
>
> Attach the weight to the end of the tag using a line clip or a simple clinch knot. Choose the weight shape based on the bottom type. Cylindrical weights slide through emergent vegetation, making them ideal for grassy areas. Teardrop weights are preferred for rocky structures, as their shape prevents them from sticking between rocks. Ball-shaped weights work best on pea gravel or mud bottoms, sliding along the surface to keep the bait in position. Start with a 3/16 ounce weight and adjust based on wind and depth. In clear water, use the lightest weight possible, such as 1/8 ounce, so bass do not feel the lead. This ensures the bait remains suspended and natural-looking.
>
> Thread the soft plastic bait onto the hook, nose hooking to maximize tail action. Pinch the worm’s head firmly against the hook shank to prevent it from sliding off during a fight. Leave a small gap between the worm head and hook eye so the bait moves freely in the current. Check that the bait runs true by casting it into the water and observing its movement. The bait should hover vertically, with the tail swaying gently. If it tilts or drags, adjust the tag length or weight position. Ensure the hook point is exposed and ready to penetrate. This setup allows you to present the bait with precision, adapting to various conditions and fish behavior. By paying attention to these details, you create a rig that is both effective and reliable, ready to catch bass in a variety of environments.
>
> ### Choosing the gear
>
> Selecting the right rod is the first step in refining your drop shot feel. A sensitive spinning rod between 6 feet 10 inches and 7 feet 3 inches long offers the ideal balance of control and leverage for this finesse tactic. You want a medium-light or medium-powered blank that possesses enough bend to absorb head shakes while still providing the backbone needed to lift fish from deep structure. The tip should be fast or extra-fast, which allows you to deliver quick hooksets and increases penetration even in deep water. This specific action helps you set the hook gently, avoiding the common mistake of tearing the soft plastic from the bass's mouth. A split grip handle can further enhance your experience by exposing more of the blank, thereby increasing the sensitivity you feel through the line. This setup ensures that subtle bites, which often manifest as line streaking rather than hard pulls, are not missed.
>
> Line selection directly impacts how you detect strikes and how the bait moves in the water. A high-vis braid of 12 to 15 pounds serves as your mainline, providing a visual strike indicator for those subtle bites that might otherwise go unnoticed on the rod tip. You then attach a 6 to 10 pound fluorocarbon leader, choosing the lightest size that remains workable for your conditions. This combination is critical in clear water, where wary bass inspect the bait closely. The braid’s lack of stretch allows you to feel the bottom texture and maintain constant contact with the weight, while the fluorocarbon’s low visibility keeps the bait natural. When tying these two lines together, an FG knot or an Alberto knot ensures a strong, low-profile connection. This setup allows you to keep slack out of the line, which is essential for detecting the slight twitches that indicate a bass has taken the bait rather than just bumping it.
>
> The weight you choose dictates how the rig interacts with the bottom and how easily you can hold it in place. Start with a 3/16 ounce drop shot weight and adjust based on wind and depth, always aiming for the lightest weight possible so the bass does not feel it. In clear water, a 1/8 ounce weight paired with 6 or 8 pound line is a standard effective combination. However, you may need to go up to a quarter-ounce for shallow water or as high as three-quarters ounce for deep water or current. The shape of the weight also matters significantly. Cylindrical weights are recommended for fishing around grass because they slide through emergent vegetation without getting caught. For rocky structures, teardrop weights are preferred as their shape prevents them from sticking between rocks. Ball-shaped weights work best on pea gravel or mud bottoms, sliding along the surface to keep the bait in position. Using a weight that is too heavy causes the bait to drag instead of hovering near the bottom, ruining the presentation.
>
> Finally, the hook and bait combination must be scaled to the environment. A size 2 to size 1/0 drop shot hook is typical for standard presentations, though a size 1 to size 1/0 worm hook is an alternative depending on the bait. In clear water, a smaller, more natural-colored worm is often required to avoid spooking wary bass. A five-inch straight worm in a green color is a recommended starting point, especially when imitating local forage like crawfish or shad. Pinch the worm's head firmly against the hook shank to prevent it from sliding off during a fight, but leave a small gap between the head and hook eye so the bait moves freely in the current. This attention to detail ensures that the rig remains intact under pressure and presents a lifelike profile that triggers strikes from bass that have learned to avoid other lures due to high pressure.
>
> ### Working the bait
>
> The drop shot demands patience because the bait must hover just above the bottom rather than swim actively. You hold the rod loose and shake the lure on a slack line, ensuring the weight stays in constant contact with the substrate. This gentle vibration mimics a struggling prey item without the aggressive movement that often spooks wary fish. If bites stall, deadstick the lure by leaving it stationary for long pauses, giving sluggish bass time to investigate the presentation. You can also drag the rig slowly along the bottom, similar to a Texas rig, to cover more water while maintaining that subtle action. The key is keeping slack out of the line to detect subtle bites, as most strikes will not send a jolt down the rod.
>
> Depth control relies on adjusting the leader length to match the fish's position in the water column. In clear water, lengthen the leader to keep the bait higher above the weight, reducing visibility and allowing the fish to inspect it from a distance. When using a craw-style lure, a shorter leader provides a more natural look by keeping the bait closer to the bottom. You must watch the line tip for subtle twitches or streaking to the left or right, as these are the primary indicators of a take. When you see that movement, lift the rod tip slightly to set the hook gently. A hard strike will tear the soft plastic from the fish's mouth, so a controlled, upward motion is essential for penetration.
>
> You need to maintain constant contact with the weight by feeling the bottom texture. This tactile feedback helps you detect when a fish grabs the bait, especially in situations where visual cues are minimal. If the weight drags instead of hovering, you are using too heavy a weight, which dampens the signal and ruins the presentation. Adjust your weight to the lightest size possible so the bass does not feel it, allowing the bait to float naturally. This finesse approach requires a sensitive spinning rod to transmit these micro-movements from the water to your hand, ensuring you do not miss the strike.
>
> Over-working the lure is a common mistake that leads to ignored presentations. Moving the bait too fast disrupts the slow, deliberate cadence that effective drop shot fishing requires. Instead, focus on long pauses and gentle shakes, allowing the bait to settle into its natural position. This method works best when you treat the rig as a stationary tool rather than an active lure, letting the fish come to you. By controlling the slack and maintaining a slow pace, you maximize your chances of connecting with bass that are holding tight to structure or suspended in the water column.
>
> ### Reading conditions
>
> The drop shot is an excellent year-round technique that performs best in clear water and pressured fisheries. During colder months, you must slow down the presentation because bass metabolism decreases, making the slow, stationary approach more effective than active retrieves. In post-spawn conditions, when water temperatures are in the high 60s to low 70s, bait fish often stage in the middle water column. This is the time to adjust your leader length to keep the bait suspended at that depth, matching the forage. You should use scent markers to add attraction to the bait, as cold water reduces the fish's ability to detect visual cues.
>
> Clarity and local forage drive your color choice. In clear water, use small, natural-colored worms to avoid spooking wary bass that inspect the bait closely. Small shad or minnow-style baits are particularly effective in these conditions, imitating the prey species that bass target. On bright days with bluebird skies, select soft-plastic baits with flake to capture sun reflection and attract fish attention. Conversely, in dirty water, low-light conditions, or overcast weather, use baits with vibrant color accents like a chartreuse tail to help fish find the lure. This contrast ensures the bait remains visible even when visibility is poor.
>
> Wind and light also influence your strategy. In vegetation, go more weedless by selecting cylindrical weights that slide through emergent vegetation without getting caught. This allows you to fish tight to cover without losing your rig. When fishing in open water, you can use a heavier weight to maintain contact with the bottom, but always adjust based on wind and depth. The goal is to keep the bait in the strike zone, whether that is just above the bottom or suspended in the middle of the water column. By reading these conditions, you can tailor your presentation to the specific needs of the fish, increasing your chances of success.
>
> You must also consider the time of day and light levels. In low-light conditions, the drop shot becomes even more effective because bass rely less on visual cues and more on vibration and shape. This is when the subtle shake of the bait becomes critical. You should focus on areas where bass are likely to hold, such as ledges or submerged grass, and present the bait slowly. By adapting your technique to the prevailing conditions, you can consistently find and catch bass, regardless of the season or water clarity.
>
> ### Cover and structure
>
> The drop shot works well around bottom cover such as boulders, laydowns, and ledges where bass ambush baitfish. You should focus your efforts on these areas, as they provide the structure that bass need to feel secure. When approaching rocky structures, use teardrop weights as their shape prevents them from sticking between rocks, unlike cylindrical weights. This allows you to fish tight to the rocks without losing your rig. In submerged grass, cylindrical weights are recommended because they slide through emergent vegetation without getting caught. This makes it possible to fish the edges of grass beds effectively, where bass often hold.
>
> Open-water areas are also suitable for the drop shot, especially when fish are suspended in the middle water column. You can drop the rig vertically over fish marked on sonar, adjusting the leader length to match their depth. This method is particularly effective in clear water, where you can see the fish and present the bait directly to them. In pea gravel or mud bottoms, ball-shaped weights are best because they slide along the bottom to keep the bait in position. This ensures that the bait remains in the strike zone, even in soft substrates where other weights might sink or get stuck.
>
> You should skip areas where the bottom is too rough or where the current is too strong for the light weight you are using. In these situations, the bait will drag instead of hovering, ruining the presentation. Instead, focus on areas where you can maintain constant contact with the bottom and keep the bait in the desired position. By selecting the right weight for the bottom type, you can ensure that your presentation remains effective and natural. This attention to detail is what separates successful drop shot fishing from missed opportunities.
>
> When casting to structure, aim for the edges where the bottom changes. These transitions are where bass are most likely to hold, waiting for prey to pass. You should work the bait slowly along these edges, using the shake and pause technique to attract their attention. By focusing on these key areas and using the appropriate weight for the bottom type, you can maximize your chances of success. The drop shot is a versatile technique that can be adapted to a wide range of cover and structure, making it a valuable tool in your fishing arsenal.
>
> ### Mistakes and fixes
>
> The most frequent error is over-working the lure, which often results in ignored presentations because the movement feels unnatural to wary bass. When you shake the rod tip too vigorously or drag the weight across the bottom with tension, the bait loses its subtle, hovering quality. To correct this, you must keep the line slack and treat the rig as a stationary object. Hold the rod loose and impart gentle twitches that barely disturb the water, allowing the soft plastic to settle back into a vertical position. This patience is essential because most bites are subtle streaks in the line rather than hard jolts, so maintaining slack lets you detect these faint signals without spooking the fish.
>
> Another critical mistake is using a weight that is too heavy for the conditions. If the lead or tungsten is excessive, the bait drags instead of hovering near the bottom, creating a false impression that scares off nearby bass. You should always start with the lightest weight possible, such as a fraction of an ounce in clear water, and adjust only if the weight lifts off the bottom. For rocky structures, a teardrop shape helps the weight slide between crevices without sticking, whereas a ball shape is better for mud or gravel where you need the bait to stay in place. Selecting the wrong weight shape for the bottom type leads to missed opportunities and tangled rigs.
>
> Ignoring the slack line between the hook and the weight is a third common pitfall that dampens strike signals. If you reel in too much line, the connection becomes taut, and the subtle movement of a bass manipulating the bait is lost. You must keep constant contact with the weight by feeling the bottom texture through the line. If you are fishing in vegetation, using a weedless design and a cylindrical weight helps the rig slide through emergent grass without getting caught. By maintaining proper slack and choosing the right weight shape, you ensure the bait presents itself naturally and you can detect even the faintest signs of interest.
>
> ### Adjusting when it is not working
>
> When bites stop coming, the first adjustment to make is the weight. If the bait is dragging or lifting off the bottom, switch to a lighter weight to restore the hover. Conversely, if the weight is lifting in wind or current, a slightly heavier option will keep the bait in position. This change directly affects how the bait sits relative to the bottom, which is critical for bass that hold along the bottom year-round. Once the weight is correct, adjust the leader length to match the fish's position in the water column. A shorter leader keeps the bait closer to the bottom, which is ideal for craw-style lures, while a longer leader places the bait higher in the water column for suspended marks.
>
> Next, modify the size and color of the bait. In clear water, a smaller, more natural-colored worm is often best because wary bass inspect the bait closely. If the water is stained or visibility is low, a bait with vibrant color accents like a chartreuse tail helps fish find the lure. Forage type also drives color choice; if shad are present, a minnow-style imitation works well, while a worm-style plastic performs better in pressured environments. Changing the bait size and color can make a significant difference in how the bass perceives the offering, especially when they are selective.
>
> Finally, alter the speed and location of your presentation. In colder months, slow down the presentation and use long pauses to give sluggish bass time to find the bait. If the fish are actively feeding, a jigging action that lifts the rig a few feet can trigger strikes. If the current spot is not producing, move to different cover such as ledges, rock, or submerged grass where bass ambush baitfish. By systematically adjusting weight, size, color, speed, and location, you can adapt the drop shot to changing conditions and keep the bait in the strike zone.
>
> ### Adapting it to stained, grassy and tannic waters
>
> When the water takes on a tea-colored hue from tannins or suspended silt, visual clarity drops significantly, forcing bass to rely more on vibration and silhouette than fine detail. In these stained conditions, the drop shot remains effective because the weight maintains constant contact with the bottom, transmitting subtle movements through the water column. You should select a cylindrical weight for grassy edges, as this shape slides through emergent vegetation without snagging, unlike teardrop or ball weights that might catch on stems. The clear water notes suggest using lighter, natural colors, but in stained water, you need to increase the visual profile of the bait to help fish locate it. A chartreuse tail or a vibrant accent color provides the necessary contrast against the murky background, ensuring the lure is visible even when the water is opaque. This adjustment compensates for the reduced light penetration and the bass's tendency to feed on shape and movement in low-visibility environments.
>
> The presence of wood and grass edges creates a complex structure where bass ambush forage like crawfish and shad. In these areas, a weedless presentation is critical to avoid constant snags that would otherwise halt your progress. The drop shot rig, with its weight at the end and hook above, naturally presents a weedless profile, allowing you to fish tight to laydowns and submerged grass without the hook catching on stems. You should use a shorter leader in these grassy zones to keep the bait closer to the bottom, where the forage typically resides. This positioning maximizes the chance of interaction with the bass, which are often holding in the shade of the wood or the edge of the grass. The finesse nature of the rig allows you to feel the bottom texture and detect when a fish bumps the bait, even in the thick cover.
>
> In stained water, the retrieve should be slower and more deliberate, as bass metabolism is often lower in these cooler, tannic environments. Long pauses give the fish time to find the bait, which is crucial when they are not actively chasing. You should shake the lure on a slack line, keeping the weight on the bottom, to impart just enough movement to attract attention without spooking the fish. The braid mainline acts as a strike indicator, allowing you to see subtle twitches that might otherwise be missed in the heavy cover. This setup provides the sensitivity needed to detect bites in the grass, where the line might be obscured by stems. By combining a weedless weight, a vibrant bait, and a slow, deliberate retrieve, you can effectively target bass in stained, grassy waters, leveraging the drop shot's ability to present a natural, bottom-hugging profile.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Pinch the worm's head firmly against the hook shank to prevent it from sliding off during a fight. *(judge: plausible)*
> - Leave a small gap between the worm head and hook eye so the bait moves freely in the current. *(judge: plausible)*
> **Gear**
> - Select a slow-speed spinning reel with a smooth drag system to handle sudden heavy strikes without breaking the light line. *(judge: plausible)*
> - Choose a medium-light power rod to provide enough backbone for lifting fish from deep structure while maintaining sensitivity. *(judge: plausible)*
> - Use a 1/0 or 2/0 hook when targeting larger bass that require a stronger point for penetration. *(judge: plausible)*
> **Retrieve**
> - Watch the line tip for subtle twitches that indicate a bass has taken the bait rather than just bumping it. *(judge: supported)*
> - Lift the rod tip slightly to set the hook gently, avoiding tearing the soft plastic from the fish's mouth. *(judge: supported)*
> - Maintain constant contact with the weight by feeling the bottom texture to detect when a fish grabs the bait. *(judge: supported)*
> - Pause the lure for ten seconds after dropping it to let curious bass investigate the stationary presentation. *(judge: plausible)*
> **Mistakes**
> - Setting the hook too hard often pulls the soft plastic out of the bass's mouth entirely. *(judge: supported)*
> - Using a weight that is too heavy causes the bait to drag instead of hovering near the bottom. *(judge: supported)*
> - Ignoring the slack line between the hook and weight leads to missed strikes because the signal is dampened. *(judge: supported)*
> **Conditions**
> - This rig excels in stained water where bass rely on vibration and shape rather than visual cues to locate prey. *(judge: plausible)*
> - Cold water temperatures slow down bass metabolism, making the slow, stationary drop shot presentation more effective than active retrieves. *(judge: supported)*
> - Clear water requires a smaller, more natural-colored worm to avoid spooking wary bass that inspect the bait closely. *(judge: supported)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Catalog baits for this technique (owned class, not yet inventoried)

- [[cat-berkley-powerbait-maxscent-flat-worm|Berkley PowerBait MaxScent Flat Worm]]
- [[cat-gary-yamamoto-kut-tail-worm|Gary Yamamoto Kut-Tail Worm]]
- [[cat-reaction-innovations-smallie-beaver|Reaction Innovations Smallie Beaver]]
- [[cat-strike-king-rage-swimmer|Strike King Rage Swimmer]]

## Example baits (private reference photos)

> [!info]- Photos of catalog baits fished with this technique
> Retailer or maker thumbnails kept in a gitignored local folder; not republished. Each links to its catalog note.
>
> | | | |
> |---|---|---|
> | ![[cat-strike-king-rage-swimmer-01-kvd-magic.webp\|140]]<br>[[cat-strike-king-rage-swimmer|Strike King Rage Swimmer]] |  |  |

## Waters with matching cited cover

- [[loc-lake-george|Lake George]] (cited cover: ledges, rock, submerged-grass)
- [[loc-lower-st-johns-river|Lower St. Johns River (Jacksonville to Palatka)]] (cited cover: ledges, rock, submerged-grass)
- [[loc-st-johns-river-at-palatka|St. Johns River at Palatka]] (cited cover: ledges, open-water, submerged-grass)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: ledges, submerged-grass)
- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: ledges, submerged-grass)
- [[loc-rodman-reservoir|Rodman Reservoir and the Ocklawaha River]] (cited cover: ledges, submerged-grass)
- [[loc-black-creek|Black Creek]] (cited cover: submerged-grass)
- [[loc-doctors-lake|Doctors Lake]] (cited cover: submerged-grass)

## Field protocols (AI-generated)

- [[proto-drop-shot|Drop Shot protocols]]
- [[proto-finesse-fishing|Finesse Fishing protocols]]
- [[proto-finesse-worm|Finesse Worm protocols]]

## Related techniques

- [[tech-neko-rig|Neko Rig]]
- [[tech-ned-rig|Ned Rig]]
- [[tech-shaky-head|Shaky Head]]
- [[tech-split-shot-rig|Split Shot / Mid-Strolling]]
- [[tech-wacky-rig|Wacky Rig]]

> [!attention]- Not found / dropped
> - North Florida-specific drop shot use (tannic water, Rodman, Lake George)
> - numeric water-temperature or depth ranges
> - specific worm size/length
> - fishingbooker.com leader/hook quotes not used (low quality)
> - Drop shot on tannic/black water or small north Florida ponds
> - Drop-shot rigging for Florida mats beyond the single Bassmaster sentence
> - 21 claims dropped: quote not verified verbatim or page not fetchable

> [!methodology-and-sources]- Sources
> - Tackle Warehouse: Guide to Drop Shot Fishing: https://www.tacklewarehouse.com/bass-fishing/gear-guides/drop-shot-patterns-techniques-for-bass-fishing.html (quality: high)
> - Tackle Warehouse: How to Rig a Drop Shot: https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-drop-shot-for-bass-fishing.html (quality: high)
> - Texas Parks & Wildlife Magazine: Skillbuilder (2005): https://tpwmagazine.com/archive/2005/mar/skillbuilder/ (quality: medium)
> - Outdoor Life: Drop shot: https://www.outdoorlife.com/fishing/drop-shot/ (quality: medium)
> - outdoorlife.com: https://outdoorlife.com/fishing/drop-shot (quality: medium)
> - www.outdoorlife.com: https://www.outdoorlife.com/fishing/how-to-fish-a-drop-shot-rig-spawning-bass/ (quality: medium)
> - dwr.virginia.gov: https://dwr.virginia.gov/blog/drop-shotting-in-virginia/ (quality: medium)
> - www.si.com: https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river (quality: medium)
> - develop.bassmaster.com: https://develop.bassmaster.com/elite/news/cory-johnston-crushes-the-competition-at-the-st-johns-river/ (quality: medium)
> - www.si.com: https://www.si.com/onsi/fishing/bass-fishing/final-day-bassmaster-elite-st-johns-river-bill-lowen-wins-second-elite-trophy (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-neko-rig|Neko Rig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-ned-rig|Ned Rig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-worm-rigs|Worm Rigs]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

