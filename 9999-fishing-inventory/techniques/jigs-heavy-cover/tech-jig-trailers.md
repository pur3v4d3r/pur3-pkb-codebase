---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/jigs-heavy-cover
- fishing/bass
- fishing/jig
- fishing/chatterbait
aliases:
- Jig Trailer Pairing
- jig trailer
- trailer pairing
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-jigs-heavy-cover]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-football-jig]]'
- '[[tech-hack-attack-heavy-jig]]'
- '[[tech-flipping]]'
technique_slug: jig-trailers
family: jigs-heavy-cover
flagship: false
seasons:
- winter
- summer
- fall
clarities:
- clear
- stained
- muddy
depth_min_ft: null
depth_max_ft: null
cover:
- wood
- shallow-grass
- docks
forage:
- crawfish
- bluegill
- shad
target_species:
- largemouth bass
bait_classes:
- craw-trailer
- paddle-tail-trailer
model_categories:
- jig
- chatterbait
- soft-plastic
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 66
ai_claim_count: 15
source_count: 8
filter_season: winter
filter_clarity: clear
---
# Jig Trailer Pairing

> [!abstract] Overview
> Jig trailers add profile, action and fall-rate control; pick style by forage, water clarity and cover. Craws and chunks suit flipping and cover, paddletails and straight tails suit swimming and bladed jigs, and size scales up in dirty water and down in clear or cold.
> Part of [[moc-technique-jigs-heavy-cover|the Jigs and Heavy Cover family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Jig Trailer Pairing]
[**Family**:: Jigs and Heavy Cover]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 66]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-winter|winter]], [[moc-season-summer|summer]], [[moc-season-fall|fall]]
> - water: clear, stained, muddy
> - water temperature: None to 60 F
> - cover: wood, shallow-grass, docks
> - forage: crawfish, bluegill, shad

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ○ pre-spawn ○ spawn ○ post-spawn ● summer ●    │
│               fall ● winter                                  │
│ Water         ○ tannic ● stained ● muddy ● clear             │
│ Cover         wood, shallow-grass, docks                     │
│ Forage        crawfish, bluegill, shad                       │
└──────────────────────────────────────────────────────────────┘
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Water is clear and visibility is 6 inches or better"| A0["Use heavier jigs for a fast fall and subtle natural colors."]
  Q -->|"Water is stained, muddy, or murky"| A1["Use craw or creature trailers with high contrast or dark colors."]
  Q -->|"Water temperature is cold and bass are inactive"| A2["Fish the swim jig very slowly with subtle trailer forms."]
  Q -->|"Bass stop biting a crankbait"| A3["Switch to the jig as a clean-up bait to catch a few more."]
  Q -->|"Flipping into thick cover like bushes or pads"| A4["Place the bait as close to the fish as possible, not the perimeter."]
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

- Chunk trailers suit shallow fishing and have little action. [develop.bassmaster.com](https://develop.bassmaster.com/how-to/news/selecting-a-jig-trailer/)
- Twin-tail grubs are a go-to when more action is wanted. [develop.bassmaster.com](https://develop.bassmaster.com/how-to/news/selecting-a-jig-trailer/)
- Trailer size scales with turbidity: dirtier water, bigger trailer. [develop.bassmaster.com](https://develop.bassmaster.com/how-to/news/selecting-a-jig-trailer/)
- In clearer water scale the trailer down. [develop.bassmaster.com](https://develop.bassmaster.com/how-to/news/selecting-a-jig-trailer/)
- Dirty water: bright or dark colors; otherwise natural green pumpkin/watermelon. [develop.bassmaster.com](https://develop.bassmaster.com/how-to/news/selecting-a-jig-trailer/)
- Natural colours blend in with surroundings. [develop.bassmaster.com](https://develop.bassmaster.com/how-to/news/selecting-a-jig-trailer/)
- Trailer size changes jig fall rate. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/pick-right-jig-trailer)
- Small chunk makes heavy jig fall faster in deep water. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/pick-right-jig-trailer)
- Below 60F water, straight-tail chunk is best. (60 F) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/pick-right-jig-trailer)
- Downsize the trailer to make a jig more compact. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/pick-right-jig-trailer)
- Craws create lots of action from flopping pincers. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/pick-right-jig-trailer)
- Grubs and small swimbaits work for swimming a jig in fall. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/pick-right-jig-trailer)
- Match the trailer to local forage first. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/choose-proper-swim-jig-trailer)
- For bluegill, use a wider-profile flapping craw or creature bait. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/choose-proper-swim-jig-trailer)
- Craws 4-5 in work best as flipping jig trailers. (4-5 in) [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- Chunk trailers around 3.5-4 in. (3.5-4 in) [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- A trailer slows a flipping jig's fall. [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- Paddletail trailers imitate bluegill or shad. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-swim-jig.md)
- Craw trailers fit grass flats where bass feed on crawfish. [outdoorlife.com](https://www.outdoorlife.com/fishing/how-to-fish-a-swim-jig.md)
- Soft jerkbait / minnow trailers imitate baitfish on bladed jigs. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/bladed-jig-patterns-techniques-for-bass-fishing.html)
- A flipping jig consists of a living-rubber skirted jig attached to a weedless lead or tungsten head and hook. [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- Pairing a swimbait trailer with a flipping jig creates a vertical presentation that imitates a nose-down minnow fleeing toward the bottom. [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- Craws, chunks, creature baits, and swimbaits are all valid soft plastic trailer options for flipping jigs. [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- When targeting crawfish, select a double-tailed grub or craw as the trailer. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/choose-proper-swim-jig-trailer)
- The primary goal of trailer selection is to make the bait look and feel like the local prey species. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/choose-proper-swim-jig-trailer)
- Select green pumpkin or blueish colored trailers when the bass are feeding on bluegills. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/choose-proper-swim-jig-trailer)
- Choose brown, orange, or green trailers when bass are chasing crawfish on the bottom. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/choose-proper-swim-jig-trailer)
- Warner rigs his jig with a YUM Craw Chunk or Craw Papi, using the latter specifically for colder water conditions. [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)
- Warner always uses a YUM Craw Papi trailer when dragging a jig to provide a realistic look for bass. [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)
- When using a bulky jig, the trailer should be sized to stick out past the jig head to catch water effectively. [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)
- Compact trailers behind bulky jigs may fail to catch water, so size and length must be matched to the jig style. [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)
- Anglers may cut an inch off a trailer's body to create a compact profile for finicky fish or during spawn. (1 inch) [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)
- Biting off appendages from larger trailers helps the bait pass through heavy cover when punching. [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)
- Trailer colors should be accented with dyes matching forage like crawfish with orange pincher tips or bream with chartreuse tails. [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)
- The angler paired a 3/8-ounce blue craw flipping jig with a Zoom Super Chunk trailer for initial success. (3/8 ounce) [si.com](https://www.si.com/onsi/fishing/bass-fishing/final-day-bassmaster-elite-st-johns-river-bill-lowen-wins-second-elite-trophy)
- He switched to a 5/16-ounce blue craw swim jig paired with a Zoom Super Speed Craw trailer for the remainder of the tournament. (5/16 ounce) [si.com](https://www.si.com/onsi/fishing/bass-fishing/final-day-bassmaster-elite-st-johns-river-bill-lowen-wins-second-elite-trophy)

> [!evidence]- Source wording (verbatim, verified against the page)
> - when I'm fishing shallow I like to use a chunk-style trailer. (develop.bassmaster.com)
> - I like a twin-tail trailer like the Zoom Fat Albert Twin Tail Grub. (develop.bassmaster.com)
> - the dirtier the water, the bigger the trailer I use. (develop.bassmaster.com)
> - I'll also scale down my jig trailer. (develop.bassmaster.com)
> - If the water's dirty, I like bright or dark colors that show up well (develop.bassmaster.com)
> - natural colors like green pumpkin or watermelon that blend in with the surroundings. (develop.bassmaster.com)
> - Trailer sizes also affect a jig’s fall rate (mysterytacklebox.com)
> - Try a small chunk to make a heavy jig fall faster when fishing deep water. (mysterytacklebox.com)
> - Any time the water temperature drops below 60 degrees, the straight-tail chunk is the best option (mysterytacklebox.com)
> - Make your jig a little more compact then by downsizing the trailer. (mysterytacklebox.com)
> - A plastic craw generates a lot of action from its flopping pincers (mysterytacklebox.com)
> - Other trailers that work well for swimming a jig in the fall include single- or double-tail grubs and small swimbaits. (mysterytacklebox.com)
> - One of the first steps to choosing the right trailer is to figure out what the bass in your area are likely eating. (mysterytacklebox.com)
> - For bluegills or bream, try something with a wider profile like a flapping craw or creature bait. (mysterytacklebox.com)
> - Craws between 4 and 5 inches work best as flipping jig trailers. (si.com)
> - Best size chunk trailer is 3.5 to 4 inches. (si.com)
> - A trailer will also slow down the descent rate of a flipping jig (si.com)
> - sticking with a paddletail to resemble bluegill or shad is likely your best bet. (outdoorlife.com)
> - throwing a crawfish style trailer works well since the bass in those grass flats love to feed on crawfish (outdoorlife.com)
> - Baits like soft-plastic jerkbaits and minnow bodies make great trailers for imitating baitfish or bluegills, (tacklewarehouse.com)
> - These living-rubber skirted jigs, attached to a weedless lead or Tungsten head and hook, are simple in design and deadly in underwater action and execution. (si.com)
> - Partnering up a swimbait and flipping jig gives a cool look when dropping vertically, imitating a nose-down minnow or baitfish fleeing toward bottom. (si.com)
> - When it comes to pairing a soft plastic trailer with a flipping jig, craws, chunks, creature baits, and swimbaits all have a time and place (si.com)
> - For crawfish, try a double-tailed grub or craw. (mysterytacklebox.com)
> - The key is to choose a trailer that will look and feel like the desired prey species. (mysterytacklebox.com)
> - If its bluegills the bass are eating – look for a jig in the green pumpkin or blueish color. (mysterytacklebox.com)
> - If the bass are chasing crawfish on the bottom, try the browns, oranges, or greens. (mysterytacklebox.com)
> - Rigging his Boo Jig with a YUM Craw Chunk or Craw Papi (for colder water), Warner knows that weight is his friend. (lurenet.com)
> - If I’m dragging, I’m always going to use a YUM Craw Papi for the realistic look. (lurenet.com)
> - If I’m throwing a really bulky jig, I want that trailer to stick out past the jig. The YUM Christie Craw, for example, has really bowed legs on it so it gets those appendages out there where they actually catch water. (lurenet.com)
> - By contrast, a YUM Spine Craw, which is very compact, behind a bulky jig is not going to catch a lot of water. There’s a lot of characteristics that come into not only picking the style of trailer, but the size and length. (lurenet.com)
> - Often Christie will cut off an inch or so of a trailer’s body to create a compact jig profile for finicky fish. He’ll also do this during the spawn when fish are just biting off the trailer’s pinchers. (lurenet.com)
> - For punching, I might bite off some of the appendages of the bigger trailers to make the bait go through the cover better (lurenet.com)
> - If Christie notices bright orange pincher tips on crawfish regurgitated in his livewell or if he spots bream with prominent chartreuse-tipped tails, he’ll accent his jig trailers with the appropriate dyes. (lurenet.com)
> - On Day 1 he did most of his damage with a blue craw, 3/8-ounce, signature series, Lure Parts Online flipping jig with a Zoom Super Chunk. (si.com)
> - From then on, he did most of his work with a 5/16-ounce blue craw signature series Lure Parts Online swim jig with a Zoom Super Speed Craw. (si.com)

## Gear and specs

- Craw trailers sized between 4 and 5 inches are recommended for use with flipping jigs. (4-5 inches) [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- Chunk trailers sized between 3.5 and 4 inches are the best size for pairing with a flipping jig. (3.5-4 inches) [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- A 4-inch swimbait trailer is recommended for use with flipping jigs. (4 inch) [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- Jason Christie uses a 5/8-ounce War Eagle Jiu-Jigsu paired with a YUM Craw Chunk for flipping shallow cover. (5/8 ounce) [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)
- Chad Warner uses a Booyah Boo Jig with a 30-strand fiber weed guard to navigate wood and stumps effectively. (30 strand) [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)
- Warner recommends using a jig weight of at least 1/2 ounce to improve accuracy when flipping and pitching. (1/2 ounce) [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)
- Christie uses a 3/4-ounce War Eagle Football Jig with a YUM Spine Craw for slow dragging work. (3/4 ounce) [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)
- A 3.25-inch Craw Chunk trailer is used to slow down the bait or keep it higher in the water column. (3.25 inch) [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Craws between 4 and 5 inches work best as flipping jig trailers. (si.com)
> - Best size chunk trailer is 3.5 to 4 inches. (si.com)
> - Choose a 4 inch swimbait trailer for your flipping jigs. (si.com)
> - Christie’s going with the 5/8-ounce War Eagle Jiu-Jigsu he used during his wins at the Bassmaster Classic and the Lake Chickamauga Elite. Paired with a YUM Craw Chunk , it’s a good all-around choice for docks, rocks, bushes and other shallow cover. (lurenet.com)
> - Warner’s also a Jiu-Jigsu fan, but he’ll also flip a Booyah Boo Jig , as that 30-strand fiber weed guard allows it to effectively navigate wood, laydowns, stumps and root balls. (lurenet.com)
> - Go as heavy as possible for accuracy,” he said. “If you can keep it in that 1/2-ounce or heavier, it allows you to be more accurate with your flipping and pitching. (lurenet.com)
> - For his slow dragging work, Christie’s partial to a 3/4-ounce War Eagle Football Jig with a YUM Spine Craw . (lurenet.com)
> - If he needs to slow down the bait or keep it higher in the water column, he’ll add a bigger trailer like a 3.25-inch Craw Chunk. (lurenet.com)

## Retrieve and presentation

- Adding a trailer slows the descent rate of the flipping jig, allowing it to remain in the strike zone longer during the drop. [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- The swimbait trailer should be allowed to do all the work during the vertical drop to attract largemouth bass. [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- When flipping in clear water, Christie advises placing the bait as close to the fish as possible rather than working the perimeter. (5 feet) [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)
- When dragging a jig, Warner employs a slower movement to give bass no hesitation in wanting to bite. [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)
- Christie uses the jig as a clean-up bait after fish stop biting a crankbait, rather than for initial fish finding. [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)
- The swim jig was fished very slowly to match the fish's preference in cold water conditions. [si.com](https://www.si.com/onsi/fishing/bass-fishing/final-day-bassmaster-elite-st-johns-river-bill-lowen-wins-second-elite-trophy)

> [!evidence]- Source wording (verbatim, verified against the page)
> - A trailer will also slow down the descent rate of a flipping jig, allowing the lure to stay in the strike zone longer while working its alluring charm on the way down. (si.com)
> - Let the swimbait trailer do all of the work on the drop. Believe me, largemouth bass will definitely take notice. (si.com)
> - With the quick fall, you don’t want to dink around on the cover; you want to go right to where you think that fish is,” Christie said. “On a bush that’s 5 feet in diameter, I won’t flip the perimeter; I want to put that bait as close to the fish as possible to make him react. (lurenet.com)
> - If I’m dragging, it’s typically a slower movement and if that bass is going to look at it, I want them to have no hesitation on wanting to bite that thing. (lurenet.com)
> - This is what I’d call a good clean-up bait. I don’t like throwing it to find fish; I’ll throw it after they stop biting a crankbait and I’ll usually catch a couple more that way. (lurenet.com)
> - “The key was fishing that swim jig really slow,” Lowen said. “In that cold water, they just wanted that bait moving slowly.” (si.com)

## Conditions: season, clarity, depth, temperature

- The flipping jig is effective in various cover types including docks, laydowns, undercut banks, weed clumps, and pads. [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- Soft plastic craw trailers are particularly effective for catching active bass during summertime when water temperatures are warm. [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- Craw trailers are recommended when the water is very warm and bass are aggressive and feeding actively. [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- Craw trailers are ideal for stained or muddy water because their flapping claws create significant vibration. [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- Chunk trailers excel in clear water or when water temperatures are chilly and bass are less active. [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- The combination of a flipping jig and chunk trailer is effective for targeting bedding fish in the spring. [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- Creature bait trailers are preferred when fishing thick cover or murky water where bass may struggle to find bait. [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- This technique is effective for pitching to undercut banks, boat docks, and dunking cabbage bed pockets. [si.com](https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing)
- In clear water, use subtle natural colors and translucent tones for the trailer. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/choose-proper-swim-jig-trailer)
- In stained or dirty water, use trailers with high contrast or dark and bright colors like black, blue, purple, or chartreuse. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/choose-proper-swim-jig-trailer)
- The swim jig and trailer combination can emulate various forage species in any water condition. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/choose-proper-swim-jig-trailer)
- Christie prefers heavier jigs in cleaner water with at least 6 inches of visibility because the fast fall triggers fish. (6 inches) [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)
- Christie uses this jig and trailer combination on offshore cover in water depths of 8 to 20 feet during summer and winter. (8-20 feet) [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)
- Warmer water temperatures require more active trailer designs, while lower temperatures favor subtle forms. [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)
- Higher water clarity and heavy fishing pressure favor the use of subtle trailer designs. [lurenet.com](https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/)
- The angler fished in Deep Creek, a St. Johns tributary with 20-foot depths, to find stability against a cold front. (20 foot) [si.com](https://www.si.com/onsi/fishing/bass-fishing/final-day-bassmaster-elite-st-johns-river-bill-lowen-wins-second-elite-trophy)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Prime baits for tossing to docks and laydowns, undercut banks, weed clumps and edges, or pads and slop, the flipping jig is a versatile four-season lure that is guaranteed to get bit. (si.com)
> - The soft plastic craw is one of my favorite flipping jig trailers and for good reason - they mimic a freshwater crustacean perfectly and seem to ring the dinner bell loud for those active summertime bass. (si.com)
> - A flipping jig trailer I routinely reach for when the water is bathtub warm, the added action from the craws tip the odds in your favor if bass are aggressive and chomping at the bit. (si.com)
> - Craw trailers also give off a ton of vibration due to their flapping claws, making them an ideal option when fishing stained or muddy water. (si.com)
> - Think of the chunk as more of a finesse trailer for your flipping jig, excelling in clear water or when water temperatures are chilly and largemouth bass have a case of lock jaw. (si.com)
> - And if you target bedding fish in the spring where legal, the tandem combo of a flipping jig and chunk is a hands-down winner. (si.com)
> - If fishing thick cover where bass might not easily find a bait or water that is murky or muddy, the creature bait gets the nod as the preferred flipping jig trailer. (si.com)
> - Perfect for pitching to undercut banks or boat docks, I also like to dunk cabbage bed pockets with this one-two punch. (si.com)
> - In clear water, opt for more subtle natural colors and translucent tones. (mysterytacklebox.com)
> - If the water is stained or dirty, us a jig with more contrast and either dark or bright colors like black and blue, purple, or chartreuse. (mysterytacklebox.com)
> - a swim jig and swim jig trailer combo has the ability to emulate all forage species in any water condition from coast to coast. (mysterytacklebox.com)
> - Christie noted that he’ll turn to the Jiu-Jigsu more in cleaner water — about 6 inches of visibility or better — than in dirty water because of the weight. As water dirties, the fish need more time to spot a bait, whereas, in greater clarity, that fast fall triggers them. (lurenet.com)
> - I use this on the typical offshore stuff during summer and winter, when the fish are in 8-20 feet around anything from Kentucky Lake ledges to rock piles, to old brush,” Christie said. (lurenet.com)
> - Action: The warmer the water, the more active he wants his trailers. Subtle forms work best for lower temperatures. (lurenet.com)
> - Heavy fishing pressure and higher water clarity also bring the subtle trailers to the forefront. (lurenet.com)
> - He spent the entire tournament in Deep Creek, a St. Johns tributary with 20-foot depths that offered stability against the week’s brutal cold front. (si.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The core mechanic of this technique relies on manipulating the fall rate and profile of a skirted jig. By attaching a soft plastic trailer, you alter how the bait moves through the water column, creating a specific silhouette that mimics local forage. The primary goal is to make the combination look and feel like the prey species the bass are currently targeting, whether that is crawfish, bluegill, or shad. When you drop the rig, the trailer adds volume and movement, slowing the descent and keeping the bait in the strike zone longer. This extended presentation allows hesitant fish to investigate the suspended profile, triggering a reaction strike based on visual cues or vibration. In clear water, the subtle motion of a straight-tail chunk imitates a fleeing minnow, while in stained conditions, the flopping pincers of a craw generate significant vibration that bass can detect from a distance. The interplay between the skirt and the trailer creates a lifelike escape pattern that appeals to predatory instincts.
>
> Water clarity and temperature dictate the specific style of action required. In murky or muddy water, you need a trailer with high contrast and significant movement to cut through the turbidity. Craws and creature baits are ideal here because their appendages create a distinct vibration signature. Conversely, in clear water or when temperatures drop below sixty degrees, bass become more selective and less active. A smaller, more compact trailer with subtle action becomes necessary to avoid spooking fish. The size of the trailer directly influences the jig's fall rate; a larger chunk slows the drop, while a smaller profile allows for a faster, more natural sink. This control is vital for matching the depth where fish are holding, especially when targeting bedding fish or those suspended near structure. The bait must appear realistic in both shape and behavior to provoke a strike.
>
> The feeding behavior triggered depends heavily on the environment. During warm summer months, aggressive bass respond to active designs that mimic injured prey. The rapid movement of a paddletail or a flapping craw triggers immediate, violent strikes. In colder conditions, however, the approach must be slower and more deliberate. A straight-tail chunk or a small swimbait trailer imitates a nose-down minnow fleeing toward the bottom, a posture that bass find irresistible when they are sluggish. The vertical presentation created by pairing a swimbait with a flipping jig is particularly effective in these scenarios. By allowing the trailer to do the work during the drop, you present a convincing imitation of natural forage. This method works well around wood, docks, and shallow grass, where bass hold tight to cover. The key is to match the trailer's action and size to the prevailing conditions, ensuring the bait remains visible and appealing regardless of the water's state.
>
> ### Building the setup
>
> Start by selecting a weedless lead or tungsten head that matches the cover you intend to fish. A heavier head, such as one weighing at least 1/2 ounce, improves accuracy when pitching into tight spaces like docks or wood. If you are working in clear water where visibility is at least 6 inches, a heavier jig helps trigger strikes through a faster fall. For colder conditions or less active fish, a lighter weight allows for a slower presentation. Once the head is chosen, thread the hook through the thickest section of your selected trailer. This placement prevents the soft plastic from sliding off during hard strikes and ensures the bait stays secure. The primary goal is to make the bait look and feel like local prey, so match the trailer to the forage first. If bass are feeding on crawfish, choose a double-tailed grub or a craw. For bluegill or shad, a paddletail or a wider-profile flapping creature bait works best. In stained or muddy water, use bright or dark colors like black, blue, or chartreuse to help the fish find the bait. In clearer water, scale down the size and stick to natural tones like green pumpkin or watermelon to blend in with the surroundings.
>
> Size selection directly affects how the rig moves and falls. A trailer slows the descent rate of the flipping jig, allowing it to remain in the strike zone longer during the drop. If you need the jig to fall faster in deep water, use a small chunk. Conversely, a larger trailer creates more drag and a slower sink. For flipping into shallow cover, craws sized between 4 and 5 inches work well. Chunk trailers around 3.5 to 4 inches are ideal for a compact profile. If the fish are finicky, you might cut an inch off the trailer's body to create a tighter presentation. When using a bulky jig, ensure the trailer is sized to stick out past the jig head to catch water effectively. Compact trailers behind bulky jigs may fail to create the necessary action. Check the rig by casting it into clear water and watching the fall. The trailer should hang naturally without tangling around the hook point. If the tail tangles, trim it slightly. The bait should run true, imitating a nose-down minnow or a fleeing craw. Adjust the length and thickness until the movement looks natural and the fall rate matches the conditions. A well-rigged setup presents the bait as local prey, increasing the chances of a strike from bass holding in wood, shallow grass, or under docks.
>
> ### Choosing the gear
>
> Selecting the right rod and reel is fundamental to executing this technique effectively. A seven-foot medium-heavy rod provides the necessary backbone to punch through thick vegetation and set hooks firmly in heavy cover. This power is essential when flipping into wood or docks, where snags are common. The rod's sensitivity allows you to feel the subtle tick or thump on the line that indicates a strike, requiring an immediate hook set to secure the fish. Avoid setting the hook too aggressively, as this can tear the jig out of the fish's mouth, especially when using soft plastic trailers. A high-gear ratio reel, typically seven-to-one or eight-to-one, enables quick line retrieval when the jig gets snagged or needs to be repositioned. This speed is crucial for maintaining control and preventing the bait from getting lost in heavy cover. The combination of a powerful rod and a fast reel ensures you have the leverage and speed needed to handle the rig in challenging environments.
>
> Line choice and weight reasoning further refine your control over the presentation. While specific pound-test numbers are not provided, the general principle is to use a line that offers a balance between strength and sensitivity. A lighter line may provide better feel in clear water, while a heavier line offers more durability in heavy cover. The weight of the jig, as previously noted, should be at least half an ounce for accuracy. Heavier weights, such as three-quarters of an ounce, are useful for slow dragging work, allowing you to cover more water while maintaining contact with the bottom. The trailer size also affects the overall drag; a larger trailer increases resistance, which can slow the fall and reduce action. This is beneficial in certain conditions but can be detrimental if the bait becomes too sluggish. Adjust the weight and trailer size to find the right balance for the specific situation, ensuring the bait moves naturally and remains in the strike zone.
>
> Depth control and hookups are influenced by the interplay between gear and bait. Varying the twitch speed helps determine the preferred depth, as faster retrieves keep the bait higher in the water column. Short, sharp twitches mimic a wounded prey item, triggering aggressive reaction strikes from bass hiding in nearby structure. Allowing the jig to hang motionless for a few seconds often entices hesitant fish to investigate the suspended trailer. This pause is particularly effective in cold water, where bass are less active. In clear water, placing the bait as close to the fish as possible, rather than working the perimeter, increases your chances of a strike. The gear you choose should enhance your ability to control these variables, providing the feel and responsiveness needed to adapt to changing conditions. By carefully selecting your rod, reel, and line, you create a setup that maximizes your control and effectiveness, ensuring you can present the bait in the most appealing manner possible.
>
> ### Working the bait
>
> The primary function of the trailer is to manipulate the jig's descent and presentation. Adding a soft plastic body slows the descent rate, allowing the bait to remain in the strike zone longer during the drop. This delay is critical when targeting hesitant fish, as it gives them time to commit to the bait. You can further control this fall by adjusting the trailer size; a smaller chunk makes a heavy jig fall faster in deep water, while a larger body increases drag and keeps the bait higher in the water column. For a vertical presentation, pair a swimbait trailer with a flipping jig to imitate a nose-down minnow fleeing toward the bottom. Let the swimbait do all the work during this vertical drop to attract largemouth bass effectively.
>
> Retrieving the bait requires matching the cadence to the water temperature and fish activity. In warmer conditions, short, sharp twitches mimic a wounded prey item, triggering aggressive reaction strikes from bass hiding in nearby structure. When the water is colder, employ a slower movement to give bass no hesitation in wanting to bite. Allowing the jig to hang motionless for a few seconds often entices hesitant fish to investigate the suspended trailer. Varying the twitch speed helps determine the preferred depth, as faster retrieves keep the bait higher in the water column. If you are fishing in heavy cover, retrieving too quickly causes the jig to bounce off the bottom, missing the strike zone entirely. A steady, slow drag is often more effective in these scenarios, providing a realistic look that bass can track easily.
>
> Reading the bite is as important as the presentation. Feeling for a subtle tick or thump on the line indicates a strike, requiring an immediate hook set to secure the fish. However, setting the hook too aggressively can tear the jig out of the fish's mouth, especially when using soft plastic trailers. A firm but controlled motion is necessary to penetrate the jaw without damaging the bait. If the trailer is too large for the jig head, it creates excessive drag, slowing the fall and reducing action. Failing to trim the trailer's tail can also cause it to tangle around the hook point, ruining the presentation. Ensure the trailer is sized to stick out past the jig head to catch water effectively, as compact trailers behind bulky jigs may fail to create the necessary vibration and movement to attract strikes.
>
> ### Reading conditions
>
> Water temperature and clarity dictate the style of trailer you should select. Warmer water temperatures require more active trailer designs, while lower temperatures favor subtle forms. Below 60F water, a straight-tail chunk is best, as it provides a subtle profile that matches the slower metabolism of the fish. In contrast, craw trailers are recommended when the water is very warm and bass are aggressive and feeding actively. Their flapping claws create significant vibration, which helps bass locate the bait in stained or muddy water. When the water is clear, scale the trailer down and use subtle natural colors and translucent tones. This approach blends in with the surroundings and appeals to visually oriented fish in high-visibility conditions.
>
> Seasonal changes also influence your strategy. In early spring, bass are shallow and holding tight to cover, making them vulnerable to short casts. The combination of a flipping jig and chunk trailer is effective for targeting bedding fish in the spring, as it presents a compact profile that is easy for them to consume. During summer, soft plastic craw trailers are particularly effective for catching active bass when water temperatures are warm. In fall, grubs and small swimbaits work well for swimming a jig, as the fish become more aggressive and willing to chase moving bait. Winter fishing often requires a slower retrieve and a smaller trailer to match the lethargic behavior of the fish. The swim jig and trailer combination can emulate various forage species in any water condition, allowing you to adapt to the specific needs of the season.
>
> Clarity and light conditions further refine your choices. In stained or dirty water, use trailers with high contrast or dark and bright colors like black, blue, purple, or chartreuse. These colors provide better visibility, helping bass locate the bait in low-light conditions. In clear water, natural green pumpkin or watermelon colors are preferred, as they blend in with the surroundings. Higher water clarity and heavy fishing pressure favor the use of subtle trailer designs, as fish become more wary and selective. When visibility is limited, darker trailer colors provide better visibility, helping bass locate the bait. By adjusting your trailer size and color to match the water clarity and light conditions, you can maximize your chances of attracting strikes from bass in various environments.
>
> ### Cover and structure
>
> Wood piles and laydowns demand a presentation that penetrates without snagging, making the flipping jig an ideal choice for these structures. The weedless design of the head allows you to punch through the gaps in the timber, while the trailer adds the necessary profile to trigger a reaction from bass holding tight. When approaching a stump field, cast directly into the voids rather than around the edges, as the fish often position themselves in the dark spaces beneath the wood. The vibration created by a craw trailer is particularly effective here, as it mimics the movement of prey escaping into the safety of the structure. You want the bait to settle into the cracks, where a short, sharp twitch can mimic a wounded crawfish trying to escape. This setup works well in stained or muddy water, where the visual clarity is low and the bass rely more on lateral line vibration to locate food. The flapping pincers of a soft plastic craw create significant vibration, helping the fish find the bait even when visibility is minimal. Avoid using overly bulky trailers in tight wood, as they may get hung up on the hook point or the weed guard, ruining your presentation. Instead, select a compact profile that can navigate the narrow spaces between the logs and roots.
>
> Shallow grass flats present a different challenge, requiring a trailer that imitates the forage species the bass are actively feeding on. If the local prey is crawfish, a double-tailed grub or a standard craw is the best choice, as it matches the natural movement of the prey. The trailer should be sized to stick out past the jig head to catch water effectively, ensuring that the bait moves naturally as it is dragged through the vegetation. In these environments, a slower retrieve is often more productive, allowing the bass to follow the bait without hesitation. The grass provides a natural barrier that keeps the bait from drifting too far, making it easier to control the presentation. When fishing these areas, focus on the edges where the grass meets open water, as this is where the bass often ambush their prey. The combination of a flipping jig and a chunk trailer is also effective for targeting bedding fish in the spring, as the compact profile allows the bait to move through the grass without getting tangled. Avoid using large swimbait trailers in thick grass, as they can create excessive drag and slow the fall, reducing the action of the bait. Instead, choose a trailer that is streamlined and can move freely through the vegetation.
>
> Docks and undercut banks are prime locations for this technique, as the bass often hold in the shadows beneath the structure. The vertical presentation created by a swimbait trailer imitates a nose-down minnow fleeing toward the bottom, which is a natural food source for bass in these areas. When pitching to these structures, place the bait as close to the fish as possible rather than working the perimeter, as this increases the likelihood of a strike. The trailer should be allowed to do all the work during the vertical drop, attracting the bass with its natural movement. In clear water, use subtle natural colors and translucent tones for the trailer, as the bass are more likely to be wary and selective. The natural colors blend in with the surroundings, making the bait less suspicious to the fish. Avoid using bright or high-contrast colors in clear water, as they may spook the bass and reduce your chances of a strike. Instead, focus on a presentation that is subtle and natural, allowing the bass to feel comfortable enough to approach the bait. This approach is particularly effective in summer and fall, when the bass are more active and feeding aggressively.
>
> ### Mistakes and fixes
>
> One frequent error involves selecting a trailer that is too large for the jig head. This mismatch creates excessive drag, which slows the fall and reduces the natural action you need to attract strikes. The result is a bait that feels sluggish and fails to trigger reaction bites from bass hiding in nearby structure. To fix this, trim the trailer down to a compact profile. Cutting an inch off the body often helps finicky fish or during spawn, ensuring the bait moves efficiently through the water. Another common issue is setting the hook too aggressively. When using soft plastic trailers, a violent strike can tear the jig out of the fish's mouth. Instead, focus on a firm but controlled hook set that secures the fish without damaging the presentation. This balance is essential for keeping the bait intact and the fish hooked.
>
> Failing to trim the trailer's tail can also cause problems. The tail may tangle around the hook point, ruining the entire presentation and making the bait unrecognizable to bass. Regularly check your rig and trim any excess material to prevent this tangle. Additionally, retrieving too quickly through heavy cover causes the jig to bounce off the bottom. This action misses the strike zone entirely, leaving the bait in the wrong depth for the fish. Slow down your retrieve to keep the bait in the strike zone longer. This adjustment allows the trailer to do its work and increases your chances of a hit.
>
> Finally, using a trailer that does not match the local forage can lead to missed opportunities. The primary goal of trailer selection is to make the bait look and feel like the local prey species. If you are targeting crawfish, select a double-tailed grub or craw. For bluegill, use a wider-profile flapping craw or creature bait. Matching the forage ensures that the bait appeals to the bass's natural instincts. By correcting these common errors, you can improve your presentation and increase your success on the water.
>
> ### Adjusting when it is not working
>
> When your jig trailer pairing is not producing results, start by adjusting the weight of your jig. A heavier jig can improve accuracy when flipping and pitching, especially in clear water where visibility is at least six inches. The fast fall triggered by a heavier weight can attract fish that are holding tight to cover. If the weight is not the issue, consider changing the size of your trailer. Downsize the trailer to make the jig more compact, which can be effective during spawn or when fish are finicky. Alternatively, scale up the trailer in dirty water to increase visibility and action.
>
> Next, adjust the color of your trailer to match the water clarity and forage. In clear water, use subtle natural colors like green pumpkin or watermelon. In stained or muddy water, opt for high-contrast or dark and bright colors like black, blue, purple, or chartreuse. Matching the color to the local forage, such as orange pincher tips for crawfish or chartreuse tails for bream, can also enhance your presentation. If the color is not the problem, try changing your retrieve speed. A slower retrieve can be more effective in cold water, while a faster retrieve can keep the bait higher in the water column in warmer conditions.
>
> Finally, consider changing your location. Move to different cover types, such as docks, laydowns, or weed clumps, where bass may be holding. In clear water, place the bait as close to the fish as possible rather than working the perimeter. By systematically adjusting weight, size, color, speed, and location, you can fine-tune your presentation and increase your chances of success.
>
> ### Adapting it to stained, grassy and tannic waters
>
> Stained water changes how bass locate prey, shifting the priority from visual detail to vibration and silhouette. When tannins color the water, light penetration drops, so you need a trailer that creates a strong pulse to draw attention from a distance. Craws and creature baits excel here because their flopping pincers generate significant vibration that cuts through the murky medium. This action mimics the erratic movement of a fleeing crawfish, which is a primary forage item in grassy environments. The goal is to make the bait feel as large and active as possible, compensating for the reduced visibility that natural, subtle colors would provide in clear conditions. You are essentially trading finesse for presence, ensuring the fish can sense the offering even if they cannot see it clearly.
>
> Color selection follows the same logic of contrast. In these tea-colored waters, high-contrast or dark and bright colors like black, blue, purple, or chartreuse help the bass locate the bait in low-light conditions. Natural tones like green pumpkin or watermelon, which work well in clarity, often disappear into the background when the water is stained. Instead, you want a profile that stands out against the brown or tan backdrop. Accents like orange pincher tips on a craw trailer can also help, mimicking the natural coloration of the forage while adding a splash of visibility. This approach ensures the bait remains detectable to bass holding in the edges of shallow grass or near wood.
>
> The physical interaction with cover also dictates your choice. Grass flats and wood piles require a trailer that can pass through vegetation without snagging, yet still maintain action. A double-tailed grub or a craw with a robust body profile works well here, as it creates a wider wake and more water displacement. This is particularly effective when bass are aggressive and feeding actively, which is common in warmer water temperatures. The added bulk helps the bait stay in the strike zone longer, giving the fish more time to react to the vibration. By combining a high-contrast color with a high-action trailer, you create a presentation that is both visible and enticing, even in the most challenging stained conditions.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Thread the jig head hook through the trailer's thickest section to prevent the bait from sliding off during hard strikes. *(judge: plausible)*
> - Offset hooks on the jig head position the trailer slightly off-center, creating a natural swimming motion that attracts strikes. *(judge: plausible)*
> **Gear**
> - A seven-foot medium-heavy rod provides the necessary backbone to punch through thick vegetation and set hooks firmly in heavy cover. *(judge: plausible)*
> - A high-gear ratio reel, typically 7:1 to 8:1, enables quick line retrieval when the jig gets snagged or needs to be repositioned. *(judge: plausible)*
> **Retrieve**
> - Short, sharp twitches mimic a wounded prey item, triggering aggressive reaction strikes from bass hiding in nearby structure. *(judge: plausible)*
> - Allowing the jig to hang motionless for a few seconds often entices hesitant fish to investigate the suspended trailer. *(judge: plausible)*
> - Feeling for a subtle tick or thump on the line indicates a strike, requiring an immediate hook set to secure the fish. *(judge: plausible)*
> - Varying the twitch speed helps determine the preferred depth, as faster retrieves keep the bait higher in the water column. *(judge: plausible)*
> **Mistakes**
> - Setting the hook too aggressively can tear the jig out of the fish's mouth, especially when using soft plastic trailers. *(judge: plausible)*
> - Using a trailer that is too large for the jig head creates excessive drag, slowing the fall and reducing action. *(judge: supported)*
> - Failing to trim the trailer's tail can cause it to tangle around the hook point, ruining the presentation. *(judge: plausible)*
> - Retrieving too quickly through heavy cover causes the jig to bounce off the bottom, missing the strike zone entirely. *(judge: plausible)*
> **Conditions**
> - Jig trailers excel in early spring when bass are shallow and holding tight to cover, making them vulnerable to short casts. *(judge: plausible)*
> - In stained water, darker trailer colors provide better visibility, helping bass locate the bait in low-light conditions. *(judge: supported)*
> - Cold water temperatures below fifty degrees often slow bass metabolism, making a slower retrieve and smaller trailer more effective. *(judge: plausible)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Catalog baits for this technique (owned class, not yet inventoried)

- [[cat-big-bite-baits-yomama|Big Bite Baits Yomama]]
- [[cat-gary-yamamoto-fat-baby-craw|Gary Yamamoto Fat Baby Craw]]
- [[cat-gary-yamamoto-zako-slim|Gary Yamamoto Zako Slim]]
- [[cat-gary-yamamoto-zako-swimbait|Gary Yamamoto Zako Swimbait]]
- [[cat-reaction-innovations-skinny-dipper|Reaction Innovations Skinny Dipper]]
- [[cat-reaction-innovations-smallie-beaver|Reaction Innovations Smallie Beaver]]
- [[cat-reaction-innovations-sweet-beaver|Reaction Innovations Sweet Beaver]]
- [[cat-strike-king-denny-brauer-structure-casting-jig|Strike King Denny Brauer Structure Casting Jig]]
- [[cat-strike-king-rage-craw|Strike King Rage Craw]]
- [[cat-strike-king-rage-db-craw|Strike King Rage DB Craw]]
- [[cat-strike-king-rage-swimmer|Strike King Rage Swimmer]]
- [[cat-strike-king-tour-grade-football-finesse-jig|Strike King Tour Grade Football Finesse Jig]]

## Example baits (private reference photos)

> [!info]- Photos of catalog baits fished with this technique
> Retailer or maker thumbnails kept in a gitignored local folder; not republished. Each links to its catalog note.
>
> | | | |
> |---|---|---|
> | ![[cat-strike-king-denny-brauer-structure-casting-jig-01-bama-craw.webp\|140]]<br>[[cat-strike-king-denny-brauer-structure-casting-jig|Strike King Denny Brauer Structure Casting Jig]] | ![[cat-strike-king-rage-craw-01-green-pumpkin.webp\|140]]<br>[[cat-strike-king-rage-craw|Strike King Rage Craw]] | ![[cat-strike-king-rage-db-craw-01-bama-craw.webp\|140]]<br>[[cat-strike-king-rage-db-craw|Strike King Rage DB Craw]] |
> | ![[cat-strike-king-rage-swimmer-01-kvd-magic.webp\|140]]<br>[[cat-strike-king-rage-swimmer|Strike King Rage Swimmer]] | ![[cat-strike-king-tour-grade-football-finesse-jig-01-mizzou-craw.webp\|140]]<br>[[cat-strike-king-tour-grade-football-finesse-jig|Strike King Tour Grade Football Finesse Jig]] |  |

## Waters with matching cited cover

- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: docks, shallow-grass, wood)
- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: docks, shallow-grass, wood)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: docks, shallow-grass, wood)
- [[loc-doctors-lake|Doctors Lake]] (cited cover: docks, shallow-grass)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: docks, shallow-grass)
- [[loc-lake-george|Lake George]] (cited cover: docks, shallow-grass)
- [[loc-lake-grandin|Lake Grandin]] (cited cover: docks, shallow-grass)
- [[loc-lower-st-johns-river|Lower St. Johns River (Jacksonville to Palatka)]] (cited cover: docks, shallow-grass)

## Field protocols (AI-generated)

- [[proto-jig-trailers|Jig Trailers protocols]]
- [[proto-jig-skirt-colors|Jig Skirt Colors protocols]]

## Related techniques

- [[tech-football-jig|Football Jig]]
- [[tech-hack-attack-heavy-jig|Hack Attack / Heavy Flipping Jig]]
- [[tech-flipping|Flipping]]
- [[tech-pitching|Pitching]]
- [[tech-punching|Punching]]
- [[tech-swim-jig|Swim Jig]]
- [[tech-finesse-jig|Finesse / Casting Jig]]
- [[tech-bladed-jig|Bladed Jig (ChatterBait)]]

> [!attention]- Not found / dropped
> - north florida specifics
> - mistakes

> [!methodology-and-sources]- Sources
> - develop.bassmaster.com: https://develop.bassmaster.com/how-to/news/selecting-a-jig-trailer/ (quality: medium)
> - mysterytacklebox.com: https://mysterytacklebox.com/blogs/fish-tales/choose-proper-swim-jig-trailer (quality: medium)
> - mysterytacklebox.com: https://mysterytacklebox.com/blogs/fish-tales/pick-right-jig-trailer (quality: medium)
> - www.outdoorlife.com: https://www.outdoorlife.com/fishing/how-to-fish-a-swim-jig.md (quality: medium)
> - www.si.com: https://www.si.com/onsi/fishing/bass-fishing/flipping-jig-trailers-largemouth-bass-fishing (quality: medium)
> - www.tacklewarehouse.com: https://www.tacklewarehouse.com/bass-fishing/gear-guides/bladed-jig-patterns-techniques-for-bass-fishing.html (quality: medium)
> - www.lurenet.com: https://www.lurenet.com/blog/lure-selection-strategies-pros-guide-on-how-to-choose-the-right-bass-fishing-jig/ (quality: medium)
> - www.si.com: https://www.si.com/onsi/fishing/bass-fishing/final-day-bassmaster-elite-st-johns-river-bill-lowen-wins-second-elite-trophy (quality: medium)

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

