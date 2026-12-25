---
title: Prey Size Selection
aliases:
  - Prey Size Selection
type: permanent-note
status: enriched
confidence: medium
tags:
  - permanent-note
  - v6-llm-elaborated
  - fishing

domain: fishing
subdomains:
  - bass-angling

created: 2026-12-25
updated: '2026-12-25'
source-type: report-extraction
source-reports:
  - prey-size-selection-synthetic-seed-2026-12-25
evidence-quality: medium
extraction-method: pkb-extractor-v1 → pipeline-v6-elaborator (two-pass)
complexity-level: advanced-practitioner
depth-level: elaborated
parent-concept: Optimal Foraging Theory
related:
  - '[[energy-budgeting|Energy Budgeting]]'
  - '[[optimal-foraging-theory|Optimal Foraging Theory]]'
  - '[[forage-matching|Forage Matching]]'
  - 'Bass Diet Composition'
  - '[[ambush-predation|Ambush Predation]]'
  - '[[metabolic-rate-and-digestion|Metabolic Rate and Digestion]]'
prerequisites:
  - '[[energy-budgeting|Energy Budgeting]]'
broader:
  - '[[optimal-foraging-theory|Optimal Foraging Theory]]'
see-also:
  - '[[forage-matching|Forage Matching]]'
applies-to:
  - 'Bass Diet Composition'
instance-of:
  - '[[ambush-predation|Ambush Predation]]'
supports:
  - '[[metabolic-rate-and-digestion|Metabolic Rate and Digestion]]'

review-frequency: quarterly
mastery-stage: budding
importance: medium
provenance:
  pipeline-version: v6.0.0
  outline-contract: v6-outline-v1
  elaborate-contract: v6-elaborate-v1
  passes: 2
  diagram-passes: 1
  diagram-model: qwen3.8:27b
  last-diagrammed: '2026-12-25'
ai-generated: true
certainty: provisional
fact-check: judged-against-seed-evidence
---

## 📊 Visual Overview

<!-- diagram-pass:1 (2026-12-25) -->

> [!abstract] **Diagram 1 — Prey Size Selection Decision Flow**
> *Trace the path from prey detection to the final strike or wait decision based on net energy gain.*
>
> ```mermaid
> flowchart TD
>   A[Detect Prey] --> B[Assess Physical Capabilities]
>   B --> C[Estimate Handling Cost]
>   C --> D[Calculate Net Energy Gain]
>   D --> E{Net Gain Positive?}
>   E -->|Yes| F[Strike Prey]
>   E -->|No| G[Wait for Better Choice]
>   G --> A
> ```


> [!abstract] **Diagram 2 — Ambush vs Chase Predator Constraints**
> *Compare how different hunting strategies impose distinct physiological limits on prey size selection.*
>
> ```mermaid
> graph TD
>   A[Prey Size Selection] --> B[Ambush Hunter]
>   A --> C[Chase Predator]
>   B --> D[Constraint: Quick Subdual]
>   B --> E[Limit: No Sustained Chase]
>   C --> F[Constraint: Energetic Cost]
>   C --> G[Limit: Speed Maintenance]
>   D --> H[Optimal Size: Small to Medium]
>   E --> H
>   F --> I[Optimal Size: Medium to Large]
>   G --> I
> ```


> [!abstract] **Diagram 3 — Caloric Gain vs Handling Cost Balance**
> *Observe how the trade-off between energy intake and processing expense determines the optimal prey size.*
>
> ```mermaid
> flowchart LR
>   A[Prey Size] --> B[Caloric Value]
>   A --> C[Defensive Structures]
>   C --> D[Handling Cost]
>   B --> E[Net Energy Gain]
>   D --> E
>   E --> F[Optimal Prey Size]
>   F --> G[Maximize Intake]
>   F --> H[Minimize Injury Risk]
> ```

<!-- ascii-tree -->
**At a glance:** This tree illustrates how bass actively select prey size by balancing energy gain against handling costs and physical limits.

```text
ACTIVE PREY SIZE EVALUATION
│
├── Risk and reward trade-off
│   ├── Predators assess current prey against future better targets
│   └── Strike decision weighs certainty of current prey against waiting
│
├── Physical capability limits
│   ├── Ambush or chase strategy dictates targetable prey range
│   └── Selection aligns with predator ability to capture and subdue
│
└── Net energy optimization
    ├── Optimal size balances caloric value with metabolic expense
    └── Handling costs like removing spines reduce net energy gain
```

# Prey Size Selection

> [!definition] **Prey Size Selection**
> Prey size selection is the active decision-making process by which a predator evaluates whether to pursue a specific prey item or wait for a better choice, balancing caloric gain against the metabolic costs of capture and handling. It falls under [[optimal-foraging-theory|Optimal Foraging Theory]] and focuses strictly on the predator's internal evaluation of size and handling costs relative to its physiological limits. This concept excludes the taxonomic identification of prey species and environmental factors influencing prey availability, such as water temperature or clarity.

> [!attention] **Boundary**
> This concept excludes the taxonomic identification of prey species and environmental factors influencing prey availability, such as water temperature or clarity. It focuses strictly on the predator's internal evaluation of size and handling costs relative to its physiological limits.

## Core Explanation

Prey size selection is fundamentally an active evaluation process rather than a passive act of consumption. Predators are not merely reacting to the presence of food but are constantly assessing the immediate opportunity against the potential for a more favorable target in the future. This decision-making framework highlights that the choice to strike or hold back is a critical component of survival, reflecting a sophisticated assessment of risk and reward. The predator must weigh the certainty of the current prey against the uncertainty of waiting for a larger or easier target, a trade-off that is central to the concept.

The operational reality of this selection process is heavily constrained by the physical capabilities of the predator. Whether a predator employs an ambush strategy or a chase tactic is dictated by its own physiological limits, which in turn constrain the range of prey sizes that can be effectively targeted. These physical boundaries ensure that the selection process remains aligned with the predator's actual ability to capture and subdue its target. A predator cannot select a prey size that exceeds its mechanical or energetic capacity to handle, making the internal decision-making process a direct reflection of external physical constraints.

Theoretical roots of prey size selection lie in the need to maximize net energy intake while minimizing the risk of injury or exhaustion. The selection process accounts for the energetic costs associated with handling captured prey, including the significant energy expended to kill the prey and remove defensive structures like shells or spines. These handling costs are a significant factor in the predator's decision-making, as they reduce the net energy gain from the meal. Consequently, the optimal prey size is not simply the largest available, but the one that offers the best balance between caloric value and the metabolic expense of processing it.

## Mechanism

The mechanism of prey size selection begins with the predator's assessment of its own physical capabilities, which determine the mode of pursuit. If the predator is an ambush hunter, its selection is constrained by the need for a prey item that can be subdued quickly without sustained chase. If it is a chase predator, the selection is limited by the energetic cost of pursuit and the ability to maintain speed. In both cases, the predator evaluates the prey's size and defensive features, such as shells or spines, to estimate the handling cost. This evaluation leads to a decision: if the net energy gain (caloric value minus handling cost) is positive and sufficient, the predator strikes; otherwise, it waits for a better choice.

## Key Distinctions

> [!key-distinction] **Caloric Gain vs. Metabolic Cost of Handling**
> Prey size selection balances the caloric gain of the prey against the metabolic cost of handling it, rather than focusing solely on the size or abundance of the prey. This distinction is crucial because it highlights that the optimal prey size is not the largest available, but the one that offers the best net energy gain. In practice, this means that a predator may reject a large prey item with high defensive structures in favor of a smaller prey item with lower handling costs, even if the larger prey offers more calories. This balance ensures that the predator maximizes its net energy intake while minimizing the risk of injury or exhaustion.

## Open Questions

> [!open-question] **Question**
> How do physiological limits change the optimal prey size threshold for ambush versus chase predators?
>
> *What would resolve it:* Comparative studies measuring the energetic costs of capture and handling in ambush and chase predators, along with their respective prey size distributions, would clarify how physiological limits shape the optimal prey size threshold for each strategy.

> [!open-question] **Question**
> What is the precise metabolic cost threshold that triggers a predator to wait for a better choice?
>
> *What would resolve it:* Experimental studies measuring the metabolic costs of handling different prey sizes and types, along with the predator's decision-making behavior, would identify the precise metabolic cost threshold that triggers a predator to wait for a better choice.

## Synthesis

Prey size selection is critical for maximizing net energy intake while minimizing the risk of injury or exhaustion, linking it to the broader principles of energy budgeting. This decision framework ensures that predators make efficient foraging choices, balancing the caloric gain against the metabolic costs of capture and handling. By understanding this process, we can better predict predator behavior and optimize forage matching in various contexts, from natural ecosystems to aquaculture. This concept is a specific application of the broader optimal foraging framework, highlighting the importance of internal decision-making in shaping predator-prey dynamics.

## Evidence

The supporting callouts provide strong evidence for the central role of decision-making in prey size selection. The key claim that predators are active evaluators of their options, rather than passive consumers, is supported by the observation that the choice to strike or hold back is a critical component of the selection process. This is further reinforced by the evidence that physical capabilities constrain the range of prey sizes that can be effectively targeted, ensuring that the selection process remains aligned with the predator's actual ability to capture and subdue its target. Additionally, the energetic costs of handling captured prey, including the costs associated with killing the prey and removing defensive features, are a significant factor in the predator's decision-making, as they reduce the net energy gain from the meal. Together, these callouts paint a coherent picture of prey size selection as a sophisticated decision-making process that balances caloric gain against metabolic costs, shaped by the predator's physiological limits and the specific characteristics of the available prey.

## Connections & Context

**Falls under:** [[optimal-foraging-theory|Optimal Foraging Theory]]

**Prerequisites:** [[energy-budgeting|Energy Budgeting]]

**Generalizes to:** [[optimal-foraging-theory|Optimal Foraging Theory]]

**Sibling concepts:** [[forage-matching|Forage Matching]]

**Applies to:** Bass Diet Composition

**Instance of:** [[ambush-predation|Ambush Predation]]

**Supports:** [[metabolic-rate-and-digestion|Metabolic Rate and Digestion]]

## Sources
- <https://en.wikipedia.org/wiki/Predation>
