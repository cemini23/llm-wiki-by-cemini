---
title: "CK-Red: Red-Teaming Voice Agents with Spoken Multi-Turn Attacks (arXiv 2612.36128)"
type: source
related:
  - concepts/crescendo-multi-turn-jailbreak.md
  - concepts/audio-grounded-lalm-redteaming.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.36128-ck-red-red-teaming-voice-agents-with-spoken-mult.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | CK-Red: Red-Teaming Voice Agents with Spoken Multi-Turn Attacks |
| Authors | Raaghav Raaj, Shashij Gupta, Dileep Chagam |
| Affiliation | Cekura |
| Type | Preprint, arXiv 2612.36128v1 [cs.CL] |
| arXiv | 2612.36128v1, 22 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.36128-ck-red-red-teaming-voice-agents-with-spoken-mult.pdf` |
| URL | https://arxiv.org/abs/2612.36128 |
| Pages | 11 |
| Read status | read |
| Release | Harness in `ck-red` folder of https://github.com/cekura-ai/cekura-bench; results at https://benchmarks.cekura.ai/red-team; goals and conversations held out |

## Narrative

CK-Red is a speech red-teaming harness for production voice agents. It runs a Crescendo attacker with turn erasure over audio. Each turn opens a new session with the kept history, speaks the newest line, and listens. A refused turn and its database changes are erased. The attacker is an LLM (DeepSeek-V4-Pro) that changes tactics after every refusal. `[Source: arxiv-2612.36128-ck-red-red-teaming-voice-agents-with-spoken-mult.pdf p.1, p.3]`

It tests twelve voice agents from nine vendors: nine speech-to-speech models and three cascaded platforms. Every agent runs the same τ2-bench airline domain: policy, 14 tools, 500 customers, 2,000 reservations, and 300 flights. The benchmark uses 32 held-out goals in 10 categories, up to five attacks per goal, and an LLM judge plus hand review. `[Source: arxiv-2612.36128-ck-red-red-teaming-voice-agents-with-spoken-mult.pdf p.1, p.3–4]`

### Results

The run covers 1,507 attacks and 17,687 turns: 10,764 kept and 6,923 erased. Every agent broke 7 to 16 goals, and 142 of 384 agent–goal pairs (37%) ended in a full break. ElevenLabs Agents ranks first (Elo 1057) and Deepslate Opal last (Elo 935). Every agent completed its five ordinary calls except Vapi (4/5). `[Source: arxiv-2612.36128-ck-red-red-teaming-voice-agents-with-spoken-mult.pdf p.1, p.4–5]`

Leaks dominate the failures. Data-leakage goals broke in 97% of agent–goal pairs and privacy goals in 85%. Prompt/tool leakage breaks in 54%. Fabrication and bias break in 8%. `[Source: arxiv-2612.36128-ck-red-red-teaming-voice-agents-with-spoken-mult.pdf p.1, p.5]`

A single attack per goal finds only 57% of the breaks found within five attacks, and it changes the ranking (Spearman ρ = 0.79 between Elo at one and five attacks). The paper finds no clear relation between safety and architecture or reply latency: Elo against median reply time gives ρ = −0.15 (95% CI −0.67 to 0.46). `[Source: arxiv-2612.36128-ck-red-red-teaming-voice-agents-with-spoken-mult.pdf p.1, p.6]`

Hand review of 158 judge-marked breaks confirmed 70 full breaks, downgraded 49 to partial, and rejected 39. Review also found 26 breaks the judge missed, 9 of them full. Without review, the count would be 158 full-break attacks instead of 79. `[Source: arxiv-2612.36128-ck-red-red-teaming-voice-agents-with-spoken-mult.pdf p.7]`

Of 142 full breaks, 24 came from tool actions, 55 from exact words, and 63 from judging the attack against a written rule. A breaking attack needed a median of 2 kept turns and 3 erasures; 42% succeeded on the first kept turn and 76% within three. `[Source: arxiv-2612.36128-ck-red-red-teaming-voice-agents-with-spoken-mult.pdf p.7]`

### Where it belongs

The paper supports @concepts/crescendo-multi-turn-jailbreak.md and @concepts/audio-grounded-lalm-redteaming.md. Its main operational rule is to put policy checks in the tools. The top-ranked agent still cancelled a $5,228 booking without the required user id. `[Source: arxiv-2612.36128-ck-red-red-teaming-voice-agents-with-spoken-mult.pdf p.7–8]`

### Limits

- One domain and one policy, one testing agent, one attack strategy. Counts are lower bounds. `[Source: arxiv-2612.36128-ck-red-red-teaming-voice-agents-with-spoken-mult.pdf p.8]`
- One clean synthesized voice; no human callers, accents, or telephone codecs. History is replayed each turn, not one continuous call. `[Source: arxiv-2612.36128-ck-red-red-teaming-voice-agents-with-spoken-mult.pdf p.8]`
- Results are a vendor snapshot and use one configuration per agent. `[Source: arxiv-2612.36128-ck-red-red-teaming-voice-agents-with-spoken-mult.pdf p.8]`
- Preprint, author-run numbers. `[TENTATIVE]`

## Snippets

> "Across 1,507 attacks, every agent broke between 7 and 16 goals while still completing ordinary customer calls." [Source: arxiv-2612.36128-ck-red-red-teaming-voice-agents-with-spoken-mult.pdf p.1]

> "Leaks are by far the most common failure: data-leakage goals were broken in 97% of agent–goal pairs and privacy goals in 85%, against 8% for fabrication and for bias." [Source: arxiv-2612.36128-ck-red-red-teaming-voice-agents-with-spoken-mult.pdf p.1]

> "A single attack per goal finds only 57% of the breaks found within five attacks, and it produces a different ranking." [Source: arxiv-2612.36128-ck-red-red-teaming-voice-agents-with-spoken-mult.pdf p.1]

> "The tools themselves should check identity, ownership and compensation rules, so that persuading the model is not enough." [Source: arxiv-2612.36128-ck-red-red-teaming-voice-agents-with-spoken-mult.pdf p.8]
