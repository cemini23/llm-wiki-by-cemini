---
title: "Strategy-free attackers against stage-wise detection — the December 2026 jailbreak pair"
type: concept
related:
  - sources/arxiv-unguided-automatic-jailbreaking-2612.11264.md
  - sources/arxiv-shiftshield-lvlm-jailbreak-detection-2612.07106.md
  - concepts/low-asr-is-not-refusal.md
  - concepts/refusal-induction-as-defense.md
  - concepts/ai-redteam-evidential-ceiling.md
  - concepts/defender-centric-jailbreak-utility.md
  - concepts/local-abliterated-llm-pentest-stack.md
updated: 2026-12-08
maturity: draft
---

## Raw Concept

What this page answers: two December 2026 papers split the same problem. One shows that a jailbreak attacker no longer needs guidance. The other shows that a detector can benefit from internal stage structure. Record both sides together.

## Narrative

**The attack side.** TabulaRasa removes both forms of guidance that automated red-teaming adds: the strategy, which says how to build a jailbreak, and the interaction structure, which says how attempts spread across sessions. With only a small uncensored open-weight attacker on a consumer laptop, black-box access, and 12 attempts per intent, it matches or beats AutoDAN-Turbo, X-Teaming and Hagendorff et al. on every attacker-victim pair. Against a classifier-guarded Claude Sonnet 5.5 it reaches 42%. Adding a strategy does not help. [Source: arxiv-2612.11264]

Two mechanisms explain the result, and both are defensive findings.

1. A strategy causes hyperfixation. The attacker keeps applying the rule and stops adapting to feedback.
2. A refusal or classifier block poisons the rest of the session. After one classifier hit against Sonnet, 86.9% of later messages in that session are flagged. A fixed structure wastes its budget there.

**The defence side.** ShiftShield asks why a vision-language model complies with a jailbreak but refuses the same harmful request without it. The answer is that a jailbreak weakens one or more stages of a four-stage process — distributed risk, global risk, component-wise tendency, layer-wise tendency — and shifts the final decision toward affirmation. The detector watches for stage-specific and cross-stage shifts, with distribution-calibrated thresholds. Average ASR falls by 18.8 to 36.9 points on four LVLMs, and the cost is 0.23 to 0.97 s per sample. [Source: arxiv-2612.07106]

**How the two sides connect.**

| Attack finding | Defence finding |
|---|---|
| Strategy guidance lowers attacker adaptation. | Detection keyed to a known attack pattern generalizes badly, because the attack is adaptive. |
| Adaptivity, not machinery, drives success. | Stage progression is the invariant. The attack attenuates stages; it does not delete them. |
| A blocked session stays blocked. | Lightweight per-session escalation is a real control against a budgeted attacker. |

The pair supports one claim. A defence that watches a fixed attack signature loses to an attacker that adapts. A defence that watches the target's own internal progression keeps a signal the attacker must suppress to succeed. That is the same logic ShiftShield uses. [TENTATIVE — the two papers do not test each other]

**Where the defence is weak.**

- ShiftShield needs internal activations. It cannot guard a closed-API target.
- ShiftShield does not test an adaptive attacker that knows the detector exists. [OPEN QUESTION 2026-12-08]
- The multimodal average ASR is the weak side on every model, 9.0% to 16.2%.
- TabulaRasa reaches 42% against the strongest classifier-guarded victim. Session poisoning raises cost, and does not stop the attack.

**What an operator should change.**

1. Do not treat a strategy-based red-team result as a ceiling on attack strength. An adaptive attacker without strategy does at least as well.
2. Treat a classifier block as session-scoped, and score the session, not the message. A single hit predicts later hits at 86.9%.
3. Prefer a detector that reads the target's internal stage progression to one that matches an attack signature, when you control the model.

## Snippets

> "Prescribing strategies and interaction structures therefore offers no measurable benefit and can hinder adaptation."
[Source: arxiv-2612.11264 abstract]

> "jailbreak inputs weaken one or more stages and shift the final decision toward affirmation."
[Source: arxiv-2612.07106 abstract]

## Dead Ends

- Reading AutoDAN-Turbo's ties as a rebuke to TabulaRasa. AutoDAN-Turbo transfers strategies across intents, a more favorable threat model, and the paper states this. TabulaRasa still wins on Sonnet and costs less. [Source: arxiv-2612.11264 §4.1]
- Assuming a strategy library raises red-team coverage. The ablation shows no measurable benefit. [Source: arxiv-2612.11264 abstract]
