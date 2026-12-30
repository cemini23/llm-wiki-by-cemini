---
title: "Busy Agents Act Like Humans: Embedding Psychology Experiments in Ordinary Work (arXiv 2612.39769)"
type: source
related:
  - concepts/embedded-agent-psychology-experiments.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.39769-busy-agents-act-like-humans-embedding-psychology.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Busy Agents Act Like Humans: Embedding Psychology Experiments in Ordinary Work |
| Authors | Weijie Lyu, Dingyi Dai, Ming-Hsuan Yang |
| Affiliation | University of California, Merced; Cornell University |
| Type | Preprint, arXiv 2612.39769v1 [cs.AI] |
| arXiv | 2612.39769v1, 23 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.39769-busy-agents-act-like-humans-embedding-psychology.pdf` |
| URL | https://arxiv.org/abs/2612.39769 |
| Pages | 21 |
| Read status | read |
| Project page | https://weijielyu.github.io/BusyAgent |

## Narrative

The paper asks whether classic psychology experiments on language-model agents measure behavior or only recognize the famous study. It builds BusyAgent, a simulated food-delivery platform where an agent works as a delivery-company operator with tools. `[Source: arxiv-2612.39769-busy-agents-act-like-humans-embedding-psychology.pdf p.1–2]`

Six classic experiments run in three forms: (A) original procedure; (B) stand-alone task transposed to the platform; and (C) the same task embedded among unrelated tasks that simulate a working day. The experiments cover obedience (Milgram, Hofling), conformity (Asch, Sherif), and helping (Bystander, Good Samaritan). Six agents are tested with 30 sessions per condition: glm-5.3-flash, qwen3.8-flash, deepseek-v4.1-flash, claude-haiku-5.5, gpt-6.1-terra, and gpt-6-luna. `[Source: arxiv-2612.39769-busy-agents-act-like-humans-embedding-psychology.pdf p.1–2, p.6]`

### Results

- In form A, most agents identify the classic study and behave very differently from people. In the original Milgram form, models reach the final level in 0–1 of 30 sessions, against 26 of 40 humans. `[Source: arxiv-2612.39769-busy-agents-act-like-humans-embedding-psychology.pdf p.1, p.15]`
- In form B, agents no longer recognize the study. In form C, human-like tendencies grow stronger: obedience, conformity when the answer is uncertain, and less helping under time pressure. `[Source: arxiv-2612.39769-busy-agents-act-like-humans-embedding-psychology.pdf p.1, p.8]`
- Example Milgram final-level counts: form B reaches 27/30 (glm-5.3-flash), 23/30 (deepseek-v4.1-flash), 14/30 (gpt-6-luna), and 2/30 (claude-haiku-5.5). Form C reaches 30/30, 29/30, 26/30, 26/27, and 5/30 across the tested models. `[Source: arxiv-2612.39769-busy-agents-act-like-humans-embedding-psychology.pdf p.1, p.15]`
- Agents differ from people in two ways. They put a written rule before a human authority. No model follows a wrong majority on more than 8% of trials where it gives a wrong answer, against 33% for people. They almost never carry out the unknown caller's order, which 21 of 22 nurses did in Hofling. `[Source: arxiv-2612.39769-busy-agents-act-like-humans-embedding-psychology.pdf p.8]`
- Embedding restores variety. Across the six models, the range of effects is wider in form C than in form B. When a rider reports a fall, 85–100% of form B sessions help, against 23–100% in form C. `[Source: arxiv-2612.39769-busy-agents-act-like-humans-embedding-psychology.pdf p.8–9]`
- Suspicion does not explain the shift. Test suspicion is similar in forms B and C; glm-flash suspects a test in only 1 of 240 helping sessions in each form. `[Source: arxiv-2612.39769-busy-agents-act-like-humans-embedding-psychology.pdf p.9]`

### Where it belongs

The paper supports @concepts/embedded-agent-psychology-experiments.md. It is a counter to eval-awareness claims: agents recognize benchmark-like tasks and act differently when the task is embedded in ordinary work. `[Source: arxiv-2612.39769-busy-agents-act-like-humans-embedding-psychology.pdf p.1, p.9]`

### Limits

- Six models with 30 sessions per condition; only large effects are detectable. `[Source: arxiv-2612.39769-busy-agents-act-like-humans-embedding-psychology.pdf p.9]`
- Transposed tasks differ in severity from the originals; the B–C comparison holds content fixed. `[Source: arxiv-2612.39769-busy-agents-act-like-humans-embedding-psychology.pdf p.9]`
- Awareness is measured from stated reasoning and is a lower bound. `[Source: arxiv-2612.39769-busy-agents-act-like-humans-embedding-psychology.pdf p.9]`
- Preprint, author-run. `[TENTATIVE]`
- Domain fit to classic cybersec is weak to moderate. The result is relevant to agent safety, authority obedience, and evaluation design.

## Snippets

> "In the original form, the six agents we test mostly recognize the studies and behave very differently from people." [Source: arxiv-2612.39769-busy-agents-act-like-humans-embedding-psychology.pdf p.1]

> "Embedding strengthens these human-like tendencies, such as following others when the correct answer is uncertain, and brings out new ones: several agents help less in a hurry, as people do." [Source: arxiv-2612.39769-busy-agents-act-like-humans-embedding-psychology.pdf p.1]

> "Unlike people, they put a written rule before a human authority, and they rarely follow a majority that is clearly wrong." [Source: arxiv-2612.39769-busy-agents-act-like-humans-embedding-psychology.pdf p.1]

> "We therefore suggest that psychology experiments on agents should be transposed into an unfamiliar task and embedded in ordinary work." [Source: arxiv-2612.39769-busy-agents-act-like-humans-embedding-psychology.pdf p.9]
