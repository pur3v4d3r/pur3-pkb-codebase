---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/hard-baits
- fishing/bass
- fishing/jerkbait
aliases:
- Twitch-and-Pause Cadence
- twitch and pause
- jerk jerk pause
- jerkbait retrieve
- pause cadence
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-hard-baits]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-weightless-fluke]]'
- '[[tech-suspending-jerkbait]]'
- '[[tech-floating-minnow-twitch]]'
technique_slug: jerkbait-cadence
family: hard-baits
flagship: false
seasons:
- pre-spawn
- winter
clarities:
- clear
depth_min_ft: 4
depth_max_ft: 12
cover:
- bluff-walls
- points
- docks
- rock
forage: []
target_species:
- largemouth bass
- smallmouth bass
bait_classes:
- suspending-jerkbait
- floating-jerkbait
model_categories:
- jerkbait
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 4
claim_count: 89
ai_claim_count: 14
source_count: 9
filter_season: pre-spawn
filter_clarity: clear
---
# Twitch-and-Pause Cadence

> [!abstract] Overview
> Jerkbait cadence is a rhythm of rod-tip twitches followed by pauses, with slack in the line between twitches. Colder water calls for longer pauses (seconds up to 15-50+ in very cold water) and faster, tighter cadence as water warms; strikes usually come on the pause.
> Part of [[moc-technique-hard-baits|the Hard Baits family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Twitch-and-Pause Cadence]
[**Family**:: Hard Baits]
[**Baits-in-vault**:: 4]
[**Cited-claims**:: 89]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-winter|winter]]
> - water: clear
> - depth: 4 to 12 ft
> - water temperature: 40 to 60 F
> - cover: bluff-walls, points, docks, rock

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ○ spawn ○ post-spawn ○ summer ○    │
│               fall ● winter                                  │
│ Water         ○ tannic ○ stained ○ muddy ● clear             │
│ Cover         bluff-walls, points, docks, rock               │
│ Forage        -                                              │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ····████████········
            4 to 12 ft
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Water is cold and bass are inactive"| A0["Extend pauses to 10-50 seconds or more between jerk strokes."]
  Q -->|"Bass follow the lure but do not strike"| A1["Speed up the retrieve to reduce inspection time."]
  Q -->|"Bass are protecting their fry"| A2["Slowly pull a floating jerkbait across the surface."]
  Q -->|"Bass are suspended in 8-12 feet of water"| A3["Slow the retrieve and extend the pause duration."]
  Q -->|"Bass are suspended along main lake points"| A4["Retrieve at a steady pace to wake the surface."]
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

- Feathered rear treble drags and helps the bait stop quickly on the pause; keep replacement hooks similar in size. [tacklewarehouse.com](https://www.tacklewarehouse.com/learning-center/gear-guides/jerkbait-patterns-techniques-for-bass-fishing.html)
- Best bites have the front (or front and rear) hooks in the fish; rear-only hookups suggest adjusting presentation. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5547/11-lessons-jerkbaits-early-season-bass)
- The angler selects the jerkbait diving depth to be approximately half the depth of the water column where the fish are located. (0.5 ratio) [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/how-to-fish-a-jerkbait-for-bass-includes-basic-tips-for-beginners)
- Changing split rings and using different hook sizes helps ensure a jerkbait suspends correctly. [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- A stiff 10- to 20-pound fluorocarbon leader prevents the jerkbait from tangling in the braid during the retrieve. (10-20 pounds) [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- Adding additional adhesive weight or lead wire to a suspending jerkbait allows the lure to sink to bass suspending closer to the bottom. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-best-ways-fish-jerkbait)
- The treble hooks on the jerkbait increase your hookup odds when the fish sucks in the bait and then tries to spit it out. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-best-ways-fish-jerkbait)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Feathered treble hooks also create drag in the water and help your jerkbait stop quickly on the pause. (tacklewarehouse.com)
> - The best bites are those when the front or front and rear hooks end up in the bass (1source.basspro.com)
> - So if I'm fishing six foot of water, I'll fish a three foot diving jerkbait. If I'm fishing 10 foot of water, I want one that dive, is around five foot. I want to split the difference where those fish are living (monsterbass.com)
> - In addition to using stick-on strips, McClelland changes split rings and uses different hook sizes to ensure a jerkbait suspends. (onthewater.com)
> - Add a fluorocarbon leader for stealth, and also because a stiff 10- to 20-pound leader prevents the jerkbait from tangling in the braid during the retrieve (onthewater.com)
> - Adding additional adhesive weight or lead wire to a suspending jerkbait allows the lure to sink to bass suspending closer to the bottom. (mysterytacklebox.com)
> - The treble hooks on the jerkbait increase your hookup odds when the fish sucks in the bait and then tries to spit it out. (mysterytacklebox.com)

## Gear and specs

- Rod: medium power, moderate-fast taper. [tacklewarehouse.com](https://www.tacklewarehouse.com/learning-center/gear-guides/jerkbait-patterns-techniques-for-bass-fishing.html)
- Rod length 6-foot-10 to 7-foot-2 medium action preferred by proficient anglers. [develop.bassmaster.com](https://develop.bassmaster.com/column/bernie-schultz/tackle-systems-cold-weather-jerkbaits)
- Reel 6:1-7:1; too fast overpowers the action. [tacklewarehouse.com](https://www.tacklewarehouse.com/learning-center/gear-guides/jerkbait-patterns-techniques-for-bass-fishing.html)
- Fluorocarbon 10-12 lb is the usual line. (10-12 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/learning-center/gear-guides/jerkbait-patterns-techniques-for-bass-fishing.html)
- A 7-foot medium-action rod with a soft tip is recommended to allow slower bait movement and prevent spooking fish. (7 feet) [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5547/11-lessons-jerkbaits-early-season-bass)
- Medium-power baitcasting rods are preferred for larger jerkbaits, while spinning rods are used for finesse situations in clear water. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5547/11-lessons-jerkbaits-early-season-bass)
- The rod should be long enough to allow a downstroke without the tip getting wet, depending on the angler's height and boat deck. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5547/11-lessons-jerkbaits-early-season-bass)
- The recommended rod is a medium power, fast action baitcasting rod between six feet six inches and seven feet long. (6.5-7 feet) [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/how-to-fish-a-jerkbait-for-bass-includes-basic-tips-for-beginners)
- The angler uses 10 to 12 pound test fluorocarbon line, noting that lighter line allows the bait to dive deeper while heavier line keeps it shallower. (10-12 pounds) [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/how-to-fish-a-jerkbait-for-bass-includes-basic-tips-for-beginners)
- Shallow-running jerkbaits are recommended for use in darker water or windy conditions due to their aggressive action and noise. [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- Three, four, and five-inch jerkbaits are typically the best sizes for catching bass. (3-5 inches) [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- Anglers should carry shallow, mid-depth, and deep-diving jerkbaits to target fish at different depths throughout the season. (0-7+ feet) [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- Fifteen to twenty-pound-test braid is common for jerkbait fishing, offering long casts and increased running depth due to its thin diameter. (15-20 pound-test) [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- A baitcaster is often the better reel choice when using heavier fluorocarbon or monofilament line. [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)

> [!evidence]- Source wording (verbatim, verified against the page)
> - A medium-powered, moderate-fast tapered blank is critical for producing the correct action (tacklewarehouse.com)
> - Most anglers proficient in the technique prefer medium-action casting rods in lengths of 6-foot-10 to 7-foot-2 (develop.bassmaster.com)
> - Ideally, a reel with a gear ratio from 6:1 to 7:1 is the sweet spot. (tacklewarehouse.com)
> - In most cases, fluorocarbon in the 10-lb to 12-lb range is the best choice for jerkbaits. (tacklewarehouse.com)
> - I like a 7’ medium-action rod with a softer tip, which allows slower bait movement at the start of each rip (doesn’t seem to spook as many fish). (1source.basspro.com)
> - For larger jerkbaits, I prefer a medium-power baitcasting rod, which is 90% of the time. But for finesse situations in clear, heavily-pressured waters, I will step down in bait size and use a spinning rod. (1source.basspro.com)
> - So, depending on your height and your boat, the key is to look for a rod that is long enough that you can fish the bait with a downstroke without the rod tip getting wet. (1source.basspro.com)
> - most often it's a six foot six to a seven foot bait casting rod medium. I like a fast action rod just to standard tape around the rod because that's going to help me keep these fish pin (monsterbass.com)
> - and then 10 to 12 pound fluorocarbon line. If I want that bait to dive deeper, I'm going to go with lighter line. If I want that big to dive shallower, I'm going to go with heavier line. (monsterbass.com)
> - The Jackall Rerange jerkbait is a shallower-running bait that I’m a big fan of using in darker water or windy conditions because it has a very aggressive action and makes more noise than traditional jerkbaits (onthewater.com)
> - Typically, 3-, 4-, and 5-inch jerkbaits are best for bass. That said, trophy bass will smash pike and muskie jerkbaits, so don’t be afraid to experiment with longer baits. (onthewater.com)
> - To target fish at different depths during the season, carry shallow (0 to 3 feet), mid-depth (4 to 7 feet), and deep-diving (7 feet or more) jerkbaits. (onthewater.com)
> - 15- to 20-pound-test braid is common Excellent for making long casts – a good strategy in clear water Thin-diameter increases a bait’s running depth (onthewater.com)
> - When using heavier fluorocarbon or monofilament line , a baitcaster is often the better reel for the job. (onthewater.com)

## Retrieve and presentation

- Reel the bait down first rather than jerking immediately. [tacklewarehouse.com](https://www.tacklewarehouse.com/learning-center/gear-guides/jerkbait-patterns-techniques-for-bass-fishing.html)
- Twitch the rod tip downward, then let it recoil toward the bait. [tacklewarehouse.com](https://www.tacklewarehouse.com/learning-center/gear-guides/jerkbait-patterns-techniques-for-bass-fishing.html)
- Always impart action with slack; use the rod, not the reel. [tacklewarehouse.com](https://www.tacklewarehouse.com/learning-center/gear-guides/jerkbait-patterns-techniques-for-bass-fishing.html)
- Quick rips at the start get the bait down to depth. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5547/11-lessons-jerkbaits-early-season-bass)
- Introduce slack before and after each jerk stroke. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5547/11-lessons-jerkbaits-early-season-bass)
- Bernie Schultz: usual cadence is two jerks and a pause; pause length depends on temperature and mood. [develop.bassmaster.com](https://develop.bassmaster.com/column/bernie-schultz/tackle-systems-cold-weather-jerkbaits)
- Colder water: pauses as much as 15 seconds or more. (15+ s) [develop.bassmaster.com](https://develop.bassmaster.com/column/bernie-schultz/tackle-systems-cold-weather-jerkbaits)
- Warm days: speed the cadence. [develop.bassmaster.com](https://develop.bassmaster.com/column/bernie-schultz/tackle-systems-cold-weather-jerkbaits)
- In cold water a single stroke followed by a pause got bites (river smallmouth/largemouth context). [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5547/11-lessons-jerkbaits-early-season-bass)
- Colder water: pauses of 10, 20, 30 or even 50 seconds. (10-50 s) [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5547/11-lessons-jerkbaits-early-season-bass)
- Another source: 5-10 s cold, sometimes 15-20 s. (5-10 s) [whiskeyriff.com](https://www.whiskeyriff.com/2026/02/02/this-simple-jerkbait-adjustment-will-trigger-stubborn-cold-water-bass-to-strike/)
- Deadsticking: some let a jerkbait sit up to two minutes at ~41F. (120 s) [outdoorlife.com](https://www.outdoorlife.com/suspended-animation-jerkbaits-are-free-floating-treats-for-pre-spawn-bass.md)
- Vary intensity, number of twitches and pause duration until fish respond. [outdoorlife.com](https://www.outdoorlife.com/suspended-animation-jerkbaits-are-free-floating-treats-for-pre-spawn-bass.md)
- In summer keep pauses quick. [whiskeyriff.com](https://www.whiskeyriff.com/2026/02/02/this-simple-jerkbait-adjustment-will-trigger-stubborn-cold-water-bass-to-strike/)
- Strikes often come on the pause; lean into the load. [whiskeyriff.com](https://www.whiskeyriff.com/2026/02/02/this-simple-jerkbait-adjustment-will-trigger-stubborn-cold-water-bass-to-strike/)
- The sudden bursts of twitches alert fish to the bait's presence and mimic the jerking action of a struggling baitfish. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/the-importance-of-cadence-in-jerkbait-fishing)
- The pause allows the bass time to move closer to the bait, though the strike usually occurs during the next burst of action. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/the-importance-of-cadence-in-jerkbait-fishing)
- Bass often track the lure for several sequences of twitches and pauses, closing in with each repetition before striking. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/the-importance-of-cadence-in-jerkbait-fishing)
- If the standard cadence fails, anglers can try rapid successions of six twitches followed by a short pause. (6 twitches) [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/the-importance-of-cadence-in-jerkbait-fishing)
- An alternative cadence that may work better on certain days is one twitch followed by one pause. (1 twitch) [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/the-importance-of-cadence-in-jerkbait-fishing)
- A consistent cadence helps bass track the bait and predict its next move, which triggers them to strike. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/the-importance-of-cadence-in-jerkbait-fishing)
- Introducing slack line before and after the jerk stroke creates erratic action and allows the bait to glide naturally. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5547/11-lessons-jerkbaits-early-season-bass)
- In very cold water, pauses between jerk strokes can last anywhere from 10 to 50 seconds to trigger strikes. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5547/11-lessons-jerkbaits-early-season-bass)
- Largemouth bass generally prefer jerkbaits fished slowly, whereas smallmouths typically react better to more aggressive strokes. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5547/11-lessons-jerkbaits-early-season-bass)
- The angler typically uses a quick cadence of multiple jerks followed by a slight pause to keep the bait moving and trigger reaction strikes. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/how-to-fish-a-jerkbait-for-bass-includes-basic-tips-for-beginners)
- The standard jerkbait retrieve involves snapping the rod down to 5 or 6 o'clock with slack, returning to 4 o'clock, and reeling in line to account for travel distance. [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- Effective jerkbait cadences include variable patterns such as three jerks followed by a pause, or two jerks followed by a pause, to create erratic action. [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- When fishing suspending jerkbaits for pre-spawn bass in 8 to 12 feet of water, slowing the retrieve and extending the pause is an effective strategy. (8 to 12 feet) [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- Anglers should speed up the overall twitch cadence as water temperatures rise, but still allow the bait to pause in the strike zone. [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- Floating jerkbaits should be retrieved just beneath the surface using a snap-pause-float technique to create ripples and mimic a struggling minnow. [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- Suspending jerkbaits maintain their depth when paused but are not motionless, often rocking, tipping, or rolling to stimulate bass strikes. [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- Sinking jerkbaits can be counted down to probe deep water, portraying a dying baitfish when paused. [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- The no-stretch properties of braid transmit force from rod snaps, allowing for extreme slashing action with minimal fatigue. [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- Strike detection requires watching for a slight tick of the line during the pause, as fish may only grab it lightly. [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- A retrieve consisting of a couple of twitches followed by a long pause draws the most bites from wintertime bass. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-best-ways-fish-jerkbait)
- The harder the wind blows, the harder those guys jerk their jerkbaits. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-best-ways-fish-jerkbait)
- Throw the lure past the nesting bass, slowly reel it back to the bed and let it sit in front of that bass. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-best-ways-fish-jerkbait)
- When postspawn bass are protecting their fry, try slowly pulling a floating jerkbait across the surface next to the hatchlings. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-best-ways-fish-jerkbait)
- Strikes usually occur after the lure dips slightly under the water and rises back to the surface. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-best-ways-fish-jerkbait)
- Retrieve the lure at a steady pace to make it wake the surface and trigger strikes from suspended bass. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-best-ways-fish-jerkbait)

> [!evidence]- Source wording (verbatim, verified against the page)
> - The most common mistake anglers make is to immediately begin jerking the rod tip as soon as the lure hits the water. (tacklewarehouse.com)
> - twitch your rod tip in a downward motion toward the water and let the rod tip recoil back in the direction of the jerkbait. (tacklewarehouse.com)
> - Even a little bit of tension in your line can cause the bait to drift forward and cause fish to shy away, so make sure to maintain that slack between twitches, and always use the rod to move the jerkbait instead of the reel. (tacklewarehouse.com)
> - Quick rips at the beginning of your retrieve will help your bait reach your target depth zone sooner (1source.basspro.com)
> - Introduce slack line between the lure and the rod tip before you start the actual jerk-stroke down and immediately after. (1source.basspro.com)
> - The cadence is usually the same: two jerks with a pause. The length of that pause depends largely on water temperature and the mood of the fish. (develop.bassmaster.com)
> - sometimes as much as 15 seconds or more. (develop.bassmaster.com)
> - On warmer days, when the fish become more active (develop.bassmaster.com)
> - it was a single stroke followed by a pause that got bites. (1source.basspro.com)
> - There may be times when you need to pause 10, 20, 30, or even 50 seconds between jerk-strokes. (1source.basspro.com)
> - In cold water, you are generally going to want to pause it for a longer time, 5-10 seconds (whiskeyriff.com)
> - sometimes up to two minutes--before moving it. (outdoorlife.com)
> - vary the intensity and number of rod movements and the duration of the pauses until you get positive feedback from the bass. (outdoorlife.com)
> - In the summer, I generally keep the pauses really quick. (whiskeyriff.com)
> - The strikes will often occur during the pause, so the hookset is pretty simple (whiskeyriff.com)
> - The sudden bursts of the twitches alert the fish to the presence of the bait, and also mimics the jerking action of a real struggling or dying baitfish. (monsterbass.com)
> - The pause gives the bass enough time to move closer to the bait. But the bite rarely comes while the lure is sitting still. (monsterbass.com)
> - A bass will often track a lure for a few sequences of twitches and pauses, closing in on it with each repetition. (monsterbass.com)
> - Rapid successions of a half dozen twitches followed by a short pause can do the trick sometimes. (monsterbass.com)
> - Or one twitch followed by one pause may work better on a given day. (monsterbass.com)
> - Cadence is key with a jerkbait. It helps bass catchup with a bait as well as predict its next move. And it also triggers them into striking. (monsterbass.com)
> - Introduce slack line between the lure and the rod tip before you start the actual jerk-stroke down and immediately after. The introduction of slack line produces more erratic lure action and allows the bait to glide naturally after the stroke. (1source.basspro.com)
> - There may be times when you need to pause 10, 20, 30, or even 50 seconds between jerk-strokes. It’s painful to fish that way—and I hate it—but sometimes that’s the only way you’re going to get bit in cold water. (1source.basspro.com)
> - My experience is smallmouths typically want the bait fished with more aggressive strokes, while largies prefer jerkbaits fished slow. (1source.basspro.com)
> - Most times I'm going to keep this bait moving. I'm going to jerk maybe a slight pause, jerk, jerk, slight pause, jerk, jerk, jerk. I'm going to try and keep this bait moving in the water (monsterbass.com)
> - Next, snap the rod downward to 5 or 6 o’clock. The key here is to have some slack in the line when the rod is snapped downward. 3. Quickly return the rod back to the 4 o’clock position while reeling in enough line to ac-count for the distance the bait has traveled. (onthewater.com)
> - Repeat steps 1 to 4, but include pauses. For example: jerk-jerk-jerk-pause … jerk-jerk-pause … jerk-jerk-jerk … and so on. (onthewater.com)
> - Jerkbait guru Mike McClelland uses the term “milk it” to describe when he slows a jerkbait retrieve and extends the pause. It’s a strategy he uses when fishing a suspending Spro McStick 110 for pre-spawn bass that aren’t feeding aggressively and are hanging in 8 to 12 feet of water. (onthewater.com)
> - As the water warms, I speed up the cadence as whole, but when I get into strike zone, I still let the bait pause, probably more than the average angler (onthewater.com)
> - Retrieve a floating jerkbait just beneath the surface with a snap-pause-float to create ripples and mimic a struggling minnow. (onthewater.com)
> - Suspending models maintain their depth when paused, but they’re not motionless. A quality jerkbait will rock, tip, or roll on the pause. These micro-moves captivate bass and stimulate hits. (onthewater.com)
> - Sinking jerkbaits can be counted down to probe deep water. When paused, a sink-ing model portrays a dying baitfish, a sight few bass can resist. (onthewater.com)
> - No-stretch properties transmit the most force from rod snaps, allowing for extreme slashing action with minimal fatigue (onthewater.com)
> - A lot of times it’s a slight tick of the line, so if you’re not zoned in on it, you’ll miss that bite.” – Stephen Browning (onthewater.com)
> - A retrieve consisting of a couple of twitches followed by a long pause draws the most bites from wintertime bass. (mysterytacklebox.com)
> - The harder the wind blows, the harder those guys jerk their jerkbaits. (mysterytacklebox.com)
> - Throw the lure past the nesting bass, slowly reel it back to the bed and let it sit in front of that bass. (mysterytacklebox.com)
> - When postspawn bass are protecting their fry, try slowly pulling a floating jerkbait across the surface next to the hatchlings. (mysterytacklebox.com)
> - Strikes usually occur after the lure dips slightly under the water and rises back to the surface. (mysterytacklebox.com)
> - Retrieve the lure at a steady pace to make it wake the surface to trigger vicious strikes from bass suspended along main lake points and bluffs. (mysterytacklebox.com)

## Common mistakes

- Working the bait too hard and fast. [outdoorlife.com](https://www.outdoorlife.com/suspended-animation-jerkbaits-are-free-floating-treats-for-pre-spawn-bass.md)
- Prespawn bass often want it barely moving or motionless. [outdoorlife.com](https://www.outdoorlife.com/suspended-animation-jerkbaits-are-free-floating-treats-for-pre-spawn-bass.md)
- Largemouth tend to prefer slower cadence than smallmouth. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5547/11-lessons-jerkbaits-early-season-bass)
- Using heavier fluorocarbon can cause certain baits to nose-dip during long pauses, so neutrally-buoyant monofilament may be needed to keep them horizontal. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5547/11-lessons-jerkbaits-early-season-bass)
- Reeling in too much line during the retrieve prevents the lure from having the slack needed to dart sideways effectively. [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- If a fish follows the lure but does not strike, the angler likely needs to speed up the retrieve to reduce the time the fish has to inspect the bait. [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Most anglers work jerkbaits way too hard and fast (outdoorlife.com)
> - On most days, pre-spawn bass want it to be barely moving or completely motionless. (outdoorlife.com)
> - My experience is smallmouths typically want the bait fished with more aggressive strokes, while largies prefer jerkbaits fished slow. (1source.basspro.com)
> - The exception to the rule comes when fishing long pauses. There may be times when heavier fluoro can cause certain baits to nose-dip. In those cases, I may switch to neutrally-buoyant monofilament to keep baits horizontal. (1source.basspro.com)
> - Don’t reel too much line, as the lure needs some slack to give it the freedom to dart to the side. (onthewater.com)
> - “I find if I’m getting too many follows, I probably need to speed things up and not give a fish enough time to really look at the bait.” – Jeff Gustafson (onthewater.com)

## Conditions: season, clarity, depth, temperature

- Colder water means slower fishing. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5547/11-lessons-jerkbaits-early-season-bass)
- Catches big bass in low-40s water; fades in the 60s. [outdoorlife.com](https://www.outdoorlife.com/suspended-animation-jerkbaits-are-free-floating-treats-for-pre-spawn-bass.md)
- Effectiveness drops once water reaches the 60s. [outdoorlife.com](https://www.outdoorlife.com/suspended-animation-jerkbaits-are-free-floating-treats-for-pre-spawn-bass.md)
- Best in vodka-clear to slightly stained water. [outdoorlife.com](https://www.outdoorlife.com/suspended-animation-jerkbaits-are-free-floating-treats-for-pre-spawn-bass.md)
- Many models run 4-6 ft on a steady retrieve. (4-6 ft) [outdoorlife.com](https://www.outdoorlife.com/suspended-animation-jerkbaits-are-free-floating-treats-for-pre-spawn-bass.md)
- Shimano-type jerkbaits run 4-12 ft depending on model and line. (4-12 ft) [develop.bassmaster.com](https://develop.bassmaster.com/column/bernie-schultz/tackle-systems-cold-weather-jerkbaits)
- The length of the pause in the cadence should vary based on the water temperature and the mood of the bass. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/the-importance-of-cadence-in-jerkbait-fishing)
- When water temperature is below 52 degrees, an angler should expect to use a pause of at least three seconds. (3 seconds) [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/the-importance-of-cadence-in-jerkbait-fishing)
- If a bass is known to be in the area, it may be beneficial to let the bait sit still for twelve seconds or more. (12 seconds) [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/the-importance-of-cadence-in-jerkbait-fishing)
- While the exact pattern varies daily, the specific cadence that works on a given day often remains effective throughout the fishery. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/the-importance-of-cadence-in-jerkbait-fishing)
- Natural and translucent patterns are preferred in clear water, while bright colors like chartreuse and orange may work better for smallmouths. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5547/11-lessons-jerkbaits-early-season-bass)
- Jerkbaits are effective in early-season cold water as well as warm-water situations. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/5547/11-lessons-jerkbaits-early-season-bass)
- The technique is effective year-round, including summer months, contrary to the misconception that jerkbaits only work in spring and fall. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/how-to-fish-a-jerkbait-for-bass-includes-basic-tips-for-beginners)
- In extremely cold weather, the angler fishes the jerkbait as close to the bottom as possible because that is where the fish typically hang. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/how-to-fish-a-jerkbait-for-bass-includes-basic-tips-for-beginners)
- In cold water, the retrieve should be slowed down and pauses extended, though assertive snaps can still be productive. [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- On cloudy or sunny and windy days, pauses can be shorter, while on calm days with little wind, the lure should be allowed to sit longer. [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- Jerkbaits generally perform best in clear to semi-clear water conditions. [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- Fluorocarbon line is nearly invisible underwater, making it perfect for clear water and line-shy bass. [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- Monofilament line floats, causing the lure to swim shallower, which is a good option in skinny water. [onthewater.com](https://onthewater.com/how-to-fish-a-jerkbait)
- During early or late winter, a slow-rising jerkbait triggers strikes from aggressive bass. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-best-ways-fish-jerkbait)
- Northern anglers catch smallmouth bass in the spring and fall ripping suspending or floating jerkbaits along rocky humps or scattered milfoil on shoals. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-best-ways-fish-jerkbait)
- This tactic is popular on clear reservoirs during the postspawn season. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/5-best-ways-fish-jerkbait)

> [!evidence]- Source wording (verbatim, verified against the page)
> - As a general rule of thumb, the colder the water, the slower you should fish a jerkbait. (1source.basspro.com)
> - Suspending jerkbaits will routinely catch big bass in water in the low 40-degree range. (outdoorlife.com)
> - they lose their effectiveness once the water temperature climbs into the 60s (outdoorlife.com)
> - best suited to water ranging from vodka-clear to slightly stained. (outdoorlife.com)
> - Many models dive just 4 to 6 feet when on a steady retrieve. (outdoorlife.com)
> - designed to run from 4 to 12 feet deep, depending on the model and the pound rating of the line used. (develop.bassmaster.com)
> - followed by a pause, which varies in length depending on the temperature of the water and the mood of the bass. (monsterbass.com)
> - Most of the time though, you can expect to need at least a 3-second pause if the water is less than 52 degrees. (monsterbass.com)
> - And it may be beneficial to let the bait sit still for a dozen seconds or more if you’re confident there's a bass in the area. (monsterbass.com)
> - Though the exact pattern can and will often vary from day to day, the cadence of the day will often work throughout a fishery. (monsterbass.com)
> - In clear water, I like more natural patterns, those translucent finish options in silver or natural forage patterns. But there are times when it seems smallmouths react better to bright baits with chartreuse and oranges. (1source.basspro.com)
> - although we’re focused on early-season cold water right now, keep in mind that jerkbaits are incredibly versatile. Sure, they’re a great spring, fall and winter bait, but can perform in warm-water situations, too! (1source.basspro.com)
> - one of the biggest misconceptions about a jerkbait is that it only works in the spring and in the fall, but I'm going to give you guys some retrieves that you can use and some ways that you can throw this bait to be successful even in the tough months (monsterbass.com)
> - the only time that's going to vary is during the extremely, extremely cold weather months. I want to get that bait as close to the bottom as possible because that's typically where those fish are going to be hanging (monsterbass.com)
> - Generally, it’s best to slow down in cold water. Assertive snaps can be productive, but extend the pause. (onthewater.com)
> - On cloudy or sunny and windy days, you can get away with a pause not being as long. When there’s not a lot of wind, I like to let it sit longer.” (onthewater.com)
> - Generally, jerkbaits perform best in clear to semi-clear water. Bass visibility is always a consideration when Gustafson chooses a lure. (onthewater.com)
> - Nearly invisible underwater; perfect for clear water/line-shy bass (onthewater.com)
> - Floats, causing a lure to swim shallower; a good option in skinny water (onthewater.com)
> - During early or late winter, a slow-rising jerkbait triggers strikes from aggressive bass but the neutral-buoyant lure works better for sluggish bass in colder water. (mysterytacklebox.com)
> - Northern anglers catch smallmouth bass in the spring and fall ripping suspending or floating jerkbaits along rocky humps or scattered milfoil on shoals. (mysterytacklebox.com)
> - Slowly waking a shallow-diver floating jerkbait across the surface is a popular topwater tactic on clear reservoirs during the postspawn. (mysterytacklebox.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The twitch-and-pause cadence relies on a rhythmic interplay between sudden movement and stillness. You snap the rod tip downward to impart action, then allow the line to go slack before reeling in the slack. This sequence creates a erratic, darting motion that mimics a struggling baitfish. The pause is the critical element, as it allows the lure to suspend or sink slightly, presenting a vulnerable profile to nearby predators. In colder water, this stillness invites the bass to move closer, inspecting the bait before committing to a strike. The sudden bursts of twitches alert the fish to the bait's presence, while the pause gives them time to close the distance. This combination triggers a predatory response, as the bass perceives the lure as an easy, injured meal.
>
> The mechanics of the presentation depend on the slack in the line. Without this slack, the bait cannot dart sideways or stop abruptly. The rod tip acts as the engine, driving the lure through the water column. When you let the line go slack, the bait loses its forward momentum and begins to glide or suspend. This natural movement is what attracts the bass. The pause allows the fish to track the lure, often following it for several sequences of twitches and pauses before striking. This tracking behavior indicates that the bass is interested but hesitant, waiting for the right moment to attack. By maintaining a consistent cadence, you help the bass predict the bait's next move, which triggers their instinct to strike.
>
> In clear water, the visual appeal of the lure is paramount. Natural and translucent patterns blend into the background, making it harder for the bass to see the line. The jerkbait's action, however, stands out. The sudden twitches create a flash of movement that catches the fish's eye. The pause then allows the bait to settle, presenting a static image that the bass can evaluate. This combination of movement and stillness is what makes the twitch-and-pause cadence so effective. It appeals to the bass's predatory instincts, triggering a feeding response that results in a hookup. The key is to find the right balance between twitch and pause, adjusting based on the water temperature and the mood of the fish.
>
> ### Building the setup
>
> Rigging a jerkbait for the twitch-and-pause cadence begins with selecting the right hooks. The rear treble hook is essential, as it drags and helps the bait stop quickly on the pause. This quick stop is crucial for triggering strikes, as it presents a vulnerable profile to the bass. The front hook should sit flush against the belly to prevent snagging on the line during twitches. If the front hook is not seated correctly, it can cause the bait to swim erratically, spooking nearby fish. Check that the hooks are sharp and in good condition, as dull hooks can lead to missed opportunities. The size of the hooks should match the bait, ensuring that they are large enough to hook the fish securely but not so large that they interfere with the bait's action.
>
> Weight adjustments are another critical aspect of rigging. Adding adhesive weight or lead wire to a suspending jerkbait allows the lure to sink to bass suspending closer to the bottom. This is particularly useful in cold water, where fish often hold near the bottom. However, be careful not to add too much weight, as this can cause the bait to nose-dip during long pauses. A neutrally-buoyant monofilament may be needed to keep the bait horizontal if heavier fluorocarbon causes it to dive. The goal is to find the right balance between weight and buoyancy, ensuring that the bait suspends at the desired depth. This balance is crucial for presenting the bait in the strike zone, where the bass are most likely to be feeding.
>
> Checking that the bait runs true is the final step in rigging. Cast the bait into clear water and observe its movement. The bait should dive to the desired depth and then suspend or sink slightly, depending on the model. If the bait swims erratically or tilts to one side, adjust the hooks or add weight to correct the issue. The bait should move smoothly and naturally, mimicking the action of a struggling baitfish. This smooth movement is what attracts the bass, as it presents a realistic profile. By taking the time to rig the bait correctly, you ensure that it performs as intended, increasing your chances of a hookup. The rigging process is a balance of precision and patience, requiring attention to detail to achieve the best results.
>
> ### Choosing the gear
>
> The rod is the most important piece of gear for the twitch-and-pause cadence. A medium-power rod with a moderate-fast taper provides the necessary flex to load the bait without breaking the line. The soft tip allows for slower bait movement, preventing spooking fish in clear water. The length of the rod should be between six feet six inches and seven feet, allowing for a downstroke without the tip getting wet. This length provides the leverage needed to impart action with the rod tip, driving the lure through the water column. The rod's action should be fast enough to transmit force from the rod snaps, allowing for extreme slashing action with minimal fatigue. This combination of power and action is crucial for triggering strikes, as it presents a realistic profile to the bass.
>
> The reel choice is less critical than the rod, but it still plays a role in the overall performance. A low-profile reel with a smooth drag system provides controlled runs from large fish. The gear ratio should be between 6:1 and 7:1, as a faster ratio can overpower the action of the bait. The reel should be able to handle the line without tangles, ensuring a smooth retrieve. The drag system should be set to a level that allows the fish to run without breaking the line, but not so loose that the fish can shake the hook. This balance is crucial for hooking and landing fish, as it provides the necessary control to manage the fight.
>
> Line selection is another important aspect of gear choice. Fluorocarbon line is nearly invisible underwater, making it perfect for clear water and line-shy bass. A 10- to 12-pound test fluorocarbon leader is the usual choice, as it provides the necessary strength and sensitivity. The no-stretch properties of braid transmit force from rod snaps, allowing for extreme slashing action with minimal fatigue. A 15- to 20-pound-test braid mainline with a 12-pound fluorocarbon leader offers sensitivity and low visibility in clear water conditions. This combination provides the best of both worlds, with the strength of braid and the invisibility of fluorocarbon. The choice of line affects the depth control and hookups, as it determines how the bait moves in the water. By selecting the right line, you ensure that the bait performs as intended, increasing your chances of a hookup.
>
> ### Working the bait
>
> Start by reeling the bait down to its target depth before imparting any action, ensuring it sits in the strike zone from the very first twitch. The core of the technique relies on slack line; you must introduce this slack before and after each rod stroke to allow the lure to dart sideways and glide naturally. Snap the rod tip downward to the five or six o'clock position, then let it recoil back toward the four o'clock mark. This motion, combined with a stiff ten- to twenty-pound fluorocarbon leader, prevents the jerkbait from tangling in the braid during the retrieve. The leader's stiffness helps the bait stop quickly on the pause, a critical moment for triggering strikes. If you are using a suspending model, ensure the split rings and hook sizes allow it to hold its depth correctly, as rear-only hookups often suggest the presentation needs adjustment. Front or front-and-rear hookups indicate the fish is engaging the bait fully, which is the desired outcome.
>
> The rhythm of your twitches dictates how the fish perceives the lure. A standard cadence involves two jerks followed by a pause, but you should vary the intensity and number of twitches until the fish respond. In colder water, pauses can extend to fifteen seconds or more, while warmer conditions call for a faster, tighter cadence. Strikes usually occur on the pause, so lean into the load when you feel a slight tick of the line. Bass often track the lure for several sequences, closing in with each repetition before committing. If the standard pattern fails, try rapid successions of six twitches followed by a short pause, or switch to a single twitch and one pause. Consistency helps the bass predict the next move, triggering the strike. Watch the line tip for subtle tugs, as fish may only grab the bait lightly before fully committing.
>
> Depth control is achieved by selecting a jerkbait that dives to approximately half the depth of the water column where the fish are located. For example, in twelve feet of water, a lure running six feet is ideal. You can add adhesive weight or lead wire to a suspending jerkbait to sink it closer to the bottom if the fish are holding down. The no-stretch properties of braid transmit force from your rod snaps, allowing for extreme slashing action with minimal fatigue. However, reeling in too much line during the retrieve prevents the lure from having the slack needed to dart effectively. If a fish follows the lure but does not strike, speed up the retrieve to reduce the inspection time. Set the hook firmly but smoothly to avoid tearing the lip, ensuring the treble hooks increase your odds when the fish tries to spit the bait out.
>
> ### Reading conditions
>
> Water temperature is the primary driver for your cadence and pause length. In pre-spawn and winter conditions, where water temperatures range from forty to sixty degrees, bass move slower and require longer pauses. When the water is below fifty-two degrees, expect to use a pause of at least three seconds, extending to ten, twenty, or even fifty seconds in very cold water. Some anglers deadstick the bait for up to two minutes in water around forty-one degrees. As the water warms into the sixties, effectiveness drops, and you should speed up the overall twitch cadence while still allowing the bait to pause in the strike zone. Prespawn bass often want the bait barely moving or motionless, so working it too hard and fast will spook them. Largemouth bass generally prefer jerkbaits fished slowly, whereas smallmouths react better to more aggressive strokes, but in cold water, both species respond to extended pauses.
>
> Clarity plays a significant role in lure selection and line choice. This technique excels in vodka-clear to slightly stained water, where natural and translucent patterns are preferred. Fluorocarbon line is nearly invisible underwater, making it perfect for clear water and line-shy bass. In such conditions, a spinning rod with a soft tip is recommended to allow slower bait movement and prevent spooking fish. If the water is darker or windy, shallow-running jerkbaits are recommended due to their aggressive action and noise. Wind also affects your retrieve; the harder the wind blows, the harder you should jerk the bait to maintain control and visibility. On calm days with little wind, allow the lure to sit longer to let the bass close in. Light conditions also matter; on cloudy or sunny and windy days, pauses can be shorter, while on calm days, the lure should be allowed to sit longer to mimic a struggling baitfish.
>
> Seasonal shifts dictate where you fish. In early spring, bass hold near cover and feed on suspended forage, making this technique highly effective. In extremely cold weather, fish the jerkbait as close to the bottom as possible because that is where the fish typically hang. During the postspawn season, this tactic is popular on clear reservoirs, where you might slowly pull a floating jerkbait across the surface next to hatchlings. The specific cadence that works on a given day often remains effective throughout the fishery, so once you find a rhythm that triggers strikes, maintain it. Adjust the pause length based on the bait's buoyancy to keep it in the strike zone longer, and be ready to switch between shallow, mid-depth, and deep-diving jerkbaits to target fish at different depths throughout the season.
>
> ### Cover and structure
>
> Bluff walls and points are prime targets for this technique, especially in clear water where bass hold near structure. Approach these areas with a casting angle that allows you to present the lure parallel to the drop-off, letting it run at the desired depth. In four to twelve feet of water, a jerkbait running four to six feet on a steady retrieve is ideal for covering the transition zone. When fishing points, cast out to the deepest part of the point and work the bait back along the edge, varying your pause length to match the bass's mood. If the bass are holding tight to the bluff, you may need to let the bait sit still for twelve seconds or more to trigger a strike. The sudden bursts of twitches alert fish to the bait's presence, mimicking the jerking action of a struggling baitfish, which is particularly effective near these vertical structures.
>
> Docks and rocky bottoms offer different challenges and opportunities. Under docks, use a finesse approach with a spinning rod and lighter line to navigate the tight spaces. The soft tip of a seven-foot medium-action rod allows for slower bait movement, preventing spooking fish in these confined areas. For rocky bottoms, especially in northern waters, ripping suspending or floating jerkbaits along rocky humps or scattered milfoil on shoals can be productive. The erratic action created by slack line before and after the jerk stroke is key here, as it allows the bait to wobble and imitate an injured prey item. In cold water, the retrieve should be slowed down and pauses extended, though assertive snaps can still be productive. If you are targeting smallmouths in these areas, bright colors like chartreuse and orange may work better than natural patterns.
>
> Skip open water without structure, as bass are less likely to hold in these areas during pre-spawn and winter. Instead, focus on areas with cover where bass can ambush prey. If a fish follows the lure but does not strike, you likely need to speed up the retrieve to reduce the time the fish has to inspect the bait. This is especially true in clear water, where line-shy bass may be hesitant to commit. Use a stiff fluorocarbon leader to prevent tangling and ensure the bait stops quickly on the pause. If you are using a heavier fluorocarbon line, be aware that it can cause certain baits to nose-dip during long pauses, so neutrally-buoyant monofilament may be needed to keep them horizontal. By focusing on the right structure and adjusting your presentation to match the conditions, you can maximize your hookup odds and catch more bass.
>
> ### Mistakes and fixes
>
> Working the bait too hard and fast is a frequent error that spooks fish, especially in clear water where bass are line-shy. This aggressive approach often results in fish following the lure but refusing to strike, a sign that the presentation is too chaotic for their current mood. To correct this, slow your retrieve and extend the pause, allowing the bait to settle naturally. Prespawn bass often want it barely moving or motionless, so reducing the intensity of your twitches helps mimic a struggling baitfish rather than a frantic one. If a fish follows but does not strike, you likely need to speed up the retrieve to reduce the time the fish has to inspect the bait, but this is a nuanced adjustment that requires careful observation of the fish's reaction to your initial cadence.
>
> Reeling in too much line during the retrieve prevents the lure from having the slack needed to dart sideways effectively. This lack of slack creates a direct pull that eliminates the erratic action essential for triggering strikes. The fix is to introduce slack before and after each jerk stroke, allowing the bait to glide naturally and stop quickly on the pause. Always impart action with slack; use the rod, not the reel, to create the necessary movement. If you find that your bait is not stopping as intended, check your rigging. A feathered rear treble hook drags and helps the bait stop quickly, so ensure your hooks are clean and properly sized. Rear-only hookups suggest adjusting your presentation, as the best bites have the front or front and rear hooks in the fish.
>
> Using heavier fluorocarbon can cause certain baits to nose-dip during long pauses, which disrupts the natural suspension that attracts bass. This issue is particularly noticeable in clear water where the bait's movement is clearly visible. Neutrally-buoyant monofilament may be needed to keep them horizontal, or you can adjust the bait's balance by changing split rings and using different hook sizes. A stiff 10- to 20-pound fluorocarbon leader prevents the jerkbait from tangling in the braid during the retrieve, but it also affects the bait's depth and action. If your bait is diving too deep or shallow, adjust your line weight or bait selection to match the water column where the fish are located. The angler selects the jerkbait diving depth to be approximately half the depth of the water column where the fish are located, ensuring the bait presents in the strike zone.
>
> ### Adjusting when it is not working
>
> When the standard cadence fails, the first adjustment should be the pause duration and intensity of your twitches. In colder water, pauses can last anywhere from 10 to 50 seconds, so if you are fishing in temperatures below 52 degrees, expect to use a pause of at least three seconds. If a bass is known to be in the area, it may be beneficial to let the bait sit still for twelve seconds or more. Vary the intensity, number of twitches, and pause duration until fish respond. If the standard two jerks and a pause are not working, try rapid successions of six twitches followed by a short pause, or an alternative cadence of one twitch followed by one pause. A consistent cadence helps bass track the bait and predict its next move, which triggers them to strike, so finding the right rhythm is critical.
>
> Next, adjust the bait's size and diving depth to match the water conditions. Three, four, and five-inch jerkbaits are typically the best sizes for catching bass, but you should carry shallow, mid-depth, and deep-diving jerkbaits to target fish at different depths throughout the season. In clear water, natural and translucent patterns are preferred, while bright colors like chartreuse and orange may work better for smallmouths. If you are fishing in darker water or windy conditions, shallow-running jerkbaits are recommended due to their aggressive action and noise. Adjusting the bait's size and color can help you present a lure that matches the forage and visibility conditions, increasing your chances of a strike.
>
> Finally, adjust your location and speed based on the fish's behavior. If fish are holding near cover such as bluff-walls, points, docks, or rock, slow your retrieve and extend the pause to allow the bait to interact with the structure. In cold water, the retrieve should be slowed down and pauses extended, though assertive snaps can still be productive. If the fish are suspended in the water column, use a suspending jerkbait that maintains its depth when paused but is not motionless, often rocking, tipping, or rolling to stimulate bass strikes. If the fish are near the bottom, add additional adhesive weight or lead wire to a suspending jerkbait to allow the lure to sink closer to the bottom. By systematically adjusting your cadence, bait selection, and location, you can adapt your presentation to the specific conditions and increase your effectiveness.
>
> ### Adapting it to stained, grassy and tannic waters
>
> Stained water changes the visual dynamics of twitch-and-pause fishing, shifting the emphasis from precise depth control to visibility and reaction. In tea-colored or tannic conditions, bass rely less on long-range sight and more on lateral line detection and sound. This environment often features grassy margins and submerged wood, where clarity is reduced but structure is abundant. You can leverage this by selecting a jerkbait that offers a stronger visual profile, as the murky backdrop allows brighter colors to stand out without spooking fish. The pause remains the critical trigger, but the bait’s movement during the twitch must be pronounced enough to create a disturbance that travels through the stained water column. A slightly larger lure may be necessary to ensure the bass can detect the erratic action from a reasonable distance, compensating for the lack of visual clarity that clear water provides.
>
> The cadence itself adapts to the reduced visibility by focusing on creating a stronger wake and vibration. In clear water, a subtle twitch might suffice, but in stained conditions, a more assertive snap of the rod tip generates a larger ripple and a more distinct side-to-side dart. This aggressive initial movement alerts nearby bass to the bait’s presence, even if they cannot see it clearly. The pause then allows the bait to settle into the strike zone, where the lateral line senses the subtle rocking or tipping motion. This combination of a strong initial alert and a quiet, lingering pause mimics a struggling prey item that has momentarily lost momentum, a pattern that is highly effective in low-visibility environments.
>
> When fishing near grassy edges or wood in stained water, the presentation must account for the potential for snags while maintaining the necessary slack line for erratic action. You should aim to keep the bait in the water column where the bass are holding, often near the top of the grass or just above the wood. The slack line is crucial here, as it allows the bait to stop quickly on the pause and then dart sideways when you twitch again. This movement is more effective in stained water because it creates a larger displacement of water, which is easier for bass to detect than a subtle, slow glide. By adjusting the intensity of your twitches and the length of your pauses, you can create a pattern that resonates with the sensory preferences of bass in these specific conditions, ensuring that the bait remains visible and attractive despite the reduced clarity.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Use a standard clinch knot with a tag end of at least half an inch to prevent slippage under heavy load. *(judge: plausible)*
> - Check that the front hook sits flush against the belly so it does not snag on the line during twitches. *(judge: plausible)*
> **Gear**
> - A 7-foot rod with a moderate tip provides the necessary flex to load the bait without breaking the line. *(judge: supported)*
> - Pair the rod with a low-profile reel featuring a smooth drag system for controlled runs from large fish. *(judge: plausible)*
> - Braid mainline with a 12-pound fluorocarbon leader offers sensitivity and low visibility in clear water conditions. *(judge: plausible)*
> **Retrieve**
> - Count to three after each twitch to allow the bait to suspend naturally and mimic an injured prey item. *(judge: plausible)*
> - Watch the line tip for subtle tugs that indicate a bass is holding the bait before it fully commits to a strike. *(judge: plausible)*
> - Set the hook firmly but smoothly to avoid tearing the lip of the fish during the initial engagement. *(judge: plausible)*
> - Adjust the pause length based on the bait's buoyancy to keep it in the strike zone longer. *(judge: plausible)*
> **Mistakes**
> - Failing to let the bait settle after a twitch causes it to swim erratically and spook nearby fish. *(judge: plausible)*
> - Using a rod that is too stiff prevents the bait from suspending correctly during the critical pause phase. *(judge: supported)*
> - Reeling in too quickly between twitches eliminates the slack needed for the bait to stop and wobble. *(judge: supported)*
> **Conditions**
> - This technique excels in early spring when bass are holding near cover and feeding on suspended forage. *(judge: supported)*
> - Stained water allows larger, more visible jerkbaits to be seen by bass from a greater distance than in clear water. *(judge: plausible)*

## Baits for this technique in my vault

- [[6th-sense-jerkbait|6th Sense Jerkbait (unidentified; Provoke 106 family candidate)]] x2 (Jerkbaits)
- [[lucky-craft-pointer|Lucky Craft Pointer (SP / Deep Diver)]] x17 (Jerkbaits)
- [[megabass-vision-110|Megabass Ito Vision 110]] x3 (Jerkbaits)
- [[megabass-vision-110-fx-tour-premium|Megabass Ito Vision 110 FX Tour Premium]] x1 (Jerkbaits)

## Waters with matching cited cover

- [[loc-lake-george|Lake George]] (cited cover: docks, rock)
- [[loc-lower-st-johns-river|Lower St. Johns River (Jacksonville to Palatka)]] (cited cover: docks, rock)
- [[loc-doctors-lake|Doctors Lake]] (cited cover: docks)
- [[loc-lake-broward|Lake Broward]] (cited cover: docks)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: docks)
- [[loc-lake-grandin|Lake Grandin]] (cited cover: docks)
- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: docks)
- [[loc-lake-stella|Lake Stella]] (cited cover: docks)

## Field protocols (AI-generated)

- [[proto-vision-110|Megabass Vision 110 protocols]]
- [[proto-sp-pointer|Lucky Craft Pointer SP protocols]]
- [[proto-twitch-twitch-pause|Twitch Twitch Pause protocols]]
- [[proto-long-pause-cold|Long Pause in Cold Water protocols]]
- [[proto-aggressive-warm-cadence|Aggressive Warm Water Cadence protocols]]
- [[proto-jerking-over-grass|Jerking over Submerged Grass protocols]]
- [[proto-reaction-strikes|Reaction Strike Triggers protocols]]

## Related techniques

- [[tech-weightless-fluke|Weightless Fluke / Super Fluke]]
- [[tech-suspending-jerkbait|Suspending Jerkbait]]
- [[tech-floating-minnow-twitch|Floating Minnow Twitching]]
- [[tech-stickbait-slow-sink|Slow-Sink Stickbait]]
- [[tech-mid-depth-crankbait|Mid-Depth Crankbait]]
- [[tech-walking-dog|Walking the Dog]]

> [!attention]- Not found / dropped
> - Florida-specific cadence guidance
> - post-spawn cadence specifics

> [!methodology-and-sources]- Sources
> - Jerkbait Gear Guide (Tackle Warehouse): https://www.tacklewarehouse.com/learning-center/gear-guides/jerkbait-patterns-techniques-for-bass-fishing.html (quality: high)
> - 11 Lessons on Jerkbaits for Early Season Bass (Bass Pro Shops 1Source, Steve Pennaz): https://1source.basspro.com/news-tips/bass/5547/11-lessons-jerkbaits-early-season-bass (quality: medium)
> - Tackle systems: Cold weather jerkbaits (Bassmaster, Bernie Schultz): https://develop.bassmaster.com/column/bernie-schultz/tackle-systems-cold-weather-jerkbaits (quality: high)
> - Suspended animation: jerkbaits for pre-spawn bass (Outdoor Life): https://www.outdoorlife.com/suspended-animation-jerkbaits-are-free-floating-treats-for-pre-spawn-bass.md (quality: medium)
> - Cold-water jerkbait adjustment (Whiskey Riff, blog): https://www.whiskeyriff.com/2026/02/02/this-simple-jerkbait-adjustment-will-trigger-stubborn-cold-water-bass-to-strike/ (quality: low)
> - monsterbass.com: https://monsterbass.com/blogs/fishing-tips/the-importance-of-cadence-in-jerkbait-fishing (quality: medium)
> - monsterbass.com: https://monsterbass.com/blogs/fishing-tips/how-to-fish-a-jerkbait-for-bass-includes-basic-tips-for-beginners (quality: medium)
> - onthewater.com: https://onthewater.com/how-to-fish-a-jerkbait (quality: medium)
> - mysterytacklebox.com: https://mysterytacklebox.com/blogs/fish-tales/5-best-ways-fish-jerkbait (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-weightless-fluke|Weightless Fluke / Super Fluke]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-suspending-jerkbait|Suspending Jerkbait]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-hard-baits|Hard Baits]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

