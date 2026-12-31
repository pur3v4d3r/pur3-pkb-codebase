---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/worm-rigs
- fishing/bass
- fishing/soft-plastic
aliases:
- Split Shot / Mid-Strolling
- Split shot rig
- Mojo rig
- split-shotting
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-worm-rigs]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-carolina-rig]]'
- '[[tech-wacky-rig]]'
- '[[tech-neko-rig]]'
technique_slug: split-shot-rig
family: worm-rigs
flagship: false
seasons:
- pre-spawn
- summer
- fall
- winter
clarities:
- clear
- stained
depth_min_ft: null
depth_max_ft: null
cover:
- points
- ledges
- grass-edges
- shallow-grass
- wood
- stumps
- rock
forage: []
target_species:
- largemouth bass
bait_classes:
- finesse-worm
model_categories:
- soft-plastic
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 18
ai_claim_count: 14
source_count: 4
filter_season: pre-spawn
filter_clarity: clear
---
# Split Shot / Mid-Strolling

> [!abstract] Overview
> The split-shot rig is a hook and soft plastic with one or more small split shot pinched on the line above the bait. Fished on spinning gear with light line, it keeps a lightly weighted bait near the bottom and is dragged slowly, working around grass, points, ledges and wood, especially for pressured or sluggish bass.
> Part of [[moc-technique-worm-rigs|the Worm Rigs family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Split Shot / Mid-Strolling]
[**Family**:: Worm Rigs]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 18]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-summer|summer]], [[moc-season-fall|fall]], [[moc-season-winter|winter]]
> - water: clear, stained
> - cover: points, ledges, grass-edges, shallow-grass, wood, stumps, rock

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ○ spawn ○ post-spawn ● summer ●    │
│               fall ● winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ Cover         points, ledges, grass-edges, shallow-grass,    │
│               wood, stumps, rock                             │
│ Forage        -                                              │
└──────────────────────────────────────────────────────────────┘
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Bass are sluggish and tight-lipped"| A0["Fish the split-shot rig as it shines in these conditions"]
  Q -->|"Bass ignore popular rigs in pressured areas"| A1["Switch to a split-shot rig to get reactions"]
  Q -->|"Fishing near brush piles or heavy wood"| A2["Expect shot and line tangles; be cautious"]
  Q -->|"Bass moving shallow in early spring"| A3["Fish primary and secondary points"]
  Q -->|"Water is 7 feet deep or less"| A4["Use split-shot rig as it is best in this depth"]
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

- A simple three-part finesse rig also called the Mojo rig. [allfishinggear.com](https://allfishinggear.com/split-shot-rig)
- Shot goes about 18-24 in above the hook. (18-24 in) [allfishinggear.com](https://allfishinggear.com/split-shot-rig)
- Hook choices vary; offset or drop-shot hooks in 2/0-3/0. (2/0-3/0 hook size) [allfishinggear.com](https://allfishinggear.com/split-shot-rig)
- The shot removes the need for a swivel and leader. [wildlifedepartment.com](https://wildlifedepartment.com/ooj/split-difference)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Some anglers might know this one as the Mojo rig, but it works the same in either case (allfishinggear.com)
> - After tying the hook on, you then place your split-shot sinker on the line anywhere from about 18 to 24 inches above your hook. (allfishinggear.com)
> - Most anglers will use a split-shot or drop shot hook, but others usually opt for an offset shank hook or any other style they want to use in 2/0 or 3/0 size. (allfishinggear.com)
> - Using split shot also eliminates the need for a swivel and leader line (wildlifedepartment.com)

## Gear and specs

- 6-10 lb mono or fluorocarbon. (6-10 lb test) [allfishinggear.com](https://allfishinggear.com/split-shot-rig)
- 6-7 ft medium fast spinning rod for sensitivity. (6-7 ft) [allfishinggear.com](https://allfishinggear.com/split-shot-rig)
- Any basic rod and reel with 10 lb line or less works. (10 lb test) [wildlifedepartment.com](https://wildlifedepartment.com/ooj/split-difference)

> [!evidence]- Source wording (verbatim, verified against the page)
> - I like to rig my split-shots with anywhere from 6 to 10 pound test monofilament or fluorocarbon fishing line. (allfishinggear.com)
> - The split-shot rig is usually best with a 6 to 7-foot medium, fast-action spinning rod. (allfishinggear.com)
> - Any basic rod and reel combo, 10-lb test line and under, is perfectly suited for using a split shot-rig. (wildlifedepartment.com)

## Retrieve and presentation

- Vary drag speed along the bottom while keeping contact. [allfishinggear.com](https://allfishinggear.com/split-shot-rig)
- With a wacky Senko in current, a split shot about 12 in up keeps the bait just ticking the bottom and in pockets and eddies longer. (12 in) [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)

> [!evidence]- Source wording (verbatim, verified against the page)
> - You can vary the speed at which you drag the split-shot along the bottom, (allfishinggear.com)
> - By adding a light split shot about 12 inches up the line from the bait, it helps the Senko stay barely ticking just over the bottom, and also keeps it in the zone longer in pockets and eddies. (fieldandstream.com)

## Common mistakes

- Weakness: shot and line tangle in brush piles and heavy wood. [wildlifedepartment.com](https://wildlifedepartment.com/ooj/split-difference)
- A bass can pick up the bait without feeling the weight, giving better hooksets. [wildlifedepartment.com](https://wildlifedepartment.com/ooj/split-difference)

> [!evidence]- Source wording (verbatim, verified against the page)
> - The only downside to fishing with split shot off the bottom is when you are near heavily wooded areas, such as brush piles, where the split shot and line is easily susceptible to tangling around branches. (wildlifedepartment.com)
> - A fish can pick up your bait on a split shot-rig without noticing the light weight, which leads to better hook-sets and more fish landed. (wildlifedepartment.com)

## Conditions: season, clarity, depth, temperature

- Good any time but shines when bass are sluggish and tight-lipped. [allfishinggear.com](https://allfishinggear.com/split-shot-rig)
- Fish it along ledges, drop-offs, creek channels, timber and rocks. [allfishinggear.com](https://allfishinggear.com/split-shot-rig)
- Early spring points as bass move shallow. [allfishinggear.com](https://allfishinggear.com/split-shot-rig)
- Best in water about 7 ft deep or less (blog source). (7 ft) [tacklevillage.com](https://tacklevillage.com/split-shot-rig/)
- Effective in heavy grass. [tacklevillage.com](https://tacklevillage.com/split-shot-rig/)
- Useful on pressured bass that ignore popular rigs. [tacklevillage.com](https://tacklevillage.com/split-shot-rig/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - The split-shot rig is great for virtually any time of the year, but it truly shines at times when bass are being more sluggish and tight-lipped. (allfishinggear.com)
> - I like to fish the split shot along any type of depth change like ledges, drop-offs, or especially creek channels and structure like timber or rocks. (allfishinggear.com)
> - This rig works very well for fishing in early spring around primary and secondary points when bass are moving into shallow water from the deep areas (allfishinggear.com)
> - Split shot fishing is best done in water that is around 7 feet deep or less. (tacklevillage.com)
> - Split-shotting around heavy grass and other thick vegetation is also very effective with split shot fishing. (tacklevillage.com)
> - Even in heavily pressured areas where bass may not respond to more popular rigs, a split shot can get the reactions you are hoping for. (tacklevillage.com)

## Florida notes

- Author says the split-shot wacky method works for largemouth in creeks and tributaries of tidal rivers. [fieldandstream.com](https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics)

> [!evidence]- Source wording (verbatim, verified against the page)
> - also awesome for largemouth in the creeks and tributaries of tidal rivers. (fieldandstream.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The split-shot rig operates by decoupling the weight from the bait, allowing the soft plastic to tumble naturally while the line carries the load. By pinching a small split shot onto the line above the hook, you create a presentation that mimics a forage drifting just above the bottom. This separation is critical because it prevents the weight from dragging the bait unnaturally, instead letting it settle into crevices and eddies where bass hold. The bait moves with subtle pauses and slow drags, creating a visual and tactile profile that triggers predatory responses even in pressured fish that ignore more aggressive lures.
>
> Bass perceive this setup as a vulnerable target rather than a suspicious object. Since the weight is isolated on the line, the hook and plastic appear unencumbered, reducing the chance of a fish detecting the tackle. This is particularly effective when bass are sluggish or tight-lipped, as they can pick up the bait without feeling the resistance of a heavy weight. The natural tumble and settle action appeals to their lateral line and visual cues, especially in stained water where vibration and shape matter more than precise color. The rig’s ability to work around grass, points, and wood without getting tangled easily makes it a versatile tool for covering structure.
>
> The feeding behavior it triggers is often a cautious, investigative strike. Bass may hold the bait in their mouths for a moment, testing it before fully committing. This hesitation is a sign that the presentation is believable, as the lack of immediate weight feedback allows the fish to explore the bait safely. When they finally close their jaws, the clean hook set is easier because there is no weight pulling against their jaw. This method shines in shallow water, typically seven feet deep or less, where bass are more likely to engage with a slow-moving target near structure. The rig’s simplicity and natural movement make it a reliable choice for enticing bites from wary fish.
>
> ### Building the setup
>
> Start by selecting an offset or drop-shot hook in sizes ranging from 2/0 to 3/0, depending on the size of your soft plastic. Thread the worm onto the hook point first, then push it back until the head sits near the bend, ensuring the bait hangs straight. This orientation allows the plastic to tumble naturally as it moves through the water. Next, pinch a split shot onto the line, positioning it about 18 to 24 inches above the hook. This distance is key to keeping the bait near the bottom while allowing it to move freely. If you are fishing in current, you might reduce this distance to about 12 inches to keep the bait ticking the bottom longer in pockets and eddies.
>
> The choice of split shot size should match the conditions. In still water, a lighter weight is sufficient to keep the bait in the strike zone, while in moving water, a slightly heavier shot may be needed to maintain contact with the bottom. The shot removes the need for a swivel and leader, simplifying the rig and reducing the chances of tangling. However, be aware that the shot and line can tangle in heavy brush piles or dense wood, so exercise caution in these areas. The simplicity of the rig means you can change baits quickly, which is essential for adapting to changing conditions.
>
> To check that the bait runs true, cast into a calm area and let it settle. Observe how the plastic moves as you retrieve it slowly. It should tumble and settle naturally, not drag or flip over. If the bait is not moving correctly, adjust the distance between the shot and the hook. A shorter distance will make the bait sink faster and bounce more, while a longer distance allows it to drift more slowly. This adjustment is crucial for matching the bait’s movement to the forage you are imitating. The goal is to create a presentation that looks and feels natural to the bass, encouraging them to strike.
>
> ### Choosing the gear
>
> A medium-fast spinning rod between six and seven feet is ideal for this technique, providing the sensitivity needed to detect subtle strikes while offering enough power for hooksets. The fast action helps with penetration, ensuring the hook sets cleanly even in the presence of structure. Pair this with a basic spinning reel that has a low gear ratio, such as 5.2:1, to allow for smooth, controlled drags along the bottom. This setup enables you to vary your drag speed while maintaining contact with the bait, which is essential for working around grass, points, and ledges.
>
> Line selection plays a significant role in the performance of the split-shot rig. Use six to ten pound test mono or fluorocarbon, with fluorocarbon being preferable for its invisibility and abrasion resistance against rocks and wood. The lighter line weight enhances sensitivity, allowing you to feel the tick or heavy pause that indicates a strike. This is particularly important when fishing in clear or stained water, where bass rely on subtle cues to identify prey. The line’s flexibility also helps in absorbing the shock of a strike, reducing the chance of the bait being pulled out of the fish’s mouth.
>
> The combination of a sensitive rod, smooth reel, and light line creates a setup that is responsive and forgiving. This gear choice allows you to maintain tension on the line without over-stressing the bait, ensuring it stays in the target zone. The low gear ratio reel provides the control needed to make precise adjustments in drag speed, which is crucial for working the bait around structure. The light line weight and fast-action rod work together to provide the feedback necessary for detecting and setting the hook on cautious, tight-lipped bass. This gear setup is versatile, performing well in various conditions, from clear water to stained, and in depths up to seven feet.
>
> ### Working the bait
>
> The core of this method lies in maintaining constant contact with the bottom while varying your drag speed. You want the bait to tick along the substrate, bouncing slightly rather than dragging heavily. With a wacky-rigged Senko in current, placing the split shot about twelve inches above the hook helps keep the bait just kissing the bottom. This setup allows the lure to linger in pockets and eddies longer, giving fish more time to investigate. Keep your rod tip low and close to the water surface to maximize line contact and sensitivity. This position transmits subtle vibrations directly to your hand, which is essential for detecting the faintest interest from a fish.
>
> Cadence is less about speed and more about interaction with the structure. Stroll the bait slowly, pausing every few seconds to let it settle into crevices or under overhanging wood. These pauses are critical because they allow the bait to drop into spots where a bass might be holding tight. If the bait starts to drag rather than tumble, you are likely using too heavy a shot. Adjust the distance between the shot and hook to change how quickly the bait sinks and bounces. A lighter weight or a longer pause can correct this, ensuring the lure maintains its natural, flailing appeal instead of sliding unnaturally across the bottom.
>
> Reading bites requires patience and a shift in perception. You are not looking for a violent pull or a heavy thud. Instead, detect strikes by feeling a sudden tick or a heavy pause on the line. The bass often picks up the bait without feeling the weight of the shot, which results in better hooksets. Because the bait is light and the line is thin, the fish may simply hold the lure in its mouth. Setting the hook too early often pulls the bait out of the mouth before the jaw closes fully. Wait for that distinct tick or pause, then apply a firm, steady lift. This technique excels in stained water where bass rely on vibration and shape rather than visual cues, making these subtle tactile signals even more important.
>
> ### Reading conditions
>
> This technique shines when bass are sluggish and tight-lipped, conditions that often arise during the pre-spawn, summer, fall, and winter seasons. It is particularly effective on pressured bass that have learned to ignore popular, heavier rigs. The light presentation of the split-shot rig bypasses this wariness, offering a low-profile option that feels natural to the fish. While it works in both clear and stained water, it performs poorly in deep open water where bass are less likely to chase a slow-moving target. Instead, focus on areas where the fish can hold close to cover, such as water about seven feet deep or less.
>
> Seasonal shifts dictate where you should deploy the bait. In early spring, as bass move shallow, target points and edges where they stage before spawning. During the summer, when water temperatures rise and fish become less active, this finesse approach becomes a primary tool for triggering strikes. The low gear ratio reel, such as a 5.2:1, provides smoother drag control during these long strolls, allowing you to maintain the delicate contact needed in warm, stagnant conditions. Wind can also play a role, pushing bait into eddies and pockets where bass hold, making the twelve-inch shot placement even more effective in moving water.
>
> Light conditions influence how you present the bait. In low light or overcast conditions, bass may be more aggressive, but the finesse nature of the rig still applies. The key is to adjust your retrieve speed to match the fish's activity level. If they are tight-lipped, slow down and increase the duration of your pauses. The rig's ability to work around grass, points, and ledges makes it versatile across various seasonal conditions. By reading the water and adjusting your cadence, you can keep the bait in the strike zone longer, increasing your chances of a bite even when the fish are hesitant.
>
> ### Cover and structure
>
> The split-shot rig is designed to work around complex cover that heavier rigs cannot penetrate. It is effective in heavy grass, along grass edges, and around stumps and wood. The light line, typically six to ten pound test mono or fluorocarbon, allows you to fish these areas with less resistance. However, a major weakness of this setup is that the shot and line can tangle in brush piles and heavy wood. You must be selective about where you cast. Avoid dense, matted brush where the line is likely to snag. Instead, target open edges, isolated stumps, and rock piles where the bait can move freely.
>
> Approach points and ledges with care. The rig works well along drop-offs and creek channels, where the bait can be dragged along the bottom. Use a six to seven foot medium fast spinning rod for the sensitivity needed to feel the bottom and detect strikes. When casting to timber and rocks, aim for the edges rather than the center of the structure. This reduces the chance of tangling and allows the bait to tumble naturally. The offset or drop-shot hooks in sizes two-zero to three-zero help keep the bait weedless, but you still need to be mindful of the line's path.
>
> What to skip is just as important as what to target. Deep open water is not a suitable environment for this technique. The bait needs structure to hold against and to create the subtle vibrations that attract bass. Similarly, avoid areas with heavy current that will push the bait too quickly, causing it to drag rather than tumble. Focus on areas where the water is calm or has a gentle flow, allowing the bait to settle into crevices. By selecting the right cover and avoiding the wrong, you can maximize the effectiveness of the split-shot rig and increase your chances of catching pressured or sluggish bass.
>
> ### Mistakes and fixes
>
> The first failure mode often appears as a tangled mess of line and shot when fishing heavy timber. If your split shot gets pinched too close to the hook, it can snag on branches and pull the bait into a tight knot. Moving the shot higher on the line, perhaps eighteen to twenty-four inches above the hook, gives the bait more freedom to tumble through brush piles without dragging the weight directly into the wood. This separation allows the plastic to swim naturally while the lead stays clear of the debris, reducing the chance of a permanent tangle that requires cutting the line.
>
> Another subtle error is setting the hook too aggressively. Because the bass often picks up the bait without feeling the significant weight of the shot, a violent strike can pull the soft plastic out of the mouth before the jaw closes fully. You should wait for a solid tick or a heavy pause on the line rather than a sudden jerk. A gentle, steady lift of the rod tip ensures the hook penetrates the jaw securely without ripping the bait free. This patience is essential because the light line and small weight mean the fish can hold the bait in its mouth for a moment before fully committing.
>
> Using too heavy a shot also ruins the presentation. If the lead is too large, the bait drags along the bottom instead of tumbling and bouncing. This unnatural movement alerts wary bass to the artificial nature of the lure. Selecting a lighter size of split shot allows the plastic to settle into crevices and eddies more naturally. The bait should tick the bottom and rise slightly with each stroke, mimicking a small forage item moving through the water. Adjusting the weight ensures the rig maintains contact with the structure without dragging it into a flat, unappealing slide.
>
> Finally, failing to maintain tension on the line allows the bait to drift away from the target structure. If you let the line go slack, the bait settles too deep or moves into open water where the bass are not holding. Keep the rod tip low and close to the water surface to maximize sensitivity. This posture lets you feel the subtle interactions between the bait and the bottom, ensuring you can react quickly to any contact. Maintaining this connection is vital for keeping the bait in the strike zone, especially in current where it might otherwise be swept away from the ledge or grass edge.
>
> ### Adjusting when it is not working
>
> When the bite stops, the first adjustment should focus on the weight of the split shot. If the bait is dragging too fast or sinking too deep, switch to a lighter size. This change allows the plastic to tumble more naturally and stay in the water column longer. Conversely, if the bait is floating too high and missing the bottom structure, add a slightly heavier shot to keep it ticking the bottom. This fine-tuning ensures the bait interacts with the substrate where the bass are holding, rather than drifting above their strike zone.
>
> Next, consider the size of the soft plastic. If the bass are ignoring the current offering, try a smaller worm or a different profile. A smaller bait can be more appealing to pressured fish that have seen larger lures repeatedly. The goal is to match the forage that is available in the area, even if you do not know the exact species. A subtle change in size can trigger a reaction from fish that are being selective about their food choices.
>
> Color is the next variable to manipulate. In clear water, natural tones like green pumpkin or watermelon often work best. In stained or tannic water, darker colors like black or bluegill provide better contrast. If you are fishing in heavy grass, a brighter color might help the bait stand out against the green background. Experimenting with color is a low-risk adjustment that can make a significant difference in visibility and appeal.
>
> Speed and location are the final levers. If the bait is not getting bites, slow down your retrieve. A longer pause allows the bait to settle into crevices and eddies, giving the bass more time to inspect it. If slowing down does not work, move to a different location. Try fishing along a different ledge, drop-off, or grass edge. The bass may be holding in a slightly different spot, and changing your position can put the bait in front of more fish. This systematic approach ensures you are covering all bases and maximizing your chances of a strike.
>
> ### Adapting it to stained, grassy and tannic waters
>
> In stained or tannic water, bass rely less on visual cues and more on vibration and shape. This makes the split-shot rig particularly effective because the soft plastic creates a subtle wake and movement that can be detected by the lateral line. The light weight of the split shot allows the bait to move slowly and naturally, which is crucial in water where visibility is limited. The bass can feel the bait's presence and shape, making it more likely to strike even if they cannot see it clearly.
>
> Grass edges and wood provide excellent cover for bass in stained water. The split-shot rig can be fished through these areas without getting tangled as easily as heavier rigs. The light line and small weight allow the bait to slip through the grass and around the wood, maintaining its natural presentation. This ability to navigate complex cover is a key advantage of the split-shot technique, especially in areas where the bass are holding tight to the structure.
>
> Tannic water often has a tea-colored appearance, which can make it difficult to see the bait. However, this also means that the bass are less likely to be spooked by the line or the shot. The fluorocarbon line is nearly invisible in this type of water, and the small split shot is less likely to be noticed by the fish. This combination of invisibility and natural movement makes the split-shot rig an ideal choice for stained, grassy, and tannic waters.
>
> When fishing in these conditions, focus on the edges of the grass and the bases of the wood. The bass are likely to be holding in these areas, waiting for forage to move through. By keeping the bait close to the structure and moving it slowly, you can present it in the most effective way. The split-shot rig's ability to stay near the bottom and move naturally makes it a powerful tool in these challenging conditions.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Thread the worm onto the hook point first, then push it back until the head sits near the bend. *(judge: plausible)*
> **Gear**
> - Use a 6.5 to 7 foot medium-light spinning rod with a fast action for better hookset penetration. *(judge: plausible)*
> - Select a low gear ratio reel like 5.2:1 to provide smoother drag control during long strolls. *(judge: plausible)*
> - Choose 4 to 8 pound test fluorocarbon for its invisibility and abrasion resistance against rocks and wood. *(judge: plausible)*
> - Typical split shot sizes range from number 10 to number 6 depending on current strength and depth. *(judge: plausible)*
> **Retrieve**
> - Stroll the bait slowly along the bottom, pausing every few seconds to let it settle into crevices. *(judge: supported)*
> - Keep the rod tip low and close to the water surface to maximize line contact and sensitivity. *(judge: plausible)*
> - Detect strikes by feeling a sudden tick or heavy pause on the line rather than a violent pull. *(judge: supported)*
> - Adjust the distance between the shot and hook to change how quickly the bait sinks and bounces. *(judge: supported)*
> **Mistakes**
> - Setting the hook too early often pulls the bait out of the mouth before the jaw closes fully. *(judge: plausible)*
> - Using too heavy a shot causes the bait to drag rather than tumble, reducing its natural appeal. *(judge: plausible)*
> - Failing to keep tension on the line allows the bait to drift away from the target structure. *(judge: plausible)*
> **Conditions**
> - This technique excels in stained water where bass rely on vibration and shape rather than visual cues. *(judge: plausible)*
> - The rig performs poorly in deep open water where bass are less likely to chase a slow-moving target. *(judge: supported)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Waters with matching cited cover

- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: grass-edges, ledges, shallow-grass, stumps, wood)
- [[loc-rodman-reservoir|Rodman Reservoir and the Ocklawaha River]] (cited cover: grass-edges, ledges, shallow-grass, stumps, wood)
- [[loc-lake-george|Lake George]] (cited cover: grass-edges, ledges, rock, shallow-grass)
- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: grass-edges, shallow-grass, stumps, wood)
- [[loc-lower-st-johns-river|Lower St. Johns River (Jacksonville to Palatka)]] (cited cover: grass-edges, ledges, rock, shallow-grass)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: grass-edges, shallow-grass, stumps, wood)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: grass-edges, ledges, shallow-grass)
- [[loc-trout-river|Trout River]] (cited cover: rock, stumps, wood)

## Field protocols (AI-generated)

- [[proto-carolina-rig|Carolina Rig protocols]]

## Related techniques

- [[tech-carolina-rig|Carolina Rig]]
- [[tech-wacky-rig|Wacky Rig]]
- [[tech-neko-rig|Neko Rig]]
- [[tech-ned-rig|Ned Rig]]
- [[tech-shaky-head|Shaky Head]]
- [[tech-drop-shot|Drop Shot]]
- [[tech-weightless-texas-rig|Weightless Texas Rig / Texposed]]
- [[tech-texas-rig|Texas Rig]]

> [!attention]- Not found / dropped
> - 'Mid-strolling' under that name
> - Bassmaster Welcome to Splitsville (404 to plain HTTP)
> - Wired2Fish and Bass Resource split-shot pages (403)
> - Dock-specific claims from a fetchable page
> - forage claims

> [!methodology-and-sources]- Sources
> - AllFishingGear: split-shot rig: https://allfishinggear.com/split-shot-rig (quality: low)
> - Field & Stream: Wacky-style weighted Senko tactics: https://www.fieldandstream.com/fishing/catch-huge-spring-bass-wacky-style-weighted-senko-tactics (quality: medium)
> - Oklahoma Dept of Wildlife Conservation: Split difference: https://wildlifedepartment.com/ooj/split-difference (quality: high)
> - Tackle Village: split shot rig: https://tacklevillage.com/split-shot-rig/ (quality: low)

---

# Related Topics for PKB Expansion

1. **[[tech-carolina-rig|Carolina Rig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-wacky-rig|Wacky Rig]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-worm-rigs|Worm Rigs]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

