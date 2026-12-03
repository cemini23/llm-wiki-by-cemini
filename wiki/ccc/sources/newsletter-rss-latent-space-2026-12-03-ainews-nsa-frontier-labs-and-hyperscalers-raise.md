---
title: "Latent Space AINews — NSA post-quantum alert, Freehand minimal harness"
type: source
related:
  - concepts/minimal-single-tool-agent-harness.md
  - concepts/cross-harness-tool-use-evaluation.md
  - concepts/benchmark-maintenance-debt.md
  - concepts/harness-adapter-frozen-policy-specialization.md
  - concepts/model-vs-harness-performance-variance.md
updated: 2026-12-03
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | [AINews] NSA, frontier labs and hyperscalers raise highest alert to move to post-quantum cryptography |
| Publisher | Latent Space (AINews roundup) |
| Published | 2026-12-03 |
| File | `newsletter-rss-latent-space-2026-12-03-ainews-nsa-frontier-labs-and-hyperscalers-raise.md` |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-03-ainews-nsa-frontier-labs-and-hyperscalers-raise.md` |
| URL | https://latent.space/p/ainews-nsa-frontier-labs-and-hyperscalers-raise-highest-alert-to-move-to-post-quantum-cryptography-n/ |
| Read status | skimmed (lead items plus harness section) |

## Narrative

Two distinct stories. The lead is a security story that belongs to the cybersecurity wiki. The second is the most useful harness result in this batch.

### Lead story: post-quantum migration — cross-wiki

The NSA told owners and vendors of US national security systems to accelerate migration to post-quantum cryptography "immediately", citing cryptography discoveries that frontier AI labs disclosed privately. The warning followed Anthropic's CIRG lattice-cryptography paper. Cloudflare, Amazon, Anthropic, Apple, Google, Microsoft, OpenAI and Oracle jointly backed faster adoption of the NIST post-quantum standards. A separate NSA, CISA and White House statement puts the current risk short of an immediate and widespread threat, but calls for expeditious upgrade.

CNSA 2.0 no longer permits anything below AES-256 and SHA-384/512 for general use. Cloudflare reports that 73% of human traffic reaching its network already uses post-quantum key agreement.

**Routing.** This item is a candidate for `@cybersecurity-wiki`. It was not written there, because this run is scoped to `wiki/ccc/`. The ccc-relevant part is narrow: private disclosure by frontier labs became a government action within days, which is a supply-chain timing fact, not a harness fact.

### The harness result: Freehand

**Freehand** (Microsoft Research) is a minimal agent harness: a **~200-word prompt**, **one bash tool**, self-managed context, and a cost meter. With frontier models it reports beating Codex, Claude Code and Gemini CLI in **all 11 settings**, averaging **+5.1 points at 49% lower cost**.

The paper's own caveat is the important line: **first-party harnesses win again with lower-tier models.** So the minimal harness advantage holds at the top and reverses lower down.

Corroboration from the same issue: a separate Hugging Face Harness Leaderboard finds that lab-native harnesses **do not necessarily top results on the lab's own models**.

All figures are single-source vendor or paper claims. `[TENTATIVE]`

### Adapter and benchmark items

- **Inkling 2 Mini adapters:** on Hermes Agent, SWE-Bench Pro pass@3 rose from 72% to 84% with **40% fewer tokens**. AtomicChat QLoRA cut output tokens 38% and agent time from 33 to 25 minutes.
- **Benchmark gap:** Inkling 2 Mini scores 71.6% on Terminal Bench 2.1 but 5.6% on TB 4.0, attributed to **RL environment coverage** rather than model capability.

That gap is the clearest benchmark-maintenance datapoint in this batch: two versions of one benchmark measure different things.

### Fit here

- Freehand is the strongest case for stripping a harness back, and the caveat bounds it.
- The TB 2.1 versus TB 4.0 gap warns against reading a single benchmark version as a stable capability measure.

## Snippets

> "Freehand (Microsoft Research): A minimal agent harness with a ~200-word prompt, one bash tool, self-managed context and a cost meter. It beat Codex, Claude Code and Gemini CLI in all 11 settings with frontier models, averaging +5.1 points at 49% lower cost." [Source: newsletter-rss-latent-space-2026-12-03-ainews-nsa-frontier-labs-and-hyperscalers-raise.md]

> "Caveat: First-party harnesses win again with lower-tier models." [Source: same]
