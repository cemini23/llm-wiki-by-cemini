---
title: "eval 2026-12-13 URL 9 — vshulcz/deja-vu (Context, HARNESS_PILOT)"
type: source
related:
  - concepts/agent-memory-stack-comparison.md
updated: 2026-12-13
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | vshulcz/deja-vu |
| Source type | URL — GitHub repository. URL 9 is one section inside the Cemini Multi-Wiki Repo Evaluation (batch 2026-12-13) |
| URL | https://github.com/vshulcz/deja-vu |
| Licence | **MIT** confirmed through the GitHub API on 2026-12-13 |
| Stars / commits / issues | **1,829 stars**. Last push **2026-12-13**. v0.25.x line, active daily. 25 open issues, 4 open PRs (the document recorded 1,763 stars on 2026-12-08) |
| Tier | **Context** |
| Harness verdict | **HARNESS_PILOT** |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Repo Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-13 |
| Read status | skimmed (evaluation document, Phase-0 licence confirmation) |

## Narrative

A single Go binary for zero-cloud local session memory across 53 coding agents, including Claude Code, Cursor, Codex, OpenCode, Gemini CLI, Hermes and DSH. It indexes existing on-disk session transcripts in place into an append-only inverted index and SQLite FTS5 under `~/.cache/deja`. It makes zero LLM calls and costs $0 in API fees.

It offers a terminal TUI and a CLI: `deja wip`, `deja blame`, `deja origin`, `deja how`, `deja fix`, `deja friction`, `deja restore` and `deja handoff`. It also has lifecycle hooks, one multiplexed MCP tool (about 477 schema tokens per turn), pre-compaction recovery packets that survive `/compact` and context resets, file-staleness warnings, decision-rejection tracking (`deja promote --state rejected`), secret redaction at index time, encrypted SSH sync, and a full offline mode (`DEJA_OFFLINE=1`).

### Phase-0 confirmation — 2026-12-13

Phase-0 passes the item. The licence is **MIT**, the star count is **1,829**, and the last push is **2026-12-13**. The HARNESS_PILOT stands.

### Why HARNESS_PILOT

It is the strongest Track B candidate in the batch. It is MIT and local-first, with `DEJA_OFFLINE=1` and index-time secret redaction. It indexes retroactively from day one across Claude Code, Cursor and 51 other harnesses. It has purpose-built `/compact` recovery. It is mature at the v0.25.x cadence. It clears all four Gate #3 checks.

The self-reported benchmarks are strong and need independent confirmation: 58% fewer tokens on repeated repository work (53,558 against 126,222 cold), 97.2% R@5 on LongMemEval-S, 13.6 s to index 19,195 sessions, and 0.7 ms in-process lookup.

### Bloat delta — net-additive, with one condition

The bloat delta is **net-additive**. The addition is one Go binary in `~/.local/bin/deja`, a `~/.cache/deja` index, and an optional 477-token MCP tool. It becomes **net-negative only if it replaces ad-hoc handoff notes** and repeated post-`/compact` re-prompting. That conditional is the part the bake-off decides. The pilot must show that the index replaces those notes, not that it adds a second store beside them.

### Bake-off gate

Run a bounded 7-day pilot with `DEJA_OFFLINE=1`, starting in CLI plus pre-compact hook mode. Benchmark the MCP tool separately. Confirm three things:

1. Zero secret or PII leakage in `~/.cache/deja` across atto, collectibles and seo-pulse transcripts.
2. Peak RAM stays well below the cold-build spikes in issue #5571 (2.4 GB at 12k stores, 4.9 GB at 40k stores).
3. A measurable cut of at least 20% in post-`/compact` recovery and cross-session re-explanation tokens across five real tasks.

Keep the optional semantic tier and SSH sync disabled during the pilot.

### Open questions

- `[NEEDS VERIFICATION 2026-12-13]` The 58% token reduction and the 97.2% LongMemEval-S R@5 are self-reported, with no independent replication. Validate them on our own multi-repo transcripts during the pilot.
- `[OPEN QUESTION 2026-12-13]` The SKILL.md untrusted-framing rules are untested against prompt injection from recalled logs. Test them in the pilot.
