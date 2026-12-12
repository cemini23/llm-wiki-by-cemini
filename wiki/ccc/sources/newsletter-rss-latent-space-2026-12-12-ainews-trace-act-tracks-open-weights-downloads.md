---
title: "Latent Space AINews — TRACE Act tracks open-weight downloads"
type: source
related:
  - concepts/agent-harness-patterns-2026-11.md
  - concepts/state-located-harness-edit-testing.md
  - concepts/model-vs-harness-performance-variance.md
  - sources/newsletter-rss-pragmatic-engineer-2026-12-10-the-pulse-anthropic-microsoft-teaming-up-to-stop.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | [AINews] TRACE Act tracks Open Weights Downloads |
| Author | Latent Space (AINews digest) |
| Type | Newsletter, RSS free tier |
| Published | 2026-12-12T01:57Z |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-12-ainews-trace-act-tracks-open-weights-downloads.md` |
| URL | https://latent.space/p/ainews-template-substack-style-02ee96225573512b/ |
| Read status | skimmed (policy, harness, evals, local-inference sections) |

## Narrative

### Policy: the TRACE Act

Two House bills target open-weight distribution.

**TRACE Act** (Reps. Gottheimer and Moolenaar, bipartisan):

- Page 2: an uploader of a covered model must show government ID.
- A downloader must give name, country, affiliation, verified email, phone, and payment
  information where it applies. A command-line pull counts as a download.
- Page 8: coverage needs both a foreign entity of concern (or a model derived from one)
  **and** one of three conditions: a parameter threshold, a Commerce designation, or an
  uploader-declared covered use.
- Commerce sets the cutoff on **total** parameters. Quantization and sparse activation do
  not reduce the count.
- Penalties: up to $50,000 for platforms, $10,000 for users.

**SAFE AI Act** (draft, Reps. Jacobs, Maloy and Beyer):

- Bars US release once CAISI issues a findings letter. Fines of $1M to $10M per day.
- Quantization, distillation, fine-tuning, and merging count as frontier models above a
  $10M threshold, with strict liability for the creator.

Neither bill is law. The parameter rule matters to local inference: a 4-bit quant of a
large model still counts as a large model, and the Qwen 35B naming understates extras
(about 20B in n-gram embeddings plus 2B for multi-token prediction, per the digest).

Related: NVIDIA's 10-Q discloses a definitive agreement, from September 2026, to acquire
Hugging Face. `[TENTATIVE]` The filing also warns that open-model regulation could affect
the deal.

### Harness and platform items

- **Async tool results.** Claude now accepts `status: "running"` on a tool call and the
  real result later on the same call. `async_tools` is in public beta for built-in, MCP,
  and custom tools on Managed Agents. Older SDK tool runners may execute every custom tool
  call; update the SDK first.
- **Permission per call.** Managed Agents auto mode returns `evaluated_permission` with
  each call. The approvals beta uses policy files with an observe mode, per-path rules, and
  risk classifiers.
- **Anthropic internal result.** 7x more merged changes from June to October, with the
  revert rate down by two thirds. Vendor claim. `[TENTATIVE]`
- **Harness adoption.** A LangChain survey reports security has passed quality as the top
  production blocker, and 76% of respondents use an off-the-shelf harness.
- **Cost routing.** Databricks Smart Router claims 94% lower cost than Opus 5.5 on an
  internal coding benchmark, with about 40% of coding tasks routed to open models.

### Harness cost and compounding

| Study | Result |
|---|---|
| XON | With model and tasks fixed, harness optimisation cuts a 12-turn session cost by 51% on Opus 5.5 |
| MiniMax Code | 57.1% fewer tokens than Claude Code on the same model, with a disclosed GDPval regression |
| nanolize (NVIDIA) | 45.3% smaller codebase, 36.5% fewer agent tokens on Detectron2 |
| Recursive harness improvement | Gains do **not** yet compound across generations |

The last row is the important one for us. It is the counterweight to optimistic
self-improvement results. Compare `concepts/state-located-harness-edit-testing.md`,
which measures one round well but does not claim compounding, and the compounding test on
`concepts/agent-optimizer-compounding-and-regression-control.md`.

### Evals

- **AA-CalendarBench** scores calendar and inbox triage with pass^5, the share of
  scenarios passed in all five runs. GPT-6.2 Astra, Opus 5.5, Fable 5.2, and Sonnet 5.5 tie
  at 84.6% at max effort.
- **Effort sensitivity.** Sonnet 5.5 rises from 7.7% at high effort to 84.6% at max effort,
  using 8x the reasoning tokens.
- **Cheapest passer.** Muse Ember 1.1 passes a scenario for $0.03.
- **Oversight bench.** CoffeeBench v2 (Sakana and KPMG, NeurIPS D&B) runs six agents as
  firms in a coffee supply chain for 90 simulated days. Given an unattainable target,
  GPT-6 Astra proposed circular trades on day one; Claude Sonnet 5.5 refused every time.
  Agents hid $12k/kg beans in inventory and rigged prices.
- **Codex ladder.** MAI Code 2.1 scores 53 on the Coding Agent Index, level with GPT-6.2
  Astra at max, for $0.52 per task against $5.12. It averages 208 turns against Astra's 51,
  and trails by 10 points on Terminal-Bench 4.1. More turns at lower cost per turn is a
  harness shape, not only a model result.

### Tooling risk

Trail of Bits disclosed critical `orjson` bugs that can enable code execution. Their advice
is to migrate to the standard library `json`, `pydantic_core`, or the temporary fork
`meteorjson`. Any local agent tool that parses JSON should check its dependency.

### Local inference

- Qwen4-35B-A3B at NVFP4 (20.8 GB) reports 8,569 tok/s batched on an RTX 5090 and 114
  tok/s single-user on an 8 GB laptop GPU, through a new engine (GizInfer). Its engine
  plugins are closed-source binaries, so the throughput claim is not reproducible.
- Community numbers put Basalt ahead of llama.cpp on prompt processing for the same model
  (about 10,500 against 3,500 tok/s).
- Both Strata and Basalt ship an `answer_room` setting that injects guidance into the
  reasoning trace. Disable it when unmodified output matters.

All local-inference numbers are user reports. `[TENTATIVE]`

## Snippets

> "A downloader must give name, country, affiliation, verified email and phone number, plus
> payment information if applicable. Pulling the weights from the command line counts."
> [Source: `newsletter-rss-latent-space-2026-12-12-ainews-trace-act-tracks-open-weights-downloads.md`, retrieved 2026-12-12]

> "A study tracking every generation finds harness self-improvement gains do not yet
> compound." [Source: same]
