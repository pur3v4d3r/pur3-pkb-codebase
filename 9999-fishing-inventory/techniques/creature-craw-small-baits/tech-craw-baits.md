---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/creature-craw-small-baits
- fishing/bass
- fishing/soft-plastic
aliases:
- Craw / Crawdad Baits
- soft craw
- crawdad bait
- crawfish soft plastic
- Rage Craw style
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-creature-craw-small-baits]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-football-jig]]'
- '[[tech-flipping]]'
- '[[tech-pitching]]'
technique_slug: craw-baits
family: creature-craw-small-baits
flagship: false
seasons:
- pre-spawn
- spawn
- summer
- fall
clarities:
- clear
- stained
- muddy
depth_min_ft: null
depth_max_ft: 20
cover:
- rock
- riprap
- points
- bluff-walls
- laydowns
- stumps
- docks
- shallow-grass
- submerged-grass
- grass-edges
forage:
- crawfish
- bluegill
target_species:
- largemouth bass
bait_classes:
- craw-bait
model_categories:
- soft-plastic
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 67
ai_claim_count: 15
source_count: 10
filter_season: pre-spawn
filter_clarity: clear
---
# Craw / Crawdad Baits

> [!abstract] Overview
> Soft plastic craw baits imitate crawfish with kicking claws and are fished Texas-rigged, on shaky heads, as punch baits, or as trailers on jigs and bladed jigs. Pros single out the prespawn and rocky areas, though they are used year-round in wood, grass and docks. The claws provide most of the action, and baits are chosen by size and colour to match local crawfish and clarity.
> Part of [[moc-technique-creature-craw-small-baits|the Creature, Craw and Small Baits family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Craw / Crawdad Baits]
[**Family**:: Creature, Craw and Small Baits]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 67]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-spawn|spawn]], [[moc-season-summer|summer]], [[moc-season-fall|fall]]
> - water: clear, stained, muddy
> - depth: ? to 20 ft
> - cover: rock, riprap, points, bluff-walls, laydowns, stumps, docks, shallow-grass, submerged-grass, grass-edges
> - forage: crawfish, bluegill

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ● spawn ○ post-spawn ● summer ●    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ● muddy ● clear             │
│ Cover         rock, riprap, points, bluff-walls, laydowns,   │
│               stumps, docks, shallow-grass, submerged-grass, │
│               grass-edges                                    │
│ Forage        crawfish, bluegill                             │
└──────────────────────────────────────────────────────────────┘
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Dirty water with low visibility"| A0["Switch to dark opaque colors like black and blue."]
  Q -->|"Clear water conditions"| A1["Use green pumpkin, watermelon, or pumpkinseed colors."]
  Q -->|"Bass holding tight to tree limbs"| A2["Jig the rig into cover, lift out, and drop back down."]
  Q -->|"No strike on the initial fall"| A3["Hop the creature along the bottom next to the cover."]
  Q -->|"Fishing over matted grass or pads"| A4["Retrieve an unweighted craw briskly as a reaction bite."]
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

- Craw baits: claws provide the action; many are moulded with claws up to mimic a defensive stance. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5090/guide-soft-baits-bass-love)
- Fish on a stand-up or football jig around rock or wood; Texas-rig for weeds; also work as skirted-jig trailers. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5090/guide-soft-baits-bass-love)
- Texas-rig a craw on an EWG hook to fish through grass, wood, docks and rocks. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/rigging-soft-plastic-craws)
- Shaky-head craw: best in water deeper than 10 ft over hard bottom. (10 ft) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/rigging-soft-plastic-craws)
- For punching grass, use a slender craw/creature with minimal appendages. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/rigging-soft-plastic-craws)
- As a skirted-jig trailer a craw kicks and flaps when dragged, hopped or swum. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/rigging-soft-plastic-craws)
- Menendez Texas-rigs his craw on a 5/0 flipping hook. (5/0 hook size) [ms-sportsman.com](https://www.ms-sportsman.com/content/in-awe-of-the-craw-bass-pros-tips-for-fishing-with-craws/)
- Wheeler pitches a craw on a 4/0 flipping hook and pegged sinker. (4/0 hook size) [ms-sportsman.com](https://www.ms-sportsman.com/content/in-awe-of-the-craw-bass-pros-tips-for-fishing-with-craws/)
- Alternative: a 1/2-3/4 oz pitching jig dressed with craw trailers. (1/2-3/4 oz) [si.com](https://www.si.com/onsi/fishing/bass-fishing/texas-rigged-soft-plastic-lure-weedline-summer-bass-fishing)
- Craws are among the soft plastics Tackle Warehouse lists for Carolina rigs. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-carolina-rig-for-bass-fishing.html)
- The standard Texas rig consists of a bullet weight and an EWG hook with a soft plastic rigged onto the hook to make it weedless. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Adding a small rubber peg or bobber stopper above the bullet weight helps keep the weight and bait in contact to reduce weeds on the line. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- To assemble the rig, thread the bullet weight onto the line and then tie the line to the hook using a Palomar knot. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Using a bobber stopper above the bullet weight keeps the rig together for easier grass penetration but reduces bait action. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Avoid using a bobber stopper when fishing younger, emergent grasses to maintain increased bait action and prevent reeling in too many weeds. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- As summer wanes and grass gets thicker, a bobber stopper may be necessary to get the bait through holes in the grass to the bottom. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- A 7-inch soft plastic worm is effective in younger emergent grasses, where a smaller bullet weight allows it to dance just above the grass. (7 inch) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- When attaching a creature bait to a jig, use a 1/2-ounce or heavier weight to ensure the combo sinks properly. (1/2 ounce) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- Rig the bait by pushing the nose to the hook eye and weight, then hooking through the bottom rear and top. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- Use an 18 to 24-inch leader in open water, but shorten it when fishing grass. (18 to 24 inch) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- To prevent tearing the soft plastic during rigging, the head of the jig should be moistened before inserting the hook point into the tube. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)
- After threading the tube, the jig is rotated 180 degrees so that both the hook eye and point face the top of the tube. (180 degrees) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)
- The line tie is exposed by pressing fingers on both sides of the eye to push it through the tube body. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)
- The Stupid Tube rig is a hybrid technique that combines the action of an exposed-hook tube with the weedless ability of a Texas rig. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)
- The rig uses a special tube jig head that aligns the line-tie and hook point to allow for snag-free rigging. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Many plastics are also designed so the pinchers face upwards to imitate the defensive stance of a crawfish. (1source.basspro.com)
> - These baits can be fished with a stand-up jig or football jig around rock or wood. For weed cover, opt for Texas-rigging. (1source.basspro.com)
> - Texas Rigging a craw soft plastic on an Extra Wide Gap hook allows you to fish through and around cover like grass, wood, docks, and rocks. (mysterytacklebox.com)
> - Generally, shaky heads are best fished in water deeper than 10 feet with areas that have hard bottoms. (mysterytacklebox.com)
> - Using a slender creature bait with minimal appendages works best in thick grass when you need your bait to slide through potential hang-ups. (mysterytacklebox.com)
> - As you drag, hop, or swim the jig back to you, the baits appendages will be kicking, swimming, or flapping back and forth. (mysterytacklebox.com)
> - a 5/0 flipping hook (ms-sportsman.com)
> - Wheeler does a lot of shallow cover pitching with his Punch Out Craw on a 4/0 flipping hook and a pegged sinker. (ms-sportsman.com)
> - a 1/2 to 3/4-ounce pitching jig (designed for vegetation, with a slightly pointed head design), dressed with any of these same craw trailers can be a very viable option on certain days (si.com)
> - A wide variety of soft-plastic baits can be successfully fished on a Carolina Rig, including worms, lizards, crawfish, creature baits, and more. (tacklewarehouse.com)
> - The standard Texas rig consists of a bullet weight and an EWG hook with a soft plastic rigged onto the hook to make it weedless. (outdoorlife.com)
> - sometimes it can help to add a small rubber peg, also known as a bobber stopper, on the line above the bullet weight to keep the weight and bait in contact to reduce the amount of weeds that could get stuck on your line (outdoorlife.com)
> - Thread your bullet weight onto your line. Then, using a Palomar knot , tie your line to the Texas rig hook. (outdoorlife.com)
> - Putting a bobber stopper above your bullet weight can keep the entire rig together, allowing it to slip in and out of holes in the grass more easily. The downside is that you don’t get nearly as much action from your soft plastic. (outdoorlife.com)
> - I wouldn’t recommend using a bobber stopper when you’re fishing younger, emergent grasses. You’ll see much more benefit having the increased action in your bait and you shouldn’t reel back too many weeds. (outdoorlife.com)
> - But as the summer wanes on and the grass gets thicker, a bobber stopper might be necessary to get your bait through the holes in the grass and to the bottom where the bass lie in wait. (outdoorlife.com)
> - When fishing in younger, emergent grasses, I tend to rig up a 7-inch Berkley PowerBait Power Worm . The action in the tail is unbeatable, and when I put on a smaller bullet weight, this worm dances through the water column just above the grass (outdoorlife.com)
> - Combine the creature bait with a 1/2-ounce or heavier jig; the creature bait will overpower a lighter jig causing the combo to hardly sink. (mysterytacklebox.com)
> - The soft plastic creature is rigged similar to a plastic worm with the nose of the lure pushed snug to the eye of the hook and the bullet weight. The hook point is driven through the bottom rear of the bait and then skin hooked on the top of its body. (mysterytacklebox.com)
> - In open water situations, attach the creature bait to an 18- to 24-inch leader, but shorten the leader when fishing grass. (mysterytacklebox.com)
> - To reduce friction and the risk of tearing your soft plastic, moisten the head of the Jig before proceeding. (tacklewarehouse.com)
> - From here we will rotate the jig 180-degrees so the hook eye and hook point are both oriented toward the top of the tube. (tacklewarehouse.com)
> - Once you have located the eye, simply press your fingers on both sides of the eye in order to push it through the body and expose your jig’s line tie. (tacklewarehouse.com)
> - Stupid Tube Rigging is hybrid bass fishing technique that combines the action of an exposed-hook tube with the weedless ability of a Texas rig. (tacklewarehouse.com)
> - Uses a special tube jig head that aligns the line-tie and hook point for snag-free rigging. (tacklewarehouse.com)

## Gear and specs

- Use the lightest bullet weight you can so the craw falls slowly with legs dangling. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/rigging-soft-plastic-craws)
- Tungsten bullet weights of 1/8 to 3/4 oz, adjusted for current, depth and cover. (1/8-3/4 oz) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/rigging-soft-plastic-craws)
- He pairs it with 20 lb Seaguar fluorocarbon. (20 lb) [ms-sportsman.com](https://www.ms-sportsman.com/content/in-awe-of-the-craw-bass-pros-tips-for-fishing-with-craws/)
- Weedline craw: Texas rig, 3/8 to 3/4 oz weights, 4/0 hook point slightly buried. (3/8-3/4 oz) [si.com](https://www.si.com/onsi/fishing/bass-fishing/texas-rigged-soft-plastic-lure-weedline-summer-bass-fishing)
- Use 1/2 to 3/4 oz when bass are aggressive to get the craw down fast. (1/2-3/4 oz) [si.com](https://www.si.com/onsi/fishing/bass-fishing/texas-rigged-soft-plastic-lure-weedline-summer-bass-fishing)
- Typical bullet weights for a Texas rig range from 1/8-ounce to 1/2-ounce, made of lead or tungsten. (1/8 to 1/2 ounce) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Recommended soft plastics for the Texas rig include stick baits, ribbontail worms, creature baits, or crawfish imitators. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- A low-profile baitcasting reel with a solid drag is preferred for controlling the rig when casting and fighting bass in grass. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Bullet weights between 1/8 ounce and 1/2 ounce are typically used for Texas rig setups. (1/8 to 1/2 ounce) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- 12-pound fluorocarbon line is suggested because its slow-sinking nature helps the bait's action as it falls through the water column. (12 pound) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Creature baits typically range in size from 4 to 6 inches, with some 3-inch versions available for finesse fishing. (4 to 6 inches) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- A strong offset wide gap hook sized 3/0 to 5/0 is required to pierce the bulky body of the bait. (3/0 to 5/0 hook size) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- Line selection for this tactic is 17 to 30-pound test fluorocarbon or 50 to 65-pound braid. (17-30 / 50-65 pound test) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- The recommended setup uses a 3- to 4.5-inch tube bait paired with a weighted EWG tube jig featuring a 60-degree line tie. (3-4.5 inches) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)
- A tube hook with a 60-degree line tie is ideal for Stupid Tube Rigs. (60 degrees) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Pair your Texas-rigged EWG with the lightest bullet weight you can get away with to let the craw bait fall slowly to the bottom while its legs slowly dangle. (mysterytacklebox.com)
> - Most anglers tungsten bullet weights ranging in sizes from 1/8-3/4 oz for this technique and adjust their weight depending on current, depth, and cover. (mysterytacklebox.com)
> - 20-pound Seaguar fluorocarbon (ms-sportsman.com)
> - Texas-rigs utilizing a range of weights from 3/8 up to 3/4 of an ounce, with a 4/0 hook rigged with the point just slightly buried in a craw or creature-style soft plastic (si.com)
> - Use a slightly heavier 1/2 to 3/4 ounce weight and get this in their face fast. (si.com)
> - Typically a lead or tungsten bullet weight from ⅛-ounce to ½-ounce. (outdoorlife.com)
> - I recommend using a stick bait, a ribbontail worm, a creature bait, or a crawfish imitator. (outdoorlife.com)
> - As for the baitcasting reel, I prefer a low-profile reel with a solid drag. The low-profile reel gives me even more control when I’m casting or pitching the Texas rig in and around the grass. (outdoorlife.com)
> - Typically, I stay within ⅛-ounce to ½-ounce for my bullet weights. (outdoorlife.com)
> - look no further than 12-pound Sunline Super FC Sniper Fluorocarbon Line . The fluorocarbon line will be the best option for your Texas rig as the line is slow sinking in and of itself, helping the action of your bait as it falls through the water column. (outdoorlife.com)
> - Creature baits range in size from 4 to 6 inches, although some lure makers are producing 3-inch versions for finesse fishing (mysterytacklebox.com)
> - A strong offset wide gap hook ranging in size from 3/0 to 5/0 is required for piercing through the bulky body of a freak bait. (mysterytacklebox.com)
> - filled with 17- to 30-pound test fluorocarbon or 50- to 65-pound braid. (mysterytacklebox.com)
> - To get started, you simply need your favorite 3- to 4.5-inch Tube bait and a weighted EWG Tube Jig with a 60-degree line tie. (tacklewarehouse.com)
> - A tube hook with a 60-degree line tie is ideal for Stupid Tube Rigs. (tacklewarehouse.com)

## Retrieve and presentation

- Prespawn: a craw on a 1/2 oz wobble head reeled slowly around rocky points. (1/2 oz) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/crawfish-spring)
- Menendez works craws by pitching, skipping and penetrating cover around laydowns, stumps and docks. [ms-sportsman.com](https://www.ms-sportsman.com/content/in-awe-of-the-craw-bass-pros-tips-for-fishing-with-craws/)
- Broussard retrieves an unweighted craw on a wide-gap hook briskly over matted grass or sparse pads as a reaction bite. [ms-sportsman.com](https://www.ms-sportsman.com/content/in-awe-of-the-craw-bass-pros-tips-for-fishing-with-craws/)
- Selecting different bullet weight sizes allows the angler to control the bait's fall rate, making it sink slowly or quickly to the bottom. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Without a bobber stopper, the weight sinks while the soft plastic glides slowly toward the bottom to attract bass. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Hopping the weight along the bottom causes the soft plastic to dance behind it, creating action that is hard to replicate with other techniques. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Jigging the rig involves sinking it into cover, lifting it out, dropping it back down, and repeating the cycle to trigger feeding responses. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Using a soft plastic with flapping claws allows the rig to be fished similarly to a swim jig for additional variation. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Bass often strike on the initial fall, but if not, hop the creature along the bottom next to cover. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- A steady retrieve works best for Carolina-rigged creatures from spring through fall, keeping it crawling on the bottom. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- The rig provides a weedless design that slides cleanly through rocks, grass, and heavy cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)
- The bait falls with a natural horizontal glide instead of a tight spiral. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - on a 1/2 ounce wobble head and slowly reeling it around rocky points (mysterytacklebox.com)
> - Menendez executes this game plan by targeting laydowns, stumps, docks and any shallow cover likely to hold bass. (ms-sportsman.com)
> - who rigs an un-weighted Rage Craw on a wide-gap hook and briskly retrieves it over matted grass or sparse pads (ms-sportsman.com)
> - With the ability to select any size bullet weight, you have all of the power to have your soft plastic slowly sink through the water column, or have it rocket to the bottom. (outdoorlife.com)
> - Without a bobber stopper, on a slack line, your bullet weight will sink to the bottom, but your soft plastic will slowly glide towards the bottom while enticing hungry bass into biting. (outdoorlife.com)
> - As you hop the weight along, the soft plastic will dance behind it, leaving space between the weight and the bait, causing action in the soft plastic that’s hard to replicate using any other technique. (outdoorlife.com)
> - My favorite way to work a Texas rig is jigging it. In the same way I would work a football jig in and around cover, allowing the bait to sink down into the cover and then lifting it out, dropping it back down in, and repeating that cycle seems to trigger their predatory feeding response. (outdoorlife.com)
> - If jigging or dragging aren’t getting it done, throwing on a soft plastic with flapping claws also allows you to fish a Texas rig similarly to how you’d fish a swim jig. (outdoorlife.com)
> - Most of the time, bass hit the lure on the initial fall, but if this fails to produce a strike, hop the creature along the bottom next to the cover. (mysterytacklebox.com)
> - A steady retrieve works best for Carolina-rigged creatures from spring through fall. It’s always better to keep it crawling on the bottom (mysterytacklebox.com)
> - Stupid Tube rigging provides a weedless design that slides cleanly through rocks, grass, and heavy cover. (tacklewarehouse.com)
> - Falls with a natural horizontal glide instead of a tight spiral. (tacklewarehouse.com)

## Conditions: season, clarity, depth, temperature

- Bass are especially fond of crawfish pre-spawn. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/crawfish-spring)
- Pre-spawn craw cover: rip rap, bridges, points and bluff walls. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/crawfish-spring)
- The versatile craw is a perfect choice for spring bass. [ms-sportsman.com](https://www.ms-sportsman.com/content/in-awe-of-the-craw-bass-pros-tips-for-fishing-with-craws/)
- Dark opaque colours (black/blue) in dirty water. [ms-sportsman.com](https://www.ms-sportsman.com/content/in-awe-of-the-craw-bass-pros-tips-for-fishing-with-craws/)
- Cleaner water: green pumpkin with gold and purple. [ms-sportsman.com](https://www.ms-sportsman.com/content/in-awe-of-the-craw-bass-pros-tips-for-fishing-with-craws/)
- Summer-fall weed-edge bite at about 10-20 ft on natural northern lakes. (10-20 ft) [si.com](https://www.si.com/onsi/fishing/bass-fishing/texas-rigged-soft-plastic-lure-weedline-summer-bass-fishing)
- The crayfish is the natural food most often imitated when fishing thick cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- The Texas rig is particularly effective in and around underwater vegetation or in laydowns along the bank. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- The Texas rig is described as a best option for early summer bass fishing action. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Creature baits are often used when fishing around laydowns in the early summer to entice bass holding tight to tree limbs. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Green pumpkin, watermelon, or pumpkinseed colors are recommended for clear-water situations. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- Black-and-blue, black neon, June bug, and red shad are recommended colors for stained to murky water. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- Casting and working the bait through deep brush piles is effective for catching bass in summer and fall. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs)
- This rig is effective for fishing around cover such as docks, grass lines, wood, or under boats where large bass tend to lurk. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)
- Tube baits are designed to imitate crawfish or baitfish and are especially popular for targeting smallmouth bass. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Bass are especially fond of crawfish during the pre-spawn period (mysterytacklebox.com)
> - try fishing craws on rocky areas like rip rap, bridges, points, and bluff walls in the spring (mysterytacklebox.com)
> - The versatility of the soft-plastic craw makes it the perfect choice to catch spring bass. (ms-sportsman.com)
> - I like dark, opaque colors in dirty water; black and blue is one of my favorites (ms-sportsman.com)
> - For cleaner water presentations, I like green pumpkin with gold and purple. (ms-sportsman.com)
> - usually from ten to maybe twenty-feet deep (si.com)
> - The natural food source that we most often imitate when fishing for these fish is the crayfish (tacklewarehouse.com)
> - it truly shines in and around underwater vegetation or in laydowns along the bank (outdoorlife.com)
> - The Texas rig just might be a bass angler’s best option for early summer action. (outdoorlife.com)
> - When fishing around laydowns in the early summer, I often find myself reaching for some type of creature bait like a Zoom Baby Brush Hog . The Baby Brush Hog offers just enough action to entice bass holding tight to the tree limbs into biting. (outdoorlife.com)
> - For clear-water situations, try green pumpkin, watermelon or pumpkinseed. (mysterytacklebox.com)
> - The choice hues for stained to murky water include black-and-blue, black neon, June bug and red shad. (mysterytacklebox.com)
> - Casting a Texas-rigged freak bait and working it through deep brush piles similar to a plastic worm catches bass in the summer and fall. (mysterytacklebox.com)
> - The Stupid Tube allows you to more effectively fish a Tube around cover such as docks, grass lines, wood, or under boats where the biggest bass tend to lurk. (tacklewarehouse.com)
> - Tube baits have hollow bodies and tentacle-style skirts that can imitate crawfish or baitfish. They are commonly rigged with an internal jighead or weedless hook and are especially popular for smallmouth bass. (tacklewarehouse.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The crawfish is a primary forage item for bass, particularly during the prespawn period when fish move into rocky areas like riprap, points, and bluff walls. Soft plastic imitations capture this dynamic by featuring moulded claws that often sit in a defensive stance. This specific design choice is not merely cosmetic; the claws provide the majority of the visual and physical action that triggers a feeding response. When you present the bait, the goal is to mimic a crustacean in distress or a defensive posture, which appeals to the predatory instincts of bass holding tight to cover such as laydowns, stumps, and docks. The bait’s appeal lies in its ability to replicate the erratic movements of a real crawfish, especially when it is dragged, hopped, or swum along the bottom.
>
> The mechanics of the presentation rely heavily on the interaction between the weight and the soft plastic. In a standard Texas rig, the bullet weight sinks first, creating a separation that allows the bait to glide behind it. This natural horizontal glide, rather than a tight spiral, makes the presentation look less suspicious to wary fish. The legs and claws dangle freely, creating a silhouette that stands out against the water column. In clear water, this subtle movement is critical, while in stained or muddy conditions, the dark opaque colors provide a strong silhouette that bass can detect. The bait’s action is further enhanced when you hop the weight along the bottom, causing the plastic to dance and flap in a way that other techniques struggle to replicate.
>
> Bass often strike during the initial fall, drawn in by the slow, natural descent of the bait. If the initial presentation does not result in a bite, the next step is to work the bait along the bottom next to cover. This methodical approach allows the bait to interact with the substrate, triggering feeding responses from bass that are holding in ambush positions. The versatility of the craw means it can be fished effectively in various environments, from thick grass to rocky points, making it a reliable choice for spring and early summer fishing. The key is to let the bait settle and move naturally, ensuring that the claws and legs create the necessary visual cues to provoke a strike.
>
> ### Building the setup
>
> Assembling a Texas rig begins with selecting the appropriate hook and weight. A strong offset wide-gap hook, typically sized between 3/0 and 5/0, is required to pierce the bulky body of the bait without impeding its movement. The hook point should be slightly buried into the plastic body to reduce snags while maintaining a secure hold. Thread the bullet weight onto the line first, then tie the line to the hook using a Palomar knot. This knot provides maximum strength and minimal bulk near the hook eye, which is essential for a clean presentation. Adding a small rubber peg or bobber stopper above the bullet weight helps keep the weight and bait in contact, reducing the chance of weeds getting tangled in the line. However, this modification can reduce bait action, so it is best used when fishing thick, mature grasses rather than younger, emergent vegetation.
>
> Once the line is tied, attach the soft plastic by pushing the nose of the bait to the hook eye and weight. Then, hook through the bottom rear and top of the bait. This method ensures that the claws remain free for natural swimming action, which is critical for the bait’s effectiveness. If you are using a creature bait as a trailer on a jig, ensure that the jig head is moistened before inserting the hook point to prevent tearing the soft plastic. Rotate the jig 180 degrees so that both the hook eye and point face the top of the tube, then press your fingers on both sides of the eye to push the line tie through the tube body. This alignment allows for snag-free rigging and a smooth presentation.
>
> To check that the bait runs true, cast the rig into open water and observe its fall. The bait should fall with a natural horizontal glide, with the legs and claws dangling freely. If the bait spirals or twists, adjust the hook placement or weight size to correct the presentation. In grassy areas, use a lighter weight to allow the bait to dance just above the grass, while in deeper water or current, a heavier weight will help maintain bottom contact. The goal is to create a presentation that mimics a natural crawfish, ensuring that the bait’s action is as realistic as possible to trigger strikes from bass.
>
> ### Choosing the gear
>
> Selecting the right gear is essential for controlling the rig and making effective hookups. A medium-heavy rod, typically between 7 and 7.5 feet, provides the necessary backbone for heavy cover and the ability to set the hook through the bulky body of the bait. Pair this with a low-profile baitcasting reel that features a solid drag, which is preferred for controlling the rig when casting and fighting bass in grass. The reel’s drag system allows you to manage the line tension during the fight, preventing the line from breaking under the stress of a large fish.
>
> Line selection plays a significant role in the bait’s action and the angler’s feel. Fluorocarbon line, such as 12-pound or 20-pound test, is suggested because its slow-sinking nature helps the bait’s action as it falls through the water column. This slow sink rate allows the claws and legs to dangle naturally, creating a more realistic presentation. In contrast, braid, with a test range of 50 to 65 pounds, offers greater sensitivity and strength, which is beneficial in heavy cover where hookups can be challenging. The choice between fluorocarbon and braid depends on the specific conditions and the angler’s preference for feel versus strength.
>
> Weight selection is critical for controlling the bait’s depth and fall rate. Tungsten bullet weights, ranging from 1/8 to 3/4 ounce, allow you to adjust the presentation based on current, depth, and cover. A lighter weight allows the bait to fall slowly, with the legs dangling, which is effective in clear water or when fishing younger grass. Heavier weights, such as 1/2 to 3/4 ounce, are used when bass are aggressive or when you need to get the bait down quickly in deeper water or current. The ability to adjust the weight size gives you precise control over the bait’s presentation, ensuring that it moves naturally and triggers strikes from bass holding in various types of cover.
>
> ### Working the bait
>
> The claws of a soft plastic craw provide the primary action, kicking and flapping as the bait moves through the water. When you fish a Texas rig, the goal is to let the bullet weight sink while the plastic glides slowly behind it, creating a natural horizontal drop rather than a tight spiral. Bass often strike during this initial fall, so you should pause the retrieve to let the bait settle. If no bite occurs, hop the weight along the bottom to make the creature dance. This movement is difficult to replicate with other techniques and triggers feeding responses from fish holding tight to cover. You can also drag the rig, especially if it is trailing a jig, to create a skirted effect that adds variation to your presentation.
>
> Controlling depth and fall rate depends on the weight you select. A lighter bullet weight allows the craw to fall slowly with its legs dangling, which is effective in clear water or when fish are less aggressive. Heavier weights, ranging from half to three-quarters of an ounce, get the bait down fast when bass are active or when you need to penetrate thick grass. Adding a small rubber peg above the weight keeps the rig together for easier grass penetration, though this reduces bait action. In younger emergent grasses, skip the peg to maintain increased movement and prevent reeling in too many weeds. As summer wanes and vegetation thickens, the peg may become necessary to reach the bottom.
>
> Reading bites requires close attention to the line tip, as bass often hold the bait without a hard pull. Subtle tugs are common, so keep your rod tip sensitive and ready to react. When a strike occurs, set the hook firmly but smoothly to pierce the bulky body of the bait. Using a wide-gap hook, sized between three and five, ensures you can secure the hold even if the hook point is slightly buried in the plastic. Reeling too fast prevents the craw from settling, causing it to swim unnaturally and lose its appeal. Instead, let the bait settle for a few seconds after each hop to mimic a resting crustacean. This cadence of movement and pause is key to convincing wary fish that the prey is vulnerable.
>
> ### Reading conditions
>
> Season plays a major role in where you fish a craw. During the prespawn period, bass are especially fond of crawfish, making this bait a perfect choice for spring. Focus on rocky areas, riprap, bridges, points, and bluff walls, where fish hold tight. As the water warms and the spawn approaches, the versatile craw remains effective, but you may need to adjust your presentation. In summer and fall, the bite often shifts to weed edges, with fish holding at depths between ten and twenty feet on natural northern lakes. The Texas rig is particularly effective in and around underwater vegetation during early summer, enticng bass holding tight to tree limbs in laydowns.
>
> Water clarity dictates the color you choose. In dirty or stained water, dark opaque colors like black and blue provide strong silhouettes against the murky background. Other effective options include black neon, June bug, and red shad. In cleaner water, green pumpkin with gold and purple accents work well. Green pumpkin, watermelon, or pumpkinseed colors are also recommended for clear-water situations. Matching the local crawfish and clarity is essential for success. The natural food most often imitated when fishing thick cover is the crayfish, so selecting a color that blends with the environment while still providing a visible profile is key.
>
> Temperature influences the depth and activity of the fish. While specific temperatures are not always recorded, bass are actively feeding pre-spawn, often in water between fifty and sixty degrees Fahrenheit. In these conditions, a craw on a wobble head reeled slowly around rocky points is effective. As the season progresses, the bite may become more reaction-oriented. An unweighted craw on a wide-gap hook retrieved briskly over matted grass can trigger strikes. Wind and light also affect visibility; in low light or stained conditions, darker colors become more prominent. Adjust your retrieve speed and depth based on how the fish are reacting to the bait's movement and the visual cues provided by the water.
>
> ### Cover and structure
>
> Craw baits excel in rocky areas, riprap, points, and bluff walls, especially during the prespawn season. These structures provide the hard bottom that bass prefer when holding tight to cover. The claws of the bait kick and flap as it moves over these surfaces, mimicking the defensive stance of a real crawfish. In summer and fall, the focus shifts to wood, grass, and docks. Laydowns, stumps, and docks are prime spots for pitching and skipping the bait, penetrating cover to reach fish hiding in the brush. The weedless design of a Texas rig allows it to slide cleanly through rocks, grass, and heavy cover, making it ideal for these environments.
>
> Approaching different cover types requires adjusting your rig and retrieve. For grass, a slender craw or creature with minimal appendages is best for punching through thick vegetation. A bobber stopper may be necessary to keep the rig together and reach the bottom. In open water, a longer leader of eighteen to twenty-four inches allows for a more natural presentation. When fishing grass, shorten the leader to reduce weeds and maintain control. For docks and stumps, a pitching jig dressed with craw trailers works well, especially when using a weight between one-half and three-quarters of an ounce. This setup ensures the combo sinks properly and triggers reaction bites.
>
> Some cover types may not suit the bait as well. Avoid using a bobber stopper when fishing younger, emergent grasses, as this reduces bait action and can lead to reeling in too many weeds. In these situations, a smaller bullet weight allows the bait to dance just above the grass, maintaining increased movement. If the water is too deep or the cover too sparse, a shaky-head craw may be more effective, though it is best in water deeper than ten feet over hard bottom. Skip areas where the bait cannot maintain bottom contact or where the cover is too thick for the rig to penetrate without excessive weeds. Focus on spots where the bait can move naturally and where bass are likely to hold, such as grass edges, submerged grass, and shallow grass.
>
> ### Mistakes and fixes
>
> Reeling too fast is a frequent error that prevents the craw from settling, causing it to swim unnaturally and lose its appeal. When the bait moves with a tight spiral instead of a natural horizontal glide, wary fish often ignore the presentation. To correct this, slow your retrieve significantly. Allow the weight to sink while the soft plastic glides slowly toward the bottom, ensuring the legs dangle and the claws kick freely. This natural fall is critical for triggering strikes, especially when bass are holding tight to cover. If the bait still feels stiff, check your hook size. Using a hook that is too small allows the bass to dislodge the bait before you can set the hook. A wide-gap hook, sized between 3/0 and 5/0, is required to pierce the bulky body of the bait securely. This size accommodates the bulk of the craw without impeding its leg movement, ensuring a secure hold even in aggressive feeding situations.
>
> Failing to let the bait drop naturally results in a vertical presentation that looks suspicious to wary fish. Many anglers lift the rod tip too high after a cast, causing the rig to stand upright rather than lay flat. This unnatural posture can spook fish near rock or wood. To fix this, keep your rod tip low and allow the line to run out freely. The bait should fall with a natural horizontal glide. Additionally, watch the line tip closely for subtle tugs, as bass often hold the bait without a hard pull. A sudden jerk can dislodge the hook if the fish is merely inspecting the claws. Instead, wait for a definitive movement before setting the hook. This patience ensures you connect with fish that are holding the bait in their mouths rather than those simply bumping it against cover.
>
> Another common mistake involves using a bobber stopper in younger, emergent grasses. This component keeps the weight and bait together, which reduces bait action. In thin vegetation, this restriction prevents the craw from dancing just above the grass, limiting its appeal. To correct this, avoid the stopper when fishing early season grass. Let the weight sink independently, allowing the soft plastic to glide slowly toward the bottom. As summer wanes and grass gets thicker, a bobber stopper may be necessary to get the bait through holes in the grass to the bottom. Adjust your rig based on the density of the vegetation. In thick mats, the stopper ensures the rig stays together for easier penetration, while in open water or thin grass, removing it maximizes the natural action of the claws and legs.
>
> ### Adjusting when it is not working
>
> When bites stop coming, the first adjustment should focus on weight selection to control the bait's fall rate. Selecting different bullet weight sizes allows the angler to control whether the bait sinks slowly or quickly to the bottom. If the water is clear and bass are wary, switch to a lighter weight, such as 1/8 ounce, to let the craw fall slowly with legs dangling. This slow descent often triggers strikes on the initial fall. Conversely, if bass are aggressive and holding deep, use a heavier weight, like 1/2 to 3/4 ounce, to get the craw down fast. Tungsten weights are ideal for this adjustment because their small profile reduces drag while maintaining bottom contact in moderate current.
>
> Next, adjust the size of the bait to match the forage. Creature baits typically range in size from 4 to 6 inches, with some 3-inch versions available for finesse fishing. If you are not getting bites, try a smaller 3-inch version to present a more subtle profile. This smaller size can be more appealing to bass that are selective or holding in thick cover. If the smaller bait is ignored, move to a larger 6-inch creature to provide more bulk and a stronger silhouette. The size of the bait should reflect the natural crawfish population in the area. Matching the size of the local forage increases the likelihood of a strike, as bass are trained to recognize specific prey sizes.
>
> Color selection is the next logical step, driven by water clarity. In dirty or muddy water, dark opaque colors like black and blue provide strong silhouettes against the murky background. These colors are recommended for stained to murky water because they offer high contrast. In cleaner water, switch to green pumpkin with gold and purple, or watermelon and pumpkinseed colors. These natural hues blend with the environment and appeal to bass that are feeding on local crawfish. If the water is tannic or tea-colored, stick with dark colors to maintain visibility. Adjusting the color to match the clarity ensures the bait remains visible to the fish while still appearing natural.
>
> Finally, adjust your speed and location. If the bait is not triggering strikes, change your retrieve style. Hopping the weight along the bottom causes the soft plastic to dance behind it, creating action that is hard to replicate with other techniques. This method is effective for triggering feeding responses in rocky areas. If hopping fails, try a steady retrieve to keep the bait crawling on the bottom. This steady motion works well for Carolina-rigged creatures from spring through fall. If the bait is still ignored, move to a new location. Bass often hold tight to rock, riprap, points, and bluff walls. Focus your efforts on these prespawn craw cover areas, as bass are especially fond of crawfish in these locations. Changing your location to match the preferred habitat of the fish is often the most effective final adjustment.
>
> ### Adapting it to stained, grassy and tannic waters
>
> In stained or tannic waters, visibility is reduced, which changes how bass perceive your bait. Dark opaque colors like black and blue are recommended for these conditions because they provide strong silhouettes against the murky background. These colors stand out in tea-colored water, making the craw easier for bass to locate. When fishing grass edges in stained water, the Texas rig is particularly effective. The weedless design slides cleanly through rocks, grass, and heavy cover, allowing you to present the bait directly to fish holding in the vegetation. The rig's ability to penetrate thick mats without snagging is crucial in these environments, where bass often hold tight to grass lines and wood.
>
> The choice of weight is critical in grassy, stained waters. Use the lightest bullet weight you can so the craw falls slowly with legs dangling. This slow fall is essential in stained water, where bass rely on movement and vibration to locate prey. A lighter weight, such as 1/8 ounce, allows the bait to glide naturally through the water column. In thicker grass, a bobber stopper may be necessary to keep the weight and bait together, ensuring the rig penetrates the vegetation. However, in younger, emergent grasses, avoid the stopper to maintain increased bait action. The natural movement of the claws and legs is what attracts bass in these low-visibility conditions. The bait should fall with a natural horizontal glide, mimicking a real crawfish moving through the water.
>
> Wood and laydowns are key targets in stained, grassy waters. Bass often hold tight to tree limbs and stumps in these environments, making the Texas rig an ideal choice. The rig's weedless design allows you to fish around laydowns without getting hung up on branches. Pitch the bait into the cover and let it settle. Bass often strike on the initial fall, but if not, hop the creature along the bottom next to cover. This hopping action creates bursts of movement that trigger strikes from wary fish. The claws of the craw provide most of the action, kicking and flapping as the bait moves. This natural movement is difficult to replicate with other techniques, making the craw a versatile choice for stained, grassy waters. Focus your efforts on grass edges, laydowns, and stumps, where bass are most likely to hold in these conditions.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Thread the hook point through the head first to keep the claws free for natural swimming action. *(judge: plausible)*
> - Bury the hook point slightly into the plastic body to reduce snags while maintaining a secure hold. *(judge: supported)*
> - Use a wide-gap hook to accommodate the bulk of the craw without impeding its leg movement. *(judge: plausible)*
> - Tie a Palomar knot to the loop end for maximum strength and minimal bulk near the hook eye. *(judge: plausible)*
> **Gear**
> - Select a 7 to 7.5 foot medium-heavy rod to provide the necessary backbone for heavy cover. *(judge: plausible)*
> - Add a 3/8 to 1/2 ounce tungsten weight to maintain bottom contact in moderate current without excessive drag. *(judge: supported)*
> **Retrieve**
> - Hop the bait off the bottom every few seconds to create a burst of movement that triggers strikes. *(judge: plausible)*
> - Let the bait settle for three to five seconds after each hop to mimic a resting crawfish. *(judge: plausible)*
> - Watch the line tip closely for subtle tugs, as bass often hold the bait without a hard pull. *(judge: plausible)*
> - Strip the line in short, sharp bursts to imitate the erratic escape path of a threatened crustacean. *(judge: plausible)*
> **Mistakes**
> - Reeling too fast prevents the craw from settling, causing it to swim unnaturally and lose its appeal. *(judge: plausible)*
> - Using a hook that is too small allows the bass to dislodge the bait before you can set the hook. *(judge: plausible)*
> - Failing to let the bait drop naturally results in a vertical presentation that looks suspicious to wary fish. *(judge: plausible)*
> **Conditions**
> - Craws excel in water temperatures between 50 and 60 degrees Fahrenheit when bass are actively feeding pre-spawn. *(judge: plausible)*
> - Stained water favors dark color craws because they provide strong silhouettes against the murky background. *(judge: supported)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Catalog baits for this technique (owned class, not yet inventoried)

- [[cat-gary-yamamoto-fat-baby-craw|Gary Yamamoto Fat Baby Craw]]
- [[cat-strike-king-rage-craw|Strike King Rage Craw]]
- [[cat-strike-king-rage-db-craw|Strike King Rage DB Craw]]
- [[cat-zoom-ultra-vibe-speed-craw|Zoom Ultra-Vibe Speed Craw]]
- [[cat-zoom-z-craw|Zoom Z-Craw]]

## Example baits (private reference photos)

> [!info]- Photos of catalog baits fished with this technique
> Retailer or maker thumbnails kept in a gitignored local folder; not republished. Each links to its catalog note.
>
> | | | |
> |---|---|---|
> | ![[cat-strike-king-rage-craw-01-green-pumpkin.webp\|140]]<br>[[cat-strike-king-rage-craw|Strike King Rage Craw]] | ![[cat-strike-king-rage-db-craw-01-bama-craw.webp\|140]]<br>[[cat-strike-king-rage-db-craw|Strike King Rage DB Craw]] |  |

## Waters with matching cited cover

- [[loc-lake-george|Lake George]] (cited cover: docks, grass-edges, riprap, rock, shallow-grass, submerged-grass)
- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: docks, grass-edges, laydowns, shallow-grass, stumps, submerged-grass)
- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: docks, grass-edges, laydowns, shallow-grass, stumps, submerged-grass)
- [[loc-lower-st-johns-river|Lower St. Johns River (Jacksonville to Palatka)]] (cited cover: docks, grass-edges, riprap, rock, shallow-grass, submerged-grass)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: docks, grass-edges, laydowns, shallow-grass, stumps, submerged-grass)
- [[loc-rodman-reservoir|Rodman Reservoir and the Ocklawaha River]] (cited cover: grass-edges, laydowns, shallow-grass, stumps, submerged-grass)
- [[loc-doctors-lake|Doctors Lake]] (cited cover: docks, grass-edges, shallow-grass, submerged-grass)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: docks, grass-edges, shallow-grass, submerged-grass)

## Field protocols (AI-generated)

- [[proto-crawfish-imitation|Crawfish Imitation protocols]]

## Related techniques

- [[tech-football-jig|Football Jig]]
- [[tech-flipping|Flipping]]
- [[tech-pitching|Pitching]]
- [[tech-jig-trailers|Jig Trailer Pairing]]
- [[tech-texas-rig|Texas Rig]]
- [[tech-punching|Punching]]
- [[tech-creature-baits|Creature Baits]]
- [[tech-tubes|Tube Baits]]

> [!attention]- Not found / dropped
> - north florida use (no source found)
> - temperature ranges
> - bassmaster craw how-to (404/not found)
> - UF/IFAS or FWC craw forage page (not found)

> [!methodology-and-sources]- Sources
> - Bass Pro Shops 1Source: A Guide to Soft Baits That Bass Love: https://1source.basspro.com/news-tips/fishing-tackle/5090/guide-soft-baits-bass-love (quality: medium)
> - MS Sportsman: In awe of the craw - Bass pros tips for fishing with craws (Bassmaster/FLW pros): https://www.ms-sportsman.com/content/in-awe-of-the-craw-bass-pros-tips-for-fishing-with-craws/ (quality: medium)
> - Mystery Tackle Box: The 5 Best Ways To Rig A Soft Plastic Craw: https://mysterytacklebox.com/blogs/fish-tales/rigging-soft-plastic-craws (quality: low)
> - Mystery Tackle Box: Fishing Soft Plastic Craws During The Prespawn: https://mysterytacklebox.com/blogs/fish-tales/crawfish-spring (quality: low)
> - Sports Illustrated Outdoors: Texas-rigged soft plastics on the weedline: https://www.si.com/onsi/fishing/bass-fishing/texas-rigged-soft-plastic-lure-weedline-summer-bass-fishing (quality: medium)
> - Tackle Warehouse: How-To Rig A Carolina Rig: https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-carolina-rig-for-bass-fishing.html (quality: high)
> - Tackle Warehouse: Flipping and Pitching guide: https://www.tacklewarehouse.com/guides/flippitch.html (quality: high)
> - www.outdoorlife.com: https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/ (quality: medium)
> - mysterytacklebox.com: https://mysterytacklebox.com/blogs/fish-tales/creature-baits-101-how-to-fish-creatures-craws-and-bugs (quality: medium)
> - www.tacklewarehouse.com: https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-stupid-style-tube-for-bass-fishing.html (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-football-jig|Football Jig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-flipping|Flipping]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-creature-craw-small-baits|Creature, Craw and Small Baits]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

