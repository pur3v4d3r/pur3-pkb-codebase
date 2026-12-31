---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/worm-rigs
- fishing/bass
- fishing/soft-plastic
aliases:
- Ned Rig
- Ned Kehde rig
- mushroom head finesse
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-worm-rigs]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-neko-rig]]'
- '[[tech-weightless-texas-rig]]'
- '[[tech-wacky-rig]]'
technique_slug: ned-rig
family: worm-rigs
flagship: true
seasons:
- pre-spawn
- winter
- summer
- fall
clarities:
- clear
depth_min_ft: 0
depth_max_ft: 15
cover:
- rock
- riprap
- points
- docks
- shallow-grass
- bluff-walls
forage:
- crawfish
target_species:
- largemouth bass
- smallmouth bass
bait_classes:
- ned-bait
- mushroom-jig-head
model_categories:
- soft-plastic
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 86
ai_claim_count: 12
source_count: 8
filter_season: pre-spawn
filter_clarity: clear
---
# Ned Rig

> [!abstract] Overview
> The Ned rig is a small mushroom-style jig head paired with a short soft stickbait (about 3 in), fished on spinning gear with braid-to-fluorocarbon or fluorocarbon line. It is a finesse bottom presentation worked by dragging, hopping or swimming, strongest in cold clear water around rock, points and riprap but catching bass year-round.
> Part of [[moc-technique-worm-rigs|the Worm Rigs family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Ned Rig]
[**Family**:: Worm Rigs]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 86]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-winter|winter]], [[moc-season-summer|summer]], [[moc-season-fall|fall]]
> - water: clear
> - depth: 0 to 15 ft
> - cover: rock, riprap, points, docks, shallow-grass, bluff-walls
> - forage: crawfish

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ○ spawn ○ post-spawn ● summer ●    │
│               fall ● winter                                  │
│ Water         ○ tannic ○ stained ○ muddy ● clear             │
│ Cover         rock, riprap, points, docks, shallow-grass,    │
│               bluff-walls                                    │
│ Forage        crawfish                                       │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ███████████████·····
            0 to 15 ft
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Bass are lethargic and holding near the bottom"| A0["Let the rig soak on the bottom to trigger bites from inactive fish"]
  Q -->|"You feel a subtle tick or see the line move"| A1["Watch the line closely to detect when a bass swims off with the rig"]
  Q -->|"Fishing in and around vegetation or wood"| A2["Use weedless versions of the rig to perform better in cover"]
  Q -->|"Fishing in rocky points, humps, or bluffs"| A3["Target these areas for winter bass or use exposed hooks in rocky cover"]
  Q -->|"Water is clear, cold, or highly pressured"| A4["Use the Ned rig as a finesse tactic to catch bass when other techniques fail"]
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

- Hook point goes through the center of the bait's nose. [fieldandstream.com](https://fieldandstream.com/gear/ned-rig-fishing-for-bass)
- Bait should sit straight with hook bend and point exposed. [fieldandstream.com](https://fieldandstream.com/gear/ned-rig-fishing-for-bass)
- Choose a weedless Ned head or an exposed-hook head. [fieldandstream.com](https://fieldandstream.com/gear/ned-rig-fishing-for-bass)
- Rigging is very quick. [outdoorlife.com](https://www.outdoorlife.com/fishing/ned-rig-tips/)
- One pro cut a 5-inch stickbait in half onto a 1/16 oz mushroom head. [onthewater.com](https://onthewater.com/using-the-deadly-ned-rig)
- The standard Ned rig consists of a mushroom jig head paired with a 3-inch stick bait. [outdoorlife.com](https://www.outdoorlife.com/story/fishing/steps-to-catching-bass-on-a-ned-rig/)
- Thread the soft plastic onto the hook until the hook is one-third of the way into the lure. [outdoorlife.com](https://www.outdoorlife.com/story/fishing/steps-to-catching-bass-on-a-ned-rig/)
- Slide the rigged portion of the bait up the hook so it sits flush against the jig head. [outdoorlife.com](https://www.outdoorlife.com/story/fishing/steps-to-catching-bass-on-a-ned-rig/)
- Ensure the soft plastic is aligned straight with the shank of the hook. [outdoorlife.com](https://www.outdoorlife.com/story/fishing/steps-to-catching-bass-on-a-ned-rig/)
- Tie the Ned rig to the line using a Palomar knot. [outdoorlife.com](https://www.outdoorlife.com/story/fishing/steps-to-catching-bass-on-a-ned-rig/)
- Heavy-duty jig head hooks are preferred to prevent shank bending during long fishing sessions, with Z-Man Pro ShroomZ cited as a reliable option. [outdoorlife.com](https://www.outdoorlife.com/story/fishing/steps-to-catching-bass-on-a-ned-rig/)
- Z-Man Finesse TRD and Roboworm Ned Worm are popular soft plastic baits used for Ned rigging, with the TRD credited for popularizing the technique. [outdoorlife.com](https://www.outdoorlife.com/story/fishing/steps-to-catching-bass-on-a-ned-rig/)
- Slide the rigged portion of the bait up the hook so it sits flush against the jig head and aligns with the shank. [outdoorlife.com](https://www.outdoorlife.com/fishing/ned-rig-tips/)
- Use a Palomar knot to tie the Ned rig to the fishing line. [outdoorlife.com](https://www.outdoorlife.com/fishing/ned-rig-tips/)
- For fishing in thick cover, a weedless Ned rig option like the NedlockZ EWG is recommended to reduce snags. [outdoorlife.com](https://www.outdoorlife.com/fishing/ned-rig-tips/)
- Traditional Ned-style jig heads feature an exposed hook for excellent hook-up ratios but are prone to hanging up easily. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/ned-rig-patterns-techniques-for-bass-fishing.html)
- The Ned rig requires perfectly straight rigging to achieve the best action and prevent the worm from spiraling on the fall. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/ned-rig-patterns-techniques-for-bass-fishing.html)
- A weedless variation is created by Tex-posing the tail of a Ned worm with a small offset hook and adding a nail weight. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/ned-rig-patterns-techniques-for-bass-fishing.html)
- The standard construction uses a 2- to 3-inch soft-plastic stick bait threaded on a flat or mushroom-shaped jig head. (2-3 inches) [fieldandstream.com](https://fieldandstream.com/gear/ned-rig-fishing-for-bass)
- The Ned rig pairs small plastic worms or craws with a light mushroom-style head to allow the bait to float off the bottom. [lurenet.com](https://www.lurenet.com/blog/a-complete-guide-to-ned-rigging-for-bass/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Run the hook point through the center of the nose of the soft-plastic body. (fieldandstream.com)
> - Finally, ensure the bait is rigged straight on the hook with the hook bend and point exposed. (fieldandstream.com)
> - Select either a weedless Ned head or one with an exposed hook. (fieldandstream.com)
> - A Ned rig should take no more than a minute to be ready to fish, it’s quick and simple. (outdoorlife.com)
> - He cut a 5-inch Strike King Zero stickbait in half and rigged it on a 1/16-ounce Gopher Mushroom Head Jig (onthewater.com)
> - The standard Ned rig is a mushroom jig head paired with a 3-inch stick bait. (outdoorlife.com)
> - Take your small soft plastic stick bait and thread it onto the hook until the hook is about ⅓ of the way into the lure. (outdoorlife.com)
> - Pop the hook out of the side and slide the rigged portion up the hook to the jig head. It should sit flush against the jig head (outdoorlife.com)
> - the soft plastic should be in line with the shank of the hook. Basically, make sure it’s straight. (outdoorlife.com)
> - Using a Palomar knot , tie on the Ned rig. (outdoorlife.com)
> - I prefer heavy-duty hooks on my jig heads to avoid bends in the shank after a long day on the water. I tip my cap again to the team over at Z-Man for their Pro ShroomZ . (outdoorlife.com)
> - I’d be remiss not to mention the Z-Man Finesse TRD , as Z-Man is widely credited with making the Ned rig a household name. Another option that I’ve had a lot of success with is the Roboworm Ned Worm (outdoorlife.com)
> - Pop the hook out of the side and slide the rigged portion up the hook to the jig head. It should sit flush against the jig head, and the soft plastic should be in line with the shank of the hook. (outdoorlife.com)
> - Using a Palomar knot, tie on the Ned rig. (outdoorlife.com)
> - If you’re looking for a weedless ned rig option, the NedlockZ EWG is a great option for thick cover. (outdoorlife.com)
> - While traditional Ned-style jig heads feature an exposed hook that provides excellent hook-up ratios, they’re also prone to hanging up easily (tacklewarehouse.com)
> - The Ned rig requires perfectly straight rigging to achieve the best action, so be mindful when threading your soft plastics on the hook as a twisted-up Ned worm has a greater tendency to spiral on the fall (tacklewarehouse.com)
> - Instead of using a traditional Ned jig head, try Tex-posing the tail of your Ned worm with a small offset worm hook and insert a nail weight to create a completely weedless presentation (tacklewarehouse.com)
> - At its simplest, a Ned rig is just a 2- to 3-inch-long soft-plastic stick bait threaded on a flat or mushroom jig head with an exposed hook. (fieldandstream.com)
> - The Ned rig is a finesse fishing technique that involves using small plastic worms, craws, or creatures paired with a light mushroom style head so it can easily float off the bottom. (lurenet.com)

## Gear and specs

- Standard Ned = mushroom head + 3 in stick bait. (3 in) [outdoorlife.com](https://www.outdoorlife.com/fishing/ned-rig-tips/)
- Typical head range 1/8 to 1/4 oz. (0.125-0.25 oz) [outdoorlife.com](https://www.outdoorlife.com/fishing/ned-rig-tips/)
- Shallow anglers go 1/32 to 3/32 oz. (0.031-0.094 oz) [onthewater.com](https://onthewater.com/using-the-deadly-ned-rig)
- Spinning gear for this finesse tactic. [fieldandstream.com](https://fieldandstream.com/gear/ned-rig-fishing-for-bass)
- 6 ft medium spinning rod for shallow finesse. (6 ft) [onthewater.com](https://onthewater.com/using-the-deadly-ned-rig)
- A longer 7'4" rod allows farther casts. [outdoorlife.com](https://www.outdoorlife.com/fishing/ned-rig-tips/)
- Braid main line with 6-10 ft fluorocarbon leader. [fieldandstream.com](https://fieldandstream.com/gear/ned-rig-fishing-for-bass)
- Braid 6-10 lb with 4-5 ft fluoro leader 6-12 lb. [onthewater.com](https://onthewater.com/using-the-deadly-ned-rig)
- 10 lb braid example. (10 lb) [outdoorlife.com](https://www.outdoorlife.com/fishing/ned-rig-tips/)
- TRD uses a softer ElaZtech compound. [tacklewarehouse.com](https://www.tacklewarehouse.com/Z-Man_Finesse_TRD_8pk/descpage-ZMANTRD.html?BUTU18=1)
- A 7-foot-4-inch spinning rod with an extra-fast tip, such as the G. Loomis IMX Pro, is recommended for better casting distance and bite sensitivity. (7 feet 4 inches length) [outdoorlife.com](https://www.outdoorlife.com/story/fishing/steps-to-catching-bass-on-a-ned-rig/)
- A braid-to-fluorocarbon leader setup is common, specifically using 10-pound Daiwa J-Braid for the main line and 8-pound Sunline FC for the leader. (10 pound) [outdoorlife.com](https://www.outdoorlife.com/story/fishing/steps-to-catching-bass-on-a-ned-rig/)
- A braid-to-fluorocarbon leader setup is common, specifically using 10-pound Daiwa J-Braid for the main line. (10 pound) [outdoorlife.com](https://www.outdoorlife.com/fishing/ned-rig-tips/)
- An 8-pound Sunline FC fluorocarbon leader is recommended to pair with braided line for the Ned rig. (8 pound) [outdoorlife.com](https://www.outdoorlife.com/fishing/ned-rig-tips/)
- Most anglers prefer a spinning rod between 6 feet 10 inches and 7 feet 4 inches to increase casting distance. (6'10" - 7'4" length) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/ned-rig-patterns-techniques-for-bass-fishing.html)
- Ned heads often utilize light-wire finesse hooks, requiring anglers to set drag before fishing and adjust it during fights. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/ned-rig-patterns-techniques-for-bass-fishing.html)
- Anglers typically use braided mainline in the 10- to 20-lb range paired with 4- to 10-lb fluorocarbon leaders for Ned rigs. (10-20 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/ned-rig-patterns-techniques-for-bass-fishing.html)
- Fluorocarbon leaders are used to disguise the presentation from wary predators while braided line provides zero stretch for sensitivity. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/ned-rig-patterns-techniques-for-bass-fishing.html)
- Leader lengths should be extended to 15 to 30 feet when fishing deep water in summer and winter. (15-30 feet) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/ned-rig-patterns-techniques-for-bass-fishing.html)
- The typical jig head weight for a Ned rig ranges from 1/16 to 1/8 ounce, adjusted based on depth and current. (1/16 to 1/8 oz) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/ned-rig-patterns-techniques-for-bass-fishing.html)
- Anglers can choose between a weedless Ned head or a standard head with an exposed hook for rigging. [fieldandstream.com](https://fieldandstream.com/gear/ned-rig-fishing-for-bass)
- Soft plastic lure options for the rig include craws, bugs, grubs, leeches, and minnows, though the classic stick bait remains effective. [fieldandstream.com](https://fieldandstream.com/gear/ned-rig-fishing-for-bass)
- The author recommends using an 1/8-ounce mushroom head jig to fish in various depths while maintaining bottom contact. (1/8 ounce) [lurenet.com](https://www.lurenet.com/blog/a-complete-guide-to-ned-rigging-for-bass/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - The standard Ned rig is a mushroom jig head paired with a 3-inch stick bait. (outdoorlife.com)
> - Typically, anglers reach for jig heads ranging from 1/8-ounce to ¼-ounce. (outdoorlife.com)
> - As Kehde typically fishes shallow, he frequently uses 1/32-, 1/16-, and 3/32-ounce (onthewater.com)
> - This is a finesse tactic, so it works best with spinning gear. (fieldandstream.com)
> - Kehde uses a 6-foot medium spinning rod for shallow finesse tactics, although he’s also fond of a 5-foot, 6-inch rod. (onthewater.com)
> - It’s a longer rod at 7 feet 4 inches, which allows for farther casts, (outdoorlife.com)
> - A braided mainline with a fluorocarbon leader in the 6- to 10-foot range is ideal. (fieldandstream.com)
> - Kehde uses 6-, 8-, and 10-pound braided line paired with a 4- to 5-foot fluorocarbon leader between 6 to 12 pounds. (onthewater.com)
> - I like to go with 10-pound Daiwa J-Braid for my braided line. (outdoorlife.com)
> - Made using an even softer version of Z Man's ElaZtech plastic (tacklewarehouse.com)
> - A favorite of mine is the G. Loomis IMX Pro Ned Rig spinning rod. It’s a longer rod at 7 feet 4 inches, which allows for farther casts, but it also offers an extra fast tip (outdoorlife.com)
> - I like to go with 10-pound Daiwa J-Braid for my braided line. As for the fluorocarbon leader, I lean on 8-pound Sunline FC . (outdoorlife.com)
> - Avid bass anglers often fish spinning reels with a braid-to-fluorocarbon leader. I like to go with 10-pound Daiwa J-Braid for my braided line. (outdoorlife.com)
> - As for the fluorocarbon leader, I lean on 8-pound Sunline FC . (outdoorlife.com)
> - While opinions vary in terms of length, most prefer a longer spinning rod in the 6”10 – 7’4” range as the added length increases casting distance. (tacklewarehouse.com)
> - Ned heads often utilize light-wire finesse hooks, so always set your drag before you start fishing and consider adjusting the drag pressure during the fight if needed (tacklewarehouse.com)
> - brightly colored hi-vis braided lines in the 10- to 20-lb range paired with 4- to 10-lb fluorocarbon leaders fit the bill for most anglers (tacklewarehouse.com)
> - Braided line offers zero stretch for greatly improved sensitivity, and the fluorocarbon leader works to disguise your presentation from wary predators (tacklewarehouse.com)
> - consider extending your leader lengths anywhere from 15- to 30-feet when fish move to their summer and winter haunts (tacklewarehouse.com)
> - Typically anywhere between a 1/16 to 1/8oz jig head. Adjust to a heavier or lighter weight based on your fishing depth, water current, and the rate of fall that you want your bait to have. (tacklewarehouse.com)
> - Step 1: Select either a weedless Ned head or one with an exposed hook. Ned rigs are surprisingly snag-resistant around rocky cover, even with exposed hooks. (fieldandstream.com)
> - There are hundreds of options, including craws, bugs, grubs, leeches, minnows, and more—but the classic Ned bait that looks like the tail end of a normal soft plastic stick bait still works really well. (fieldandstream.com)
> - I always pair them up with an 1/8-ounce mushroom head jig. That size allows me to fish in almost all water depths if fished slow enough while still maintaining contact with the bottom. (lurenet.com)

## Retrieve and presentation

- Rod tip up near 2 o'clock; reel while pulling back. [fieldandstream.com](https://fieldandstream.com/gear/ned-rig-fishing-for-bass)
- Drag or softly jig along bottom. [outdoorlife.com](https://www.outdoorlife.com/fishing/ned-rig-tips/)
- Count down and keep it 6-12 in off bottom. (6-12 in) [onthewater.com](https://onthewater.com/using-the-deadly-ned-rig)
- Subtle swim and glide. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6791/brian-latimer-breaks-down-how-and-where-fish-ned-rig-bass-video)
- Straight swim also works. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6791/brian-latimer-breaks-down-how-and-where-fish-ned-rig-bass-video)
- The rig is worked by slowly hopping or dragging it along the bottom. [outdoorlife.com](https://www.outdoorlife.com/story/fishing/steps-to-catching-bass-on-a-ned-rig/)
- Bites on a Ned rig are often subtle, feeling like a tick, so anglers must watch the line closely to detect when a bass swims off with the rig. [outdoorlife.com](https://www.outdoorlife.com/fishing/ned-rig-tips/)
- The rig is typically worked very slowly, often by letting it soak on the bottom to trigger bites from lethargic fish. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/ned-rig-patterns-techniques-for-bass-fishing.html)
- Anglers can also drag or hop the Ned rig across the bottom to slowly cover water and generate bites. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/ned-rig-patterns-techniques-for-bass-fishing.html)
- Drag the rig slowly across the bottom while keeping the rod tip up at the 2 o'clock position to keep the bait standing up. [fieldandstream.com](https://fieldandstream.com/gear/ned-rig-fishing-for-bass)
- The Ned rig can be fished in multiple ways, including slow like a football jig, hopping like a shaky head, or vertically with sonar. [lurenet.com](https://www.lurenet.com/blog/a-complete-guide-to-ned-rigging-for-bass/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Keep your rod tip up at about the 2 o’clock position. (fieldandstream.com)
> - As I’ve mentioned, most anglers find success dragging or softly jigging the Ned rig along the bottom. (outdoorlife.com)
> - Cast and shake bait while counting it down to desired depth, with the aim to fish six to 12 inches off bottom. (onthewater.com)
> - Latimer typically uses a subtle swim and glide retrieve. (1source.basspro.com)
> - A straight swim is another deadly retrieve. (1source.basspro.com)
> - Since you can slowly hop it or drag it along the bottom, imitating a crawfish fleeing, this theory makes the most sense to me. (outdoorlife.com)
> - Sometimes, all you’ll feel is an incredibly subtle ‘tick’ and your line will start to move as the bass swims off with your rig. Paying attention to your line when fishing this finesse technique is critical (outdoorlife.com)
> - Typically very slowly. Often letting a Ned rig soak on the bottom for a time will trigger bites from lethargic fish. (tacklewarehouse.com)
> - Anglers can also drag or hop it across the bottom to slowly cover water and generate bites. (tacklewarehouse.com)
> - drag it slowly across the bottom. Keep your rod tip up at about the 2 o’clock position. This will help the bait stand up and make the rig as weedless as possible (fieldandstream.com)
> - I have personally caught fish on a Ned rig fishing it slow like a football jig, hopping like a shaky head, fishing vertically with sonar, and reeling like a swimbait (lurenet.com)

## Common mistakes

- Don't treat it like a normal jig (drop and pop). [fieldandstream.com](https://fieldandstream.com/gear/ned-rig-fishing-for-bass)
- Watch the line or you miss bites. [outdoorlife.com](https://www.outdoorlife.com/fishing/ned-rig-tips/)
- Don't mix ElaZtech with standard plastics in storage. [tacklewarehouse.com](https://www.tacklewarehouse.com/Z-Man_Finesse_TRD_8pk/descpage-ZMANTRD.html?BUTU18=1)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Don’t drop and pop them like you would with a jig. (fieldandstream.com)
> - Paying attention to your line when fishing this finesse technique is critical to ensure you’re not missing any bites. (outdoorlife.com)
> - Do not mix ElaZtech baits with standard soft plastics (tacklewarehouse.com)

## Conditions: season, clarity, depth, temperature

- Best in winter/early spring, deep cold clear water, lethargic bass. [fieldandstream.com](https://fieldandstream.com/gear/ned-rig-fishing-for-bass)
- Works practically year-round. [outdoorlife.com](https://www.outdoorlife.com/fishing/ned-rig-tips/)
- Meant for over 10 ft of water (conflicts with shallow-focused sources). (10 ft) [fieldandstream.com](https://fieldandstream.com/gear/ned-rig-fishing-for-bass)
- Spring prey at 8-12 ft. (8-12 ft) [outdoorlife.com](https://www.outdoorlife.com/fishing/ned-rig-tips/)
- Bank to 8 ft, sometimes 12. (8 ft) [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6791/brian-latimer-breaks-down-how-and-where-fish-ned-rig-bass-video)
- Shallow primary, mid-depth sometimes. [onthewater.com](https://onthewater.com/using-the-deadly-ned-rig)
- Rocky points, humps, bluffs. [fieldandstream.com](https://fieldandstream.com/gear/ned-rig-fishing-for-bass)
- Rock piles/rocky bottoms. [outdoorlife.com](https://www.outdoorlife.com/fishing/ned-rig-tips/)
- Shorelines, points, grass beds, docks. [onthewater.com](https://onthewater.com/using-the-deadly-ned-rig)
- Riprap is a good target. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/6791/brian-latimer-breaks-down-how-and-where-fish-ned-rig-bass-video)
- Imitates a clawless crawfish. [outdoorlife.com](https://www.outdoorlife.com/fishing/ned-rig-tips/)
- The Ned rig is effective in semi-shallow environments, particularly near rock piles. [outdoorlife.com](https://www.outdoorlife.com/story/fishing/steps-to-catching-bass-on-a-ned-rig/)
- The rig performs well in and around young, emergent grass like hydrilla or milfoil. [outdoorlife.com](https://www.outdoorlife.com/story/fishing/steps-to-catching-bass-on-a-ned-rig/)
- Spring is recommended as a prime time to fish the Ned rig for high bite rates. [outdoorlife.com](https://www.outdoorlife.com/story/fishing/steps-to-catching-bass-on-a-ned-rig/)
- The rig works effectively during both pre-spawn and post-spawn phases of the bass season. [outdoorlife.com](https://www.outdoorlife.com/story/fishing/steps-to-catching-bass-on-a-ned-rig/)
- In spring, bass often stage in 8 to 12 feet of water on the first drop-off, making it a prime location for Ned rig fishing. (8 to 12 feet) [outdoorlife.com](https://www.outdoorlife.com/story/fishing/steps-to-catching-bass-on-a-ned-rig/)
- The rig can catch largemouth, smallmouth, and spotted bass even when fishing conditions are not optimal. [outdoorlife.com](https://www.outdoorlife.com/fishing/ned-rig-tips/)
- The Ned rig is effective in cold weather, clear water, and highly pressured fisheries. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/ned-rig-patterns-techniques-for-bass-fishing.html)
- The technique is exceptionally effective for targeting smallmouth and spotted bass. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/ned-rig-patterns-techniques-for-bass-fishing.html)
- Ned rigs excel when fished in deep water during the coldest and hottest months of the year. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/ned-rig-patterns-techniques-for-bass-fishing.html)
- The Ned rig is a finesse tactic suitable for clear water, post-frontal weather, and intense fishing pressure. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/ned-rig-patterns-techniques-for-bass-fishing.html)
- The Ned rig is a great cold water bait for when bass are less active and holding near the bottom. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/ned-rig-patterns-techniques-for-bass-fishing.html)
- The Ned rig mimics forage such as crawfish, gobies, and baitfish that bass love to feed on. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/ned-rig-patterns-techniques-for-bass-fishing.html)
- The rig is effective because it mimics forage like crawfish and baitfish that bass actively hunt along the bottom. [fieldandstream.com](https://fieldandstream.com/gear/ned-rig-fishing-for-bass)
- Weedless versions of the rig perform better in and around vegetation and wood, while exposed hooks work well in rocky cover. [fieldandstream.com](https://fieldandstream.com/gear/ned-rig-fishing-for-bass)
- Target rocky points, humps, and bluffs for winter bass, shifting to 45-degree transition banks and seawalls during the pre-spawn. [fieldandstream.com](https://fieldandstream.com/gear/ned-rig-fishing-for-bass)
- The Ned rig is effective in dirty water conditions, such as river systems with chocolate milk consistency, where traditional baits fail. [lurenet.com](https://www.lurenet.com/blog/a-complete-guide-to-ned-rigging-for-bass/)
- Anglers should focus on areas highly concentrated with bass, such as points, humps, ledges, brush piles, and spawning pockets in the spring. [lurenet.com](https://www.lurenet.com/blog/a-complete-guide-to-ned-rigging-for-bass/)
- The Ned rig is successful 12 months out of the year and in any water condition. (12 months) [lurenet.com](https://www.lurenet.com/blog/a-complete-guide-to-ned-rigging-for-bass/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - But a Ned rig is at its best in the winter and early spring months, fished in deep, cold, clear water for lethargic bass. (fieldandstream.com)
> - Practically any time of year, the Ned rig will get you bites. (outdoorlife.com)
> - It’s primarily meant to be fished in more than 10 feet of water (fieldandstream.com)
> - In the spring, the prey bass tend to target can usually be found in 8 to 12 feet of water, (outdoorlife.com)
> - Latimer mostly fishes the Ned rig from tight to the bank to depths of eight feet deep. (1source.basspro.com)
> - The Ned rig performs best in shallow water, but it can be effective in mid-depth spots in certain scenarios. (onthewater.com)
> - Rocky points, humps, and bluffs are all great areas to target winter bass with a Ned rig. (fieldandstream.com)
> - I also seem to get most of my Ned rig bites near rock piles or along rocky bottoms, furthering my belief. (outdoorlife.com)
> - The Ned rig catches bass from shorelines, points, grass beds, and docks (onthewater.com)
> - Riprap is a really good place to target with a Ned rig. (1source.basspro.com)
> - First, and my favorite, is that this rig resembles a crawfish that lost its claws (outdoorlife.com)
> - the Ned rig is a proven winner in semi-shallow environments. My personal favorites are rock piles (outdoorlife.com)
> - I’ve also had incredible success using the Ned rig in and around young, emergent grass like hydrilla or milfoil. (outdoorlife.com)
> - if you’re looking for an unforgettable day where you can’t keep the bass off of your line, I’d recommend throwing it in the spring. (outdoorlife.com)
> - Whether the bass are in their pre-spawn or post-spawn phase, the Ned rig is a proven winner in semi-shallow environments. (outdoorlife.com)
> - In the spring, the prey bass tend to target can usually be found in 8 to 12 feet of water, congregating the bass on what most anglers call the ‘first drop-off.’ (outdoorlife.com)
> - Even when fishing conditions aren’t optimal, this small bait still gets bites from largemouth, smallmouth, and spotted bass. (outdoorlife.com)
> - Proven to consistently produce bites when many other techniques fall short, the Ned rig has become a staple finesse tactic for many anglers due to its sheer fish-catching ability in cold weather, clear water, and highly pressured fisheries. (tacklewarehouse.com)
> - The Ned rig offers universal appeal for all species of bass and is exceptionally deadly for targeting smallmouth and spotted bass throughout the country (tacklewarehouse.com)
> - Ned rigs excel when fished in deep water during the coldest and hottest months of the year, so consider extending your leader lengths anywhere from 15- to 30-feet (tacklewarehouse.com)
> - The perfect choice for tough fishing conditions, the Ned rig is a must-have finesse offering for any angler faced with clear water, post-frontal weather, and intense fishing pressure! (tacklewarehouse.com)
> - It is a great cold water bait or anytime when the bass are less active and are holding near the bottom. (tacklewarehouse.com)
> - Ned rigs are a great tool for mimicking a wide range of forage that bass love to feed on, including crawfish, gobies, and baitfish. (tacklewarehouse.com)
> - looking for crawfish, baitfish, and other forage. When a bass stumbles onto a Ned rig, the simple, non-threatening bait looks like an easy meal. (fieldandstream.com)
> - That said, the weedless versions do work better in and around vegetation and wood. (fieldandstream.com)
> - Rocky points, humps, and bluffs are all great areas to target winter bass with a Ned rig. As you move into the pre-spawn, start shifting your focus to 45-degree transition banks and seawalls. (fieldandstream.com)
> - I have had success utilizing a YUM Ned Dinger in Black Blue Flake on river systems with chocolate milk water consistency when traditional baits wouldn't even get a nibble. (lurenet.com)
> - focus on areas highly concentrated with bass such as points, humps, ledges, brush piles and spawning pockets in the spring. (lurenet.com)
> - It’s beyond me how successful this little bait is 12 months out of the year, and in any water condition. (lurenet.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The Ned rig functions as a finesse bottom presentation that relies on subtle movement rather than aggressive action. By pairing a small mushroom-style jig head with a short soft stickbait, you create a profile that mimics a clawless crawfish or small baitfish. This imitation is particularly effective in cold, clear water where bass metabolism slows and they become less willing to chase moving prey. Instead of triggering a chase, the rig provokes an ambush response from lethargic fish holding near the bottom. The bait floats slightly off the substrate due to the light head, creating a natural suspension that invites strikes from bass positioned over rock, points, or riprap. Because the presentation is so delicate, it often succeeds in highly pressured fisheries where larger, noisier baits have been rejected. The key to this success lies in the bait's ability to settle and remain stationary, allowing a wary predator to inspect it without feeling threatened.
>
> Working the rig requires a gentle touch, typically involving a slow drag or a soft hop along the bottom. You keep the rod tip elevated, near the two o'clock position, to maintain the bait's upright orientation while it glides across the structure. This vertical alignment ensures the soft plastic swims straight, preventing the spiraling motion that would alert a nearby bass to the artificial nature of the lure. In deeper water, you might let the rig soak for longer periods, counting down to keep it a few inches off the bottom. This pause is critical because it gives the bass time to commit to the strike. The subtle nature of the movement means you are not covering vast distances quickly, but rather focusing on high-quality holds where bass are likely to be concentrated. The result is a high hook-up ratio, even when the fish are not actively feeding on every presentation.
>
> Detecting a bite on this rig is a distinct challenge because the strikes are often incredibly subtle. Instead of a heavy thump, you will feel a light tick or a slight change in the line's tension. This requires you to watch the line closely, as the bass may simply swim off with the rig rather than thrashing against the hook. If you are not paying close attention, you will likely miss these opportunities. The finesse nature of the setup means that the drag must be set carefully to prevent the light-wire hook from bending under pressure. Once the fish is on, the lack of stretch in the braided main line allows you to feel the initial contact immediately, but the fluorocarbon leader provides the necessary abrasion resistance and invisibility. This combination allows you to fight the fish with precision, ensuring that the hook holds firm despite the delicate nature of the initial presentation. The entire process relies on your ability to interpret these faint signals and react quickly, making it a technique that rewards patience and attentiveness.
>
> ### Building the setup
>
> Rigging the Ned is a quick process that demands precision to ensure the bait performs correctly. You begin by selecting a mushroom-style jig head, typically in the range of one-sixteenth to one-eighth ounce, depending on the depth you are targeting. For shallow water, you might opt for a lighter head, while deeper presentations require a slightly heavier option to maintain bottom contact. The standard construction uses a two to three-inch soft plastic stick bait, such as a TRD or a similar finesse worm. You thread the soft plastic onto the hook until the hook is one-third of the way into the lure. This initial placement is crucial because it determines how the bait will sit on the head. If you push it too far, the hook point may be obscured; if you leave it too short, the bait may not align properly with the shank.
>
> Once the bait is threaded, you slide the rigged portion up the hook so it sits flush against the jig head. This step ensures that the soft plastic is aligned straight with the shank of the hook, which is essential for preventing the worm from spiraling on the fall. A perfectly straight rig is necessary to achieve the best action, as any deviation will cause the bait to tumble unnaturally. You should also ensure that the hook bend and point are exposed, unless you are using a weedless variation for thick cover. For the knot, a Palomar knot is the preferred choice because it secures the leader to the head eye with minimal bulk near the bait. This low-profile knot helps maintain the natural flow of the line and reduces the chance of the knot interfering with the bait's presentation. The entire rigging process is fast, allowing you to change baits or weights quickly as conditions change.
>
> Choosing the right hook and weight involves balancing sensitivity with durability. Heavy-duty jig head hooks are preferred to prevent shank bending during long fishing sessions, especially when fighting larger bass. The light-wire finesse hooks often used in this setup require you to set your drag before fishing and adjust it during fights to protect the hook. If you are fishing in areas with heavy vegetation or wood, a weedless Ned head is recommended to reduce snags. This variation is created by Tex-posing the tail of a Ned worm with a small offset hook and adding a nail weight. However, for rocky cover, the traditional exposed hook offers excellent hook-up ratios. You should trim the bait tail slightly to reduce drag and improve the natural swimming action. Finally, check that the bait runs true by dropping it in the water and observing its fall. If it spirals, adjust the alignment of the plastic on the shank until it drops straight. This simple check ensures that your presentation is as natural as possible, maximizing your chances of getting a strike.
>
> ### Choosing the gear
>
> Selecting the right gear for the Ned rig is about maximizing sensitivity and casting accuracy. A spinning setup is the standard choice for this finesse tactic, with most anglers preferring a rod between six feet ten inches and seven feet four inches. This length provides the leverage needed for better casting distance and the sensitivity to detect subtle bites. A medium spinning rod with an extra-fast tip is ideal, as it allows you to feel the lightest of touches on the bottom. The fast action helps with hook setting, ensuring that the point drives home quickly when a bass swims off with the rig. If you are fishing in very shallow water, a shorter six-foot rod might be sufficient, but the longer option generally offers more versatility. The reel should be a smooth, lightweight spinning reel, such as a 2500 series model, which provides the precise drag control needed for these delicate presentations. The smooth drag action is critical because the light-wire hooks can bend if you are not careful, so a well-adjusted drag saves your gear and your fish.
>
> Line selection plays a significant role in how the rig performs. A braid-to-fluorocarbon leader setup is common, with braided main line providing zero stretch for sensitivity and fluorocarbon leader disguising the presentation from wary predators. A ten-pound braid is a popular choice, paired with an eight-pound fluorocarbon leader. This combination gives you the strength to fight larger bass while keeping the line as invisible as possible in clear water. The leader length can vary, with shorter lengths of four to five feet being standard for shallow water, but extending to fifteen to thirty feet when fishing deeper in summer or winter. This longer leader helps to keep the bait suspended at the desired depth and reduces the chance of the line spooking the fish. The fluorocarbon also has a lower visibility in water, which is crucial when bass are holding tight to cover and are highly selective.
>
> The weight of the jig head determines how deep you can fish and how the bait moves. A one-sixteenth ounce head sinks slower, allowing you to present the bait in deeper water without it dragging heavily on the bottom. A one-eighth ounce head is better for maintaining bottom contact in moderate depths, while a quarter-ounce head might be used in stronger currents or deeper water. Adjusting the weight based on depth and current is key to keeping the bait in the strike zone. If the bait is too heavy, it will drag and lose its natural action; if it is too light, it may float up and away from the bottom. By experimenting with different weights, you can find the perfect balance for the conditions. This fine-tuning allows you to control the depth and movement of the bait, ensuring that it is presented in the most effective way possible. The right gear and weight combination will make the difference between a missed opportunity and a successful catch.
>
> ### Working the bait
>
> The Ned rig demands a delicate touch that differs sharply from standard jigging. Instead of aggressive drops and pops, you work the bait by dragging or softly hopping it along the bottom. Keep your rod tip up near the two o'clock position while reeling slowly. This angle forces the bait to stand upright, mimicking a small crustacean moving through the water column. You can also let the rig soak on the bottom for extended periods. This stationary presentation triggers strikes from lethargic fish that refuse to chase moving prey. Alternatively, a subtle swim and glide covers water efficiently. The key is maintaining a slow, consistent cadence that allows the soft plastic to settle naturally. Rapid reeling prevents the bait from sinking properly and reduces strike opportunities. You want the lure to hover just above the substrate, creating a natural profile that invites investigation from wary bass.
>
> Depth control is critical for success. Count down to the bottom and keep the bait six to twelve inches off the sediment. This range places the lure in the strike zone where bass hold and feed. If you are fishing deeper structures, extend your pauses to allow the weight to settle. Lighter heads sink slower, giving you more time to adjust your position. Heavier heads reach the bottom quicker, requiring shorter pauses. You must maintain constant contact with the bottom to detect when the lure gets snagged. A sudden stop or change in tension indicates the bait is hung up. Immediate attention is necessary to prevent line breakage or lost lures. Adjust your retrieve speed based on the reaction of the fish. If they are not biting, slow down and increase your pauses. If they are striking, maintain the rhythm that is working. The goal is to present the bait in a way that feels natural and unthreatening.
>
> Reading bites on a Ned rig is an art form. Strikes are often subtle, feeling like a light tick on the line. You must watch the line closely to detect when a bass swims off with the rig. A sudden slack line or a gentle pull signals a strike. Set the hook immediately with a firm but controlled motion. Delaying the hook set allows the bait to slip out of the mouth. The light-wire hooks on Ned heads require precise timing. A heavy-handed strike can tear the hook out, while a weak one fails to penetrate. Adjust your drag before fishing to ensure it is set correctly. During fights, fine-tune the drag to prevent line breakage. The combination of braid and fluorocarbon provides zero stretch for sensitivity, allowing you to feel every movement on the bottom. This setup is essential for detecting the faintest signs of interest from bass. Mastering these retrieve styles and bite detection techniques will significantly improve your success rate with the Ned rig.
>
> ### Cover and structure
>
> Rocky structures are the primary target for the Ned rig. Rock piles, rocky bottoms, and riprap provide cover where bass hold and feed on small crustaceans. The rig imitates a clawless crawfish, making it an ideal presentation for these areas. You should focus on rocky points, humps, and bluffs for winter bass. These structures offer protection and forage, attracting bass to the vicinity. In the pre-spawn phase, shift to forty-five-degree transition banks and seawalls. These areas provide a mix of cover and open water, where bass stage before moving to spawning sites. The Ned rig is effective in these environments, as it can be worked along the bottom to mimic natural forage. You should also target shorelines, points, and grass beds. These areas offer a variety of cover types, allowing you to adapt your presentation. Docks are another good target, as bass often hold under them for cover and shade. The Ned rig can be fished vertically under docks, allowing you to present the bait directly in front of the fish.
>
> Approaching each cover type requires a different strategy. For rocky points and humps, cast to the edge of the structure and drag the rig slowly across the bottom. This presentation allows the bait to move naturally, mimicking a crawfish moving through the water. For bluffs and seawalls, cast to the base of the structure and work the rig vertically. This presentation allows you to target bass holding in the deeper water. For grass beds and docks, use a weedless variation of the rig to reduce snags. The weedless Ned head is recommended for fishing in thick cover. This setup allows you to fish in areas where an exposed-hook head would get hung up. You should skip areas with heavy vegetation or wood, as these are prone to snags. The exposed-hook head is prone to hanging up easily, making it unsuitable for these environments. Focus on areas where the bottom is rocky or sandy, as these are the most productive for the Ned rig.
>
> What to skip is as important as what to target. Avoid areas with heavy current or strong wind, as these conditions make it difficult to maintain bottom contact. The Ned rig is a finesse tactic that requires precise control. In strong current, the bait will be pushed away from the bottom, reducing its effectiveness. In strong wind, the line will be lifted off the water, making it difficult to feel the bottom. Focus on calm, clear water where you can maintain control over the presentation. The Ned rig is effective in clear water, where visibility is high. In dirty water, the bait may be less visible, reducing its effectiveness. However, it can still work in some dirty water conditions, particularly if the bass are holding near the bottom. The key is to match the bait to the environment, ensuring it looks and moves like natural forage. This approach will keep you ahead of the game and consistently catching bass. By targeting the right cover and structure, you can maximize your success rate with the Ned rig.
>
> ### Mistakes and fixes
>
> The most frequent error involves treating the Ned rig like a standard jig, resulting in aggressive drops and pops that spook wary fish. This approach fails because the finesse presentation relies on subtle movement rather than vertical action. To correct this, you must slow your retrieve to a gentle drag or soft hop, keeping the bait near the bottom. Another critical mistake is failing to watch the line closely, which leads to missed strikes. Bites often feel like a light tick, and without constant visual attention, the bass will swim off with the rig before you realize it. Keep your eyes fixed on the line and be ready to set the hook immediately, as the light-wire hooks require precise timing to secure the fish.
>
> Rigging alignment is another common pitfall. If the bait is not threaded straight, it will spiral on the fall, creating an unnatural presentation that reduces strike rates. Ensure the soft plastic sits flush against the jig head and aligns perfectly with the hook shank. This straight rigging is essential for the best action. Additionally, using heavy braided line without a leader increases visibility and spooks fish in clear water. Always pair your braid with a fluorocarbon leader to disguise the presentation. This combination provides the sensitivity of braid with the stealth of fluorocarbon, allowing you to detect subtle bites while keeping the line invisible to wary predators.
>
> Storage errors also degrade performance. Mixing ElaZtech compounds with standard plastics in the same container causes the softer material to harden, ruining its action. Keep these baits separate to maintain their integrity. Finally, reeling too fast prevents the bait from settling, reducing strike opportunities from lethargic fish. Let the rig soak on the bottom to trigger bites from bass that are holding near the structure. These corrections ensure the Ned rig performs as intended, offering a versatile and effective presentation in various conditions.
>
> ### Adjusting when it is not working
>
> When the bites stop coming, resist the urge to swap out your entire tackle box immediately. Instead, start by manipulating the vertical position of your presentation, as this often solves the problem without changing your gear. If you are fishing in clear water over rock or riprap, try dropping to a lighter head weight. A 1/16 ounce head sinks slower than a 1/8 ounce model, allowing the bait to hover just above the bottom where lethargic bass are holding. This subtle change in descent rate can trigger strikes from fish that are too inactive to chase a faster-sinking profile. If the lighter weight does not produce results, move to a slightly heavier option to maintain bottom contact in deeper water, ensuring the rig stays in the strike zone for longer periods. The goal is to keep the bait suspended in the water column where the forage is concentrated, rather than dragging it along the sediment where it might spook wary predators.
>
> Next, adjust the speed and manner of your retrieve to match the current activity level of the fish. If you have been dragging the rig along the bottom with the rod tip at the two o'clock position, try switching to a vertical presentation. Let the rig soak on the bottom for a longer pause, then give it a few gentle hops to imitate a crawling crustacean. This slower, more deliberate action appeals to bass that are feeding on stationary prey in cold water. Conversely, if the water is warmer and the fish are more active, a straight, slow swim can cover more water and trigger reaction strikes. The key is to match the retrieve to the metabolism of the fish, as a faster presentation may be ignored by cold-water bass, while a static one might be missed by active summer fish.
>
> If changing weight and speed does not yield bites, consider the size and color of your bait. In clear water, a natural, translucent color often works best, as it blends in with the environment and appeals to visual predators. However, if the water is stained or the fish are highly pressured, a darker or more vibrant color can provide the contrast needed to be seen. Additionally, if you are fishing in thick cover or heavy vegetation, switch to a weedless head to reduce snags and allow you to fish more aggressively. The exposed hook of a traditional Ned head offers better hook-up ratios in rocky areas, but it is prone to hanging up. By adapting your rig to the specific cover you are targeting, you increase your chances of keeping the bait in the water and presenting it effectively.
>
> Finally, if all else fails, change your location. Move from a rocky point to a bluff wall or a grassy bank, as bass often shift their holding areas based on temperature and light. In the spring, they may stage in eight to twelve feet of water on the first drop-off, while in the winter, they might hold deeper near the bottom. By systematically adjusting weight, speed, bait size, and location, you can find the combination that triggers bites, even in challenging conditions. This methodical approach ensures that you are not just fishing, but actively adapting to the behavior of the fish in front of you.
>
> ### Adapting it to stained, grassy and tannic waters
>
> In stained or tannic waters, the Ned rig requires specific adaptations to remain effective. The reduced visibility means you must rely on the bait's natural movement and subtle action to attract bass. Use a weedless variation of the rig to navigate through grassy edges and wood without getting snags. This modification allows you to fish in areas where bass hold near vegetation, which is a prime location for ambush predators. The weedless design reduces the risk of hanging up, ensuring you can present the bait consistently in these complex environments.
>
> Color selection is critical in these conditions. Darker or more visible colors help the bait stand out in the tea-colored water. This contrast ensures the bass can see the rig even in low-visibility conditions. Additionally, the soft plastic's natural swimming action mimics forage like crawfish, which bass actively hunt along the bottom. This imitation is particularly effective in stained water, where visual cues are limited and movement becomes the primary attractant. By focusing on these adjustments, you can maintain the Ned rig's effectiveness in challenging water conditions.
>
> Location selection also plays a vital role. Target grassy edges and wood where bass are likely to hold. These areas provide cover and ambush points for predatory fish. In stained water, bass often hold near the edges of grass beds, making these locations prime targets for the Ned rig. By combining a weedless rig, visible colors, and strategic location selection, you can adapt the Ned rig to perform effectively in stained, grassy, and tannic waters. This approach ensures you are presenting the bait in the most effective manner for these specific conditions.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - A Palomar knot secures the leader to the head eye with minimal bulk near the bait. *(judge: plausible)*
> - Trimming the bait tail slightly reduces drag and improves the natural swimming action. *(judge: plausible)*
> **Gear**
> - A 2500 series spinning reel provides the smooth drag needed for subtle strikes. *(judge: plausible)*
> - Lighter 1/16 ounce heads sink slower, allowing deeper presentations without heavy drag. *(judge: plausible)*
> - Medium-light rods offer better sensitivity for detecting light bites on the bottom. *(judge: plausible)*
> **Retrieve**
> - Maintain constant contact with the bottom to detect when the lure gets snagged. *(judge: plausible)*
> **Mistakes**
> - Reeling too fast prevents the bait from settling and reduces strike opportunities. *(judge: plausible)*
> - Using heavy braided line without a leader increases visibility and spooking fish. *(judge: plausible)*
> - Failing to set the hook immediately allows the bait to slip out of the mouth. *(judge: plausible)*
> **Conditions**
> - Clear water favors this presentation because the bait mimics natural forage closely. *(judge: supported)*
> - Cold water slows bass metabolism, making them more likely to ambush stationary prey. *(judge: supported)*
> - Rocky structures provide cover where bass hold and feed on small crustaceans. *(judge: supported)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Catalog baits for this technique (owned class, not yet inventoried)

- [[cat-berkley-powerbait-maxscent-flat-worm|Berkley PowerBait MaxScent Flat Worm]]
- [[cat-strike-king-kvd-perfect-plastics-ned-ocho|Strike King KVD Perfect Plastics Ned Ocho]]

## Example baits (private reference photos)

> [!info]- Photos of catalog baits fished with this technique
> Retailer or maker thumbnails kept in a gitignored local folder; not republished. Each links to its catalog note.
>
> | | | |
> |---|---|---|
> | ![[cat-strike-king-kvd-perfect-plastics-ned-ocho-01-summer-craw.webp\|140]]<br>[[cat-strike-king-kvd-perfect-plastics-ned-ocho|Strike King KVD Perfect Plastics Ned Ocho]] |  |  |

## Waters with matching cited cover

- [[loc-lake-george|Lake George]] (cited cover: docks, riprap, rock, shallow-grass)
- [[loc-lower-st-johns-river|Lower St. Johns River (Jacksonville to Palatka)]] (cited cover: docks, riprap, rock, shallow-grass)
- [[loc-doctors-lake|Doctors Lake]] (cited cover: docks, shallow-grass)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: docks, shallow-grass)
- [[loc-lake-grandin|Lake Grandin]] (cited cover: docks, shallow-grass)
- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: docks, shallow-grass)
- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: docks, shallow-grass)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: docks, shallow-grass)

## Field protocols (AI-generated)

- [[proto-ned-rig|Ned Rig protocols]]
- [[proto-finesse-fishing|Finesse Fishing protocols]]

## Related techniques

- [[tech-neko-rig|Neko Rig]]
- [[tech-weightless-texas-rig|Weightless Texas Rig / Texposed]]
- [[tech-wacky-rig|Wacky Rig]]
- [[tech-shaky-head|Shaky Head]]
- [[tech-drop-shot|Drop Shot]]
- [[tech-finesse-jig|Finesse / Casting Jig]]
- [[tech-split-shot-rig|Split Shot / Mid-Strolling]]

> [!attention]- Not found / dropped
> - North Florida / hydrilla / tannic water specifics
> - water temperature ranges
> - largemouth-specific tannic water line specs
> - Rodman stump / Lake George use
> - Z-Man official rigging page (not fetched)
> - Ned rig in Florida: no plain-HTTP source tying it to Florida waters (Florida Sportsman 403; Bassmaster Ned pages not Florida-specific)
> - 6 claims dropped: quote not verified verbatim or page not fetchable

> [!methodology-and-sources]- Sources
> - Field & Stream - Ned Rig Fishing for Bass: https://fieldandstream.com/gear/ned-rig-fishing-for-bass (quality: medium)
> - Outdoor Life - Ned rig tips: https://www.outdoorlife.com/fishing/ned-rig-tips/ (quality: medium)
> - On the Water - Using the Deadly Ned Rig: https://onthewater.com/using-the-deadly-ned-rig (quality: medium)
> - Bass Pro 1Source - Brian Latimer Ned Rig: https://1source.basspro.com/news-tips/bass/6791/brian-latimer-breaks-down-how-and-where-fish-ned-rig-bass-video (quality: medium)
> - Tackle Warehouse - Z-Man Finesse TRD: https://www.tacklewarehouse.com/Z-Man_Finesse_TRD_8pk/descpage-ZMANTRD.html?BUTU18=1 (quality: medium)
> - www.outdoorlife.com: https://www.outdoorlife.com/story/fishing/steps-to-catching-bass-on-a-ned-rig/ (quality: medium)
> - www.tacklewarehouse.com: https://www.tacklewarehouse.com/bass-fishing/gear-guides/ned-rig-patterns-techniques-for-bass-fishing.html (quality: medium)
> - www.lurenet.com: https://www.lurenet.com/blog/a-complete-guide-to-ned-rigging-for-bass/ (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-neko-rig|Neko Rig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-weightless-texas-rig|Weightless Texas Rig / Texposed]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-worm-rigs|Worm Rigs]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

