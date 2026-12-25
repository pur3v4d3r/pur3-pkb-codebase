---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/creature-craw-small-baits
- fishing/bass
- fishing/soft-plastic
aliases:
- Tube Baits
- tube bait
- tube jig
- Gitzit
- internal tube jig
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-creature-craw-small-baits]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-grubs]]'
- '[[tech-texas-rig]]'
- '[[tech-weightless-texas-rig]]'
technique_slug: tubes
family: creature-craw-small-baits
flagship: false
seasons:
- pre-spawn
- spawn
- post-spawn
- summer
- fall
- winter
clarities:
- clear
- stained
- muddy
depth_min_ft: 1
depth_max_ft: 30
cover:
- shallow-grass
- submerged-grass
- grass-edges
- docks
- stumps
- wood
- laydowns
- points
- rock
- open-water
forage:
- crawfish
- shad
- bluegill
target_species:
- largemouth bass
bait_classes:
- tube
model_categories:
- soft-plastic
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 81
ai_claim_count: 15
source_count: 9
filter_season: pre-spawn
filter_clarity: clear
---
# Tube Baits

> [!abstract] Overview
> Tube baits are hollow, tentacle-tailed soft plastics fished most commonly on an internal jig head (spiral fall, open water or around cover), Texas-rigged for heavy cover, weightless, or with the 'stupid' 60-degree head to make an exposed-hook rig weedless. They imitate both baitfish and crawfish and fall slowly with strikes mostly on the fall.
> Part of [[moc-technique-creature-craw-small-baits|the Creature, Craw and Small Baits family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Tube Baits]
[**Family**:: Creature, Craw and Small Baits]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 81]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-spawn|spawn]], [[moc-season-post-spawn|post-spawn]], [[moc-season-summer|summer]], [[moc-season-fall|fall]], [[moc-season-winter|winter]]
> - water: clear, stained, muddy
> - depth: 1 to 30 ft
> - cover: shallow-grass, submerged-grass, grass-edges, docks, stumps, wood, laydowns, points, rock, open-water
> - forage: crawfish, shad, bluegill

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ● spawn ● post-spawn ● summer ●    │
│               fall ● winter                                  │
│ Water         ○ tannic ● stained ● muddy ● clear             │
│ Cover         shallow-grass, submerged-grass, grass-edges,   │
│               docks, stumps, wood, laydowns, points, rock,   │
│               open-water                                     │
│ Forage        crawfish, shad, bluegill                       │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ·███████████████████
            1 to 30 ft (scale stops at 20)
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Fish have seen many senkos or flukes"| A0["Twitch a weightless tube to walk it like a walking bait."]
  Q -->|"Fish are lethargic in colder waters"| A1["Drag the tube slowly along the bottom rather than moving it quickly."]
  Q -->|"Water is clear and shallow"| A2["Skip the tube to cause minimal splash and cast from a distance."]
  Q -->|"Rig is continually getting snagged"| A3["Move down to a lighter weight or use a tube jig with a weed guard."]
  Q -->|"You are not feeling bottom on the tube"| A4["Increase the weight of the tube jig."]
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

- Stupid-style tube rigging pairs a 3- to 4.5-inch tube with a weighted EWG tube jig head with a 60-degree line tie, with the hook texposed so it is weedless. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-stupid-style-tube.html)
- Stupid tube method: thread the jig head into the tube, rotate it 180 degrees, push the line tie through the plastic, then bury the hook point in the top wall. (180 degrees) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-stupid-style-tube.html)
- A standard tube rig uses a small internal jighead inserted through the tube's head so the hook rides inside the body. [fieldandstream.com](https://www.fieldandstream.com/fishing/four-must-know-soft-bait-rigs)
- On an internal tube jig, wet the head, slide it up until the eyelet reaches the top of the tube, push the line tie through, then push the hook point out the bottom so the tube lies straight. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-ways-rig-tube-baits)
- Iaconelli says a conventional tube snags easily and only spirals on the fall; the stupid tube rig is totally weedless and glides toward the bottom. [majorleaguefishing.com](https://majorleaguefishing.com/?p=59794)
- Cons of the plain internal-jig tube rig: it snags easily on weeds and rocks and is difficult to rig weedless. [tacklevillage.com](https://tacklevillage.com/how-to-rig-a-tube/)
- The jig head is slid into the tube's cavity, and the line tie is poked through the shell to attach the line. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7229/tube-bait-basics-smallies)
- Insert a small piece of sponge into the tube cavity to hold scent and release a trail slowly. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7229/tube-bait-basics-smallies)
- To rig a tube on an internal jig head, slide the wetted head up the tube until the eyelet reaches the top, then push the hook point through the bottom so it is exposed. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-ways-rig-tube-baits)
- A correctly rigged tube jig should appear completely straight, with the hook eye exiting the top and the hook point protruding from the bottom of the tube. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-ways-rig-tube-baits)
- The tube features a hollow center that allows for simple hook insertion, and a weight is attached to jig the bait through the water. [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- To rig a classic tube jig, push the weight to the top half and thread the eyelet through the front so the hook exits the bottom. [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- You can rig a tube using either a classic tube jig or an EWG hook that is sized correctly for the specific tube. [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- Anglers should moisten the jig head before inserting the hook to reduce friction and prevent tearing the soft plastic tube. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)
- The line tie is exposed by pressing fingers on both sides of the eye to push it through the tube body. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)
- The Stupid Tube rig is a hybrid technique that combines the action of an exposed-hook tube with the weedless ability of a Texas rig. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)
- The rig uses a special tube jig head that aligns the line-tie and hook point to allow for snag-free rigging. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - To get started, you simply need your favorite 3- to 4.5-inch Tube bait and a weighted EWG Tube Jig with a 60-degree line tie. (tacklewarehouse.com)
> - From here we will rotate the jig 180-degrees so the hook eye and hook point are both oriented toward the top of the tube. (tacklewarehouse.com)
> - The Tube Rig uses an internal jighead inserted through the tube's head so the hook rides concealed inside the body. (fieldandstream.com)
> - Start by wetting your jig head and sliding it up your tube until the eyelet reaches the very top of the tube. (mysterytacklebox.com)
> - The stupid tube rig glides gently toward the bottom as it falls. That gives it a completely different look. (majorleaguefishing.com)
> - Snags easily on weeds and rocks (tacklevillage.com)
> - This lead-molded or tungsten jig head is slid into the cavity of the body, at which point the line tie is poked through the shell in order to attach to your line. (1source.basspro.com)
> - Stuff a small piece of sponge into the tube cavity and fill with scent. The sponge will hold the liquid longer, slowly releasing a scent trail. (1source.basspro.com)
> - Start by wetting your jig head and sliding it up your tube until the eyelet reaches the very top of the tube. Then, push the linetie through the plastic, exposing the eyelet. Next, find your hook point and push it through the bottom of the tube so it’s exposed. (mysterytacklebox.com)
> - If rigged correctly, the tube will be completely straight. It will have a hook eye coming out of the top of the tube, followed by a hook point protruding from the bottom of the tube. (mysterytacklebox.com)
> - The hollow of the tube works for simple rigging of a hook. Overall, it’s a simple, but highly functional design. In combination with the tube, a weight is used to jig the tube through the water (outdoorempire.com)
> - To rig a classic tube jig, simply shove the weight up from the bottom of the tube to weigh the top half of the tube. Then push the eyelet through the front of the tube so that the hook sticks out the bottom with the eyelet at the top. (outdoorempire.com)
> - You can use a classic tube jig , or an EWG hook sized correctly for the tube that you are using. (outdoorempire.com)
> - To reduce friction and the risk of tearing your soft plastic, moisten the head of the Jig before proceeding. (tacklewarehouse.com)
> - Once you have located the eye, simply press your fingers on both sides of the eye in order to push it through the body and expose your jig’s line tie. (tacklewarehouse.com)
> - Stupid Tube Rigging is hybrid bass fishing technique that combines the action of an exposed-hook tube with the weedless ability of a Texas rig. (tacklewarehouse.com)
> - Uses a special tube jig head that aligns the line-tie and hook point for snag-free rigging. (tacklewarehouse.com)

## Gear and specs

- Tube size for stupid rig: 3 to 4.5 inches. (3-4.5 in) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-stupid-style-tube.html)
- For a 3.5-inch tube, one pro uses a 2/0 1/8-ounce insider-style jighead. [fieldandstream.com](https://www.fieldandstream.com/fishing/four-must-know-soft-bait-rigs)
- The jig head for a stupid tube needs a 60-degree line tie, not 90-degree, with an EWG hook or a round-bend long-shank hook. [majorleaguefishing.com](https://majorleaguefishing.com/?p=59794)
- Texas-rigged tubes: a 3/0 or 4/0 wide gap hook with 1/8 to 3/8 oz bullet weights. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-ways-rig-tube-baits)
- The top three recommended jig head weights for smallmouth fishing are 1/8, 1/4, and 3/8 ounces. (1/8, 1/4, 3/8 ounces) [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7229/tube-bait-basics-smallies)
- A 1/8 ounce weight is recommended for water depths between zero and ten feet. (1/8 ounce) [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7229/tube-bait-basics-smallies)
- Hooks should be wide-gapped and chemically sharpened to allow for increased penetration when setting the hook. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7229/tube-bait-basics-smallies)
- Use superlines for tube baits to improve sensitivity and hook sets. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7229/tube-bait-basics-smallies)
- Use tubes with tough plastic noses to hold hooks in place because skipping is an abusive presentation. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- Insert a worm weight between 1/16 and 1/4 ounce into the tube body and peg it with a toothpick. (1/16 to 1/4 ounce) [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- Use a spinning reel because its stationary spool lets line unravel without tangles from the irregular pull of a skipping bait. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- Use 12- to 17-pound-test fluorocarbon or 20- to 30-pound-test braid for strength and abrasion resistance. (12-17 / 20-30 pound-test) [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- A 5'4" G. Loomis spinning rod with a fast tip is recommended for skipping tubes due to its quick loading and unloading action. (5'4" length) [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- Tube jig heads typically feature a bulbous weight located at the top, positioned just below the hook eye to facilitate natural movement. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-ways-rig-tube-baits)
- Smaller tubes work better with a spinning reel because it provides more finesse and control over the jigging motion. [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- Heavier braided line allows casting smaller baits further and reeling in fish easily, but it is more visible in crystal clear waters. [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- A fluorocarbon leader is recommended at the end of the line to protect against abrasion caused by active jigging along the bottom. [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- Three and a half inch tubes are versatile for many bass, though longer or shorter tubes may be needed for massive bass or finesse fishing. (3.5 inches) [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- A tube hook with a 60-degree line tie is ideal for Stupid Tube Rigs. (60 degrees) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - To get started, you simply need your favorite 3- to 4.5-inch Tube bait and a weighted EWG Tube Jig with a 60-degree line tie. (tacklewarehouse.com)
> - A small internal jighead works best for rigging plastic tube baits. (fieldandstream.com)
> - You’ll need one with a 60-degree line tie, NOT a 90-degree line tie. (majorleaguefishing.com)
> - I like to use ⅛-⅜ oz bullet weights, they will cover you in most situations but add or remove weight depending on conditions you’re facing. (mysterytacklebox.com)
> - For smallmouth fishing, the top three weights for jig heads are 1/8, 1/4 and 3/8 of an ounce. (1source.basspro.com)
> - water between 0 and ten feet (1/8 ounce) (1source.basspro.com)
> - Hooks should be wide-gapped and chemically sharpened, allowing for increased penetration when setting the hook. (1source.basspro.com)
> - Try one of the "superlines" when fishing tubes. Sensitivity and hooks sets will be greatly improved. (1source.basspro.com)
> - As skipping is an abusive presentation, use tubes with tough plastic noses to hold hooks in place. (1source.basspro.com)
> - insert a worm weight between 1/16 to 1/4 ounce into the tube's body. With a worm weight insert a tooth pick horizontally, and behind it, to peg it in place. (1source.basspro.com)
> - Spinning reels ' stationary spools let line unravel without tangles from the irregular surge-and-bounce pull of line from a skipping bait. (1source.basspro.com)
> - You'll want to use 12- to 17-pound-test fluorocarbon or 20- to 30-pound-test braid for their strength and abrasion resistance. (1source.basspro.com)
> - I use a 5'4" G. Loomis (SJR642) spinning rod specifically designed for skipping baits. It has a fast tip that loads with a snap of the wrist, and unloads quickly enough to propel tubes. (1source.basspro.com)
> - Tube jig heads typically have a bulbous weight at the top, sitting just below the hook eye. The weight provides a natural fall on descent, and realistic hopping action upon retrieval. (mysterytacklebox.com)
> - A smaller tube will work better with a spinning reel as it gives you more finesse and control over the jigging motion to dance the tube through the water. (outdoorempire.com)
> - Typically, a heavier braided line allows you to cast smaller baits further and still reel in any size fish with ease. However, a heavier line can be much more visible when fishing in crystal clear waters (outdoorempire.com)
> - At the end of your line, use a fluorocarbon leader before rigging up the tube. Since tube fishing is a highly active process, you’ll want to protect your line from the abrasion that’s unavoidable when jigging around the bottom of the water. (outdoorempire.com)
> - Some 3.5” tubes are good for a lot of different bass, but you may want to pick up some longer and shorter ones for massive bass and finesse fishing. (outdoorempire.com)
> - A tube hook with a 60-degree line tie is ideal for Stupid Tube Rigs. (tacklewarehouse.com)

## Retrieve and presentation

- On a wobble head, make long casts to rocks, humps, shell beds, let it fall on slack line, then drag it slowly. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-ways-rig-tube-baits)
- A weightless tube can be twitched to walk like a walking bait, useful when fish have seen many senkos or flukes. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-ways-rig-tube-baits)
- Work the tube by lifting the rod to move the bait inches or a foot or two, then letting it rest on the bottom. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7229/tube-bait-basics-smallies)
- Detect strikes by watching for taps or movement on the line, as fish may spit the bait quickly. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7229/tube-bait-basics-smallies)
- Drag the tube across the bottom in intervals of six inches to one foot, reeling out slack after each pull. (6 inches) [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7229/tube-bait-basics-smallies)
- Front-weighted tubes nose dive in a tight spiral, while center-weighted tubes shimmy or glide in a larger horizontal circle. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- To initiate a skip, keep 6 to 12 inches of line between the rod tip and the bait before starting the cast. (6 to 12 inches) [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- Snap the rod tip forward as the tube completes half a rotation, aiming for the tip to unload when the tube is three-quarters rotated. (3/4 rotation) [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- For penetrating leafy branches, aim the tube in front of the leaves so it breaks through after the first bounce. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- After the bait enters the water under cover, let it rest for several seconds before giving it a few slow pulls. (several seconds) [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- The weight on a tube jig head creates a natural fall during descent and produces a realistic hopping action when retrieved. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-ways-rig-tube-baits)
- Anglers can work a tube jig by swimming it, hopping it, or dragging it along the bottom. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-ways-rig-tube-baits)
- Cast the tube out, let it sink to the bottom, then work it with hops and snaps while pausing sporadically to trigger strikes. [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- The basic retrieve involves letting the tube fall to the bottom, then hopping and snapping it with quick, short motions to imitate a swimming fish. [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- Bites are most likely to be triggered during brief pauses between jerking and snapping motions rather than while the bait is in constant motion. [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- When using a drop shot rig, the technique involves jigging the tube in one specific spot multiple times rather than moving it around the water column. [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- The skipping technique requires keeping the rod at a low angle to pull the tube quickly across the bottom with minimal vertical movement. [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- Tube fishing is focused on the bottom of the water column where bass tend to live. [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- Snapping, jerking, and skipping are common techniques because baitfish and crawfish move quickly between hiding spots. [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- The rig provides a weedless design that slides cleanly through rocks, grass, and heavy cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)
- The bait falls with a natural horizontal glide instead of a tight spiral. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Start slowly dragging it back to you while your bait deflects of cover and structure. (mysterytacklebox.com)
> - With quick twitches to your rod tip you can get your tube to have a underwater ‘walk the dog’ action. (mysterytacklebox.com)
> - It is now simply a matter of rod lifts and snaps, sending your jig upwards mere inches or a foot or two, and allowing it to come to rest once again on bottom. (1source.basspro.com)
> - Pay close attention to your line for any taps or movement, as this will signify a hit from a fish. Smallmouth can suck up a jig and spit it out in the blink of an eye (1source.basspro.com)
> - cast your tube out, let it fall to the bottom and then proceed to drag or pull your bait in 6-inch to a foot intervals. After each pull, reel up any slack line (1source.basspro.com)
> - A front-weighted tube will nose dive in a tight spiral, while a center-weighted one will shimmy or glide in a larger circle in a horizontal position. (1source.basspro.com)
> - To skip a tube, start with 6 to 12 inches of line between your rod tip and the bait. Begin a side arm cast and point the rod tip slightly downward (1source.basspro.com)
> - As the tube completes half a rotation, snap the rod tip forward. In an ideal cast, the rod tip should unload as the tube completes 3/4 of the rotation. (1source.basspro.com)
> - Aim the tube in front of the branches so that it breaks through the leaves after the first bounce. To get a higher bounce, either raise the rod tip slightly (1source.basspro.com)
> - Let the bait rest for several seconds to see if any bass are holding under the tree, then give it a few slow pulls. (1source.basspro.com)
> - The weight provides a natural fall on descent, and realistic hopping action upon retrieval. (mysterytacklebox.com)
> - You can swim it, hop it, or drag it. Each technique has caught fish in the past and should work in the future. (mysterytacklebox.com)
> - start by casting it out and allowing it to sink naturally. Once it’s settled on the bottom, produce a series of hops and snaps to mimic the movement of a swimming fish. Remember to pause sporadically to entice strikes. (outdoorempire.com)
> - Once the tube reaches the bottom, fish it like a regular jig, hopping and snapping along the bottom with quick, short motions. The goal is to move the jig up and down along the bottom to imitate a fish swimming along. (outdoorempire.com)
> - In between the jerking and snapping, make sure you include a brief pause. This is when the bite is most likely to be triggered, rather than when in motion. (outdoorempire.com)
> - When rigged up with a drop shot, you will jig the tube in one spot multiple times rather than moving around as much. (outdoorempire.com)
> - When skipping, you will keep your rod at a low angle, and use that low angle to pull the tube quickly across the bottom without much movement up and down. (outdoorempire.com)
> - This technique is focused on the bottom of the water, where bass tend to live. (outdoorempire.com)
> - Snapping, jerking, and skipping are the most common techniques when going after bass, as the baitfish and crawfish bass love tend to move quickly from hiding spot to hiding spot. (outdoorempire.com)
> - Stupid Tube rigging provides a weedless design that slides cleanly through rocks, grass, and heavy cover. (tacklewarehouse.com)
> - Falls with a natural horizontal glide instead of a tight spiral. (tacklewarehouse.com)

## Common mistakes

- A tube that is not rigged perfectly straight will catch fewer bass. [majorleaguefishing.com](https://majorleaguefishing.com/?p=59794)
- If you do not feel bottom on a tube jig, go up in weight; if constantly snagging, go down. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-ways-rig-tube-baits)
- Avoiding solid hooksets is a mistake because the jumping nature of smallmouth bass creates opportunities for thrown hooks. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7229/tube-bait-basics-smallies)
- Avoid losing fish by periodically checking the line and hook for dulling or fraying caused by contact with rocks. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7229/tube-bait-basics-smallies)
- If the casting angle is too high, the tube will sink, splash heavily, or bounce on too high an arc to continue skipping. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- If the rig is continually getting snagged, the angler should try moving down to a lighter weight or using a tube jig with a weed guard. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-ways-rig-tube-baits)

> [!evidence]- Source wording (verbatim, verified against the page)
> - A perfectly straight tube will catch a lot more bass. (majorleaguefishing.com)
> - If you’re not feeling bottom, move up a weight and if you’re constantly getting snagged, move down. (mysterytacklebox.com)
> - Solid hooksets are mandatory when chasing smallies, as the jumping nature of these fish will allow more opportunities for thrown hooks. (1source.basspro.com)
> - These will come into contact with rocks and snags often, dulling hooks and fraying line. Periodic checks will lesson the chance of losing a big fish. (1source.basspro.com)
> - If the angle is too high, the tube will likely sink, make a big splash, or bounce on too high of an arc to bounce again. (1source.basspro.com)
> - If you’re continually getting snagged up, try moving down a weight, or using a tube jig with a weed guard. (mysterytacklebox.com)

## Conditions: season, clarity, depth, temperature

- Texas-rigged tubes: use craw colors in spring then switch to baitfish-like colors; fish flooded timber, laydowns, brush, docks, points. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-ways-rig-tube-baits)
- Natural hues such as brown, smoke, white, and green are mainstays, with gaudier hues used when water conditions dictate it. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7229/tube-bait-basics-smallies)
- Drop shot rigs are most effective in deep water, typically between twelve and thirty feet. (12 feet) [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7229/tube-bait-basics-smallies)
- Increase the size of the tube bait when water temperatures warm or when fish are aggressive. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7229/tube-bait-basics-smallies)
- Fluorocarbon is virtually invisible in the water, making it the better choice for clear lakes. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- Skipping tubes is effective in clear, shallow water because it causes minimal splash and allows casting from a distance. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- Bass are attracted to skipped tubes because the action mimics baitfish or something scurrying across the water. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- Skipping tubes requires calm or ripple water conditions, as rough water prevents the bait from skipping properly. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- This technique is effective for getting tubes under docks with minimal clearance between the structure and the water. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass)
- The tube jig rig is effective for fishing in open water or offshore environments. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-ways-rig-tube-baits)
- In the spring, use craw-colored tubes, and switch to baitfish colors as the season progresses to match local forage. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-ways-rig-tube-baits)
- Weightless tubes are effective for targeting fish pushed up shallow near the bank or suspended over deeper water. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-ways-rig-tube-baits)
- Tube fishing is suitable for use almost any time of the year, allowing anglers to target bass in various seasonal conditions. [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- The bait is designed to mimic small forage species like shad, crawfish, or golden shiners, which are favorites of bass. [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- When fish are lethargic in colder waters, dragging the tube slowly along the bottom is more effective than moving it quickly. [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- Natural color tubes are recommended for winter fishing, while brighter colors like chartreuse and neons work better in summer. [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- In the fall, deep purples, reds, silver, gold, and pumpkin seed colors are effective choices for tube baits. [outdoorempire.com](https://outdoorempire.com/how-to-fish-a-tube-jig/)
- This rig is effective for fishing tubes around cover such as docks, grass lines, wood, or under boats where large bass lurk. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Fish around flooded timber, laydowns brush piles, docks, points or transition areas. (mysterytacklebox.com)
> - Natural hues such as brown, smoke, white, and green are mainstays on my rods, with a nod being given to gaudier hues when water conditions dictate it. (1source.basspro.com)
> - Drop shot rigs can be fished in a variety of water depths, although their real forte is deep water. (Water between twelve and thirty-feet are the norm.) (1source.basspro.com)
> - Upsize your tubes when the water warms or if fish are in an aggressive mood. (1source.basspro.com)
> - Fluorocarbon is virtually invisible in the water, making it the better choice for clear lakes. (1source.basspro.com)
> - Done properly, skipping causes minimal splash and you can skip baits from a far. This makes it a good option in clear, shallow water. (1source.basspro.com)
> - Bass appear attracted to the skipped tube as it mimics the fleeting tactics of baitfish or something scurrying across the water. (1source.basspro.com)
> - Skipping requires calm or ripple water conditions. You can't skip rocks well in rough water and the same applies to tubes. (1source.basspro.com)
> - This type of cast is perfect for getting under docks with minimal space between them and the water. (1source.basspro.com)
> - This rig works well fishing tube baits in open water, or when fished offshore. (mysterytacklebox.com)
> - In the Spring of the year, I like to Texas rig a craw colored tube, as the season progresses I’ll switch up to colors more resembling bait fish. (mysterytacklebox.com)
> - a weightless tube is a great way to target fish, whether they’re pushed up shallow close to the bank or if they’re suspended over deeper water (mysterytacklebox.com)
> - Knowing how to fish a tube jig allows you to bring bass home almost any time of the year. There’s always a time and a place for tube fishing. (outdoorempire.com)
> - The tube can easily imitate a shad, crawfish, or golden shiner, all favorites of many bass species. (outdoorempire.com)
> - When fish are lethargic, typically in colder waters, you want to drag the tube slowly along the bottom rather than moving quickly. Sometimes a fish wants an easy target, rather than a difficult chase. (outdoorempire.com)
> - Natural tones are often the best colors for winter whereas brighter, more vibrant colors like chartreuse and neons can be great in summer. (outdoorempire.com)
> - In the fall use deep purples and reds as well as silver, gold, and pumpkin seed. (outdoorempire.com)
> - The Stupid Tube allows you to more effectively fish a Tube around cover such as docks, grass lines, wood, or under boats where the biggest bass tend to lurk. (tacklewarehouse.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The tube bait functions as a dual-profile lure, mimicking both the elongated body of a shad and the segmented legs of a crawfish. Its hollow center allows for simple hook insertion, while the tentacle tail creates a subtle, undulating wake that attracts attention without requiring aggressive movement. Bass often strike during the fall because the bait presents a vulnerable, drifting profile that resembles injured prey. The slow descent triggers a predatory response, particularly when the bait hovers near the bottom where bass tend to live. This presentation works across various seasons, from pre-spawn to winter, adapting to different feeding behaviors.
>
> In clear water, the bait’s natural movement stands out, while in stained or muddy conditions, its profile remains visible enough to trigger strikes. The tube’s design allows it to glide or spiral depending on the weight distribution. Front-weighted tubes nose dive in a tight spiral, whereas center-weighted tubes shimmy in a larger horizontal circle. This variation in fall pattern helps match the local forage, whether it is small baitfish or crustaceans. The bait’s ability to imitate multiple species increases its effectiveness, as it appeals to different feeding instincts.
>
> The feeding behavior it triggers is often reactive, with bass striking during brief pauses between jerking and snapping motions. The bait’s slow movement and subtle action make it ideal for targeting wary fish, especially in cold water where bass are lethargic. The tube’s design allows it to be fished in various ways, from weightless presentations to heavy jig heads, ensuring it can be adapted to different depths and cover types. This versatility makes it a go-to choice for anglers targeting bass in diverse environments, from shallow grass to deep open water.
>
> ### Building the setup
>
> Rigging a tube bait requires precision to ensure it runs straight and presents naturally. For a standard internal jig head, moisten the head to reduce friction and prevent tearing the soft plastic. Slide the head up the tube until the eyelet reaches the top, then push the hook point through the bottom so it is exposed. The line tie is attached by pressing fingers on both sides of the eye to push it through the tube body. A correctly rigged tube jig should appear completely straight, with the hook eye exiting the top and the hook point protruding from the bottom. This alignment is critical, as a tube that is not rigged perfectly straight will catch fewer bass.
>
> For a weedless presentation, the Stupid Tube rig offers a solution. This method pairs a 3- to 4.5-inch tube with a weighted EWG tube jig head featuring a 60-degree line tie. Thread the jig head into the tube, rotate it 180 degrees, and push the line tie through the plastic. Finally, bury the hook point in the top wall to create a weedless profile. This rig slides cleanly through rocks, grass, and heavy cover, making it ideal for fishing around docks, stumps, and laydowns. The exposed hook ensures a secure hookset while minimizing snags.
>
> Hook and weight choices depend on the fishing conditions. For shallow water, a 1/8 ounce weight is recommended for depths between zero and ten feet. In deeper water, weights ranging from 1/4 to 3/8 ounces provide the necessary depth control. Hooks should be wide-gapped and chemically sharpened to allow for increased penetration when setting the hook. To check if the bait runs true, cast it into still water and observe its fall. If it spirals tightly, adjust the weight distribution or switch to a center-weighted head for a wider glide. A straight fall ensures the bait presents naturally, increasing the likelihood of a strike.
>
> ### Choosing the gear
>
> Selecting the right gear for tube bait fishing enhances sensitivity, control, and hookup efficiency. A medium-light spinning rod between 6.5 and 7 feet provides enough sensitivity to feel the tube’s contact with the bottom while keeping casts manageable. The fast tip allows for quick loading and unloading, which is essential for setting the hook firmly without tearing the soft plastic. A 2500 to 3000 size spinning reel pairs well with this setup, providing the smooth drag necessary to land fish without damaging the bait. The stationary spool of a spinning reel also allows line to unravel without tangles, which is beneficial when fishing around heavy cover.
>
> Line choice significantly impacts feel and visibility. Fluorocarbon, with a pound-test of 12 to 17, is virtually invisible in the water, making it the better choice for clear lakes. Braid, with a pound-test of 20 to 30, offers strength and abrasion resistance, allowing for casting smaller baits further. However, braid is more visible in crystal clear waters, so a fluorocarbon leader is recommended at the end of the line to protect against abrasion caused by active jigging along the bottom. The combination of braid and fluorocarbon provides the best of both worlds: strength and stealth.
>
> Weight reasoning is crucial for depth control and presentation. A 1/8 ounce weight is suitable for shallow water, while heavier weights of 1/4 to 3/8 ounces are needed for deeper water or to penetrate current. The weight on a tube jig head creates a natural fall during descent and produces a realistic hopping action when retrieved. Adjusting the weight allows you to target specific depths, from shallow grass to deep open water. The feel of the bait on the line is enhanced by the sensitivity of the rod and reel, ensuring you can detect subtle strikes and set the hook with precision. This setup allows for a natural presentation, increasing the likelihood of a strike from wary bass.
>
> ### Working the bait
>
> The primary action of a tube relies on its descent, where the weight creates a natural fall that mimics fleeing forage. You cast the bait out and let it sink to the bottom, watching for taps or movement on the line, as fish often spit the bait quickly after grabbing it. Strikes are most likely to occur during brief pauses between jerking and snapping motions rather than while the bait is in constant motion. To initiate this rhythm, lift the rod to move the bait inches or a foot or two, then let it rest on the bottom before repeating the cycle. This hopping action imitates a swimming fish or a scurrying crawfish, triggering reaction strikes from nearby predators. If you are using a weightless setup, you can twitch the tube to walk it like a walking bait, which is particularly useful when fish have seen many other soft plastics. The key is to maintain constant contact with the bottom by reeling out slack after each pull, ensuring the bait stays in the strike zone rather than floating up into open water where it loses its effectiveness.
>
> Depth control is critical for success, and you must adjust your weight based on the water column. If you do not feel the bottom on your tube jig, go up in weight; conversely, if you are constantly snagging, go down to a lighter weight. For water depths between zero and ten feet, a 1/8 ounce weight is recommended, while heavier options like 1/4 or 3/8 ounces help you reach deeper structure or fight current. A correctly rigged tube jig should appear completely straight, with the hook eye exiting the top and the hook point protruding from the bottom. This alignment ensures the bait lies flat and mimics a natural creature's posture, reducing the chance of it catching on debris. When setting the hook, avoid aggressive movements that can tear the soft plastic off the hook. Instead, use a firm but controlled lift to secure the fish, as the jumping nature of smallmouth bass creates opportunities for thrown hooks if you are too forceful. Periodically check your line and hook for dulling or fraying caused by contact with rocks, as this prevents lost fish and maintains the integrity of your presentation.
>
> Reading bites requires sensitivity, especially when using superlines to improve hook sets. Feeling for a slight tick or pause in the line's tension is the primary method for detecting a strike, as bass often hold the tube in their mouths before fully committing. In colder waters where fish are lethargic, dragging the tube slowly along the bottom is more effective than moving it quickly. You can work the tube by swimming it, hopping it, or dragging it in intervals of six inches to one foot, reeling out slack after each pull. This slow, deliberate movement allows the bait to settle naturally, which often triggers a strike from resting bass. The weight on the tube jig head creates a natural fall during descent and produces a realistic hopping action when retrieved, making it a versatile choice for various conditions. By focusing on the bottom of the water column where bass tend to live, you maximize your chances of connecting with active fish. The rig provides a weedless design that slides cleanly through rocks, grass, and heavy cover, allowing you to fish areas that would otherwise be impossible with standard rigs.
>
> ### Reading conditions
>
> Tube fishing is suitable for use almost any time of the year, allowing you to target bass in various seasonal conditions. In the spring, use craw-colored tubes to match the local forage, and switch to baitfish colors as the season progresses. Natural hues such as brown, smoke, white, and green are mainstays, with gaudier hues used when water conditions dictate it. As water temperatures warm or when fish are aggressive, increase the size of the tube bait to present a larger profile. In the fall, deep purples, reds, silver, gold, and pumpkin seed colors are effective choices, reflecting the changing environment and forage availability. Winter fishing calls for natural color tubes, while brighter colors like chartreuse and neons work better in summer when visibility is high and fish are more active. These adjustments ensure your bait blends in with the environment, increasing the likelihood of a strike from suspicious fish.
>
> Water clarity plays a significant role in determining your line choice and bait color. Fluorocarbon is virtually invisible in the water, making it the better choice for clear lakes, where you should use 12- to 17-pound-test fluorocarbon or 20- to 30-pound-test braid for strength and abrasion resistance. In stained water, tube rigs excel because their subtle movement and profile are less likely to spook wary fish compared to larger, noisier baits. Heavier braided line allows casting smaller baits further and reeling in fish easily, but it is more visible in crystal clear waters, so a fluorocarbon leader is recommended at the end of the line to protect against abrasion caused by active jigging along the bottom. When fish are lethargic in colder waters, dragging the tube slowly along the bottom is more effective than moving it quickly, as they hold tight to cover and require a slower presentation to trigger a strike. This approach is ideal for probing tight spots where bass are less likely to move far from their hiding places.
>
> Wind and light conditions also influence your strategy. Skipping tubes is effective in clear, shallow water because it causes minimal splash and allows casting from a distance, but it requires calm or ripple water conditions, as rough water prevents the bait from skipping properly. The action mimics baitfish or something scurrying across the water, attracting bass that are attracted to this specific movement. When using a drop shot rig, the technique involves jigging the tube in one specific spot multiple times rather than moving it around the water column, which is most effective in deep water, typically between twelve and thirty feet. This method allows you to target fish suspended over deeper water or pushed up shallow near the bank. By adapting your retrieve and bait color to the specific conditions, you can maintain a consistent presentation that appeals to bass in various environments. The versatility of the tube bait makes it a reliable choice for anglers who want to adjust their strategy based on the day's conditions.
>
> ### Cover and structure
>
> The tube rig is effective for fishing in open water or offshore environments, as well as around cover such as docks, grass lines, wood, or under boats where large bass lurk. Texas-rigged tubes are particularly useful for fishing flooded timber, laydowns, brush, docks, and points, where the weedless design allows the bait to slide cleanly through heavy cover. This rig is effective for getting tubes under docks with minimal clearance between the structure and the water, making it a go-to choice for tight spots. When approaching these areas, aim the tube in front of the leaves so it breaks through after the first bounce, especially when penetrating leafy branches. After the bait enters the water under cover, let it rest for several seconds before giving it a few slow pulls, allowing it to settle naturally and trigger a strike from resting bass. The Stupid Tube rig is a hybrid technique that combines the action of an exposed-hook tube with the weedless ability of a Texas rig, making it ideal for these challenging environments.
>
> For open water or offshore environments, the tube jig rig is effective when fished on a wobble head. Make long casts to rocks, humps, shell beds, let it fall on slack line, then drag it slowly. This technique allows the bait to maintain a natural horizontal glide instead of a tight spiral, which is more attractive to fish in clear water. Front-weighted tubes nose dive in a tight spiral, while center-weighted tubes shimmy or glide in a larger horizontal circle, giving you options for different presentations. When using a drop shot rig, the technique involves jigging the tube in one specific spot multiple times rather than moving it around the water column, which is most effective in deep water, typically between twelve and thirty feet. This method allows you to target fish suspended over deeper water or pushed up shallow near the bank, providing a versatile approach to different water columns.
>
> Certain cover types are less suitable for tube fishing, and you should skip these areas to avoid frustration. A conventional tube snags easily and only spirals on the fall, making it difficult to rig weedless and prone to losing fish in heavy cover. If the rig is continually getting snagged, try moving down to a lighter weight or using a tube jig with a weed guard. Avoiding solid hooksets is a mistake because the jumping nature of smallmouth bass creates opportunities for thrown hooks, so ensure your presentation is clean and your hook is sharp. Hooks should be wide-gapped and chemically sharpened to allow for increased penetration when setting the hook, reducing the chance of losing fish in heavy cover. By focusing on the right cover and using the appropriate rig, you can maximize your success with tube baits in a variety of environments.
>
> ### Mistakes and fixes
>
> The most immediate failure mode is a tube that does not lie perfectly straight. When the hook point is buried incorrectly or the line tie is twisted, the bait tumbles erratically instead of gliding. This chaotic action often spooks fish or causes the hook to snag on light cover where a straight profile would slide through. To fix this, wet the jig head before insertion to reduce friction, then slide it up until the eyelet reaches the top. Push the line tie through the plastic and ensure the hook point exits the bottom cleanly. The result should be a rigid, straight presentation where the weight sits just below the hook eye, facilitating a natural fall. If the rig still snags, you are likely using too much weight or a hook that is not weedless enough. Switch to a lighter weight or a tube jig with a weed guard to maintain contact with the bottom without getting hung up on rocks or grass.
>
> Another critical error is misreading the bottom contact. If you do not feel the tube hitting the substrate, you are fishing too high in the water column, missing the zone where bass hold. Conversely, if you are constantly snagging, the weight is too heavy for the cover density. Adjust your weight incrementally; if the bait is bouncing off the bottom, drop down to a lighter size. If it is floating, add weight. This balance is essential because the tube's effectiveness relies on a slow, deliberate fall and a subtle drag along the bottom. A weightless or under-weighted tube will drift away from the structure, while an over-weighted one will plunge and scare fish.
>
> Hook setting is a frequent source of lost fish, particularly with smallmouth bass. These fish have a jumping nature that can throw hooks if the strike is not set firmly. Avoiding a solid hook set is a mistake because the soft plastic can slip off the point if the angle is wrong. Use a wide-gapped, chemically sharpened hook to ensure penetration. When you feel a tap or a pause in the line, lift the rod tip in a controlled, firm motion. Do not yank aggressively, as this can tear the tube off the hook. Instead, focus on a quick, decisive lift that drives the point into the fish's mouth while maintaining tension on the line. Checking your line and hook for dulling or fraying is also vital, as contact with rocks can dull the point and weaken the line, leading to subtle failures during the fight.
>
> ### Adjusting when it is not working
>
> When the bite stops, the first adjustment should be the weight. If the tube is not reaching the bottom or is snagging excessively, change the weight immediately. If you are not feeling bottom contact, increase the weight to ensure the bait stays in the strike zone. If you are snagging constantly, reduce the weight to a lighter size that allows the tube to slide through cover. This adjustment is quick and often resolves the issue without changing the bait itself. The goal is to find the balance where the tube rests on the bottom and can be dragged slowly without getting hung up.
>
> Next, adjust the size of the tube. If the fish are aggressive or the water is warming, increase the size of the tube to match the forage. If the fish are lethargic or the water is cold, switch to a smaller tube for a more subtle presentation. A three-and-a-half-inch tube is versatile, but you may need to go smaller for finesse fishing or larger for massive bass. Changing the size alters the profile and the way the bait moves in the water, which can trigger a different reaction from the fish.
>
> Color is the next variable to manipulate. In clear water, use natural hues such as brown, smoke, white, or green to blend in with the environment. In stained or muddy water, switch to gaudier hues like chartreuse or neon to provide a visual cue. In the fall, deep purples, reds, silver, gold, and pumpkin seed colors are effective. Match the color to the local forage, such as crawfish or shad, to increase the likelihood of a strike.
>
> Finally, adjust your speed and location. If the fish are not biting, slow down your retrieve. Drag the tube slowly along the bottom, allowing it to rest for several seconds between pulls. If the fish are suspended or pushed up shallow, use a weightless tube and twitch it to walk it across the surface. Move to different cover types, such as docks, grass edges, or wood, to find where the fish are holding. The tube is most effective around cover, so focus your efforts on these areas rather than open water.
>
> ### Adapting it to stained, grassy and tannic waters
>
> Stained and tannic waters present a unique challenge because visibility is reduced, and fish rely more on vibration and silhouette than detailed color recognition. In these conditions, the tube's subtle movement and profile are less likely to spook wary fish compared to larger, noisier baits. The hollow center of the tube allows for a slow, natural fall that mimics the movement of crawfish or small baitfish. This slow descent is crucial in stained water, where fish are often holding tight to cover and are less likely to chase a fast-moving bait. Use natural colors like brown, smoke, or green to blend in with the tannic water, or switch to darker hues like purple or red if the water is very dark.
>
> Grassy areas and wood piles are prime locations for tube fishing in stained water. The tube's weedless design allows it to slide cleanly through grass and wood, reducing the chance of snags. This is particularly important in grassy waters, where a standard jig head might get hung up. Use a Texas-rigged tube or a stupid tube rig to navigate through heavy cover. The exposed hook point is buried in the plastic, allowing the bait to move freely through the grass. Drag the tube slowly along the grass edge, allowing it to rest on the bottom between pulls. This slow, deliberate movement mimics a crawfish scurrying across the bottom, which is a natural food source for bass in these environments.
>
> In tannic waters, the line choice is also important. Fluorocarbon is virtually invisible in the water, making it the better choice for clear lakes, but in stained water, braid can be used for its strength and abrasion resistance. Use a 20- to 30-pound-test braid for strength, and add a fluorocarbon leader at the end to protect against abrasion caused by active jigging along the bottom. The combination of braid and fluorocarbon provides the sensitivity needed to feel subtle bites and the strength needed to land fish in heavy cover. The tube's natural glide and slow fall are key to triggering strikes in these conditions, so focus on maintaining a slow, consistent retrieve and allowing the bait to settle on the bottom between pulls.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Tying the line directly to the eyelet of a tube jig head creates a rigid connection that transmits subtle bites more clearly than a swivel. *(judge: plausible)*
> - Pushing the hook point fully through the tube's top wall ensures the bait lies flat, which mimics a natural creature's posture on the bottom. *(judge: supported)*
> **Gear**
> - A medium-light spinning rod between 6.5 and 7 feet provides enough sensitivity to feel the tube's contact with the bottom while keeping casts manageable. *(judge: plausible)*
> - Fishing with 8 to 12 pound test monofilament or fluorocarbon line offers the stretch needed to absorb sudden strikes without breaking the thin tube material. *(judge: plausible)*
> - Weights ranging from 1/16 to 1/4 ounce are typically used for tube rigs, allowing anglers to adjust depth based on current and cover density. *(judge: plausible)*
> - A 2500 to 3000 size spinning reel pairs well with tube rigs, providing the smooth drag necessary to land fish without tearing the plastic off the hook. *(judge: plausible)*
> **Retrieve**
> - Allowing the tube to free-fall to the bottom before initiating a slow drag lets it settle naturally, which often triggers a strike from resting bass. *(judge: supported)*
> - Maintaining constant contact with the bottom by reeling in slack line after each twitch ensures the bait stays in the strike zone rather than floating up. *(judge: plausible)*
> - Feeling for a slight tick or pause in the line's tension is the primary method for detecting a strike, as bass often hold the tube in their mouths. *(judge: plausible)*
> - Using short, sharp twitches followed by a brief pause mimics a wounded baitfish, provoking reaction strikes from aggressive largemouth bass. *(judge: plausible)*
> **Mistakes**
> - Setting the hook too aggressively can tear the soft plastic tube off the hook, so a firm but controlled lift is required to secure the fish. *(judge: plausible)*
> - Ignoring the bottom contact and letting the tube drift in open water reduces its effectiveness, as bass often hunt along structure rather than in the open. *(judge: supported)*
> **Conditions**
> - Tube rigs excel in stained water because their subtle movement and profile are less likely to spook wary fish compared to larger, noisier baits. *(judge: plausible)*
> - During cold water temperatures, bass often hold tight to cover, making a slow-moving tube rig an ideal choice for probing these tight spots. *(judge: plausible)*
> - In clear water, using natural, translucent tube colors helps the bait blend in with the environment, increasing the likelihood of a strike from suspicious fish. *(judge: plausible)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Waters with matching cited cover

- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: docks, grass-edges, laydowns, shallow-grass, stumps, submerged-grass, wood)
- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: docks, grass-edges, laydowns, shallow-grass, stumps, submerged-grass, wood)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: docks, grass-edges, laydowns, shallow-grass, stumps, submerged-grass, wood)
- [[loc-rodman-reservoir|Rodman Reservoir and the Ocklawaha River]] (cited cover: grass-edges, laydowns, shallow-grass, stumps, submerged-grass, wood)
- [[loc-lake-george|Lake George]] (cited cover: docks, grass-edges, rock, shallow-grass, submerged-grass)
- [[loc-lower-st-johns-river|Lower St. Johns River (Jacksonville to Palatka)]] (cited cover: docks, grass-edges, rock, shallow-grass, submerged-grass)
- [[loc-doctors-lake|Doctors Lake]] (cited cover: docks, grass-edges, shallow-grass, submerged-grass)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: docks, grass-edges, shallow-grass, submerged-grass)

## Related techniques

- [[tech-grubs|Grubs / Curly-Tails]]
- [[tech-texas-rig|Texas Rig]]
- [[tech-weightless-texas-rig|Weightless Texas Rig / Texposed]]
- [[tech-flipping|Flipping]]
- [[tech-pitching|Pitching]]
- [[tech-punching|Punching]]
- [[tech-jig-trailers|Jig Trailer Pairing]]
- [[tech-creature-baits|Creature Baits]]

> [!attention]- Not found / dropped
> - Specific temperature ranges for tubes
> - Tannic-water tube color guidance
> - Lake George/Rodman-specific tube accounts
> - 19 claims dropped: quote not verified verbatim or page not fetchable

> [!methodology-and-sources]- Sources
> - Tackle Warehouse: How-To Rig a Tube Stupid Style: https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-stupid-style-tube.html (quality: high)
> - MLF: Mike Iaconelli, Nothing Stupid About the Stupid Tube: https://majorleaguefishing.com/?p=59794 (quality: high)
> - Field & Stream: Four Must-Know Soft Bait Rigs: https://www.fieldandstream.com/fishing/four-must-know-soft-bait-rigs (quality: medium)
> - Mystery Tackle Box: 5 Ways To Rig a Tube: https://mysterytacklebox.com/blogs/fish-tales/5-ways-rig-tube-baits (quality: medium)
> - Tackle Village: How to Rig a Tube Bait: https://tacklevillage.com/how-to-rig-a-tube/ (quality: low)
> - 1source.basspro.com: https://1source.basspro.com/news-tips/fishing-tackle/7229/tube-bait-basics-smallies (quality: medium)
> - 1source.basspro.com: https://1source.basspro.com/news-tips/bass/6708/skipping-tubes-largemouth-bass (quality: medium)
> - outdoorempire.com: https://outdoorempire.com/how-to-fish-a-tube-jig/ (quality: medium)
> - www.tacklewarehouse.com: https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-grubs|Grubs / Curly-Tails]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-texas-rig|Texas Rig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-creature-craw-small-baits|Creature, Craw and Small Baits]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

