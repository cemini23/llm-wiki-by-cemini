---
title: "Prefix-frozen parametric adapters with open-world abstention"
type: concept
related:
  - sources/arxiv-2612.34879-nullslot-open-world-modular-llms-with-hot-swappa.md
  - concepts/conditional-safety-adapter-routing.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

What this page answers: how can a frozen model host many compiled adapters (skills or policies) that can be added, replaced, and retired, while returning to the exact base model when no adapter applies? Primary source: @sources/arxiv-2612.34879-nullslot-open-world-modular-llms-with-hot-swappa.md.

## Narrative

NullSlot keeps the first quarter of the layers free of adapters and puts one default-off adapter ("cartridge") in posterior layers for each compiled skill. The early prefix pool gives one vector `z(x)`. The Pure-1C gate whitens `z(x)` and nominates the top two skills, then checks the margin between them with a Fisher-LDA projection score. If the score is below threshold, the gate abstains and all posterior adapters are bypassed. The gate is calibrated offline by masking one skill at a time. `[Source: arxiv-2612.34879 p.1, p.4–10]`

**Measured results.** On 52 real GitHub `SKILL.md` manuals (312 questions, 1,022 checkpoints), NullSlot doubles checkpoint recall over the frozen base: 24.66% to 48.92% on Qwen3.5-27B and 21.82% to 46.97% on Qwen3-30B-A3B, with 0/905 public activations. It rejects 61/65 (93.8%) queries for uninstalled sibling skills and has 4.25× fewer false activations than calibrated 4B RAG-LoRA (17/65 to 4/65). At 1,000 skills it reaches 71.5%/72.8% exact routing on Core-52 versus 47.4% for the 4B retriever, and paired mount–unmount success is 60.9–70.8% versus 28.2–29.5%. `[Source: arxiv-2612.34879 p.1, p.12–16]`

**Security-relevant design claims.** Nomination and verification are separate, so a retired skill's query falls back to the base model instead of activating a nearby surviving skill. Removal does not edit base weights; across 300 real cartridges, reinstalling 30 removed slots restored 808/808 decisions, and an in-place policy swap had 0/708 routing drift. `[Source: arxiv-2612.34879 p.17–18]`

**Relation.** @concepts/conditional-safety-adapter-routing.md also gates an adapter from a hidden-state score on a frozen backbone. Here the adapter carries a skill or policy, and the gate has an explicit abstain branch. Domain fit to the cybersec wiki is weak to moderate: this is an architecture result, not an attack or defense result.

**Limits.** At most one cartridge per request. Single-turn distillation did not transfer to a 22-task agent diagnostic (2/22 oracle cartridge versus 4/22 frozen base). Unseen near-OOD false-positive rate can exceed nominal α = 0.05 under domain shift. `[Source: arxiv-2612.34879 p.25]`
