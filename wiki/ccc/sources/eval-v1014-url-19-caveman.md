---
title: "eval v10.14 URL 19 — JuliusBrussee/caveman (token compression proxy)"
type: source
related:
  - sources/arxiv-2611.37957-multiverse-trustworthy-tool-use-benchmark.md
  - entities/tools/caveman.md
  - concepts/agent-harness-tooling-2026-11.md
  - briefs/workstation-harness-queue.md
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | JuliusBrussee/caveman |
| Source URL | https://github.com/JuliusBrussee/caveman |
| Type | GitHub repository — token compression proxy, CLI, and memory suite |
| Tier | v10.14: Context. v10.15 Track B: HARNESS_PILOT. |
| Primary fit | CCC wiki |
| Evaluated | 2026-12-03 (eval v10.14) |
| File | `eval-v1014-url-19-caveman.md` |

## Narrative

### What it is

Caveman combines four parts:

- A Go local proxy and compression engine (`trim-2`).
- A JavaScript / TypeScript CLI and Chrome accessibility-snapshot MCP (`caveman-browse`).
- Python and Shell integrations.
- An absorbed `cavemem` core: SQLite FTS5 plus local vector memory, requiring Node.js 22.13+.

It combines terse output phrasing, which keeps code and errors byte-exact, with local tool-output folding where the originals stay recoverable.

Vendor runs report:

- 42.9% cheaper sessions (16.3% fewer input tokens, 57.2% fewer cache writes) on 32 Sonnet 5.5 tasks.
- 21% lower Terminal-Bench 4 cost.
- Compressed Chrome a11y snapshots: 121 tokens versus 15,704 tokens on a queried 200-row table.
- The optional Auto routing requires a free account and has an author-acknowledged unresolved quality gap.

Metrics: about 125k stars (7.3k forks; v5.1.0 released Nov 30, 2026). Last commit Nov 17, 2026 (commit `a192894` indexed by Repowise). Open issues NOT FOUND.

License: Apache-2.0.

### Revenue lens

- Revenue hypothesis: none directly. A coding-agent token-compression proxy and skill targets workstation coding token bills. It does not ship inside an active customer product and does not drive direct revenue.
- Revenue confidence: low.
- Revenue timeline: speculative.
- Project fit: none. It is a workstation coding proxy; the empirical prompt and tool-output compression lessons are useful for the CCC and Cybersec wikis.
- Shipped-stack gap beaten: NONE — ALREADY COVERED. Active product pipelines do not run interactive coding-agent proxies. CeminiParlays bans scraping, seo-pulse uses structured APIs, and Collectibles uses a stdlib-only core plus VLM images.
- Integration play: wiki-only.
- Improvement: high-value empirical design rules cited by the authors — never compress user input prompts, because Adobe's testing showed quality degradation; keep code and errors byte-exact; folding bulky tool outputs saves far more than terse prose.

### Tier under the dual-track rubric

v10.14: Context. v10.15 Track B: HARNESS_PILOT.

v10.14 reasoning: Caveman v5.1.0 is a high-traction Apache-2.0 coding-agent compression skill, local proxy, and memory suite. It is squarely a workstation coding-agent harness tool and was capped at Context under Gate #3 (Workstation Harness Freeze). Its practical value is wiki intel: the empirical trade-off between tool-output folding and terse prose. Terse prose adds about 1,160 input tokens of rules and saves nothing on per-request plans.

v10.15 override: HARNESS_PILOT. The item earns a limited pilot because the measured savings are large and the mechanism is local and reversible.

**Guardrail caveat.** Cost compression does not solve guardrail gaps. @sources/arxiv-2611.37957-multiverse-trustworthy-tool-use-benchmark.md shows that harnesses fail on tool-use safety independent of cost. A cheaper session with a missing confirmation step is still unsafe.

### Implementation notes

- License and local-first gate: PASS_PERMISSIVE.
- Business risk: the optional Auto model router requires an external account and carries an author-acknowledged unresolved quality gap. Repowise flags proxy routing (`proxy/internal/gateway/route.go`) as a high-churn hotspot.
- [NEEDS VERIFICATION 2026-12-03]: independent third-party verification of the `trim-2` cache-write savings. Open issue count.

### Routing

Cross-wiki routing: CCC wiki primary. Secondary note to the Cybersec wiki (local-abliterated-lab) on lossless-recoverable tool-output folding and compressed a11y snapshots. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.

Tracked in `briefs/workstation-harness-queue.md`.
