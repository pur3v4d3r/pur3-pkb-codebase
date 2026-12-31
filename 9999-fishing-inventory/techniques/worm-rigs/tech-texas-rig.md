---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/worm-rigs
- fishing/bass
- fishing/soft-plastic
aliases:
- Texas Rig
- Texas-rigged worm
- T-rig
- Texas-rigged plastic
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-worm-rigs]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-flipping]]'
- '[[tech-pitching]]'
- '[[tech-punching]]'
technique_slug: texas-rig
family: worm-rigs
flagship: true
seasons:
- pre-spawn
- spawn
- post-spawn
- summer
clarities:
- clear
- stained
- tannic
depth_min_ft: 0
depth_max_ft: 10
cover:
- wood
- stumps
- shallow-grass
- submerged-grass
- lily-pads
- docks
forage:
- crawfish
- bluegill
target_species:
- largemouth bass
bait_classes:
- plastic-worm
- bullet-weight
model_categories:
- soft-plastic
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 148
ai_claim_count: 15
source_count: 21
filter_season: pre-spawn
filter_clarity: clear
---
# Texas Rig

> [!abstract] Overview
> The Texas rig is a bullet weight pegged or sliding ahead of an offset/EWG worm hook, with a soft plastic rigged weedless so the hook point is buried. It is used mainly around cover in shallow to moderate water, pitched or flipped and then dragged and hopped through cover, with heavier weights for deeper water or thick vegetation.
> Part of [[moc-technique-worm-rigs|the Worm Rigs family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Texas Rig]
[**Family**:: Worm Rigs]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 148]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-spawn|spawn]], [[moc-season-post-spawn|post-spawn]], [[moc-season-summer|summer]]
> - water: clear, stained, tannic
> - depth: 0 to 10 ft
> - cover: wood, stumps, shallow-grass, submerged-grass, lily-pads, docks
> - forage: crawfish, bluegill

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ● spawn ● post-spawn ● summer ○    │
│               fall ○ winter                                  │
│ Water         ● tannic ● stained ○ muddy ● clear             │
│ Cover         wood, stumps, shallow-grass, submerged-grass,  │
│               lily-pads, docks                               │
│ Forage        crawfish, bluegill                             │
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
  Q -->|"Bass follow rig but hesitate to strike"| A0["Stop the drag to let the bait sit, compelling the bass to eat it."]
  Q -->|"Fishing shallow cover with long casts"| A1["Convert casts to short pitches to catch fish effectively."]
  Q -->|"Bass are hesitant to bite"| A2["Add variation with short quick pops or sweeping the rod."]
  Q -->|"Fishing in thick vegetation"| A3["Drag the Texas-rigged worm slowly across the bottom."]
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

- A Texas rig is made of a bullet weight, a worm hook and a soft plastic. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/bass-fishing/texas-rig-fishing-bass)
- The bullet shape lets the weight and weedless-rigged point slide through cover. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/bass-fishing/texas-rig-fishing-bass)
- Most anglers peg the weight to the bait in heavy cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Pegging is done by sliding a bobber stop onto the line behind the weight. [mossyoak.com](https://www.mossyoak.com/node/8361)
- Rigging the plastic straight and weedless is the hardest part of building the rig. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Skip the bobber stop pegging in young, emergent grass. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- The standard Texas rig consists of a bullet weight and an EWG hook with a soft plastic rigged onto the hook to make it weedless. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- In thick grass, adding a small rubber peg or bobber stopper above the bullet weight helps keep the weight and bait in contact to reduce weeds on the line. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- To rig the Texas hook, thread the bullet weight onto the line and then tie the line to the hook using a Palomar knot. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Placing a bobber stopper above the bullet weight keeps the rig together for easier passage through grass holes but reduces bait action. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- A bobber stopper is not recommended for younger, emergent grasses because it reduces bait action and increases weed retention. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- A streamlined bait with a bobber stopper and heavier weight allows the rig to reach the bottom in thick grass where bass ambush. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- To rig the Texas hook, thread the bullet weight onto the line and then tie the line to the hook using a Palomar knot. [outdoorlife.com](https://www.outdoorlife.com/fishing/texas-rig-explained)
- Offset-shank worm hooks are recommended for thinner baits like finesse worms and lizards. [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass)
- Extra Wide Gap hooks are better suited for creature baits and other thicker lures. [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass)
- Straight shank hooks are effective when flipping and pitching Texas rigs. [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass)
- The hook point should be inserted through the bait's nose and out the bottom to cover the eye and knot. [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass)
- Pinch the bait's midsection and bend it slightly to ensure the bait lies straight after threading the hook. [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass)
- Slip the hook point just under the skin of the bait's back to make the rig weedless. [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass)
- The Texas rig consists of a hook, a bullet-shaped worm weight, and a soft-plastic bait. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- A pegged weight allows the entire presentation to penetrate cover as one unit, preventing the weight from slipping through and leaving the lure behind. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- A peg or bobber stop should be added to keep the weight pinned close to the bait when fishing heavy cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-texas-rig.html)
- The hook is attached to the line using a connection knot such as the Palomar Knot. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-texas-rig.html)
- Offset Round Bend Hooks are best paired with finesse worms and slim profiled baits. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-texas-rig.html)
- EWG style hooks should be used when fishing with magnum worms, creature baits, and other thick-bodied lures. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-texas-rig.html)
- Heavy Wire Straight Shank Hooks are recommended for heavy cover or thick matted vegetation to handle entrenched bass. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-texas-rig.html)
- The hook point is run through the base of the bait and brought back out about 1/4 of an inch on the underside. (1/4 inch) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-texas-rig.html)
- For offset hooks, the point is passed through the body and the bait is straightened until the point lays flush against the plastic. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-texas-rig.html)
- Soft plastic worms, craws, creature baits, tubes, lizards, and flukes are all suitable for Texas rigs. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-texas-rig.html)
- Pegging the weight near the lure is essential for flipping and punching through cover, while leaving it unpegged allows for a slower fall. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-texas-rig.html)
- The rig is built by feeding the top of a soft plastic lure through and over the eye of a wide gap or offset worm hook. [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- To make the lure weedless, poke the tip of the hook back through the worm or creature bait. [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- A snell knot is used to attach a very stout 3/0 or 4/0 flipping hook to the line. (3/0 or 4/0 hook size) [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- The recommended hook size for this presentation is a 4/0 hook. (4/0 hook size) [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- The Texas rig is a weedless setup designed for fishing in heavy plant cover. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- A Senko soft plastic is rigged on a light 1/4-ounce Texas rig for fishing shallow areas. (0.25 ounce) [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- The angler used a Texas-rigged Missile Baits Quiver Worm with a 1/4-ounce weight. (1/4 ounce) [develop.bassmaster.com](https://develop.bassmaster.com/elite/news/my-finest-hour-crews-patience-leads-to-st-johns-win)
- A 5-inch NetBait Salt Lick was rigged on a 5/0 wide gap hook with a 5/16 tungsten weight. (5 inch) [develop.bassmaster.com](https://develop.bassmaster.com/slideshow/top-lures-at-st-johns-2019)

> [!evidence]- Source wording (verbatim, verified against the page)
> - A Texas rig consists of a bullet weight, a worm hook, and a soft-plastic lure. (fieldandstream.com)
> - These bullet-shaped weights help make the rig weedless, as the point slides through and over cover. (fieldandstream.com)
> - most anglers will add a peg to keep the weight connected to the bait in heavy-cover situations. (tacklewarehouse.com)
> - Slide the weight down and then the Bobber Stop to peg the weight. (mossyoak.com)
> - The hardest part will be rigging your soft plastic straight and weedless on the hook. (outdoorlife.com)
> - I wouldn’t recommend using a bobber stopper when you’re fishing younger, emergent grasses. (outdoorlife.com)
> - The standard Texas rig consists of a bullet weight and an EWG hook with a soft plastic rigged onto the hook to make it weedless. (outdoorlife.com)
> - In thicker grass, sometimes it can help to add a small rubber peg, also known as a bobber stopper, on the line above the bullet weight to keep the weight and bait in contact to reduce the amount of weeds that could get stuck on your line. (outdoorlife.com)
> - Step 3: Thread your bullet weight onto your line. Then, using a Palomar knot , tie your line to the Texas rig hook. (outdoorlife.com)
> - Putting a bobber stopper above your bullet weight can keep the entire rig together, allowing it to slip in and out of holes in the grass more easily. The downside is that you don’t get nearly as much action from your soft plastic. (outdoorlife.com)
> - I wouldn’t recommend using a bobber stopper when you’re fishing younger, emergent grasses. You’ll see much more benefit having the increased action in your bait and you shouldn’t reel back too many weeds. (outdoorlife.com)
> - This streamlined bait paired with a bobber stopper and heavier bullet weight allows the Texas rig to slip through thicker grass and find its way to the bottom where hungry bass are waiting to ambush. (outdoorlife.com)
> - Thread your bullet weight onto your line. Then, using a Palomar knot , tie your line to the Texas rig hook. (outdoorlife.com)
> - Offset-shank worm hooks are the gold standard for this technique when fishing with thinner baits, like finesse worms and lizards. (fieldandstream.com)
> - Extra Wide Gap (EWG) hooks work better with creature baits and other thicker lures. (fieldandstream.com)
> - Finally, straight shank hooks work really well when flipping and pitching Texas rigs. (fieldandstream.com)
> - Run the hook point through the nose of the soft-plastic bait and out of the bottom of it. You want to insert the point just far enough so the section of bait you passed through will cover the hook eye and knot once you slide the bait in place. (fieldandstream.com)
> - Pinch the midsection of the soft-plastic bait and put a slight bend in its back as you run the hook point through its midsection. Done correctly, the bait should lie straight. (fieldandstream.com)
> - Once the bait is lying straight, slip the point just under the skin of the back of your bait to make the rig weedless. (fieldandstream.com)
> - The magic of the Texas rig lies in its simplicity, as it is only comprised of a hook, a bullet-shaped worm weight (either pegged or unpegged), and a soft-plastic bait. (tacklewarehouse.com)
> - Having your weight and lure pinned together allows the entire presentation to penetrate the cover as one unit, as opposed to an un-pegged Texas rig where the weight may slip through and leave your lure behind. (tacklewarehouse.com)
> - If you will be targeting fish concealed in heavy cover, it is best to add a peg or bobber stop which will keep your weight pinned close to your bait (tacklewarehouse.com)
> - From here it is time to tie on your hook using your preferred connection knot, such as the Palomar Knot. (tacklewarehouse.com)
> - An Offset Round Bend Hook is best paired with finesse worms and other slim profiled baits, while an EWG style hook should be utilized if fishing with magnum worms (tacklewarehouse.com)
> - while an EWG style hook should be utilized if fishing with magnum worms, creature baits, and other thick bodied lures. (tacklewarehouse.com)
> - if you are faced with heavy cover or thick matted vegetation, it is best to tie on a Heavy Wire Straight Shank Hook that is better suited for yanking grumpy bass (tacklewarehouse.com)
> - Run your hook’s point through the base of your bait and bring the point back out about 1/4 of an inch on the underside of the lure. (tacklewarehouse.com)
> - If using an Offset Hook, you will guide the hook’s point through the body and then straighten your bait until the point lays flush against the plastic. (tacklewarehouse.com)
> - Soft plastic worms, craws, creature baits, tubes, lizards, and flukes are all great for Texas rigs. (tacklewarehouse.com)
> - No peg is needed when Texas-Rigging if you are trying to take advantage of the slow and enticing fall that's created when the weight and lure separate, but if you're flipping and punching, pegging the weight near your lure is essential so it penetrates through cover. (tacklewarehouse.com)
> - Using a wide gap or offset worm hook, feed the top of your lure through and over the eye of your hook. Simply turn your lure and hook through the back side. (dwr.virginia.gov)
> - By poking the tip of your hook back through your worm or creature bait, you can ensure that weeds and algae won’t impact the action of your lure or interfere with your hookset. (dwr.virginia.gov)
> - Next you will want to use a snell knot to attach a very stout 3/0 or 4/0 flipping hook (myfwc.com)
> - I use a 4/0 hook and 20-pound big-game line, with the hook below the lateral line near the bait’s tail. (myfwc.com)
> - A weedless "Texas- or Carolina-rigged" worm is effective for fishing Florida lakes with heavy plant cover. (myfwc.com)
> - Rigging a Senko on a light, ¼-ounce Texas rig and fishing it through shallow areas can be extremely effective. (fieldandstream.com)
> - I pitched a Texas-rigged Missile Baits Quiver Worm with a 1/4-ounce weight and when I engaged my reel, my line was heading out toward the ocean. (develop.bassmaster.com)
> - A Texas rigged 5-inch NetBait Salt Lick rigged to 5/0 wide gap hook and 5/16 tungsten weight was another choice. (develop.bassmaster.com)

## Gear and specs

- Typical weight range is 1/4 to 3/8 oz. (0.25-0.375 oz) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Heavier weights near 1/2 oz suit deeper water and heavier cover. (0.5 oz) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Outdoor Life gives a wider 1/8 to 1/2 oz lead or tungsten bullet weight range. (0.125-0.5 oz) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Use the lightest weight that gets the job done. [mossyoak.com](https://www.mossyoak.com/node/8361)
- Best hook size is usually 3/0 or 4/0 offset or EWG worm hook. (3/0-4/0 hook size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Straight-shank hooks work well for flipping and pitching Texas rigs. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/bass-fishing/texas-rig-fishing-bass)
- Fluorocarbon 12-20 lb is typical. (12-20 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Rod is a 7' to 7'6" medium-heavy to heavy casting rod. (7-7.5 ft) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- A high-speed (8:1) baitcaster suits pitching and flipping in brush and cover. (8:1 gear ratio) [mossyoak.com](https://www.mossyoak.com/node/8361)
- A typical Texas rig hook size is 2/0 or 3/0 EWG. (2/0 or 3/0 hook size) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Typical bullet weights for a Texas rig range from 1/8-ounce to 1/2-ounce, made of lead or tungsten. (1/8 to 1/2 ounce) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Recommended soft plastics for the Texas rig include stick baits, ribbontail worms, creature baits, and crawfish imitators. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Using a soft plastic with flapping claws allows the Texas rig to be fished similarly to a swim jig. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- A low-profile baitcasting reel with a solid drag is preferred for better control when casting and fighting bass in grass. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- A 7-inch soft plastic worm is effective in younger emergent grasses, where its tail action drives bass to strike. (7 inch) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Bullet weights between 1/8 ounce and 1/2 ounce are typically used for Texas rigs to match various fishing situations. (1/8 to 1/2 ounce) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- 12-pound fluorocarbon line is recommended for Texas rigs because its slow-sinking nature enhances the bait's action as it falls. (12 pound) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- A casting reel with a gear ratio of 6:1 to 7:1 or faster is recommended for this technique. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- A 70- or 150-size reel is a good choice because it fits in the palm and allows fingers to stay in contact with the line for bite detection. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- For fishing around thick cover, a lighter-powered flipping stick is recommended for the Texas rig. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Fluorocarbon line with a test strength between 12 and 20 pounds is recommended for most Texas rig applications. (12-20 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Lighter weights around 1/8 oz or weightless setups are better for shallow water and providing a slower sink rate. (1/8oz oz) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Anglers typically use lead or tungsten bullet weights ranging from 1/8 to 1-1/2 ounces depending on vegetation density. (1-1/2 oz) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-texas-rig.html)
- Tungsten weights are more compact and provide increased sensitivity compared to lead weights. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-texas-rig.html)
- A 1/4 or 3/8 ounce bullet weight is ideal for fishing shallow water with a slower rate of fall. (1/4 or 3/8 oz) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-texas-rig.html)
- For shallow waters between one and five feet deep, use a bullet weight ranging from one-sixteenth to one-eighth ounce. (1/16-1/8 ounce) [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- For waters ten feet deep or deeper, use bullet weights starting at one-quarter ounce or heavier. (1/4+ ounce) [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- A bobber stop placed above the free-sliding bullet weight keeps the weight in a fixed position when fishing heavy cover. [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- Using an ultralight combo or sensitive rod helps feel the bottom and react better to bumps and bites. [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- A high-speed reel with a 7:1 gear ratio is necessary to gather line quickly when punching mats. (7:1 gear ratio) [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Anglers should use 65-pound braided line or stronger for punching grass mats. (65 pound) [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- A heavy tungsten weight of 1 to 2 ounces is used and pegged to the line with a bobber stopper. (1 to 2 ounces) [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Dark colored soft plastics like June bugs are recommended for heavy cover in Florida. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Tapered worm weights ranging from 1/8 ounce to 1 ounce are used with this rig. (1/8 to 1 ounce) [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- A seedless worm like the Zoom Speed Worm is used with a 1/16th-ounce bullet weight at the nose. (0.0625 ounce) [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- A 1-ounce weight is recommended for punching through matted vegetation with a straight shank hook and soft plastic. (1 ounce) [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- A 6/0 EWG hook is specified for rigging the Gambler Big EZ Swimbait in Copperfield. (6 0) [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- A 1/2-ounce Z-Man ChatterBait in green pumpkin is recommended with a Reaction Innovations Skinny Dipper trailer. (0.5 ounce) [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Anglers used Texas-rigged soft plastics including creatures, craws, straight tail worms, and stick baits. [si.com](https://www.si.com/onsi/fishing/bass-fishing/st-johns-river-florida-bass-fishing-report-best-baits-tactics)
- A 5/16 ounce weight was used on a Texas-rigged stick bait by a tournament angler. (5/16 ounce) [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)
- A 1/4 ounce weight was used on a Texas-rigged craw by one competitor. (1/4 ounce) [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)
- A 1/8 ounce bullet weight was used on a Texas-rigged Stank Bug Craw. (1/8 ounce) [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)
- A 1 ounce punch weight was used on a Texas-rigged Yamamoto Flappin’ Hog. (1 ounce) [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Typically 1/4 oz to 3/8oz is a good weight range when fishing a Texas rig. (tacklewarehouse.com)
> - Heavier weights around 1/2oz are better for deeper water and heavier cover. (tacklewarehouse.com)
> - Typically a lead or tungsten bullet weight from ⅛-ounce to ½-ounce. (outdoorlife.com)
> - As a general rule, you will want to use the lightest bullet weight you can get away with. (mossyoak.com)
> - Usually the best hook size is a 3/0 or 4/0 offset or EWG (extra wide gap) worm hook. (tacklewarehouse.com)
> - straight shank hooks work really well when flipping and pitching Texas rigs. (fieldandstream.com)
> - For most applications, fluorocarbon lines ranging from 12- to 20-lb test offer the near invisibility (tacklewarehouse.com)
> - Look for a casting rod in the 7’ – 7’6” range with a medium-heavy to heavy power (tacklewarehouse.com)
> - A bait-caster with an 8:1 gear ratio is a great choice for pitching and flipping in brush and other types of cover. (mossyoak.com)
> - Step 1: Select your Texas rig hook. Typically, a 2/0 or 3/0 EWG hook. (outdoorlife.com)
> - Step 2: Select your bullet weight. Typically a lead or tungsten bullet weight from ⅛-ounce to ½-ounce. (outdoorlife.com)
> - I recommend using a stick bait, a ribbontail worm, a creature bait, or a crawfish imitator. (outdoorlife.com)
> - If jigging or dragging aren’t getting it done, throwing on a soft plastic with flapping claws also allows you to fish a Texas rig similarly to how you’d fish a swim jig. (outdoorlife.com)
> - As for the baitcasting reel, I prefer a low-profile reel with a solid drag. The low-profile reel gives me even more control when I’m casting or pitching the Texas rig in and around the grass. (outdoorlife.com)
> - When fishing in younger, emergent grasses, I tend to rig up a 7-inch Berkley PowerBait Power Worm . The action in the tail is unbeatable, and when I put on a smaller bullet weight, this worm dances through the water column just above the grass and drives bass nuts. (outdoorlife.com)
> - Typically, I stay within ⅛-ounce to ½-ounce for my bullet weights. (outdoorlife.com)
> - look no further than 12-pound Sunline Super FC Sniper Fluorocarbon Line . The fluorocarbon line will be the best option for your Texas rig as the line is slow sinking in and of itself, helping the action of your bait as it falls through the water column. (outdoorlife.com)
> - Generally speaking, almost any casting reel with a 6:1 to 7:1 gear ratio or faster will set you up for success here. (tacklewarehouse.com)
> - As far as size is concerned, a 70- or 150-size reel makes a great choice and easily fits in the palm of your hand, allowing you to keep your fingers in direct contact with the rod blank and/or your line to help detect subtle bites. (tacklewarehouse.com)
> - If you’re fishing around thick cover, a lighter-powered flipping stick should check all of the boxes for a Texas-rig rod. (tacklewarehouse.com)
> - For most applications, fluorocarbon lines ranging from 12- to 20-lb test offer the near invisibility, abrasion resistance, and minimal stretch that Texas rigs require. (tacklewarehouse.com)
> - Lighter weights around 1/8oz or fishing a weightless Texas Rig are better for shallow water and providing a slower sink rate. (tacklewarehouse.com)
> - Most anglers will opt for a lead or tungsten bullet weight anywhere from 1/8 to 1-1/2oz depending on the severity of your water’s vegetation. (tacklewarehouse.com)
> - Tungsten is more compact and provides increased sensitivity, however lead’s more budget friendly pricing can sometimes outweigh tungsten’s benefits. (tacklewarehouse.com)
> - A 1/4 or 3/8oz bullet weight is ideal for fishing shallow water and a slower rate of fall, while 3/8oz to 1-1/2oz bullet weights may be needed to fish deeper water or penetrate thick cover. (tacklewarehouse.com)
> - For shallow waters (1 to 5 feet), I recommend a 1/16-ounce to 1/8-ounce bullet weight, which helps create a slow-falling lure. (dwr.virginia.gov)
> - Deeper waters (10 feet and deeper) may require weights ranging from 1/4-ounce and heavier. (dwr.virginia.gov)
> - Additionally, using a bobber stop above the free-sliding bullet weight will keep it in a fixed position, which can be useful when fishing heavy cover such as thick brush or grassy banks. (dwr.virginia.gov)
> - Using an ultralight combo or sensitive rod can help you really feel out the bottom of the water and react better to bumps and bites. (dwr.virginia.gov)
> - A high speed 7:1 Bass Pro Shops Pro Qualifier Reel or something similar is necessary to gather in line quickly (myfwc.com)
> - and use 65-pound braided line or stronger. (myfwc.com)
> - You will want to start with a heavy tungsten weight of 1 to 2 ounces, which needs to be pegged to the line using a bobber stopper (myfwc.com)
> - June bug and other dark colored soft plastics are usually the ticket in heavy cover in Florida. (myfwc.com)
> - be sure to have both light and dark colors available, as well as several sizes of tapered worm weights from 1/8 to ounce. (myfwc.com)
> - rig a seedless worm like the Zoom Speed Worm with a 1/16th-ounce bullet weight at the nose (fieldandstream.com)
> - punching through mats with a 1-ounce (or even heavier) weight trailed by a straight shank hook and a soft plastic creature bait (fieldandstream.com)
> - Gambler Big EZ Swimbait in Copperfield on 6/0 EWG Hook (fieldandstream.com)
> - ½-ounce Z-Man ChatterBait in green pumpkin with Reaction Innovations Skinny Dipper trailer in Houdini (fieldandstream.com)
> - Texas rigged flipping baits, including creatures, craws, straight tail worms, and stick baits, for their top 10 finishes. (si.com)
> - Whitaker also listed a Texas-rigged stick bait with a 5/16 ounce weight as his other key lure. (si.com)
> - to his craw with a 1/4-ounce weight, to LeHew’s Stank Bug Craw with 1/8-ounce bullet (si.com)
> - to LeHew’s Stank Bug Craw with 1/8-ounce bullet, to Brock Mosley’s Yamamoto Flappin’ Hog with a 1-ounce punch weight. (si.com)
> - to Brock Mosley’s Yamamoto Flappin’ Hog with a 1-ounce punch weight. (si.com)

## Retrieve and presentation

- Pitch or cast and work through cover by dragging and hopping it. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/bass-fishing/texas-rig-fishing-bass)
- The weight clicking along the bottom draws bass to follow the rig. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Hopping/jigging the rig is one pro's favorite presentation. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- A slow retrieve makes the presentation appealing. [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- Selecting different bullet weight sizes allows the angler to control the bait's fall rate, making it sink slowly or quickly to the bottom. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Without a bobber stopper, the weight sinks to the bottom while the soft plastic glides slowly behind it, creating enticing action. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Hopping the weight along the bottom causes the soft plastic to dance behind it, creating action that is difficult to replicate with other techniques. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Jigging the rig involves sinking it into cover, lifting it out, dropping it back down, and repeating the cycle to trigger feeding responses. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Bass typically follow a slowly dragged rig and strike when the angler stops the drag, feeling compelled to eat the bait. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Using a smaller bullet weight allows a soft plastic worm to dance through the water column just above the grass. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Anglers can work the rig by pitching, flipping, skipping, casting and dragging along the bottom, or hopping it up and down. [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass)
- For shallow cover, anglers should convert casts to short pitches to catch fish effectively. [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass)
- A pegged weight makes the rig more reactive because the entire assembly moves together when action is imparted with the rod tip. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Without a peg, the weight and lure separate as the lure sinks toward the bottom, creating a slower descent. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- When you feel a bite, reel down while lowering the rod tip to remove slack before lifting to hook the fish. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Fish the rig with a slow retrieve, working parallel to the bank or under overhangs to target stacked-up bass. [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- Add variation to the presentation by using short quick pops or sweeping the rod and picking up slack to draw out hesitant fish. [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- Reel in slightly before setting the hook to add tension on the line, which is critical for pulling the hook out of the lure and into the fish. [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- The rig is worked slowly along the bottom or through cover by raising the rod tip and letting the worm sink. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Anglers should keep the line tight to feel the bass tap the worm lightly one or two times. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- A Texas-rigged worm should be dragged slowly across the bottom when fishing in thick vegetation. [bassonline.com](https://bassonline.com/successful-fall-bass-fishing-florida/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Pitch or cast a Texas rig out, work it through the cover by dragging and hopping it along, and get ready for a thump. (fieldandstream.com)
> - As the bullet weight clinks and clacks along the bottom, bass will key in on your rig and follow it. (outdoorlife.com)
> - My favorite way to work a Texas rig is jigging it. (outdoorlife.com)
> - Working your line back slowly helps create a presentation that is appealing to fish. (dwr.virginia.gov)
> - With the ability to select any size bullet weight, you have all of the power to have your soft plastic slowly sink through the water column, or have it rocket to the bottom. (outdoorlife.com)
> - Without a bobber stopper, on a slack line, your bullet weight will sink to the bottom, but your soft plastic will slowly glide towards the bottom while enticing hungry bass into biting. (outdoorlife.com)
> - As you hop the weight along, the soft plastic will dance behind it, leaving space between the weight and the bait, causing action in the soft plastic that’s hard to replicate using any other technique. (outdoorlife.com)
> - My favorite way to work a Texas rig is jigging it. In the same way I would work a football jig in and around cover, allowing the bait to sink down into the cover and then lifting it out, dropping it back down in, and repeating that cycle seems to trigger their predatory feeding response. (outdoorlife.com)
> - As the bass is following the slow moving rig they’re looking for an opportunity to strike, but once you stop the drag, they’ll suddenly be right on top of the bait and feel like they have to eat it. (outdoorlife.com)
> - when I put on a smaller bullet weight, this worm dances through the water column just above the grass and drives bass nuts. (outdoorlife.com)
> - You can pitch it, flip it, or skip it. You can also cast it, and then drag the rig along the bottom or hop it up and down. (fieldandstream.com)
> - Around the shallow cover, convert those casts to short pitches, and you’ll be catching fish on a Texas rig in no time. (fieldandstream.com)
> - A pegged weight also makes your Texas rig more reactive, as the entire rig moves together when you impart action with the rod tip. (tacklewarehouse.com)
> - When not using a peg, the Texas rig and weight create separation as the lure sinks towards the lake bottom with a slow descent. (tacklewarehouse.com)
> - When you feel a bite reel down as you lower your rod tip, once you have reeled out all the slack in your line, quickly lift the rod tip to drive the hook through the fish’s mouth, ensuring a solid hookset. (tacklewarehouse.com)
> - The Texas rig is best fished using a slow retrieve. Try fishing parallel to the bank, or casting on structures or under overhangs to target areas where bass might be stacked up. (dwr.virginia.gov)
> - However, don’t be afraid to add some twitches or pops to draw out any bass that may be hesitant to bite. Let the fish dictate your retrieval—motions such as short quick pops or sweeping your rod then picking up the slack are other ways of adding variation to your lure’s presentation. (dwr.virginia.gov)
> - Once you finally hook into the bass you’ve been targeting, make sure to reel in slightly before setting the hook to add tension on the line. Your hookset is what will bring that hook back out of your lure and into the fish, so keeping tension is critical. (dwr.virginia.gov)
> - Most plastic worms are worked slowly along the bottom or through cover by raising the rod tip a few feet, then allowing the worm to sink. (myfwc.com)
> - The line should be kept fairly tight to feel the strike. Typically an angler will feel the bass "tap" the worm once or twice lightly. (myfwc.com)
> - A Texas-rigged worm is effective in thick vegetation and should be dragged slowly across the bottom. (bassonline.com)

## Common mistakes

- Hookset depends on keeping line tension. [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- Expect to lose some fish in grass. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Using a lighter action rod when fishing in heavier grass is a mistake, as a heavier action rod is a safer bet for control. [outdoorlife.com](https://www.outdoorlife.com/fishing/texas-rig-explained)
- Short bites can be reduced by trimming the bait or removing appendages to improve the hookup ratio, especially with large creature baits. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Avoid using a weight that is too heavy, as it will drag the bottom and risk getting snagged. [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Your hookset is what will bring that hook back out of your lure and into the fish, so keeping tension is critical. (dwr.virginia.gov)
> - As you fish in and around grass, you’ll learn that losing fish in the grass is just a part of the game. (outdoorlife.com)
> - But, if you plan to fish in heavier grass, a heavier action rod will always be a safer bet. (outdoorlife.com)
> - When you are plagued by short bites, try trimming your bait down or removing some appendages to boost your hookup ratio, especially if you’re using a large creature bait. (tacklewarehouse.com)
> - If the weight is too heavy, the lure will drag the bottom and risk getting snagged; conversely, a weight that is too light may not reach the depth you are targeting. (dwr.virginia.gov)

## Conditions: season, clarity, depth, temperature

- Mainly fished around cover in under 10 ft of water. (10 ft) [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/bass-fishing/texas-rig-fishing-bass)
- Craw/bluegill patterns get more effective in spring as fish move up to spawn. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Deeper water (10 ft+) may call for 1/4 oz and heavier. (10 ft) [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- The Texas rig is particularly effective in and around underwater vegetation or in laydowns along the bank. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- The Texas rig is described as a best option for early summer bass action. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Grass lines located in 8 to 15 feet of water are ideal locations for ambushing prey and hiding from other predatory fish. (8 to 15 feet) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Creature baits are effective around laydowns in early summer when bass are holding tight to tree limbs. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/)
- Creature baits like the Zoom Baby Brush Hog are effective for targeting bass holding tight to laydowns during early summer. [outdoorlife.com](https://www.outdoorlife.com/fishing/texas-rig-explained)
- The rig is effective for finesse fishing in 10 to 15 feet of water around submerged cover like brush piles and rock. (10-15 feet) [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass)
- The Texas rig works year-round in various depths and around all sorts of cover, including open water. [fieldandstream.com](https://www.fieldandstream.com/fishing/texas-rig-fishing-bass)
- Fluorocarbon line is particularly useful in clear water conditions due to its low visibility. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Braided mainline is recommended when fishing during the spawn or targeting bass in shallow cover to aid in extraction. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Anglers generally use pegged weights for heavy cover and un-pegged rigs for finesse approaches in open water. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Craw and bluegill patterns become increasingly effective during spring as fish move up to spawn. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Bright colors like white, chartreuse, and merthiolate are effective for bedding fish or in heavily stained and dirty water. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- Natural, forage-imitating colors are a good starting point for most of the year. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html)
- The setup is effective for fishing warm water ponds from the bank or hitting deep underwater structures from a boat. [dwr.virginia.gov](https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/)
- This technique is effective in heavy cover such as hyacinth mats, reed clumps, and hydrilla mats. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Texas-rigged plastic worms are recommended for use during the heat of the day when targeting deeper structure. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Anglers successfully catch bass by flipping soft plastics into emergent pads and floating vegetation mats during the spring spawn. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- The Texas rig is recommended for punching thick mats of hyacinth, pennywort, or hydrilla after cold fronts move through. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Texas-rigged soft plastics are effective around submerged aquatic vegetation and near emergent vegetation like grass and pads. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Texas-rigged worms and creature baits are recommended for fishing artificial fish attractors. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- During spring, flipping plastic worms or crawfish imitation baits into thick cover often produces larger largemouth bass. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Anglers fishing submersed islands or sandbars off points often find good concentrations of bass. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Texas-rigged worms are effective for catching largemouth bass on the Ocklawaha River during spring spawning. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/ne/ocklawaha-river)
- Bass in Florida are particularly sensitive to cold fronts which can drastically reduce bite rates. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Bass in Florida prefer sunny weather conditions for optimal activity. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- The technique works in shallow areas, including park ponds and canal ditches. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- This technique remains effective during winter cold fronts when bass are lethargic, requiring a slower presentation. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Texas-rigged soft plastics are recommended for sight fishing spawning beds and checking thick cover for pre-spawn bass. [si.com](https://www.si.com/onsi/fishing/bass-fishing/st-johns-river-florida-bass-fishing-report-best-baits-tactics)
- The Texas-rigged creature or craw is described as versatile and effective in heavy cover. [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)
- The technique was employed in early spring conditions with colder than normal temperatures in Florida. [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)
- Texas-rigged soft plastics like creatures and craws are effective in clear, shallow water. [bassonline.com](https://bassonline.com/st-johns-river-fishing-tips/)
- Texas-rigged worms are effective around flooded timber, vegetation, and shallow cover in Rodman Reservoir. [bassonline.com](https://bassonline.com/rodman-reservoir-bass-fishing-the-ultimate-2026-trophy-hunters-guide/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - This rig is meant to be fished primarily around cover in less than 10 feet of water. (fieldandstream.com)
> - craw and bluegill patterns become increasingly effective during the spring as the fish move up to spawn. (tacklewarehouse.com)
> - Deeper waters (10 feet and deeper) may require weights ranging from 1/4-ounce and heavier. (dwr.virginia.gov)
> - You can fish a Texas rig anywhere, but it truly shines in and around underwater vegetation or in laydowns along the bank. (outdoorlife.com)
> - The Texas rig just might be a bass angler’s best option for early summer action. (outdoorlife.com)
> - Grass lines in 8 to 15 feet of water make a perfect location for ambushing their prey and hiding from other predatory fish like muskies. (outdoorlife.com)
> - When fishing around laydowns in the early summer, I often find myself reaching for some type of creature bait like a Zoom Baby Brush Hog . The Baby Brush Hog offers just enough action to entice bass holding tight to the tree limbs into biting. (outdoorlife.com)
> - When fishing around laydowns in the early summer, I often find myself reaching for some type of creature bait like a Zoom Baby Brush Hog . (outdoorlife.com)
> - it’s also a great rig for slightly more finesse-style fishing in 10- to 15-feet of water around submerged cover, like brush piles and rock. (fieldandstream.com)
> - Texas rig fishing works year-round throughout a range of depths and around all sorts of cover. It even works in open water around little to no cover at all. (fieldandstream.com)
> - Fluorocarbon sinks and is less visible underwater than most other fishing lines, making it useful for clear water, leaders, and bottom-contact techniques. (tacklewarehouse.com)
> - In the event that you are fishing during the spawn or simply targeting bass sheltering in shallow cover, the added power of a braided mainline may be necessary for successful extraction. (tacklewarehouse.com)
> - As a general rule of thumb, most anglers will add a peg to keep the weight connected to the bait in heavy-cover situations and fish an un-pegged Texas rig for a more finesse approach and a subtle rate of fall in open water. (tacklewarehouse.com)
> - While natural colors like green pumpkin and watermelon produce year-round, craw and bluegill patterns become increasingly effective during the spring as the fish move up to spawn. (tacklewarehouse.com)
> - Bright colors like white, chartreuse, and merthiolate are a great choice once you’ve located bedding fish or are fishing heavily stained and dirty water. (tacklewarehouse.com)
> - Most of the year, however, natural, forage-imitating colors are a great place to start. (tacklewarehouse.com)
> - The Texas rig is a great setup for fishing warm water ponds from the bank or hitting deep underwater structures off your johnboat. (dwr.virginia.gov)
> - Try to locate the thickest cover available, such as hyacinth mats, reed clumps, and heavy hydrilla mats. (myfwc.com)
> - During the heat of the day, find deeper structure and switch to Texas- or Carolina-rigged plastic worms. (myfwc.com)
> - Bass anglers on Orange Lake typically do well flipping soft plastics in and around emergent pads and floating vegetation mats, especially during the springtime spawn. (myfwc.com)
> - When cold fronts move through, anglers should focus on punching thick mats of hyacinth, pennywort, or hydrilla with Texas-rigged creature baits. (myfwc.com)
> - Slower presentations, including Texas- or Carolina-rigged soft plastics, can also be effective around SAV and near the shore around the emergent vegetation like Kissimmee Grass and Pads. (myfwc.com)
> - When fishing these artificial trees, crankbaits or Texas-rigged worms and creature baits are recommended. (myfwc.com)
> - During the spring, flipping plastic worms or crawfish imitation baits in thick cover will often produce some bigger largemouth bass. (myfwc.com)
> - Anglers who fish submersed islands or sandbars off points will often find good concentrations of bass. (myfwc.com)
> - Spring means that the time for catching Largemouth Bass on the Ocklawaha River is here. Fish will be spawning, and bass are readily available. Anglers using weedless soft plastics, Texas rigged worms or swimming shad type baits can produce good results. (myfwc.com)
> - the Florida strain of bass is particularly fickle when it comes to cold. A cold front in Florida can turn a 30-bite Tuesday into a 3-bite Wednesday. (fieldandstream.com)
> - the bass like it sunny in Florida. So, if it’s up to you, go when the weather is nice, and you’ll be glad you did. (fieldandstream.com)
> - there are plenty of lunkers lurking in park ponds , canal ditches, and smaller bodies of water (fieldandstream.com)
> - This is one of the few techniques that will still work during a winter cold front, though you’ll have to slow down even more (fieldandstream.com)
> - Anglers should keep their tackle boxes stocked with Texas-rigged soft plastics for sight fishing beds, as well as checking around thick cover for fish in the general area that have not started bedding yet. (si.com)
> - 4. Texas-Rigged Creature/Craw – Versatile and Effective in Heavy Cover (si.com)
> - With early spring, colder than normal Florida temps, it looks like there was some scrambling and plan changing going on. (si.com)
> - Soft plastics in natural, green pumpkin, or junebug produce in clear, shallow beds—Texas-rigged creatures, craws, and stick baits for bass. (bassonline.com)
> - Rodman’s flooded timber and vegetation create ambush cover throughout the reservoir. Texas-rigged worms, spinnerbaits, lipless crankbaits, weedless soft plastics and topwater presentations can all have a place depending on season, water level and vegetation. (bassonline.com)

## Florida notes

- FWC pro-tips page: in Florida, a heavy-sinker Texas rig with dark plastics (June bug etc.) is the choice for flipping heavy cover when cold fronts push bass tight to cover. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- FishUSA's Florida guide says Florida lakes with big stumps, laydowns and hydrilla beds suit flipping/pitching jigs or Texas rigs. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- The excerpt identifies punching grass mats as a popular technique specifically among Florida bass anglers. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- The advice regarding spring bass fishing and Texas rigs is specifically applicable to Florida waters. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- The angler noted that in Florida, fish take a few days to move after the weather warms up. [develop.bassmaster.com](https://develop.bassmaster.com/elite/news/my-finest-hour-crews-patience-leads-to-st-johns-win)
- Lake George is a Florida trophy lake where six to nine-pound bass are not uncommon. (6-9 pounds) [bassonline.com](https://bassonline.com/lakes/florida/lake-george/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - A heavy sinker with a Texas rigged soft plastic bait is the rig of choice. June bug and other dark colored soft plastics are usually the ticket in heavy cover in Florida. (myfwc.com)
> - Massive submerged stumps, laydowns, and hydrilla beds make it ideal for flipping and pitching heavy jigs or Texas rigs. (fishusa.com)
> - A popular technique with Florida bass anglers is punching grass mats. (myfwc.com)
> - Terry Gibson, Visit Florida & Fishing Insider, Editorial Director, Fly & Light Tackle Angler Magazine (www.FishingCapital.com). In early spring, I shift focus to bass and panfish fishing, mostly in the Everglades. (myfwc.com)
> - From my experience in Florida, when it gets warm, it takes a few days before the fish actually move and that was what happened there. (develop.bassmaster.com)
> - Lake George is considered a Florida trophy lake ; it’s not uncommon to catch six to nine-pounders. (bassonline.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The Texas rig functions as a weedless system where a bullet weight slides or stays fixed ahead of an offset or wide-gap hook. This configuration allows the soft plastic to penetrate dense vegetation without snagging on stems or lily pads. The bullet shape is critical because it cuts through water and plant matter, guiding the bait into tight spaces where bass ambush their prey. By keeping the hook point buried within the plastic body, the rig remains safe in heavy cover that would typically tangle other presentations. This mechanical advantage lets you present a natural-looking lure directly into the strike zone, regardless of how thick the grass or wood piles are. The rig’s design ensures that the weight does the work of getting through the obstruction while the bait stays intact and ready to trigger a reaction.
>
> To a bass, the presentation mimics a small forage animal like a crawfish or bluegill moving through its habitat. The soft plastic’s tail or claws create subtle vibrations and visual cues that resemble natural prey. When the weight clicks along the bottom or drags through grass, it generates noise and movement that bass interpret as a vulnerable or wounded baitfish. This sensory input triggers a predatory response, especially in stained or tannic water where sight is limited and bass rely on silhouette and vibration. The slow sink rate of the plastic, particularly when using lighter weights, allows the bait to hover or dance just above the cover, maintaining a lifelike profile. The rig’s ability to move naturally while remaining weedless makes it an irresistible target for bass that are stacked up along docks, stumps, or submerged grass.
>
> The feeding behavior it triggers is often a defensive or aggressive strike rather than a cautious one. Bass are compelled to eat the bait when they see it moving slowly or stopping in their territory. The rig’s action, whether dragged, hopped, or jigged, creates a sense of urgency that overrides hesitation. When you stop the drag or pause the retrieve, the bait settles naturally, giving the bass a clear opportunity to attack. This reaction is heightened when the rig is worked parallel to the bank or under overhangs, where bass are most likely to be positioned. The combination of natural movement, weedless penetration, and subtle action makes the Texas rig a highly effective tool for triggering strikes in a variety of conditions and seasons.
>
> ### Building the setup
>
> Building a Texas rig starts with selecting the right hook and weight combination for your target environment. Thread the bullet weight onto your line, then tie the line to the hook using a Palomar knot for strength and reliability. The choice of hook depends on the bait you are using; offset-shank hooks work best for thinner baits like finesse worms, while Extra Wide Gap hooks are better suited for thicker creature baits. For heavy cover, a straight-shank hook provides the backbone needed to handle entrenched bass. Once the knot is tied, thread the soft plastic onto the hook, starting from the eye and working your way down the shank. The goal is to rig the bait so that the hook point is buried, making the presentation weedless.
>
> Rigging the plastic straight is the most challenging part of the process. Pinch the bait’s midsection and bend it slightly to ensure it lies straight after threading the hook. Insert the hook point through the bait’s nose and out the bottom, covering the eye and knot. For offset hooks, pass the point through the body and straighten the bait until the point lays flush against the plastic. This ensures the bait runs true in the water, reducing the chance of it flipping over or snagging. If you are fishing in heavy cover, add a bobber stop or rubber peg above the weight to keep it close to the bait. This prevents the weight from slipping through the cover and leaving the lure behind, ensuring the entire assembly penetrates the vegetation as one unit.
>
> To check if your rig runs true, cast it into clear water and observe the bait’s movement. It should sink straight down, with the hook point remaining buried. If the bait twists or flips, adjust the rigging until it lies flat. The weight should slide smoothly along the line, allowing the bait to drift naturally. In thick grass, the pegged weight helps maintain contact between the weight and the bait, reducing weed retention. For younger, emergent grasses, skip the peg to allow more bait action, as the peg can reduce the natural movement that attracts strikes. By taking the time to rig your bait correctly, you ensure that it presents itself in the most natural and effective way, maximizing your chances of a hookup.
>
> ### Choosing the gear
>
> Selecting the right gear for a Texas rig is about balancing sensitivity, power, and control. A medium-heavy to heavy casting rod, typically between seven and seven and a half feet long, provides the backbone needed to set hooks through thick vegetation. The rod’s stiffness helps you feel the bottom and react to bumps or bites, while its power allows you to fight bass out of cover. A high-speed baitcasting reel, with a gear ratio of 8:1 or faster, suits pitching and flipping in brush, allowing you to gather line quickly when punching mats. The reel should have a solid drag for better control when casting and fighting fish in grass. A low-profile design fits in the palm, allowing your fingers to stay in contact with the line for bite detection.
>
> Line choice significantly impacts your presentation. Fluorocarbon with a test strength between 12 and 20 pounds is typical for most applications. Its slow-sinking nature enhances the bait’s action as it falls, making it more appealing to bass. For punching through matted vegetation, a heavier line, such as 65-pound braided, provides the strength needed to handle the drag and fight fish out of cover. The weight of your bullet should match the conditions; lighter weights, around 1/8 ounce, are better for shallow water and provide a slower sink rate, while heavier weights, up to 1/2 ounce or more, suit deeper water and heavier cover. Tungsten weights are more compact and provide increased sensitivity compared to lead, allowing you to feel the bottom more precisely.
>
> Each gear choice changes the feel and depth control of your presentation. A lighter rod and reel setup allows for more subtle movements, which can be effective in clear water or when fishing around delicate cover. A heavier setup provides more power and control, necessary for punching through thick vegetation or fighting larger fish. The weight of your bullet affects the bait’s fall rate; a heavier weight sinks faster, while a lighter weight allows the bait to drift slowly. By choosing the right combination of rod, reel, line, and weight, you can tailor your presentation to the specific conditions and the behavior of the bass you are targeting. This attention to detail ensures that your rig performs at its best, maximizing your chances of a hookup.
>
> ### Working the bait
>
> The primary method for moving a Texas rig through water involves pitching or flipping the assembly into cover and then dragging it along the bottom. This motion causes the bullet weight to click against the substrate, a sound that often draws bass to follow the presentation. When you stop the drag, the bait settles, and the fish typically strikes at that moment of stillness. Alternatively, you can hop the rig by lifting the rod tip and letting the weight drop back down. This vertical movement makes the soft plastic dance behind the weight, creating action that is difficult to replicate with other techniques. A slow retrieve keeps the presentation appealing, while short quick pops or sweeping motions can draw out hesitant fish. The choice between a pegged and unpegged weight significantly alters this cadence. A pegged weight moves the entire assembly as one unit, making the rig more reactive to rod tip movements. Without a peg, the weight sinks to the bottom while the soft plastic glides slowly behind it, creating a enticing, separated action. This separation allows for a slower descent, which is often more effective in certain conditions. You can control the fall rate by selecting different bullet weight sizes, making the bait sink slowly or quickly to the bottom. Lighter weights around 1/8 oz or weightless setups are better for shallow water and providing a slower sink rate. For deeper water, heavier weights near 1/2 oz suit the environment and heavier cover. The goal is to use the lightest weight that gets the job done, ensuring the bait maintains natural movement without dragging excessively.
>
> ### Reading conditions
>
> Seasonal shifts dictate where bass hold and how they feed, influencing your approach to the Texas rig. During pre-spawn, spawn, and post-spawn periods, bass are often found in shallow to moderate water, making this technique particularly effective. In summer, fish may move into deeper structures or heavier cover, requiring adjustments to your presentation. Water clarity plays a significant role in bait selection and presentation speed. In clear water, bass rely on visual cues, so subtle movements and natural colors may be more effective. In stained or tannic water, bass often rely on silhouette to identify prey, making dark-colored plastics like June bugs perform best. The slow-sinking nature of 12-pound fluorocarbon line enhances the bait's action as it falls, which is beneficial in various clarity conditions. Cold water temperatures slow bass metabolism, requiring slower retrieves and smaller baits to entice bites. This means you should adjust your cadence to match the fish's activity level, using a slower retrieve to allow the bait to settle naturally. Wind and light also affect visibility and fish positioning. Fishing parallel to the bank or under overhangs can target stacked-up bass, especially in low light conditions. The key is to adapt your retrieve speed and bait size to the current conditions, ensuring the presentation remains natural and appealing to the fish. By reading these environmental factors, you can fine-tune your approach to maximize your chances of success.
>
> ### Cover and structure
>
> The Texas rig is designed for fishing in heavy plant cover, making it ideal for areas where other presentations cannot penetrate. Wood, stumps, shallow-grass, submerged-grass, lily-pads, and docks are all prime targets for this technique. In thick grass, adding a small rubber peg or bobber stopper above the bullet weight helps keep the weight and bait in contact to reduce weeds on the line. This setup allows the rig to reach the bottom in thick grass where bass ambush. However, in young, emergent grass, you should skip the bobber stop pegging because it reduces bait action and increases weed retention. Instead, use a lighter weight to allow the bait to dance through the water column just above the grass. For heavy cover or thick matted vegetation, heavy wire straight shank hooks are recommended to handle entrenched bass. When approaching docks or lily pads, convert casts to short pitches to catch fish effectively. The streamlined bait with a bobber stopper and heavier weight allows the rig to penetrate cover as one unit, preventing the weight from slipping through and leaving the lure behind. In areas with stumps or wood, the bullet shape lets the weight and weedless-rigged point slide through cover, reducing snags. If you encounter areas where the rig snags on stems, consider using a slightly heavier weight to maintain control. The goal is to match your rig setup to the specific cover type, ensuring the bait remains weedless and effective. By understanding the nuances of each cover type, you can approach and cast to them with precision, maximizing your chances of catching bass.
>
> ### Mistakes and fixes
>
> The most frequent error involves selecting a weight that is too light for the vegetation density. When the bullet lacks sufficient mass, it fails to punch through stems and instead snags on them, leaving you with a tangled line and a lost presentation. This happens because the rig cannot generate enough momentum to clear the obstacles. To fix this, increase the weight until the rig drops cleanly through the cover. If the water is shallow and the grass is young, however, adding too much lead can cause the bait to sink too fast, reducing the natural action that attracts strikes. In those specific scenarios, a lighter weight or even a weightless setup allows the plastic to hover just above the bottom, maintaining the slow-sinking nature that enhances bait movement.
>
> Another critical mistake is setting the hook with insufficient force. Because the hook point is buried in the soft plastic, a gentle lift often fails to pull the point out of the lure and into the fish's mouth. The result is a missed bite where the fish holds the bait but does not get hooked. The correction requires a firm, immediate lift of the rod tip to drive the point through the plastic and into the jaw. You must also reel in slightly before this lift to take up slack in the line. Without that tension, the hook simply slides out of the fish's mouth. This sequence of adding tension and then lifting is essential for a solid connection.
>
> Retrieving the rig too fast is a third common pitfall. Speed prevents the worm from settling naturally into the water column, which reduces the number of strike opportunities. Bass often follow the bait when it moves slowly, striking only when the angler pauses or stops the drag. If you pull the line quickly, you miss these hesitation windows. The fix is to slow your retrieve down, working the rig parallel to the bank or under overhangs. By dragging the weight along the bottom, you mimic a wounded baitfish moving through the grass. This slower pace gives the bass time to identify the silhouette and commit to the strike, making the presentation far more effective than a hurried retrieval.
>
> ### Adjusting when it is not working
>
> When bites stop coming, the first adjustment should always be the weight of the bullet. Changing the mass of the weight directly controls the fall rate and the rig's ability to penetrate cover. If the bait is sinking too quickly and missing the strike zone, switch to a lighter weight to slow the descent. Conversely, if the rig is snagging or failing to reach the bottom in thick vegetation, add more mass. This change is the most immediate way to alter the presentation's behavior without rebuilding the entire rig. The goal is to find the lightest weight that gets the job done, ensuring the bait moves naturally while still clearing the obstacles in its path.
>
> If adjusting the weight does not produce results, the next step is to change the size of the soft plastic. A larger bait presents a bigger silhouette, which can be more attractive in certain conditions, while a smaller bait may be necessary if the fish are being selective. The size of the hook should also match the bait; thicker lures like creature baits require wide gap hooks, while thinner finesse worms work best with offset shank hooks. Mismatching these components can affect how the bait moves and how weedless the rig remains. Ensuring the hook point is buried correctly is vital here, as a poorly rigged bait will not stay hidden in the plastic, leading to unnecessary snags and reduced effectiveness.
>
> Color and speed are the subsequent variables to manipulate. In clear water, natural colors often work best, while darker shades provide a stronger silhouette in stained or tannic conditions. Changing the color can help the bait stand out against the background. Finally, if the presentation still fails, adjust the speed of your retrieve. A slower retrieve allows the bait to settle and dance, which is often more appealing to hesitant fish. If the water is cold, even slower retrieves and smaller baits are required to entice bites, as the bass metabolism is reduced. By systematically changing weight, size, color, and speed, you can isolate the factor that is causing the lack of action and restore productivity.
>
> ### Adapting it to stained, grassy and tannic waters
>
> Fishing in stained or tannic water presents a unique challenge where visibility is limited, and bass rely heavily on silhouette to identify prey. In these tea-colored conditions, the Texas rig excels because its weedless design allows it to penetrate heavy vegetation that other presentations cannot handle. The key to success here is choosing a dark-colored soft plastic. Dark shades provide a strong contrast against the murky background, making the bait easier for bass to detect. This is particularly important when fishing around grass edges and wood, where the bass are often holding close to the cover. The rig's ability to move through these thick areas without snagging is a significant advantage, allowing you to present the bait directly into the strike zone.
>
> The choice of weight and hook configuration must also adapt to these conditions. In thick grass, a heavier weight is often necessary to punch through the matted vegetation and reach the bottom where bass ambush their prey. A pegged weight, secured with a bobber stop, keeps the weight and bait in contact, reducing weed retention on the line. This setup allows the entire assembly to move as one unit, which is crucial for maintaining control in heavy cover. The bullet shape of the weight helps it slide through the stems, while the weedless-rigged hook point stays buried in the plastic. This combination ensures that the rig can navigate the dense growth without getting hung up, providing a consistent presentation in difficult environments.
>
> The retrieve in these waters should be slow and deliberate. Bass in stained water are often more cautious, and a slow retrieve allows the bait to settle naturally and create enticing action. The weight clicking along the bottom draws bass to follow the rig, and they often strike when the angler stops the drag. This pause gives the fish time to identify the silhouette and commit to the bite. By using a dark bait, a heavy weight, and a slow retrieve, you can effectively target bass in stained, grassy, and tannic waters. The Texas rig's versatility makes it an ideal tool for these conditions, allowing you to adapt your presentation to the specific challenges of the environment.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Thread the hook point through the plastic's head and exit near the tail to keep the point buried. *(judge: plausible)*
> - Insert the hook eye into the plastic's belly so the point stays hidden inside the body. *(judge: plausible)*
> - Leave a small gap between the weight and the hook eye to allow natural movement in the water. *(judge: plausible)*
> **Gear**
> - A 7'2" medium-heavy rod provides the necessary backbone for setting hooks through thick vegetation. *(judge: supported)*
> - Braid mainline paired with a fluorocarbon leader reduces visibility while maintaining sensitivity in clear water. *(judge: plausible)*
> - Tungsten weights sink faster than lead of the same size, allowing quicker drops into deep cover. *(judge: plausible)*
> **Retrieve**
> - Feel for a sudden heaviness or tug on the line rather than relying solely on visual cues. *(judge: supported)*
> - Drag the rig along the bottom to mimic a wounded baitfish moving through the grass. *(judge: plausible)*
> - Shorten the retrieve pauses when fish are aggressive to maintain constant contact with the bottom. *(judge: plausible)*
> **Mistakes**
> - Setting the hook too softly allows the point to slide out of the fish's mouth. *(judge: supported)*
> - Using a weight that is too light causes the rig to snag on stems. *(judge: supported)*
> - Retrieving too fast prevents the worm from settling naturally and reduces strike opportunities. *(judge: supported)*
> **Conditions**
> - Dark-colored plastics perform best in stained water where bass rely on silhouette to identify prey. *(judge: plausible)*
> - Texas rigs excel in heavy vegetation where other presentations cannot penetrate the thick growth. *(judge: supported)*
> - Cold water temperatures slow bass metabolism, requiring slower retrieves and smaller baits to entice bites. *(judge: plausible)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Catalog baits for this technique (owned class, not yet inventoried)

- [[cat-berkley-powerbait-power-worm|Berkley PowerBait Power Worm]]
- [[cat-big-bite-baits-tour-swim-worm|Big Bite Baits Tour Swim Worm]]
- [[cat-big-bite-baits-trick-stick|Big Bite Baits Trick Stick]]
- [[cat-big-bite-baits-yomama|Big Bite Baits Yomama]]
- [[cat-gary-yamamoto-double-tail-hula-grub|Gary Yamamoto Double Tail Hula Grub]]
- [[cat-reaction-innovations-smallie-beaver|Reaction Innovations Smallie Beaver]]
- [[cat-reaction-innovations-sweet-beaver|Reaction Innovations Sweet Beaver]]
- [[cat-strike-king-rage-craw|Strike King Rage Craw]]
- [[cat-strike-king-rage-cut-r-worm|Strike King Rage Cut-R-Worm]]
- [[cat-strike-king-rage-db-craw|Strike King Rage DB Craw]]
- [[cat-strike-king-rage-hawg|Strike King Rage Hawg]]
- [[cat-strike-king-rage-thumper-worm|Strike King Rage Thumper Worm]]

## Example baits (private reference photos)

> [!info]- Photos of catalog baits fished with this technique
> Retailer or maker thumbnails kept in a gitignored local folder; not republished. Each links to its catalog note.
>
> | | | |
> |---|---|---|
> | ![[cat-strike-king-rage-craw-01-green-pumpkin.webp\|140]]<br>[[cat-strike-king-rage-craw|Strike King Rage Craw]] | ![[cat-strike-king-rage-cut-r-worm-01-blue-craw.webp\|140]]<br>[[cat-strike-king-rage-cut-r-worm|Strike King Rage Cut-R-Worm]] | ![[cat-strike-king-rage-db-craw-01-bama-craw.webp\|140]]<br>[[cat-strike-king-rage-db-craw|Strike King Rage DB Craw]] |
> | ![[cat-strike-king-rage-hawg-01-green-pumpkin.webp\|140]]<br>[[cat-strike-king-rage-hawg|Strike King Rage Hawg]] | ![[cat-strike-king-rage-thumper-worm-01-watermelon-red-flake.webp\|140]]<br>[[cat-strike-king-rage-thumper-worm|Strike King Rage Thumper Worm]] |  |

## Waters with matching cited cover

- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: docks, lily-pads, shallow-grass, stumps, submerged-grass, wood)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: docks, lily-pads, shallow-grass, stumps, submerged-grass, wood)
- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: docks, shallow-grass, stumps, submerged-grass, wood)
- [[loc-orange-lake|Orange Lake]] (cited cover: docks, lily-pads, shallow-grass, submerged-grass)
- [[loc-rodman-reservoir|Rodman Reservoir and the Ocklawaha River]] (cited cover: shallow-grass, stumps, submerged-grass, wood)
- [[loc-doctors-lake|Doctors Lake]] (cited cover: docks, shallow-grass, submerged-grass)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: docks, shallow-grass, submerged-grass)
- [[loc-lake-george|Lake George]] (cited cover: docks, shallow-grass, submerged-grass)

## Field protocols (AI-generated)

- [[proto-bite-detection|Bite Detection protocols]]
- [[proto-texas-rig|Texas Rig protocols]]
- [[proto-swimming-a-worm|Swimming a Worm protocols]]
- [[proto-ribbon-tail-worm|Ribbon Tail Worm protocols]]
- [[proto-speed-worm|Speed Worm protocols]]

## Related techniques

- [[tech-flipping|Flipping]]
- [[tech-pitching|Pitching]]
- [[tech-punching|Punching]]
- [[tech-weightless-texas-rig|Weightless Texas Rig / Texposed]]
- [[tech-carolina-rig|Carolina Rig]]
- [[tech-lizards|Lizards]]
- [[tech-creature-baits|Creature Baits]]
- [[tech-soft-bait-colors|Soft Plastic Color Selection]]

> [!attention]- Not found / dropped
> - Season/temperature ranges beyond spring and general summer
> - Tannic-water-specific guidance
> - Rodman stump / tidal river specific Texas-rig guidance
> - Specific flipping-vs-dragging line/weight pairings
> - Texas-rig specifics on tannic/black-water north Florida lakes
> - Rodman/Lake George-specific Texas-rig rigging details beyond event reports
> - 22 claims dropped: quote not verified verbatim or page not fetchable

> [!methodology-and-sources]- Sources
> - Tackle Warehouse - Texas Rig gear guide: https://www.tacklewarehouse.com/bass-fishing/gear-guides/texas-rig-patterns-techniques-for-bass-fishing.html (quality: high)
> - Outdoor Life - How to Fish a Texas Rig: https://www.outdoorlife.com/fishing/how-to-fish-a-texas-rig/ (quality: medium)
> - Field & Stream - Texas Rig Fishing for Bass: https://www.fieldandstream.com/stories/fishing/freshwater-fishing/bass-fishing/texas-rig-fishing-bass (quality: medium)
> - Virginia DWR - Try Throwing a Texas Rig: https://dwr.virginia.gov/blog/try-throwing-a-texas-rig/ (quality: medium)
> - Mossy Oak - Texas rig article: https://www.mossyoak.com/node/8361 (quality: medium)
> - FWC: Tips from the Pros (bass): https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/ (quality: high)
> - FishUSA: Florida Bass Fishing: https://www.fishusa.com/learn/florida-bass-fishing/ (quality: medium)
> - www.outdoorlife.com: https://www.outdoorlife.com/fishing/texas-rig-explained (quality: medium)
> - www.fieldandstream.com: https://www.fieldandstream.com/fishing/texas-rig-fishing-bass (quality: medium)
> - www.tacklewarehouse.com: https://www.tacklewarehouse.com/bass-fishing/how-to/how-to-rig-a-texas-rig.html (quality: medium)
> - myfwc.com: https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/ (quality: medium)
> - myfwc.com: https://myfwc.com/fishing/freshwater/sites-forecasts/ne/ocklawaha-river (quality: medium)
> - fieldandstream.com: https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth (quality: medium)
> - www.si.com: https://www.si.com/onsi/fishing/bass-fishing/st-johns-river-florida-bass-fishing-report-best-baits-tactics (quality: medium)
> - www.si.com: https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river (quality: medium)
> - develop.bassmaster.com: https://develop.bassmaster.com/elite/news/my-finest-hour-crews-patience-leads-to-st-johns-win (quality: medium)
> - develop.bassmaster.com: https://develop.bassmaster.com/slideshow/top-lures-at-st-johns-2019 (quality: medium)
> - bassonline.com: https://bassonline.com/st-johns-river-fishing-tips/ (quality: medium)
> - bassonline.com: https://bassonline.com/successful-fall-bass-fishing-florida/ (quality: medium)
> - bassonline.com: https://bassonline.com/lakes/florida/lake-george/ (quality: medium)
> - bassonline.com: https://bassonline.com/rodman-reservoir-bass-fishing-the-ultimate-2026-trophy-hunters-guide/ (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-flipping|Flipping]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-pitching|Pitching]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-worm-rigs|Worm Rigs]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

