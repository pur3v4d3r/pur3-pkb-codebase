---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/wire-baits-frogs
- fishing/bass
- fishing/frog
aliases:
- Popping Frog
- poppin frog
- scoop-mouth frog
- Bronzeye Pop
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-wire-baits-frogs]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-popper]]'
- '[[tech-hollow-body-frog]]'
- '[[tech-toad-walking-frog]]'
technique_slug: popping-frog
family: wire-baits-frogs
flagship: false
seasons:
- summer
clarities:
- stained
depth_min_ft: null
depth_max_ft: null
cover:
- grass-edges
- shallow-grass
- docks
- laydowns
- riprap
- open-water
forage:
- bluegill
- shad
target_species:
- largemouth bass
bait_classes:
- popping-frog
model_categories:
- frog
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 65
ai_claim_count: 15
source_count: 7
filter_season: summer
filter_clarity: stained
---
# Popping Frog

> [!abstract] Overview
> Popping frogs have a cupped mouth that spits water and works well in open pockets, grass-line edges, docks and lighter cover, usually with a pop-and-pause cadence. They hang up more in thick mats than pointed-nose frogs.
> Part of [[moc-technique-wire-baits-frogs|the Wire Baits and Frogs family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Popping Frog]
[**Family**:: Wire Baits and Frogs]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 65]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-summer|summer]]
> - water: stained
> - cover: grass-edges, shallow-grass, docks, laydowns, riprap, open-water
> - forage: bluegill, shad

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ○ pre-spawn ○ spawn ○ post-spawn ● summer ○    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ○ muddy ○ clear             │
│ Cover         grass-edges, shallow-grass, docks, laydowns,   │
│               riprap, open-water                             │
│ Forage        bluegill, shad                                 │
└──────────────────────────────────────────────────────────────┘
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Bass on bed after a minute pause"| A0["Give a slight twitch to trigger a strike."]
  Q -->|"Fish wary of loud pop sound"| A1["Push suction cup backward to reduce noise and slide bait."]
  Q -->|"Bass tracking while frog rests"| A2["Shake rod slightly to move legs and attract the fish."]
  Q -->|"Frog reaches open hole in pads"| A3["Let it sit still for a few seconds to invite a strike."]
  Q -->|"No response to moving retrieve"| A4["Pause briefly to let the fish dictate the presentation."]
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

- Rubber-tassel legs are preferred for lily pad fishing because they maintain action at any speed. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Attach a clear suction cup to the hook eye of a hollow-body frog using superglue to create surface disturbance. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Texas-rig soft-plastic frogs on a 5/0 hook with a split shot placed one foot up the line to make them hover below the surface. (1 foot) [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- The hollow-bodied frog features a pointed nose, a hollow body for buoyancy, and long rubber strands that act as legs. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- Trim the frog's legs to reduce drag in the water, which makes it easier to walk the bait across the surface. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- Tie hollow-body frogs with a simple Palomar knot, as clinch knots tend to slip when tied with slick braided line. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- The angler does not use scents with frogs but may add worm rattles or cat bells inside the legs for noise. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- The frog's legs should not be trimmed when using this specific retrieve technique. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - While there are countless frog options on the market, those with rubber-tassel legs are my favorites for fishing pads, as they maintain action at any speed. (fieldandstream.com)
> - I add a clear suction cup to the head of my hollow-body frogs to create a surface disturbance that mimics the sound of a frog plopping off a lily pad. To do this, just poke a hole through the cup’s middle, thread it over the hook eye, and secure it in place with superglue. (fieldandstream.com)
> - Jamie Pistilli drowns his soft-plastic frogs by Texas-rigging them on a 5/0 hook with a split shot a foot up the line. This way, the buoyant frog hovers below the surface. (fieldandstream.com)
> - It consists of a pointed nose and a hollow body for buoyancy. Most styles feature long rubber strands that act as “legs” and give the frog a little more “life”. (outdoorlife.com)
> - Long legs create drag in the water and make it very difficult to walk the frog. I like keeping the length, so I vary the trim on the strands to where I am “thinning” the legs (outdoorlife.com)
> - I tie my hollow-body frogs on with a simple Palomar knot. There are other braid knots that hold well, too, just remember that knots like the clinch that work well with monofilament have a tendency to slip when tied with slick braid. (outdoorlife.com)
> - No scents at all. I might use worm rattles inside the legs; I’ve even used cat bells for noise, but no scents. (outdoorlife.com)
> - With this retrieve, I do not trim the frog’s legs (myfwc.com)

## Gear and specs

- Popping frogs have a cupped mouth that makes them better in lighter cover; the cup collects debris more than a pointed-nose frog. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/hollow-body-frog-patterns-techniques-for-bass-fishing.html)
- Popping or buzzing frogs cover water efficiently around sparse cover and grass-line edges. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/hollow-body-frog-patterns-techniques-for-bass-fishing.html)
- In extremely matted vegetation a popping frog cup may hang up; use a standard or pointed-nose frog instead. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/hollow-body-frog-patterns-techniques-for-bass-fishing.html)
- Popping frogs make noise and move water, good for open water, riprap, docks and laydowns. [outdoorlife.com](https://www.outdoorlife.com/frog-fishing-hacks-for-bass/)
- Popping frogs typically walk well and often imitate baitfish as well as frogs. [outdoorlife.com](https://www.outdoorlife.com/frog-fishing-hacks-for-bass/)
- Tharp open-water frog setup is built around a 7-3 medium heavy rod. [majorleaguefishing.com](https://majorleaguefishing.com/featured/randall-tharp-the-fine-points-of-frogging-tackle-part-2/)
- Use 50 to 65 pound braided line with a stiff flipping rod when fishing heavy cover. (50-65 pound) [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Experienced anglers commonly use a stiff flipping rod paired with 50 or 65-pound-test braided line for this technique. (50-65 pound-test) [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Use a quality reel with plenty of line capacity spooled with 50 or 65-pound braid. (50 or 65 pounds) [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Use a rod between 7 and 8 feet long with heavy to extra-heavy power and a fast action. (7-8 feet) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- Select a reel with a fast gear ratio, such as 8.1:1 or 8.2:1, to manage slack and retrieve quickly. (8.1-8.2 ratio) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- Insert aftermarket rattles into the frog body to add noise, which is particularly effective when fishing open water. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- The angler uses a single size of frog bait, specifically the River2Sea Phat Mat Daddy, claiming it is the only size needed. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- A recommended setup for frog fishing includes a seven-foot four-inch medium-heavy to heavy action rod with a high-speed reel. (7'4" length) [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- The recommended line for frog fishing is 50 to 65 lb test braided line. (50-65 lb) [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Use 6'10" to 7'3" medium-heavy rods with 6.3–7.3:1 baitcasters or 3000-size spinning reels for topwater and moving baits. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Use 50–65 lb braid for heavy vegetation and frogging applications. (50-65 lb) [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - popping frogs often work better in lighter cover and the cupped mouth can be prone to gathering more debris than a standard walking frog. (tacklewarehouse.com)
> - a buzzing or popping frog offers more efficiency as the action is created by reeling, twitching, and moving the frog across the surface (tacklewarehouse.com)
> - the cupped mouth of a popping frog or legs of a buzzing frog could have a tendency to hang up and become less effective (tacklewarehouse.com)
> - this frog is a great option in when fishing around rip rap, docks, and laydowns. (outdoorlife.com)
> - These frogs typically walk well, and are often intended to mimic baitfish, in addition to an actual frog. (outdoorlife.com)
> - His open-water frogging setup is built around the Terminator Walking Frog and a 7-3 medium heavy rod (majorleaguefishing.com)
> - Use 50- to 65-pound braided line with a stiff flipping rod when fishing heavy cover. (fieldandstream.com)
> - Here, experienced fishermen commonly use a stiff flipping rod and 50- or 65-pound-test braided line. (fieldandstream.com)
> - Match your stick with a quality reel that has plenty of line capacity and spool it 50- or 65-pound braid. (fieldandstream.com)
> - That means a rod that’s 7 to 8 feet, has heavy to extra-heavy power, and has a fast action. (outdoorlife.com)
> - Daiwa Tatula with the 8.1:1 ratio Shimano SLX with the 8.2:1 ratio (outdoorlife.com)
> - You can find aftermarket rattles in most tackle shops that you can add to give your bait extra noise. This can be a great addition when fishing open water. (outdoorlife.com)
> - I make the Ish Monroe River2Sea Phat Mat Daddy frog in one size because it’s the only size you need. (outdoorlife.com)
> - I like a seven-foot four-inch, medium-heavy to heavy action rod with a high speed reel loaded with 50 to 65 lb braided line for frog fishing. (myfwc.com)
> - loaded with 50 to 65 lb braided line for frog fishing (myfwc.com)
> - Topwater/Moving Baits: 6'10"–7'3" medium-heavy rods; 6.3–7.3:1 baitcasters or 3000-size spinning reels. (fishusa.com)
> - Braid (50–65 lb) for heavy vegetation and frogging. (fishusa.com)

## Retrieve and presentation

- A slight twitch after a pause of about a minute often triggers a strike from a bass on its bed. (1 minute) [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Anglers walk the frog over weeds or around wood by twitching the rod to make the lure sashay side to side. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- A slow stop-and-go retrieve along the outside edges of shoreline cover is a common spring method for this lure. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Hop the frog across the pads and let it sit still for a few seconds when it reaches an open hole. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Shake the rod slightly to move the legs while the frog is resting to attract a tracking bass. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Pause briefly to allow the bass to turn its head and compress the bait before setting the hook hard. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Push the suction cup backward to reduce the pop sound and make the bait slide side to side when fish are wary. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Pitch the frog to a hole in the grass and let it fall to create a flutter that mimics a real frog swimming below the grassline. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Pause the frog if the fish do not respond to a moving retrieve, allowing the fish to dictate the desired presentation. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- Set the hook at the 1 o'clock or 11 o'clock position to ensure the hook grabs the top of the fish's mouth. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- Mastering the popping frog requires learning to walk the lure across the water surface. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- Anglers should allow a bass a second to get the frog in its mouth before swinging for a hookset. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- A steady and fairly fast presentation is the most common retrieve method for frogs across floating vegetation. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- The lure should be moved with the rod rather than the reel, keeping the rod tip down and continually jerking. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- The 'walk the frog' technique can be used to create strikes in open water, under overhanging trees, next to brush, or under docks. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Work a hollow-body frog over pads and grass mats, pausing near open holes in vegetation where bass often strike on the stop. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Be patient. After a minute or so, a slight twitch is often all it takes to get a strike. (fieldandstream.com)
> - With this setup, they “walk” a frog over weeds or around wood by twitching the rod just enough to make the lure “sashay” from side to side. (fieldandstream.com)
> - Perhaps the most common way to fish a plastic frog in spring is with a slow stop-and-go retrieve along the outside edges of shoreline cover. (fieldandstream.com)
> - After the frog smacks down, hop it across the pads, letting it sit still for a few seconds anytime it reaches an open hole. (fieldandstream.com)
> - Shaking the rod slightly to get the legs moving while it’s resting can seal the deal with a tracking bass. (fieldandstream.com)
> - Instead, pause for just a moment to allow the bass to turn its head and compress the bait, then take up the slack line and set as hard as you can. (fieldandstream.com)
> - If fish are wary, push the suction cup backward, like a broken umbrella, to reduce the pop and make the bait slide from side to side. (fieldandstream.com)
> - He pitches the frog to a hole in the grass and lets it fall. The flutter on the drop looks like a real frog swimming below the grassline. (fieldandstream.com)
> - If they don’t respond to the moving, then stop and pause. Fish have to dictate and you will need to experiment to figure it out. (outdoorlife.com)
> - With the frog, you want to set the hook at 1 o’clock or 11 o’clock; never swing to 3 o’clock or downward so you can be sure to hook the fish in the top of the mouth. (outdoorlife.com)
> - One of the biggest keys to mastering them is to learn to “walk the frog.” (outdoorlife.com)
> - Allow a bass a second to get the frog in their mouth before you swing for a hookset. (outdoorlife.com)
> - The type of retrieve most often used with a frog is a steady and fairly fast presentation across floating and matted vegetation. (myfwc.com)
> - I still move the lure with the rod, not the reel. The rod tip is down and continually jerking. (myfwc.com)
> - With this setup I can “walk the frog” to create numerous strikes in open water, underneath overhanging trees, next to brush or under docks. (myfwc.com)
> - work a hollow-body frog over pads and grass mats. Tip: Pause near open holes in vegetation — bass often strike on the stop. (fishusa.com)

## Common mistakes

- Avoid spooking fish by casting directly at the bed; instead, cast beyond the target or onto the bank. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Avoid yanking the bait out of the water immediately; wait for movement behind the bait as bass often follow to the boat. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Avoid assuming the bait must mimic a frog, as bass often feed on baitfish like bream and shad. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Start by casting beyond the bed to avoid spooking the fish. If the spot is close to shore, try casting your lure onto the bank and then gently slide it into the water. (fieldandstream.com)
> - But make sure you always look for movement behind the bait before you yank it out of the water. Bass will follow right to the boat. (fieldandstream.com)
> - One of the biggest misconceptions of frog fishing is that the frog is supposed to represent a frog. Anglers need to keep in mind that more times than not, bass are feeding on bream, shad and other baitfish (outdoorlife.com)

## Conditions: season, clarity, depth, temperature

- Outside edges of shoreline cover are prime zones for prespawn bass. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Bass stage near bluff banks in clear lakes, requiring a steady parallel retrieve. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Outside edges of shoreline cover are prime areas for prespawn bass, especially in slightly deeper water. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Bass often stage and spawn in deeper water near steep-falling shorelines and bluff banks on clear lakes. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Bass tuck under docks or overhanging bushes to protect spawning beds from birds and other predators. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Shorter legs make the frog look smarter and less attention-drawing, mimicking how real frogs swim without fully extending their legs. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures)
- Frog baits are most effective when fished around thick cover such as heavy lily pads, timber, and docks. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- Early summer mornings and late evenings are prime times for catching bass on frogs, though they can also be deadly in the fall. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- Bass will eat frogs when water temperature is consistently 56 degrees or more, regardless of light conditions or time of day. (56 degrees) [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- White frogs are effective when bass are feeding on shad or during cloudy, low-visibility days. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- Popping frogs are ideal for open water, rip rap, docks, and laydowns due to their noise and water displacement. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- Frogs work around various structures like grass, wood, rock, and docks, provided the fish have the opportunity to see the bait. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- Frogs work well near hard bottom where forage is abundant and bass can spawn on or near rocks. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- Frogs are effective in March during pre-spawn conditions when there is lots of cover, as demonstrated on Lake Fork. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- Look for irregularities in thick vegetation such as points, edges, potholes, shade lines, or mixed cover where bass wait to strike. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/)
- Bass can be caught on frogs in various covers including rocks, sea walls, grass, laydowns, and even open water without visible cover. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Frogs can be fished successfully year-round in Florida, even without heavy cover like matted grass or lily pads. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- In early spring, bass in Florida waters will feed on top all day long during cloudy days when water temperatures are cool. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Topwater frog fishing is most effective during early mornings, late evenings, and on overcast days. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Walking a frog over pads is a recommended technique for catching bass in the Kissimmee area of Florida. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Outside edges of shoreline cover are prime prespawn zones. (fieldandstream.com)
> - On clear lakes, bass stage near bluff banks. Cast parallel to the bank and use a steady retrieve rather than a stop-and-go cadence. (fieldandstream.com)
> - You may pick up bedded bass here, but these are prime areas for prespawn fish , especially in slightly deeper water. (fieldandstream.com)
> - On clear lakes, bass often stage and even spawn in deeper water near steep-falling shorelines and bluff banks. (fieldandstream.com)
> - When bass are spawning, they often like to tuck under docks or overhanging bushes to protect their beds from birds and other predators. (fieldandstream.com)
> - The short legs make the frog look “smart,” VanDam says. A real frog doesn’t want to draw attention by fully extending its legs when it swims. (fieldandstream.com)
> - Frog baits work best around thick cover. Heavy lily pads are the classic scenario. But you can also be effective throwing frog lures around timber and even docks. (outdoorlife.com)
> - Early summer mornings and late evenings are prime time for catching bass on frogs. But they can also be deadly in the fall. (outdoorlife.com)
> - Anytime the water temperature is consistently 56 degrees or more, for me it’s game on,” says bass pro and frog expert Ish Monroe. “It can be overcast or sunny, morning, noon, or night—they will eat a frog. (outdoorlife.com)
> - This is an obvious choice when bass are keyed in on shad, but I also like white on cloudy, low vis days. (outdoorlife.com)
> - However, the poppin’ frog will move some water and make noise, which is ideal for fishing open water. In addition to open water, this frog is a great option in when fishing around rip rap, docks, and laydowns. (outdoorlife.com)
> - You can fish a frog around any type of structure—grass, wood, rock, docks, over-hanging trees—as long as they have the opportunity to see it. (outdoorlife.com)
> - Typically, fish are on or near hard bottom, forage is abundant, and bass can spawn on or near the rocks. It’s a perfect setup for frogs. (outdoorlife.com)
> - During Stage 3 of the Bass Pro Tour in March, when I caught eight scorable bass for 34 pounds on day one, it was all with the frog. Great day on Lake Fork, even though it was pre-spawn, there was lots of cover. (outdoorlife.com)
> - Bass are ambush feeders, so look for irregularities in thick vegetation where they might be waiting to strike, like a point, edge, pothole, shade line, or where there’s a mix of cover. (outdoorlife.com)
> - Because I have caught bass on rocks, sea walls, grass, laydowns, and even in open water without any visible cover (myfwc.com)
> - I catch bass on frogs 12 months out of the year here in Florida. Although they certainly work great in the heavy stuff, you really don’t need matted grass or lilly pads (myfwc.com)
> - In April and May, especially on cloudy days, water temps remain just cool enough that fish will sometimes feed on top all day long. (myfwc.com)
> - When: Early mornings, late evenings, and overcast days. How: Walk-the-dog with a spook, chug with a popper, or work a hollow-body frog over pads and grass mats. (fishusa.com)
> - Whether you're punching mats on Okeechobee, walking a frog over Kissimmee's pads, or chasing peacock bass in Miami's canals, the variety and quality are unmatched. (fishusa.com)

## Florida notes

- Florida produces trophy largemouth bass year-round thanks to warm water, Florida-strain genetics, and expansive grass habitat that holds fish in every season. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Florida produces trophy largemouth bass year-round thanks to warm water, Florida-strain genetics, and expansive grass habitat that holds fish in every season. (fishusa.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The popping frog relies on a cupped mouth that collects water and spits it out with every twitch, creating a distinct auditory and visual disturbance. This mechanism makes the lure particularly effective in open pockets, grass-line edges, docks, and lighter cover, where the noise and water displacement can draw attention from a distance. Unlike pointed-nose frogs, which excel in thick mats, the cup shape of a popping frog is better suited for sparse vegetation because it does not snag as easily, allowing you to cover water efficiently around these zones. The bait often imitates baitfish as well as frogs, which is crucial because bass frequently feed on forage like bluegill and shad rather than just amphibians. This dual imitation expands the range of situations where the lure can trigger a strike, especially when fish are not specifically targeting frogs.
>
> To a bass, the presentation looks like a struggling prey item moving across the surface. The rubber-tassel legs maintain action at any speed, creating a lifelike profile that mimics the movement of real frogs or small fish. When you pause the retrieve, the bait sits still, allowing the fish to turn its head and compress the bait before it commits. This pause is critical because bass often follow the bait to the boat or wait for it to stop before striking. The noise from the popping action, combined with the visual disturbance of the legs, triggers a predatory response, especially in stained water where visibility is limited. The bait’s ability to make noise and move water is particularly effective in open water, riprap, and around laydowns, where bass can easily see and hear the lure from a distance.
>
> The feeding behavior it triggers is often aggressive and immediate, especially during early summer mornings and late evenings when bass are actively feeding near the surface. In stained conditions, the noise and visual cues of the popping frog can attract bass that might otherwise ignore a silent bait. The lure’s design allows it to be walked across the water surface, creating a sashaying motion that mimics a struggling prey item. This motion is particularly effective around grass edges and docks, where bass often stage to ambush forage. The combination of noise, movement, and the bait’s ability to pause and sit still makes it a versatile tool for triggering strikes in a variety of summer conditions.
>
> ### Building the setup
>
> Start by selecting a hollow-body frog with a cupped mouth, as this design excels in lighter cover and creates the necessary surface disturbance. The cup collects debris more readily than a pointed nose, making it ideal for open pockets, grass-line edges, and docks. For the rod, choose a medium-heavy to heavy power model between seven and eight feet long with a fast action. This backbone provides the control needed to manage slack and set the hook through the thick lips of a largemouth bass. Pair this with a quality reel that has a fast gear ratio, such as 8.1:1 or 8.2:1, to retrieve quickly and manage line tension effectively. Spool the reel with 50 to 65 pound-test braided line. This heavy braid is essential for punching through vegetation and providing the strength required to land trophy bass without breaking. Avoid using lighter line, as it lacks the abrasion resistance needed for heavy cover applications.
>
> Tie the line to the front eyelet of the treble hook using a Palomar knot. Clinch knots tend to slip when tied with slick braided line, so the Palomar knot offers a more secure and less bulky connection. This reduced bulk helps prevent the frog from snagging on thin grass stems during the initial cast. Ensure the hook points are aligned with the frog's body axis so the bait swims straight and presents a natural profile. If you are fishing in extremely matted vegetation, consider switching to a standard or pointed-nose frog, as the popping frog's cup may hang up in thick mats. For lighter cover, the popping frog is the superior choice. You may also add worm rattles or cat bells inside the legs for noise, which is particularly effective when fishing open water. Avoid using scents, as they are unnecessary for this technique.
>
> Before casting, check that the bait runs true in the water. The frog should sit nose-up, with the cupped mouth breaking the surface. If the legs are too long, they may create excessive drag, making it difficult to walk the bait across the surface. Trim the legs carefully to reduce drag, but do not trim them when using a specific retrieve technique that relies on full leg action. The goal is to mimic a baitfish or frog swimming naturally. A slightly heavier body helps maintain buoyancy and pop consistently, even in choppy water conditions. Once the bait is rigged correctly, you are ready to test it in the water. Cast to a hole in the grass and let it fall to create a flutter that mimics a real frog swimming below the grassline. Observe how the bait moves and adjust your retrieve accordingly. This initial test ensures that your setup is optimized for the conditions you will encounter.
>
> ### Choosing the gear
>
> Choosing the right gear for popping frog fishing is essential for controlling the bait and setting the hook effectively. A rod between 7 and 8 feet long with heavy to extra-heavy power and a fast action provides the necessary backbone to set the hook through the thick lips of a largemouth bass. This rod length and power combination allows you to manage slack and retrieve quickly, which is crucial when fishing around cover. A stiff flipping rod paired with 50 or 65-pound-test braided line is a common setup for this technique, as the braid’s low stretch allows for a solid hookset. The line’s strength is important for controlling large bass in heavy cover, where a lighter line may break. The braid’s slickness also helps reduce drag, making it easier to walk the bait across the surface.
>
> The reel choice is equally important. A quality reel with plenty of line capacity spooled with 50 or 65-pound braid is recommended. A fast gear ratio, such as 8.1:1 or 8.2:1, helps manage slack and retrieve quickly, which is essential when fishing around cover. The reel’s capacity ensures you have enough line to fight a large bass, while the fast gear ratio allows you to retrieve the bait efficiently. The combination of a stiff rod and a fast reel provides the control needed to walk the bait across the surface and set the hook effectively. The gear ratio also helps you manage the bait’s movement, allowing you to create the desired sashaying motion that mimics a struggling prey item.
>
> The line and weight choices affect the feel, depth control, and hookups. A 50 to 65-pound-test braided line provides the strength needed to control large bass in heavy cover, while the low stretch allows for a solid hookset. The line’s slickness reduces drag, making it easier to walk the bait across the surface. The weight of the bait should be light enough to allow it to pop and splash, but heavy enough to maintain buoyancy. A slightly heavier body helps it maintain buoyancy and pop consistently, even in choppy water conditions. The combination of a stiff rod, a fast reel, and a strong line provides the control needed to fish the bait effectively, while the bait’s weight and buoyancy ensure it presents naturally and triggers strikes.
>
> ### Working the bait
>
> The popping frog relies on a cupped mouth to spit water, creating a disturbance that draws attention in open pockets or along grass-line edges. You drive the action with your rod rather than the reel, keeping the tip down and jerking to walk the lure across the surface. This method allows the bait to sashay side to side, imitating a struggling baitfish or a real frog moving through shallow water. When you reach a spot where the fish are not responding to movement, pause the retrieve entirely. Letting the bait sit still for a moment allows the bass to turn its head and compress the lure, which is often the trigger needed for a strike. A slight twitch after a pause of about a minute can also trigger a strike from a bass resting on its bed, so do not rush the presentation.
>
> Controlling depth is less about sinking the bait and more about managing its interaction with the surface and light cover. The hollow body provides buoyancy, keeping the frog nose-up, while the rubber legs add action. If you find the legs are creating too much drag, trimming them can make it easier to walk the bait, though some anglers prefer leaving them intact for a specific retrieve style. In extremely matted vegetation, the cup may hang up, so you might switch to a pointed-nose frog, but in lighter cover, the popping frog excels. You can also add noise by inserting rattles into the body, which is particularly effective when fishing open water or near riprap where sound carries.
>
> Reading the bite requires patience and a firm commitment to the hookset. Bass often hold the frog in their mouths without swallowing it, so a gentle pull will result in a missed fish. Wait for a distinct thump or heavy drag on the line, indicating the fish has taken the bait. Then, set the hook hard at the one o'clock or eleven o'clock position to ensure the hook grabs the top of the fish's mouth. Avoid yanking the bait out of the water immediately after the strike, as bass often follow the lure to the boat. Give the fish a second to get the frog in its mouth before swinging for the hookset, ensuring a secure connection that withstands the fight in shallow cover.
>
> ### Reading conditions
>
> Summer offers ideal conditions for topwater frog fishing, as warm water temperatures keep bass actively feeding near the surface. Bass will eat frogs when water temperature is consistently 56 degrees or more, regardless of light conditions or time of day. This makes early summer mornings and late evenings prime times, though the technique can be deadly in the fall as well. In stained water, visibility is reduced, which often encourages bass to rely on sound and vibration. This is where the popping frog shines, as the noise and water displacement created by the cupped mouth can attract fish even when they cannot see the bait clearly. White frogs are particularly effective in these low-visibility scenarios, especially when bass are feeding on shad or during cloudy days.
>
> Light plays a significant role in how you present the bait. Topwater frog fishing is most effective during early mornings, late evenings, and on overcast days, when bass feel safe enough to come to the surface. During these times, you can fish the outside edges of shoreline cover, where bass often stage to protect spawning beds from birds and other predators. If the water is clear, bass stage near bluff banks, requiring a steady parallel retrieve to keep the bait in their strike zone. However, in stained or murky conditions, you can push the bait into lighter cover or open water pockets with more confidence, knowing the bass are less likely to be spooked by your boat's shadow.
>
> Wind and chop can actually enhance the presentation by masking the sound of your retrieve and adding to the natural disturbance of the water. A slightly heavier frog body helps maintain buoyancy and pop consistently even in choppy water conditions, ensuring the bait continues to attract attention. If the fish are wary, you can push the suction cup backward to reduce the pop sound and make the bait slide side to side, offering a subtler presentation. Adjust your cadence based on the conditions; in calm, clear water, a slow stop-and-go retrieve works well, while in stained, choppy water, a steady and fairly fast presentation can cover more ground and trigger aggressive strikes.
>
> ### Cover and structure
>
> The popping frog excels in lighter cover where its cupped mouth can displace water without catching on debris. Unlike a pointed-nose lure, this design collects more material, making it ideal for open pockets, grass-line edges, docks, and laydowns. You should focus on areas where the bait can move freely, such as the outside edges of shoreline cover or near riprap. These structures often hold forage like bluegill and shad, which draw bass into the strike zone. The noise and water displacement created by the pop are particularly effective in these environments, allowing you to cover water efficiently around sparse vegetation. Avoid thick, matted mats of lily pads or heavy timber, as the cup will hang up frequently. In such dense scenarios, a standard or pointed-nose frog is a better choice because it slides through the vegetation with less resistance. Your goal is to present the bait in a way that mimics a struggling baitfish or a real frog swimming near the surface, rather than forcing it through obstacles that will tangle the line.
>
> When approaching these zones, consider the clarity of the water, especially in stained conditions typical of summer. Bass often stage near bluff banks or tuck under docks to protect themselves from predators, so casting directly at a visible bed can spook them. Instead, cast beyond the target or onto the bank, letting the frog drift into the strike zone. This approach minimizes disturbance and allows the bass to see the bait from a comfortable distance. Look for irregularities in the vegetation, such as points, edges, or potholes, where bass wait to ambush prey. These spots provide a clear sight line for the fish, which is essential for triggering a strike. If you are fishing near hard bottom where forage is abundant, the frog’s action can attract bass that are holding on or near the rocks. The combination of visual and auditory cues from the pop makes it a versatile tool for these specific structures.
>
> To execute the cast, use a stiff flipping rod paired with 50 to 65-pound-test braided line. This setup provides the backbone needed to control the lure in heavy cover and set the hook through the thick lips of a largemouth bass. A fast gear ratio reel helps manage slack and retrieve quickly, which is crucial when working the frog around docks or laydowns. As you cast, ensure the line is clear of debris to prevent immediate tangles. Once the frog lands, allow it to sit still for a moment before beginning your retrieve. This pause gives the bass time to locate the bait and commit to the strike. By focusing on the right cover and using the correct approach, you can maximize your chances of success with the popping frog in summer conditions.
>
> ### Mistakes and fixes
>
> One of the most frequent errors is casting directly at a visible bed or a bass holding in open water. This direct approach often spooks the fish before the lure even lands, causing it to dive deep and end the encounter. To correct this, cast beyond the target or onto the bank, allowing the frog to drift or walk toward the fish from an angle that feels less threatening. This indirect presentation keeps the bass comfortable and increases the likelihood of a strike when the bait arrives in its strike zone.
>
> Another common issue is setting the hook too gently or too early. Bass often hold the frog in their mouths without swallowing it, so a soft set rarely penetrates the thick lips. Additionally, yanking the bait out of the water immediately after a strike can dislodge the hook. Instead, wait for a second to let the fish fully commit, then swing the rod hard to the one o'clock or eleven o'clock position. This ensures the hook grabs the top of the mouth securely, accounting for the natural way bass take topwater baits.
>
> Using the wrong rod power for the cover is another significant mistake. A rod that is too light struggles to control a large bass in heavy vegetation, often leading to lost fish when the line is under tension. Pairing a stiff flipping rod with fifty to sixty-five pound-test braided line provides the necessary backbone to punch through cover and set the hook effectively. This setup ensures you have the leverage to manage slack and retrieve quickly when a fish is on the line, reducing the chance of the line snapping or the hook tearing free.
>
> ### Adjusting when it is not working
>
> When the frog is not producing strikes, the first adjustment to consider is the speed and cadence of your retrieve. If the fish are not responding to a moving presentation, pause the frog to allow them to dictate the desired presentation. A brief pause often triggers a strike as the bass turns its head and compresses the bait. If the fish are wary, push the suction cup backward to reduce the pop sound and make the bait slide side to side, creating a subtler disturbance that may entice a hesitant bass.
>
> Next, adjust the location of your casts. Focus on irregularities in thick vegetation such as points, edges, potholes, or shade lines where bass wait to strike. These areas provide ambush points for fish holding near grass edges, docks, or laydowns. If you are fishing open water, ensure you are targeting areas where forage is abundant, such as near riprap or hard bottom where bass can spawn or feed. Moving to a different structure type can often unlock a bite that was elusive in the previous spot.
>
> If changes in speed and location do not yield results, consider altering the color of your frog. White frogs are particularly effective when bass are feeding on shad or during cloudy, low-visibility days. In stained or tannic waters, a lighter color can provide the contrast needed for the fish to see the bait. Finally, if the cover is extremely matted and the popping frog is hanging up, switch to a standard or pointed-nose frog. This change in profile reduces drag and allows you to work the same area without the constant frustration of snags.
>
> ### Adapting it to stained, grassy and tannic waters
>
> In stained or tannic waters, visibility is reduced, which changes how bass interact with topwater baits. The cupped mouth of a popping frog creates noise and water displacement, making it an ideal choice for these conditions. The sound and splash travel through the water, alerting bass to the presence of prey even when they cannot see the lure clearly. This makes the popping frog particularly effective around grass-line edges, docks, and laydowns, where the disturbance can draw fish out of the cover.
>
> When fishing in these waters, focus on the edges of grass mats and areas with mixed cover. Bass often hold near these boundaries to ambush forage like bluegill or shad. The popping frog’s ability to walk across the surface and imitate baitfish makes it a versatile option in these environments. Use a steady and fairly fast presentation to cover water efficiently, but be prepared to pause near open holes in the vegetation where bass often strike on the stop.
>
> In stained water, the color of your frog can be less critical than the action it produces. However, lighter colors like white can still provide a subtle contrast that helps the fish locate the bait. The key is to create a disturbance that the bass can detect through their lateral line and hearing. By combining the noise of the popping frog with a strategic presentation near cover, you can maximize your chances of success in these challenging conditions.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Tie the line directly to the front eyelet of the treble hook to keep the frog nose-up in the water. *(judge: plausible)*
> - Using a Palomar knot reduces bulk at the connection point, preventing the frog from snagging on thin grass stems. *(judge: plausible)*
> - Ensure the hook points are aligned with the frog's body axis so the bait swims straight and presents a natural profile. *(judge: plausible)*
> **Gear**
> - A seven-foot medium-heavy rod offers the necessary backbone to set the hook through the thick lips of a largemouth bass. *(judge: supported)*
> - Choosing a frog with a slightly heavier body helps it maintain buoyancy and pop consistently even in choppy water conditions. *(judge: plausible)*
> **Retrieve**
> - Retrieving the frog in short, erratic hops mimics a struggling prey item, triggering aggressive strikes from nearby bass. *(judge: plausible)*
> - Pausing the retrieve for two seconds after each hop gives the bass time to locate and commit to the bait. *(judge: plausible)*
> - Keeping the rod tip high during the retrieve helps the frog pop and splash, creating a visual and auditory disturbance. *(judge: plausible)*
> - Feeling for a distinct thump or heavy drag on the line indicates a fish has taken the bait, signaling the need to set the hook. *(judge: plausible)*
> **Mistakes**
> - Setting the hook too gently often results in a missed fish because the bass holds the frog in its mouth without swallowing it. *(judge: plausible)*
> - Retrieving the frog too fast prevents it from making proper pops, reducing its ability to attract attention from bass. *(judge: plausible)*
> - Failing to clear the line of debris before casting can cause the frog to tangle or hang up immediately upon entry. *(judge: plausible)*
> - Using a rod that is too light makes it difficult to control a large bass in heavy cover, leading to lost fish. *(judge: plausible)*
> **Conditions**
> - Popping frogs perform exceptionally well in warm summer months when bass are actively feeding near the surface. *(judge: plausible)*
> - Clear water conditions allow the frog's movement and splash to be seen from a distance, increasing the strike rate. *(judge: plausible)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Catalog baits for this technique (owned class, not yet inventoried)

- [[cat-spro-bronzeye-frog-60|SPRO Bronzeye Frog 60]]
- [[cat-spro-bronzeye-frog-65|SPRO Bronzeye Frog 65]]

## Waters with matching cited cover

- [[loc-lake-george|Lake George]] (cited cover: docks, grass-edges, riprap, shallow-grass)
- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: docks, grass-edges, laydowns, shallow-grass)
- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: docks, grass-edges, laydowns, shallow-grass)
- [[loc-lower-st-johns-river|Lower St. Johns River (Jacksonville to Palatka)]] (cited cover: docks, grass-edges, riprap, shallow-grass)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: docks, grass-edges, laydowns, shallow-grass)
- [[loc-doctors-lake|Doctors Lake]] (cited cover: docks, grass-edges, shallow-grass)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: docks, grass-edges, shallow-grass)
- [[loc-lake-grandin|Lake Grandin]] (cited cover: docks, grass-edges, shallow-grass)

## Field protocols (AI-generated)

- [[proto-popping-frog|Popping Frog protocols]]
- [[proto-frogging-pads|Frogging Lily Pads protocols]]

## Related techniques

- [[tech-popper|Popper]]
- [[tech-hollow-body-frog|Hollow-Body Frog (Mat Fishing)]]
- [[tech-toad-walking-frog|Toad / Walking Frog]]
- [[tech-chugger|Chugger]]
- [[tech-buzzing-topwater|Buzzing Topwater (Pop-R Style)]]

> [!attention]- Not found / dropped
> - north florida specific guidance (hydrilla edges, tannic water, tidal rivers, Rodman, Lake George)
> - depth range
> - line test/rod specs for ponds
> - clarity preference for popping frogs
> - 14 claims dropped: quote not verified verbatim or page not fetchable

> [!methodology-and-sources]- Sources
> - Tackle Warehouse - Hollow Body Frog Gear Guide: https://www.tacklewarehouse.com/bass-fishing/gear-guides/hollow-body-frog-patterns-techniques-for-bass-fishing.html (quality: high)
> - Outdoor Life - Frog fishing for bass guide: https://www.outdoorlife.com/frog-fishing-hacks-for-bass/ (quality: medium)
> - Major League Fishing - Randall Tharp: Fine Points of Frogging Tackle Part 2: https://majorleaguefishing.com/featured/randall-tharp-the-fine-points-of-frogging-tackle-part-2/ (quality: high)
> - www.fieldandstream.com: https://www.fieldandstream.com/stories/fishing/freshwater-fishing/how-to-fish-for-bass-with-topwater-frog-lures (quality: medium)
> - www.outdoorlife.com: https://www.outdoorlife.com/fishing/how-to-catch-bass-on-frog-baits/ (quality: medium)
> - myfwc.com: https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/ (quality: medium)
> - www.fishusa.com: https://www.fishusa.com/learn/florida-bass-fishing/ (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-popper|Popper]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-hollow-body-frog|Hollow-Body Frog (Mat Fishing)]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-wire-baits-frogs|Wire Baits and Frogs]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

