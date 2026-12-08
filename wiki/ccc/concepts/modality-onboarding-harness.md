---
title: "Modality onboarding — a harness as the adapter to an unseen input space"
type: concept
maturity: draft
created: 2026-12-08
updated: 2026-12-08
related:
  - sources/arxiv-guava-modality-onboarding-2612.10961.md
  - concepts/time-series-native-agent-harness.md
  - concepts/agent-harness-operational-definition.md
  - concepts/agentic-robotics-harness.md
---

## Raw Concept

Question this page answers: when a model must read a modality that was never in its pre-training, does a harness help, and how does it compare with fine-tuning?

Source: arXiv 2612.10961 (GUAVA), which compares seven adaptation methods across five non-text modalities.

## Narrative

### The setting

Text and images are in pre-training. Force, smell, electromyography and molecular descriptors are not, and may never be at internet scale. The question is how to spend a small annotation budget on a new sensor.

### What the comparison says

| Method family | Needs weight updates | GUAVA result |
|---------------|----------------------|--------------|
| In-context only (ICL, RAG) | No | Limited benefit on unfamiliar inputs |
| Parametric (LoRA, KV-prefix, RAG-FT) | Yes | Substantially stronger |
| Agentic harness | No | Substantially stronger, in the same range as parametric methods |
| Specialist model trained on the task | Yes | Reference line |

The practical reading: when the labels are few and the input is strange, a harness that can call tools, reshape data and check its own output is a viable alternative to fine-tuning. It costs no weight update, which matters when the sensor may change next month.

### Three rules for onboarding a modality

1. **Fix the representation first.** The model reads what you hand it. Numeric arrays as numbers, not as prose. This is the same lesson as `@concepts/time-series-native-agent-harness.md`, which found that tokenising time series as text is the failure.
2. **Give the harness the checking job.** Reshape, unit-check, compare against a reference. A harness earns its place when it does work that a single forward pass cannot.
3. **Measure the learning curve before you buy labels.** The fitted R² varies from 0.27 to 0.89 across the five modalities. A steep curve makes annotation cheap; a flat one wastes it.

### What is not established

- The result is from one paper, five tasks, and a simulated or curated setting.
- No cost comparison between the harness arm and the fine-tune arm is reported here.
- No claim is made about text-based agent work. The transfer is the method shape, not the numbers.
