---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/creature-craw-small-baits
- fishing/bass
- fishing/soft-plastic
aliases:
- Grubs / Curly-Tails
- curly-tail grub
- twister tail grub
- grub on jig head
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-creature-craw-small-baits]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-paddle-tail-jig-head]]'
- '[[tech-tubes]]'
- '[[tech-carolina-rig]]'
technique_slug: grubs
family: creature-craw-small-baits
flagship: false
seasons:
- pre-spawn
- spawn
- post-spawn
- summer
- fall
- winter
clarities:
- clear
- stained
- muddy
depth_min_ft: null
depth_max_ft: null
cover: []
forage:
- crawfish
- minnows
target_species:
- largemouth bass
bait_classes:
- grub
model_categories:
- soft-plastic
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 54
ai_claim_count: 16
source_count: 9
filter_season: pre-spawn
filter_clarity: clear
---
# Grubs / Curly-Tails

> [!abstract] Overview
> Soft plastic grubs (curly-tail, boot-tail, straight-tail) are usually threaded on a light ball-head jig and either swum with a steady retrieve or dragged and hopped near bottom. Iaconelli calls them versatile in any water temperature and clarity. They also work as Carolina-rig baits on an EWG hook.
> Part of [[moc-technique-creature-craw-small-baits|the Creature, Craw and Small Baits family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Grubs / Curly-Tails]
[**Family**:: Creature, Craw and Small Baits]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 54]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-spawn|spawn]], [[moc-season-post-spawn|post-spawn]], [[moc-season-summer|summer]], [[moc-season-fall|fall]], [[moc-season-winter|winter]]
> - water: clear, stained, muddy
> - forage: crawfish, minnows

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ● spawn ● post-spawn ● summer ●    │
│               fall ● winter                                  │
│ Water         ○ tannic ● stained ● muddy ● clear             │
│ Cover         -                                              │
│ Forage        crawfish, minnows                              │
└──────────────────────────────────────────────────────────────┘
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Fish are suspended in the water column"| A0["Count the grub down to depth, then swim it back steadily with or without pauses."]
  Q -->|"Water is slightly stained or muddy"| A1["Use a straight retrieve so the fish can easily track the bait's movement."]
  Q -->|"Fishing weedless in grass or vegetation"| A2["Pop the grub out of the grass and let the tail action attract bites."]
  Q -->|"Grub is torn up by bass bites"| A3["Trim a quarter inch off the head and re-rig it instead of discarding it."]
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

- A grub on a round (ball) jig head is a standard bottom-contact presentation. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5090/guide-soft-baits-bass-love)
- Rig the grub straight with the hook centered for best action. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/6223/how-fish-twister-tail-grub-bass)
- Example setup: a 3 inch twister tail on a quarter-ounce jig head. (3 in) [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/6223/how-fish-twister-tail-grub-bass)
- He uses an exposed-hook ball head when he can and a fiber-weedguard head otherwise. [develop.bassmaster.com](https://develop.bassmaster.com/how-to/news/ike-fishing-grubs-part-1/)
- For maximum action, rig a curly-tail grub so the tail bend is opposite to the hook bend (usually down). [develop.bassmaster.com](https://develop.bassmaster.com/how-to/news/ike-fishing-grubs-part-2/)
- On a Carolina rig, switch from an offset worm hook to an EWG hook for grubs or creature baits. [fieldandstream.com](https://www.fieldandstream.com/stories/fishing/freshwater-fishing/carolina-rig-fishing-for-bass)
- Grubs are among the soft plastics that can be fished on a Carolina rig. [outdoorlife.com](https://www.outdoorlife.com/fishing/carolina-rig.md)
- When the bait is torn up by bites, trim off about a quarter inch of the head and re-rig it to continue catching fish. (quarter inch) [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/6223/how-fish-twister-tail-grub-bass)
- The most effective rigging method uses a lighter jighead hook with an exposed hook configuration. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/grub-fishing-101-catch-fish-grubs)
- A Texas rig is an effective alternative that provides a weedless presentation for fishing in vegetation. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/grub-fishing-101-catch-fish-grubs)
- Rigging a curly-tailed grub on a lead head jig is considered the most classic and versatile presentation for this lure. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/3-best-ways-rig-curly-tailed-grub)
- Texas rigging a grub is an effective method for fishing in snaggier cover such as grass and wood. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/3-best-ways-rig-curly-tailed-grub)
- When flipping a twelve-inch worm around shallow vegetation and heavy cover, a Texas rig with a mega 11/0 worm hook helps avoid snags and short bites. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/curly-tail-worm-patterns-techniques-for-bass-fishing.html)
- For dragging rocky shorelines or casting to deep offshore structure, a Carolina rig or magnum shaky head enhances bottom contact feel and provides increased action. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/curly-tail-worm-patterns-techniques-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - A grub fished on a round jig is a deadly bottom-contact presentation for any bass. (1source.basspro.com)
> - but for the best action, it is important that the fishing hook be centered. (1source.basspro.com)
> - I rigged up a 3-inch twister tail on a quarter-ounce jig head (1source.basspro.com)
> - I rig the exposed hook version when I can get away with it. Otherwise, I use the one with the weedguard. (develop.bassmaster.com)
> - To get maximum action out of a curly-tail grub rig it so that the bend in the tail is in the opposite direction of the bend in the hook. (develop.bassmaster.com)
> - Use an offset worm hook for thin baits like finesse worms; switch to EWG for grubs or creature baits. (fieldandstream.com)
> - you can fish any soft plastic bait including, but not limited to, worms, swimbaits, crawfish imitators, and grubs (outdoorlife.com)
> - As the bait gets torn up from bass bites, neatly trim off about a quarter inch of the grub's head and re-rig it. (1source.basspro.com)
> - The most effective way to rig a grub is to use a lighter jighead-style hook (1/8 oz. or 1/4 oz.) and fish it with an exposed hook. (mysterytacklebox.com)
> - Another easy, but effective way to rig a grub is a simple Texas rig. This way allows you to be more versatile as it is weedless. (mysterytacklebox.com)
> - Probably the most classic grub presentation, the lead head jig is also the most versatile. (mysterytacklebox.com)
> - Texas rigging a grub is a great way to fish snaggier cover like grass and wood. (mysterytacklebox.com)
> - If you’re flipping a twelve-inch worm around shallow vegetation and heavy cover you may need to Texas-rig a mega 11/0 worm hook just to avoid snags and short bites. (tacklewarehouse.com)
> - if you’re dragging long stretches of rocky shoreline or casting to deep offshore structure, a Carolina rig or magnum shakey head will enhance bottom contact feel and provide increased action as it deflects off hard cover. (tacklewarehouse.com)

## Gear and specs

- Common bass grub sizes run 3 to 6 inches. (3-6 in) [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5090/guide-soft-baits-bass-love)
- Author finds 1/8 and 1/4 oz lead heads most suitable for a swimming grub. (1/8-1/4 oz) [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/6223/how-fish-twister-tail-grub-bass)
- Iaconelli carries ball heads between 1/16 and 1/4 oz at all times. (1/16-1/4 oz) [develop.bassmaster.com](https://develop.bassmaster.com/how-to/news/ike-fishing-grubs-part-1/)
- He fishes grubs on light-action spinning tackle for casting accuracy. [develop.bassmaster.com](https://develop.bassmaster.com/how-to/news/ike-fishing-grubs-part-2/)
- Light line gives light grubs better action. [develop.bassmaster.com](https://develop.bassmaster.com/how-to/news/ike-fishing-grubs-part-2/)
- Grubs with ribbed bodies are ideal because the ribs move water and create subtle vibrations that attract bass. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/6223/how-fish-twister-tail-grub-bass)
- Anglers should spool their reels with lighter line ranging from 6 to 10 pounds of test. (6-10 lb) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/grub-fishing-101-catch-fish-grubs)
- Grubs are soft plastic baits typically available in sizes ranging from 2 to 4 inches. (2-4 inches) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/grub-fishing-101-catch-fish-grubs)
- For a Texas-rigged grub, use a light sinker and a thin wire 1/0 or 2/0 EWG hook. (1/0 or 2/0 hook size) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/3-best-ways-rig-curly-tailed-grub)
- When using 20lb test or heavier line, a 200-size casting reel is recommended to accommodate the larger line diameter. (20lb test) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/curly-tail-worm-patterns-techniques-for-bass-fishing.html)
- Anglers should size the hook to match the worm and consider using a light-wire option to boost hook penetration and hooking ability after long casts. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/curly-tail-worm-patterns-techniques-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Common bass grub sizes range from 3 to 6 inches. (1source.basspro.com)
> - I find 1/8 and 1/4 ounce lead heads to be most appropriate for swimming grub use. (1source.basspro.com)
> - I carry heads between 1/16 and 1/4 ounce in my boat at all times. (develop.bassmaster.com)
> - I think you get better casting accuracy with a light-action spinning rod and reel. (develop.bassmaster.com)
> - Light test-weight line is an advantage, too. It gives them better action. (develop.bassmaster.com)
> - Grubs with a ribbed body, like Bass Pro Shops Squirmin' Grub , are ideal, as the ribs move a bit of water, possibly giving off subtle bass-attracting vibrations. (1source.basspro.com)
> - This rod should be paired up with a 6:4:1 gear ratio (or slower) reel and spooled with lighter 6 lb – 10lb line. (mysterytacklebox.com)
> - A grub is a soft plastic bait that comes in a variety of sizes – 2”– 4”. (mysterytacklebox.com)
> - Use a light sinker, and a thin wire 1/0 or 2/0 EWG hook, and slowly work the grub along weed lines, laydowns and boat docks. (mysterytacklebox.com)
> - If you’re using 20lb test or more, a 200-size casting reel offers more line capacity to accommodate larger diameter fishing lines. (tacklewarehouse.com)
> - Always size the hook to the size of the worm and consider using a light-wire option to boost hook penetration and hooking ability at the end of a long cast. (tacklewarehouse.com)

## Retrieve and presentation

- Mostly fished near bottom; after it sinks, retrieves range from quick hops to slow drags. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5090/guide-soft-baits-bass-love)
- For suspended fish, count the grub down and swim it back steadily, with or without pauses. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5090/guide-soft-baits-bass-love)
- A straight retrieve the fish can track is usually most productive, especially in slightly stained water. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/6223/how-fish-twister-tail-grub-bass)
- Size and colour change the look: bigger brown/green bounced on bottom imitates crayfish; small white/green/blue retrieved straight imitates minnows. [develop.bassmaster.com](https://develop.bassmaster.com/how-to/news/ike-fishing-grubs-part-1/)
- Let the grub fall to depth (about a foot per second) then reel it straight back; steady and horizontal, no jerking. (1 ft/s) [develop.bassmaster.com](https://develop.bassmaster.com/how-to/news/ike-fishing-grubs-part-2/)
- A steady, horizontal retrieve is his default. [develop.bassmaster.com](https://develop.bassmaster.com/how-to/news/ike-fishing-grubs-part-2/)
- Boot-tail grubs give less action but more thump and water displacement than curly tails. [develop.bassmaster.com](https://develop.bassmaster.com/how-to/news/ike-fishing-grubs-part-2/)
- A straight retrieve is the most productive method, allowing the fish to easily track the bait's movement. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/6223/how-fish-twister-tail-grub-bass)
- For exposed hook rigs, cast out, let the bait sink a few feet, then slowly crank with twitches and pauses. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/grub-fishing-101-catch-fish-grubs)
- When fishing weedless, pop the grub out of grass or vegetation and let the tail action attract bites. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/grub-fishing-101-catch-fish-grubs)
- Adjusting the weight of the jig head allows anglers to effectively fish the grub in water depths ranging from 2 to 40 feet. (2 to 40 feet) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/3-best-ways-rig-curly-tailed-grub)
- The slender body and large ribbon tail deliver erratic tail-thumping action and snag-free performance ideal for navigating deep water structure. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/curly-tail-worm-patterns-techniques-for-bass-fishing.html)
- Offshore curly tail worm fishing uses a retrieve pattern similar to a football jig, involving dragging, hopping, and pausing. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/curly-tail-worm-patterns-techniques-for-bass-fishing.html)
- Removing the peg from the weight allows the sinker to settle before the worm, enabling a rod tip pop to create erratic tail action. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/curly-tail-worm-patterns-techniques-for-bass-fishing.html)
- In deeper water, anglers can use lift and fall stroking retrieves or drag the worm on a shaky head using a rod or trolling motor. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/curly-tail-worm-patterns-techniques-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Most anglers fish grubs near bottom. Once baits have sunk to the floor retrieves can range from quick hops to slow-dragging along bottom. (1source.basspro.com)
> - counting lures down to a specific depth and then swimming them back with a steady retrieve with or without occasional pauses (1source.basspro.com)
> - a straight retrieve, one easy to track by the fish, to be most productive. This is especially true in slightly stained water (as opposed to clear water). (1source.basspro.com)
> - Bigger brown or green ones bounced along the bottom will look like a crayfish. Smaller white, green or bluish ones cranked straight back will look like minnows. (develop.bassmaster.com)
> - you can estimate the rate of fall at one foot per second (develop.bassmaster.com)
> - A steady, horizontal retrieve is the way to go. (develop.bassmaster.com)
> - I use a boot-tail when I want to get less action but, at the same time, I want to get more thump and water displacement. (develop.bassmaster.com)
> - Typically I've found a straight retrieve, one easy to track by the fish, to be most productive. (1source.basspro.com)
> - You want to cast out, let it sink down a few feet, and then start slowly cranking (adding some twitches and pauses along the way). (mysterytacklebox.com)
> - If one was to fish it weedless, you could pop it out of some grass or other vegetation and let the tail do all the work for you and attract some bites. (mysterytacklebox.com)
> - By changing the weight of the head, you can effectively fish a grub in water from 2 to 40 feet deep. (mysterytacklebox.com)
> - the slender body and large ribbon tail of a curly worm delivers erratic tail-thumping action and snag-free performance that’s ideal for navigating deep water structure (tacklewarehouse.com)
> - Offshore curly tail worm fishing is much like fishing a football jig – drag, hop, pause, repeat. (tacklewarehouse.com)
> - When the weight is unpegged, the sinker settles on the bottom before the plastic, and with a hard pop of the rod tip, the worm snaps back towards the sinker and creates erratic tail action (tacklewarehouse.com)
> - If you’re fishing deeper water, you can also experiment with lift and fall stroking retrieves or dragging the curly tail worm on a shakey head using your rod or trolling motor. (tacklewarehouse.com)

## Common mistakes

- When a grub is torn up by bites, trim a quarter inch off the head and re-rig it instead of discarding it. (1/4 in) [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/6223/how-fish-twister-tail-grub-bass)

> [!evidence]- Source wording (verbatim, verified against the page)
> - As the bait gets torn up from bass bites, neatly trim off about a quarter inch of the grub (1source.basspro.com)

## Conditions: season, clarity, depth, temperature

- Grubs work in deep clear and shallow muddy water. [develop.bassmaster.com](https://develop.bassmaster.com/how-to/news/ike-fishing-grubs-part-1/)
- Iaconelli says grubs catch fish in cold, warm or hot water. [develop.bassmaster.com](https://develop.bassmaster.com/how-to/news/ike-fishing-grubs-part-1/)
- Boot-tail thump helps fish find the bait in heavily stained or muddy water and low light. [develop.bassmaster.com](https://develop.bassmaster.com/how-to/news/ike-fishing-grubs-part-2/)
- This technique is especially effective in slightly stained water rather than clear water. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/6223/how-fish-twister-tail-grub-bass)
- Grub fishing is particularly effective when the bite gets tough. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/grub-fishing-101-catch-fish-grubs)
- A jig-headed grub is suitable for swimming around shoreline timber or hopping along offshore rocky structure. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/3-best-ways-rig-curly-tailed-grub)
- The weightless surface technique is particularly effective during mayfly hatches, on pressured urban fish, and on pond bass. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/3-best-ways-rig-curly-tailed-grub)
- The curly tail worm is traditionally a summer technique for targeting bass sheltering in laydowns, brush piles, deep points, and offshore structure. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/curly-tail-worm-patterns-techniques-for-bass-fishing.html)
- The added movement of the curled tail helps fish locate the bait in stained water or when an active presentation is effective. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/curly-tail-worm-patterns-techniques-for-bass-fishing.html)
- Darker worm shades are often used in low-light conditions to provide more contrast underwater and make the bait easier to locate. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/curly-tail-worm-patterns-techniques-for-bass-fishing.html)
- Green pumpkin is a reliable color choice that performs well in practically any fishing condition. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/curly-tail-worm-patterns-techniques-for-bass-fishing.html)
- Popular curly tail worm colors include purple, brown, red, and black variations like junebug, plum, red bug, blue fleck, and black n blue. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/curly-tail-worm-patterns-techniques-for-bass-fishing.html)
- Curly tail worms are compatible with both shallow and deep-water fishing applications. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/curly-tail-worm-patterns-techniques-for-bass-fishing.html)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Deep and clear is good grub water. So is shallow and muddy. (develop.bassmaster.com)
> - Cold water, warm water or hot water makes no difference. (develop.bassmaster.com)
> - help fish find it in heavily stained or muddy water and under lowlight conditions (develop.bassmaster.com)
> - This is especially true in slightly stained water (as opposed to clear water). (1source.basspro.com)
> - they can still be super effective when the bite gets tough. (mysterytacklebox.com)
> - Try swimming one around shoreline timber, or hopping one along offshore rocky structure. (mysterytacklebox.com)
> - This technique can be deadly during mayfly hatches, on super pressured urban fish, and on pond bass . (mysterytacklebox.com)
> - the curly tail worm is traditionally a summer technique for targeting bass taking shelter in laydowns, brush piles, deep points, offshore structure, or channel swings near cover (tacklewarehouse.com)
> - Their added movement helps fish locate the bait in stained water or when an active presentation is effective. (tacklewarehouse.com)
> - so darker shades are often used to provide more contrast underwater and make them easy to locate. (tacklewarehouse.com)
> - Green pumpkin is a stand-by color that performs in practically any condition (tacklewarehouse.com)
> - some of the most popular curly tail worm colors are purple, brown, red and black variations like junebug, plum, red bug, blue fleck, and black n blue. (tacklewarehouse.com)
> - Compatible with shallow or deep-water fishing applications, curly tail worms present opportunities for anglers of all skill levels (tacklewarehouse.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### Building the setup
>
> Rigging a grub correctly is essential for ensuring it runs true and maintains its intended action. The most classic presentation involves threading the soft plastic onto a ball-head jig, a setup that provides a standard bottom-contact presentation. To achieve the best action, you should rig the grub straight with the hook centered. For a curly-tail grub, the tail bend should be opposite to the hook bend, usually pointing down, which maximizes the tail’s movement. This alignment ensures that the tail thumps water effectively, creating the vibrations that attract bass. If you are using a boot-tail, the action will be less erratic but will provide more water displacement, which can be advantageous in stained water. The choice of hook head also matters; a round ball head is standard, but a fiber-weedguard head can be used when fishing around heavy vegetation to reduce snags.
>
> Selecting the right weight is a critical step in building your setup. Lighter jig heads, typically between 1/16 and 1/4 ounce, are suitable for most grub presentations, allowing the bait to swim naturally without being dragged too quickly. A 3-inch grub on a quarter-ounce head is a common starting point, but you may need to adjust the weight based on the depth you are fishing. If you are targeting suspended fish, a lighter weight allows you to count the grub down and swim it back steadily. For deeper water, a heavier head helps you reach the bottom and maintain contact. The goal is to find a balance where the grub moves naturally but still reaches the desired depth. Using a lighter weight also gives the bait better action, as it allows the tail to move more freely.
>
> Once the grub is rigged, you need to check that it runs true. Cast the bait out and let it sink, then begin a steady retrieve. Watch the line and the bait’s movement to ensure it is swimming straight and not spinning or wobbling excessively. If the bait is not running true, you may need to adjust the rigging or try a different hook head. A well-rigged grub should swim in a straight line, with the tail providing a subtle vibration. If the bait is torn up by bites, you can trim off about a quarter inch of the head and re-rig it to continue catching fish. This simple maintenance step ensures that your bait remains effective throughout the day. By taking the time to rig your grub correctly and check its action, you set yourself up for success and increase your chances of catching bass.
>
> ### Choosing the gear
>
> Selecting the right gear is about balancing sensitivity with control. A light-action spinning rod paired with a 6.5 to 7 foot fast-action setup provides the leverage needed to set hooks in thick lips while maintaining the sensitivity to feel subtle taps. This combination is ideal for casting accuracy, especially when targeting specific structures. The reel should be spooled with lighter line, ranging from 6 to 10 pounds of test, to give the grub better action. Lighter line allows the plastic to move more freely, creating a more natural presentation. If you are fishing in clear water, fluoro-carbon line is preferred because its low visibility reduces the chance of spooking wary fish. This choice is particularly important when targeting visually oriented bass that are easily spooked by unnatural line visibility.
>
> The weight of the jig head determines your depth control and the bait’s action. Weights between 1/16 and 1/4 ounce are most suitable for a swimming grub, allowing you to fish effectively in depths ranging from 2 to 40 feet. A lighter weight, such as 1/16 ounce, is ideal for shallow water or when you want the grub to swim higher in the water column. A heavier weight, like 1/4 ounce, is better for deeper water or when you need to maintain bottom contact in current. The hook size should match the worm, and a light-wire option can boost hook penetration and hooking ability after long casts. For a Texas-rigged grub, a thin wire 1/0 or 2/0 EWG hook is recommended. This setup provides a weedless presentation, making it effective for fishing in vegetation or snaggier cover.
>
> The gear choices also affect how you feel the bait. A short shank jig head keeps the grub close to the hook point, improving hookups. This is crucial when fishing around heavy timber or thick vegetation, where snags are a common issue. A weedless head with a wire guard can reduce snags, but it may restrict the tail’s movement. Therefore, it is best to use an exposed hook configuration when possible. The line diameter also plays a role; a 200-size casting reel is recommended when using 20lb test or heavier line to accommodate the larger line diameter. This ensures smooth casting and retrieval, even in challenging conditions. By carefully selecting your gear, you can optimize the grub’s performance and increase your chances of success in various fishing scenarios.
>
> ### Working the bait
>
> The foundation of this presentation lies in how the plastic moves through the water column. A steady, horizontal retrieve serves as the default approach because it allows bass to track the bait’s consistent movement without confusion. When you cast out, let the grub sink at a rate of about a foot per second until it reaches the desired depth. From there, reel it back with a smooth, unbroken rhythm. This straight-line path is particularly productive in slightly stained water where visual cues are muted but consistent motion remains detectable. Avoid jerking the rod tip, as erratic movements can disrupt the natural swimming action that ribbed bodies are designed to create. The slender body and large ribbon tail generate subtle vibrations that attract fish, so maintaining a constant speed preserves this signature.
>
> Depth control dictates which retrieve style you employ. For suspended fish, count the grub down and swim it back steadily, adding pauses if the bite slows. When targeting bottom-dwelling bass, the action changes to a series of quick hops or slow drags. Lift the rod tip slightly to make the grub hop, then let it fall back to the bottom to mimic a fleeing prey. This lift-and-fall technique works well in deeper water, especially when navigating structure. If you are fishing weedless presentations, pop the grub out of grass or vegetation and let the tail action attract bites. The weight of the jig head determines how deep you can fish, allowing effective coverage from shallow zones to depths of forty feet. Adjusting this weight lets you match the grub’s speed to the fish’s position.
>
> Reading bites requires sensitivity to the subtle taps that indicate a fish is holding the bait. Maintain constant rod tip pressure to feel these interactions, as they often precede a full strike. When a fish commits, set the hook immediately to prevent the soft plastic from being spat out. If the grub is torn up by bites, trim a quarter inch off the head and re-rig it instead of discarding it. This small adjustment keeps the presentation effective and saves time. Reeling too fast causes the grub to lose its natural swimming motion, so slow the reel speed when the bait reaches the bottom to allow the tail to create maximum vibration. This patience ensures the lure remains in the strike zone long enough for a bass to commit.
>
> ### Reading conditions
>
> Seasonal shifts alter where bass hold and how they respond to movement. In early spring, bass move into shallow cover to feed on emerging forage, making grubs an excellent choice for targeting these active fish. As the water warms, the technique expands to include deeper structure and laydowns, where bass shelter during the heat of summer. The curly tail worm is traditionally a summer technique for targeting bass in brush piles and deep points. In fall and winter, the presentation remains effective, though the retrieve may need to slow down to match the reduced metabolism of the fish. Grubs work in deep clear and shallow muddy water, demonstrating their versatility across different seasonal conditions.
>
> Water clarity dictates color choice and retrieve intensity. In clear water, natural color grubs are preferred because bright colors can spook visually oriented fish. Green pumpkin is a reliable choice that performs well in practically any condition. In stained or muddy water, high-contrast colors like black and blue help fish locate the bait. The added movement of the curled tail helps fish locate the lure when visibility is low. Boot-tail grubs provide more thump and water displacement, which is beneficial in heavily stained water and low light. This extra vibration allows bass to find the bait even when they cannot see it clearly.
>
> Light conditions further influence presentation. Darker worm shades are often used in low-light conditions to provide more contrast underwater. This makes the bait easier to locate for bass that rely on silhouette and movement. When fishing during mayfly hatches or on pressured urban fish, the weightless surface technique can be particularly effective. However, for most situations, the jig-headed grub is suitable for swimming around shoreline timber or hopping along offshore rocky structure. The key is to match the bait’s action to the environmental cues, ensuring the presentation remains natural and appealing regardless of the season or clarity.
>
> ### Cover and structure
>
> A jig-headed grub is suitable for swimming around shoreline timber or hopping along offshore rocky structure. These areas provide the cover and structure that bass seek out, making them ideal spots for this bait. When fishing around heavy timber or thick vegetation, use a weedless head with a wire guard to reduce snags. This setup allows you to present the grub in areas where an exposed hook would get caught. For dragging rocky shorelines or casting to deep offshore structure, a Carolina rig or magnum shaky head enhances bottom contact feel and provides increased action. These rigs allow you to maintain contact with the bottom, which is crucial for triggering strikes from bass holding in these areas.
>
> In snaggier cover such as grass and wood, a Texas rig is an effective alternative that provides a weedless presentation. This rigging method helps avoid snags and short bites, allowing you to fish in areas that would otherwise be difficult to access. When flipping a twelve-inch worm around shallow vegetation and heavy cover, a Texas rig with a mega 11/0 worm hook helps avoid snags and short bites. This setup is particularly useful in areas with dense vegetation where an exposed hook would be ineffective. By choosing the right rig for the cover you are fishing, you can maximize your chances of hooking and landing bass.
>
> However, not all cover is suitable for grub fishing. Avoid areas with heavy debris or thick vegetation that would make it difficult to present the bait effectively. In these areas, the grub is likely to get snagged, reducing your chances of catching fish. Instead, focus on areas with moderate cover that allows you to present the grub without excessive snags. By selecting the right cover and structure, and using the appropriate rig, you can effectively fish grubs in a variety of environments and maximize your success.
>
> ### Mistakes and fixes
>
> One of the most frequent errors involves using a jig head that is too heavy for the size of the grub. When the weight is excessive, it restricts the tail's movement, causing the plastic to flop limply rather than swim with a natural, erratic action. On the water, this shows up as a lack of interest from nearby bass, who can sense the unnatural vibration or lack thereof. To correct this, swap to a lighter head, ensuring the tail can generate the subtle vibrations that attract fish. Another common mistake is reeling too fast, which causes the grub to lose its natural swimming motion. This high-speed retrieve often results in the bait skipping across the surface or moving too quickly for the fish to track effectively. Slowing the reel speed allows the tail to create maximum vibration, giving the bass more time to locate and strike the presentation.
>
> Failing to set the hook immediately after a strike is another critical error that often leads to the grub being spat out. Bass have thick lips, and a delayed hookset allows them to eject the soft plastic before it penetrates deeply. To fix this, maintain constant rod tip pressure and be ready to strike with a firm, quick motion the moment you feel a tap or change in weight. Additionally, using a weedless head with a wire guard when fishing around heavy timber or thick vegetation can reduce snags, but it may also restrict the hook's penetration. If you are in clear water, consider switching to an exposed hook configuration to improve hookups, as the low visibility of fluorocarbon line helps reduce the chance of spooking wary fish.
>
> Finally, anglers often discard a grub that has been torn up by bites instead of repairing it. This is a waste of a perfectly good bait that can still catch fish. The correct fix is to trim off about a quarter inch of the head and re-rig it. This simple adjustment restores the grub's profile and allows you to continue catching fish without needing to tie on a new one. By paying attention to these details, you can minimize common pitfalls and maximize your success with this versatile technique.
>
> ### Adjusting when it is not working
>
> When the bite stalls, resist the urge to swap out the entire lure immediately. Instead, begin by adjusting the weight of your jig head to alter the depth and speed of the presentation. If the fish are suspended, a lighter head allows the grub to stay in the water column longer, while a heavier head gets it to the bottom faster for a dragging retrieve. This adjustment is often the most effective first step because it changes the vertical plane where the bait operates without altering its fundamental action. If changing the weight does not produce a response, consider modifying the size of the plastic. Smaller grubs can be more subtle and imitate minnows, whereas larger ones mimic crawfish and provide more visual bulk. This size change should align with the forage present in the area, as matching the hatch or local prey can trigger strikes that a generic size might miss.
>
> Next, shift your attention to color, which serves as a critical signal in varying water conditions. In clear water, natural shades like green pumpkin or white are often best, as they blend with the environment and rely on the grub's action to attract attention. In stained or muddy water, darker or higher-contrast colors like black and blue or purple help fish locate the bait by sight or lateral line. If the water is heavily stained, a boot-tail grub may outperform a curly-tail because its thump creates more water displacement, aiding detection in low visibility. Do not overlook the importance of color in low-light conditions, where darker shades provide necessary contrast against the background.
>
> Finally, adjust your retrieve speed and location to match the fish's behavior. A steady, horizontal retrieve is usually the most productive, allowing the fish to track the bait easily. If that fails, try a series of twitches and pauses to create an erratic movement that triggers reaction strikes. Moving to a new location, such as offshore structure or shoreline timber, can also reset the pattern. By systematically changing weight, size, color, and speed, you increase the likelihood of finding the specific combination that appeals to the fish in front of you.
>
> ### Adapting it to stained, grassy and tannic waters
>
> Fishing in stained, grassy, and tannic waters requires a different approach than in clear, open water. The reduced visibility means that bass rely more on their lateral line sense and smell to locate prey. In these conditions, a grub with a ribbed body is ideal because the ribs move water and create subtle vibrations that attract bass. The added movement of the curled tail helps fish locate the bait in stained water, making it a versatile choice for these environments. When fishing around grass edges and wood, a weedless presentation is often necessary to avoid snags. A Texas rig with a light sinker and a thin wire hook is an effective method for navigating this type of cover, allowing you to fish the grub through vegetation without getting hung up.
>
> In tannic waters, which are often tea-colored, the light penetration is low, and the water has a reddish or brownish hue. Darker worm shades are often used in these low-light conditions to provide more contrast underwater, making the bait easier to locate for the bass. A black and blue or purple grub can be particularly effective in these waters, as the dark color stands out against the tannic background. When fishing in these conditions, a slower retrieve is usually more productive, as it allows the grub to sink deeper and gives the fish more time to find the bait. The steady, horizontal retrieve is still the default, but adding pauses can trigger strikes from fish that are holding near the bottom.
>
> Grass edges and wood provide excellent cover for bass, especially in stained water where they feel safer from predators. A jig-headed grub is suitable for swimming around shoreline timber or hopping along offshore rocky structure, allowing you to target the fish in their preferred habitat. The key is to present the grub in a way that mimics the natural forage in the area, such as crawfish or minnows. By adapting your rigging, color, and retrieve to the specific conditions of stained, grassy, and tannic waters, you can increase your chances of catching fish in these challenging environments.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - Tie the line to the jig head eye using a Palomar knot to ensure maximum strength against heavy bass. *(judge: plausible)*
> - Select a jig head with a short shank to keep the grub close to the hook point for better hookups. *(judge: plausible)*
> - Use a weedless head with a wire guard when fishing around heavy timber or thick vegetation to reduce snags. *(judge: supported)*
> **Gear**
> - Choose a jig head weight between 1/16 and 1/4 ounce to match the grub size and current speed. *(judge: supported)*
> - A 6.5 to 7 foot rod with a fast action provides the necessary leverage to set hooks in thick lips. *(judge: plausible)*
> - Fluorocarbon line is preferred in clear water because its low visibility reduces the chance of spooking wary fish. *(judge: plausible)*
> **Retrieve**
> - Pause the retrieve for two to three seconds every ten feet to trigger reaction strikes from nearby bass. *(judge: plausible)*
> - Maintain constant rod tip pressure to feel the subtle taps that indicate a fish is holding the bait. *(judge: plausible)*
> - Slow the reel speed when the grub reaches the bottom to allow the tail to create maximum vibration. *(judge: plausible)*
> - Lift the rod tip slightly to make the grub hop, then let it fall back to the bottom to mimic a fleeing prey. *(judge: supported)*
> **Mistakes**
> - Reeling too fast causes the grub to lose its natural swimming motion and reduces its effectiveness significantly. *(judge: plausible)*
> - Failing to set the hook immediately after a strike often results in the grub being spat out by the bass. *(judge: plausible)*
> - Using a jig head that is too heavy for the grub size restricts the tail's movement and action. *(judge: plausible)*
> **Conditions**
> - Grubs excel in early spring when bass are moving into shallow cover to feed on emerging forage. *(judge: plausible)*
> - Clear water requires natural color grubs because bright colors can spook fish that are visually oriented. *(judge: plausible)*
> - Stained water benefits from high-contrast colors like chartreuse or black and blue to help fish locate the bait. *(judge: plausible)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Catalog baits for this technique (owned class, not yet inventoried)

- [[cat-gary-yamamoto-double-tail-hula-grub|Gary Yamamoto Double Tail Hula Grub]]

## Field protocols (AI-generated)

- [[proto-grub|Grub protocols]]

## Related techniques

- [[tech-paddle-tail-jig-head|Paddle-Tail on a Jig Head]]
- [[tech-tubes|Tube Baits]]
- [[tech-carolina-rig|Carolina Rig]]
- [[tech-creature-baits|Creature Baits]]

> [!attention]- Not found / dropped
> - north florida use (no source found)
> - regulations skipped by rule
> - wired2fish grub articles (403)
> - bassresource about-grubs (403)

> [!methodology-and-sources]- Sources
> - Bass Pro Shops 1Source: A Guide to Soft Baits That Bass Love: https://1source.basspro.com/news-tips/fishing-tackle/5090/guide-soft-baits-bass-love (quality: medium)
> - Bass Pro Shops 1Source: How to Fish a Twister Tail Grub for Bass: https://1source.basspro.com/news-tips/fishing-tackle/6223/how-fish-twister-tail-grub-bass (quality: medium)
> - Field & Stream: Carolina Rig Fishing for Bass: https://www.fieldandstream.com/stories/fishing/freshwater-fishing/carolina-rig-fishing-for-bass (quality: medium)
> - Bassmaster: Ike, Fishing grubs, part 1: https://develop.bassmaster.com/how-to/news/ike-fishing-grubs-part-1/ (quality: high)
> - Bassmaster: Ike, Fishing grubs, part 2: https://develop.bassmaster.com/how-to/news/ike-fishing-grubs-part-2/ (quality: high)
> - Outdoor Life: Carolina rig: https://www.outdoorlife.com/fishing/carolina-rig.md (quality: medium)
> - mysterytacklebox.com: https://mysterytacklebox.com/blogs/fish-tales/grub-fishing-101-catch-fish-grubs (quality: medium)
> - mysterytacklebox.com: https://mysterytacklebox.com/blogs/fish-tales/3-best-ways-rig-curly-tailed-grub (quality: medium)
> - www.tacklewarehouse.com: https://www.tacklewarehouse.com/bass-fishing/gear-guides/curly-tail-worm-patterns-techniques-for-bass-fishing.html (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-paddle-tail-jig-head|Paddle-Tail on a Jig Head]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-tubes|Tube Baits]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-creature-craw-small-baits|Creature, Craw and Small Baits]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

