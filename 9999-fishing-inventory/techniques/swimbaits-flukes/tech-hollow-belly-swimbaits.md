---
type: fishing-technique
tags:
- fishing/technique
- fishing/technique/swimbaits-flukes
- fishing/bass
- fishing/swimbait
aliases:
- Hollow-Belly Swimbaits
- hollow body swimbait
- hollow-body swimbait
- belly-weighted swimbait
- hollow swimbait over grass
status: seedling
certainty: provisional
created: '2026-12-20'
modified: '2026-12-20'
link-up: '[[moc-technique-swimbaits-flukes]]'
link-related:
- '[[moc-fishing-techniques]]'
- '[[tech-paddle-tail-jig-head]]'
- '[[tech-paddle-tail-ewg]]'
- '[[tech-slow-sink-shad]]'
technique_slug: hollow-belly-swimbaits
family: swimbaits-flukes
flagship: false
seasons:
- pre-spawn
- spawn
- post-spawn
- summer
- fall
clarities:
- clear
- stained
depth_min_ft: null
depth_max_ft: null
cover:
- shallow-grass
- submerged-grass
- grass-edges
- docks
forage:
- shad
target_species:
- largemouth bass
bait_classes:
- hollow-belly-swimbait
model_categories:
- swimbait
owned: yes-class
inventory_status: owned-not-photographed
baits_in_vault: 0
claim_count: 73
ai_claim_count: 16
source_count: 11
filter_season: pre-spawn
filter_clarity: clear
---
# Hollow-Belly Swimbaits

> [!abstract] Overview
> Hollow-belly swimbaits are hollow-bodied paddle-tail baits rigged on belly-weighted weedless hooks (or open treble/jig heads in open water). Pros fish them around grass edges, docks and ledges; cutting the belly improves hookups, and a belly blade helps in shad-spawn or stained water.
> Part of [[moc-technique-swimbaits-flukes|the Swimbaits and Flukes family]]. Back to [[moc-fishing-techniques|Fishing Techniques]].

[**Technique**:: Hollow-Belly Swimbaits]
[**Family**:: Swimbaits and Flukes]
[**Baits-in-vault**:: 0]
[**Cited-claims**:: 73]

> [!key-claim] At a glance (from cited sources)
> - seasons: [[moc-season-pre-spawn|pre-spawn]], [[moc-season-spawn|spawn]], [[moc-season-post-spawn|post-spawn]], [[moc-season-summer|summer]], [[moc-season-fall|fall]]
> - water: clear, stained
> - water temperature: 60 to None F
> - cover: shallow-grass, submerged-grass, grass-edges, docks
> - forage: shad

<!-- VISUALS-START -->
## Visual summary

### When to throw it

```text
┌──────────────────────────────────────────────────────────────┐
│ WHEN TO THROW IT                                             │
├──────────────────────────────────────────────────────────────┤
│ Seasons       ● pre-spawn ● spawn ● post-spawn ● summer ●    │
│               fall ○ winter                                  │
│ Water         ○ tannic ● stained ○ muddy ● clear             │
│ Cover         shallow-grass, submerged-grass, grass-edges,   │
│               docks                                          │
│ Forage        shad                                           │
└──────────────────────────────────────────────────────────────┘
```

### On the water

```mermaid
flowchart LR
  Q{"What are you seeing?"}
  Q -->|"Fish are schooling in open water"| A0["Cast over 30 ft, count down to 10, and wind slowly."]
  Q -->|"Fishing rip rap along the bank"| A1["Cast parallel to the bank to keep bait in strike zone."]
  Q -->|"Bait is near submergent vegetation"| A2["Count down to keep bait right above or tickling the top."]
  Q -->|"Water is clear and shad are forage"| A3["Select a silvery or white finish to match the hatch."]
  Q -->|"Water temperature is above 60 F"| A4["Use aggressive kicking tails for warmer water conditions."]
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

- Clausen prefers a 6/0 screw-lock hook on the Hollow Belly. (6/0 hook size) [unionsportsmen.org](https://unionsportsmen.org/powerbait-hollow-belly-top-to-bottom/)
- A big screw-lock hook reaches back into the belly for more positive hooksets. [unionsportsmen.org](https://unionsportsmen.org/powerbait-hollow-belly-top-to-bottom/)
- Rig weedless around docks, grass and wood; the bait deflects through cover without picking up grass. [unionsportsmen.org](https://unionsportsmen.org/powerbait-hollow-belly-top-to-bottom/)
- For open water, a treble can be rigged on the back for largemouth. [unionsportsmen.org](https://unionsportsmen.org/powerbait-hollow-belly-top-to-bottom/)
- Ehrler slides the hook eye through the chin of the bait to rig weedless, tearing a smaller hole. [unionsportsmen.org](https://unionsportsmen.org/swimbaits-for-summer-bass/)
- Buddy Gross cuts the belly of hollow swimbaits for better hook penetration. [majorleaguefishing.com](https://majorleaguefishing.com/?p=161868)
- Gross: he sacrifices the bait for the hook-up. [majorleaguefishing.com](https://majorleaguefishing.com/?p=161868)
- Gross threw Scottsboro swimbaits on an 8/0 3/8-oz Owner Beast Flashy Swimmer belly-weighted hook at Lake Toho. (8/0 hook, 3/8 oz hook/oz) [majorleaguefishing.com](https://majorleaguefishing.com/?p=161868)
- Gross pairs 8/0 hooks with 5-in and larger baits and 6/0 with 4-in baits. (3/8 oz oz) [majorleaguefishing.com](https://majorleaguefishing.com/?p=162440)
- A small belly blade mimics small baitfish pods in grass and brush in late summer. [majorleaguefishing.com](https://majorleaguefishing.com/?p=162440)
- A bigger blade runs on top of grass. [majorleaguefishing.com](https://majorleaguefishing.com/?p=162440)
- In grass, use a weedless wide-gap hook on hollow paddle-tail swimbaits; some need belly weights. [majorleaguefishing.com](https://majorleaguefishing.com/?p=157887)
- Weighted EWG hook rigging makes hollow-bodies weedless and best around submergent vegetation. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Chad Miles rigs a belly-weighted wide-gap hook with a hollow swimbait for shallow, cover-heavy lakes. [fw.ky.gov](https://fw.ky.gov/Fish/Pages/Swimbaits-Fool-Trophy-Fish.aspx)
- Rig the bait on a swimbait jig head with the hook exposed slightly behind the dorsal fin area. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Alternatively, rig with a weighted EWG hook and screw lock, keeping the hook point exposed for weedless presentation. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Apply super glue or soft plastic repair glue to connect the front of the swimbait to the jig head to improve durability. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Pre-rigged swimbaits with a top hook can be fished closer to the bottom without snagging, unlike belly-hooked versions. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- When using a solid body swimbait as a trailer on a spinnerbait, bladed jig, or swim jig, the colors should match. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Hollow-body swimbaits collapse around the hook when a fish grabs the bait, which facilitates solid hook sets. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5177/sorting-out-swimbaits-buyers-guide)
- The hollow body of the swimbait collapses around the hook when a fish grabs it, which facilitates solid hook sets. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5177/sorting-out-swimbaits-buyers-guide)
- Swimbait hooks with an offset shank allow anglers to use Texas or Tex-posed rigging methods for swimbaits. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5177/sorting-out-swimbaits-buyers-guide)
- Jigheads are available in light weights like 1/8 or 1/4 ounce for surface running, or heavier 1/2 or 3/4 ounce for bottom bouncing. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/swimbaits-for-bass)
- Internal weighting involves threading line through a tube in the nose and belly, sliding on a bullet weight, and tying a treble hook. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/swimbaits-for-bass)
- A hollow-belly swimbait can be rigged weedless using a weighted hook to fish around shallow cover. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/use-swimbaits-shallow-bass)

> [!evidence]- Source wording (verbatim, verified against the page)
> - the best hook to use is a 6/0 screw lock hook (unionsportsmen.org)
> - the big hook reaches all the way back into the belly of the bait giving you more positive hook sets (unionsportsmen.org)
> - Around boat docks, grass and wood, I prefer to rig the bait weedless. This gives the Hollow Belly an advantage over old swimbaits because it can deflect and run through cover without picking up grass or other debris. (unionsportsmen.org)
> - For largemouth, which deliver most of the strikes across the head, I rig it on the back. (unionsportsmen.org)
> - slide the eye of the hook through the chin of the bait. It keeps from tearing as big a hole in the bait when rigging (unionsportsmen.org)
> - cut the belly of those swimbaits to allow for better hook penetration. (majorleaguefishing.com)
> - I sacrifice the bait for the hook-up (majorleaguefishing.com)
> - rigged on an 8/0 Owner Beast Flashy Swimmer 3/8-ounce belly-weighted hook (majorleaguefishing.com)
> - likes the 3/8-ounce, 8/0 Beast Flashy Swimmer with 5-inch and larger swimbaits and the 3/8-ounce, 6/0 standard Flashy Swimmer for 4-inch swimbaits (majorleaguefishing.com)
> - Late summer is another good scenario for adding a blade. (majorleaguefishing.com)
> - put a bigger blade on it (majorleaguefishing.com)
> - In grass, use a weedless wide-gap hook. Some models require a belly weight to serve as a (majorleaguefishing.com)
> - because you can rig them to be weedless with a weighted EWG hook (mysterytacklebox.com)
> - I use the belly-weighted wide gap swimbait hook and a hollow body swimbait for shallow lakes with more cover such as Kentucky Lake or Lake Barkley (fw.ky.gov)
> - The first is a swimbait jig head with your hook exposed out of the top of the bait, typically slightly behind where the dorsal fin would be. (mysterytacklebox.com)
> - The second option for rigging is to use a weighted EWG hook with a screw lock and the hook point texposed. This will make it weedless to fish around shallow cover (mysterytacklebox.com)
> - To help improve the durability, you can use super glue to connect the front of the swimbait to the jig head, or just have a bottle of soft plastic repair glue. (mysterytacklebox.com)
> - The style that has the top hook can be fished closer to the bottom without getting snagged. (mysterytacklebox.com)
> - If you’re using a solid body swimbait as a trailer on a spinnerbait, bladed jig, or swim jig, you’ll want the colors to match. (mysterytacklebox.com)
> - Hollow bodied swimbaits collapse around the hook when a fish grabs the bait, making for solid hook sets. (1source.basspro.com)
> - Another advantage is the hollow body collapses around the hook when a fish grabs the bait, making for solid hook sets. (1source.basspro.com)
> - Another popular style of swimbait hooks feature and offset shank, such as the Yum Money Minnow Swimbait Hooks, that allows for Texas or Tex-posed rigging of swimbaits. (1source.basspro.com)
> - Jigheads are available in light weights such as 1/8- or 1/4-ounce sizes for running swimbaits near the surface or heavier models in 1/2- or 3/4-ounce sizes for bouncing along the bottom. (mysterytacklebox.com)
> - After inserting the tube into the swimbait’s nose, make a slight incision in the lure’s belly and thread your line through the tube and the lure’s belly. Slide the sinker on the line and then tie the treble hook on the line. (mysterytacklebox.com)
> - Hollow-belly soft plastic swimbaits rigged weedless with a weighted hook is a popular way to fish around shallow cover in clear water. (mysterytacklebox.com)

## Gear and specs

- Clausen fishes 17 lb Trilene MAXX mono on a 6.4:1 reel. (17 lb) [unionsportsmen.org](https://unionsportsmen.org/powerbait-hollow-belly-top-to-bottom/)
- Ehrler uses 15-20 lb fluorocarbon. (15-20 lb) [unionsportsmen.org](https://unionsportsmen.org/swimbaits-for-summer-bass/)
- Medium-heavy casting rod no shorter than 7 ft. (7 ft) [unionsportsmen.org](https://unionsportsmen.org/swimbaits-for-summer-bass/)
- Multi-joint swimbaits usually have two to three joints that enable the body segments to swim side to side during retrieval. (2 to 3 joints) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Use weights ranging from 1/8oz to 1/4oz for shallow water or up to 1/2oz to 1oz for depths up to 25 feet. (1/8oz to 1oz oz) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Line-through swimbaits are generally manufactured in sizes ranging from 4 to 7 inches in length. (4 - 7 inches) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Specialty swimbait hooks are designed to be outstanding for hollow belly baits and can also work well with slender tubular swimbaits. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5177/sorting-out-swimbaits-buyers-guide)
- Many swimbait-specific hooks feature weighted shanks where the lead acts as a keel to keep the bait swimming straight. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5177/sorting-out-swimbaits-buyers-guide)

> [!evidence]- Source wording (verbatim, verified against the page)
> - I spool the 17-pound Trilene MAXX on an Abu Garcia Revo STX with a 6.4:1 gear ratio (unionsportsmen.org)
> - For line, I use 15 to 20 pound fluorocarbon line. (unionsportsmen.org)
> - nothing shorter than 7 feet (unionsportsmen.org)
> - Baits in this category typically have 2 to 3 joints that allow the body segments to swim side to side during retrieve. (mysterytacklebox.com)
> - You can use weights as light as 1/8oz to 1/4oz to fish this shallow, or weights up to 1/2oz to 1oz to target fish in depths up to 25 feet. (mysterytacklebox.com)
> - most of these baits come in the 4 - 7 inch range (mysterytacklebox.com)
> - These hooks are outstanding for hollow belly baits but they can be just as good for slender, tubular style swimbaits (1source.basspro.com)
> - Many swimbait-specific hooks also feature weighted shanks. The lead acts as a keel to keep the bait swimming straight. (1source.basspro.com)

## Retrieve and presentation

- A slow, steady retrieve keeps the bait in the strike zone ~90% of the time. (90 %) [unionsportsmen.org](https://unionsportsmen.org/powerbait-hollow-belly-top-to-bottom/)
- Let it sink to bottom or count it down for suspended fish instead of cranking at once. [unionsportsmen.org](https://unionsportsmen.org/powerbait-hollow-belly-top-to-bottom/)
- Let the bait linger and stop beside the boat; followers may use the boat as an ambush point. [unionsportsmen.org](https://unionsportsmen.org/powerbait-hollow-belly-top-to-bottom/)
- Schooling fish: cast over 30 ft, count down to 10, wind slowly. [unionsportsmen.org](https://unionsportsmen.org/swimbaits-for-summer-bass/)
- Multi-joint swimbaits are best fished with a slow and steady retrieve to allow the lure's design to create natural action. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- These baits excel at slow retrieval speeds, making them suitable for targeting larger fish in shallow water. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Position yourself to cast the bait parallel to dock pilings, and get the bait under the dock if the height allows. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Cast the bait parallel to the bank when fishing rip rap to keep the bait in the strike zone for the longest duration. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Retrieve the bait over the top of submergent vegetation like coontail or hydrilla, counting down to keep it right above or tickling the top. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Weighted shanks on swimbait hooks bolster the soft-plastics swimming action and tail kick during the fall. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5177/sorting-out-swimbaits-buyers-guide)
- Certain swimbait designs feature billed lips to help the lures dive and bolster their side-to-side action. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5177/sorting-out-swimbaits-buyers-guide)
- Swimbaits attached to jigheads fall head first, making this setup best for vertical jigging or stroking the bait off the bottom. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/swimbaits-for-bass)
- Retrieving the swimbait in the shallows with a steady, slow to medium pace triggers the most strikes. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/use-swimbaits-shallow-bass)

> [!evidence]- Source wording (verbatim, verified against the page)
> - With a slow, steady retrieve, the bait will be in the strike zone for at least 90 percent of the time before rising up to the boat. (unionsportsmen.org)
> - Allow the bait to sink to the bottom or count it down when going after suspended fish. (unionsportsmen.org)
> - let the bait linger in the water and stop when it comes up next to your boat (unionsportsmen.org)
> - Cast it out over 30 feet of water where the fish are schooling, count it down to 10, and start winding it slowly back to the boat. (unionsportsmen.org)
> - the best way to fish them is to cast them out and return with a slow and steady retrieve, letting the design of the lure do all the work for you (mysterytacklebox.com)
> - Line-through swimbaits are great shallow water options when you want a slow retrieval speed and are targeting larger than average fish (mysterytacklebox.com)
> - Position yourself so that you can cast the bait parallel to the dock pilings . If the dock is high enough that you can get the bait under the dock , even better. (mysterytacklebox.com)
> - To fish rip rap effectively, you want to cast your bait parallel to the bank, as this will keep your bait in the strike zone the longest. (mysterytacklebox.com)
> - Retrieve the bait over the top of vegetation like coontail, pondweed, eelgrass, hydrilla, and milfoil. Remember to count down your bait to keep it right above or tickling the top of the vegetation. (mysterytacklebox.com)
> - It also bolsters the soft-plastics swimming action and tail kick during the fall. (1source.basspro.com)
> - Certain designs feature billed lips to help lures dive and bolster their side-to-side action. (1source.basspro.com)
> - Swimbaits attached to jigheads fall head first so this setup works best for vertical jigging or stroking a swimbait off the bottom. (mysterytacklebox.com)
> - Retrieving the swimbait in the shallows with the same steady, slow to medium pace I employ for my spinnerbaits trigger the most strikes for me. (mysterytacklebox.com)

## Common mistakes

- Cutting the belly can reduce each bait durability and longevity. [majorleaguefishing.com](https://majorleaguefishing.com/?p=161868)
- Hollow bodies tear on jig heads; super glue helps. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Avoid fishing line-through swimbaits in heavy cover because the belly-mounted treble hook creates a high risk of getting snagged. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Treble hook versions of pre-rigged swimbaits must stay higher in the water column to prevent snags near cover or the bottom. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Because the hook is exposed on jighead rigs, anglers must avoid throwing them into heavy cover and stick to open water or sparse cover. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/swimbaits-for-bass)
- Using a treble hook setup on a hollow-belly swimbait yields a higher success rate than weedless or jighead rigs. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/use-swimbaits-shallow-bass)

> [!evidence]- Source wording (verbatim, verified against the page)
> - cutting the belly to allow the hook to protrude more on the hookset can limit the durability and longevity of each bait. (majorleaguefishing.com)
> - you can use super glue to connect the front of the swimbait to the jig head (mysterytacklebox.com)
> - Because they have a treble hook on the belly, they can’t be fished in heavy cover without risk of getting snagged. (mysterytacklebox.com)
> - The bottom treble hook prevents this from being fished close to cover or the bottom. The bait needs to stay higher in the water column to prevent snags. (mysterytacklebox.com)
> - The hook is exposed on this rig so you will need to throw this swimbait in open water or around sparse cover. (mysterytacklebox.com)
> - I have noticed over the years that my success rate at landing bass is a lot higher with the treble setup than with the swimbaits rigged weedless on a weighted hook or on a jighead with a single exposed hook. (mysterytacklebox.com)

## Conditions: season, clarity, depth, temperature

- Hollow paddle tails are fished around grass, docks, ledges, schoolers or the surface through most of the year. [majorleaguefishing.com](https://majorleaguefishing.com/?p=157887)
- Pierce fishes hollow-bodies in clear water and open areas where shad school and suspend. [unionsportsmen.org](https://unionsportsmen.org/swimbaits-for-bass/)
- Hollow-body swimbaits suit warmer water (about 60 F and up) because of their aggressive action. (60 F) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- That setup is weedless and works over weedbeds or through cover. [fw.ky.gov](https://fw.ky.gov/Fish/Pages/Swimbaits-Fool-Trophy-Fish.aspx)
- Multi-joint swimbaits are effective for targeting larger bass that are looking to feed on a big meal. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- These baits are best suited for warmer water conditions above 60 degrees Fahrenheit. (60 °F) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- The jig head rig is best fished over open water or sparse cover. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- The weedless EWG hook rig shines when fished around submergent vegetation. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Line-through swimbaits are recommended for use in spring and fall when water temperatures are between 45 and 65 degrees Fahrenheit. (45 - 65 °F) [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Pre-rigged swimbaits with aggressive kicking tails are best used in warmer water when fish are more aggressive. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Select a silvery or white finish if shad are the primary forage, or a bluegill pattern if bluegill are the primary forage. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass)
- Hollow-body swimbaits produce an extremely lifelike swimming motion in the water. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5177/sorting-out-swimbaits-buyers-guide)
- Natural replica swimbaits help anglers match the hatch in clear water systems where stocked trout are a preferred meal for largemouth bass. [1source.basspro.com](https://1source.basspro.com/news-tips/fishing-tackle/5177/sorting-out-swimbaits-buyers-guide)
- Throwing swimbaits is an easy way to present bait from top to bottom in clear water if rigged correctly. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/swimbaits-for-bass)
- Hollow-belly swimbaits are effective for reaching bass hiding behind dock cables and in shallow brush piles without snagging. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/use-swimbaits-shallow-bass)
- Swimbaits outperform blade baits in clear-water situations or on waters experiencing heavy fishing pressure. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/use-swimbaits-shallow-bass)
- The prime time to throw a swimbait in the shallows is after a shad spawn. [mysterytacklebox.com](https://mysterytacklebox.com/blogs/fish-tales/use-swimbaits-shallow-bass)

> [!evidence]- Source wording (verbatim, verified against the page)
> - Fish them around grass, under docks, on ledges, for schoolers, on the surface or simply for covering water just about any time of year. (majorleaguefishing.com)
> - I like to fish the hollow body swimbaits in clear water and in open areas where shad school and suspend (unionsportsmen.org)
> - these are best suited for warmer water (mysterytacklebox.com)
> - This setup is weedless and works great over weedbeds or through cover for bass. (fw.ky.gov)
> - They’re a great choice for targeting larger bass looking to feed up on a big meal. (mysterytacklebox.com)
> - Due to the more aggressive action, these are best suited for warmer water (+60°F) (mysterytacklebox.com)
> - It’s best to fish this style over open water or sparse cover. (mysterytacklebox.com)
> - but where this bait really shines is when it is fished around submergent vegetation. (mysterytacklebox.com)
> - it makes them a great option for use when the water is colder in the Spring and Fall (45 - 65°F) (mysterytacklebox.com)
> - If it has an aggressive kicking tail, opt for warmer water when the fish are more aggressive. (mysterytacklebox.com)
> - If shad are the primary forage, select a bait with a silvery/white finish. If it’s bluegill, pick the bluegill pattern. (mysterytacklebox.com)
> - The hollow body gives baits an extremely lifelike swimming motion in the water. (1source.basspro.com)
> - These natural replicas help anglers "match the hatch," an important feature in clear water systems such as Western states where stocked trout have become a preferred and easy meal for monster largemouth bass. (1source.basspro.com)
> - Throwing swimbaits for bass is an easy way to present your bait from top to bottom in clear water if it is rigged correctly. (mysterytacklebox.com)
> - I like to throw this weedless version to reach big bass hiding behind dock cables and in shallow brush piles without snagging the lure. (mysterytacklebox.com)
> - Spinnerbaits are typically great lures for throwing during this time, but swimbaits will outperform blade baits in clear-water situations or on waters experiencing heavy fishing pressure. (mysterytacklebox.com)
> - The prime time to throw a swimbait in the shallows is after a shad spawn. (mysterytacklebox.com)

## Florida notes

- At Lake Toho, Gross fished a grass area with no hard cover, so he left the hook exposed. [majorleaguefishing.com](https://majorleaguefishing.com/?p=161868)
- Gross won on Lake Seminole (2017) with a Beast Flashy Swimmer and 5-in Zoom Swimmer in offshore grass. [majorleaguefishing.com](https://majorleaguefishing.com/?p=162440)
- Jacksonville pro Patrick Pierce usually chooses solid-body swimbaits in Florida because of vegetation and stained water. [unionsportsmen.org](https://unionsportsmen.org/swimbaits-for-bass/)
- Pierce cites Florida vegetation and stained water for throwing solid baits. [unionsportsmen.org](https://unionsportsmen.org/swimbaits-for-bass/)

> [!evidence]- Source wording (verbatim, verified against the page)
> - fishing an area filled with grass and nothing in the way of hard cover such as laydowns and stumps (majorleaguefishing.com)
> - He used a very similar tactic with the Beast Flashy Swimmer and a 5-inch Zoom Swimmer in offshore grass when he won the Costa FLW Series event on Lake Seminole back in 2017. (majorleaguefishing.com)
> - In his native waters of Florida, Pierce usually gives solid body swimbaits the nod. (unionsportsmen.org)
> - With all the vegetation in Florida and the more stained water (unionsportsmen.org)

## Deep dive (AI-generated analysis)

> [!caution]+ AI-generated analysis - NOT source material, may be off
> Written by a local model only from this note's cited claims, then fact-checked by a second model; sections it could not support were dropped. Verify against the cited sections.
>
> ### How it works and why bass eat it
>
> The hollow-belly swimbait moves with a distinct, lifelike rhythm that mimics the erratic swimming of a wounded baitfish. Unlike solid bodies, these lures have internal cavities that allow the tail to kick with a pronounced side-to-side action. This movement is critical because it triggers a predatory response in bass that are actively hunting for shad or other forage. When you retrieve the bait slowly, the joints flex and the paddle tail creates a consistent wake in the water. Bass perceive this as a vulnerable target, especially when the bait is presented near grass edges or docks where they hold. The visual appeal is heightened by the bait's ability to flash and reflect light, which draws attention in clear or stained water. You are essentially offering a high-value meal that requires minimal effort for the fish to capture, making it an irresistible option during feeding periods.
>
> The mechanics of the hookset are equally important to the bait's success. When a bass strikes, the hollow body collapses around the hook, which facilitates a solid penetration. This design feature ensures that the hook bites into the fish's mouth rather than sliding out, a common issue with other soft plastics. The collapse of the body also helps to secure the hook in the jaw, increasing your odds of landing the fish. This is particularly useful when targeting larger bass that may have a tougher mouth or when fishing in cover where snags are a concern. The bait's design works in harmony with the hook to create a reliable connection, reducing the number of missed opportunities. You benefit from a rig that is both forgiving and effective, allowing you to focus on the presentation rather than worrying about the hookup.
>
> Timing and location play a significant role in how the bait is received. The prime time to throw a swimbait in the shallows is often after a shad spawn, when bass are actively feeding on the scattered baitfish. In these conditions, the bait's action is most effective, and bass are more likely to strike aggressively. You should position yourself to cast the bait parallel to dock pilings or along grass edges to keep it in the strike zone. The bait's ability to run over the top of submergent vegetation without snagging allows you to cover more water and present the lure in areas where bass are holding. This methodical approach ensures that the bait is visible and accessible to the fish, maximizing your chances of a strike. By understanding the behavior of the bait and the habits of the bass, you can tailor your presentation to match the conditions and increase your success.
>
> ### Building the setup
>
> Rigging a hollow-belly swimbait requires attention to detail to ensure the bait runs true and the hook is positioned correctly. Start by selecting a hook size that matches the bait; a 6/0 screw-lock hook is often preferred for its ability to reach back into the belly for more positive hooksets. If you are fishing in open water, a treble hook can be rigged on the back for largemouth, but for cover-heavy areas, a weedless wide-gap hook is essential. Slide the hook eye through the chin of the bait to rig it weedless, which helps in deflecting through cover without picking up grass. If you choose to cut the belly of the swimbait, you sacrifice some durability for better hook penetration, a trade-off that many anglers find worthwhile for the increased hookup rate. This modification allows the hook to penetrate more easily, which is crucial when targeting larger fish that may have a tougher mouth.
>
> Weight selection is another critical component of the setup. For shallow water, use weights ranging from 1/8 ounce to 1/4 ounce to keep the bait near the surface. If you are targeting deeper water, up to 25 feet, heavier weights of 1/2 ounce to 1 ounce are necessary to get the bait down to the desired depth. The weight also helps to keep the bait swimming straight, acting as a keel that stabilizes the lure during retrieval. When rigging the bait, ensure that the hook point is exposed for a weedless presentation, which is especially important when fishing around submergent vegetation. Apply super glue or soft plastic repair glue to connect the front of the swimbait to the jig head to improve durability and prevent the bait from tearing. This step is particularly important if you are using a jig head rig, as the hollow body can be prone to damage.
>
> Checking that the bait runs true is a simple but important step before you start fishing. Cast the bait into a calm area of water and retrieve it slowly to observe its action. The bait should swim straight and maintain a consistent depth without wobbling or diving. If the bait is not running true, adjust the weight or the position of the hook to correct the issue. A bait that swims erratically will not trigger as many strikes, so it is essential to ensure that the presentation is as natural as possible. By taking the time to check the bait's action, you can ensure that it is ready to perform and that you are giving yourself the best chance of success. This attention to detail will pay off in the form of more strikes and better hookups, making your fishing experience more productive and enjoyable.
>
> ### Working the bait
>
> A slow, steady retrieve is the backbone of this presentation, keeping the bait in the strike zone for the vast majority of the time. The multi-joint design allows the body segments to swim side to side, creating a natural action that only emerges when you maintain a consistent pace. If you reel too fast, the bait loses its lifelike motion and begins to swim erratically, which often causes larger fish to lose interest. Instead, focus on a steady, slow to medium pace that lets the paddle tail kick with purpose. This cadence is particularly effective in shallow water, where the bait’s profile and movement trigger the most strikes from feeding bass.
>
> Depth control is critical, especially when targeting suspended fish or working around cover. You can let the bait sink to the bottom or count it down to a specific depth before beginning your retrieve. This method ensures the lure stays in the strike zone longer rather than cranking it up immediately. When fishing near docks or brush piles, position yourself to cast parallel to the structure. This angle keeps the bait in the danger zone for the longest duration, increasing the chances of a bite. If the water is clear, you might even let the bait linger beside the boat, as some fish use the vessel as an ambush point.
>
> Reading a bite on a hollow-belly swimbait can be subtle. The hollow body collapses around the hook when a fish grabs it, which facilitates solid hook sets. However, you must feel for a sudden weight change or a tug on the line to distinguish a strike from a snag. Because the bait is soft, failing to set the hook firmly often results in it slipping out of the fish's mouth. Once you feel the connection, drive the rod tip forward with force. The screw-lock or wide-gap hook, depending on your rig, is designed to penetrate deeply, but only if you commit to the hookset. This immediate reaction is essential for converting the strike into a catch.
>
> ### Reading conditions
>
> You will find that hollow-belly swimbaits shine when the water warms to sixty degrees Fahrenheit and beyond, a threshold that activates the aggressive action these lures produce. During pre-spawn, spawn, and post-spawn windows, bass often hold in shallow grass or near submerged vegetation, and the bait’s lifelike motion mimics the shad pods that dominate the forage base. In clear water, you can present the bait from the surface down to the bottom with precision, but in stained conditions, the visual appeal shifts toward the bait’s silhouette and vibration. If shad are the primary forage, selecting a silvery or white finish helps you match the hatch, while a bluegill pattern works better if sunfish are the main meal. The clarity of the water dictates how far you need to cast and how deep you should run the lure, as bass in clear systems rely heavily on sight to locate their prey.
>
> The position of the sun and the presence of wind influence where you position your boat and how you retrieve the bait. When fishing grass edges or docks, you want to cast parallel to the cover to keep the bait in the strike zone for the longest duration. A slow, steady retrieve keeps the lure in the effective depth range for roughly ninety percent of the time, which is critical when targeting suspended fish. If you are fishing over submergent vegetation like hydrilla, counting down to keep the bait tickling the top of the grass ensures it remains visible and accessible. In open water where shad schools suspend, you might cast over thirty feet and count down to ten feet before winding slowly, allowing the bait to mimic a fleeing baitfish. The multi-joint design of these lures creates a side-to-side swim that triggers larger bass looking for a substantial meal, but this action is best utilized when the water is warm enough to support such aggressive feeding behavior.
>
> Seasonal shifts alter the depth and location of the fish, requiring you to adjust your approach accordingly. In summer, when water temperatures are high, these baits excel in shallow, cover-heavy areas, but you must be mindful of the line weight and rod backbone you are using. A medium-heavy rod provides the necessary control to fight larger fish, while a line in the range of fifteen to twenty pounds offers a balance between strength and sensitivity. If the water is stained, the bait’s movement becomes even more important, as bass may rely less on visual cues and more on the vibration of the paddle tail. You can use a belly blade to mimic small baitfish pods, which is particularly effective in late summer when fish are feeding in grass and brush. The key is to let the bait linger and stop beside the boat, as followers may use the boat as an ambush point to strike the lure.
>
> Understanding the interplay between temperature, clarity, and forage availability allows you to make informed decisions about where and how to fish. If the water is too cold, below the sixty-degree mark, the bait’s aggressive action may not be as effective, and you might need to slow down your retrieve or use a different presentation. In clear water, you can use a lighter line and a more delicate rod to present the bait with less resistance, but in stained water, a heavier setup may be necessary to ensure the bait reaches the desired depth. The goal is to keep the bait in the strike zone, where bass are most likely to hold, and to present it in a way that mimics the natural movement of shad and other baitfish. By adjusting your approach based on the conditions, you can maximize your chances of success with hollow-belly swimbaits.
>
> ### Cover and structure
>
> The weedless EWG hook rig is ideal for fishing around submergent vegetation, such as coontail or hydrilla. This setup allows the bait to deflect through cover without picking up grass, making it perfect for shallow, cover-heavy lakes. When using this rig, you can fish the bait over the top of the vegetation, counting down to keep it right above or tickling the surface. This technique is particularly effective in areas where the grass is dense and other baits would snag. The weighted shank of the hook acts as a keel, keeping the bait swimming straight and stable during the retrieve.
>
> Docks and ledges are also prime targets for hollow-belly swimbaits. Position yourself to cast the bait parallel to the dock pilings, and if the height allows, get the bait under the dock. This angle keeps the bait in the strike zone for the longest duration, increasing the chances of a bite. The bait’s ability to deflect off hard cover makes it an excellent choice for these areas, where larger bass often hide. If you are fishing rip rap, cast parallel to the bank to keep the bait in the strike zone for the longest duration. This method ensures the bait remains in the danger zone where the bass are most likely to be feeding.
>
> However, not all cover is suitable for this bait. Avoid fishing line-through swimbaits in heavy cover, as the belly-mounted treble hook creates a high risk of getting snagged. If you are using a jighead rig, you must avoid throwing it into heavy cover and stick to open water or sparse cover. The exposed hook on the jighead makes it vulnerable to snags, so it is best used in areas where the bait can swim freely. By choosing the right rig for the right cover, you can maximize your chances of a successful catch while minimizing the risk of losing your bait.
>
> ### Mistakes and fixes
>
> The most frequent error involves using a treble hook in heavy cover, which results in constant snags. When the belly-mounted treble drags through grass or wood, it catches on stems and debris, ending your cast. To correct this, switch to a weedless wide-gap hook with a belly weight. This setup deflects off vegetation, allowing the bait to slide through grass edges and under docks without picking up debris. If you prefer the open-water presentation of a treble, restrict your casting to sparse cover or open water where the hook can remain exposed without snagging. Another common issue is the bait losing its natural action due to an overly fast retrieve. Reeling too quickly causes the multi-joint body to swim erratically, losing the lifelike side-to-side motion that attracts larger bass. Slow your retrieve to a steady, medium pace. This speed allows the joints to articulate properly, keeping the bait in the strike zone for a longer duration and triggering more committed strikes from feeding fish.
>
> A third mistake is failing to secure the hook properly, leading to lost fish or broken rigs. If you use a jig head, the hollow body can tear around the hook eye during the fight. Applying super glue or soft plastic repair glue to the connection point improves durability and prevents the bait from slipping off. Additionally, if you are fishing in clear water and the bait is not being seen, the line visibility might be an issue. Switching from monofilament to fluorocarbon, such as a fifteen to twenty-pound test, reduces visibility while maintaining knot strength. This adjustment helps bass locate the bait more easily in clear conditions. Finally, ensure your rod has enough backbone. Using a rod that is too light makes it difficult to control the bait and fight larger bass effectively. A medium-heavy casting rod, no shorter than seven feet, provides the necessary leverage for solid hooksets and control during the fight.
>
> Lastly, ignoring the water temperature can lead to poor results. Hollow-belly swimbaits are designed for warmer water, typically above sixty degrees Fahrenheit, where their aggressive action is most effective. In colder water, the bait may not swim naturally, and fish may be less aggressive. If you find yourself fishing in cooler conditions, consider switching to a solid-body swimbait or adjusting your retrieve to a slower, more subtle presentation. This adaptation helps match the reduced activity level of the fish. By addressing these common mistakes—snags, retrieve speed, rig security, line visibility, rod selection, and temperature—you can significantly improve your success rate with hollow-belly swimbaits. Each correction is a small adjustment that compounds into better hookups and more consistent results on the water.
>
> ### Adjusting when it is not working
>
> When the bite stalls, the first adjustment to make is the retrieve speed. A slow, steady retrieve keeps the bait in the strike zone for the majority of the time, allowing the multi-joint body to create natural action. If you are reeling too fast, the bait swims erratically and loses its lifelike motion. Slow down to a medium pace, letting the bait linger beside the boat or near cover. This pause gives fish time to commit to the bait before it passes by. If slowing down does not produce a bite, adjust the depth of your presentation. Let the bait sink to the bottom or count it down to target suspended fish. In shallow grass, use a lighter weight, such as an eighth or quarter ounce, to keep the bait near the top of the vegetation. In deeper water, switch to a heavier weight, up to one ounce, to reach depths of twenty-five feet or more. This change in weight alters the bait's trajectory and depth, potentially placing it in the strike zone where the fish are holding.
>
> Next, consider the size of your bait. If you are using a four-inch swimbait, try a five-inch or larger model. Bigger baits often trigger reaction strikes from larger bass that are looking for a substantial meal. Pair the larger bait with an appropriately sized hook, such as an eight-zero for five-inch baits and a six-zero for four-inch models. If the size adjustment does not work, change the color. Match the hatch by selecting a silvery or white finish if shad are the primary forage, or a bluegill pattern if bluegill are more prevalent. In clear water, natural replica colors help you match the local baitfish. In stained water, a slightly darker or more visible color might be necessary to help the fish locate the bait. This color adjustment ensures your presentation aligns with the forage the bass are actively targeting.
>
> If the bite remains elusive, change your location. Move from open water to the edges of grass, docks, or ledges. These structures provide ambush points for bass, and the bait's weedless rig allows you to fish these areas without snagging. Cast parallel to the bank or dock pilings to keep the bait in the strike zone for the longest duration. If you are fishing over submergent vegetation like coontail or hydrilla, count down to keep the bait right above or tickling the top of the grass. This precise placement maximizes your chances of a strike. By systematically adjusting speed, depth, size, color, and location, you can diagnose the issue and find the combination that triggers the bite. Each change is a logical step in the decision sequence, helping you adapt to the conditions and the behavior of the fish.
>
> ### Adapting it to stained, grassy and tannic waters
>
> In stained or tannic water, visibility is reduced, which changes how bass locate and strike your bait. The tea-colored water often contains suspended particles that scatter light, making it harder for fish to see detailed patterns. In these conditions, a hollow-belly swimbait with a belly blade can be highly effective. The blade mimics small baitfish pods, creating a visual and lateral line disturbance that bass can detect even in murky water. This action is particularly useful in late summer when shad are schooling in grass and brush. The blade's movement helps the bait stand out against the stained background, triggering strikes from bass that are holding near the edges of the grass. Use a weedless wide-gap hook with a belly weight to fish through the vegetation without snagging. This setup allows you to present the bait directly into the grass where the fish are feeding, maximizing your chances of a hook-up.
>
> When fishing grassy and tannic waters, the color of your bait becomes less critical than its action. Since the water is stained, the bass rely more on the bait's movement and vibration than on its visual appearance. A natural replica color might still work, but the key is the lifelike swimming motion that the hollow body produces. The multi-joint design allows the bait to swim side to side, creating a subtle but persistent action that attracts bass in low-visibility conditions. If you are fishing in clear water, you might need to match the hatch more closely, but in stained water, the bait's action is the primary trigger. Use a medium-heavy casting rod to provide the backbone needed for fighting larger bass in these conditions. The rod's power helps you control the bait and set the hook firmly, ensuring that the bait does not slip out of the fish's mouth.
>
> In tannic waters, the presence of wood and grass edges provides structure for bass to hold. Cast your bait parallel to the bank or along the edges of the grass, keeping it in the strike zone for the longest duration. The weedless rig allows you to fish these areas without snagging, which is crucial in heavy cover. If you are fishing in clear water and open areas where shad school and suspend, a hollow-belly swimbait can still be effective. In these conditions, the bait's lifelike motion and the ability to match the hatch with a silvery or white finish can help you target larger bass. By adapting your rig, color, and presentation to the conditions of stained, grassy, and tannic waters, you can improve your success rate and catch more fish. The key is to focus on the bait's action and use a weedless rig to fish through the cover where the bass are holding.
>

## AI-supplied extra detail

> [!warning]- AI-supplied - NOT source material, not cited, judged by a second model, may be off
> Written by a local model from general angling knowledge, then rated by a different model. Treat as a starting point and check against the cited sections above.
> **Rigging**
> - A standard 7/0 or 8/0 wide-gap hook typically fits the mouth of a five-inch hollow belly swimbait for secure penetration. *(judge: supported)*
> - Tying a small split ring to the hook eye allows quick bait changes without cutting the line or damaging the lure. *(judge: plausible)*
> - Adding a small lead bullet to the belly keeps the bait nose-down and stable during slow retrieves. *(judge: plausible)*
> - Using a single barbless hook reduces damage to the fish and allows for faster release after a successful catch. *(judge: plausible)*
> **Gear**
> - A medium-heavy casting rod between seven and seven-and-a-half feet provides the necessary backbone for fighting large bass. *(judge: supported)*
> - Fluorocarbon leaders of eight to ten inches help reduce visibility in clear water while maintaining knot strength. *(judge: plausible)*
> **Retrieve**
> - Pumping the rod tip gently creates a erratic swimming motion that triggers reaction strikes from nearby bass. *(judge: plausible)*
> - Letting the bait sink to the desired depth before reeling ensures it stays in the strike zone longer. *(judge: supported)*
> - Feeling a sudden weight change or tug on the line indicates a strike, requiring an immediate hookset. *(judge: plausible)*
> - Slowing the retrieve near cover gives fish time to commit to the bait before it passes by. *(judge: supported)*
> **Mistakes**
> - Reeling too fast causes the bait to swim erratically and lose its natural, lifelike swimming action. *(judge: plausible)*
> - Failing to set the hook firmly often results in the bait slipping out of the fish's mouth. *(judge: plausible)*
> - Using a rod that is too light makes it difficult to control the bait and fight the fish effectively. *(judge: plausible)*
> **Conditions**
> - Hollow belly swimbaits perform best in clear to slightly stained water where bass can see the bait's movement. *(judge: supported)*
> - These baits excel in spring and summer when bass are actively feeding on shad and other baitfish. *(judge: plausible)*
> - They struggle in heavy, muddy water where visibility is too low for bass to locate the bait effectively. *(judge: plausible)*

## Baits for this technique in my vault

> [!info] Owned, not yet inventoried
> The baits for this technique are in the tackle box but have not been photographed or added to the vault yet. This is an inventory to-do, not a gap.

## Waters with matching cited cover

- [[loc-doctors-lake|Doctors Lake]] (cited cover: docks, grass-edges, shallow-grass, submerged-grass)
- [[loc-lake-crescent|Lake Crescent]] (cited cover: docks, grass-edges, shallow-grass, submerged-grass)
- [[loc-lake-george|Lake George]] (cited cover: docks, grass-edges, shallow-grass, submerged-grass)
- [[loc-lake-santa-fe|Lake Santa Fe]] (cited cover: docks, grass-edges, shallow-grass, submerged-grass)
- [[loc-lochloosa-lake|Lochloosa Lake]] (cited cover: docks, grass-edges, shallow-grass, submerged-grass)
- [[loc-lower-st-johns-river|Lower St. Johns River (Jacksonville to Palatka)]] (cited cover: docks, grass-edges, shallow-grass, submerged-grass)
- [[loc-newnans-lake|Newnans Lake]] (cited cover: docks, grass-edges, shallow-grass, submerged-grass)
- [[loc-orange-lake|Orange Lake]] (cited cover: docks, grass-edges, shallow-grass, submerged-grass)

## Field protocols (AI-generated)

- [[proto-paddle-tail-swimbait|Paddle Tail Swimbait protocols]]
- [[proto-weighted-hook-swimbait|Weighted Hook Swimbait protocols]]

## Related techniques

- [[tech-paddle-tail-jig-head|Paddle-Tail on a Jig Head]]
- [[tech-paddle-tail-ewg|Paddle-Tail on an EWG / Belly Weight Hook]]
- [[tech-slow-sink-shad|Slow-Sink Shad (Suicide Shad Style)]]
- [[tech-glide-baits|Glide Baits]]
- [[tech-hard-body-swimbaits|Hard-Body Swimbaits]]
- [[tech-swim-jig|Swim Jig]]
- [[tech-bladed-jig|Bladed Jig (ChatterBait)]]

> [!attention]- Not found / dropped
> - Hollow-belly swimbaits in hydrilla/tannic North Florida waters (Rodman, Lake George) specifically
> - UF/IFAS or FWC hollow swimbait guidance
> - Manufacturer (Berkley) rigging page

> [!methodology-and-sources]- Sources
> - Swimbaits Fool Trophy Fish (Kentucky Dept. of Fish & Wildlife): https://fw.ky.gov/Fish/Pages/Swimbaits-Fool-Trophy-Fish.aspx (quality: high)
> - How Buddy Rigs a Hollow Swimbait (Major League Fishing): https://majorleaguefishing.com/?p=161868 (quality: high)
> - When to Fish the Flashy Swimmer (Major League Fishing): https://majorleaguefishing.com/?p=162440 (quality: high)
> - Fishing 101: Soft-Plastic Swimbaits (Major League Fishing): https://majorleaguefishing.com/?p=157887 (quality: high)
> - Swimbait Sensation (Mystery Tackle Box): https://mysterytacklebox.com/blogs/dibble/swimbait-sensation-everything-to-know-about-using-swimbaits-for-bass (quality: low)
> - Swimbaits for Bass (Union Sportsmen / Bert Deener; Patrick Pierce): https://unionsportsmen.org/swimbaits-for-bass/ (quality: medium)
> - PowerBait Hollow Belly: Top to Bottom (Luke Clausen): https://unionsportsmen.org/powerbait-hollow-belly-top-to-bottom/ (quality: medium)
> - Swimbaits For Summer Bass (Brent Ehrler): https://unionsportsmen.org/swimbaits-for-summer-bass/ (quality: medium)
> - 1source.basspro.com: https://1source.basspro.com/news-tips/fishing-tackle/5177/sorting-out-swimbaits-buyers-guide (quality: medium)
> - mysterytacklebox.com: https://mysterytacklebox.com/blogs/fish-tales/swimbaits-for-bass (quality: medium)
> - mysterytacklebox.com: https://mysterytacklebox.com/blogs/fish-tales/use-swimbaits-shallow-bass (quality: medium)

---

# Related Topics for PKB Expansion

1. **[[tech-paddle-tail-jig-head|Paddle-Tail on a Jig Head]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

2. **[[tech-paddle-tail-ewg|Paddle-Tail on an EWG / Belly Weight Hook]]**
   - *Connection*: Neighbouring technique; compare when the water or mood changes.

3. **[[moc-technique-swimbaits-flukes|Swimbaits and Flukes]]**
   - *Connection*: The whole family on one map.

4. **[[dashboard-which-technique|Which technique now]]**
   - *Connection*: Filter every technique by season, clarity, depth and cover.

