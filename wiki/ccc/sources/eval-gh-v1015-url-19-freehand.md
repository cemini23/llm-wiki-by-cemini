---
title: "eval v10.15 URL 19 — microsoft/FreeHand (minimal agent harness, v0.1.3 alpha)"
type: source
related:
  - concepts/minimal-single-tool-agent-harness.md
  - concepts/harness-de-bloat-4x4-pattern.md
  - briefs/workstation-harness-queue.md
  - sources/newsletter-rss-latent-space-2026-12-08-ainews-top-100-papers-of-2026-and-neurips-2026-f.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|------|
| Source type | URL — GitHub repository |
| Title | microsoft/FreeHand |
| URL | https://github.com/microsoft/FreeHand |
| License | MIT |
| Stars / commits / issues | 2.8k stars, 214 forks. Last commit within 10 hours of the Dec 2026 snapshot. v0.1.3 preview; first release Dec 1, 2026. 24 open issues, 49 PRs. |
| Tier | Context |
| Harness verdict | HARNESS_EXTRACT |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### What it is

Microsoft Research's minimal coding-agent harness (arXiv:2612.02442). It is Python 3.10+ with a CLI and web UI, and an optional Electron desktop preview.

Parts:

- a ~200-word system prompt (7-line `prompt.md`, about 0.35K tokens)
- one bash tool
- self-edited context and memory
- lazy, on-demand skill discovery — only name, description, and path in the first message
- `shell_environment_policy` env-var scrubbing for `*KEY*`, `*SECRET*`, `*TOKEN*`
- `pre_bash` policy hooks
- a per-turn meter for context size, cached-token share, cost, and elapsed time

### Do not pilot the binary

**The evaluation says plainly: do NOT run the raw v0.1.3 alpha binary on the primary workstation.** Record that as a standing instruction, not a preference.

The reasons:

- five-day-old alpha
- zero sandboxing
- zero approval prompts
- commands inherit user credentials
- plaintext session logs
- API-key-only Claude support
- persistent MCP crash bugs

Grade HARNESS_PILOT fails on maturity and on safety.

### Why it still clears Track B

The **principles** are the extract target, not the binary. They carry zero daemons and a **net-negative** bloat delta: they remove always-on prose and eager tool schemas, and they add nothing persistent.

Four principles:

1. **Prompt and MCP-schema diet for frontier models.** Use CLI-first tools and lazy skill pointers.
2. **Tier-aware `/route` scaffolding.** Minimal rails for frontier models. Structured rails for Sonnet-class models.
3. **Per-turn cost, cache, and token visibility.**
4. **`*KEY*` / `*SECRET*` / `*TOKEN*` env-var scrubbing.**

Principle 2 rests on the authors' own negative ablation. Lower-tier models perform worse without scaffolding: Claude Sonnet 5.5 reportedly falls from 41.6% in Claude Code to 34.9% in FreeHand on Terminal-Bench 4. `[TENTATIVE]` That is the actionable routing hypothesis, and it is unverified here.

The paper reports a win over Claude Code, Codex, and Gemini CLI in 11 of 11 frontier settings, at +5.1 points and 49% lower cost. A community issue (#94) reports 44% lower cost after porting the principles to Claude Code on 6 bug-fix tasks. `[TENTATIVE]` Both numbers need our own replication.

### Phase-0 result — 2026-12-06, PASS for extract only

| Check | Result |
|---|---|
| LICENSE file | **MIT confirmed** via the GitHub API licence field, corroborated by the README badge |
| Transitive licences | `uv.lock` scan finds **zero** GPL / AGPL / SSPL / ODbL entries |
| **ISDOW commercial drift** | **Present.** Direct dependencies include `anthropic`, `microsoft-copilot-sdk` and `google-auth`. This is a vendor-integrated agent, not a standalone local tool |
| Maturity | Alpha v0.1.3 |

**This is an extract, not an install.** The vendor SDKs are the reason. Taking four principles costs nothing; deploying the binary would put three vendor integrations into the terminal, which is exactly the kind of dependency the harness gate exists to refuse.

Still unverified, and now narrowed to what actually matters for the extraction:

- the `shell_environment_policy` semantics and `src/freehand/prompt.md` contents — **verified 2026-12-06.** `src/freehand/runtime/shellenv.py` is 43 lines and filters on `inherit` (`all`/`core`/`none`), `ignore_default_excludes`, `exclude`, `include_only` and `set`; the default is off, so `*KEY*`, `*SECRET*` and `*TOKEN*` are kept unless asked for. The docstring states it is not a security boundary. `src/freehand/prompt.md` is 7 lines, about 200 words, and names only one tool: bash. The port is `tools/shell_env_scrub.py`; the result is in @briefs/workstation-harness-queue.md.
- the 49% cost claim and the 44% community-port result `[TENTATIVE]` — both need local replication at the bake-off

### Bake-off gate

Run a 6-task paired A/B test inside the current Claude Code + `/route` workflow across Atlas101, seo-pulse, and collectibles. Compare the current setup against FreeHand-pruned frontier sessions. Keep full scaffolding for Sonnet-tier tasks.

Pass condition: at least 25% net token or cost reduction at parity pass rate.

### Relation to existing wiki pages

@concepts/minimal-single-tool-agent-harness.md already records the headline result from a newsletter. This page adds the source, the safety facts, and the extract gate. The de-bloat framing is @concepts/harness-de-bloat-4x4-pattern.md.

**Corroborating digest, 2026-12-08.** The Latent Space AINews digest reports the same figures from the paper: +5.1 points on average, 49% lower cost, across 11 settings in 5 domains, and weaker models do better with more structure. It is a second carrier of one origin, not a second independent measurement. See `@sources/newsletter-rss-latent-space-2026-12-08-ainews-top-100-papers-of-2026-and-neurips-2026-f.md`.

Routing: Track A is wiki-only. Track B sends it to the workstation-harness rollup as HARNESS_EXTRACT, second of two slots. No cross-wiki route.
