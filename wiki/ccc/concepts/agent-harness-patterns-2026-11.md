---
title: "Agent harness patterns, November 2026 — port discipline, policy layers, and CPU inference"
type: concept
related:
  - "@osint-wiki/sources/2026-11-29-deep-research-multi-wiki-batch-link-eval.md"
  - "@osint-wiki/concepts/agent-link-evaluation-gates-v1013.md"
  - concepts/agent-verification-patterns.md
  - sources/newsletter-rss-latent-space-2026-12-06-top-100-papers-of-2026-neurips-2026-preview-with.md
  - sources/newsletter-rss-latent-space-2026-12-12-ainews-trace-act-tracks-open-weights-downloads.md
  - sources/newsletter-rss-latent-space-2026-12-12-ainews-gpt-63-astra-openais-11th-birthday-gift-i.md
  - sources/newsletter-rss-latent-space-2026-12-10-inside-lovable-engineering-the-13b-vibe-coding-m.md
  - sources/newsletter-rss-latent-space-2026-12-17-how-langchain-runs-its-own-ai-agents-harrison-ch.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Five harness and inference items were graded Context in the 2026-11-29 batch, plus one
Watch. The question this page answers: **which harness mechanics are worth copying into
our own rules?**

Source: @osint-wiki/sources/2026-11-29-deep-research-multi-wiki-batch-link-eval.md.

## Narrative

### The set

| Tool | Licence | What it encodes |
|------|---------|-----------------|
| `google/skills` — migrate-to-rust | Apache-2.0 | A four-stage port discipline |
| `anomalyco/opencode-rune` | MIT | Rust/WebGPU renderer, SQLite mmap draft journal, lazy CEF sidecar |
| `mmparko/dsh-purge` | MIT | Separating a runtime policy layer from the harness |
| `google-gemini/demolab` | Apache-2.0 | Interactive demo craft for API demos |
| `sudo-py-dev/reclaim` | **NOT FOUND** | Read-only deleted-file recovery |
| `opensetlabs/openset-llm` | MIT | CPU-only LLM inference (Watch) |

### The strongest idea — port order from `migrate-to-rust`

The procedure is one line, and it is the correct one:

> **pin a golden-output multi-seed baseline first, map second, port third, optimize
> last.**

Every failed port we have measured this month failed at one of those steps:

- CeminiParlays' copula port was correct and **slower** — it optimized last, found no
  win, and correctly stayed on Python (`83bcc97`).
- game-time's raid and AI ports were correct and slower for the same reason — small
  functions cannot amortise the boundary crossing (`298c8a1`).
- Only economy won, at 1.92x, because it was big enough to pay for the crossing.

The missing step in our own practice was **baseline first**. A golden-output multi-seed
baseline is what makes "the port is slower" a measurement rather than an impression.
See @concepts/agent-verification-patterns.md for the differential-oracle half of the
same discipline.

### Policy separation from `dsh-purge`

The idea: keep the **policy layer** — what an agent may touch — separate from the
harness that executes it. Then a policy change is a config edit, not a code change in
the runner.

That is the same shape as our `allowlist.rs` in Atto: the tool allowlist lives apart
from the spawn path.

### CPU-only inference — the Watch item

`openset-llm` runs a model on plain CPUs with no GPU, at 8 GB. MIT, 2.4k stars.

The plausible use is a Linux node with no accelerator — the egress box, or a low-cost
lab node. The blocker is model availability: the current abliterated checkpoints are
GPU-shaped. Watch until a ternary or CPU-friendly abliterated build exists.

Do not adopt it for the laptop: a Mac already runs Ollama well, and a second CPU
runtime buys nothing.

### The unlicensed one

`sudo-py-dev/reclaim` shows **NOT FOUND** for its licence. Useful as a reading
reference for deleted-file recovery; nothing may be copied from it.

### What none of them change

Gate 3 still freezes new local harness wiring. All five are reading material.

## Snippets

> Pin a golden-output multi-seed baseline first, map second, port third, optimize last.
> [Source: Multi-Wiki Batch Link Evaluation.docx, URL 6]

## Dead Ends

- **Porting without a baseline.** Then "it is slower" is an opinion.
- **Optimising while porting.** Two variables, no attribution.
