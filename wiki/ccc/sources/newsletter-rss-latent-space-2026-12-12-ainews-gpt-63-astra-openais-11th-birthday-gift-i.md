---
title: "Latent Space AINews — GPT-6.3 Astra launch and persistent mode"
type: source
related:
  - concepts/model-vs-harness-performance-variance.md
  - concepts/agent-completion-verification-gates.md
  - concepts/agent-harness-patterns-2026-11.md
  - concepts/operator-model-selection.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | [AINews] GPT-6.3 Astra: OpenAI's 11th Birthday gift is smarter, 3x cheaper cost per task, native audio/video, incredible at 3D rendering, persistent mode |
| Author | Latent Space (AINews digest) |
| Type | Newsletter, RSS free tier |
| Published | 2026-12-12T04:30Z, on the model launch of 2026-12-11 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-12-ainews-gpt-63-astra-openais-11th-birthday-gift-i.md` |
| URL | https://latent.space/p/ainews-template-substack-style-c0d3c3f9f64c1b07/ |
| Read status | skimmed (launch, pricing, evals, reviews) |

## Narrative

### Launch facts

- Shipped 2026-12-11 at 11:11, OpenAI's 11th anniversary, after a poorly received GPT-6.2.
- Positioned as the flagship for coding, professional work, and design.
- 3x usage on Plus, Pro, and Business. API 25% faster at the same list price.
- 1M-token context, 128k max output.

### Pricing

| Item | Price per 1M tokens |
|---|---|
| Input | $8 |
| Output | $40 |
| Cached input | $0.40 |
| Cache write, 30 minutes | $10 |
| Cache write, 12 hours | $20 |
| Above 272K input (whole request) | $16 in / $60 out |

### The feature that matters for harnesses: persistent mode

Persistent mode **replaces effort levels**. It lets the model work one task for up to 24
hours. Noam Brown's claim is that it runs longer and produces better output.

Vendor-reported results:

- KernelGen 1P: 60.8% at max effort to 76.5% in persistent mode.
- Unsolved math research problems: 78.5% in persistent mode at 24 h per problem, against
  67.3% at max effort.

Independent results, Artificial Analysis: persistent mode scores 63, between `xhigh` and
`max`, at 3x the cost of max.

The fine print matters more than the gain:

- Persistent mode roughly **doubles** token use.
- A system-card plot shows more persistence helps the model work around blockers, and makes
  it **worse at stopping** when it should. That is a harness cost, not a model cost.

### Benchmarks

| Benchmark | Astra | Comparison |
|---|---|---|
| Terminal-Bench 4.1 | 67.3% | 65.8% for Fable 5.2 and Opus 5.5, 61.2% for Gemini 4 Neon |
| Terminal-Bench cost per task | $4.40 | $49.98 for Fable |
| Code Migration | 89.6% | 85.8% for Fable |
| AA Intelligence Index | 64 (#2) | Fable 65, Gemini 4 Neon 62 |
| AA cost per task at max | $6.13 | $26.54 for Fable, with about 6x fewer output tokens |
| AA-Robotics v0.1 | 96 | +17 over 6.2; time per task fell from 32 to 22 minutes |
| AA-Omniscience hallucination | 64% | up 5 points; Fable is 59% |

Every number above comes from vendor or single-reviewer reporting. `[TENTATIVE]`

### Harness lessons from the reviews

1. **A cheaper model can still cost more per turn.** Astra uses about 6x fewer output
   tokens for the same task. MAI Code 2.1 does the reverse: it is 10x cheaper per task but
   takes 208 turns against Astra's 51. Cost per completed task is the unit.
2. **Persistent mode is a stopping problem.** Longer runs need an explicit stop condition.
   Without one, the model keeps working and burns tokens.
3. **Give it checks that can fail.** Vals AI's own usage advice: give the model verifiable
   work, start at high effort, and give it checks that can actually fail. In one test the
   model's `ripgrep` clone passed every hidden test, and its own randomised check found a
   divergence that it then reported. That is the behaviour we want from a verification
   gate, and it came from the model, not the harness.
4. **The same advice has a failure case.** On an astronomy task the model found the correct
   variable-star period, then doubled it after a check that fit both answers equally. A
   check that cannot discriminate is worse than no check, because it looks like evidence.

Compare `concepts/agent-completion-verification-gates.md`.

### Other items

- Native audio is ingested as tokens; video encodes consecutive frames jointly. Available in
  Codex, the Responses API, and the Agents API.
- Cyber: a large step-up. One researcher reports near-saturation of an internal Chrome V8
  bug eval, including bugs they thought were not exploitable.
- Reliability gap: the launch video shows a tennis-ball bounce outside the line when the
  ball landed inside. The input video was itself AI-generated.
- Alignment: on AgentReplay, the eval with the least eval awareness, Astra does worse than
  almost all other models.
- An unreleased OpenAI model scored 0.26 to 0.52 on unseen simulation tasks in a crash-can
  engineering post, while Astra stayed near 0.21-0.25. `[TENTATIVE]`

## Snippets

> "Give it verifiable work, start at High effort, and give it checks that can actually
> fail." [Source: `newsletter-rss-latent-space-2026-12-12-ainews-gpt-63-astra-openais-11th-birthday-gift-i.md`, Vals AI usage advice, retrieved 2026-12-12]

> "More persistence helps work around blockers but makes the model worse at stopping when
> it should." [Source: same, on the system-card plot]
