---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/jigs-heavy-cover
- fishing/bass
- fishing/jig
- fishing/soft-plastic
aliases:
- Flipping
- flippin
- flippin'
- flipping and pitching
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-jigs-heavy-cover]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-football-jig]]'
- '[[tech-hack-attack-heavy-jig]]'
- '[[tech-pitching]]'
technique_slug: flipping
family: jigs-heavy-cover
flagship: false
seasons:
- pre-spawn
- spawn
- fall
- winter
clarities: []
depth_min_ft: null
depth_max_ft: null
cover:
- wood
- laydowns
- stumps
- shallow-grass
- submerged-grass
- docks
forage:
- crawfish
- bluegill
target_species:
- largemouth bass
bait_classes:
- flipping-jig
- creature-bait
model_categories:
- jig
- soft-plastic
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 159
ai_claim_count: 13
source_count: 22
filter_season: pre-spawn
filter_clarity: stained
---
# Flipping

> [!abstract] Overview
> Flipping is a short-range, quiet presentation of a jig or Texas-rigged plastic into shallow cover using a long heavy rod, a controlled pendulum swing and a fixed length of line. It suits wood, brush, grass and docks and is especially effective in pre-spawn, spawn and cold-front conditions. Heavy line and stout hooks are needed to pull fish from cover.
> Part of [[moc-technique-jigs-heavy-cover|the Jigs and Heavy Cover family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Flipping]
[**Family**:: Jigs and Heavy Cover]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 159]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-spawn|spawn]], [[moc-season-fall|fall]], [[moc-season-winter|winter]]
> - cover: wood, laydowns, stumps, shallow-grass, submerged-grass, docks
> - forage: crawfish, bluegill

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ● spawn ○ post-spawn ○ summer ●    │
│               fall ● winter                                  │
│ Water         ○ tannic ○ stained ○ muddy ○ clear             │
│ Cover         wood, laydowns, stumps, shallow-grass,         │
│               submerged-grass, docks                         │
│ Forage        crawfish, bluegill                             │
└──────────────────────────────────────────────────────────────┘
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Line jumps or moves without a visible strike"| A0["Watch the line closely and be ready to set the hook immediately."]
  Q -->|"Bait hangs up on sticks or reeds in heavy cover"| A1["Grab line between reel and guide, pull left, and lift rod tip to clear."]
  Q -->|"Bass are holding tight to shallow cover or vegetation"| A2["Position boat outside cover and make short, precise flips or pitches."]
  Q -->|"Bait needs to drop straight down into thick mats"| A3["Let line out as bait falls to prevent penduluming back toward you."]
  Q -->|"Fish does not bite immediately after bait enters water"| A4["Shake or hop the lure for a second or two to trigger a strike."]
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

- Setup is a conical, usually pegged weight with a medium-to-heavy hook. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-patterns-techniques.html)
- Peg the weight so bait and weight do not separate around branches. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Pre-spawn flipping jigs do best with a bulky chunk trailer to slow the fall. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html)
- A horizontal line tie helps a jig get through snags. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html)
- Flipping jigs typically feature sharply pointed noses, a weedguard, full skirts, a thick wire hook, and a rattle. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Pegging the weight when Texas-rigging prevents the bait and weight from ending up on different sides of branches, ensuring the bait reaches the fish. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Pitching typically utilizes a Texas-rigged soft plastic or jig to target bass near cover. [fieldandstream.com](https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching)
- Flipping gear should be beefier than pitching gear to handle close quarters and additional cover. [fieldandstream.com](https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching)
- Texas-rigged creatures, skirted jigs, or worms are suitable lures for flipping. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- Anglers use snell knots to tie heavy 3/0 to 6/0 hooks, which causes the hook to kick out at a 45-degree angle for better hooksets. [outdoorcanada.ca](https://www.outdoorcanada.ca/largemouth-lobs-2)
- Common lure styles include a compact bullet-shaped tungsten sinker pegged with a bobber stop or a silicone-skirted jig with a weed guard. [outdoorcanada.ca](https://www.outdoorcanada.ca/largemouth-lobs-2)
- Texas-rigged soft-plastic crayfish, creature baits, and tubes are popular trailer choices for these techniques. [outdoorcanada.ca](https://www.outdoorcanada.ca/largemouth-lobs-2)
- Black-and-blue and green pumpkin are the two prevailing color schemes for flipping and pitching lures. [outdoorcanada.ca](https://www.outdoorcanada.ca/largemouth-lobs-2)
- Use a jig with two weed guards to maximize hangup prevention and allow hook penetration. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Finish the jig package with a large craw trailer. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- A Texas-rigged creature bait is pitched along hydrilla edges from January to March. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Wacky rigs are flipped or skipped under docks during the spawn. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Rig compact creatures and beavers on 1 to 1.5 ounces of tungsten with 65 lb braid. (1-1.5 oz) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Punch with 1 to 1.5 ounces of tungsten and a compact bait pegged tight. (1-1.5 oz) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- A Senko soft plastic is rigged on a light 1/4-ounce Texas rig for effective shallow water fishing. (0.25 ounce) [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- A 1-ounce jig with a straight shank hook and soft plastic trailer is effective for punching through mats. (1 ounce) [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- A 1-ounce black and blue jig with a Rage Craw trailer is a recommended setup for this technique. (1 ounce) [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Cory Johnston used a 6-inch Yamamoto Senko with a 4/0 straight shank worm hook and 3/8-ounce weight to flip and pitch bedding fish. (6 inch) [develop.bassmaster.com](https://develop.bassmaster.com/slideshow/top-lures-at-st-johns-2019)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Consisting of a conical shaped weight (typically pegged) and a medium-to-heavy gauge hook (tacklewarehouse.com)
> - Most anglers will peg the weight when Texas-rigging their flip baits so the bait and the weight will not end up on different sides of a branch (tacklewarehouse.com)
> - this technique greatly benefits from a bulky beaver/chunk-style trailer to slow down your bait's rate of fall and impart a more subtle action (tacklewarehouse.com)
> - utilizing a horizontal line tie can aid in your jig's ability to navigate the snaggy sticks and brushy cover where most flips are made (tacklewarehouse.com)
> - Most flipping jigs feature sharply pointed noses, a good weedguard, full skirts, a big, sharp, thick wire hook and a rattle. (tacklewarehouse.com)
> - Most anglers will peg the weight when Texas-rigging their flip baits so the bait and the weight will not end up on different sides of a branch, which will keep the bait from reaching the fish (tacklewarehouse.com)
> - This method involves some type of Texas-rigged soft plastic or jig that is pitched using an underhanded cast to some type of cover a short distance from the boat (fieldandstream.com)
> - You can use the gear similar to what you would pitch with, beefing it up a little due to the close quarters and the presence of additional cover. (fieldandstream.com)
> - try a Texas rigged creature like the BioSpawn VileCraw , skirted jig, or worm (mysterytacklebox.com)
> - For these techniques, the best bassers always use snell knots to tie the heavy 3/0 to 6/0 hooks to their lines. This isn't just for the knot's strength, as you might first suspect, but also because the line pressure causes the hook to kick out at a 45-degree angle, making for superb hooksets. (outdoorcanada.ca)
> - Because they’re typically flipping and pitching into underwater jungles, most anglers stick with two lure styles: a compact, bullet-shaped tungsten sinker pegged to the line using a bobber stop (above left), or a silicone-skirted jig with a weed guard (above right). (outdoorcanada.ca)
> - Texas-rigged soft-plastic crayfish, creature baits and tubes are tried-and-true trailers. (outdoorcanada.ca)
> - As for colours, I’ve been fortunate to fish with some of the greatest flippers and pitchers of all time and two colour schemes prevail: black-and-blue and green pumpkin. (outdoorcanada.ca)
> - Using two weed guards allows for maximum hangup prevention. It also provides an opening for the hook to penetrate a fish’s mouth without the hook having to push through one large, thick weed guard. (fieldandstream.com)
> - A large craw trailer finishes off the jig package nicely, and the Strike King Rage Tail Craw is my favorite. (fieldandstream.com)
> - The go-to pattern in January–March is pitching a Texas-rigged creature bait along hydrilla edges in Shingle Creek or Goblets Cove (fishusa.com)
> - During the spawn, the canals and backwaters load with fish — perfect for flipping or skipping wacky rigs under docks (fishusa.com)
> - Rig compact creatures and beavers on 1–1.5 oz tungsten with 65 lb braid on a 7'6"–8' heavy rod. (fishusa.com)
> - Punch with 1–1.5 oz tungsten and a compact bait, pegged tight. (fishusa.com)
> - Rigging a Senko on a light, ¼-ounce Texas rig and fishing it through shallow areas can be extremely effective. (fieldandstream.com)
> - punching through mats with a 1-ounce (or even heavier) weight trailed by a straight shank hook and a soft plastic creature bait is the only way to get a bite (fieldandstream.com)
> - 1-ounce black and blue jig with Rage Craw trailer (fieldandstream.com)
> - Cory Johnston flipped and pitched to bedding fish with a 6-inch Yamamoto Senko rigged with 4/0 straight shank worm hook and 3/8-ounce weight. (develop.bassmaster.com)

## Gear and specs

- Flipping sticks are mostly 7'6" to 8 ft, Heavy to Extra Heavy, with a fast tip. (7.5-8 ft) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-patterns-techniques.html)
- Pre-spawn jig rod: 7'4"-7'8" Heavy, moderate bend, fast tip. (7.33-7.67 ft) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html)
- Use a high-speed reel in the 70-150 size range. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-patterns-techniques.html)
- Line: heavy fluorocarbon 15-25 lb, or 50-65 lb braid around tough cover. (15-25 fluoro / 50-65 braid lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-patterns-techniques.html)
- Another guide: 20-25 lb fluorocarbon, 50 lb braid when water is heavily stained. (20-25 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html)
- Reels around 6:1 or faster for fast slack pickup. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Okeechobee-style mat flipping uses 7.5-8 ft sticks. (7.5-8 ft) [majorleaguefishing.com](https://majorleaguefishing.com/?p=137438)
- Hooks: heavy-wire, straight shank, strong keeper; flip-style compact craws favored in Florida. [majorleaguefishing.com](https://majorleaguefishing.com/?p=137438)
- The standard rod length for flipping is 7 feet 6 inches, though some anglers prefer 8-foot rods. (7'6" length) [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Anglers often use abrasion-resistant lines like fluorocarbon or super lines with high breaking strengths. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Pitching rods are typically shorter than flipping rods, with a popular range of 6 feet 8 inches to 7 feet 3 inches. (6'8"-7'3" length) [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Flipping reels should have a high gear ratio of approximately 6:1 to retrieve line quickly for hooksets. (6:1 gear ratio) [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- The Shimano Castaic Double Thumb Bar System allows instant clutch engagement by pushing the top bar while keeping the reel in free spool otherwise. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Round bend hooks are preferred by experienced flippers because they have a wider gap than O'Shaugnessy or Sproat bends. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Heavy wire hooks like Gamakatsu Superline or Owner Extra Wide Gap Plus are recommended to prevent springing open on large fish. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- A long rod allows reaching 8 or 9 feet from the boat without swinging or casting, improving efficiency and quiet entry. (8 or 9 feet) [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Punching through thick cover requires using a heavier weight and beefier gear compared to standard flipping or pitching. [fieldandstream.com](https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching)
- A recommended starting setup for pitching includes a 7-foot medium heavy to 7-foot 3-inch medium heavy action rod and a strong baitcaster. [fieldandstream.com](https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching)
- A recommended rod for flipping is a 7-foot 2-inch heavy casting rod. (7.2 feet) [fieldandstream.com](https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching)
- Fluorocarbon line with a 20-pound test strength is recommended for flipping. (20 pounds) [fieldandstream.com](https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching)
- Most flippers and pitchers use jigs and sinkers weighing between ½ and 1½ ounces, with 3/8 ounce considered light. [outdoorcanada.ca](https://www.outdoorcanada.ca/largemouth-lobs-2)
- Use a jig weighing 3/4 ounce or heavier to effectively punch through thick vegetation. (3/4 ounce) [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Heavy tackle is recommended to control large bass while fishing in dense vegetation. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Use a strong, long rod, beefy reel, braided line, and a meaty jig with a bold hook for heavy cover. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- A fast gear ratio of 7:1 or higher is recommended to take line in quickly between pitches. (7:1 gear ratio) [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Use at least 50-pound test braided line, stepping up to 65-pound test for very thick cover. (50 pound test) [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- A heavy-action rod ranging from 7'4" to 7'10" with an H or XH rating is recommended for flipping. (7'4" to 7'10" length) [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- June bugs and other dark-colored soft plastics are effective baits for flipping in heavy Florida cover. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Plastic worms and crawfish imitation baits are recommended lures for flipping in thick cover. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Use a high-speed baitcasting reel with a ratio of 7:1 or higher for flipping. (7:1+ ratio) [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Use 50 to 65 lb braid line specifically for heavy vegetation and frogging applications. (50–65 lb) [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- The recommended line for flipping in heavy cover is 65 lb braid. (65 lb) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Compact creature baits and beavers on 1 to 1.5 oz tungsten weights are recommended for punching. (1.5 oz) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- For flipping and punching around timber and heavy cover, use 65 lb braid line. (65 lb) [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- A Texas-rigged stick bait was used with a 5/16 ounce weight. (5/16 ounce) [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)
- The angler used a 3/8-ounce blue craw flipping jig paired with a Zoom Super Chunk trailer. (3/8 ounce) [si.com](https://www.si.com/onsi/fishing/bass-fishing/final-day-bassmaster-elite-st-johns-river-bill-lowen-wins-second-elite-trophy)
- The angler used a 5/16-ounce blue craw swim jig paired with a Zoom Super Speed Craw trailer. (5/16 ounce) [si.com](https://www.si.com/onsi/fishing/bass-fishing/final-day-bassmaster-elite-st-johns-river-bill-lowen-wins-second-elite-trophy)

> [!evidence]- Source wording (verbatim, verified against the page)
> - most flipping sticks fall somewhere between 7’ 6” to 8' in length, and somewhere between Heavy to Extra Heavy in power with a Fast or Extra Fast tip (tacklewarehouse.com)
> - opt for a longer, 'flipping stick' style rod in the 7'4” to 7'8” range with a Heavy action (tacklewarehouse.com)
> - Almost any high-speed reel in the 70- to 150-size range will meet your requirements. (tacklewarehouse.com)
> - anglers default to heavier fluorocarbon ranging from 15-25lbs in most cases, and braided line from 50-65lbs (tacklewarehouse.com)
> - Spool up your favorite fluorocarbon from 20-25lb to stand up to abrasive cover (tacklewarehouse.com)
> - they should be high speed, around 6:1, to pick up line quickly when a fish inhales your bait (tacklewarehouse.com)
> - 7 1/2- to 8-foot flipping sticks are a standard. (majorleaguefishing.com)
> - the anglers do seem to agree that the more compact the plastic craw is, the better (majorleaguefishing.com)
> - 7'6" in length is about the standard, but some anglers prefer 7' rods and more and more are progressing to 8' sticks. (tacklewarehouse.com)
> - More and more anglers are using extremely abrasion resistant lines made with fluorocarbon and super lines with high breaking strengths like Power Pro and Spiderwire. (tacklewarehouse.com)
> - For pitching, most anglers opt for slightly shorter rods, around 7 feet, 6'8"-7'3" being the popular range. (tacklewarehouse.com)
> - they should be high speed, around 6:1, to pick up line quickly when a fish inhales your bait for a solid hookset (tacklewarehouse.com)
> - With the Castaic system you can keep the clutch disengaged (the reel will stay in free spool) even when you release the thumb bar, but it can instantly be engaged by pushing the top bar closed for instant hooksets. (tacklewarehouse.com)
> - Round bend hooks have a wider gap than O'Shaugnessy or Sproat bend hooks and are preferred by most experienced flippers. (tacklewarehouse.com)
> - When using extra wide gap hooks choose heavy wire hooks such as the Gamakatsu Superline or the Owner Extra Wide Gap Plus hooks to be sure the hook will not spring open and lose a big fish when you really need one. (tacklewarehouse.com)
> - Now you see the advantage of the long rod; you can reach 8 or 9 feet from the boat without swinging the lure or casting which will make you more efficient in covering water and give the lure a quieter entry. (tacklewarehouse.com)
> - The only difference is that you’ll use a heavier weight and beefier gear to punch through thick, matted cover. (fieldandstream.com)
> - A good place to start is a quality fluorocarbon line in the 17-pound test range with a strong baitcaster and a 7-foot medium heavy to 7-foot, 3-inch medium heavy action rod. (fieldandstream.com)
> - Rod: Ark Catalyzer Casting Rod 7′ 2″ Heavy (fieldandstream.com)
> - Line: 20-pound Seaguar InvizX Fluorocarbon (fieldandstream.com)
> - As for sizes, a 3/8-ounce bait is considered light, with most flippers and pitchers relying on a range of jigs and sinkers weighing between ½ and 1½ ounces. (outdoorcanada.ca)
> - Use a 3/4-ounce or heavier jig with heavy tackle to flip into thick vegetation like hydrilla mats, lily pads, and reed clumps. (fieldandstream.com)
> - Use 3/4-ounce or heavier jigs with heavy tackle to punch through thick cover and control big bass in vegetation (fieldandstream.com)
> - Flipping jigs in heavy cover requires specific gear: A strong and long rod, a beefy reel, braided line, and a meaty jig with a bold hook. (fieldandstream.com)
> - No matter what you choose, a fast gear ratio (7:1 or higher) works best because it allows you to take line in quickly between pitches. (fieldandstream.com)
> - Fish 50-pound test at minimum, stepping up to 65-pound test if you’re targeting really big fish around super thick cover—like 7-pounders around reeds. (fieldandstream.com)
> - I use a heavy-action Vexan, I prefer a 7'4" H to 7'10" XH rod. (myfwc.com)
> - June bug and other dark colored soft plastics are usually the ticket in heavy cover in Florida. (myfwc.com)
> - flipping plastic worms or crawfish imitation baits in thick cover will often produce some bigger largemouth bass (myfwc.com)
> - Flipping/Pitching: 7'6"–8' heavy-power, fast-action baitcasting rods ; high-speed reels (7:1+). (fishusa.com)
> - Braid (50–65 lb) for heavy vegetation and frogging. (fishusa.com)
> - commit to the flip/punch program (65 lb braid, 1–1.5 oz tungsten) in heavy cover (fishusa.com)
> - Compact creature baits and beavers on 1 to 1.5 oz tungsten weights punched through hyacinth, pennywort, and mixed-mat combinations are the go-to setup. (fishusa.com)
> - For flipping and punching, 65 lb braid — no exceptions. (fishusa.com)
> - Whitaker also listed a Texas-rigged stick bait with a 5/16 ounce weight as his other key lure. (si.com)
> - On Day 1 he did most of his damage with a blue craw, 3/8-ounce, signature series, Lure Parts Online flipping jig with a Zoom Super Chunk. (si.com)
> - From then on, he did most of his work with a 5/16-ounce blue craw signature series Lure Parts Online swim jig with a Zoom Super Speed Craw. (si.com)

## Retrieve and presentation

- Watch the line closely; the bite may show only as the line moving. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Flipping uses a fixed length of line released over repeated short drops, with the reel locked. [fieldandstream.com](https://www.fieldandstream.com/stories/a-guide-to-flipping-pitching-and-punching)
- Tune rate of fall via weight and bait size. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-patterns-techniques.html)
- Boat position: stay outside narrow cover bands to reduce noise and cover more bank. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Grab the line between the reel and first guide, pull it to the left while lifting the rod tip to clear the bait from brush. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Gently set the bait back in the water near the cover and let it flutter to the bottom in a likely ambush point. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Shake or hop the lure for a second or two and repeat the process to work the cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- To reach further into cover, let out more line and swing the lure away from you to let it gently set down on the water. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Pitching involves disengaging the reel, letting line out so the lure hangs at reel level, and holding the rod butt up near the shoulder. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Release the lure and lift the rod tip simultaneously so the lure accelerates through a downward swing toward the target. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Let line out as the bait falls through the water so it drops straight down instead of penduluming back toward you. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Flipping and pitching are methods for presenting bait accurately in close quarters while keeping it low to the surface. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- The primary mechanical difference between flipping and pitching is that you do not reel up between casts when flipping. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- To pitch, let out enough line so the bait hangs at hip level, hold the rod tip at 12 o'clock, and rest the bait in your off-hand. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- To flip, grab the line between the reel and first guide and pull it out like a bow. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- When flipping, follow the bait with the line in your hand rather than free-spooling the reel. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- Flipping is used when tight on the target zone, typically involving less than a dozen feet of line. [outdoorcanada.ca](https://www.outdoorcanada.ca/largemouth-lobs-2)
- Pitching involves holding the bait in one hand, hitting the free-spool button, and swinging the bait away in an underhand motion. [outdoorcanada.ca](https://www.outdoorcanada.ca/largemouth-lobs-2)
- Position yourself close to the cover to execute short, precise pitches rather than long casts. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Flip and pitch the jig along the edges and into the middle of vegetation to present bait to laid-up bass. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Position yourself close to the cover and make short, precise flips and pitches. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- The angler grasps the line between the reel and first guide, straightens the arm, and raises the rod to swing the lure back. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- The lure is swung forward by lowering the rod tip, using only the wrist, and rolling the rod butt inside the arm. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- To place the bait precisely, lower the rod tip again and stop the bait just before it enters the water. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- The drag should be tightened completely to increase hookset ratios, and the rod should be reeled down to hookset position before striking. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Once the bait is under the grass, jig it up and down to trigger a strike if the fish does not bite immediately. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Using a flipping stick allows for faster and harder hook sets from a considerable distance compared to shorter casting rods. (70 feet) [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Pitch creature baits specifically into pad stems, mats, and cane holes. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Jigs are flipped into timber in water depths of 8 to 12 feet. (8-12 feet) [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Punch through the mat ceiling to get bait to the shaded water beneath where big fish wait. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Many bites come on the initial drop through the mat ceiling, so keep the rod up and ready to swing immediately on resistance. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Many bites occur on the initial drop, so anglers must be ready to strike immediately. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Chris Johnston pitched a worm, easing it through pencil reeds to drag it across a spawning bed. [develop.bassmaster.com](https://develop.bassmaster.com/slideshow/top-lures-at-st-johns-2019)
- The swim jig was fished very slowly to match the fish's preference in cold water. [si.com](https://www.si.com/onsi/fishing/bass-fishing/final-day-bassmaster-elite-st-johns-river-bill-lowen-wins-second-elite-trophy)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Watch your line closely; sometimes the only indication you'll have that you've been bit is the line jumping or moving. (tacklewarehouse.com)
> - To flip a bait, let out several extra feet of line and then lock the reel’s spool and leave it that way. (fieldandstream.com)
> - play around with weight and bait size to find the optimal rate-of-fall (tacklewarehouse.com)
> - If the band of brush or other cover is not wide you can keep the boat outside, creating less noise and disturbance (tacklewarehouse.com)
> - Grab the line loosely with your left hand between the reel and the first guide and pull the line to your left while lifting the rod tip. The bait should be clear of the water and most of the brush. (tacklewarehouse.com)
> - Gently set the bait back in the water and let it flutter to the bottom again in another likely looking ambush point, generally as near to the bush or tree as possible. (tacklewarehouse.com)
> - Shake or hop the lure for a second or two and repeat. (tacklewarehouse.com)
> - To reach further into the cover, let out a little more line and swing the lure away from you and let it gently set down on the water. (tacklewarehouse.com)
> - With the tip of the rod pointing up you should disengage the reel and let out enough line so the lure hangs down to about the level of the reel. Grab the lure with your left hand and hold the butt of the rod up near your shoulder with the tip pointing down. (tacklewarehouse.com)
> - Release the lure and lift the rod tip at the same time so the lure accelerates through a downward swing toward your target. (tacklewarehouse.com)
> - Let line out as the bait falls through the water so it will drop straight down instead of penduluming back toward you. (tacklewarehouse.com)
> - Flipping and pitching are simply two methods for presenting a bait accurately and efficiently in close quarters. Both techniques keep the bait low to the water’s surface (mysterytacklebox.com)
> - Although they’re related, the only difference between flipping and pitching is that while flipping, you don’t reel up between casts. (mysterytacklebox.com)
> - Let enough line out that the bait hangs about where your wrist falls at your hip. 2. Hold the rod tip up at 12 o clock, and let the bait rest in your off-hand. (mysterytacklebox.com)
> - grab the line between the reel and the first guide, and pull it out like drawing a bow, while lifting your rod tip up (mysterytacklebox.com)
> - aim its descent toward your next target, and follow the bait with the line in your hand, never free-spooling the reel (mysterytacklebox.com)
> - Flipping is used when you’re tight in on your target zone, so you’re usually fishing with less than a dozen feet of line. (outdoorcanada.ca)
> - To pitch, hold the bait in one hand while you hit the free-spool button with the other. Then swing your bait away from you in an underhand motion, while letting go of the lure and thumbing the spool. (outdoorcanada.ca)
> - Position yourself close to cover for short, precise flips and pitches rather than long casts (fieldandstream.com)
> - Flipping and pitching a 3/4-ounce (or bigger) jig along the edges and into the middle of this vegetation allows you to effectively present a beefy bait to laid-up bass. (fieldandstream.com)
> - When it comes to fishing a jig in heavy vegetation, you want to position yourself fairly close to the cover and make short, precise flips and pitches. (fieldandstream.com)
> - With your free hand, grasp the line between the reel and the first rod guide and straighten your arm to the side. There should now be about 7 feet of line past the front tip. Raise the rod to make the lure swing back close to your body. (myfwc.com)
> - Lower the rod tip to make the lure swing forward. Use only your wrist, and roll the butt of the rod to the inside of your arm. (myfwc.com)
> - As the lure nears the water, lower the rod tip again and make the bait touch down precisely on target by stopping the bait just before it enters the water. (myfwc.com)
> - Tighten your drag all the way for increased hookset ratios and when you think there’s a strike, reel down until your rod is in hookset position before setting the hook. (myfwc.com)
> - Once underneath you will often feel the fish bite right away, but sometimes it is necessary to jig the bait up and down to trigger a fish to strike. (myfwc.com)
> - the flipping stick enables me to set the hook faster and harder from a considerable distance. If you’re using a 5-foot wimpy casting rod and a 5-pound bass hits your lure from about 70 feet away (myfwc.com)
> - Pitch creature baits into pad stems, mats, and cane holes. (fishusa.com)
> - flip jigs into timber in 8–12 feet and drag big worms along the outside grass lines (fishusa.com)
> - The goal is punching through the mat ceiling and getting your bait to the shaded water beneath — that's where the big fish wait. (fishusa.com)
> - Many bites come on the initial drop through the mat ceiling — have your rod up and ready to swing immediately on any resistance. (fishusa.com)
> - Many bites come on the initial drop, so be ready. (fishusa.com)
> - “I pitched a worm, easing it through pencil reeds trying to drag it across a spawning bed.” (develop.bassmaster.com)
> - The key was fishing that swim jig really slow,” Lowen said. “In that cold water, they just wanted that bait moving slowly. (si.com)

## Common mistakes

- Trailers that cover the hook point cost fish. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Ribbon-tailed plastics wrap on sticks and reeds. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Avoid overly stiff broomstick rods; they hurt accuracy. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html)
- Using a rod that is not long enough can make it difficult to use the technique effectively. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Soft plastics with long ribbon-like tails or arms can wrap around sticks and reeds, preventing them from reaching the fish in thick cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Watch the line closely because the only indication of a bite may be the line jumping or moving. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Do not allow the line to go slack or the lure to hit the water during the swing, as this causes a nasty backlash. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Avoid over-casting or pulling back on the lure, as the bait's weight should propel it forward. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- Pegging the weight in heavy cover reduces hang-ups and improves accuracy for beginners. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- Avoid using a drop-and-pop hookset as it can cause the fish to spit the jig or bury it in vegetation. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- If a jig heavier than 1 ounce is needed to penetrate cover, switch to a punching setup instead. (1 ounce) [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)

> [!evidence]- Source wording (verbatim, verified against the page)
> - More than one fish has been missed when the trailer pulled down and covered the hook point. (tacklewarehouse.com)
> - lures with long ribbon-like tails and arms can wrap around sticks, tules, and reeds and not get to where the fish live (tacklewarehouse.com)
> - Try to avoid any overly stiff, "broomstick" rods, as they will impede your accuracy. (tacklewarehouse.com)
> - Start looking in the 7'6" range, even if the rest of your rods are not that long, because to use the technique effectively it requires a long rod. (tacklewarehouse.com)
> - lures with long ribbon-like tails and arms can wrap around sticks, tules, and reeds and not get to where the fish live. (tacklewarehouse.com)
> - Watch your line closely; sometimes the only indication you'll have that you've been bit is the line jumping or moving. (tacklewarehouse.com)
> - Don't allow the line to go slack, you're not trying to throw the lure forward but swing it, and don't allow the lure to hit the water during the swing, you'll get a nasty backlash. (tacklewarehouse.com)
> - Don’t over-cast, or pull back on the lure, it’s not archery. You want to let the weight of the bait falling propel the lure forward. (mysterytacklebox.com)
> - Try pegging your weight in heavy cover, it will get hung up less, and you’ll be more accurate while you learn. (mysterytacklebox.com)
> - Don’t “drop and pop” the fish like you would with a football jig from the bank. That type of hookset can result in the bass spitting the jig before you can set the hook. Or, the fish may get a head start and bury you in vegetation. (fieldandstream.com)
> - If you need something heavier than 1 ounce to get through the cover, you’re probably better off swapping for a punching setup. (fieldandstream.com)

## Conditions: season, clarity, depth, temperature

- Flipping is a top spawn-time producer when bass sit tight to shallow cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-patterns-techniques.html)
- Flipping jigs are an ideal pre-spawn choice for bass close to the bank. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html)
- Flipping and pitching are primarily shallow-water cover techniques. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Pitching is efficient for targeting stumps, isolated clumps of grass, or bushes in shallow areas with scattered cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/guides/flippitch.html)
- Flipping is most effective when fishing around shallow cover. [fieldandstream.com](https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching)
- The technique is most effective when targeting bass holding on shallow, heavy cover such as grass, laydowns, or docks. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- Ideal spots for this technique include flooded bushes, overhanging branches, laydowns, grass beds, tule lines, and undercut banks. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- Flipping is designed for catching big fish in heavy cover. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching)
- These techniques are best for targeting big largemouth bass in heavy cover and shallow water. [outdoorcanada.ca](https://www.outdoorcanada.ca/largemouth-lobs-2)
- The best time to flip jigs in thick cover is from May through October when vegetation is at peak density. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Late spring through early fall provides peak conditions when vegetation reaches full density and bass position in thick cover. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Target irregularities in vegetation such as isolated clumps, hard edges, and transitions between different cover types. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Heavy jigs are most effective during late spring through early fall when dense patches and hard edges position bass for a bite. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Flipping a jig is effective in Florida waters during the winter season. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Target irregularities such as isolated clumps, seams, or debris mixed into vegetation mats. [fieldandstream.com](https://fieldandstream.com/fishing/how-to-flip-a-jig)
- Flipping is designed for precise presentations into thick cover located between 10 and 25 feet from the angler. (10-25 feet) [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Bass move tighter to cover during springtime cold fronts and cooler temperatures in Florida. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Anglers should target thick cover such as hyacinth mats, reed clumps, and heavy hydrilla mats when water is cold. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Flipping soft plastics is effective in and around emergent pads and floating vegetation mats during the springtime spawn. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- After cold fronts, anglers often succeed by punching thick mats of hydrilla and floating vegetation. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- When cold fronts move through, anglers should focus on punching thick mats of hyacinth, pennywort, or hydrilla. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Flipping plastic worms or crawfish imitation baits in thick cover is effective for catching larger largemouth bass during the spring season. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Target thick mats, pencil reeds, cattails, hyacinth edges, and isolated pads. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Flipping isolated pads is a strategy for pre-spawn bass in southern Florida from January to February. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Post-front weather conditions often result in a tougher bite, making flipping heavy cover with slower presentations an effective strategy. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- In muddy water, anglers should slow down, use bulkier baits, and focus on heavy cover close to shore. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Fishing wind-blown points and grass edges is recommended because wind pushes baitfish into these areas. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- When fishing pressure increases, anglers should change lure profile, presentation speed, and target secondary spots away from crowds. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- In clear and pressured water, downsizing the bait is a recommended adjustment to improve success. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Flipping is effective in heavy cover such as pencil reeds, pads, and isolated wood. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Target hyacinth, pennywort, mixed mats, and vertical wood for flipping. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Flip denser pad clumps and isolated wood near drains during spawn. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Topwater plugs, frogs, and soft plastics are recommended baits for catching bass in this Florida lake. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/orange-lake)
- Winter is a popular time to chase largemouth bass in Florida, particularly when fish are bedding. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Florida bass are sensitive to cold, and a single cold night can drastically drop water temperatures and shut down the bite. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Anglers should schedule winter fishing days during a warming trend with nightly lows stabilizing in the 60s. (60 degrees) [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- High winds create rough fishing conditions on flat lakes in Florida due to a lack of terrain to block the wind. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Bass in Florida prefer sunny weather conditions for optimal activity. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Florida largemouth bass push extremely shallow, sometimes with their backs out of the water, especially during spring bedding. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- Texas-rigged creature baits are described as versatile and effective in heavy cover. [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)
- The tournament took place in early spring with colder than normal temperatures in Florida. [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)
- Flipping spatterdock pads on the main river was a highly effective strategy for catching limit fish during the tournament. [develop.bassmaster.com](https://develop.bassmaster.com/elite/news/cory-johnston-crushes-the-competition-at-the-st-johns-river/)
- Fish in Florida waters often wait out cold fronts, requiring patience during cold-weather patterns. (10 times a year) [develop.bassmaster.com](https://develop.bassmaster.com/elite/news/my-finest-hour-crews-patience-leads-to-st-johns-win)
- John Crews stated that flipping a straight bait is a huge deal during the spawn in Florida. [develop.bassmaster.com](https://develop.bassmaster.com/slideshow/top-lures-at-st-johns-2019)
- The technique was effective in cold water conditions where fish preferred slow-moving bait. [si.com](https://www.si.com/onsi/fishing/bass-fishing/final-day-bassmaster-elite-st-johns-river-bill-lowen-wins-second-elite-trophy)
- The angler fished in Deep Creek, a St. Johns tributary with 20-foot depths, to find stability against a cold front. (20 foot) [si.com](https://www.si.com/onsi/fishing/bass-fishing/final-day-bassmaster-elite-st-johns-river-bill-lowen-wins-second-elite-trophy)
- Flipping is recommended for making careful placements near underwater coverage amidst dense foliage. [bassonline.com](https://bassonline.com/?p=225598)

> [!evidence]- Source wording (verbatim, verified against the page)
> - During the Spawn, when bass head shallow and hang tight to cover, Flipping quickly becomes one of the most effective ways to fill your livewell. (tacklewarehouse.com)
> - Any time you find bass holding close to the bank, pitching and flipping a jig is an ideal method (tacklewarehouse.com)
> - Flipping and pitching are techniques used primarily for catching bass in cover in shallow water. (tacklewarehouse.com)
> - Now suppose you are in a shallow area with scattered cover and you want to flip to stumps, isolated clumps of grass, or bushes. It may be more efficient to move the boat in a straight line and pitch your lure to the isolated cover instead of moving from spot to spot. (tacklewarehouse.com)
> - Flipping is most effective around shallow cover. (fieldandstream.com)
> - Flipping and pitching is most effective whenever bass are holding on shallow, heavy cover like grass, laydowns , or docks. (mysterytacklebox.com)
> - Ideal spots are around flooded bushes, overhanging branches, laydowns, grass beds, tule lines, and even undercut banks. (mysterytacklebox.com)
> - Because flipping and pitching are designed for big fish in heavy cover, you need a stout setup to get it done. (mysterytacklebox.com)
> - there are simply no better ways to target big largemouth bass in heavy cover and shallow water. (outdoorcanada.ca)
> - the best time to flip jigs in thick cover is May through October. This is when shallow-water vegetation like lily pads, water willow, and coontail reaches its peak (fieldandstream.com)
> - Late spring through early fall provides peak conditions when vegetation reaches full density and bass position in thick cover (fieldandstream.com)
> - Target irregularities in vegetation like isolated clumps, hard edges, and transitions between different cover types rather than fishing uniform mats (fieldandstream.com)
> - Heavy jigs are most effective during late spring through early fall when dense patches, vast fields, and hard edges perfectly position bass for a jig bite. (fieldandstream.com)
> - The same holds true when flipping a jig down in Florida in the winter. Look for irregularities like isolated clumps and seams in the vegetation. (fieldandstream.com)
> - Look for irregularities like isolated clumps and seams in the vegetation. This can be a reed line that has floating debris mixed in with it, a clump of vegetation out in the middle of a hydrilla field, or a hyacinth mat that’s blown into a lily pad patch. (fieldandstream.com)
> - Flipping is intended for pinpoint presentation to visible, thick cover between 10 and 25 feet away. (myfwc.com)
> - In the springtime in Florida bass fishing patterns are heavily dictated by the weather. As a general rule of thumb bass move tighter to cover when there are cold fronts and cooler temperatures. (myfwc.com)
> - Try to locate the thickest cover available, such as hyacinth mats, reed clumps, and heavy hydrilla mats. These are the type areas the bass prefer when it gets cold. (myfwc.com)
> - Bass anglers on Orange Lake typically do well flipping soft plastics in and around emergent pads and floating vegetation mats, especially during the springtime spawn. (myfwc.com)
> - After cold fronts, success often comes from punching thick mats of hydrilla and floating vegetation. (myfwc.com)
> - When cold fronts move through, anglers should focus on punching thick mats of hyacinth, pennywort, or hydrilla with Texas-rigged creature baits. (myfwc.com)
> - During the spring, flipping plastic worms or crawfish imitation baits in thick cover will often produce some bigger largemouth bass. (myfwc.com)
> - Targets: Thick mats, pencil reeds, cattails, hyacinth edges, and isolated pads. (fishusa.com)
> - January–February: Pre-spawn begins in southern Florida; flip isolated pads and fish lipless cranks along grass lines (fishusa.com)
> - Post-front: Expect a tougher bite; flip heavy cover and use slower presentations. (fishusa.com)
> - Muddy: Slow down, use bulkier baits, and focus on heavy cover close to shore. (fishusa.com)
> - Wind: Fish wind-blown points and grass edges where bait is pushed in. (fishusa.com)
> - Change lure profile and presentation speed after fishing pressure increases. Fish secondary spots — subtle grass lines and small isolated cover — away from crowds. (fishusa.com)
> - Downsize bait in clear, pressured water. (fishusa.com)
> - Flip and pitch creature baits into pencil reeds, pads, and isolated wood in 2–6 ft. (fishusa.com)
> - Target hyacinth, pennywort, and mixed mats, plus vertical wood. (fishusa.com)
> - During spawn, flip denser pad clumps and isolated wood near drains. (fishusa.com)
> - Topwater plugs, frogs, and soft plastics are the bait of choice for many bass anglers fishing Orange Lake. (myfwc.com)
> - winter is one of the most popular times to chase largemouth. From November to February, non-resident anglers pour into the state to escape the cold and pursue bass that are often bedding. (fieldandstream.com)
> - A lot of the water in Florida is shallow, so just a single cold night, or especially two, can drop the water temperatures drastically and shut the bite down. (fieldandstream.com)
> - try to go a few days into a warming trend, looking for nightly lows to stabilize in the 60s before hitting the water. (fieldandstream.com)
> - High winds make for rough fishing on the flat lakes scattered throughout the state. With little terrain to block the wind, beware of big waves on the water. (fieldandstream.com)
> - the bass like it sunny in Florida. So, if it’s up to you, go when the weather is nice, and you’ll be glad you did. (fieldandstream.com)
> - Florida largemouth will push so shallow that their backs will come out of the water, especially during the spring bedding season (fieldandstream.com)
> - 4. Texas-Rigged Creature/Craw – Versatile and Effective in Heavy Cover (si.com)
> - With early spring, colder than normal Florida temps, it looks like there was some scrambling and plan changing going on. (si.com)
> - On Day 4, Johnston sensed his main pattern was dwindling, so he started his morning by flipping spatterdock (pads) on the main river. This produced a couple of his limit fish (develop.bassmaster.com)
> - It only gets cold there in Florida less than 10 times a year, so when (cold fronts arrive), the fish are just like, ‘I’m going to wait it out,’” Crews said. (develop.bassmaster.com)
> - “Flipping a straight bait seems to be a huge deal during the spawn in Florida.” (develop.bassmaster.com)
> - In that cold water, they just wanted that bait moving slowly. (si.com)
> - He spent the entire tournament in Deep Creek, a St. Johns tributary with 20-foot depths that offered stability against the week’s brutal cold front. (si.com)
> - Techniques such as pitching and flipping allow careful placements near underwater coverage, which is vital amidst dense foliage. (bassonline.com)

## Florida notes

- Springtime Florida bass move tighter to cover in cold fronts; flipping a heavy-sinker Texas rig is the go-to. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- Tharp flips the edges of healthy hydrilla mats for a vertical presentation. [majorleaguefishing.com](https://majorleaguefishing.com/tips/breaking-down-fall-grass-fishing-with-randall-tharp/)
- In summer, target the shady side of vegetation where oxygen is higher and bass are cooler. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- The excerpt describes fishing conditions and species availability specifically at Orange Lake in Florida. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/nc/orange-lake)
- The article provides tips specifically for bass fishing in Florida waters, including Lake Okeechobee and Lake George. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- The article specifically recommends flipping jigs around reed clumps and punching through matted vegetation in Florida waters. [fieldandstream.com](https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth)
- The 2025 Bassmaster Elite tournament was held at the St. Johns River in Florida. [si.com](https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river)

> [!evidence]- Source wording (verbatim, verified against the page)
> - As a general rule of thumb bass move tighter to cover when there are cold fronts and cooler temperatures. This is a great time to use the flipping technique. (myfwc.com)
> - If the grass looks a little more healthy and alive, I like to flip around the edges of the mat for a more vertical presentation. (majorleaguefishing.com)
> - In summer, target the shady side of vegetation where oxygen is higher and bass are cooler. (fishusa.com)
> - Fishing for Florida Bass continues to be excellent at Orange Lake. (myfwc.com)
> - Sure, you can catch big bass on historic waters like Lake Okeechobee and Lake George, but there are plenty of lunkers lurking in park ponds , canal ditches, and smaller bodies of water. (fieldandstream.com)
> - Flip ¾ – to 1-ounce jigs around reed clumps, and don’t be afraid to punch through matted vegetation. Bass like to hunker down under thick cover. (fieldandstream.com)
> - The 2025 Bassmaster Elite at St. Johns River showcased a wide mix of proven pre-spawn, spawn and post-spawn bass fishing techniques (si.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> Flipping relies on a controlled pendulum swing that deposits a lure quietly into shallow cover without the noise of a traditional cast. You manage a fixed length of line, typically less than a dozen feet, allowing you to reach eight or nine feet from your boat without swinging or casting. This precision is vital when targeting bass holding tight to wood, brush, or docks during pre-spawn and spawn periods. The presentation mimics a natural forage item, such as a crawfish or bluegill, that has fallen into their immediate territory. Because the entry is silent and low to the surface, it triggers a defensive or opportunistic strike from fish that are otherwise lethargic in colder water or focused on spawning activities.
>
> The bait’s movement is dictated by the weight and the trailer. A bulky chunk or compact creature bait slows the fall, giving the bass time to recognize the profile before it settles. You tune this rate by adjusting the weight, ensuring the lure drops straight down rather than penduluming back toward you. This vertical drop is critical because many bites occur on the initial descent through the cover. The lure must look like a vulnerable prey item, often featuring a rattle or full skirts to attract attention in stained water. The quiet entry prevents spooking fish that are lying in wait near laydowns or stumps, making this technique superior for close-quarters fishing where a loud splash would drive them away.
>
> Understanding the feeding behavior behind these strikes helps you time your presentation. Bass often hold in ambush points within grass or timber, waiting for a meal to pass by. Your fixed-length line allows you to reach these specific spots repeatedly, shaking or hopping the lure to trigger a reaction. The bait’s natural movement, created by the free-hanging tail of the trailer, imitates a distressed prey item. This behavior is especially effective when fish are less active, as the subtle motion and slow fall appeal to their predatory instincts without requiring them to chase. The result is a high-success rate for hooking fish that are positioned directly under or within the cover, where other methods might fail to present the bait effectively.
>
> ### Choosing the gear
>
> Your rod choice dictates the power and precision of your flips. A heavy or extra-heavy action rod, typically seven and a half to eight feet long, provides the leverage needed to pull fish from cover and the reach to deposit bait quietly. This length allows you to reach eight or nine feet from the boat without swinging, improving efficiency and quiet entry. Avoid overly stiff broomstick rods, as they hurt accuracy. A fast tip helps with hooksets, while a moderate bend offers control during the fight. The rod’s length and action work together to create a smooth pendulum swing, allowing you to manage the fixed length of line with ease. This setup is essential for handling the close quarters and additional cover that flipping demands.
>
> Pair your rod with a high-speed baitcasting reel, ideally with a gear ratio of seven-to-one or higher. This ratio allows you to take line in quickly between pitches, reducing the time the lure spends in the water and minimizing the chance of it getting hung up. A strong drag system is crucial for fighting large fish, especially when using heavy line. The reel should be beefier than pitching gear to handle the additional stress of flipping in dense vegetation. Look for features like a double thumb bar system for instant clutch engagement, which helps in managing the line during the swing and hookset. This combination of rod and reel ensures you have the power and speed needed to execute precise flips and strong hooksets.
>
> Line selection is critical for both strength and sensitivity. Use heavy fluorocarbon, ranging from fifteen to twenty-five pounds, or braid with a breaking strength of fifty to sixty-five pounds. Braid is preferred for its low stretch and high strength, allowing you to feel subtle taps from bass holding the bait. The low stretch also improves hookset accuracy, ensuring the hook penetrates deeply even through thick cover. Adjust your weight based on the cover density; a heavier weight helps punch through mats, while a lighter weight is better for precise presentations in lighter cover. By choosing gear that balances power, speed, and sensitivity, you create a setup that maximizes your chances of hooking and landing fish in challenging conditions.
>
> ### Working the bait
>
> The core of this technique relies on a fixed length of line rather than a continuous retrieve. You grab the line between the reel and first guide, pulling it out like a bow to create tension. This action allows you to swing the lure back and then lower the rod tip to release it. The goal is a controlled pendulum motion that drops the bait vertically into the target zone. By letting line out as the bait falls, you prevent it from swinging back toward you. This vertical drop is essential for placing the bait precisely into wood, brush, or grass without disturbing the water surface. The reel remains locked, and you manage all slack with your hand. This method keeps the presentation quiet and accurate, crucial for tight quarters where a cast would spook the fish.
>
> Depth control is achieved through weight selection and bait size. A heavier weight, such as one and a half ounces of tungsten, drives the bait through thick mats or dense vegetation. Conversely, a lighter weight allows for a slower fall in open water. You tune the rate of fall by adjusting these components. Once the bait reaches the bottom, you shake or hop the lure for a second or two to trigger a strike. If the fish does not bite immediately, you repeat the process, working the cover systematically. This cadence mimics the movement of forage like crawfish or bluegill, enticing bass holding near structure. The key is to keep the bait low to the surface and within striking distance of the fish.
>
> Reading bites requires intense focus on the line. The indication may be subtle, such as the line jumping or moving slightly. You must watch the line closely because the fish may not pull hard. When you feel resistance, tighten the drag completely to increase hookset ratios. The rod should be reeled down to the hookset position before striking. This setup allows for a faster and harder hook set, essential for pulling fish from cover. Using a high-speed reel with a ratio of seven to one or higher helps retrieve line quickly for these strikes. The combination of tight drag and fast reel speed ensures you penetrate the mouth of the bass effectively, even when they are holding tight to the bait.
>
> ### Reading conditions
>
> Seasonal shifts dictate where you deploy this technique. During pre-spawn and spawn periods, bass hold tight to cover, making wood, brush, and docks prime targets. In these phases, a bulky chunk trailer slows the fall of the jig, allowing it to linger in the strike zone. This slower presentation matches the lethargic behavior of bass preparing to spawn. As the season transitions to fall and winter, the focus shifts to colder water temperatures. In these conditions, bass are less active and require a slower, more deliberate presentation. A swim jig fished very slowly becomes effective, matching the reduced metabolism of the fish. The choice of bait and speed must align with the seasonal behavior of the bass to ensure success.
>
> Water clarity and temperature further refine your approach. In stained water, heavier line, such as fifty to sixty-five pound test braid, provides the necessary strength to pull fish from dense cover. The low stretch of braid also allows you to feel subtle bites more clearly. When the water is clear, fluorocarbon line in the fifteen to twenty-five pound range offers a balance of strength and invisibility. The color of your lure should also adapt to these conditions. Black-and-blue and green pumpkin are prevailing color schemes that work well in various clarities. Dark-colored soft plastics, such as June bugs, are effective in heavy cover, providing a bold silhouette for the fish to see. Adjusting your color and line type based on water conditions ensures your bait remains visible and strong enough to handle the fight.
>
> Wind and light influence the boat position and bait presentation. Staying outside narrow cover bands reduces noise and allows you to cover more bank. This positioning is critical for maintaining a quiet approach, especially when bass are bedded or holding tight to structure. The long rod length, typically seven and a half to eight feet, allows you to reach eight or nine feet from the boat without swinging or casting. This improves efficiency and ensures a quiet entry into the water. By positioning yourself correctly and using the rod to your advantage, you can present the bait accurately into the cover. The combination of seasonal awareness, condition-specific gear, and precise boat placement creates a comprehensive strategy for flipping in diverse environments.
>
> ### Cover and structure
>
> This technique is designed for wood, laydowns, stumps, shallow-grass, submerged-grass, and docks. The heavy line and stout hooks are necessary to pull fish from these tight quarters. You should position yourself close to the cover to execute short, precise flips, staying outside narrow cover bands to reduce noise and cover more bank. The long rod allows you to reach eight or nine feet from the boat without swinging or casting, improving efficiency and quiet entry. When fishing timber, jigs are flipped into the structure, often in water depths of eight to twelve feet. For grass mats, you punch through the ceiling to get the bait to the shaded water beneath where big fish wait. Avoid using soft plastics with long ribbon-like tails, as they can wrap around sticks and reeds, preventing them from reaching the fish. Instead, use compact creature baits and beavers that can navigate through the cover without getting stuck.
>
> ### Mistakes and fixes
>
> The most frequent error involves selecting a trailer that obscures the hook point, which directly costs you fish by preventing proper penetration. When you strike, the bait may fail to anchor because the hook is buried under plastic, leaving you with a loose connection that easily slips out of the fish's mouth. To correct this, inspect your rig before entering the water and ensure the hook point remains exposed and ready to engage. Another common issue arises from using soft plastics with long, ribbon-like tails or arms, which tend to wrap around sticks and reeds in thick cover. These tangles prevent the bait from reaching the fish, as the lure gets stuck on the debris rather than settling into the ambush point. Switching to compact creatures or beavers eliminates this problem, allowing the bait to navigate through dense vegetation without snagging on every twig.
>
> Rod selection also plays a critical role in accuracy, and using an overly stiff broomstick rod can hurt your precision. Such rods lack the necessary flex to absorb the shock of the swing, making it difficult to control the bait's placement in tight quarters. Opt for a rod with a moderate bend and a fast tip, which provides the sensitivity needed to feel subtle bites while still offering the power to pull fish from cover. Additionally, using a rod that is not long enough can make the technique difficult to execute effectively, as you may struggle to reach the target zone without casting. A longer rod, typically in the range of seven and a half to eight feet, allows you to reach eight or nine feet from the boat without swinging or casting, improving both efficiency and quiet entry.
>
> Finally, failing to set the hook firmly results in losing fish that are holding the bait in their mouths. In heavy cover, the drag should be tightened completely to increase hookset ratios, and the rod should be reeled down to the hookset position before striking. If you hesitate or use a gentle strike, the fish can shake the hook loose before you have a secure hold. Practice a quick, decisive motion to drive the hook home, taking advantage of the high gear ratio on your reel to take line in rapidly. By addressing these specific errors—hook exposure, bait profile, rod selection, and hookset mechanics—you can significantly improve your success rate in dense cover.
>
> ### Adjusting when it is not working
>
> When bites stop coming, the first adjustment to consider is the weight of your rig. Using too light a weight causes the bait to get stuck in the cover repeatedly, failing to reach the fish below. Increase the weight to ensure the bait penetrates the cover and settles in the shaded water where bass wait. A heavier weight also helps maintain a controlled fall, preventing the bait from drifting away from the target zone. If the weight is appropriate but bites remain scarce, adjust the size of your trailer. A bulky chunk trailer can slow the fall, which is particularly effective in pre-spawn conditions, while a compact bait may be better for triggering reaction strikes in colder water.
>
> Next, consider the color of your lure. Black-and-blue and green pumpkin are the two prevailing color schemes for flipping and pitching, but you may need to switch to a darker shade like June bugs in heavy cover. Dark colors provide a stronger silhouette in stained water, making it easier for bass to locate the bait. If color changes do not yield results, modify the speed of your presentation. In colder water temperatures, bass are less active and need a slower presentation, so reduce the rate of your retrieve. Conversely, in warmer water, a faster retrieve may be necessary to trigger a strike. Watch the line closely, as the bite may show only as the line moving, and adjust your speed to match the fish's preference.
>
> Finally, if other adjustments fail, change your location. Stay outside narrow cover bands to reduce noise and cover more bank, or position yourself close to the cover to execute short, precise flips. Try flipping along the edges and into the middle of vegetation to present bait to laid-up bass. By systematically adjusting weight, size, color, speed, and location, you can identify the combination that triggers bites in the current conditions. This methodical approach ensures that you are not missing subtle cues and can adapt your technique to the behavior of the fish.
>
> ### Adapting it to stained, grassy and tannic waters
>
> In stained, grassy, and tannic waters, visibility is reduced, which changes how bass locate and strike bait. The tea-colored water acts as a filter, muting the visual cues that clear water provides, so you must rely more on vibration and silhouette. Use a jig with a rattle to create sound that travels through the water, attracting bass from a distance. The rattle's vibration can be detected even in low-visibility conditions, giving you an edge over silent presentations. Additionally, choose a lure with a bold color, such as black-and-blue, to provide a strong contrast against the dark, stained background. This silhouette effect helps bass identify the bait as prey, even when they cannot see it clearly.
>
> The presence of grass edges and wood in stained waters requires a different approach to presentation. Use a weedguard to prevent hangups and allow the hook to penetrate the cover. A jig with two weed guards maximizes hangup prevention while still allowing hook penetration, which is essential in dense vegetation. The weedguard also helps the bait navigate through the grass without getting tangled, ensuring it reaches the fish. In these conditions, a heavier weight is often necessary to punch through the mat ceiling and get the bait to the shaded water beneath where big fish wait. This technique is particularly effective in pre-spawn and spawn conditions, when bass are holding tight to cover.
>
> Finally, adjust your retrieve to match the slower metabolism of bass in colder, stained water. A slow, steady retrieve allows the bait to sink and trigger reaction strikes, while a fast retrieve may cause the bait to skip over the fish. Pause the retrieve briefly every few seconds to let the bait sink, giving the fish time to locate and strike. By adapting your rig, presentation, and retrieve to the specific conditions of stained, grassy, and tannic waters, you can maintain a high level of effectiveness and consistently catch bass in these challenging environments.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Select a straight-shank hook with a wide gape to allow easy penetration through thick vegetation without snagging. *(judge: plausible)*
> - Thread the trailer bait onto the hook so the tail hangs freely, creating natural movement in the water. *(judge: supported)*
> - Use a heavy-wire hook to prevent bending or breaking when bass strike aggressively near heavy cover. *(judge: supported)*
> **Gear**
> - Pair the rod with a baitcasting reel that has a strong drag system for fighting large fish. *(judge: plausible)*
> - Use 30 to 50 pound test braided line for its low stretch and high strength in heavy cover. *(judge: supported)*
> **Retrieve**
> - Drop the bait vertically into the cover, letting it settle before beginning a slow, steady retrieve. *(judge: supported)*
> - Maintain constant tension on the line to feel the subtle taps of a bass holding the bait. *(judge: supported)*
> - Pause the retrieve briefly every few seconds to let the bait sink and trigger reaction strikes. *(judge: plausible)*
> **Mistakes**
> - Using too light a weight causes the bait to get stuck in the cover repeatedly. *(judge: plausible)*
> - Retrieving too fast allows the bait to skip over the fish instead of triggering a strike. *(judge: plausible)*
> - Failing to set the hook firmly results in losing fish that are holding the bait in their mouths. *(judge: plausible)*
> **Conditions**
> - This technique shines in spring when bass are holding tight to cover for spawning activities. *(judge: supported)*
> - Flipping is effective in colder water temperatures when bass are less active and need a slower presentation. *(judge: plausible)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Catalog baits for this technique (owned class, not yet inventoried)

- [[cat-berkley-powerbait-power-worm|Berkley PowerBait Power Worm]]
- [[cat-big-bite-baits-yomama|Big Bite Baits Yomama]]
- [[cat-dirty-jigs-luke-clausen-finesse-jig|Dirty Jigs Luke Clausen Finesse Jig]]
- [[cat-dirty-jigs-tour-level-no-jack-version-2-flipping-jig|Dirty Jigs Tour Level No-Jack Version 2 Flipping Jig]]
- [[cat-dirty-jigs-tour-level-pitchin-jig|Dirty Jigs Tour Level Pitchin' Jig]]
- [[cat-gary-yamamoto-double-tail-hula-grub|Gary Yamamoto Double Tail Hula Grub]]
- [[cat-gary-yamamoto-fat-baby-craw|Gary Yamamoto Fat Baby Craw]]
- [[cat-googan-squad-juicee-casting-jig|Googan Squad Juicee Casting Jig]]
- [[cat-googan-squad-lil-juicee-finesse-jig|Googan Squad Lil Juicee Finesse Jig]]
- [[cat-googan-squad-thicc-flippin-jig|Googan Squad Thicc Flippin' Jig]]
- [[cat-reaction-innovations-smallie-beaver|Reaction Innovations Smallie Beaver]]
- [[cat-reaction-innovations-sweet-beaver|Reaction Innovations Sweet Beaver]]

## Example baits (private reference photos)

> [!info]- Photos of catalog baits fished with this technique
> Retailer or maker thumbnails kept in a gitignored local folder; not republished. Each links to its catalog note.
>
> | | | |
> |---|---|---|
> | ![[cat-strike-king-denny-brauer-structure-casting-jig-01-bama-craw.webp\|140]]<br>[[cat-strike-king-denny-brauer-structure-casting-jig|Strike King Denny Brauer Structure Casting Jig]] | ![[cat-strike-king-hack-attack-fluorocarbon-flippin-jig-01-blue-craw.webp\|140]]<br>[[cat-strike-king-hack-attack-fluorocarbon-flippin-jig|Strike King Hack Attack Fluorocarbon Flippin Jig]] | ![[cat-strike-king-hack-attack-jig-01-black-blue.webp\|140]]<br>[[cat-strike-king-hack-attack-jig|Strike King Hack Attack Jig]] |
> | ![[cat-strike-king-tour-grade-skipping-jig-01-bama-craw.webp\|140]]<br>[[cat-strike-king-tour-grade-skipping-jig|Strike King Tour Grade Skipping Jig]] | ![[cat-strike-king-tour-grade-tungsten-flipping-jig-01-bama-craw.webp\|140]]<br>[[cat-strike-king-tour-grade-tungsten-flipping-jig|Strike King Tour Grade Tungsten Flipping Jig]] |  |

## Waters with matching cited cover

- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: docks, laydowns, shallow-grass, stumps, submerged-grass, wood)
- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: docks, laydowns, shallow-grass, stumps, submerged-grass, wood)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: docks, laydowns, shallow-grass, stumps, submerged-grass, wood)
- [[loc-rodman-reservoir|Rodman Reservoir and the Ocklawaha River]] (cited cover: laydowns, shallow-grass, stumps, submerged-grass, wood)
- [[loc-ronnie-van-zant-memorial-park-pond|Ronnie Van Zant Memorial Park pond]] (cited cover: docks, laydowns, stumps, wood)
- [[loc-doctors-lake|Doctors Lake]] (cited cover: docks, shallow-grass, submerged-grass)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: docks, shallow-grass, submerged-grass)
- [[loc-lake-george|Lake George]] (cited cover: docks, shallow-grass, submerged-grass)

## Field protocols (AI-generated)

- [[proto-casting-jig|Casting Jig protocols]]
- [[proto-flipping-jig|Flipping Jig protocols]]
- [[proto-arkie-jig|Arkie Jig protocols]]
- [[proto-grass-jig|Grass Jig protocols]]
- [[proto-skipping-jig|Skipping Jig protocols]]
- [[proto-pitching-cypress-knees|Pitching to Cypress Knees protocols]]
- [[proto-hook-setting|Hook Setting protocols]]
- [[proto-flipping|Flipping protocols]]

## Related techniques

- [[tech-football-jig|Football Jig]]
- [[tech-hack-attack-heavy-jig|Hack Attack / Heavy Flipping Jig]]
- [[tech-pitching|Pitching]]
- [[tech-punching|Punching]]
- [[tech-texas-rig|Texas Rig]]
- [[tech-jig-trailers|Jig Trailer Pairing]]
- [[tech-craw-baits|Craw / Crawdad Baits]]
- [[tech-creature-baits|Creature Baits]]

> [!attention]- Not found / dropped
> - water temperature numeric bounds
> - specific clarity guidance beyond line/color advice

> [!methodology-and-sources]- Sources
> - Major League Fishing - Florida's flipping fanatics: https://majorleaguefishing.com/?p=137438 (quality: high)
> - Major League Fishing - Fall grass fishing with Randall Tharp: https://majorleaguefishing.com/tips/breaking-down-fall-grass-fishing-with-randall-tharp/ (quality: high)
> - FWC - Pro tips for bass (Rich Howes, punching mats): https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/ (quality: high)
> - Field & Stream - A Guide to Flipping, Pitching, and Punching (Shaye Baker): https://www.fieldandstream.com/stories/a-guide-to-flipping-pitching-and-punching (quality: medium)
> - Tackle Warehouse - Flipping jig patterns & techniques: https://www.tacklewarehouse.com/bass-fishing/flipping-jig-patterns-techniques.html (quality: high)
> - Tackle Warehouse - Flipping patterns & techniques: https://www.tacklewarehouse.com/bass-fishing/flipping-patterns-techniques.html (quality: high)
> - Tackle Warehouse - Flipping and Pitching guide: https://www.tacklewarehouse.com/guides/flippitch.html (quality: high)
> - fieldandstream.com: https://fieldandstream.com/fishing/a-guide-to-flipping-pitching-and-punching (quality: medium)
> - mysterytacklebox.com: https://mysterytacklebox.com/blogs/fish-tales/everything-need-know-flipping-pitching (quality: medium)
> - www.outdoorcanada.ca: https://www.outdoorcanada.ca/largemouth-lobs-2 (quality: medium)
> - fieldandstream.com: https://fieldandstream.com/fishing/how-to-flip-a-jig (quality: medium)
> - myfwc.com: https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/ (quality: medium)
> - www.fishusa.com: https://www.fishusa.com/learn/florida-bass-fishing/ (quality: medium)
> - www.fishusa.com: https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/ (quality: medium)
> - myfwc.com: https://myfwc.com/fishing/freshwater/sites-forecasts/nc/orange-lake (quality: medium)
> - fieldandstream.com: https://fieldandstream.com/stories/fishing/freshwater-fishing/florida-bass-fishing-5-tips-for-largemouth (quality: medium)
> - www.si.com: https://www.si.com/onsi/fishing/bass-fishing/top-5-bass-baits-for-february-in-florida-best-lures-bassmaster-elite-st-johns-river (quality: medium)
> - develop.bassmaster.com: https://develop.bassmaster.com/elite/news/cory-johnston-crushes-the-competition-at-the-st-johns-river/ (quality: medium)
> - develop.bassmaster.com: https://develop.bassmaster.com/elite/news/my-finest-hour-crews-patience-leads-to-st-johns-win (quality: medium)
> - develop.bassmaster.com: https://develop.bassmaster.com/slideshow/top-lures-at-st-johns-2019 (quality: medium)
> - www.si.com: https://www.si.com/onsi/fishing/bass-fishing/final-day-bassmaster-elite-st-johns-river-bill-lowen-wins-second-elite-trophy (quality: medium)
> - bassonline.com: https://bassonline.com/?p=225598 (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-football-jig|Football Jig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-hack-attack-heavy-jig|Hack Attack / Heavy Flipping Jig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-jigs-heavy-cover|Jigs and Heavy Cover]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

