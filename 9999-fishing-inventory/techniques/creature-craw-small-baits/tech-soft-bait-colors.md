---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/creature-craw-small-baits
- fishing/bass
- fishing/soft-plastic
aliases:
- Soft Plastic Color Selection
- soft plastic colors
- plastic color selection
- green pumpkin
- watermelon
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-creature-craw-small-baits]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-texas-rig]]'
- '[[tech-creature-baits]]'
- '[[tech-craw-baits]]'
technique_slug: soft-bait-colors
family: creature-craw-small-baits
flagship: false
seasons: []
clarities:
- clear
- stained
- tannic
- muddy
depth_min_ft: null
depth_max_ft: null
cover: []
forage:
- crawfish
- bluegill
- shad
target_species:
- largemouth bass
bait_classes:
- plastic-worm
- creature-bait
- craw-bait
model_categories:
- soft-plastic
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 33
ai_claim_count: 10
source_count: 8
filter_season: winter
filter_clarity: clear
---
# Soft Plastic Color Selection

> [!abstract] Overview
> Soft plastic color is usually chosen by water clarity and forage: natural, translucent shades (watermelon, green pumpkin) for clear to lightly stained water, and dark shades (junebug, black/blue) for muddy, stained or tannic water. Green pumpkin and black are described as the most flexible; bright colors like chartreuse or white are change-ups. Several writers advise keeping color simple.
> Part of [[moc-technique-creature-craw-small-baits|the Creature, Craw and Small Baits family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Soft Plastic Color Selection]
[**Family**:: Creature, Craw and Small Baits]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 33]

> [!key-claim] At a glance (from cited sources)
> - water: clear, stained, tannic, muddy
> - forage: crawfish, bluegill, shad

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ○ pre-spawn ○ spawn ○ post-spawn ○ summer ○    │
│               fall ○ winter                                  │
│ Water         ● tannic ● stained ● muddy ● clear             │
│ Cover         -                                              │
│ Forage        crawfish, bluegill, shad                       │
└──────────────────────────────────────────────────────────────┘
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Water is super clear"| A0["Use watermelon, translucent, or natural colors like green pumpkin."]
  Q -->|"Visibility is a foot or less"| A1["Use spinnerbaits with chartreuse or yellow skirts."]
  Q -->|"Water is muddy or overly stained"| A2["Use dark colors like black, brown, or junebug for contrast."]
  Q -->|"Water is slightly stained"| A3["Use bright hues like red, orange, or chartreuse."]
  Q -->|"Bass are not biting"| A4["Present a completely new or unnatural color to trigger bites."]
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

## Gear and specs

- Watermelon (with flakes) and green pumpkin are the two most common soft-plastic colors; they imitate bluegill, crawfish and small bass. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/choosing-the-right-soft-plastic-color)
- Watermelon and green pumpkin are natural colors that work in clear to slightly stained water. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/choosing-the-right-soft-plastic-color)
- One writer starts with black-and-blue or green pumpkin 90% of the time and keeps color simple. [themeateater.com](https://www.themeateater.com/fish/freshwater/5-great-soft-plastic-colors-youve-never-heard-of)
- Silver flake suits shad imitation and red flake suits crawfish-keyed bass. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/choosing-the-right-soft-plastic-color)
- Chartreuse or pink can work as unnatural colors that stand out in all clarities and give bass a different look. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/choosing-the-right-soft-plastic-color)
- Outdoor Life lists Junebug, Watermelon Seed and Chartreuse Pearl as must-have colors for the Zoom Super Fluke. [outdoorlife.com](https://www.outdoorlife.com/gear/best-soft-plastic-baits-for-bass/)
- Using two-toned plastics with contrasting colors provides fish with a second option for visibility. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/6410/3-keys-fishing-soft-plastics-stained-water)

> [!evidence]- Source wording (verbatim, verified against the page)
> - The two most common soft-plastic colors used to catch bass across the country are Watermelon (and those including various flake colors) and Green Pumpkin. (monsterbass.com)
> - They are natural colors and work well in clear water as well as slightly stained water. (monsterbass.com)
> - So, 90% of the time, I’m starting my plastics fishing with some form of black-and-blue or green pumpkin. (themeateater.com)
> - When imitating shad, silver flake is a good choice as bass are conditioned to seeing glittering and shining from the small baitfish. For bass keyed on crawfish, a red flake may be your best bet. (monsterbass.com)
> - There are times when unnatural colors like chartreuse or pink are an excellent choice for plastics, and it often comes to water clarity as they stand out in all situations. (monsterbass.com)
> - Junebug, Watermelon Seed, Chartreuse Pearl (outdoorlife.com)
> - Another useful tip is to toss two-toned plastics. Contrasting colors will give the fish a second option in terms of visibility (1source.basspro.com)

## Common mistakes

- Dark colors can still work in clear water and low light, so do not rule them out because water is clear. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/choosing-the-right-soft-plastic-color)
- Do not over-think color; the writer would rather spend effort on fish location and presentation than small color differences. [themeateater.com](https://www.themeateater.com/fish/freshwater/5-great-soft-plastic-colors-youve-never-heard-of)
- Anglers should avoid sticking to only one color and instead experiment with a variety to find what works locally. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/7834/how-choose-lure-colors-through-eyes-bass)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Just because your water is muddy or tannic, don’t rule out these shades as they are known to work in clear water as well. (monsterbass.com)
> - I’d rather use my limited faculties to figure out fish location or presentation than to worry right off the bat about whether a slightly different shade of critter will make a meaningful difference. (themeateater.com)
> - The key to becoming a successful bass angler is to experiment with a variety of colors until you find what works best on your local waters. (1source.basspro.com)

## Conditions: season, clarity, depth, temperature

- In ultra-clear water translucent, realistic patterns matter more and should match forage. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/choosing-the-right-soft-plastic-color)
- When water is super clear, watermelon enters the mix. [themeateater.com](https://www.themeateater.com/fish/freshwater/5-great-soft-plastic-colors-youve-never-heard-of)
- Light, subtle, and natural colors are preferred for clear water conditions where bass can see the bait clearly. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7368/simple-guide-choosing-lure-colors-bass)
- In water with visibility of a foot or less, pros often use chartreuse or yellow skirts on spinnerbaits. (1 foot) [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7368/simple-guide-choosing-lure-colors-bass)
- White or white/blue spinnerbaits are favored choices for fishing in clear water. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7368/simple-guide-choosing-lure-colors-bass)
- Specific soft plastic color examples for dingy water include grape, black, or blue baits with chartreuse, red, or orange tails. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7368/simple-guide-choosing-lure-colors-bass)
- Lighter, more translucent lure colors work best for soft plastics in clear water. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7368/simple-guide-choosing-lure-colors-bass)
- Favored soft plastic colors for clear water include pumpkinseed, motor oil, strawberry, and smoke. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7368/simple-guide-choosing-lure-colors-bass)
- Metalflake molded into translucent soft plastic worms provides extra flash and attraction in high-visibility situations. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7368/simple-guide-choosing-lure-colors-bass)
- Crawfish-pattern lures are effective in the pre-spawn season on Southern lakes unless the water is muddy. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7368/simple-guide-choosing-lure-colors-bass)
- Professional anglers select specific lure colors based on the current water clarity and forage situation to ensure effectiveness. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/7368/simple-guide-choosing-lure-colors-bass)
- Natural, light-colored lures are recommended for use in clear water during sunny days. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/7834/how-choose-lure-colors-through-eyes-bass)
- Lures mimicking local baitfish like gizzard shad or threadfin shad are indispensable for matching the hatch. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/7834/how-choose-lure-colors-through-eyes-bass)
- Presenting a completely new or unnatural color can sometimes trigger bites from bass that are not feeding. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/7834/how-choose-lure-colors-through-eyes-bass)
- Silver and baitfish patterns are recommended as go-to lure colors for bass fishing. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/7834/how-choose-lure-colors-through-eyes-bass)
- Unusual lure colors that do not appear in nature can still be effective because they appear on a bass's menu. [1source.basspro.com](https://1source.basspro.com/news-tips/bass/7834/how-choose-lure-colors-through-eyes-bass)
- Bright hues like red, orange, and chartreuse are recommended for slightly stained lakes or rivers. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/6410/3-keys-fishing-soft-plastics-stained-water)
- Dark colors such as black or brown are suggested for muddy or overly stained water conditions. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/6410/3-keys-fishing-soft-plastics-stained-water)
- Dark colors such as black, blue, and junebug provide ideal contrast and visibility in stained or muddy water. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/3-rules-for-lure-color-selection)
- Natural colors like green pumpkin, watermelon, and brown are preferred in clear water because dark colors look unnatural there. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/3-rules-for-lure-color-selection)

> [!evidence]- Source wording (verbatim, verified against the page)
> - If your local waters are clear, try translucent colors and those with realistic patterns, as they do matter in these conditions. (monsterbass.com)
> - When it’s super clear, Watermelon works its way into the mix. (themeateater.com)
> - On the other hand, when water is clear and the fish can get an unobstructed look at the bait, it's best to go with softer, more natural colors. (1source.basspro.com)
> - For instance, when water clarity is poor (visibility a foot or less), many pros use spinnerbaits with chartreuse or yellow skirts (1source.basspro.com)
> - Conversely, in clear water, white or white/blue spinnerbaits are favorites, as are crankbaits in chrome, bone and various natural finishes (1source.basspro.com)
> - Examples are grape, black or blue baits with chartreuse, red or orange tails. (1source.basspro.com)
> - But in clear water, lighter, more translucent lure colors seem to work best. (1source.basspro.com)
> - Favored colors here include pumpkinseed, motor oil, strawberry and smoke. (1source.basspro.com)
> - Also, bits of metalflake molded into these see-through worms provide extra flash and attraction to bass in high-vis situations. (1source.basspro.com)
> - For instance, crawfish are a main menu item on many Southern lakes in the pre-spawn, and unless the water is muddy, a crawfish-pattern crankbait (1source.basspro.com)
> - They know each color works in a particular water clarity/forage situation, and when they encounter it, they can tie on the matching lure with assurance. (1source.basspro.com)
> - Rule 1: Use natural, light-colored lures for clear water/sunny days. (1source.basspro.com)
> - Whether it's gizzard shad, threadfin shad, golden shiner, or fathead minnows, bass want to eat them, and you can lure them in with chrome, silver, or shad-colored lures (1source.basspro.com)
> - Experienced bass anglers know that presenting a completely new color to bass that aren't biting can somehow turn them back on, though it's far from settled science as to why. (1source.basspro.com)
> - Silver and baitfish patterns are go-to colors. For example, here are links to a few go-to lure color examples that fit this rule: (1source.basspro.com)
> - They might not appear in nature, they do appear on a bass's menu! For example, here are links to a few popular unusual fishing lure colors: (1source.basspro.com)
> - When fishing slightly stained lakes or rivers, bright hues — such as red, orange and chartreuse — will work to your advantage. (1source.basspro.com)
> - For muddy or overly stained water, relying on dark colors such as black or brown will bring the best results. (1source.basspro.com)
> - In stained or muddy water, it’s all about contrast. Dark colors like black and blue, black neon, and junebug are all very visible in murky water and provide the ideal contrast necessary to generate strikes. (mysterytacklebox.com)
> - To maximize your bites in clear water, instead opt for something natural, like green pumpkin, watermelon, or brown. These shades won’t look out-of-place like a darker color, and the bass will be much more likely to snap them up. (mysterytacklebox.com)

## Florida notes

- For tannic water in places like Florida, dark colors such as black/blue flake, Junebug and solid black stand out so bass can find the bait. [monsterbass.com](https://monsterbass.com/blogs/fishing-tips/choosing-the-right-soft-plastic-color)
- In tidal or tannic water the writer adds Junebug. [themeateater.com](https://www.themeateater.com/fish/freshwater/5-great-soft-plastic-colors-youve-never-heard-of)
- FWC contributor: June bug and other dark plastics are usually the ticket in heavy cover in Florida. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - When fishing muddy water or tannic colored water in places like Florida, a dark color is often the way to go as they stand out and allow the bass to locate your bait. (monsterbass.com)
> - In tidal or tannic water I may add in Junebug. (themeateater.com)
> - June bug and other dark colored soft plastics are usually the ticket in heavy cover in Florida. (myfwc.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> Bass perceive soft plastics primarily through contrast and silhouette rather than intricate detail, especially as water clarity shifts. In clear conditions, translucent hues like watermelon or green pumpkin mimic the natural translucency of bluegill and small shad, allowing the bait to blend into the background while still presenting a recognizable profile. This subtle presentation relies on the fish’s ability to see fine details, so the bait must appear as a natural part of the environment to avoid suspicion. The visual trigger here is familiarity; the bass recognizes the shape and movement of common forage, prompting a predatory response based on instinct rather than curiosity.
>
> As the water becomes stained or tannic, the visual spectrum narrows, and dark colors like junebug or black/blue take over. These shades provide the necessary contrast against the murky backdrop, ensuring the bait remains visible even when visibility drops to a foot or less. In these conditions, the bait does not need to look perfectly realistic; it needs to stand out. The bass may not see the specific details of a crawfish or shad, but they detect the mass and movement of the dark plastic. This shift from mimicry to visibility is the core mechanic of color selection. The bait acts as a beacon, drawing the fish into striking range where their lateral line can detect the vibration and movement.
>
> Unnatural colors like chartreuse or white serve a different purpose, often triggering reaction strikes from fish that are not actively feeding on natural forage. These bright hues break the pattern of what the bass expects to see, creating a moment of confusion or aggression that leads to a strike. This is why keeping color simple yet varied is essential. You are not just matching the hatch; you are manipulating the bass’s visual perception to force a reaction. The mechanics rely on understanding how the bass’s eyes adapt to light and clarity, allowing you to present a bait that either blends in or stands out depending on the environmental context. The result is a strike driven by either predatory instinct or reactive aggression, both of which are triggered by the visual and physical presentation of the plastic.
>
> ### Choosing the gear
>
> Select a rod with a soft tip to absorb the shock of a bass strike while allowing the soft plastic to move naturally. This flexibility is vital when using translucent colors like watermelon seed or green pumpkin in clear water, where the bait must appear lifelike to fool wary fish. A stiffer rod might provide more power for lifting fish from cover, but it can also transmit vibrations that spook bass in high-visibility situations. The reel should have a smooth drag system to maintain constant line tension during the fight, preventing the hook from tearing out of the bass's jaw. A free-spooling drag is less ideal for this technique, as you need consistent pressure to keep the hook set firm and deep. The line pound-test should be light enough to cast small, subtle plastics but strong enough to handle the weight of the fish. A lighter line creates a thinner profile, which is advantageous when matching the hatch with natural forage like shad or crawfish.
>
> The choice of weight directly affects depth control and the feel of the retrieve. A lighter weight allows the bait to sink slowly, giving bass more time to inspect the color and pattern. This is particularly important in clear water, where light, subtle, and natural colors are preferred. If the weight is too heavy, the bait drops too quickly, reducing the window for reaction strikes. In stained or muddy water, a slightly heavier weight can help penetrate the surface film and reach the depth where bass hold. However, the weight must not overpower the plastic's movement, as the goal is to mimic a natural prey item, not a dead weight. The balance between weight and plastic size determines how the bait runs true, which is essential for presenting the right color contrast to the fish.
>
> Hookups are influenced by the sensitivity of your rod and the sensitivity of your line. A sensitive rod tip allows you to feel the heavy thump of a true strike, distinguishing it from a snag. This feedback is crucial when using bright colors like chartreuse or pink, which can trigger bites from non-feeding bass. The line should be sensitive enough to transmit these subtle signals, yet strong enough to withstand the pull of a large bass. A mismatched setup, such as a heavy rod with a light line, can result in poor hook penetration and lost fish. By aligning your gear with the water clarity and forage, you create a cohesive system that maximizes your chances of success. Remember that the gear is a tool to enhance the presentation of your chosen color, whether it is a natural green pumpkin in clear water or a dark Junebug in tannic conditions.
>
> ### Mistakes and fixes
>
> The most persistent error is overthinking the color selection process. Many anglers spend excessive time debating subtle shade differences while neglecting the fundamental variables of fish location and presentation. This mental clutter often leads to hesitation on the water, where a quick decision is required. The fix is to simplify your approach. Start with a reliable natural color like green pumpkin or watermelon, which imitate common forage such as bluegill and crawfish. By reducing the variables, you can focus your energy on finding the fish and presenting the bait effectively, rather than second-guessing the hue on your line.
>
> Another common mistake is refusing to use dark colors in clear water. Anglers often believe that only translucent, natural shades will work when visibility is high. This assumption ignores the fact that dark colors like black or blue can still be effective in clear water, particularly during low-light conditions such as dawn or dusk. If you are only catching fish when the sun is high, you may be missing opportunities in the early or late hours. The correction is to keep a dark option in your box and be willing to switch to it when the light changes, ensuring you do not rule out a viable pattern simply because the water looks clear.
>
> Sticking to a single color without experimentation is a third frequent error. This rigidity prevents you from discovering what works best in your specific local environment. Bass respond to different stimuli depending on the conditions, and a color that performs well in one situation may fail in another. To correct this, you should actively experiment with a variety of shades. Try a change-up color like chartreuse or pink, which stand out in all clarities and offer a different visual profile. This willingness to deviate from the standard natural palette helps you identify the specific color that triggers strikes in your current conditions, ensuring you are not limited by a single, unchanging strategy.
>
> ### Adjusting when it is not working
>
> When your soft plastic stops producing, the first adjustment to consider is the presentation speed and depth. Instead of immediately changing the color, try altering how you move the bait. Letting the bait sink to the bottom before retrieving slowly allows it to mimic a natural prey item moving along the lakebed. This slower pace often triggers reaction strikes from bass that are following the bait. If the fish are not striking, try pausing the retrieve for a few seconds every few turns. This subtle change in movement can be the key to getting a bite, as it mimics the hesitation of a wounded prey item. By adjusting the speed and depth first, you ensure that the bait is in the right place at the right time before you worry about its appearance.
>
> If changing the speed does not yield results, the next step is to adjust the size of the bait. A larger or smaller profile can sometimes be the difference between a fish ignoring the bait and striking it. A larger bait may present a more noticeable silhouette, while a smaller one might be more appealing to fish that are being selective. This adjustment is often more effective than changing the color, as the size of the bait directly impacts how it moves in the water and how it is perceived by the bass. By tweaking the size, you can better match the forage that the fish are currently feeding on, increasing your chances of success.
>
> Only after you have optimized the speed and size should you consider changing the color. If the bait is moving naturally and is the right size, but still not getting bites, then a change in color might be necessary. Try switching from a natural color to a dark shade, or vice versa, depending on the water clarity. This final adjustment ensures that you have exhausted the other variables before making a change that may not be the root cause of the issue. By following this sequence, you can systematically troubleshoot your presentation and increase your effectiveness on the water.
>
> ### Adapting it to stained, grassy and tannic waters
>
> In stained, grassy, and tannic waters, the primary challenge is visibility. The tea-colored water and heavy cover reduce the distance a bass can see, making it difficult for them to locate a natural, translucent bait. This is where dark colors like black, blue, and junebug become essential. These shades provide the ideal contrast and visibility needed for bass to find the bait in the murky conditions. The dark silhouette stands out against the lighter, stained background, allowing the fish to identify the prey item even when the water is heavily stained or tannic. By using these dark colors, you ensure that your bait is visible to the bass, increasing your chances of getting a strike.
>
> Grass edges and wood piles add another layer of complexity to these environments. The heavy cover can make it difficult for the bait to move naturally, and the grass can obscure the bait from the fish's view. To counter this, you can use a two-toned plastic with a contrasting color. This provides the fish with a second option for visibility, ensuring that at least one part of the bait is visible even if the other is obscured by the grass or wood. This strategy is particularly effective in heavy cover, where the bait may be partially hidden, and the contrasting color helps to draw the fish's attention.
>
> Additionally, the presence of grass and wood can affect the movement of the bait. In these environments, a slow-moving plastic on the deck is often more effective than a fast retrieve. The grass and wood can impede the bait's movement, making a slow, deliberate presentation more natural and appealing to the bass. By combining dark colors with a slow retrieve and a two-toned bait, you can effectively adapt your technique to the unique challenges of stained, grassy, and tannic waters, increasing your chances of success in these difficult conditions.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Using a Texas rig with a bead between the hook and weight prevents the line from cutting through the plastic during a strike. *(judge: plausible)*
> - Splitting the tail of a creature bait creates extra movement that mimics a wounded prey item in the water column. *(judge: plausible)*
> **Retrieve**
> - Letting the bait sink to the bottom before retrieving slowly allows it to mimic a natural prey item moving along the lakebed. *(judge: plausible)*
> - Pausing the retrieve for a few seconds every few turns triggers reaction strikes from bass that are following the bait. *(judge: plausible)*
> - Feeling for a heavy thump rather than a light tap helps distinguish a true bass strike from a snag on wood or weeds. *(judge: plausible)*
> - Maintaining constant line tension during the fight prevents the hook from pulling out of the bass's thick jaw. *(judge: plausible)*
> **Mistakes**
> - Casting too fast into heavy cover often results in the bait getting hung up before it reaches the fish. *(judge: plausible)*
> - Failing to set the hook firmly and quickly often leads to losing the fish because the hook does not penetrate deeply. *(judge: plausible)*
> **Conditions**
> - Dark colors like black and blue typically outperform natural shades during low-light conditions such as dawn or dusk. *(judge: supported)*
> - During cold water temperatures, bass often hold near the bottom, making slow-moving plastics on the deck more effective than fast retrieves. *(judge: plausible)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Field protocols (AI-generated)

- [[proto-jig-skirt-colors|Jig Skirt Colors protocols]]
- [[proto-soft-plastic-colors|Soft Plastic Color Selection protocols]]

## Related techniques

- [[tech-texas-rig|Texas Rig]]
- [[tech-creature-baits|Creature Baits]]
- [[tech-craw-baits|Craw / Crawdad Baits]]
- [[tech-jig-trailers|Jig Trailer Pairing]]
- [[tech-flipping|Flipping]]
- [[tech-beaver-style-baits|Beaver-Style Baits]]

> [!attention]- Not found / dropped
> - White as a stained-water color (only a forum lead; no fetchable authoritative source)
> - Seasonal color rotation
> - Sunny vs overcast guidance
> - 7 claims dropped: quote not verified verbatim or page not fetchable

> [!methodology-and-sources]- Sources
> - Outdoor Life: Best Soft Plastic Baits for Bass: https://www.outdoorlife.com/gear/best-soft-plastic-baits-for-bass/ (quality: medium)
> - FWC: Bass pro tips: https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/ (quality: high)
> - MONSTERBASS: Choosing the Right Soft Plastic Color: https://monsterbass.com/blogs/fishing-tips/choosing-the-right-soft-plastic-color (quality: low)
> - MeatEater: 5 Great Soft Plastic Colors: https://www.themeateater.com/fish/freshwater/5-great-soft-plastic-colors-youve-never-heard-of (quality: medium)
> - 1source.basspro.com: https://1source.basspro.com/news-tips/fishing-tackle/7368/simple-guide-choosing-lure-colors-bass (quality: medium)
> - 1source.basspro.com: https://1source.basspro.com/news-tips/bass/7834/how-choose-lure-colors-through-eyes-bass (quality: medium)
> - 1source.basspro.com: https://1source.basspro.com/news-tips/fishing-tackle/6410/3-keys-fishing-soft-plastics-stained-water (quality: medium)
> - mysterytacklebox.com: https://mysterytacklebox.com/blogs/fish-tales/3-rules-for-lure-color-selection (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-texas-rig|Texas Rig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-creature-baits|Creature Baits]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-creature-craw-small-baits|Creature, Craw and Small Baits]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

