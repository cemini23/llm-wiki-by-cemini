---
title: "eval v10.15 URL 2 — itsthecsguy/ratchet (tool-call guardrail enforcer)"
type: source
related:
  - sources/eval-v1014-url-08-ratchet.md
  - concepts/agent-harness-tooling-2026-11.md
  - sources/eval-v1015-url-08-weavon.md
  - concepts/agent-prose-audit-protocol.md
  - sources/eval-v1015-image-01-poteto-prose-audit.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Source type | URL — GitHub repository |
| Title | itsthecsguy/ratchet |
| URL | https://github.com/itsthecsguy/ratchet |
| License | MIT. Reported by aitrending.dev and NewsWorldAI. The direct GitHub repo fetch was blocked. |
| Stars / commits / issues | Stars 421 (RepoRanking, Dec 5, 2026) to 610 (drydock.si); 140–181 on Nov 30. Last commit Nov 30, 2026. Created Nov 27–28, 2026. 1 contributor. Issues NOT FOUND (GitHub page blocked); 5 forks and 0 merged PRs as of Nov 30. |
| Tier | Context |
| Harness verdict | HARNESS_WATCH |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### What it is

A single Rust CLI binary. It lints `CLAUDE.md`, `AGENTS.md`, and `SKILL.md` for broken instructions. It also enforces four rule classes at tool-call time: disallowed commands, protected file paths, forbidden patterns in changed code, and required up-to-date tests. The rules cover nine coding-agent harnesses, plus Git pre-commit and CI.

Four modes: shadow, warn, ask, enforce. In enforce mode a block returns a concrete fix command, so the agent can self-correct. The binary runs offline with zero LLM or API calls. Reported latency is about 1.8 ms. That latency number is CLAIMED and was not verified by a direct source audit.

Install: `brew install itsthecsguy/tap/ratchet`.

### Why the verdict is HARNESS_WATCH, not HARNESS_EXTRACT

The idea is strong. Soft prose rules become deterministic checks, and a self-correcting error message costs one round trip.

The maturity signal is weak. The repository is 8–9 days old at evaluation. One developer wrote it. It has 0 merged PRs as of Nov 30, 2026. The latency and nine-harness claims come only from secondary reporting. The direct GitHub fetch was blocked, so the licence file, the hook adapters, and the issue count stay unread.

Gate #3 caps this shape at HARNESS_WATCH: a brand-new single-developer prototype with unverified claims. NewsWorldAI flags abandonment risk explicitly.

### Watch conditions before any pilot

1. 30–60 days of maintainer continuity past the initial viral launch.
2. Direct Rust source audit: licence file, false-positive rate, hook overhead.
3. Shadow-mode bake-off across `Projects/atto/` and `Projects/seo-pulse/`, with p99 latency under 5 ms and a 100% deterministic catch rate on 5 planted hard-ban violations.

### Order of work

Do the prose audit first (@concepts/agent-prose-audit-protocol.md). Delete dead prose and move every compiler-checkable rule into a native lint or test. Only then ask whether residual command and file-path rules justify a runtime hook binary. That keeps ratchet as a second step, not a first one.

### Prior evaluation

The v10.14 batch filed this repository as Context with the licence unverified (@sources/eval-v1014-url-08-ratchet.md). v10.15 adds the MIT claim, the 421–610 star range, and the 1.8 ms latency claim. The verdict is now HARNESS_WATCH on the harness track, Context on the product track.

### Verification still open

- [NEEDS VERIFICATION 2026-12-06] MIT licence file, `Cargo.toml`, hook adapters, open issue count.
- [NEEDS VERIFICATION 2026-12-06] Independent latency and false-positive benchmark. The ~1.8 ms figure and the nine-harness claim rest on secondary coverage only.
