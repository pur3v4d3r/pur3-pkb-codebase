---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/hard-baits
- fishing/bass
- fishing/topwater
aliases:
- Popper
- popping topwater
- popping bait
- cupped-face topwater
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-hard-baits]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-hard-body-swimbaits]]'
- '[[tech-walking-dog]]'
- '[[tech-chugger]]'
technique_slug: popper
family: hard-baits
flagship: false
seasons:
- summer
- post-spawn
- spawn
clarities:
- clear
- stained
depth_min_ft: null
depth_max_ft: null
cover:
- docks
- laydowns
- wood
- submerged-grass
- points
forage:
- shad
- bluegill
target_species:
- largemouth bass
bait_classes:
- popper
model_categories:
- topwater
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 10
claim_count: 76
ai_claim_count: 4
source_count: 12
filter_season: summer
filter_clarity: clear
---
# Popper

> [!abstract] Overview
> A popper is a cupped-face topwater that splashes and 'bloops' when twitched, imitating a struggling baitfish. It is worked with twitch-twitch-pause cadences on short rods, best in 60-80F water and low light, around docks, laydowns, and submerged cover.
> Part of [[moc-technique-hard-baits|the Hard Baits family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Popper]
[**Family**:: Hard Baits]
[**Baits-in-vault**:: 10]
[**Cited-claims**:: 76]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-summer|summer]], [[moc-season-post-spawn|post-spawn]], [[moc-season-spawn|spawn]]
> - water: clear, stained
> - water temperature: 60 to 80 F
> - cover: docks, laydowns, wood, submerged-grass, points
> - forage: shad, bluegill

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ○ pre-spawn ● spawn ● post-spawn ● summer ○    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ Cover         docks, laydowns, wood, submerged-grass, points │
│ Forage        shad, bluegill                                 │
└──────────────────────────────────────────────────────────────┘
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Fish are suspended in mid-lake depths"| A0["Cast to humps or mid-lake areas where bass are positioned over structure."]
  Q -->|"Water is ultra-clear and sunny"| A1["Switch to translucent or chrome colors to reflect sunlight down in the water."]
  Q -->|"Bass are feeding on sunfish near grass"| A2["Use bluegill-patterned poppers around grass lines for explosive strikes."]
  Q -->|"Lure is near open holes in vegetation"| A3["Pause the lure near the holes as bass often strike when it stops moving."]
  Q -->|"Water is clear and fish are tuned into bugs"| A4["Reduce chug aggression to avoid scaring fish faster than attracting them."]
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

- A loop knot increases action and lets the popper move more freely. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Start with a feathered treble matching the popper color. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- A dressed rear treble adds lifelike pulsation. [fieldandstream.com](https://www.fieldandstream.com/gear/topwater-bass-fishing-tips)
- A popper features a scooped, concave mouth that grabs water when twitched, spitting it forward and out to the sides to create surface commotion. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-topwater-popper/)
- Swapping stock hooks for sharper, sturdier ones can increase the hookup ratio. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Adding a red treble hook near the gills can create the illusion of a bleeding baitfish to increase drawing power. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Sticky-sharp hooks are mandatory on topwater baits to handle quick-striking and lunging fish effectively. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5191/ten-commandments-topwatering)
- Split rings are mandatory on topwater baits to allow hook movement and reduce the chance of fish throwing the lure. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5191/ten-commandments-topwatering)
- Poppers feature a cupped face designed to create water displacement and noise when jerked. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/topwater-bait-overview-poppers-ploppers-and-walkers)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Additionally, tying on your popper with a loop knot can help increase its action and make it walk more freely. (tacklewarehouse.com)
> - Try starting with a feathered treble that complements the color of your popper. (tacklewarehouse.com)
> - Adding a dressed (feathered) treble to the rear position enhances the bait with lifelike pulsation. (fieldandstream.com)
> - A scooped, concave mouth grabs the water when we twitch, spitting it forward and out to the sides. This surface commotion fires up all manner of predatory gamefish. (outdoorlife.com)
> - The stock hooks on hardbaits are usually not the best, so it can be advantageous to swap them out for sharper, sturdier hooks to increase your hookup ratio. (tacklewarehouse.com)
> - Adding a red treble to the front hook near the gills, or both the front and back, can create the illusion of a bleeding baitfish and increase the drawing power (tacklewarehouse.com)
> - When dealing with quick-striking and lunging fish, sticky-sharp hooks are mandatory on all of your baits. (1source.basspro.com)
> - Split rings are mandatory on all topwater baits, as the freedom of movement they provide the hooks means less chance of a fish throwing your lure. (1source.basspro.com)
> - Poppers are a type of topwater bait that has a cupped face. They’re designed to be jerked on the retrieve, creating a pop of water as well as a lot of noise. (mysterytacklebox.com)

## Gear and specs

- Shorter rods 6'6" to 7'0" are best practice. (6'6"-7'0" ft) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Short rods give accuracy and tight-cover maneuverability. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Use floating line (braid or mono), not fluorocarbon. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Sinking line fouls the bait and hurts its action. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Braid for sensitivity with mono leader as shock absorber. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Popper 2-3.5 in, about 1/4-1/2 oz. (2-3.5 in; 1/4-1/2 oz in) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- A small, soft-plastic finesse style bait or grub works well as a trailing lure on the short leader attached to the popper. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-topwater-popper/)
- Standard-sized poppers typically weigh between 1/4 and 1/2 ounce. (1/4 to 1/2 oz) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- A medium to medium-heavy power rod with a moderate to fast taper provides the best hookup ratio with treble hooks. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Baitcasting reels in the 70 to 100 size range are recommended for their lightweight and compact nature. (70-100 size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- A gear ratio of 7.0:1 to 8.0:1 is preferred for casting reels to allow quick line pickup. (7.0:1 to 8.0:1 gear ratio) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- For finesse setups, a 2000 to 3000 size spinning reel or BFS reel is suitable for casting small poppers. (2000-3000 size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Use a 15- to 30-lb braid or 10- to 20-lb monofilament mainline for standard 1/4-oz to 1/2-oz poppers. (15-30 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Avoid sinking lines like fluorocarbon because they can foul the bait and reduce natural action. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Choose a popper between 2 and 3.5 inches in length and weighing around 1/4oz to 1/2oz for most fishing needs. (2-3.5 inches) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Poppers are one of several recommended styles of topwater baits to keep in an ample supply. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5191/ten-commandments-topwatering)
- A 6'10" to 7'3" medium-heavy rod is recommended for fishing topwater lures like poppers. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Monofilament line in the 12 to 15 pound test range is suggested for topwater walking baits and poppers. (12-15 lb) [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Eight- to ten-weight flyfishing outfits are suitable for throwing big poppers and turning big bass from cover. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Shorter rod lengths ranging from 6’6” to 7’0” are considered the best practice. (tacklewarehouse.com)
> - A shorter rod is preferred for better casting accuracy and increasing your ability to work the bait around tight cover. (tacklewarehouse.com)
> - Use a floating line, like braid or monofilament, and avoid using fluorocarbon or any other line that sinks. (tacklewarehouse.com)
> - Sinking lines can foul up your bait and reduce your ability to impart the natural action that attracts fish. (tacklewarehouse.com)
> - Braid increases sensitivity, and the monofilament leader absorbs shock when a monster bass takes hold of your bait. (tacklewarehouse.com)
> - Choose a popper between 2 to 3.5 inches in length and weighing around 1/4oz to 1/2oz. (tacklewarehouse.com)
> - A small, soft-plastic finesse style bait or grub works well. By keeping the leader short, you reduce the odds of it tangling on the popper’s belly hook (outdoorlife.com)
> - a casting rod is perfect for standard-sized poppers ranging from 1/4 to 1/2 oz. (tacklewarehouse.com)
> - A medium to medium-heavy power rod with a moderate to fast taper will give you the best hookup ratio with treble hooks (tacklewarehouse.com)
> - The lightweight, compact size of 70–100 baitcasting reels makes them comfortable to palm and perfect for casting and working poppers. (tacklewarehouse.com)
> - A casting reel with a 7.0:1 to 8.0:1 gear ratio is often preferred to help you pick up your line quickly. (tacklewarehouse.com)
> - For a finesse setup, a 2000- to 3000-size spinning reel or BFS reel allows you to cast small finesse poppers with distance and accuracy. (tacklewarehouse.com)
> - A 15- to 30-lb braid or 10- to 20-lb monofilament mainline will do the trick for a standard 1/4-oz to 1/2-oz popper (tacklewarehouse.com)
> - avoid using fluorocarbon or any other line that sinks. Sinking lines can foul up your bait and reduce your ability to impart the natural action (tacklewarehouse.com)
> - Choose a popper between 2 to 3.5 inches in length and weighing around 1/4oz to 1/2oz. A popper in this size range will be the best for most of your popper fishing needs. (tacklewarehouse.com)
> - Make sure you have an ample supply of different styles of topwater baits — including buzzbaits , poppers, chuggers, cigar-style, wake baits, toads and frogs . (1source.basspro.com)
> - Topwater/Moving Baits: 6'10"–7'3" medium-heavy rods; 6.3–7.3:1 baitcasters or 3000-size spinning reels. (fishusa.com)
> - Monofilament (12–15 lb) for topwater walking baits and poppers. (fishusa.com)
> - Eight- through 10-weight flyfishing outfits can handle throwing big poppers and deerhair bugs, and turning big bass from cover. (myfwc.com)

## Retrieve and presentation

- Basic cadence: twitch, twitch, pause. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Twitch with the rod tip pointed toward the water. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Each twitch makes a splash and 'blooping' sound. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Change cadence (slower/faster) to find what works that day. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Pause matters: fish can inspect the bait. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Vary cadence because fish moods change. [onthewater.com](https://onthewater.com/pro-tips-for-topwater-largemouth-bass-lures)
- Anglers often rely too heavily on a pop-and-pause cadence, making noise and then resting the lure. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-popper/)
- Casting parallel to a dock keeps the popper in the strike zone with each chug, allowing bass to eat it throughout the cast. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-popper/)
- Poppers can be worked by chugging slowly, moving quickly to create commotion, or letting them sit and wiggle to produce bites. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-popper/)
- Anglers often rely on a pop-and-pause cadence, making noise and then resting the lure, which is described as deadly but not the only effective method. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-topwater-popper/)
- Short, constant twitches with a semi-slack line can create a walking action with the popper. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- A common popper retrieve pattern involves casting, letting rings disperse, then repeating a pop-pop-pause sequence. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5191/ten-commandments-topwatering)
- Wait a few extra seconds until you feel weight on the line before setting the hook to ensure the bass has the lure securely in its mouth. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5191/ten-commandments-topwatering)
- Anglers should vary their retrieve cadence by experimenting with quick pops, pauses, and different speeds to trigger strikes. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/3-tips-better-popper-fishing)
- The recommended retrieve involves casting out and popping the bait back with rests in between, avoiding a super fast retrieve. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/topwater-bait-overview-poppers-ploppers-and-walkers)
- Ploppers are worked with a steady retrieve without pauses or rod jerks. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/topwater-bait-overview-poppers-ploppers-and-walkers)
- The popper is worked using a chugging retrieve action over pads and grass mats. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Anglers can work a popper with a basic “twitch, twitch, pause” that mimics the action of a dying or struggling baitfish. (tacklewarehouse.com)
> - Twitch the rod with the tip pointed toward the water to get the best action out of the bait. (tacklewarehouse.com)
> - Each twitch creates a splash of water and a unique “blooping” sound that draws fish in from great distances. (tacklewarehouse.com)
> - Try slowing down, speeding up, or changing the cadence to find out what works best for the fish on any given day. (tacklewarehouse.com)
> - When paused, fish are able to come close and inspect the bait (tacklewarehouse.com)
> - Always vary the cadence because fish moods change. (onthewater.com)
> - anglers lean too heavily into a pop-and-pause cadence; make a little noise, give it a little rest. (outdoorlife.com)
> - By casting parallel to a dock or sea wall, each chug of your popper will keep it in the strike zone, giving any bass in the area a chance to eat it throughout the entirety of your cast. (outdoorlife.com)
> - You can chug it slowly, speedily move it to create commotion, or simply letting it sit and wiggle will still produce bites. (outdoorlife.com)
> - anglers lean too heavily into a pop-and-pause cadence; make a little noise, give it a little rest. It’s deadly, no doubt, but there are other ways to cash in (outdoorlife.com)
> - Short, constant twitches with a semi-slack line can even create a walking action with a popper, as most poppers today are designed long enough and shaped appropriately (tacklewarehouse.com)
> - cast popper out, let surface rings disperse, pop-pop, pause, pop-pop, pause, pop-pop, pause, repeat (1source.basspro.com)
> - getting into the habit of waiting those few extra seconds until you feel weight on the end of your line before hitting the fish, will result in a dramatic increase in landed fish. (1source.basspro.com)
> - Start out with a quick “pop-pop-pause”, and then insert longer pauses, harder or softer pops, and even extremely slow or fast retrieves (mysterytacklebox.com)
> - When fishing these baits, you don’t want to do a super fast retrieve. Simply cast it out, and pop the bait back towards you with rests in between. (mysterytacklebox.com)
> - With ploppers, your plan should be to cast them out, do a steady retrieve back to you, and repeat. You don’t have to mix in pauses or jerk your rod at all (mysterytacklebox.com)
> - Walk-the-dog with a spook, chug with a popper, or work a hollow-body frog over pads and grass mats. (fishusa.com)

## Common mistakes

- Popping a bit then stopping is a common mistake; the hooks hang just below the surface when still (Outdoor Life). [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-topwater-popper.md)
- Too aggressive a chug can scare fish in clear water. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-topwater-popper.md)
- Anglers should be careful near docks because bass may return to shade quickly and dock poles are not forgiving. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-popper/)
- Overusing the same topwater bait regardless of conditions is a disadvantage that should be avoided. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5191/ten-commandments-topwatering)
- Anglers should pause the lure near open holes in vegetation because bass often strike when the lure stops moving. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - The mistake anglers make is thinking a popper needs time to call fish in from a distance, so we pop a bit and stop. (outdoorlife.com)
> - When fish are tuned into bugs, too aggressive of a chug can scare them faster than attract them, especially in clear water. (outdoorlife.com)
> - Pay close attention when fishing near docks though, as bass will likely try to eat the popper and return to shade quickly, and dock poles aren’t typically very forgiving. (outdoorlife.com)
> - if you are consistently tossing the same bait day after day, regardless of conditions, then breaking the curse is in your best interest. (1source.basspro.com)
> - Pause near open holes in vegetation — bass often strike on the stop. (fishusa.com)

## Conditions: season, clarity, depth, temperature

- 60-80F water is generally best. (60-80 F) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Low light: early morning or evening. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Poppers suit targeted presentations: dock edges, submerged structure. [fieldandstream.com](https://www.fieldandstream.com/gear/topwater-bass-fishing-tips)
- Docks and sea walls are good places to start. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-topwater-popper.md)
- Poppers are recommended as a must-have topwater lure for serious anglers during spring and summer. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-popper/)
- Poppers are effective for catching bass near cover such as docks and sea walls where fish ambush prey. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-topwater-popper/)
- Poppers are effective for targeting bass from post-spawn through the end of fall. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Solid white, black, or dark colors are best for low-light or dirty-water situations to create a noticeable silhouette. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Translucent or chrome colors are recommended for ultra-clear water and sunny days to reflect sunlight. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Water temperatures between 60 and 80 degrees are generally best for fishing a popper as bass are more active. (60-80 degrees) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Low light conditions such as early morning, late evening, overcast skies, or shaded areas are optimal for fishing a popper. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html)
- Hot weather periods and slop are conditions that encourage surface bites. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5191/ten-commandments-topwatering)
- Bass can be caught on the surface when suspended in mid-lake depths or positioned over humps. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5191/ten-commandments-topwatering)
- Fish have been observed striking surface baits from depths of more than 25 feet. (25 feet) [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5191/ten-commandments-topwatering)
- Poppers are effective for catching bass from the post-spawn period through the fall season. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/3-tips-better-popper-fishing)
- Poppers work well around specific cover types such as shade lines, docks, laydowns, and stumps. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/3-tips-better-popper-fishing)
- Poppers are most effective when fishing in shallow cover such as docks, rocks, laydowns, or grass clumps. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/topwater-bait-overview-poppers-ploppers-and-walkers)
- Topwater baits are best used from late spring until fall when water temperatures are 55 degrees Fahrenheit or above. (55 degrees Fahrenheit) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/topwater-bait-overview-poppers-ploppers-and-walkers)
- These lures work well during early morning, evening, or any time the water is especially calm. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/topwater-bait-overview-poppers-ploppers-and-walkers)
- Poppers are ideal for fishing in shallow water or areas where bass are suspended towards the surface. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/topwater-bait-overview-poppers-ploppers-and-walkers)
- Ploppers are effective when fished along points or near submerged cover. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/topwater-bait-overview-poppers-ploppers-and-walkers)
- This technique is most effective during early mornings, late evenings, and on overcast days. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Topwater poppers are effective around grass lines when bass are actively feeding on sunfish or bluegill. [bassonline.com](https://bassonline.com/st-johns-river-fishing-tips/)
- Best surface lure fishing requires warm water temperatures of 70 degrees and up. (70 degrees) [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Target shallow depths less than five feet and focus on ambush points like stumps, rocks, or grassy points. (5 feet) [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Generally water temperatures between 60 and 80 degrees is the best for fishing a popper. (tacklewarehouse.com)
> - Low light conditions are the best time to fish a popper, early morning or later in the day when the sun is going down. (tacklewarehouse.com)
> - Poppers are best for targeted presentations like mayfly hatches, dock edges, and submerged structure. (fieldandstream.com)
> - Areas like docks or sea walls can be a great place to start. (outdoorlife.com)
> - A popper is a must-have topwater lure for any serious angler looking to get in on the topwater action this spring and summer. (outdoorlife.com)
> - Areas like docks or sea walls can be a great place to start. This largemouth fell victim to a popper along the edge of a floating dock. (outdoorlife.com)
> - Cast over areas of submerged grass, vegetation, trees, and structure to efficiently target bass post-spawn through the end of fall. (tacklewarehouse.com)
> - In low-light or dirty-water situations, a solid white, black, or dark color will make a more noticeable silhouette for fish to see at the top of the water column. (tacklewarehouse.com)
> - For ultra-clear water and sunny days, a translucent color may be the best option, or maybe even a chrome variation that reflects sunlight down in the water (tacklewarehouse.com)
> - Generally water temperatures between 60 and 80 degrees is the best for fishing a popper. Bass tend to be more active and willing to bite topwater baits in this temperature range. (tacklewarehouse.com)
> - Low light conditions are the best time to fish a popper, early morning or later in the day when the sun is going down. Also overcast conditions or in shaded areas will help bass key-in and bite a surface bait like a popper. (tacklewarehouse.com)
> - Hot weather periods and slop are also conducive to surface bites. (1source.basspro.com)
> - Suspended fish, found amongst the mid-lake depths, or those positioned over humps can provide tremendous topwater action (1source.basspro.com)
> - I have had fish torpedo upwards from 25-plus feet of water to blast a Spook or prop bait (1source.basspro.com)
> - Poppers are one of the few lures that’s effective post-spawn through the fall, and catches both size and numbers of bass. (mysterytacklebox.com)
> - use it any time you come across a likely looking spot – like a shade line, dock, laydown, or stump. (mysterytacklebox.com)
> - You’ll want to use poppers when fishing in shallow cover. Think about places like docks, rocks, laydowns, or grass clumps. (mysterytacklebox.com)
> - Typically, these lures are best used from late spring until fall , as the water temperatures this time of year are in the sweet spot of 55 degrees Fahrenheit or above. (mysterytacklebox.com)
> - Topwater baits can be especially effective during early morning, evening, or any other time of day when the water is especially calm. (mysterytacklebox.com)
> - They’re an ideal choice to use when you’re fishing in areas of shallow water or in areas where you think bass are suspended towards the surface. (mysterytacklebox.com)
> - Anywhere along points or submerged cover can be a great place to throw a plopper out. (mysterytacklebox.com)
> - When: Early mornings, late evenings, and overcast days. (fishusa.com)
> - Bass feeding on sunfish or bluegill? Use bluegill-patterned swimbaits or topwater poppers around grass lines for explosive strikes. (bassonline.com)
> - You need warm water, 70 degrees and up for your best surface-lure fishing. (myfwc.com)
> - Target shallow depths less than five feet and focus on ambush points—a stump, rock or any type of a grassy point. (myfwc.com)

## Florida notes

- Largemouth bass are plentiful in Florida, inhabiting lakes, ponds, rivers, creeks, springs, and mud puddles. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Largemouth are plentiful in Florida, inhabiting just about every lake, pond, river, creek, spring, and mud puddle across the state. (myfwc.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The popper’s cupped face is the engine of the presentation. When you twitch the rod tip toward the water, that concave scoop grabs a pocket of liquid and spits it forward and out to the sides. This displacement creates a visible splash and a distinct blooping sound that mimics a struggling baitfish. Bass react to this commotion because it signals an easy meal in their feeding zone. The visual silhouette of the lure, combined with the auditory cue, triggers a predatory response that overrides caution. In low light or stained water, the contrast of the bait against the surface is critical. Solid white, black, or dark colors create a noticeable outline that bass can track easily. Conversely, translucent or chrome finishes reflect sunlight in ultra-clear conditions, making the lure stand out without appearing unnatural. The behavior it triggers is often an ambush strike. Bass position themselves near cover like docks or laydowns, waiting for prey to make a mistake. Your twitching motion simulates that mistake, drawing them out of the shade to investigate and eventually attack. The pause after the twitch is equally important. It allows the fish to inspect the bait, committing to the strike rather than just reacting to noise. This combination of sound, sight, and timing makes the popper a highly effective tool for targeting suspended or cover-hugging bass.
>
> The feeding behavior is driven by the illusion of a wounded prey item. The splashing action suggests a fish that is trying to escape but is failing. This triggers the bass’s instinct to strike quickly before the prey recovers. The presence of a trailing treble hook adds to this illusion. A dressed rear treble creates a lifelike pulsation that mimics the tail of a struggling baitfish. Even a red hook near the gills can enhance this effect by creating the appearance of a bleeding wound. These subtle details increase the drawing power of the lure. Bass are visual predators, and the more realistic the presentation, the more likely they are to commit. The popper does not just make noise; it tells a story of vulnerability. This story is most compelling when the water temperature is between 60 and 80 degrees, as bass are more active and willing to feed on the surface. Low light conditions, such as early morning or evening, further enhance the effectiveness of the lure. The reduced visibility makes the silhouette and sound of the popper stand out, giving the bass a clear target to strike. This synergy of mechanics and behavior makes the popper a reliable choice for serious anglers.
>
> The location of the strike is often dictated by the cover you target. Docks, laydowns, and submerged grass provide the ambush points where bass wait for prey. Casting parallel to a dock keeps the popper in the strike zone with each chug. This allows the bass to eat the lure throughout the cast, increasing your chances of a hookup. The bass may return to the shade quickly after a strike, so accuracy is key. The popper’s action is designed to stay near the surface, where the bass are feeding. This shallow presentation is ideal for targeting fish that are suspended towards the surface or positioned over humps. The lure’s ability to create commotion in these shallow areas makes it a powerful tool for triggering strikes. The bass’s reaction is often immediate and violent, driven by the combination of sound and sight. This is why the popper is a must-have lure for serious anglers during spring and summer. The technique is most effective when the water is warm and the light is low, creating the perfect conditions for a surface strike. The bass’s feeding behavior is predictable in these conditions, making the popper a reliable choice for consistent results.
>
> ### Building the setup
>
> Rigging a popper starts with the hooks. A feathered treble matching the popper color is a good starting point. The rear treble should be dressed to add lifelike pulsation. This dressing mimics the tail of a struggling baitfish, enhancing the lure’s action. Swapping stock hooks for sharper, sturdier ones can increase the hookup ratio. Sticky-sharp hooks are mandatory on topwater baits to handle quick-striking and lunging fish effectively. Split rings are also essential. They allow hook movement and reduce the chance of fish throwing the lure. A loop knot is recommended for attaching the line. This knot increases action and lets the popper move more freely. The knot’s flexibility ensures that the lure’s cupped face can grab water efficiently during each twitch. This free movement is critical for creating the splash and blooping sound that attract bass. The rigging process is straightforward but requires attention to detail. Each component, from the hooks to the knot, plays a role in the lure’s performance. The goal is to create a setup that runs true and presents the bait naturally.
>
> The choice of trailing lure can also enhance the setup. A small, soft-plastic finesse style bait or grub works well as a trailing lure on the short leader attached to the popper. This addition can trigger strikes from bass that are hesitant to attack the popper alone. The trailing lure adds another layer of realism to the presentation. It mimics the movement of a baitfish’s tail, creating a more convincing imitation. The leader should be short enough to keep the trailing lure close to the popper. This proximity ensures that the bass strikes the popper and not just the trailing bait. The setup should be checked to ensure it runs true. Cast the lure and observe its action. If it wobbles or drifts off line, adjust the hooks or the knot. A true-running popper is essential for accurate casting and consistent action. The lure should move in a straight line, creating a predictable pattern of splashes and pauses. This predictability is what bass expect from a struggling prey item. The setup should be simple and reliable, allowing you to focus on the retrieve and the fish’s reaction.
>
> The weight of the popper is another factor to consider. Standard-sized poppers typically weigh between 1/4 and 1/2 ounce. This weight range is suitable for most fishing needs. The popper should be between 2 and 3.5 inches in length. This size is large enough to create a noticeable splash but small enough to cast accurately. The weight and size of the lure affect its casting distance and action. A heavier popper will cast farther but may move less freely. A lighter popper will cast shorter but may have more action. Choose a popper that balances these factors for your specific conditions. The lure’s weight should be matched to your rod and reel setup. A medium to medium-heavy power rod with a moderate to fast taper provides the best hookup ratio with treble hooks. This combination allows you to control the lure and set hooks firmly. The setup should feel balanced and responsive, allowing you to make precise twitches and pauses. The goal is to create a presentation that is both effective and enjoyable. The rigging process is a critical step in preparing for a successful day of fishing. Take the time to ensure that every component is in place and functioning correctly. This attention to detail will pay off in the form of more strikes and hookups.
>
> ### Choosing the gear
>
> Selecting the right rod is the first step in mastering the popper, as the length directly dictates your ability to maneuver around tight cover. A shorter rod, typically between 6'6" and 7'0", provides the accuracy needed to place the lure precisely along a dock edge or laydown without snagging. This compact length also allows for tight-cover maneuverability, letting you keep the line under control when a bass lunges from the shade. While some guides suggest a 6'10" to 7'3" medium-heavy rod for turning big fish, the shorter option remains best practice for the delicate twitching required to trigger strikes. The power and action of the rod matter just as much as the length. A medium to medium-heavy power rod with a moderate to fast taper offers the best hookup ratio when using treble hooks. This specific combination gives you enough stiffness to set the hook firmly in a bass's mouth, yet retains the flexibility to absorb the initial shock of a strike without breaking the line or tearing the lure from the fish's jaws.
>
> The choice of reel and line further refines the presentation, influencing both the feel of the retrieve and the natural movement of the bait. For baitcasting setups, reels in the 70 to 100 size range are recommended for their lightweight and compact nature, which reduces hand fatigue during long sessions. A gear ratio of 7.0:1 to 8.0:1 is preferred for these reels, allowing for quick line pickup that complements the twitch-twitch-pause cadence. If you prefer a spinning setup for finesse applications, a 2000 to 3000 size spinning reel or a BFS reel is suitable for casting small poppers. Line selection is critical because sinking lines like fluorocarbon can foul the bait and reduce its natural action. Instead, use floating line, such as braid or monofilament, to ensure the popper stays on the surface. Braid offers superior sensitivity, while a monofilament leader acts as a shock absorber, creating a balanced system that protects your hooks and enhances your ability to feel subtle strikes.
>
> The weight and size of the popper itself must align with your gear choices to ensure proper casting performance and action. Standard-sized poppers typically weigh between 1/4 and 1/2 ounce and measure between 2 and 3.5 inches in length. This size range is ideal for most fishing needs, providing enough mass to cast accurately yet remaining light enough to be worked with subtle twitches. When pairing this bait with your line, a 15- to 30-lb braid or 10- to 20-lb monofilament mainline is appropriate for standard 1/4-oz to 1/2-oz poppers. For those using monofilament exclusively, a 12 to 15 pound test range is suggested for topwater walking baits and poppers, providing the necessary stretch to absorb sudden strikes without breaking. Avoiding sinking lines is essential, as they can drag the bait down, ruining the surface commotion that attracts bass. By matching a floating line to a properly weighted popper and a rod with the right power, you create a system where every twitch translates into a clear, inviting presentation for the fish.
>
> ### Working the bait
>
> The core of this technique relies on a rhythmic interaction between your rod tip and the water surface. You should begin by casting parallel to the structure, ensuring the bait stays within the strike zone as it moves. The fundamental motion involves twitching the rod tip toward the water, which causes the cupped face of the lure to grab and spit water forward. This action creates a distinct splash and a blooping sound that mimics a struggling baitfish. While many anglers settle into a simple pop-and-pause routine, varying the cadence is essential because fish moods shift throughout the day. Try alternating between quick, constant twitches that create a walking action and slower, deliberate chugs that generate more commotion. The pause is just as critical as the movement, as it allows the bass to inspect the bait before committing to a strike. If you find that the standard rhythm is not producing results, experiment with different speeds to trigger a reaction from suspended fish.
>
> Depth control with a topwater lure is less about vertical placement and more about maintaining the bait in the surface layer where the bass are feeding. You must avoid sinking lines like fluorocarbon, as they can foul the bait and dampen its natural action. Instead, use floating braid or monofilament to ensure the popper stays buoyant and responsive to your twitches. When working near docks or laydowns, be mindful of the tight cover; a shorter rod provides the accuracy needed to maneuver around poles and branches without snagging. The bait should hover just above the surface, creating a silhouette that is visible even in low light. By keeping the line tight and the bait floating, you ensure that every twitch translates into visible surface commotion, which is the primary attractant for ambush predators.
>
> Reading a bite on a popper requires a different tactile sense than you might use with subsurface lures. You are not looking for a heavy weight or a sharp tug, but rather a change in the vibration or a sudden stop in the surface action. Often, the strike is subtle, with the lure simply going quiet or drifting slightly off course. When you suspect a fish has taken the bait, resist the urge to strike immediately. Wait a few extra seconds until you feel a solid weight on the line, ensuring the bass has the treble hooks securely in its mouth. This patience is crucial because topwater strikes are often explosive but can be followed by a brief hesitation as the fish orients itself. A quick, reactive strike can lead to missed opportunities or damaged hooks, so allowing the fish to settle the lure is a more reliable method.
>
> Setting the hook with a popper demands a firm but controlled motion to drive the sharp, sturdier hooks into the hard mouth of a largemouth bass. Because you are using treble hooks, a medium to medium-heavy power rod with a moderate to fast taper provides the necessary leverage for a solid set. The split rings on the lure allow the hooks to move freely, reducing the chance of the fish throwing the bait during the initial struggle. After the hook is set, maintain steady pressure to keep the fish at the surface, where the visibility of the splash and the fight can be fully appreciated. If the fish begins to dive, keep the rod tip high to maintain tension and prevent the hooks from pulling out. This technique is most effective in warm water, where bass are actively feeding near cover, and requires a consistent, confident presentation to capitalize on their aggressive nature.
>
> ### Reading conditions
>
> Success with a popper hinges on matching the presentation to the environment, particularly regarding temperature and light. Water temperatures between 60 and 80 degrees Fahrenheit generally yield the best results, as bass become more active and aggressive during these periods. This window often aligns with the post-spawn phase through the end of fall, making late spring and summer prime times for surface fishing. Low light conditions, such as early morning, late evening, or overcast skies, are optimal because they encourage bass to feed near the surface. In clear water, you must be careful not to be too aggressive with your chugging, as excessive noise can spook fish. For these conditions, translucent or chrome colors work best to reflect sunlight. Conversely, in stained or dirty water, solid white, black, or dark colors create a noticeable silhouette that draws attention. Hot weather and calm conditions further encourage surface bites, so adjust your retrieve speed to match the activity level you observe.
>
> ### Cover and structure
>
> Poppers excel when targeted at specific ambush points where bass hold near the surface. Docks, laydowns, submerged wood, and grass clumps are ideal structures because they provide the shade and security bass need while they wait for prey. Casting parallel to a dock keeps the popper in the strike zone with each chug, allowing bass to eat the lure throughout the cast. When fishing near vegetation, pause the lure in open holes, as bass often strike when the bait stops moving. However, you must be cautious around dock poles, which are not forgiving, and be aware that bass may return to the shade quickly after a strike. Points and submerged grass lines are also effective, especially when bass are feeding on sunfish or bluegill. Avoid overusing the same bait regardless of conditions, as this is a common disadvantage. Instead, focus on shallow depths, typically less than five feet, and target areas where bass are suspended towards the surface. If the water is too deep or the cover too dense for a topwater presentation, it may be better to switch tactics.
>
> ### Mistakes and fixes
>
> One of the most frequent errors involves stopping the lure too abruptly after a few pops. When the popper sits motionless, the hooks often hang just below the surface, which can spook fish that were about to strike. This static presentation kills the commotion that drew them in the first place. To fix this, maintain a subtle vibration or a slow, steady drift during the pause rather than letting the bait freeze completely. The goal is to keep the water disturbed enough to hold the fish's attention while giving them time to commit to the strike. If you notice the lure losing its action, adjust your rod tip angle to ensure the next twitch generates a proper splash and blooping sound. This keeps the bait alive and imitating a struggling baitfish effectively.
>
> Another critical mistake is using sinking line, such as fluorocarbon, which fouls the bait and dampens its natural movement. The weight of the line pulls the popper down, reducing the surface displacement that triggers strikes. Switching to floating braid or monofilament resolves this issue immediately, allowing the lure to float high and respond sharply to your inputs. This change ensures that every twitch translates into visible surface commotion, which is essential for enticing bass from cover. If you are fishing in clear water, be cautious with aggressive chugging, as excessive noise can scare fish away. Instead, use shorter, softer twitches to create a more subtle disturbance that matches the forage species like shad or bluegill.
>
> Finally, many anglers fail to account for the danger of dock poles when casting parallel to structure. Bass often return to the shade quickly, and the non-forgiving nature of poles can lead to lost lures or damaged gear. To mitigate this, cast at a slight angle away from the structure or use a shorter rod for better control in tight spaces. A medium to medium-heavy power rod with a moderate to fast taper provides the necessary stiffness to set hooks firmly while maintaining the accuracy needed for tight-cover maneuverability. By combining the right line type with a controlled casting angle, you reduce the risk of tangles and increase your chances of landing the fish that strikes near the cover.
>
> ### Adjusting when it is not working
>
> When strikes cease, the first adjustment to consider is the speed and cadence of your retrieve. Fish moods change rapidly, and a pattern that worked an hour ago may now be too fast or too slow. Experiment with quick pops followed by longer pauses, or try a steady, constant twitching motion with a semi-slack line to create a walking action. This variation in rhythm can trigger strikes from fish that have become wary of a predictable pattern. If changing the speed does not yield results, move on to adjusting the color of your popper. In low light or dirty water, solid white, black, or dark colors create a noticeable silhouette that stands out against the background. In ultra-clear water and sunny conditions, translucent or chrome colors reflect sunlight and mimic the natural forage more closely.
>
> If color changes fail to produce bites, consider swapping the size and weight of your lure. Standard poppers typically weigh between 1/4 and 1/2 ounce and measure 2 to 3.5 inches in length. For finesse situations, a smaller, lighter popper may be more effective, allowing for a more subtle presentation. Conversely, a slightly heavier lure can help you reach deeper cover or maintain a consistent depth in windy conditions. Pairing a smaller popper with a soft-plastic finesse bait on the trailing leader can also add lifelike pulsation and attract more attention. This combination works well when bass are being selective and require a more realistic imitation of a struggling baitfish.
>
> The final step in this decision sequence is to change your location. Move from one type of cover to another, such as shifting from a dock to a laydown or a submerged grass mat. Bass often hold in specific ambush points, and if they are not striking in one area, they may be active elsewhere. Focus on shallow depths less than five feet, targeting points, stumps, or grassy edges where bass can ambush prey. By systematically adjusting your retrieve, color, size, and location, you increase the likelihood of finding the combination that triggers a strike, even when conditions are challenging.
>
> ### Adapting it to stained, grassy and tannic waters
>
> In stained or tannic waters, visibility is reduced, which changes how bass perceive and react to a popper. The tea-colored water absorbs light, making it harder for fish to see detailed patterns, but it also allows them to rely more on sound and vibration. This is where the cupped face of a popper becomes particularly effective. When twitched, the concave mouth grabs water and spits it forward and out to the sides, creating a distinct splash and blooping sound that travels through the water column. This acoustic signature can attract bass from a greater distance than a silent lure, making it an ideal choice for low-visibility conditions. The noise mimics the commotion of a struggling baitfish, which triggers a predatory response even when the fish cannot clearly see the lure.
>
> Grassy edges and submerged wood provide excellent ambush points for bass in these waters. The grass offers cover and forage, attracting shad and bluegill that bass feed on. By working a popper along the edge of the grass or near laydowns, you place the bait directly in the strike zone. The combination of the lure's surface commotion and the proximity to cover increases the likelihood of a strike. In these environments, a darker color like black or solid white can be beneficial, as it creates a strong silhouette against the lighter background of the stained water. This contrast helps the bass identify the lure as a potential meal, even in murky conditions.
>
> When fishing in tannic waters, it is also important to consider the clarity of the water and the behavior of the forage. If the water is particularly dirty, a brighter color may be necessary to stand out, but in most cases, a dark or solid color works well. The key is to match the forage and the conditions. By using a popper with a sharp, sticky-sharp hook and a split ring, you ensure that you can handle the quick-striking and lunging fish that are common in these environments. The combination of the right lure, the right color, and the right location can turn a challenging day into a productive one, even in stained and grassy waters.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Selecting a treble with shorter shanks keeps the hooks closer to the body, reducing the chance of tangling. *(judge: plausible)*
> **Gear**
> - A medium-light spinning reel with a smooth drag system allows for precise control during the twitching motion. *(judge: plausible)*
> - Using 8 to 15 pound test monofilament provides the necessary stretch to absorb sudden strikes without breaking. *(judge: plausible)*
> - A 6'9" rod with a fast action offers the stiffness needed to set hooks firmly in a bass's mouth. *(judge: plausible)*

## Baits for this technique in my vault

- [[heddon-chug-n-spook|Heddon Chug'N Spook]] x2 (Topwater Baits)
- [[heddon-zara-puppy|Heddon Zara Puppy 3]] x2 (Topwater Baits)
- [[heddon-zara-spook|Heddon Zara Spook 4.5]] x23 (Topwater Baits)
- [[megabass-dog-x-diamante|Megabass Dog-X Diamante 4-3/4]] x1 (Topwater Baits)
- [[megabass-pop-x|Megabass Pop-X 2.5]] x3 (Topwater Baits)
- [[mirr-o-lure-top-dog|MirrOlure Top Dog]] x2 (Topwater Baits)
- [[rebel-pop-r|Rebel Pop-R (P60) 2.5]] x9 (Topwater Baits)
- [[river2sea-whopper-plopper-110|River2Sea Whopper Plopper 110]] x7 (Topwater Baits)
- [[river2sea-whopper-plopper-75|River2Sea Whopper Plopper 75]] x3 (Topwater Baits)
- [[river2sea-whopper-plopper-90|River2Sea Whopper Plopper 90]] x9 (Topwater Baits)

## Waters with matching cited cover

- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: docks, laydowns, submerged-grass, wood)
- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: docks, laydowns, submerged-grass, wood)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: docks, laydowns, submerged-grass, wood)
- [[loc-rodman-reservoir|Rodman Reservoir and the Ocklawaha River]] (cited cover: laydowns, submerged-grass, wood)
- [[loc-ronnie-van-zant-memorial-park-pond|Ronnie Van Zant Memorial Park pond]] (cited cover: docks, laydowns, wood)
- [[loc-doctors-lake|Doctors Lake]] (cited cover: docks, submerged-grass)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: docks, submerged-grass)
- [[loc-lake-george|Lake George]] (cited cover: docks, submerged-grass)

## Field protocols (AI-generated)

- [[proto-popper|Popper protocols]]

## Related techniques

- [[tech-hard-body-swimbaits|Hard-Body Swimbaits]]
- [[tech-walking-dog|Walking the Dog]]
- [[tech-chugger|Chugger]]
- [[tech-prop-bait|Prop Bait / Wopper Plopper]]
- [[tech-popping-frog|Popping Frog]]
- [[tech-buzzing-topwater|Buzzing Topwater (Pop-R Style)]]
- [[tech-buzzbait|Buzzbait]]

> [!attention]- Not found / dropped
> - north florida specifics
> - depth range
> - bassmaster/mlf popper tips (403)

> [!methodology-and-sources]- Sources
> - Tackle Warehouse popper gear guide: https://www.tacklewarehouse.com/bass-fishing/gear-guides/popper-patterns-techniques-for-bass-fishing.html (quality: high)
> - Field & Stream topwater tips: https://www.fieldandstream.com/gear/topwater-bass-fishing-tips (quality: medium)
> - Outdoor Life: how to fish a topwater popper: https://www.outdoorlife.com/fishing/how-to-fish-topwater-popper.md (quality: medium)
> - OnTheWater: pro tips for topwater: https://onthewater.com/pro-tips-for-topwater-largemouth-bass-lures (quality: medium)
> - www.outdoorlife.com: https://www.outdoorlife.com/fishing/how-to-fish-a-popper/ (quality: medium)
> - www.outdoorlife.com: https://www.outdoorlife.com/fishing/how-to-fish-topwater-popper/ (quality: medium)
> - 1source.basspro.com: https://1source.basspro.com/news-tips/bass/5191/ten-commandments-topwatering (quality: medium)
> - mysterytacklebox.com: https://mysterytacklebox.com/blogs/fish-tales/3-tips-better-popper-fishing (quality: medium)
> - mysterytacklebox.com: https://mysterytacklebox.com/blogs/dibble/topwater-bait-overview-poppers-ploppers-and-walkers (quality: medium)
> - www.fishusa.com: https://www.fishusa.com/learn/florida-bass-fishing/ (quality: medium)
> - bassonline.com: https://bassonline.com/st-johns-river-fishing-tips/ (quality: medium)
> - myfwc.com: https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/ (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-hard-body-swimbaits|Hard-Body Swimbaits]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-walking-dog|Walking the Dog]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-hard-baits|Hard Baits]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

