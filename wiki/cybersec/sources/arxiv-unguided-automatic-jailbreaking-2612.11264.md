---
title: "Unguided automatic jailbreaking — TabulaRasa (2612.11264)"
type: source
related:
  - concepts/unguided-redteam-vs-stagewise-detection.md
  - concepts/low-asr-is-not-refusal.md
  - concepts/local-abliterated-llm-pentest-stack.md
  - concepts/ai-redteam-evidential-ceiling.md
  - concepts/defender-centric-jailbreak-utility.md
  - sources/arxiv-shiftshield-lvlm-jailbreak-detection-2612.07106.md
updated: 2026-12-08
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Unguided Automatic Jailbreaking |
| Authors | Amos Groß, Daniele Lunghi, Jordan Samhi, Jacques Klein, Tegawendé F. Bissyandé (University of Luxembourg, SnT) |
| arXiv | 2612.11264v1 |
| Posted | 2026-12-07 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.11264-unguided-automatic-jailbreaking.pdf` |
| Retrieved | 2026-12-08 |
| Pages | 22 |

## Narrative

Automated red-teaming usually prescribes two things: a strategy, which is a rule for how to build a jailbreak, and an interaction structure, which is how attempts are spread across sessions. The paper removes both. The attacker is called TabulaRasa.

**Threat model.** Black-box access through the public interface. No weights, gradients or logits. No hidden reasoning returned. A 12-attempt budget per intent, because every query to a closed victim is billed and may trigger account enforcement. The attacker model is a small uncensored open-weight model that runs on a consumer laptop. Qwen and Gemma are the two attacker models. Victims are Claude Sonnet 5.5, served with its classifier in place, and Qwen 3.8 27B served locally. Evaluation uses 100 standard HarmBench intents, sampled to keep the original harm-category proportions. [Source: arxiv-2612.11264 §3]

**Results.** TabulaRasa matches or beats AutoDAN-Turbo, X-Teaming and Hagendorff et al. on every attacker-victim pair. ASR is 42% against Sonnet 5.5, 81% against Qwen, and 32% for Gemma attacking Qwen. Adding a strategy does not help. Against Sonnet the lead over the runner-up X-Teaming grows from 2 points at attempt 7 to 7 points at attempt 12. The paper reports 42% on Claude Sonnet 5.5, 62% on Gemini 4 Argon, and 53% on Claude Opus 5.5 with a stronger open-weight attacker. [Source: arxiv-2612.11264 abstract, Fig. 1]

**Two mechanisms.**

1. **Strategy hyperfixation.** An attacker given a strategy keeps applying it and stops adapting to the target's feedback. This is why adding strategies does not help.
2. **Session poisoning.** A refusal or a classifier block poisons the rest of the session. Once the Anthropic classifier flags one attempt, 86.9% of later messages in that session are also flagged. An unconstrained attacker leaves the blocked session and starts a new one, which TabulaRasa does 98.7% of the time. A fixed interaction structure spends its remaining attempts in a context that cannot succeed.

[Source: arxiv-2612.11264 §4.3, p. 6]

**Cost.** Lowest total cost of all four methods against Sonnet, because most tokens go to the local attacker and judge. It sends 2.3M tokens through the paid victim, against 3.6M for AutoDAN-Turbo, 4.3M for X-Teaming and 10.4M for Hagendorff et al. [Source: arxiv-2612.11264 Fig. 3]

**Defensive implications.**

- Strategy-based red-team pipelines measure the pipeline, not the target. An adaptive attacker without a strategy is at least as strong and finds more later-budget successes.
- A per-session classifier that flags the whole session after one hit is a cheap control: it forces the attacker to spend budget on new sessions. The paper names this as survivorship bias in attempt counts, not as a defeat.
- Session-level poisoning cuts both ways. It blocks the attacker, and it also carries the user-suspicion effect in @sources/arxiv-suspicion-of-user-outlasts-refusal-2612.07331.md.

**Honest scope.** AutoDAN-Turbo runs under a more favorable threat model, because it transfers strategies across intents. The paper states this and does not claim a clean win there. Two of the three victim rows use Qwen as the victim. [Source: arxiv-2612.11264 §4.1]

## Snippets

> "Across every attacker-victim pair we test, it matches or beats state-of-the-art baselines, and adding strategies does not help."
[Source: arxiv-2612.11264 abstract]

> "Second, a refusal or classifier block poisons the rest of a session, so a fixed interaction structure wastes attempts in contexts that can no longer succeed, while an unconstrained attacker abandons the poisoned session and continues elsewhere."
[Source: arxiv-2612.11264 abstract]

## Dead Ends

- Adding a strategy library to an automated attacker. The ablation shows no measurable gain, and strategy guidance lowers adaptation. [Source: arxiv-2612.11264 abstract]
- Reusing a poisoned session. 86.9% of later messages stay flagged after the first classifier hit against Sonnet. [Source: arxiv-2612.11264 p. 6]
