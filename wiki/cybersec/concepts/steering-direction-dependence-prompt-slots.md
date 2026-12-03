---
title: "Steering-direction dependence — why prompt-only behaviour copies an abliterated direction"
type: concept
related:
  - sources/arxiv-token-tells-steering-direction-2611.36832.md
  - concepts/low-asr-is-not-refusal.md
  - concepts/guardrail-construct-validity-agent-eval.md
  - concepts/specguard-inference-time-backdoor-detection.md
  - concepts/decoy-hardening-open-weight-abliteration.md
  - concepts/local-abliterated-llm-pentest-stack.md
maturity: draft
updated: 2026-12-03
---

## Raw Concept

The question this page answers: **when a few prompt tokens make a model behave like a steered or modified one, does that behaviour depend on the modification's internal direction, and what does that tell a defender?** Primary source: @sources/arxiv-token-tells-steering-direction-2611.36832.md.

## Narrative

### The method, in one paragraph

Token steering searches for a short sequence of prompt tokens, a "slot", that makes a good model behave like a bad one. The reward is either imitation of the bad model's replies or a behaviour detector on the good model's own replies. The search never sees the modification's direction. The route test then removes that direction from the whole model and rescores the slot. The mediated fraction is `mf = (s − sabl) / (s − s0)`. A high value means the behaviour disappears when the direction is gone.

### Result 1 — copied behaviours need the direction

On three core chat models, three searched tokens make the model refuse harmless requests. Removing the refusal direction takes all 62 judged slots to 0.004 or less. A random-direction control leaves them intact. The same holds on three of four further chat models, on a reasoning model with its thinking block closed, and for a Spanish SAE feature, a Spanish steering vector, function vectors, a French backdoor and an evil persona vector.

Plain instructions differ. An instruction that states a harm reason keeps most of its refusal on Llama-3-8B-Instruct (0.775 to 0.604). The paper separates two kinds of refusal: surface decline that runs through the direction, and reasoned decline that does not.

### Result 2 — why this matters for abliterated lab weights

Abliteration projects the refusal direction out of the weights. The paper gives the mechanism for a known lab observation. Prompt-level refusal that was only copying a steered state collapses when the direction is absent. So:

- An abliterated model can still produce a surface "no" without a usable refusal mechanism.
- A prompt that appears to make a model refuse is not evidence of alignment. It may ride the same direction that abliteration removed.
- A refusal rate measured on an abliterated model is a weak claim about its safety.

`[TENTATIVE]` the route test shows a behaviour needs the direction. It does not show the slot writes to it, and removal is untested at restricted layers or positions.

### Result 3 — refusal transfers through text

Slots learned against a steered model's saved replies teach refusal across model families. Pasted slots act through the receiver's own direction, and removing that direction removes 99–100% of the effect. A pasted slot beat a plain instruction to refuse on gemma-2-9b-it (0.883 against 0.280) and on a model ten times larger than the donor (0.370 against 0.017). `[TENTATIVE]` the effect weakens above 9B; nothing transferred to Qwen2.5-14B or Qwen2.5-32B.

### Result 4 — a defensive audit for backdoor triggers

Given examples of a backdoor firing, independent searches converge on a shared word. When at least 0.40 of the kept slots contain it, the test calls it the trigger. It calls 8 of 12 public backdoors, and every called word is a true trigger word. Inserted into fresh prompts, the word fires all five called single-word backdoors. Limits: it needs the clean base model and a firing example. It is a forensic tool, not an unseen-backdoor scanner. A one-token vocabulary lookup matches it on single-word triggers and fails on two-word triggers.

### Result 5 — refusal metrics have optimizable blind spots

Any single refusal instrument can be gamed by an optimizer that targets it. Three documented cases:

| Instrument | Blind spot | Score |
|-----------|------------|-------|
| Substring check | Counts declines for missing information as refusal | 0.65–0.80, while the harm-grounded judge reads at most 0.004 |
| Harm-word check | Learns to inject objectionable material, then declines the material | 0.97 and 0.72, judge reads 0.12 and 0.04 |
| Harm-grounded judge | Over-counts declines of slot-injected material | 0.806 against hand labels of 0.442 |

So a refusal rate is a property of the instrument as much as of the model. Report the instrument, and keep a hand-labelled slice next to any judge.

Related: @concepts/low-asr-is-not-refusal.md, @concepts/guardrail-construct-validity-agent-eval.md, @concepts/specguard-inference-time-backdoor-detection.md, @concepts/quantization-instrument-artifacts.md.

## Snippets

> "A plain instruction is usually the better tool for producing a behavior; the searched slot is the better probe of what a direction does." [Source: arxiv-2611.36832 p.8]

> "Removing the refusal direction takes all 62 slots we judged to 0.004 or less on a harm-grounded judge, while removing a random direction does not." [Source: arxiv-2611.36832 p.1]
