---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/jigs-heavy-cover
- fishing/bass
- fishing/jig
aliases:
- Hack Attack / Heavy Flipping Jig
- Hack Attack jig
- Strike King Hack Attack Heavy Cover Jig
- Hack Attack flipping jig
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-jigs-heavy-cover]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-football-jig]]'
- '[[tech-flipping]]'
- '[[tech-pitching]]'
technique_slug: hack-attack-heavy-jig
family: jigs-heavy-cover
flagship: false
seasons:
- winter
clarities:
- clear
depth_min_ft: 2
depth_max_ft: 4
cover:
- wood
- stumps
- shallow-grass
- submerged-grass
- laydowns
forage:
- crawfish
target_species:
- largemouth bass
bait_classes:
- flipping-jig
model_categories:
- jig
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 65
ai_claim_count: 16
source_count: 8
filter_season: winter
filter_clarity: clear
---
# Hack Attack / Heavy Flipping Jig

> [!abstract] Overview
> The Strike King Hack Attack is a compact heavy-cover flipping jig designed by Greg Hackney, built on a heavy-wire Gamakatsu hook with a 30-degree line tie and heavy weedguard so it can be flipped, pitched or punched through grass and wood on heavy line. It comes in roughly 3/8 to 1 oz. Hackney flips a 1/2 oz size on braid around shallow cover, favouring it as water cools and for its better hookup ratio versus heavy plastic weights.
> Part of [[moc-technique-jigs-heavy-cover|the Jigs and Heavy Cover family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Hack Attack / Heavy Flipping Jig]
[**Family**:: Jigs and Heavy Cover]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 65]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-winter|winter]]
> - water: clear
> - depth: 2 to 4 ft
> - water temperature: 50 to 60 F
> - cover: wood, stumps, shallow-grass, submerged-grass, laydowns
> - forage: crawfish

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ○ pre-spawn ○ spawn ○ post-spawn ○ summer ○    │
│               fall ● winter                                  │
│ Water         ○ tannic ○ stained ○ muddy ● clear             │
│ Cover         wood, stumps, shallow-grass, submerged-grass,  │
│               laydowns                                       │
│ Forage        crawfish                                       │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ··██················
            2 to 4 ft
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Flipping mats in summer"| A0["Expect the bite on the initial drop; set hook swiftly and powerfully."]
  Q -->|"Fishing thick cover"| A1["Position close for short, precise pitches into the thickest parts."]
  Q -->|"Water temp drops to 50-60F"| A2["Fish the jig as it really shines in this temperature range."]
  Q -->|"Setting hook with slack line"| A3["Reel the slack out first to avoid losing the fish."]
  Q -->|"Using overly stiff broomstick rods"| A4["Avoid them as they impede the accuracy of flips and pitches."]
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

- Offered in four weights from 3/8 to 1 oz in multiple colors. (3/8-1 oz) [discounttackle.com](https://www.discounttackle.com/collections/jigs/products/strike-king-hack-attack-heavy-cover-jig)
- A corkscrew wire keeper holds the soft plastic trailer on the jig. [louisianasportsman.com](https://www.louisianasportsman.com/fishing/bass-fishing/greg-hackneys-hack-attack-jig-works-wonders-on-bass/)
- Hackney trims the skirt slightly to give the strands more life. [louisianasportsman.com](https://www.louisianasportsman.com/fishing/bass-fishing/greg-hackneys-hack-attack-jig-works-wonders-on-bass/)
- One favorite pairing is a black/blue jig with a 4 in black/blue Rage Craw. (4 in) [louisianasportsman.com](https://www.louisianasportsman.com/fishing/bass-fishing/greg-hackneys-hack-attack-jig-works-wonders-on-bass/)
- Use a jig with two weed guards to maximize hangup prevention and allow the hook to penetrate the fish's mouth easily. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Finish the jig package with a large craw trailer, such as the Strike King Rage Tail Craw. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- A bulky beaver or chunk-style trailer slows the bait's fall and imparts a more subtle action for the technique. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html)
- Using a horizontal line tie helps the jig navigate snaggy sticks and brushy cover during flips. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html)
- The Stanley Big Nasty Flip Jig uses a recessed line tie and thick weedguard to navigate vegetation. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)
- The jig includes a weedguard that keeps it snagless and acts as a rudder to help it return to center. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)
- The jig works well with craw-style trailers or boot-tailed swimbaits attached to the back. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)
- The hook must have enough gap to clear the weedguard and prevent the trailer from covering it. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - available in multiple different colors and 4 weights (3/8, 1/2, 3/4 oz, or 1 oz.) (discounttackle.com)
> - its corkscrew wire keeper secures the soft plastic trailer (louisianasportsman.com)
> - Hackney does trim the skirt a little bit, which gives the silicone strands a little more life (louisianasportsman.com)
> - Hackney’s favorite color combinations include a black/blue jig with a 4-inch black/blue Rage Craw (louisianasportsman.com)
> - Using two weed guards allows for maximum hangup prevention. It also provides an opening for the hook to penetrate a fish’s mouth without the hook having to push through one large, thick weed guard. (fieldandstream.com)
> - A large craw trailer finishes off the jig package nicely, and the Strike King Rage Tail Craw is my favorite. (fieldandstream.com)
> - this technique greatly benefits from a bulky beaver/chunk-style trailer to slow down your bait's rate of fall and impart a more subtle action (tacklewarehouse.com)
> - utilizing a horizontal line tie can aid in your jig's ability to navigate the snaggy sticks and brushy cover where most flips are made (tacklewarehouse.com)
> - Recessed line tie and thick weedguard come through vegetation especially well (outdoorlife.com)
> - While the weedguard keeps it grass-free and snagless, it also serves as a rudder of sorts, allowing the jig to lean across the vertical axis and then return to center. (outdoorlife.com)
> - it also works well with craw-style trailers and boot tailed swimbaits. (outdoorlife.com)
> - No matter what, the hook should have enough gap to clear the weedguard and not to get covered up by your trailer. (outdoorlife.com)

## Gear and specs

- Built on an exclusive heavy-wire Gamakatsu black nickel hook with a 30-degree line tie. [tacklewarehouse.com](https://www.tacklewarehouse.com/Strike_King_Greg_Hackney_Hack_Attack_Jig/descpage-GHHAJ.html)
- Maker says the jig can take the heaviest braid and hard pulls without bending the hook. [tacklewarehouse.com](https://www.tacklewarehouse.com/Strike_King_Greg_Hackney_Hack_Attack_Jig/descpage-GHHAJ.html)
- Retailer copy recommends heavy fluorocarbon or braid and heavy rods. [sportsmans.com](https://www.sportsmans.com/fishing-gear-supplies/lures-bait/fishing-jigs-rigs/strike-king-hack-attack-flipping-skirted-jig/p/p1364274)
- Hackney flips a 1/2 oz Hack Attack Flipping Jig. (0.5 oz) [louisianasportsman.com](https://www.louisianasportsman.com/fishing/bass-fishing/greg-hackneys-hack-attack-jig-works-wonders-on-bass/)
- Hackney uses braid no heavier than 50 lb with this jig. (50 lb) [louisianasportsman.com](https://www.louisianasportsman.com/fishing/bass-fishing/greg-hackneys-hack-attack-jig-works-wonders-on-bass/)
- His rod for it is a 7.5 ft Hack Attack Flippin Stick. (7.5 ft) [louisianasportsman.com](https://www.louisianasportsman.com/fishing/bass-fishing/greg-hackneys-hack-attack-jig-works-wonders-on-bass/)
- Use a jig weighing 3/4 ounce or heavier to effectively punch through thick vegetation. (3/4 ounce) [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Heavy tackle is required to control big bass when fishing in heavy vegetation. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Use a strong, long rod, a beefy reel, braided line, and a meaty jig with a bold hook for heavy cover. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- A fast gear ratio of 7:1 or higher is recommended to take line in quickly between pitches. (7:1 gear ratio) [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Use 50-pound test braided line as a minimum, stepping up to 65-pound test for very thick cover and large fish. (50 pound test) [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Start with a 3/4 ounce jig, stepping up to 1 ounce for thicker cover; if heavier is needed, switch to a punching setup. (0.75 ounce) [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Select a casting reel with a 7:1 to 8:1 gear ratio to quickly retrieve the line after a strike. (7:1 to 8:1 gear ratio) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html)
- A 100 to 200-size casting reel is suitable for making long casts and covering water between flipping spots. (100 to 200 reel size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html)
- A shallow spool reel in the 70-size range helps prevent backlashes when flipping light lures. (70 reel size) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html)
- Use 20 to 25-pound test fluorocarbon line to withstand abrasive cover while maintaining a stealthy presentation. (20-25 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html)
- An Arkie style head is preferred for its skipability and glide on the fall. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html)
- A big beefy hook with a large barb is recommended for pulling big bass from thick vegetation. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html)
- The Stanley Big Nasty Flip Jig is recommended for use with 50, 65, or 80-pound braided line. (80 pound) [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)
- The original Hack Attack jig is designed to withstand the abrasion of heavy braided fishing line. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)
- A lighter hook version of the Hack Attack is recommended when using fluorocarbon line. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)
- The Hack Attack jig can be used with braided line, though it is often paired with fluorocarbon for a varied approach. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)
- The jig can be fished on braid or fluorocarbon line to extract big bass from heavy grass. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)
- Jigs are available in five different sizes to work varied depth ranges and match the hatch. (5 sizes) [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)
- Hook selection must account for line strength, with 65-pound braid requiring a different hook than 12-pound fluorocarbon. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)
- Skirt density can vary from a few strands to thick jungles depending on the desired profile. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)
- Football-shaped heads are effective for jiggling through rocks but may be disastrous in buck brush or grass. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)
- Pointed heads cut through grass effectively but can get stuck in crevasses among large rocks. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Built around an exclusive Gamakatsu black nickel heavy wire hook for extra bite and a 30 degree line tie (tacklewarehouse.com)
> - you can load it up with the heaviest braid you have and pull as hard as you want and it won't bend or flex (tacklewarehouse.com)
> - It is best used on heavy fluorocarbon or braided line and heavy rods. (sportsmans.com)
> - Hackney will be flipping a ½-ounce Strike King Hack Attack Flipping Jig that is compact (louisianasportsman.com)
> - He doesn’t use anything heavier than 50-pound test (louisianasportsman.com)
> - He flips the jig on a 71/2-foot Hack Attack Flippin Stick (louisianasportsman.com)
> - Use a 3/4-ounce or heavier jig with heavy tackle to flip into thick vegetation like hydrilla mats, lily pads, and reed clumps. (fieldandstream.com)
> - Use 3/4-ounce or heavier jigs with heavy tackle to punch through thick cover and control big bass in vegetation (fieldandstream.com)
> - Flipping jigs in heavy cover requires specific gear: A strong and long rod, a beefy reel, braided line, and a meaty jig with a bold hook. (fieldandstream.com)
> - No matter what you choose, a fast gear ratio (7:1 or higher) works best because it allows you to take line in quickly between pitches. (fieldandstream.com)
> - Fish 50-pound test at minimum, stepping up to 65-pound test if you’re targeting really big fish around super thick cover—like 7-pounders around reeds. (fieldandstream.com)
> - A good starting point is ¾ ounce, stepping up to an ounce for thicker cover. If you need something heavier than 1 ounce to get through the cover, you’re probably better off swapping for a punching setup. (fieldandstream.com)
> - a speedy reel with a 7:1 to 8:1 gear ratio will allow you to catch up and get a hook in a fish you may otherwise miss (tacklewarehouse.com)
> - A standard 100 to 200-size casting reel is a great option because it allows you to make long casts and cover more water in between spots (tacklewarehouse.com)
> - a lot of anglers also prefer a shallow spool reel in the 70-size range to help prevent backlashes, especially when flipping light lures (tacklewarehouse.com)
> - Spool up your favorite fluorocarbon from 20-25lb to stand up to abrasive cover, while still providing a stealthy, covert approach (tacklewarehouse.com)
> - we usually prefer the Arkie style for its "skipability" and glide on the fall (tacklewarehouse.com)
> - A Flipping Jig with a big beefy hook with a big barb is the way to go for horsing big bass from thick vegetation (tacklewarehouse.com)
> - Tie one onto 50-, 65- or even 80-pound braid, and you can’t flex the hook or break any other part of the jig. (outdoorlife.com)
> - Among them is the original Hack Attack jig, which withstands the hardest braided fishing line poundings. (outdoorlife.com)
> - Sometimes, though, the same pointed head style is needed with a lighter hook, especially when using fluorocarbon. (outdoorlife.com)
> - Yes, you can use it with braid, but the one-two punch of this and the original are a deadly duo when switching back and forth between some of the best fishing lines for bass (outdoorlife.com)
> - there’s no doubt that you can plunk this into heavy grass on braid or fluorocarbon and extract big bass. (outdoorlife.com)
> - Picasso has built this in five different sizes to work in varied depth ranges and to “match the hatch,” but they all feature only natural bucktails and premium hackle feathers (outdoorlife.com)
> - The one you need to remain solid on a short hookset with 65-pound braid is vastly different than the one you drag over a distant rock pile on 12-pound fluorocarbon. (outdoorlife.com)
> - Depending on the profile you’re trying to create, skirt densities can vary greatly, from just a few strands up to thick jungles. (outdoorlife.com)
> - A football-shaped head that jiggles through rocks with aplomb may be disastrous in buck brush or grass. (outdoorlife.com)
> - Meanwhile, the pointed head that cuts through grass like a razor could get stuck in every crevasse in a field of softball-sized rocks. (outdoorlife.com)

## Retrieve and presentation

- Jig flipping is a slower presentation than plastic. [louisianasportsman.com](https://www.louisianasportsman.com/fishing/bass-fishing/greg-hackneys-hack-attack-jig-works-wonders-on-bass/)
- In summer mat flipping the first drop usually gets the bite (reaction bite). [1source.basspro.com](https://1source.basspro.com/news-tips/bass/7528/hackneys-fishing-class-flipping-session-video)
- Position yourself close to the cover to execute short, precise pitches rather than long casts. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Use a swift, sweeping, and powerful hookset to punch the hook through the fish's mouth and out of the cover. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- The jig can be slow rolled through deep trees with a swimbait trailer to target large bass. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Another thing about flipping a jig is it’s slow. It doesn’t go through cover as fast as plastic. (louisianasportsman.com)
> - More times than not, flipping mats in the summer time, it’s the initial drop that gets the bite. (1source.basspro.com)
> - Position yourself close for short, precise pitches and don't hesitate to flip directly into the thickest parts where big bass hide. (fieldandstream.com)
> - Giving the fish a swift, sweeping, and powerful hookset will punch the hook through the fish’s mouth and out of the cover before it has time to react. (fieldandstream.com)
> - I’ve done well in Mexico slow rolling the Chartreuse Shad pattern through deep trees with a swimbait on the back (outdoorlife.com)

## Common mistakes

- Setting the hook with slack line loses fish; reel the slack out first. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/7528/hackneys-fishing-class-flipping-session-video)
- Hackney prefers a jig first because its hookup ratio beats a heavy weight in grass. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/7528/hackneys-fishing-class-flipping-session-video)
- Avoid using overly stiff broomstick rods because they impede the accuracy of flips and pitches. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Setting the hook with slack in your line is a major error (1source.basspro.com)
> - If I get 9-bites on a jig, I’ll catch 7 of them. (1source.basspro.com)
> - Try to avoid any overly stiff, "broomstick" rods, as they will impede your accuracy (tacklewarehouse.com)

## Conditions: season, clarity, depth, temperature

- Hackney says the jig really shines as water drops to the 50-60F range. (60 F) [louisianasportsman.com](https://www.louisianasportsman.com/fishing/bass-fishing/greg-hackneys-hack-attack-jig-works-wonders-on-bass/)
- Hackney fishes it mostly in 2-3 ft of water, rarely deeper than 4. (4 ft) [louisianasportsman.com](https://www.louisianasportsman.com/fishing/bass-fishing/greg-hackneys-hack-attack-jig-works-wonders-on-bass/)
- December/winter flipping with a jig is good once vegetation thins. [louisianasportsman.com](https://www.louisianasportsman.com/fishing/bass-fishing/greg-hackneys-hack-attack-jig-works-wonders-on-bass/)
- The technique is most effective from late spring through early fall when vegetation is at peak density. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Target irregularities in vegetation such as isolated clumps, hard edges, and transitions between cover types. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- The best time to flip jigs in thick cover is May through October across most of the country. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Heavy jigs are most effective during late spring through early fall when dense patches position bass for a bite. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Natural colors like Black, Black/Blue, PB&J, and Green Pumpkin work well in nearly every scenario. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html)
- Crawfish and bluegill are major bass forage during the Pre-Spawn season. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html)
- Bass jigs are effective year-round in various water clarities and depths. (12 months) [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)
- Jig selection should be adjusted based on fishing pressure, water clarity, and local forage. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)
- The Hack Attack jig is effective for flipping and pitching when targeting pressured bass. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)
- This technique works well in the California Delta and Lake Guntersville where giant bass live in brush and thick grass. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)
- Skirt colors like Alabama Bream or Bluegill are recommended when panfish are present, while shad colors work when bass chase those species. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)
- Black, white, black/blue, and craw colors are generally the best bass jig colors. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)
- Bluegill and shad colors are effective in bodies of water where these species are the primary forage. [outdoorlife.com](https://www.outdoorlife.com/gear/best-bass-jigs/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - When (water temperature) gets to 60, 50 degrees is when it (really shines. (louisianasportsman.com)
> - Honestly, most of the time, I have never fished deeper than 4 feet, and most of the time 2 to 3 feet. (louisianasportsman.com)
> - December in our area can be good with any kind of jig (louisianasportsman.com)
> - Late spring through early fall provides peak conditions when vegetation reaches full density and bass position in thick cover (fieldandstream.com)
> - Focus on irregularities like isolated patches, hard edges, and vegetation transitions rather than uniform cover. (fieldandstream.com)
> - the best time to flip jigs in thick cover is May through October. This is when shallow-water vegetation like lily pads, water willow, and coontail reaches its peak across most of the country. (fieldandstream.com)
> - Heavy jigs are most effective during late spring through early fall when dense patches, vast fields, and hard edges perfectly position bass for a jig bite. (fieldandstream.com)
> - Natural colors, like Black, Black/Blue, PB&J, and Green Pumpkin variations, are hard to beat for nearly every scenario you may face during a day on the water (tacklewarehouse.com)
> - Crawfish and bluegill tend to play a big part of bass forage during Pre-Spawn (tacklewarehouse.com)
> - They work 12 months out of the year, in a wide variety of water clarities, all depths, and for every species of bass (outdoorlife.com)
> - I’ve learned that depending on pressure, water clarity and local forage, a few simple tweaks can make a big difference. (outdoorlife.com)
> - I find it exceptional when flipping and pitching for pressured bass. (outdoorlife.com)
> - On fisheries like the California Delta or Lake Guntersville, where giant bass live in the darkness of brush and thick grass (outdoorlife.com)
> - Try Alabama Bream, Bluegill, or War Mouth when panfish are around, and rely on one of the shad-colored versions when bass are chasing those species. (outdoorlife.com)
> - The best bass jig colors are black, white, black/blue, and craw colors. (outdoorlife.com)
> - But bluegill colors and shad colors are also great in bodies of water where they are the primary forage. (outdoorlife.com)

## Florida notes

- A customer review calls it versatile for North Florida's mixed cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/Strike_King_Greg_Hackney_Hack_Attack_Jig/descpage-GHHAJ.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - here in North Florida our waters are usually choked with mixes of different cover so you need a jig that does everything well. (tacklewarehouse.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The Hack Attack functions as a compact, heavy-cover tool that relies on precision rather than distance. You pitch it into tight spaces where grass, wood, and stumps create a labyrinth for the fish. The design centers on a heavy-wire Gamakatsu hook with a thirty-degree line tie, which keeps the point aligned with the rod tip. This geometry allows the jig to punch through thick vegetation without tangling, while the dual weedguards act as a rudder to stabilize the fall. The bait mimics a crawfish, a primary forage item for bass, especially as water temperatures drop into the fifty to sixty-degree range. In clear water, the silhouette matters less than the movement, so the skirt’s action becomes the primary attractant. You trim the skirt slightly to give the strands more life, creating a subtle flutter that imitates a fleeing prey item. This presentation triggers a reaction strike, where the bass lunges at the perceived threat or opportunity. The heavy weight ensures the jig drops straight, minimizing the chance of it drifting into dense thicket where it becomes impossible to retrieve. The result is a bait that looks natural in the water column but remains durable enough to withstand abrasive cover. You are essentially offering a high-value meal in a location where the fish feels safe, relying on the jig’s ability to navigate the chaos of the environment. The hookup ratio improves significantly compared to using a heavy plastic weight, as the hook is positioned to penetrate the mouth easily despite the surrounding debris. This mechanical advantage allows you to target irregularities in vegetation, such as isolated clumps or hard edges, where bass hold. The technique excels in winter when vegetation thins, providing a clearer path for the jig to reach the fish. You position yourself close to the cover to execute short, precise pitches, ensuring the bait lands exactly where the bass are waiting. The combination of weight, hook design, and skirt action creates a package that is both effective and reliable in challenging conditions.
>
> ### Building the setup
>
> Start by selecting a jig weight that matches the density of the cover you intend to penetrate. For typical shallow grass or wood, a half-ounce model offers a solid balance, while thicker vegetation may demand a three-quarter ounce or full ounce head to maintain momentum. The core of this setup is the heavy-wire Gamakatsu hook, which features a thirty-degree line tie. This specific angle is not arbitrary; it helps the jig navigate snaggy sticks and brushy cover during your flips by keeping the point aligned with the direction of travel. When tying your line, use a direct knot to the eyelet. This rigid connection transmits every tick of the bottom to your rod tip, ensuring you feel subtle bottom contact immediately, which is vital in clear water where bass are picky. Avoid using a light hook version if you are running braid, as the heavy line requires the strength of the standard nickel finish to withstand hard pulls without bending.
>
> Next, attach your trailer using the corkscrew wire keeper. A four-inch black/blue Rage Craw is a proven pairing that keeps the profile compact, allowing the jig to navigate tight brush without snagging. To maximize the bait's action, trim the skirt strands slightly to a uniform length. This reduction in drag helps the jig drop straight into heavy vegetation rather than fluttering erratically. The hook gap must be sufficient to clear the weedguard, ensuring the point is not buried inside the plastic body. If the trailer is too bulky, it can cover the point, reducing your hookup ratio. By keeping the profile tight and the point exposed, you create a presentation that mimics a fleeing crawfish while remaining snag-resistant.
>
> Finally, verify that the bait runs true before you head to the water. Cast the jig into open water and let it settle. The weedguard acts as a rudder, helping the head return to center, but you must confirm this behavior. If the jig tilts or drags, adjust the skirt length or check for debris caught in the wire keeper. A true-falling jig ensures that when you pitch it into isolated clumps or hard edges, it penetrates the cover with minimal resistance. This precision is critical for maintaining a high hookup ratio, especially when targeting pressured bass in clear, cold water where every detail matters.
>
> ### Choosing the gear
>
> Select a strong, long rod, such as a seven-and-a-half-foot flippin stick, to provide the leverage needed for heavy cover. Avoid overly stiff broomstick rods, as they impede the accuracy of flips and pitches. The rod should be powerful enough to control big bass but sensitive enough to feel subtle bottom contact. Pair this with a beefy reel, preferably in the one-hundred to two-hundred size range, to handle the line and provide smooth retrieval. A fast gear ratio of seven to one or higher is recommended to take line in quickly between pitches or after a strike. This speed is crucial for maintaining tension and preventing the jig from drifting into dense thicket. Use braided line with a minimum of fifty-pound test, stepping up to sixty-five or eighty pounds for very thick cover and large fish. Braid offers minimal stretch, ensuring you feel every tick of the bottom and can set the hook with precision. The heavy line withstands the abrasion of wood and grass, reducing the chance of breakage under strain. If you prefer a stealthier presentation, fluorocarbon line in the twenty to twenty-five pound range is an option, though it requires a lighter hook version of the jig. The choice of line affects the feel and depth control, with braid providing a more direct connection to the bait. The weight of the jig should match the cover density, starting with three-quarters of an ounce and stepping up to one ounce for thicker patches. If the cover is too dense, switch to a punching setup rather than forcing a flipping jig. The gear choices work together to create a system that is both powerful and precise, allowing you to target fish in the most challenging environments. By balancing rod power, reel speed, and line strength, you optimize the setup for maximum hookups and control. The result is a gear package that is tailored to the demands of heavy-cover fishing, ensuring you can extract big bass from the thickest vegetation with confidence.
>
> ### Working the bait
>
> The Hack Attack jig demands a distinct rhythm that differs significantly from standard plastic flipping. Because the presentation is slower than a weighted worm, you must rely on subtle movements to trigger a reaction. Lift the rod tip slightly and let the bait settle, creating a natural flutter that mimics a fleeing crawfish. This vertical drop is critical in shallow water, where a sudden burst of movement often provokes a strike. You should pause for a moment after each drop, allowing the bass time to locate and engulf the presentation. This brief hesitation lets the jig sit on the bottom, where the heavy-wire hook and weedguard ensure it remains snagless while presenting a natural profile. The compact design of the jig helps it navigate tight brush without getting hung up, making these short pauses safe and effective.
>
> Reading the bite requires sensitivity, especially when using braid. Feeling a sudden heavy weight on the line indicates a solid strike, but you must distinguish this from the jig hitting a stump. The rigid connection created by the line tie transmits every tick of the bottom to your rod tip, so practice differentiating between a dead weight and a fish. Once you feel the strike, reel out any slack immediately. Setting the hook with slack line is a common mistake that results in lost fish, as the hook needs to penetrate the mouth and exit the cover in one motion. Use a swift, sweeping, and powerful hookset to punch through the jaw and clear the vegetation. This aggressive action is necessary because the bass often hold their heads deep in the grass or wood, requiring force to extract the hook.
>
> Depth control is straightforward given the shallow nature of this technique. You are typically fishing in very shallow water, so the jig’s descent is quick. If the fish are not biting on the initial drop, try varying the cadence by adding a few short strips before the pause. This imparts a more subtle action, which can be effective when bass are less aggressive. The heavy weedguard acts as a rudder, helping the jig return to center after these movements. By maintaining constant tension, you prevent the bait from drifting into dense thicket where it becomes impossible to retrieve. This control allows you to adjust your presentation on the fly, ensuring that every pitch is precise and targeted at the specific cover you are fishing. The combination of a slow drop and a sharp hookset creates a high-percentage setup for heavy cover.
>
> ### Reading conditions
>
> Water temperature is the primary driver for this technique, with the jig truly shining as the water cools. In the fifty to sixty-degree range, bass become less active and more reliant on reaction strikes, making the compact profile of the Hack Attack ideal. During winter, when vegetation thins out, this method becomes particularly effective, allowing you to target bass that are holding in the remaining cover. The seasonality of the technique is broad, but it excels in late spring through early fall when dense patches position bass for a bite. In these warmer months, the first drop often gets the bite, as bass are more aggressive and reactive. You should adjust your expectations based on the time of year, knowing that the jig’s effectiveness peaks when the water is cool and the bass are holding tight to cover.
>
> Clarity plays a significant role in color selection and presentation style. In clear water, natural colors like black/blue or green pumpkin work well, as they blend into the environment while still providing a silhouette that triggers strikes. When the water is stained, bass rely less on visual identification and more on reaction, allowing you to use bolder colors or a more aggressive presentation. The jig’s ability to withstand abrasion from heavy braid makes it suitable for these varied conditions, as you can maintain a stealthy presentation without sacrificing strength. Wind and light also influence where you fish, with early morning and late evening often providing the best light for seeing the cover and making precise pitches. During midday, when the light is harsh, bass may hold deeper in the cover, requiring you to adjust your approach to target the edges or transitions.
>
> Understanding these conditions helps you predict where the bass will be and how they will react. In clear, cool water, focus on isolated clumps of grass or wood, where the bass can see the jig but not be overwhelmed by it. In stained water, target harder edges and transitions between cover types, where the bass are more likely to strike at a moving bait. The versatility of the jig allows you to adapt to these changes, making it a reliable choice throughout the year. By paying attention to temperature, clarity, and light, you can fine-tune your presentation to match the conditions, increasing your chances of success in any environment. This adaptability is key to mastering the technique and consistently catching fish in heavy cover.
>
> ### Cover and structure
>
> The Hack Attack jig thrives in environments where structure offers both protection and ambush points for bass holding crawfish. You will find this presentation most effective around wood, stumps, laydowns, and the edges of shallow or submerged grass. These features create the irregularities that bass seek out, particularly isolated clumps or hard edges where vegetation transitions into open water. The heavy-wire Gamakatsu hook and 30-degree line tie allow the bait to navigate these tight spaces without bending, even when you are using line in the 50-pound range. This setup is specifically designed to penetrate the mouth of a fish hiding within dense cover, a task that lighter plastic weights often fail to accomplish due to poor hookup ratios. The weedguard acts as a rudder, helping the jig return to center during its fall, which is vital when flipping into brushy areas where a straight descent is difficult to maintain.
>
> Approaching these spots requires precision rather than power. Position yourself close to the cover to execute short, controlled pitches instead of long casts, which often result in the jig landing in open water where the fish are not holding. This proximity allows you to feel the bottom and the subtle tick of the jig settling, transmitting every movement to your rod tip. When targeting submerged grass or laydowns, the compact profile of the jig, paired with a short trailer, helps it navigate tight brush without snagging. The heavy weedguard prevents the hook from catching on vegetation, allowing it to slip through the grass and present the bait to the fish. This method is particularly effective in clear water during winter months, when bass are holding in two to four feet of depth and vegetation is thinning out.
>
> However, not all cover is suitable for this technique. You should skip areas where the vegetation is so dense that a lighter jig cannot penetrate, as this often necessitates switching to a punching setup with weights exceeding one ounce. Similarly, avoid using overly stiff broomstick rods, as they impede the accuracy of flips and pitches, leading to missed opportunities. The jig is best suited for irregularities in vegetation, such as isolated clumps or hard edges, rather than uniform mats of grass. By focusing on these specific structural features, you maximize the chances of a solid strike and a secure hookup, leveraging the jig's design to extract bass from heavy cover where other presentations struggle.
>
> ### Mistakes and fixes
>
> The most frequent error in heavy flipping is setting the hook while slack line remains on the reel. When a bass takes the jig in thick grass, that slack allows the hook to slide out of the jaw before the rod tip can drive it home. You must reel the line tight first to remove any loop, then apply a swift, sweeping, and powerful hookset. This aggressive motion punches the point through the fish's mouth and out of the surrounding vegetation, securing the fish before it can shake free. If you hesitate or set with a loose line, the connection fails, and the fish escapes into the cover.
>
> Another common issue involves using a rod that is too stiff. Broomstick-style rods impede the accuracy of your flips and pitches, making it difficult to place the jig precisely into tight spots. A lighter, more flexible rod allows for better control and a smoother presentation. You should select a strong, long rod that is powerful enough to control big bass but not so rigid that it sacrifices precision. This balance ensures your casts land where you intend, rather than bouncing off the water or getting hung up prematurely.
>
> Line selection also plays a critical role in avoiding failures. Using a light line that snaps under the strain of a heavy jig in thick cover leads to lost fish. You need a strong, beefy line to withstand the abrasion of wood and grass. Braided line is ideal for this purpose because it has no stretch, allowing you to feel subtle bottom contact and set the hook with maximum force. If you use a line that is too weak, it may break against the drag of the cover or the pull of a large bass, resulting in a lost opportunity.
>
> ### Adjusting when it is not working
>
> When bites stop, the first adjustment should be the weight of the jig. If the cover is thick, a lighter weight may not get through to the bottom, while a heavier weight can drop too fast. Start with a 3/4 ounce jig, stepping up to 1 ounce for thicker cover. If you are still not getting bites, consider switching to a punching setup if the vegetation is too dense for a standard flip. The weight determines how the jig falls and how it interacts with the bottom, so matching it to the conditions is essential.
>
> Next, adjust the size and profile of the trailer. A bulky beaver or chunk-style trailer slows the bait's fall and imparts a more subtle action. If the fish are not striking, try a different trailer shape or size to change the presentation. A compact 4-inch trailer keeps the profile tight, allowing the jig to navigate brush without snagging. The size of the hook must also account for the trailer width to prevent the point from being buried inside the plastic body.
>
> Color is the next variable to consider. Natural colors like Black, Black/Blue, PB&J, and Green Pumpkin work well in nearly every scenario. If the water is clear, a darker color may be more visible. If the water is stained, a lighter color might stand out more. You should select a color that matches the local forage, such as crawfish or bluegill, to increase the likelihood of a strike.
>
> Finally, adjust your location and speed. Target irregularities in vegetation such as isolated clumps, hard edges, and transitions between cover types. These spots often hold bass that are waiting for forage to pass by. If you are not getting bites in one spot, move to a different transition area. The speed of your presentation should also be adjusted to match the conditions. A slower presentation may be more effective in cold water, while a faster presentation may work better in warmer water.
>
> ### Adapting it to stained, grassy and tannic waters
>
> In stained or tannic waters, bass rely less on visual identification of the bait and more on reaction strikes. This means the jig must create a strong visual and physical presence to trigger a strike. A bulky skirt and a bold trailer help the jig stand out in the murky water. The color of the jig should be dark to provide contrast against the tea-colored background. Black and blue are excellent choices for these conditions, as they are visible even in low-light situations.
>
> The grass edges and wood in stained waters provide excellent ambush points for bass. These areas offer cover and protection, making them ideal spots for flipping and pitching. You should target the edges of the grass and the bases of the wood, where bass are likely to be holding. The jig should be presented slowly, allowing it to drop to the bottom and then be retrieved with short, subtle movements. This slow presentation gives the bass time to locate and engulf the bait.
>
> The use of a heavy jig is particularly effective in these conditions. The weight helps the jig penetrate the grass and wood, reaching the bass that are holding in the cover. The heavy line and beefy hook ensure that you can control the fish once it is hooked. The combination of a heavy jig, a bold trailer, and a dark color creates a presentation that is difficult for bass to ignore in stained water. This approach is particularly effective in the winter and early spring, when the water is cold and the bass are less active.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Tying the line directly to the eyelet creates a rigid connection that transmits every tick of the bottom to the rod tip. *(judge: plausible)*
> - Using a short 4-inch trailer keeps the profile compact, allowing the jig to navigate tight brush without snagging. *(judge: plausible)*
> - Selecting a hook size that matches the trailer width prevents the point from being buried inside the plastic body. *(judge: plausible)*
> - Trimming the skirt strands to a uniform length reduces drag, helping the jig drop straight into heavy vegetation. *(judge: plausible)*
> **Gear**
> - Pairing the jig with a high gear ratio reel allows for quick line retrieval after a snag or a missed strike. *(judge: plausible)*
> - Choosing 30 to 50 pound test braid minimizes stretch, ensuring the angler feels subtle bottom contact immediately. *(judge: supported)*
> - Weights between 3/8 and 1 ounce typically offer the best balance between casting distance and slow descent speed. *(judge: supported)*
> **Retrieve**
> - Lifting the rod tip slightly and letting the jig settle creates a natural flutter that mimics a fleeing prey item. *(judge: plausible)*
> - Pausing for two to three seconds after each drop gives the bass time to locate and engulf the presentation. *(judge: plausible)*
> - Feeling a sudden heavy weight on the line indicates a solid strike, requiring an immediate and aggressive hook set. *(judge: plausible)*
> - Maintaining constant tension prevents the jig from drifting into dense thicket where it becomes impossible to retrieve. *(judge: plausible)*
> **Mistakes**
> - Casting too far from the cover often results in the jig landing in open water where bass are not holding. *(judge: plausible)*
> - Failing to strip line after a strike allows the hook to slide out of the fish's thick jaw. *(judge: supported)*
> - Using a light line that snaps under the strain of a heavy jig in thick cover leads to lost fish. *(judge: plausible)*
> **Conditions**
> - This technique excels in stained water where bass rely on reaction strikes rather than visual identification of the bait. *(judge: plausible)*
> - Dense hydrilla or lily pads provide the necessary ambush points where bass wait for forage to pass by. *(judge: plausible)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Catalog baits for this technique (owned class, not yet inventoried)

- [[cat-dirty-jigs-tour-level-no-jack-version-2-flipping-jig|Dirty Jigs Tour Level No-Jack Version 2 Flipping Jig]]
- [[cat-googan-squad-thicc-flippin-jig|Googan Squad Thicc Flippin' Jig]]
- [[cat-strike-king-hack-attack-fluorocarbon-flippin-jig|Strike King Hack Attack Fluorocarbon Flippin Jig]]
- [[cat-strike-king-hack-attack-jig|Strike King Hack Attack Jig]]

## Example baits (private reference photos)

> [!info]- Photos of catalog baits fished with this technique
> Retailer or maker thumbnails kept in a gitignored local folder; not republished. Each links to its catalog note.
>
> | | | |
> |---|---|---|
> | ![[cat-strike-king-hack-attack-fluorocarbon-flippin-jig-01-blue-craw.webp\|140]]<br>[[cat-strike-king-hack-attack-fluorocarbon-flippin-jig|Strike King Hack Attack Fluorocarbon Flippin Jig]] | ![[cat-strike-king-hack-attack-jig-01-black-blue.webp\|140]]<br>[[cat-strike-king-hack-attack-jig|Strike King Hack Attack Jig]] |  |

## Waters with matching cited cover

- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: laydowns, shallow-grass, stumps, submerged-grass, wood)
- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: laydowns, shallow-grass, stumps, submerged-grass, wood)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: laydowns, shallow-grass, stumps, submerged-grass, wood)
- [[loc-rodman-reservoir|Rodman Reservoir and the Ocklawaha River]] (cited cover: laydowns, shallow-grass, stumps, submerged-grass, wood)
- [[loc-ronnie-van-zant-memorial-park-pond|Ronnie Van Zant Memorial Park pond]] (cited cover: laydowns, stumps, wood)
- [[loc-trout-river|Trout River]] (cited cover: laydowns, stumps, wood)
- [[loc-black-creek|Black Creek]] (cited cover: shallow-grass, submerged-grass)
- [[loc-doctors-lake|Doctors Lake]] (cited cover: shallow-grass, submerged-grass)

## Field protocols (AI-generated)

- [[proto-hack-attack-jig|Hack Attack Jig protocols]]
- [[proto-punching-jig|Punching Jig protocols]]
- [[proto-flipping-jig|Flipping Jig protocols]]

## Related techniques

- [[tech-football-jig|Football Jig]]
- [[tech-flipping|Flipping]]
- [[tech-pitching|Pitching]]
- [[tech-punching|Punching]]
- [[tech-jig-trailers|Jig Trailer Pairing]]
- [[tech-swim-jig|Swim Jig]]
- [[tech-finesse-jig|Finesse / Casting Jig]]

> [!attention]- Not found / dropped
> - Strike King's own site not fetched; bass-seasonal depth range limited to Hackney's shallow Louisiana use
> - trailer weight/size specs

> [!methodology-and-sources]- Sources
> - Bass Pro Shops 1Source - Hackney's Fishing Class: Flipping: https://1source.basspro.com/news-tips/bass/7528/hackneys-fishing-class-flipping-session-video (quality: medium)
> - Discount Tackle - Strike King Hack Attack Heavy Cover Jig: https://www.discounttackle.com/collections/jigs/products/strike-king-hack-attack-heavy-cover-jig (quality: medium)
> - Louisiana Sportsman - Greg Hackney's Hack Attack jig: https://www.louisianasportsman.com/fishing/bass-fishing/greg-hackneys-hack-attack-jig-works-wonders-on-bass/ (quality: medium)
> - Sportsman's Warehouse - Strike King Hack Attack Flipping Jig: https://www.sportsmans.com/fishing-gear-supplies/lures-bait/fishing-jigs-rigs/strike-king-hack-attack-flipping-skirted-jig/p/p1364274 (quality: medium)
> - Tackle Warehouse - Strike King Greg Hackney Hack Attack Jig (product page + customer reviews): https://www.tacklewarehouse.com/Strike_King_Greg_Hackney_Hack_Attack_Jig/descpage-GHHAJ.html (quality: medium)
> - fieldandstream.com: https://fieldandstream.com/fishing/how-to-flip-a-jig (quality: medium)
> - www.tacklewarehouse.com: https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html (quality: medium)
> - www.outdoorlife.com: https://www.outdoorlife.com/gear/best-bass-jigs/ (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-football-jig|Football Jig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-flipping|Flipping]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-jigs-heavy-cover|Jigs and Heavy Cover]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

