---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/hard-baits
- fishing/bass
- fishing/lipless-crankbait
aliases:
- Lipless Crankbait / Rattle Trap
- rattle trap
- Rat-L-Trap
- lipless crank
- red eye shad
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-hard-baits]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-bladed-jig]]'
- '[[tech-squarebill-crankbait]]'
- '[[tech-shallow-crankbait]]'
technique_slug: lipless-crankbait
family: hard-baits
flagship: true
seasons:
- pre-spawn
- winter
clarities:
- stained
- muddy
- clear
depth_min_ft: 2
depth_max_ft: 10
cover:
- submerged-grass
- grass-edges
- points
- flats
- wood
forage:
- bluegill
- shad
target_species:
- largemouth bass
bait_classes:
- lipless
model_categories:
- lipless-crankbait
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 6
claim_count: 114
ai_claim_count: 13
source_count: 14
filter_season: pre-spawn
filter_clarity: stained
---
# Lipless Crankbait / Rattle Trap

> [!abstract] Overview
> A lipless crankbait is a sinking, rattling, vibrating bait fished by ripping it through and out of grass, yo-yoing it up from the bottom, or reeling it steadily. Sources stress its cold-water and pre-spawn strength, and that bites usually come as the bait pulls free of grass or falls back down.
> Part of [[moc-technique-hard-baits|the Hard Baits family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Lipless Crankbait / Rattle Trap]
[**Family**:: Hard Baits]
[**Baits-in-vault**:: 6]
[**Cited-claims**:: 114]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-winter|winter]]
> - water: stained, muddy, clear
> - depth: 2 to 10 ft
> - water temperature: 38 to None F
> - cover: submerged-grass, grass-edges, points, flats, wood
> - forage: bluegill, shad

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ○ spawn ○ post-spawn ○ summer ○    │
│               fall ● winter                                  │
│ Water         ○ tannic ● stained ● muddy ● clear             │
│ Cover         submerged-grass, grass-edges, points, flats,   │
│               wood                                           │
│ Forage        bluegill, shad                                 │
└──────────────────────────────────────────────────────────────┘

Depth (ft)  0    5    10   15   20
            |    |    |    |    |
            ··████████··········
            2 to 10 ft
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Lure bogs down in thick vegetation"| A0["Snap the rod tip sharply to rip the lure free and trigger a strike."]
  Q -->|"Fish are less active or not biting"| A1["Vary cadence or use a yo-yo retrieve to trigger reaction strikes."]
  Q -->|"Fishing in water two feet deep or less"| A2["Hold rod tip high and use a steady retrieve to avoid snagging."]
  Q -->|"Fishing over submerged vegetation sticking up"| A3["Reel at a steady pace to keep the bait running along the top."]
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

- Swapping treble hooks can help, especially on tournament day. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/lipless-crankbait-patterns-techniques.html)
- In heavy grass, Iaconelli removes the rear treble altogether. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2023/03/bass-fishing-with-lipless-crankbaits/)
- The belly hook is protected by the broad flat nose. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2023/03/bass-fishing-with-lipless-crankbaits/)
- Hybrid bladed trebles in clear water, feathered trebles in dirty water. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2023/03/bass-fishing-with-lipless-crankbaits/)
- Lipless crankbaits are distinct from other cranks because they sink and lack a bill or lip, allowing them to be fished at various depths. [fieldandstream.com](https://fieldandstream.com/stories/fishing/yo-yo-fishing-bass)
- Most anglers use short shank, extra wide gap treble hooks in the largest size the bait can accommodate without tangling. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- Removing the back hook allows anglers to fish lipless crankbaits around wood and heavy cover traditionally reserved for squarebill crankbaits. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- If a treble hook is removed, attaching a swivel and a willow blade to the hook hanger adds another element of attraction. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- Lipless crankbaits contain metal BBs inside that create noise to attract bass. [guidesly.com](https://guidesly.com/fishing/blog/how-to-leverage-lipless-crankbaits-to-catch-more-bass)
- Lipless crankbaits are internally weighted hard-bodied lures that sink when not being retrieved, unlike lipped crankbaits. [wildlifedepartment.com](https://wildlifedepartment.com/fishing/popular-lures/lipless-crankbaits)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Changing out your treble hooks can really help when fishing lipless crankbaits, especially when it's tournament day. (tacklewarehouse.com)
> - The key is to remove the back hook altogether. (blog.mikeiaconelli.com)
> - The belly hook is protected by the broad flat nose of these lures so you can get away with that. (blog.mikeiaconelli.com)
> - In clear water I use a VMC bladed hybrid model, and in dirty water I like a feathered treble. (blog.mikeiaconelli.com)
> - Lipless crankbaits are some of the most versatile bass fishing lures of all time, especially when it comes to hard baits. They differ from other crankbaits in two primary ways: First, they sink, where other cranks float. Second, they don’t have bills, or lips, hence the name lipless crankbait. (fieldandstream.com)
> - To increase overall performance, most anglers rely on short shank, extra wide gap (EWG) treble hooks in the largest size the bait can accommodate without them tangling. (tacklewarehouse.com)
> - When fishing around wood and heavy cover, removing the back hook allows anglers to utilize a lipless crankbait in areas that are traditionally reserved for a squarebill crankbait. (tacklewarehouse.com)
> - If you choose to remove one of your treble hooks, try attaching a swivel to the hook hanger and adding a willow blade for another element of attraction. (tacklewarehouse.com)
> - Lipless crankbaits are also sometimes called rattle baits because they contain metal BBs inside them and these make a loud noise when they move, thus, attracting bass more effectively. (guidesly.com)
> - Unlike lipped crankbaits that float when not being retrieved, lipless crankbaits are internally weighted and will sink when not being retrieved. (wildlifedepartment.com)

## Gear and specs

- Carry roughly three sizes: small, medium, large. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2023/03/bass-fishing-with-lipless-crankbaits/)
- Stiff, heavy rods lose fish. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2023/03/bass-fishing-with-lipless-crankbaits/)
- 30 lb braid is the ideal diameter for ripping. (30 lb) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/how-to-rip-lipless-crankbaits-using-braided-line)
- Chartreuse and green imitate bluegill and perch; red shines in spring. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2023/03/bass-fishing-with-lipless-crankbaits/)
- A hint of chartreuse helps in very dirty water. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/lipless-crankbait-patterns-techniques.html)
- The Rat-L-Trap is identified as one of the most popular lipless crankbaits for this technique. [fieldandstream.com](https://fieldandstream.com/stories/fishing/yo-yo-fishing-bass)
- A medium to medium-heavy baitcasting rod between seven and seven-foot-three inches is recommended for yo-yo fishing lipless crankbaits. (7 feet) [fieldandstream.com](https://fieldandstream.com/stories/fishing/yo-yo-fishing-bass)
- A fast baitcasting reel with a gear ratio of 7.5:1 or higher is ideal for quickly taking up line between pulls of the bait. (7.5:1 gear ratio) [fieldandstream.com](https://fieldandstream.com/stories/fishing/yo-yo-fishing-bass)
- Fluorocarbon line is preferred for this technique because it has low visibility and sinks, unlike braided or monofilament lines which float. [fieldandstream.com](https://fieldandstream.com/stories/fishing/yo-yo-fishing-bass)
- Lipless crankbaits in the half-ounce weight range are considered the most versatile options for yo-yo fishing. (0.5 ounce) [fieldandstream.com](https://fieldandstream.com/stories/fishing/yo-yo-fishing-bass)
- A composite or glass rod between 7'0" and 7'6" with medium to medium-heavy power is recommended. (7'0" to 7'6" length) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- The rod should have a moderate-fast to fast taper to absorb head shakes and prevent hook tears. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- Fluorocarbon line is ideal for bottom contact and open water due to its invisibility and low stretch. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- Line size should be between 8 and 20 pounds, with 12 pounds being the sweet spot for most cases. (8-20 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- Anglers often use a 7'2" to 7'6" graphite rod with medium-heavy to heavy action and moderate-fast to fast taper for lipless crankbaits. (7'2" to 7'6" length) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- Faster-tapered graphite rods provide more power to pop lures free from cover, whereas glass or composite rods tend to bind or lock up. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- Heavier 50- to 65-lb braided line is recommended for its strength and abrasion resistance when fishing submerged vegetation. (50-65 lb) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- A reel with a 7:1 gear ratio and decent line capacity is ideal for fishing lipless crankbaits slowly like a jig in fall or winter. (7:1 gear ratio) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- Use a medium-heavy baitcasting rod that is 7 feet long or longer to provide leverage for the yoyo and yank technique. (7 feet) [guidesly.com](https://guidesly.com/fishing/blog/how-to-leverage-lipless-crankbaits-to-catch-more-bass)
- Lures weighing 1/2 ounce or heavier are recommended for water deeper than 12 feet. (1/2 ounce) [wildlifedepartment.com](https://wildlifedepartment.com/fishing/popular-lures/lipless-crankbaits)
- Lures weighing 3/8 ounce or lighter are recommended for water less than 12 feet deep. (3/8 ounce) [wildlifedepartment.com](https://wildlifedepartment.com/fishing/popular-lures/lipless-crankbaits)
- The depth a crankbait dives is determined by the design of its plastic lip. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Fluorocarbon line in the 12 to 20 pound range is recommended for crankbaits in clear to stained water. (12-20 lb) [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Medium-heavy rods between 6 feet 10 inches and 7 feet 3 inches are suitable for moving baits like crankbaits. (6'10"-7'3" feet) [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - You can get away with carrying three or so basic sizes – small, medium and large. (blog.mikeiaconelli.com)
> - I promise you that if you use a stiff, heavy rod you will lose fish. (blog.mikeiaconelli.com)
> - While you can certainly use this technique with heavier braid, 30-pound braid is the perfect diameter for this technique. (mysterytacklebox.com)
> - I’ll use chartreuse and greens to imitate bluegill and perch. (blog.mikeiaconelli.com)
> - If the water clarity is really dirty, using a lipless crankbait with a hint of chartreuse can make all of the difference. (tacklewarehouse.com)
> - Yo yo fishing a lipless crankbait, also referred to as yo-yoing a trap (since a Rat-L-Trap is one of the most popular lipless crankbaits of all time), gets your bait deep enough that these fish can see it (fieldandstream.com)
> - A medium to medium-heavy baitcasting rod in the 7- to 7- foot, 3- inch range works best for yo yo fishing. (fieldandstream.com)
> - A fairly fast reel in a 7.5:1 gear ratio or higher works well for yo yo fishing a crank, as it will allow you to take up line quickly between pulls of the bait, and help you catch up to a bass if it hits the bait on the fall and takes off. (fieldandstream.com)
> - Fluorocarbon line is a must here, unless fishing over or around heavy cover. In most situations when yo yo fishing a trap, the low visibility of fluorocarbon line along with the fact that it sinks (where braided and monofilament lines float), makes fluoro the best selection for this technique. (fieldandstream.com)
> - Baits in the 1/2-ounce range are the most versatile. The more critical element is often selecting the right color and sound for the situation. (fieldandstream.com)
> - A composite or glass rod in the 7’0” to 7’6” range with a medium to medium-heavy power and moderate-fast to fast taper is a great place to start regardless of the current season. (tacklewarehouse.com)
> - This composition and taper will help compensate for the treble hooks on a lipless crankbait, absorbing head shakes and surges without tearing the hook points out of the fish’s mouth. (tacklewarehouse.com)
> - If you’re yo-yoing a lipless crankbait off the bottom, chucking and winding over large swaths of open water, or slow-rolling over main lake points, fluorocarbon’s invisibility and low stretch make it the ideal choice. (tacklewarehouse.com)
> - The size of your line will be dictated by the cover and size of your lipless crankbait, but something in the 8- to 20-lb range fits the bill, with 12 lb being the sweet spot in most cases. (tacklewarehouse.com)
> - Many anglers will switch to a graphite rod between 7’2” and 7’6” in length with a medium-heavy to heavy action and a moderate-fast to fast taper when the bite requires snapping your lipless crankbait out of vegetation. (tacklewarehouse.com)
> - A faster-tapered graphite rod offers more power when you are trying to pop a lure free, where a glass or composite rod often provides too much flex and has a higher tendency to bind or lock up in cover. (tacklewarehouse.com)
> - As submerged vegetation starts to take hold in your fishery, the strength and abrasion-resistance of heavier 50- to 65-lb braided line make it the clear choice for exploring developing vegetation. (tacklewarehouse.com)
> - A reel with a 7:1 gear ratio and a decent amount of line capacity is ideal, especially when you are fishing a lipless crankbait slowly like a jig in the fall or winter. (tacklewarehouse.com)
> - For the rod, any baitcasting medium-heavy rod that is 7 feet long (or longer) will help get that leverage needed for the yoyo-ing and yanking technique. (guidesly.com)
> - Lures 1/2 ounce and heavier work well in water deeper than 12 feet. (wildlifedepartment.com)
> - Lures 3/8th ounce and lighter work well in water less than 12 feet. (wildlifedepartment.com)
> - The design of the plastic lip determines how deep the lure dives, and anglers can adjust their choice of baits based on water depth. (myfwc.com)
> - Fluorocarbon (12–20 lb) for crankbaits, worms, and jigs in clear to stained water. (fishusa.com)
> - Topwater/Moving Baits: 6'10"–7'3" medium-heavy rods; 6.3–7.3:1 baitcasters or 3000-size spinning reels. (fishusa.com)

## Retrieve and presentation

- Yo-yo: cast, let it fall to the bottom on a semi-tight line. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/lipless-crankbait-patterns-techniques.html)
- Thicker grass needs a harder snap. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2023/03/bass-fishing-with-lipless-crankbaits/)
- Bass hit right after the bait rips free of grass. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/how-to-rip-lipless-crankbaits-using-braided-line)
- Ripping works best in less dense, clumpy grass in 7-10 ft. (7-10 ft) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/how-to-rip-lipless-crankbaits-using-braided-line)
- The retrieve involves dropping the rod tip to let the bait sink, popping it up, and reeling a few turns to repeat the vertical motion. [fieldandstream.com](https://fieldandstream.com/stories/fishing/yo-yo-fishing-bass)
- The lure moves up and down over the length of the cast, creating a vertical motion that triggers predatory responses in bass. [fieldandstream.com](https://fieldandstream.com/stories/fishing/yo-yo-fishing-bass)
- The bait rips a few feet up and towards the boat, then falls a few feet vertically before darting up again. [fieldandstream.com](https://fieldandstream.com/stories/fishing/yo-yo-fishing-bass)
- When fishing a lipless crankbait in water two feet deep or less, use a steady retrieve with the rod tip held high to avoid snagging on bottom debris. (2 feet) [fieldandstream.com](https://fieldandstream.com/stories/fishing/yo-yo-fishing-bass)
- Over submerged vegetation sticking up four feet below the surface, reel the bait at a steady pace to keep it running along the top of the grass. (4 feet) [fieldandstream.com](https://fieldandstream.com/stories/fishing/yo-yo-fishing-bass)
- Yo-yo fishing involves imparting a rhythmic cadence that causes the bait to rise and fall, with most bites occurring during the falling phase of the retrieve. [fieldandstream.com](https://fieldandstream.com/stories/fishing/yo-yo-fishing-bass)
- Internal rattles add sound to the lure's vibration and flash to draw strikes from bass. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- A basic effective retrieve involves casting toward the bank and reeling steadily. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- When fish are less active, anglers should vary cadence or use a yo-yo retrieve to trigger reactions. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- To yo-yo the lure, cast to the target, let it fall to the bottom on semi-tight line, lift the rod tip, reel up slack, and repeat. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- Most strikes on a yo-yo retrieve occur as the lure sinks back down to the bottom. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- Make contact with cover and snap the lure free with a sharp stroke of the rod tip to trigger aggressive reaction strikes. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- The no-stretch characteristics of braided line make it easier to clear hooks using a snatching style retrieve. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- An 8:1 gear ratio can be used when fish are more active or when using a yo-yo style retrieve to pick up line quickly. (8:1 gear ratio) [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- Lipless crankbaits are versatile for fishing at any depth because they sink. [guidesly.com](https://guidesly.com/fishing/blog/how-to-leverage-lipless-crankbaits-to-catch-more-bass)
- Cast the lipless crankbait and let it sink to the bottom before starting a slow retrieve. [guidesly.com](https://guidesly.com/fishing/blog/how-to-leverage-lipless-crankbaits-to-catch-more-bass)
- Perform a yoyo motion by retrieving for a few rotations, letting the bait sink, and repeating the cycle. [guidesly.com](https://guidesly.com/fishing/blog/how-to-leverage-lipless-crankbaits-to-catch-more-bass)
- Drag the bait across the bottom and then yank the rod upwards to mimic a darting shad or minnow. [guidesly.com](https://guidesly.com/fishing/blog/how-to-leverage-lipless-crankbaits-to-catch-more-bass)
- When a slight nibble is felt, crank the reel up as fast as possible to mimic a fleeing fish and trigger a harder bite. [guidesly.com](https://guidesly.com/fishing/blog/how-to-leverage-lipless-crankbaits-to-catch-more-bass)
- Controlling retrieve speed allows the angler to fish the lure at various depths within weed columns, with slower speeds targeting deeper weeds. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/3-ways-to-use-rattling-baits-to-catch-more-bass)
- Yo-yoing the lure off the bottom involves lifting the rod to raise the bait a foot or two and letting it fall on a semi-taut line. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/3-ways-to-use-rattling-baits-to-catch-more-bass)
- Strikes on the yo-yo retrieve usually occur as the lure falls, so anglers should watch for line movement to detect a bite. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/3-ways-to-use-rattling-baits-to-catch-more-bass)
- The fishing depth depends on the lure's weight, the fall time allowed, and the retrieve speed. [wildlifedepartment.com](https://wildlifedepartment.com/fishing/popular-lures/lipless-crankbaits)
- A steady retrieve is typically the most effective method for working the lure. [wildlifedepartment.com](https://wildlifedepartment.com/fishing/popular-lures/lipless-crankbaits)
- When fishing near schooling bait, cast beyond the school, use a fast retrieve, stop suddenly to let the lure sink, then crank it back up. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- A longer flipping rod allows for longer casts and enables faster, harder hook sets from a distance compared to shorter rods. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- The retrieve technique involves ticking the tops of vegetation rather than plowing through it to trigger strikes. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - When yo-yoing a lipless crankbait, make a cast to your target and let the lure fall to the bottom on a semi-tight line. (tacklewarehouse.com)
> - The thicker the grass, the harder the snap. (blog.mikeiaconelli.com)
> - Just be ready for a big bass to load up, because they almost always hit right after you rip it clean. (mysterytacklebox.com)
> - This is most effective in less dense grass, clumpy areas, and in deeper water (7-10 feet). (mysterytacklebox.com)
> - drop your rod tip towards the water’s surface while letting the bait fall a few seconds, and then pop your rod tip back up. Turn the reel handle a few times while dropping your rod tip and letting the bait fall again for a couple seconds. (fieldandstream.com)
> - Yo-yoing a lipless crankbait makes the lure go up in the water column and then fall back down during the retrieve. But where the toy does this in a purely vertical motion, in yo yo fishing, the up-down motion happens over the length of a cast, which can really trigger strikes. (fieldandstream.com)
> - As you repeat this process, your bait will rip a few feet up and towards the boat, and then fall a few feet vertically. Then dart up and towards the boat again, and fall again. (fieldandstream.com)
> - When fishing a lipless crankbait super shallow, say in 2 feet of water or less, a steady retrieve is your only option. You’ll basically hold your rod tip high in the air and burn the bait back to keep it from hanging on wood, grass, or other debris along the bottom. (fieldandstream.com)
> - When fishing over submerged vegetation that’s sticking up 4 feet below the surface, for instance, you’ll reel your lipless crankbait a little deeper at a fairly steady pace, right along the top of the grass. (fieldandstream.com)
> - Yo yo fishing is different because you’re purposely fishing it at different depths throughout the retrieve, and you’re imparting a certain cadence to it—a rhythmic rising and falling of the bait that bass will key in on. You’ll find when yo-yoing a trap that most of your bites come on the fall. (fieldandstream.com)
> - Rattling lipless crankbaits use internal rattles that add sound to their vibration and flash to draw strikes from bass. (tacklewarehouse.com)
> - The beauty of a lipless crankbait is that you can get bites by simply tying one on, putting the trolling motor down, and casting toward the bank with a steady retrieve. (tacklewarehouse.com)
> - But when the fish become less active, many anglers will vary their cadence or use a yo-yo style retrieve to get the fish to react. (tacklewarehouse.com)
> - When yo-yoing a lipless crankbait, make a cast to your target and let the lure fall to the bottom on a semi-tight line. Once your lure comes to rest on the bottom, lift your rod tip, reel up the slack you have created, let the lure fall back to the bottom, and repeat. (tacklewarehouse.com)
> - Typically, most strikes will occur as the lure sinks back down. (tacklewarehouse.com)
> - oftentimes the key to getting bites is to make contact with the cover and snap your lure free as it starts to hang up. The erratic movement produced by snapping the lure free with a sharp stroke of the rod tip is known to trigger aggressive reaction strikes. (tacklewarehouse.com)
> - The added power and no-stretch characteristics of braided line make it much easier to clear your hooks with this snatching style retrieve. (tacklewarehouse.com)
> - You can even jump up to an 8:1 gear ratio when fish become more active, or when using a yo-yo style retrieve to help pick up your line quickly and remain in contact with the crankbait. (tacklewarehouse.com)
> - Lastly, lipless crankbaits are more versatile as you can use them in any depth due to their sinking nature. (guidesly.com)
> - Just cast it out there and let the crankbait sink to the bottom. As soon as you feel the bait hitting the bottom, start retrieving slowly. (guidesly.com)
> - After a few rotations on your reel, let the bait sink then retrieve again. Do the pulling and falling motion (like a yoyo) several times (guidesly.com)
> - then try dragging the bait across the bottom then yank your rod upwards. These motions would help in making the lipless crankbait look like a shad or minnow darting to and fro across the water. (guidesly.com)
> - As soon as you feel a slight nibble, crank your reel up as fast as you can to mimic a fleeing fish. This will make the bass go after your bait and bite harder (guidesly.com)
> - By controlling the retrieve speed , you can run the lure at various depths of the weed columns. Slowing down the retrieve allows you to fish the lure over deeper weeds (mysterytacklebox.com)
> - After the lure settles to the bottom, slowly lift your rod so the rattle bait rises a foot or two and then let it fall again on a semi-taut line. (mysterytacklebox.com)
> - Strikes usually occur on the fall so watch for any line movement indicating a bite. (mysterytacklebox.com)
> - The depth at which they can be fished depends on the weight of the lure, fall time allowed when the lure hits the water and the speed at which the angler retrieves the lure. (wildlifedepartment.com)
> - A steady retrieve is typically the most effective way to work the lure, so be mindful of what depth you're fishing at when selecting lure size. (wildlifedepartment.com)
> - Additionally, if fishing near schooling bait, you can cast beyond them and use a fast retrieve followed by a sudden stop to let the lure sink down below the school and then crank it back up again. (myfwc.com)
> - The longer rod allows me to make longer casts than more conventional, shorter casting rods and the flipping stick enables me to set the hook faster and harder from a considerable distance. (myfwc.com)
> - The key is ticking the tops of the vegetation — don't plow through it. A deflection off grass or wood often triggers the strike. (fishusa.com)

## Common mistakes

- Using a stiff, heavy rod costs fish. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2023/03/bass-fishing-with-lipless-crankbaits/)
- Avoid using standard bait selections in high fishing pressure situations; use bright or loud baits in clear water and subtler baits in stained water when fish are pressured. [fieldandstream.com](https://fieldandstream.com/stories/fishing/yo-yo-fishing-bass)
- Dragging the bait across a vegetated bottom can cause it to pick up debris, which the yoyo technique helps clear. [guidesly.com](https://guidesly.com/fishing/blog/how-to-leverage-lipless-crankbaits-to-catch-more-bass)
- If the lure bogs down in vegetation, a quick snap of the rod is needed to rip it through the weeds and trigger strikes. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/3-ways-to-use-rattling-baits-to-catch-more-bass)
- Anglers should be ready to react when picking up retrieve speed, as bass often follow the lure before striking on the change. [wildlifedepartment.com](https://wildlifedepartment.com/fishing/popular-lures/lipless-crankbaits)
- After fishing pressure increases, anglers should change lure profile and presentation speed to maintain effectiveness. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- In clear, pressured water, anglers should downsize their bait to improve catch rates. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - I promise you that if you use a stiff, heavy rod you will lose fish. (blog.mikeiaconelli.com)
> - If there are a lot of other people fishing a lipless crankbait around you in clear water, don’t be afraid to use a bright and/or loud bait. And if the fish are highly pressured in stained water, sometimes a subtler bait will get more bites. (fieldandstream.com)
> - this technique will also help clear your crankbait of whatever debris it might have picked up from dragging it across a vegetated bottom. (guidesly.com)
> - if the rattle bait starts bogging down in the vegetation, a quick snap of the rod will rip the lure through the weeds to trigger strikes. (mysterytacklebox.com)
> - Always be ready when you pick up the retrieve speed. Oftentimes, bass will follow the steady retrieve and the lure's quick change in speed and depth triggers the strike. (wildlifedepartment.com)
> - Change lure profile and presentation speed after fishing pressure increases. (fishusa.com)
> - Downsize bait in clear, pressured water. (fishusa.com)

## Conditions: season, clarity, depth, temperature

- Shines in winter and pre-spawn. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2023/03/bass-fishing-with-lipless-crankbaits/)
- Effective when water is cold or warming up. [blog.mikeiaconelli.com](https://blog.mikeiaconelli.com/2023/03/bass-fishing-with-lipless-crankbaits/)
- Good in stained or murky water or with actively feeding fish. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/lipless-crankbait-patterns-techniques.html)
- This technique is effective for targeting bass that are suspended in open water or holding slightly deeper along the bottom. [fieldandstream.com](https://fieldandstream.com/stories/fishing/yo-yo-fishing-bass)
- This technique is effective for fish suspended in open water at any depth or on the bottom in water deeper than five feet. (5 feet) [fieldandstream.com](https://fieldandstream.com/stories/fishing/yo-yo-fishing-bass)
- The technique works in clear to stained water but becomes less effective in especially muddy conditions. [fieldandstream.com](https://fieldandstream.com/stories/fishing/yo-yo-fishing-bass)
- In clear water, anglers should select natural colors and subtler sounds, while stained water requires baits with flash, bright colors, and aggressive sounds. [fieldandstream.com](https://fieldandstream.com/stories/fishing/yo-yo-fishing-bass)
- This technique allows anglers to target fish at all depths, in various water clarities, and in virtually any type of cover. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- In fall and winter, fish move to deeper water, requiring a very slow retrieve to keep getting bites. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- Lipless crankbaits are effective for locating bass in grassy cover during warmer spring and summer months. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- Lipless crankbaits with a hint of chartreuse are recommended for use in very dirty water conditions. [tacklewarehouse.com](https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html)
- The flat shape of the lure allows it to maneuver easily along underwater vegetation. [guidesly.com](https://guidesly.com/fishing/blog/how-to-leverage-lipless-crankbaits-to-catch-more-bass)
- Bass are more active during warmer seasons and feed sparingly in winter, hunting mainly at midday. [guidesly.com](https://guidesly.com/fishing/blog/how-to-leverage-lipless-crankbaits-to-catch-more-bass)
- Bass are typically found near or within cover such as stumps, docks, fallen trees, brush piles, and vegetation. [guidesly.com](https://guidesly.com/fishing/blog/how-to-leverage-lipless-crankbaits-to-catch-more-bass)
- Lipless crankbaits effectively mimic shad and minnows due to their tight wiggle action. [guidesly.com](https://guidesly.com/fishing/blog/how-to-leverage-lipless-crankbaits-to-catch-more-bass)
- Ripping weeds with a lipless crankbait is most effective during spring and fall when bass congregate on weedy flats. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/3-ways-to-use-rattling-baits-to-catch-more-bass)
- The yo-yo technique is effective for catching inactive bass throughout winter and early spring when water temperatures are cold. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/3-ways-to-use-rattling-baits-to-catch-more-bass)
- Red and black crawfish patterns are effective in clay stained waters for largemouth bass. [wildlifedepartment.com](https://wildlifedepartment.com/fishing/popular-lures/lipless-crankbaits)
- White, pearl, silver, gold, and chartreuse colors work well for temperate bass species like striped and white bass. [wildlifedepartment.com](https://wildlifedepartment.com/fishing/popular-lures/lipless-crankbaits)
- The lure bounces off logs and rocks to trigger reactionary bites from predatory fish. [wildlifedepartment.com](https://wildlifedepartment.com/fishing/popular-lures/lipless-crankbaits)
- Lipless crankbaits perform well in open water for targeting schooling predatory fish. [wildlifedepartment.com](https://wildlifedepartment.com/fishing/popular-lures/lipless-crankbaits)
- Light line is often necessary to attract bass when fishing crankbaits in clear water. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)
- White, shad, firetiger, and crayfish are popular color choices for crankbaits. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Crankbaits are effective when fished along the edges of hydrilla vegetation in deeper water. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Lipless crankbaits are effective for catching bass around deeper hydrilla edges and holes in Lake Toho. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Crankbaits work well near rocky points in lakes with abundant vegetation and hard structure. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- Lipless cranks are recommended for covering flats during pre-spawn, post-spawn, and fall bait migrations. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Shad patterns are suggested for clear water, while chartreuse and white are preferred in stained water. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Lipless cranks are effective along grass lines during the pre-spawn period in southern Florida from January to February. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- In stained water, anglers should use chartreuse, black/blue, and vibration-heavy baits to attract bass. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- In muddy water, anglers should slow down, use bulkier baits, and focus on heavy cover close to shore. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- During pre-front weather conditions, bass feed aggressively and respond well to moving baits used to cover water. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- In clear water, anglers should downsize line, use natural bait colors, and apply finesse presentations. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- When wind is present, anglers should fish wind-blown points and grass edges where bait is pushed in. [fishusa.com](https://www.fishusa.com/learn/florida-bass-fishing/)
- Lipless cranks are effective in October when wind-blown eelgrass lanes and points attract bass. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Lipless cranks work well in November on outside grass lines as bass move toward the channel. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Lipless cranks are suitable for use in cooler months when targeting grass reaction bites. [fishusa.com](https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/)
- Lipless crankbaits are effective for targeting reaction strikes along deep edges or submerged grass. [bassonline.com](https://bassonline.com/st-johns-river-fishing-tips/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - It’s during the winter and pre-spawn when it really shines, though. (blog.mikeiaconelli.com)
> - When the water is cold, or cold but warming up, a lipless crankbait is an absolute killer. (blog.mikeiaconelli.com)
> - They are a good choice in stained or murky water or when fish are actively feeding. (tacklewarehouse.com)
> - If you’re trying to temp bass suspended in open water or holding a little deeper along the bottom, try yo yo fishing a lipless crankbait (fieldandstream.com)
> - This is a great technique to use on fish that are either suspended in open water at nearly any depth, or are on the bottom in more than 5 feet of water. (fieldandstream.com)
> - And it can be used in clear to stained water, though it becomes less effective in especially muddy water. (fieldandstream.com)
> - The clearer the water, the more you’ll want a natural color or subtler sound. The more stain there is in the water, the more you should look for a bait with some flash or bright colors and a more aggressive sound. (fieldandstream.com)
> - it allows anglers to target fish at all depths, in various kinds of water clarity, and in virtually any type of cover. (tacklewarehouse.com)
> - As water temperatures begin to drop in the fall and winter months, many fish will move out into deeper water, and you may have to slow things way down to keep getting bites. (tacklewarehouse.com)
> - During the warmer spring and summer months, lipless crankbaits can be a great tool for locating and drawing strikes from bass sheltering in grassy cover. (tacklewarehouse.com)
> - If the water clarity is really dirty, using a lipless crankbait with a hint of chartreuse can make all of the difference (tacklewarehouse.com)
> - Furthermore, the flat shape of lipless crankbaits makes it easier for anglers to maneuver the bait along underwater vegetation, which, as earlier mentioned, is the fish’s preferred habitat. (guidesly.com)
> - The answer to the first one is pretty straightforward as bass, like most freshwater fish, tend to be more active most of the day during warmer seasons. Yes, you can still go bass fishing in the wintertime but they’d feed sparingly and would actively hunt on midday when the sun is over your head. (guidesly.com)
> - As for the second one, the short answer you would always hear among experienced bass fishers would be near or within cover or structure. This means you can find them near or on stumps, docks, fallen trees, brush piles, and vegetation at the bottom of the lake. (guidesly.com)
> - That’s because lipless crankbaits can imitate shad and minnow a lot more convincingly as its flat shape allows the lure to wiggle tightly, thus looking more like a fleeing fish as compared to the fatter lipped one’s wider wobbly motions. (guidesly.com)
> - During spring and fall, bass congregate on weedy flats where a lipless crankbait really shines for its ability to tear through the vegetation. (mysterytacklebox.com)
> - Hopping lipless crankbaits off the bottom in a yo-yoing fashion is an effective way to catch inactive bass throughout the winter and early spring when the water is cold. (mysterytacklebox.com)
> - Lures in red and black crawfish patterns are tried and true in clay stained waters across the state, especially for largemouth bass. (wildlifedepartment.com)
> - White, pearl, silver, gold and chartreuse are great colors for the state's temperate bass species (striped, hybrid striped and white bass). (wildlifedepartment.com)
> - The lure will bounce off of logs and rocks, triggering reactionary bites from predatory fish. (wildlifedepartment.com)
> - Lipless crankbaits also perform well in open water for schooling predatory fish. (wildlifedepartment.com)
> - In clear water, you’ll often need light line to attract bass when crankbait fishing. (myfwc.com)
> - Popular colors are white, shad, firetiger (green striped with orange underside) and crayfish. (myfwc.com)
> - When fishing deeper water, live shiners or crankbaits fished along the edges of hydrilla should also produce bites. (myfwc.com)
> - Anglers typically do well on Toho fishing offshore hydrilla edges and deeper holes within the hydrilla. Lipless crankbaits, speed worms, and vibrating jigs are popular choices around the deeper hydrilla. (myfwc.com)
> - Working a frog through the vegetated coves or fishing crankbaits and jerkbaits near rocky points can produce bites from Florida Bass throughout the lake. (myfwc.com)
> - When: Pre-spawn, post-spawn, and fall bait migrations. How: Medium-diving crankbaits for submerged grass edges, lipless cranks for covering flats, and spinnerbaits when water is stained. (fishusa.com)
> - Colors: Shad patterns in clear water; chartreuse/white in stained water. (fishusa.com)
> - January–February: Pre-spawn begins in southern Florida; flip isolated pads and fish lipless cranks along grass lines. (fishusa.com)
> - Stained: Use chartreuse, black/blue, and vibration-heavy baits. (fishusa.com)
> - Muddy: Slow down, use bulkier baits, and focus on heavy cover close to shore. (fishusa.com)
> - Pre-front: Bass feed aggressively; use moving baits to cover water. (fishusa.com)
> - Clear: Downsize line, use natural bait colors, and apply finesse presentations. (fishusa.com)
> - Wind: Fish wind-blown points and grass edges where bait is pushed in. (fishusa.com)
> - October: Peak fall feed. Wind-blown eelgrass lanes and points light up with chatterbaits and lipless cranks . (fishusa.com)
> - November: Bass slide back toward the channel. Jerkbaits and lipless cranks on outside grass lines, jigs on hard breaks. (fishusa.com)
> - Lipless cranks and flat-sided cranks in cooler months; chatterbaits and swim jigs when hydrilla and eelgrass top out. (fishusa.com)
> - Lipless crankbaits run deep edges or submerged grass for reaction strikes, following the lead of recent Bassmaster Elite Series champions. (bassonline.com)

## Florida notes

- FWC says Lake Panasoffkee anglers do well in and around submersed vegetation with lipless crankbaits, speed worms and vibrating jigs. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- FWC lists lipless crankbaits among popular choices around deeper hydrilla on Lake Tohopekaliga. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/)
- FWC Orlando report: a lipless or shallow-running crankbait ticking the tops of submerged vegetation is a good way to check for active fish. [myfwc.com](https://myfwc.com/fishing/freshwater/sites-forecasts/fish-orlando/)
- The excerpt discusses bass fishing patterns and techniques specifically in the context of Florida waters. [myfwc.com](https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Anglers normally do well in and around submersed vegetation using lipless crankbaits, speed worms, and vibrating jigs. (myfwc.com)
> - Lipless crankbaits, speed worms, and vibrating jigs are popular choices around the deeper hydrilla. (myfwc.com)
> - A lipless or shallow running crankbait fished so that it hits the tops of the submerged vegetation is a good method to check for active fish. (myfwc.com)
> - In the springtime in Florida bass fishing patterns are heavily dictated by the weather. (myfwc.com)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The lipless crankbait operates on a principle of sinking and vibration, distinct from lipped cranks that rely on a bill for depth control. Because it lacks a lip, the lure sinks when you stop reeling, allowing you to target specific depths from two to ten feet without changing tackle. Inside the hard body, metal BBs create a rattle that cuts through stained or muddy water, while the tight wiggle mimics the erratic movement of a shad or minnow. This combination of sound and flash acts as a beacon for bass holding near submerged grass, points, or wood, especially when water temperatures hover around thirty-eight degrees or during the pre-spawn period. The bait’s flat profile helps it maneuver along underwater vegetation, making it effective in areas where other lures might get tangled or spook fish.
>
> Bass often strike during the transition moments of the retrieve, specifically when the lure rips free of grass or falls back down. This reaction is triggered by the sudden change in movement and the burst of vibration that signals a fleeing prey item. In colder water, when bass are less active, the yo-yo technique becomes particularly effective. By letting the bait sink to the bottom on a semi-tight line and then lifting the rod tip, you create a vertical motion that provokes predatory responses. The internal rattle adds an auditory cue that draws strikes even when visibility is low, making the bait a strong choice for targeting fish that are suspended in open water or holding slightly deeper along the bottom.
>
> The presentation relies on the bait’s ability to imitate natural forage like bluegill and shad, which are common food sources for bass in these environments. The vibration and flash are key to attracting attention, particularly in stained or murky conditions where visual cues are diminished. In clear water, however, the bait’s action still triggers strikes, but the color and sound may need to be subtler to avoid spooking wary fish. The lipless crankbait’s versatility allows it to be fished at various depths, from just above the bottom to suspended in the water column, making it a reliable tool for locating active bass in a wide range of scenarios.
>
> The effectiveness of the bait is also tied to the angler’s ability to control the retrieve speed and cadence. A steady retrieve keeps the lure in the strike zone, while a yo-yo motion can trigger reaction strikes from inactive fish. The bait’s design, with its internal weighting and rattle, ensures that it maintains its action even during pauses, allowing it to continue attracting attention. This makes it a strong choice for targeting bass that are holding near cover, such as stumps, docks, or brush piles, where they are waiting for an easy meal.
>
> ### Building the setup
>
> Rigging a lipless crankbait involves selecting the right hooks and line to match the conditions and the bait’s size. Most anglers use short shank, extra wide gap treble hooks in the largest size the bait can accommodate without tangling. In heavy grass, removing the rear treble hook can help reduce snags, while in clear water, hybrid bladed trebles provide better penetration. For dirty water, feathered trebles are often preferred to reduce visibility and improve hook sets. The belly hook is protected by the broad flat nose of the bait, which helps prevent tangling and ensures a secure hook-up. If you remove the back hook, attaching a swivel and a willow blade to the hook hanger can add another element of attraction, enhancing the bait’s flash and vibration.
>
> The choice of line is critical for the performance of the lipless crankbait. Fluorocarbon line is preferred for this technique because it has low visibility and sinks, unlike braided or monofilament lines which float. A line size between eight and twenty pounds is recommended, with twelve pounds being the sweet spot for most cases. In clear water, a lighter line in the eight to twelve pound range can help reduce visibility and improve hook sets, while in stained or muddy water, a heavier line in the twelve to twenty pound range provides the strength needed to fight fish and clear cover. The no-stretch characteristics of braided line can also be beneficial for clearing hooks using a snatching style retrieve, but fluorocarbon is generally the better choice for this technique.
>
> To check that the bait runs true, cast it into open water and observe its action. The lure should maintain a steady, tight wiggle as it sinks, with no excessive wobble or rolling. If the bait runs off-line, adjust the hooks or the line tie to correct the issue. A Palomar knot is a reliable choice for tying the line to the eyelet, as it maintains full strength and reduces the risk of breakage. Sharp, high-carbon steel trebles ensure penetration through thick lips during aggressive strikes, which is essential for hooking up with bass that are holding near cover. The internal rattle chamber creates vibration that triggers bass strikes in low-visibility water, so ensure that the rattle is functioning properly by listening for the sound as the bait moves through the water.
>
> The weight of the bait is also a key factor in the setup. Lipless crankbaits in the half-ounce weight range are considered the most versatile options for yo-yo fishing, while lures weighing three-eighths ounce or lighter are recommended for water less than twelve feet deep. For water deeper than twelve feet, lures weighing half an ounce or heavier are preferred. The weight of the bait affects its sink rate and depth control, so choose a weight that matches the depth you are targeting. By selecting the right hooks, line, and weight, you can create a setup that is well-suited to the conditions and the behavior of the bass you are targeting.
>
> ### Choosing the gear
>
> Selecting the right rod is the first step in managing the violent nature of this presentation. A composite or glass rod between seven and seven-foot-six inches with medium to medium-heavy power offers the necessary flexibility to absorb head shakes without tearing hooks. This moderate-fast to fast taper prevents the sudden lock-up that occurs with stiffer graphite options, allowing you to leverage the bait out of heavy cover. If you prefer a graphite setup, a faster taper between seven-foot-two and seven-foot-six inches provides the raw power needed to pop lures free from submerged vegetation. The key is avoiding stiff, heavy rods, as they cost fish by failing to flex under the load of a thrashing bass. This balance ensures that your hook sets remain firm while still protecting the connection during the initial burst of energy.
>
> The reel choice dictates how quickly you can manipulate the lure’s vertical path. A fast baitcasting reel with a gear ratio of 7.5:1 or higher is ideal for rapidly taking up line between pulls of the bait. This speed allows you to execute the yo-yo motion effectively, creating the rhythmic cadence that triggers predatory responses. When fish are more active, an 8:1 gear ratio helps you pick up line quickly to maintain that vertical motion. The line capacity should be sufficient to handle the drag required for ripping through dense grass. This setup ensures that every movement of the rod tip translates directly into a sharp, erratic movement of the lure, which is essential for provoking reaction strikes from suspended bass.
>
> Line selection balances visibility, stretch, and abrasion resistance. Fluorocarbon is preferred for its low visibility and sinking nature, which keeps the bait moving naturally in the water column. For clear to stained water, a line size between 12 and 20 pounds is recommended, with 12 pounds often being the sweet spot. In muddy conditions, a hint of chartreuse in the lure color helps, but the line itself should remain subtle. For heavy vegetation, heavier 50- to 65-lb braided line is recommended for its strength and abrasion resistance. The no-stretch characteristics of braided line make it easier to clear hooks using a snatching style retrieve. This choice directly impacts your ability to feel a slight nibble and crank the reel up as fast as possible to mimic a fleeing fish.
>
> Weight selection determines the depth and speed at which the bait operates. Lipless crankbaits in the half-ounce weight range are considered the most versatile options for yo-yo fishing. For water deeper than twelve feet, lures weighing one-half ounce or heavier are recommended to maintain contact with the bottom. In shallower water, less than twelve feet deep, lures weighing three-eighths ounce or lighter are better suited. This internal weighting allows the bait to sink when not being retrieved, unlike lipped crankbaits. By adjusting the weight, you control the fall time and the depth at which the bait runs, ensuring it stays in the strike zone where bass are holding. This precision in depth control is critical for targeting fish that are suspended in open water or holding slightly deeper along the bottom.
>
> ### Working the bait
>
> The lipless crankbait’s lack of a bill allows it to sink vertically, giving you precise control over depth through fall time and retrieve speed. For a steady presentation, cast toward the bank and reel at a consistent pace, keeping the rod tip high to avoid bottom debris in water two feet deep or less. When targeting suspended fish or deeper zones, let the lure drop to the bottom on a semi-tight line before initiating a yo-yo motion. Lift the rod tip to raise the bait a foot or two, reel up the slack, and repeat the cycle. This vertical movement triggers predatory responses, with most strikes occurring as the lure falls back down. Watch for subtle line movement or a sudden heavy thud, as bass often follow the bait before committing on the change in motion.
>
> Cadence variations are key when fish are less active. A rhythmic yo-yo retrieve, involving a few turns of the reel followed by a pause to let the bait sink, provokes reaction strikes from inactive bass. If the lure bogs down in vegetation, a sharp snap of the rod tip rips it free, mimicking a fleeing shad or minnow. Thicker grass requires a harder snap to clear the hook. In clear, pressured water, downsize your bait and use subtler sounds, while stained water benefits from flash and aggressive vibration. The internal rattles add sound to the lure's vibration, drawing strikes from bass in low-visibility conditions.
>
> Hook setting requires a firm, immediate response. When a slight nibble is felt, crank the reel up as fast as possible to mimic a fleeing fish and trigger a harder bite. A moderate-fast to fast taper rod absorbs head shakes and prevents hook tears, while a faster-tapered graphite rod provides the power to pop lures free from cover. Avoid stiff, heavy rods that cost fish. Use a 7.5:1 or higher gear ratio to quickly take up line between pulls, or an 8:1 ratio for active fish. Feeling a sudden heavy thud on the line indicates a solid hook-up, so react instantly. Pausing briefly after a rip lets the bait settle back into the cover, but if you feel resistance, lift the rod tip and set the hook firmly to ensure penetration through thick lips.
>
> ### Reading conditions
>
> This technique shines in winter and pre-spawn, when bass feed sparingly and hunt mainly at midday. In cold water, ranging from 38 degrees and above, the yo-yo technique is effective for catching inactive bass throughout winter and early spring. As water warms up, bass become more active, and the lure’s tight wiggle action mimics shad and minnows effectively. In fall and winter, fish move to deeper water, requiring a very slow retrieve to keep getting bites. The depth you fish depends on the lure's weight, the fall time allowed, and the retrieve speed. Lures weighing 3/8 ounce or lighter are recommended for water less than 12 feet deep, while half-ounce weights suit deeper zones.
>
> Water clarity dictates your color and sound choices. In clear water, select natural colors and subtler sounds to avoid spooking wary fish. Light line, between 8 and 20 pounds, is often necessary to attract bass in these conditions. Stained or murky water requires baits with flash, bright colors, and aggressive sounds. A hint of chartreuse helps in very dirty water, while red and black crawfish patterns work well in clay stained waters. The internal rattle chamber creates vibration that triggers bass strikes in low-visibility water, making the lure effective even when visibility is poor. In clear, pressured water, downsize your bait and use hybrid bladed trebles, while dirty water benefits from feathered trebles.
>
> Wind and light influence where bass hold. Bass are typically found near or within cover such as stumps, docks, fallen trees, brush piles, and vegetation. In clear water, anglers should select natural colors and subtler sounds, while stained water requires baits with flash, bright colors, and aggressive sounds. The flat shape of the lure allows it to maneuver easily along underwater vegetation. In fall and winter, fish move to deeper water, requiring a very slow retrieve to keep getting bites. The technique works in clear to stained water but becomes less effective in especially muddy conditions. Adjust your retrieve speed to match the bass's activity level, using a yo-yo retrieve to trigger reactions when they are less active.
>
> ### Mistakes and fixes
>
> One of the most frequent errors involves using a rod that is too stiff and heavy for the application. When you pull a lipless crankbait out of heavy cover with a rigid graphite stick, the lack of flex often causes the hook to tear out of the bass’s mouth during the initial snap. The fish feels the sudden, unyielding force and shakes its head, breaking the connection before you can secure the catch. To correct this, switch to a composite or glass rod with a moderate-fast to fast taper. This type of rod absorbs the head shakes while still providing enough power to pop the lure free from vegetation. You will notice the difference immediately as the rod bends under load, keeping the hook buried in the jaw rather than ripping it free.
>
> Another common issue is failing to adjust your retrieve speed when the bait bogs down in thick grass. If you simply keep reeling at a steady pace, the lure will drag debris and struggle to move, which can spook nearby fish or result in a tangled mess. The solution is to make contact with the cover and then execute a sharp, quick stroke of the rod tip. This snapping motion rips the bait free and triggers aggressive reaction strikes, as bass often hit right after the lure pulls away from the weeds. If the lure still gets stuck, a quick snap is necessary to clear it, ensuring you maintain the rhythm that triggers predatory responses.
>
> Line choice also plays a critical role in these mistakes. Using standard braided line in clear water can be too visible, causing wary bass to ignore the bait. Furthermore, if you are fishing in very dirty water and using a subtle color, you may not get the attention you need. The fix is to match your line and lure to the conditions. In clear water, use fluorocarbon for its low visibility and select natural colors. In stained or muddy water, a hint of chartreuse or red helps the bait stand out, while a heavier braid provides the abrasion resistance needed for heavy cover. This adjustment ensures the bait is both seen and strong enough to handle the fight.
>
> ### Adjusting when it is not working
>
> When the bites stop coming, the first adjustment should be the speed of your retrieve. If you are fishing in cold water or during the pre-spawn period, bass are often less active and require a slower presentation to trigger a strike. Try slowing your reel down to keep the bait in the strike zone longer. If the fish are suspended in open water, a steady retrieve might be too fast, causing them to follow the lure without committing. By reducing the speed, you allow the internal rattles to create more vibration and give the bass time to react to the tight wiggle action. This change often turns a following fish into a striking one.
>
> If speed adjustments do not yield results, change the size of your bait. In clear, pressured water, downsizing your lure can improve catch rates significantly. A smaller profile is less intimidating to wary bass that have seen many lures. Conversely, if you are fishing in stained or muddy water, a larger bait with more flash and noise can help attract attention from a distance. The internal rattle chamber creates vibration that triggers strikes in low-visibility water, so a larger bait amplifies this effect. Adjusting the size ensures the bait matches the visual and acoustic preferences of the fish in that specific environment.
>
> Next, consider the color of your lure. In clear water, select natural colors that imitate bluegill or shad, as these are less likely to spook wary fish. In stained or tannic water, bright colors like chartreuse or red shine and help the bait stand out. If you are fishing in very dirty water, a hint of chartreuse is particularly effective. Changing the color is a quick way to adapt to the water clarity and ensure the bait is visible to the bass. This step is crucial because the wrong color can make the bait invisible or too obvious, depending on the conditions.
>
> Finally, if the previous changes have not worked, adjust your location. Move from open water to the edges of grass or near wood, where bass are typically holding. The flat shape of the lure allows it to maneuver easily along underwater vegetation, making these areas prime spots for reaction strikes. By targeting these specific structures, you increase your chances of finding active fish that are ready to feed. This sequence of changes ensures you are covering all bases, from presentation to location, to maximize your success.
>
> ### Adapting it to stained, grassy and tannic waters
>
> Fishing in stained or tannic water presents a unique challenge because visibility is reduced, and bass rely more on vibration and sound than sight. In these conditions, the internal rattles of a lipless crankbait become essential. The metal BBs inside the lure create noise that attracts bass from a distance, even when they cannot see the bait clearly. To maximize this effect, choose a lure with a loud rattle and a bright color, such as chartreuse or red. These colors shine in the low-visibility water, making the bait more visible to the bass. The combination of noise and flash creates a strong sensory stimulus that triggers aggressive strikes.
>
> Grass edges and wood are ideal targets in stained water because they provide structure for ambush. Bass often hold near or within cover such as stumps, docks, fallen trees, and vegetation, waiting for prey to pass by. The flat shape of a lipless crankbait allows it to maneuver easily along these underwater structures, making it perfect for fishing around wood and heavy cover. When fishing near grass edges, use a steady retrieve to keep the bait running along the top of the grass. This technique ticks the tops of the vegetation, triggering strikes from bass that are hiding in the weeds. If the bait gets stuck, a sharp snap of the rod tip will rip it free and provoke a reaction strike.
>
> In tannic water, which is often tea-colored due to decaying vegetation, the water clarity is low, and bass are less likely to be spooked by a bright, noisy bait. This makes lipless crankbaits an excellent choice for these conditions. The vibration and flash of the lure stand out against the dark, stained background, making it easier for bass to locate and strike. Additionally, the sinking nature of the bait allows you to fish it at various depths, targeting bass that are holding slightly deeper along the bottom. By adapting your color, noise, and retrieve to the stained, grassy, and tannic conditions, you can effectively target bass that are otherwise difficult to catch in clear water.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - The internal rattle chamber creates vibration that triggers bass strikes in low-visibility water. *(judge: plausible)*
> - Using a Palomar knot secures the line to the eyelet while maintaining full strength. *(judge: plausible)*
> - Sharp, high-carbon steel trebles ensure penetration through thick lips during aggressive strikes. *(judge: plausible)*
> **Retrieve**
> - Rapid reel speed mimics a fleeing baitfish, provoking reaction strikes from nearby predators. *(judge: plausible)*
> - Slowing the reel slightly helps the bait stay in the strike zone longer. *(judge: plausible)*
> - Feeling a sudden heavy thud on the line indicates a solid hook-up. *(judge: plausible)*
> - Pausing briefly after a rip lets the bait settle back into the cover. *(judge: plausible)*
> **Mistakes**
> - Reeling too slowly allows the bait to sink below the target depth. *(judge: plausible)*
> - Failing to set the hook firmly results in missed opportunities on tough mouths. *(judge: plausible)*
> - Using a light line increases the risk of breakage during heavy fights. *(judge: plausible)*
> **Conditions**
> - Clear water requires subtle color choices to avoid spooking wary fish. *(judge: plausible)*
> - Warm spring water boosts bass metabolism, making them more aggressive toward moving lures. *(judge: supported)*
> - Dense submerged vegetation provides ideal ambush points for these vibration-producing baits. *(judge: supported)*

## Baits for this technique in my vault

- [[13-fishing-magic-man-m65|13 Fishing Magic Man 65]] x3 (Lipless Crankbaits)
- [[6th-sense-quake|6th Sense Quake Lipless Crankbait]] x30 (Lipless Crankbaits)
- [[bill-lewis-rat-l-trap|Bill Lewis Rat-L-Trap]] x2 (Lipless Crankbaits)
- [[lucky-craft-lv-500|Lucky Craft LV-500 Max]] x8 (Lipless Crankbaits)
- [[strike-king-red-eyed-shad|Strike King Red Eyed Shad]] x21 (Lipless Crankbaits)
- [[strike-king-red-eyed-shad-2tap|Strike King Red Eyed Shad 2-TAP]] x7 (Lipless Crankbaits)

## Waters with matching cited cover

- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: grass-edges, submerged-grass, wood)
- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: grass-edges, submerged-grass, wood)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: grass-edges, submerged-grass, wood)
- [[loc-rodman-reservoir|Rodman Reservoir and the Ocklawaha River]] (cited cover: grass-edges, submerged-grass, wood)
- [[loc-black-creek|Black Creek]] (cited cover: grass-edges, submerged-grass)
- [[loc-doctors-lake|Doctors Lake]] (cited cover: grass-edges, submerged-grass)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: grass-edges, submerged-grass)
- [[loc-lake-george|Lake George]] (cited cover: grass-edges, submerged-grass)

## Field protocols (AI-generated)

- [[proto-lipless-crankbait|Lipless Crankbait protocols]]
- [[proto-ripping-from-grass|Ripping from Grass protocols]]
- [[proto-burning|Burning a Crankbait protocols]]
- [[proto-slow-rolling|Slow Rolling protocols]]
- [[proto-crankbait-color-tannic|Crankbait Color in Tannic Water protocols]]
- [[proto-search-bait-rotation|Search Bait Rotation protocols]]
- [[proto-reaction-strikes|Reaction Strike Triggers protocols]]
- [[proto-hydrilla-eelgrass|Submerged Grass Playbook protocols]]

## Related techniques

- [[tech-bladed-jig|Bladed Jig (ChatterBait)]]
- [[tech-squarebill-crankbait|Squarebill Crankbait]]
- [[tech-shallow-crankbait|Shallow Crankbait]]
- [[tech-mid-depth-crankbait|Mid-Depth Crankbait]]
- [[tech-deep-diving-crankbait|Deep-Diving Crankbait]]
- [[tech-spinnerbait|Spinnerbait (Slow-Roll and Burn)]]
- [[tech-suspending-jerkbait|Suspending Jerkbait]]

> [!attention]- Not found / dropped
> - burning / fast straight retrieve specifics
> - North Florida-specific lipless use (hydrilla, tannic water, Lake George)
> - summer/fall use
> - rod length/power numbers
> - retrieve cadence numbers for yo-yo
> - Lake George / Rodman / St. Johns specific lipless reports
> - UF/IFAS edis technique content
> - Florida tannic-water lipless tips

> [!methodology-and-sources]- Sources
> - Tackle Warehouse: Lipless crankbait patterns & techniques: https://www.tacklewarehouse.com/bass-fishing/lipless-crankbait-patterns-techniques.html (quality: high)
> - Mike Iaconelli blog: Bass fishing with lipless crankbaits: https://blog.mikeiaconelli.com/2023/03/bass-fishing-with-lipless-crankbaits/ (quality: medium)
> - Mystery Tackle Box: Rip lipless crankbaits with braid: https://mysterytacklebox.com/blogs/fish-tales/how-to-rip-lipless-crankbaits-using-braided-line (quality: low)
> - FWC - Black Bass fishing sites and forecasts: https://myfwc.com/fishing/freshwater/sites-forecasts/black-bass/ (quality: high)
> - FWC - Fish Orlando: https://myfwc.com/fishing/freshwater/sites-forecasts/fish-orlando/ (quality: high)
> - fieldandstream.com: https://fieldandstream.com/stories/fishing/yo-yo-fishing-bass (quality: medium)
> - www.tacklewarehouse.com: https://www.tacklewarehouse.com/bass-fishing/gear-guides/lipless-crankbait-patterns-techniques.html (quality: medium)
> - guidesly.com: https://guidesly.com/fishing/blog/how-to-leverage-lipless-crankbaits-to-catch-more-bass (quality: medium)
> - mysterytacklebox.com: https://mysterytacklebox.com/blogs/fish-tales/3-ways-to-use-rattling-baits-to-catch-more-bass (quality: medium)
> - wildlifedepartment.com: https://wildlifedepartment.com/fishing/popular-lures/lipless-crankbaits (quality: medium)
> - myfwc.com: https://myfwc.com/fishing/freshwater/fishing-tips/protipsbass/ (quality: medium)
> - www.fishusa.com: https://www.fishusa.com/learn/florida-bass-fishing/ (quality: medium)
> - www.fishusa.com: https://www.fishusa.com/learn/rodman-reservoir-bass-fishing/ (quality: medium)
> - bassonline.com: https://bassonline.com/st-johns-river-fishing-tips/ (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-bladed-jig|Bladed Jig (ChatterBait)]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-squarebill-crankbait|Squarebill Crankbait]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-hard-baits|Hard Baits]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

