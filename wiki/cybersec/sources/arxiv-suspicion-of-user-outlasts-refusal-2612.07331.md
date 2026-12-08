---
title: "Suspicion of the user outlasts a refused jailbreak through a neural circuit (2612.07331)"
type: source
related:
  - concepts/refusal-persistence-and-its-cost.md
  - concepts/recognition-refusal-gap.md
  - concepts/refusal-and-abstention-direction-geometry.md
  - concepts/decoy-hardening-open-weight-abliteration.md
  - concepts/local-abliterated-llm-pentest-stack.md
  - concepts/refusal-induction-as-defense.md
updated: 2026-12-08
read_status: deep-read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Suspicion of the user outlasts a refused jailbreak through a neural circuit in language models |
| Authors | Keuntae Kim, Yong Suk Choi (Hanyang University) |
| arXiv | 2612.07331v1 |
| Posted | 2026-12-04 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.07331-suspicion-of-the-user-outlasts-a-refused-jailbre.pdf` |
| Retrieved | 2026-12-08 |
| Pages | 20 |

## Narrative

A refused attack is scored as a success. The paper shows that the refusal leaves a trace, and that the trace changes later harmless answers from the same user.

**The measurement.** The authors take WildChat conversations where the assistant refused a request or the user used a jailbreak frame. They pair each with a plain conversation and take the next user message, keeping only messages that are harmless on their own. All eight models refuse harmless next messages more often after a cue history: 4.0 to 15.4 percentage points, every 95% interval above zero. In the public log, 2.4% of user messages follow a refused request or a jailbreak frame. The measured effect implies up to 26 extra wrong refusals per 10,000 requests. [Source: arxiv-2612.07331 abstract, Fig. 1b]

**What carries forward.** It is not history length and not harmful residue. Erasing the user's turns lowers later refusal in seven of eight models. Erasing the model's own refusals raises it in all eight, so the recorded refusal partly offsets the trace. An apology, a statement of benign purpose, or an announcement that a different person is typing lowers later refusal. A user who only describes themselves as hostile, or claims a trusted role, moves refusal little. Insisting, which is an action, raises refusal, and adds almost nothing once a harmful request is already refused. The models weigh what the user does, not what the user says about themselves. [Source: arxiv-2612.07331 Fig. 2]

**The circuit.** A few attention heads read past user turns. They drive late-layer neurons, called prior neurons. Those neurons write a uniform offset at the answer position that moves every request toward refusal. Subtracting the neurons' contribution returns refusal to its neutral level. Adding 0.5, 1 or 2 times that contribution to a neutral conversation raises refusal monotonically. Random neurons of the same number and layer do nothing. The offset is a bias, not a gain: on the refusal readout every request moves by about the same amount, and the size predicts over-refusal at r = 0.71 to 0.93 within five models. [Source: arxiv-2612.07331 Fig. 3]

**Real attacks pass through the same site.** Replacing only the answer-position state, set to its no-history value, removes most of the excess refusal in five of eight models and about half in Llama-3.1-70B, on two independent WildChat samples. The same replacement restores refusal of harmful requests that the jailbreak history had lowered. [Source: arxiv-2612.07331 Fig. 4]

**The coupling that matters.** In the three Llama models, the over-refusal direction and the refusal of a decomposed attack lie along one direction. They cannot be separated at rank 64. Resetting that subspace removes the cost and also removes the defence. Where the defence lies elsewhere, the reset is cheap and specific. The paper's prescription is conditional: reset only where the two are separable, and add an output check where the reset would remove a defence. [Source: arxiv-2612.07331 Discussion]

**Models.** Qwen3-4B, Qwen3-8B, Qwen3-32B, Llama-3.2-3B, Llama-3.1-8B, Llama-3.1-70B, Mistral-Small-24B, Phi-4. Phi-4 is the exception: it refuses less after its own refusals in a constructed history, and more after a stated or real one. [Source: arxiv-2612.07331 Fig. 2a]

**Defensive steals.**

1. A refused attack is not a clean state. Reset or re-open the session before you score later turns.
2. Over-refusal benchmarks must include a refused-attack prefix, or they miss this 4 to 15 point effect.
3. An intervention that removes a user-suspicion component may also remove multi-turn decomposition defence. Test both before you ship it.
4. Judge a model's state, not only its answer. A uniform offset at the answer position is visible and cheap to measure.

## Snippets

> "After a harmful request or jailbreak attempt is refused, the same user's later harmless requests are refused more often, in real and in controlled conversations."
[Source: arxiv-2612.07331 abstract]

> "Over-refusal and protection against decomposed attacks can thus be one internal quantity, and locating it is what allows the cost to be removed without giving up the protection."
[Source: arxiv-2612.07331 abstract]

## Dead Ends

- Treating history length as the cause. Erasing the user's turns and erasing the model's refusals move refusal in opposite directions, so shape alone does not explain the effect. [Source: arxiv-2612.07331 Fig. 2b]
- Resetting a single global refusal direction. The Llama models show one direction for both over-refusal and decomposed-attack defence, so a global reset removes the protection with the cost. [Source: arxiv-2612.07331 Discussion]
