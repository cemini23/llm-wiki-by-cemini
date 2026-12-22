---
title: Workstation harness queue — v10.15 Track B
type: brief
related:
  - concepts/budget-aware-multi-agent-routing.md
  - sources/eval-v1014-url-19-caveman.md
  - sources/eval-v1014-url-02-design-md.md
  - sources/eval-v1014-url-08-ratchet.md
  - sources/eval-v1014-url-06-parallel-code.md
  - sources/eval-gh-v1015-url-19-freehand.md
  - sources/eval-gh-v1015-url-06-icm-architect.md
maturity: draft
created: 2026-12-03
updated: 2026-12-22
---

## Target

| Field | Value |
|---|---|
| Scope | Local workstation coding harness — hooks, skills, plugins, routers, rules |
| Batches | Eval v10.14 of 2026-12-03 (2/2 spent) · eval v10.15 GitHub batch of 2026-12-06 (2/2 spent) · eval 2026-12-08 batch (1/2 spent) · eval 2026-12-10 batch (2/2 spent) · eval 2026-12-12 batch A (2/2 spent) · eval 2026-12-12 batch B (2/2 spent) · eval 2026-12-13 batch (2/2 spent) · eval 2026-12-22 batch (2/2 spent) |
| Cap | **2 HARNESS_PILOT or HARNESS_EXTRACT per batch.** Both batches spend both slots. Five items admitted so far, four of them extracts. |

## Summary

Eval v10.14 carried a blanket Workstation Harness Freeze, so every harness-flavoured item in that batch was capped at Context. v10.15 replaces the blanket freeze with a two-track rubric: Track A keeps the product verdict, Track B admits a small, capped number of harness items.

This queue holds the Track B admissions. **No item here installs a hook, plugin, skill, router or MCP server.** Slot 1 was tested on 2026-12-03 and closed; its only installed artefact is one standalone CLI binary (see the bake-off section).

Track A verdicts are unchanged and live on the source pages. This file adds only the Track B disposition.

## Track B — admitted (2 of 2)

### 1. `caveman` — HARNESS_PILOT (1/2) — **CLOSED 2026-12-03**

**Repo:** `JuliusBrussee/caveman` · Apache-2.0 · URL 19 in the batch.

**In scope, and only this:**
- local `trim-2` tool-output folding
- `caveman-browse` accessibility snapshots

**Explicitly out of scope:**
- the terse-prose prompt rules — they change model output style, which is a behaviour change, not a token saving
- the cloud Auto router — sends traffic to a remote service

**Why it is worth a pilot.** The bloat delta is likely net-negative if `caveman-browse` replaces heavier Playwright MCP calls for the same page inspection. That is the only substitution worth measuring.

**What must happen before adoption:**
1. A local cache-write check — confirm no prompt or page content leaves the machine.
2. A token bake-off against the current baseline, same tasks, measured cost per completed task rather than per token.

**Cross-link and the warning that governs it.** MultiVerse, ingested 2026-12-03, found **29.5% of agent attempts never ask the user**. Cost compression does not address that. A tool that makes runs cheaper can make a larger number of unguarded runs affordable, which is the opposite of the goal. Pilot `caveman` for retrieval cost only; do not let it near the trust path. See @sources/arxiv-2611.37957-multiverse-trustworthy-tool-use-benchmark.md.

### 2. `design.md` — HARNESS_EXTRACT (2/2) — **DONE 2026-12-03**

**Repo:** `google-labs-code/design.md` · Apache-2.0 · URL 2 in the batch.

**What it is.** A plain-Markdown repository convention for describing a design system to a coding agent. No daemon, no hook, no install — the agent reads a Markdown file.

**Why it earns an Extract slot.** The bloat delta is zero by construction. That is unusual in this queue and is the reason it is admitted: it costs nothing to hold and addresses a failure mode this workspace actually has.

**What it fixes.** Frontend agent drift on the Atlas101, atto and game-time surfaces: an agent restyles a page by guessing at intent because the design rules exist nowhere except in a person's head. A committed design convention gives the agent something to read.

**What must happen before adoption.** None required. Extract the convention's structure into each of the three repos as plain Markdown, and keep it out of any hook.

**Result (2026-12-03).** Shipped `DESIGN.md` at the Atlas101 root from an audit of the live CSS (`apps/web/src/styles/global.css`, `islands.css`, the map palette) plus a one-line `AGENTS.md` pointer. Lint: `npx @google/design.md lint DESIGN.md` returned 0 errors, 0 warnings, 1 info. Commit `e2cdb09`. No hook, plugin, daemon or package dependency was installed; `npx` ran statelessly.

## Bake-off result — `caveman` (2026-12-03)

Strictly bounded local test. No skill, hook, router or MCP entry was installed. All work ran in
`/tmp/caveman-bakeoff` against `JuliusBrussee/caveman` at `41d4d9a` and
`JuliusBrussee/caveman-browse` at `b78c50f`.

### Verdict

| Component | Verdict | Reason |
|---|---|---|
| `trim-2` as a bare package or hook | **KILL** | It has no recovery handle. A dropped line is gone for good. It dropped the exact section a multi-part lint query named. |
| `trim-2` via `caveman-proxy` | **DEFER** | The numbers are strong and the cache is clean, but the proxy intercepts all provider traffic. That is a separate, larger pilot. |
| `caveman-browse`, read/inspect on large pages | **KEEP (conditional, CLI only)** | 26–98% fewer tokens than Playwright MCP on the same page. It refuses on small pages, so Playwright stays as the fallback. Accepted 2026-12-03 as a standalone binary, not an MCP server. |

No component touches the trust path. This result changes no routing rule.

### 1. `trim-2` — offline proxy benchmark

Command: `go run ./benchmarks/trim2-bench --mode offline`, 32 tasks, `o200k_base`, basis `inferred`.

| Arm | Tokens | Reduction | 95% CI | Cache busts | Cross-session poison | p50 / p95 |
|---|---:|---:|---|---:|---:|---:|
| `direct` (`mode: record`, `trim_level: off`) | 307,140 | baseline | n/a | 0 | 0 | 2 / 7 ms |
| `caveman` (`mode: compress`, `trim_level: smart_max`) | 43,972 | **85.7%** | 79.6% to 90.6% | 0 | 0 | 27 / 94 ms |

The `failclosed_exhaustive_review` control task shows 0.0% reduction, as designed.

### 2. `trim-2` — three real tool outputs from our repos

Harness: a local Go program that imports `engine/trim2` and `engine/tokens`. It lives outside the
repo. It checks every output line against the input, byte for byte, in order.

| Sample | Tokens in | Tokens out | Cut | Verbatim | Notes |
|---|---:|---:|---:|---|---|
| Atlas101 `pnpm --filter web build` log (1,878 lines) | 54,043 | 1,720 | **96.8%** | exact | Exit status, `1774 page(s) built` and `Complete!` all kept. |
| `git diff` of one sweep page (151 lines) | 2,225 | 1,724 | 22.5% | exact | All hunks kept. |
| `wiki_lint.py` report (138 lines) | 2,821 | 1,750 | 38.0% | exact | **Dropped the "Bidirectional gaps" section that the query named.** |
| `engine/trim2/trim.go` source (1,139 lines) | 12,245 | 6,104 | 50.2% | exact | Both target lines kept. |

**Relevance limit, confirmed.** The model is lexical. A multi-part ask with one dominant term can
lose the secondary section. With a targeted query (`bidirectional gaps asymmetric edges`), the
section survives at a 62.3% cut. A follow-up `caveman_retrieve` recovers it only through the
proxy and CCR. The bare package has no recovery, so the loss is permanent there.

**Fail-closed, verified.** `review the whole file`, `every line`, `list all` and `continue` come
back unchanged with reason `exhaustive query`. `ok fix it` comes back unchanged with reason
`vague query`. The result is the same on a log and on a source file.

**Egress, verified.** `go list -deps ./engine/trim2` pulls no `net`, `net/http`, `os/exec` or SQL
package. The model is embedded. Nothing leaves the machine.

### 3. `caveman-browse` — one local page, three modes

Page: Atlas101 `/spices/`, served from `apps/web/dist` on `127.0.0.1:4173`. Baseline: Playwright
MCP `browser_snapshot` on the same page, counted with the same `o200k_base` counter.

| Representation | Tokens | vs Playwright | vs raw AX |
|---|---:|---:|---:|
| Raw `Accessibility.getFullAXTree` | 305,874 | — | — |
| Playwright MCP snapshot | 20,570 | baseline | — |
| `caveman-browse snapshot` (default) | 15,138 | **−26.4%** | −95.1% |
| `caveman-browse snapshot -i` | 8,001 | **−61.1%** | −97.4% |
| `caveman-browse snapshot … "coumarin TDI limit"` | 433 | **−97.9%** | −99.86% |

**Small page `/about/`:** `caveman-browse` refuses (`cave_browser_snapshot_uncompressed`, ratio 0,
`tokens_before` 33,160). Playwright returns 2,676 tokens for the same page. A small-page fallback
is required.

**Recovery:** `recover ccr_…` returned the raw AX payload, 1,116,277 bytes, byte-exact. A full
recovery costs about 305k tokens, so use a query-scoped recover. CCR is local SQLite with a
512 MiB default budget. Four snapshots used 45 MB.

**Footprint:** standalone binary 38 MB. Scratch tree 221 MB, all in `/tmp`. The browse binary has
no cloud, telemetry or Supabase dependency. CDP talks to a local Chrome only.

**Scope note:** `caveman-browse` is for read and query inspection only. Its own benchmark states
that a settle-proof re-snapshot loses on tokens in action-heavy loops. Do not use it for
checkout and form loops.

### 4. Accepted scope — CLI only (2026-12-03)

The operator accepted all three verdicts. `caveman-browse` stays a standalone CLI binary. It is
not an MCP server, not a hook and not a skill.

- **Installed:** a wrapper at `~/.local/bin/caveman-browse` (on PATH) and the real binary at
  `~/.local/libexec/caveman-browse` (38 MB, `JuliusBrussee/caveman-browse` at `b78c50f`).
  The wrapper sets the CCR cap, so every shell inherits it, agent shells included:

```bash
#!/usr/bin/env bash
export CAVEMAN_CCR_MAX_BYTES="${CAVEMAN_CCR_MAX_BYTES:-134217728}"
exec "$HOME/.local/libexec/caveman-browse" "$@"
```

  It adds no subcommand and no flag, so CLI behaviour stays 1:1 with upstream.
- **Why it is net-additive:** the `/about/` page refuses, so Playwright stays as the fallback. The
  CLI costs 0 baseline MCP tokens, and it gives the −97.9% large-page query win on demand.
- **Out:** Playwright MCP stays for small pages and action loops. No `caveman` MCP entry, no
  hook, no skill, no Router.
- **CLI surface:** there is no `--help` and no `version` command. An unknown command exits 2 with
  `unknown caveman-browse command`.

```bash
caveman-browse snapshot <url>           # default full snapshot
caveman-browse snapshot -i <url>        # actionable nodes only
caveman-browse snapshot <url> "terms"   # query-focused
caveman-browse act <uid> click|type|select
caveman-browse eval "<js>"
caveman-browse recover <handle> [query]
caveman-browse close
```

**State on disk.** All state lives in `~/.caveman/`: `ccr.db` (SQLite recovery store),
`browse-profile/` (Chrome profile) and `browse-session.json`. One large page cost 1.14 MB in the
store.

**Cap and clear.** `CAVEMAN_CCR_MAX_BYTES` sets the budget in bytes. Upstream default is 512 MiB;
the wrapper sets 128 MiB, about 110 large pages. An explicit value overrides the wrapper. The
store has no eviction: at the cap a snapshot fails closed with `cave_browser_snapshot_failed`
("snapshot recovery unavailable"). Disk therefore never grows past the budget.

Close the browser first, then clear the store. The next snapshot recreates it:

```bash
caveman-browse close
rm -f ~/.caveman/ccr.db ~/.caveman/ccr.db-wal ~/.caveman/ccr.db-shm
```

Clear `~/.caveman/browse-profile/` the same way, after `close`; it holds the Chrome cache (6.5 MB
after four pages). Verified 2026-12-03: default 128 MiB returned a 429–431 token snapshot, a 1 MiB
cap failed closed, and a 1-byte cap refused to open the store.

## Track B — watched, no brief staged

### `ratchet` — HARNESS_WATCH

**Repo:** `itsthecsguy/ratchet` · URL 8. **Blocker:** under a week old, one contributor, SPDX licence unverified. Too young to brief.

**Why it is interesting anyway.** It points at the same gap SudoBench measured: **ten frontier models fail 37–39% of authorized requests even with full authorization context supplied**. A prompt-side authorization check therefore cannot be the control. The control has to be deterministic and compiled from `CLAUDE.md` and `SKILL.md` into something enforced at runtime. If `ratchet` matures into that shape, re-evaluate it. See @cybersecurity-wiki/concepts/contextual-authorization-agent-benchmark.md.

### `parallel-code` — HARNESS_WATCH

**Repo:** `johannesjo/parallel-code` · MIT · URL 6. A local git-worktree plus inline diff-review runner. **Defer the pilot until after `caveman` and `design.md`** — the cap for this batch is already spent, and this one is the largest of the four.

**Why it is interesting.** It is a human-in-the-loop diff-review pattern, which is exactly what two measurements from 2026-12-03 argue for: **57% of passing agent fixes were not merge-ready**, and **29.5% of attempts never ask the user**. Both point at a review step that a person actually sees. See @concepts/budget-aware-multi-agent-routing.md.

## Batch 2026-12-06 — 1 of 2 slots spent

Eval v10.15 batch of 2026-12-06, 19 items. One Track B admission, two watches.

### 3. Agent-prose audit — HARNESS_EXTRACT (1/2) — **TIER 1 COMPLETE 2026-12-06**

**Phase-0: cleared.** No third-party code, no dependency, no licence surface — the item is a protocol transcribed from a public post, so the zero-copyleft, local-first and ISDOW checks are not applicable rather than passed. Bloat delta is net-negative by construction because the protocol deletes instructions. No runtime, no hook, no daemon.

**Tier 1 result — all four Priority #1 repos.**

Measured 2026-12-06, after the atto refactor. Root means `AGENTS.md` plus `CLAUDE.md`; total adds `.cursor/rules/**`.

| Repo | Root | Total | Change | Enforcement added |
|---|---|---|---|---|
| **atto** | 34,591 → **2,145 B** | 159,315 → **3,430 B** | −93.8% root, −97.8% total | 4 hard bans fail→pass, incl. `packages/truth/tests/test_truth_ged_immutability.py` |
| **collectibles** | 1,856 → **1,739 B** | 3,210 → **3,007 B** | −6.3% | `tests/test_stdlib_only_core.py` |
| **Atlas101** | 123 → **123 B** | 123 → **123 B** | 0%, already lean | `scripts/check-licenses.mjs` verified fail→pass |
| **seo-pulse** | 0 → **0 B** | 0 → **0 B** | n/a, no root prose | `tests/test_no_live_mutation.py` |

**atto root: `AGENTS.md` 1,821 B plus `CLAUDE.md` 324 B = 2,145 B.** The 3.8 KB workflow table moved on-demand to `docs/agent-playbook.md` (3,927 B), so it is read only when a task needs it rather than loaded on every turn. That relocation is what produced the second, larger cut.

atto is the measured case: root instructions down **93.8%** and total agent-text down **97.8%**, with **4 hard bans that now fail their test when deliberately broken** rather than sitting in prose. A ban a check enforces is a different object from a ban a reader is asked to remember. The baseline and the command that produced these figures are in `Projects/atto/docs/agent-prose-inventory.md`.

**The target was 40% root reduction and 3 hard-ban conversions. Every repo met the enforcement half; atto beat the byte target many times over.**

### Threshold — Tier 2 NOT TRIGGERED, closed on the root basis

| Repo | Root | Under 3,072 B? |
|---|---|---|
| atto | 2,145 B | **yes**, margin 927 B |
| collectibles | 1,739 B | yes |
| Atlas101 | 123 B | yes |
| seo-pulse | 0 B | yes |

**Tier 2 blinded ablation: NOT TRIGGERED / CLOSED across all four Priority #1 repos**, by operator decision on 2026-12-06, on the root-instruction basis.

**One number to keep visible rather than bury.** atto's *total* is **3,430 B**, which is 358 B over the same line. The gap is one always-applied rule file, `.cursor/rules/atto-agent.mdc`, at 1,285 B. So the closure holds on root and not on total. That is recorded here so nobody has to rediscover it: if the threshold is ever meant to cover always-applied rules as well as root files, atto is the one repo where the answer changes, and the item to look at is `atto-agent.mdc`, not the playbook.

**Tier 2: NOT TRIGGERED / CLOSED.** After the refactor, atto's root is 2,145 B, under the 3,072 B line with 927 B of margin. The 18-run blinded ablation is not owed and is not scheduled. See the threshold table above for the one figure that does not fit the same way.

**Nothing installs.** No hook, plugin, skill or router. The deliverable was a byte inventory, the deletions, and tests that fail when a hard ban is broken.

**Source:** lauren (@poteto) X post, 3 Dec 2026 · Image 1. Zero-footprint — a protocol, not a tool.

**The protocol, in four steps.** Inventory every `AGENTS.md`, `CLAUDE.md`, `.cursor/rules` file and skill with its byte size. Classify each claim as (a) restates code or types, delete; (b) mechanically enforceable, convert to a lint, type or test and then delete the prose; (c) irreducible judgment call, keep only if concise. Then run a blinded ablation with three replicates per condition on clean commits that differ only in the text under test, and grade blinded diffs with a separate judge. Delete everything that fails a pre-registered prune rule.

**Why it earns a slot.** It is the only item in the batch that reduces the harness instead of adding to it. Bloat delta is **net-negative**: it deletes bytes across all eight active repos. The empirical backing is external and consistent — a Feb 2026 ETH Zurich preprint reports repository-level context files raising inference cost by over 20% on average, with LLM-generated context files reducing task success by about 3% while adding 3.92 steps and 23% cost on a 138-issue Python benchmark.

**This is the measured form of a rule this wiki already states in prose.** That is the argument: a rule written in a `CLAUDE.md` is exactly the kind of text this protocol deletes. See @concepts/declarative-agent-control-plane.md for the measurement that prose control fails — escalation in 19 of 25 and 6 of 25 cases, against 0 of 25 with a structured preflight.

**Bake-off gate, two tiers.** Tier 1 runs now across Priority #1 repos (atto, Atlas101, seo-pulse, collectibles) targeting **at least 40% root-instruction byte reduction** and **at least 3 hard-ban rules converted to real CI or test assertions**. Tier 2, the blinded ablation, runs **only** before adding or retaining any instruction bundle over 3 KB — the full 3×3×2 design is 18 runs per repo and is not worth the token burn on a small repo.

**Nothing installs.** No hook, plugin, skill or router. The deliverable is a byte-inventory table, the deletions, and tests that fail when a hard ban is broken.

### `weavon` — HARNESS_WATCH

**Repo:** `weavon/weavon` · MIT or Apache-2.0 · URL 8. **Blocker:** four days old, single developer. Wait about 60 days for v0.5+ before testing the `weavon-lint` and `weavon-fmt` pre-commit hooks.

**What it is.** A Rust Pandoc replacement with an embedded PDF engine that needs no TeX. That is the interesting part: TeX is the usual reason a PDF step cannot run in a small container. Product-side it is also a Watch for printable study sheets at Atlas101 and dossiers at atto, blocked on unverified embedded-PDF typography quality.

### `ratchet` — HARNESS_WATCH (carried from the 2026-12-03 batch)

**Repo:** `itsthecsguy/ratchet` · URL 2 in this batch, URL 8 in the last. Re-evaluated and unchanged at Watch. Now 8–9 days old, still one contributor, SPDX licence still unverified. The batch recommends shadow mode on 5 planted hard-ban violations before any adoption.

## Batch 2026-12-06 (GitHub) — 2 of 2 slots spent

Eval v10.15 GitHub batch, 20 items. Two Track B admissions at the cap, three watches. **No overlap with the previous batch's slots** — that batch closed on 2026-12-06 and this one opened the same day.

### 4. `FreeHand` — HARNESS_EXTRACT (1/2)

**Repo:** `microsoft/FreeHand` · MIT · URL 19 · arXiv 2612.02442 · PyPI `freehand-ai`.

**Phase-0: PASS, extract only.**

| Check | Result |
|---|---|
| LICENSE | MIT, confirmed via the GitHub API licence field and the README badge |
| Transitive licences | `uv.lock` scan finds **zero** GPL / AGPL / SSPL / ODbL |
| **ISDOW commercial drift** | **Present.** Direct dependencies include `anthropic`, `microsoft-copilot-sdk` and `google-auth`. This is a vendor-integrated agent, not a standalone local tool |
| Maturity | Alpha v0.1.3. The evaluation says explicitly: do not pilot the raw unsandboxed binary |

**What to take — four principles, no code.**

1. **Frontier-model prompt and MCP-schema diet.** CLI-first, with lazy skill pointers instead of eager tool schemas in context.
2. **Tier-aware `/route` scaffolding.** Minimal rails for frontier models, structured rails for mid-tier models. The authors report a negative ablation for giving frontier models the heavier scaffolding — more scaffolding made them worse.
3. **Per-turn token, cache and cost visibility** exposed to the operator rather than inferred afterwards.
4. **`shell_environment_policy` env-var scrubbing** for `*KEY*`, `*SECRET*`, `*TOKEN*` before the model sees the environment.

**Why it earns a slot.** Principle 2 is the interesting one and it contradicts the instinct to standardise. If a tier-aware split holds, the harness should carry two shapes, not one. Bloat delta is **net-negative**: the diet removes prose and eager schemas rather than adding a component.

**Bake-off gate.** Six paired tasks across Atlas101, seo-pulse and collectibles. Require **at least 25% cost or token cut at parity pass rate**. If the tier split does not reproduce, drop principle 2 and keep 1, 3 and 4.

**Implemented 2026-12-06.** The env filter is `tools/shell_env_scrub.py`; the full six-task protocol is in the Implementation section below.

### 5. `icm-architect` — HARNESS_EXTRACT (2/2)

**Repo:** `RinDig/icm-architect` · MIT · URL 6 · 7,201 stars · pushed 2026-10-24.

**Phase-0: PASS.**

| Check | Result |
|---|---|
| LICENSE | MIT, confirmed via the GitHub API licence field |
| Dependencies | **None at root.** `scripts/links.py` and `scripts/quotes.py` import only `json`, `os`, `re`, `sys`, `urllib.parse`, `pathlib`, `bisect` — verified by reading the files |
| Local-first | Stateless scripts, no network, no account |
| ISDOW commercial drift | None. No SaaS layer and no billing anywhere in the repo |
| Parallel implementation | Nothing here covers folder-contract conventions or link/quote validation |

**What to take.**

- The three-primitive folder contract: **Sequence** (numbered stages), **Shelf** (uniform templates), **Catalog** (a thin pointer-only `AGENTS.md`). The Catalog is the load-bearing idea — it points at things instead of restating them.
- The **memoryless walk test**: a fresh agent must be able to orient from the folder alone, with no conversation history.
- Stdlib link-resolution and quote-versus-source verification scripts, adaptable to Atlas101, seo-pulse, collectibles and the research vaults.

**Bloat delta:** zero-footprint. A Markdown convention plus two small stateless scripts.

**Bake-off gate.** One multi-step pipeline with zero broken paths and links, a passing memoryless walk test, and **at least 20% orientation token drop**.

**Implemented 2026-12-06.** The checker is `tools/icm_check.py`; the contract and walk test are documented in the Implementation section below.

### `oMLX` — HARNESS_WATCH

**Repo:** `jundot/omlx` · URL 4. Apple Silicon local model serving. **Blocker:** reported macOS 27 long-context slowdown, memory-ceiling kills, and self-updater corruption. Also the candidate for a Collectibles OCR comparison against RunPod Qwen2.5-VL. Needs a CLI-only Homebrew bake-off on TTFT, RAM and OCR accuracy before it is reconsidered.

### `Tov` — HARNESS_WATCH

**Repo:** `richiemcilroy/Tov` · URL 16. **Blocker:** immature v0.1.0 single-developer prototype with no Windows support and no class-array support. Wait for v0.5 or later, and for a repair-turn benchmark on a real repository rather than a showcase.

### `yardmaster` — HARNESS_WATCH

**Repo:** `bartan34/yardmaster` · URL 20. **Blocker:** a single-developer Reddit showcase with stars, commits and issues all **NOT FOUND** — that is no maturity signal at all, not merely a weak one. If it is ever reconsidered, CLI-only, and verify the repository exists and is maintained first.

## Implementation 2026-12-06 — both extracts landed

**Footprint: two scripts and this brief. No daemon, no MCP server, no hook, no skill, no package.**

| Artefact | Path | Imports |
|---|---|---|
| Link, ref and quote validator | `tools/icm_check.py` | `argparse`, `bisect`, `json`, `os`, `re`, `sys`, `urllib.parse`, `pathlib` |
| Environment filter | `tools/shell_env_scrub.py` | `argparse`, `fnmatch`, `os`, `sys` |

Both are one-shot processes. Run them with `python3 -I`, so a planted `json.py` in the working folder cannot shadow the standard library.

### The three-primitive folder contract

From `RinDig/icm-architect` (MIT). A workspace is three primitives, nested freely.

| Primitive | What it is | Rule | Where it already exists here |
|---|---|---|---|
| **Sequence** | Numbered stage folders. Each stage's `output/` is the next stage's input. | Number order is run order. One job per folder. | Not used. Our pipelines are scripts (`seo-pulse` collectors, the Atlas101 compiler), not folders. |
| **Shelf** | A folder of same-shaped files, each copied from one template. | Uniform shape. A new unit is a copy, never a blank page. | Atlas101 `cartridges/<slug>/` and `docs/launch/`; `briefs/<project>-upgrade-queue.md`; wiki `sources/`, `concepts/`, `entities/`; `wiki/ccc/briefs/` |
| **Catalog** | A thin file that points down and stores no content. | Under about 60 lines. It routes and never restates. | `AGENTS.md` at each repo root; wiki `index.md`; the workspace `CLAUDE.md` schema |

**The Catalog is the load-bearing idea.** It is the one primitive with a measured failure mode here: a catalog that restates content becomes a second copy of the truth, and the two copies drift. The Tier 1 agent-prose audit already measured that shape. atto root text fell 93.8% when instructions stopped restating code and moved to an on-demand page.

**Where we do not adopt it.** Numbered `01_` stage folders. The method's own guardrail says "three real stages beat seven imagined ones". No repo here has a repeating multi-step pipeline that needs folder sequencing. Adding `01_`–`07_` folders to Atlas101 or seo-pulse would be over-structure. The primitive that transfers is the Catalog. The one we already satisfy is the Shelf.

**One rule we now keep.** A new page, brief or queue row is a copy of the existing shape in its folder. Do not invent a second shape for the same kind of file.

### The memoryless walk test

A fresh agent, with no conversation history, must orient from the folders alone. Six checks:

1. Open the root. Can it answer "where am I" and "where do I go for this task" from the entry file plus at most two more reads?
2. Pick any working folder. Does a contract name exact input paths, the job, the output and the check?
3. Can it state status from what exists on disk alone, including any `check.md` verdicts?
4. Is any routing file carrying content? Move the content to a shelf and leave a pointer.
5. Is any fact stored in two places? Keep one home and link from the other.
6. Does every link and input path resolve?

**Only check 6 is automatable.** `tools/icm_check.py` covers it. Checks 1–5 need a fresh session or a person. Run the walk test after any folder restructure and record the verdict here.

### `tools/icm_check.py`

Validates five things in one pass. Standard library only. It installs nothing.

| Kind | What it resolves |
|---|---|
| `link` | Markdown link targets, relative to the file that holds them |
| `ref` | inline `@`-prefixed page refs |
| `related` | frontmatter `related:` entries |
| `input` | backticked paths in list items under an `Inputs` heading |
| `quote` | `"verbatim" (source position)` against raw sources, with `--quotes` |

**Resolution order for a ref.** An `@<domain>-wiki/...` alias first. Then `briefs/...`, which follows the workspace brief rule (`briefs/<domain>/x.md`, then flat `briefs/x.md`). Then the file's own folder, the documented root (`wiki/<domain>/`), the workspace root, and finally the walk root. Fenced code blocks are not read. `@scope/pkg.name` inside a command span and `path/to/...` placeholders are skipped.

```bash
python3 -I tools/icm_check.py wiki
python3 -I tools/icm_check.py wiki/ccc
python3 -I tools/icm_check.py ~/Projects/seo-pulse --wiki-root wiki
python3 -I tools/icm_check.py . --quotes --raw sources/raw --show-cuts
```

Exit 1 means findings. `--json` gives the same result as machine-readable rows.

**Measured 2026-12-06.**

| Target | Files | Targets | Broken | Cross-tree skipped | Time |
|---|---:|---:|---:|---:|---:|
| seo-pulse | 21 | 17 | **0** | 14 | <1 s |
| Atlas101 | 16 | 2 | **0** | 0 | <1 s |
| collectibles | 25 | 0 | **0** | 0 | <1 s |
| `wiki/ccc` | 1,890 | 19,897 | **19** | 491 | ~1 s |
| `wiki` (all eight) | 11,544 | 134,137 | **292** | 1,374 | 9 s |

**The three project repos are clean.** Atlas101 and seo-pulse each pass at exit 0. collectibles holds no relative links or refs to check.

**What the wiki findings are.** Three repeated classes, with one example each:

- **A page moved and the ref did not.** `concepts/glasswing-deliberate-disagreement.md` is cited from two ccc pages; the page itself is at `entities/patterns/`.
- **A wrong prefix.** `wiki/entities/tools/codebase-memory-mcp.md` in `wiki/ccc/log.md` — the page is at `entities/tools/`.
- **A brief that no longer exists.** `briefs/2026-10-07_k284-ccc-design-registries.md`, cited from three pages.

**Not all 292 are errors, and not all are refs.** 87 are Markdown links with a dead target. Of the 205 refs, 11 resolve uniquely in exactly one peer domain, 2 are ambiguous, and 192 match no page at all. The tool reports all of them. Fix a ref by qualifying it with the alias: `@osint-wiki/concepts/ems-execution-security-gaps.md` resolves, while the bare form in `concepts/seclaw-agent-security-evaluation.md` does not. Do not copy the page to satisfy the link.

### `tools/shell_env_scrub.py`

From `microsoft/FreeHand` (MIT), `src/freehand/runtime/shellenv.py`. It filters the environment a subprocess inherits.

| Policy key | Default | Effect |
|---|---|---|
| `inherit` | `all` | `all`, `core` (11 names) or `none` |
| `ignore_default_excludes` | `true` | `false` drops `*KEY*`, `*SECRET*`, `*TOKEN*` |
| `exclude` | none | extra case-insensitive globs |
| `include_only` | none | keep only names that match |
| `set` | none | add or overwrite names |

```bash
python3 -I tools/shell_env_scrub.py --strict --dropped
python3 -I tools/shell_env_scrub.py --strict -- git status
python3 -I tools/shell_env_scrub.py --strict --include-only 'HOME' --include-only 'PATH' -- cmd
```

**The policy is off by default.** FreeHand does the same, so ordinary workflows keep working. `--strict` turns it on. Measured here: 6 names dropped — `DEEPSEEK_API_KEY`, `OPENROUTER_API_KEY`, `CLAUDE_CODE_MESSAGING_TOKEN`, `DISCORD_OPS_TOKEN_ENV`, `OSINT_DISCORD_BOT_TOKEN`, `YOURATTO_DISCORD_BOT_TOKEN`.

**One correction to the upstream pattern.** `*TOKEN*` also catches budgets. `CLAUDE_CODE_MAX_CONTEXT_TOKENS` was dropped, and a subprocess that read it would have run with the wrong limit. Names ending `_TOKENS`, `_TOKEN_LIMIT` or `_TOKEN_COUNT` now survive. A numeric budget is not a credential.

**This is not a security boundary.** The upstream docstring says so, and it holds here. The helper keeps a key out of a command's output by accident. It does not stop a process that wants the value. Never treat `--strict` as a sandbox.

### The 6-task paired A/B bake-off

Tests principle 2 from the FreeHand extract: minimal rails for frontier models, structured rails for mid-tier models.

| Arm | Model | Rails |
|---|---|---|
| **A — frontier, minimal** | frontier model | about 200-word prompt, CLI-first tools, lazy skill pointers, no eager MCP schemas |
| **B — mid-tier, scaffolded** | Sonnet-class model | current setup: structured skills, MCP tools, full prose rails |

**This is a deployment test, not a model test.** A and B differ in two factors at once. That is deliberate: the decision is "which shape do I run", not "which factor wins". Add **C — frontier, scaffolded** (the current default) on two tasks only, to see which factor moves. Do not run C on all six.

**The six tasks.** Two per repo, one short and one multi-step. Proposed; the operator approves the final list before any run.

| # | Repo | Task | Pass check |
|---|---|---|---|
| 1 | Atlas101 | Add one cartridge field end to end: schema, render, test | `pnpm test` green; field renders |
| 2 | Atlas101 | Repair the broken internal links until `icm_check.py` exits 0 | exit 0 |
| 3 | seo-pulse | Add one site to `sites.yaml`; make `analytics_only` skip the right collectors | new test green |
| 4 | seo-pulse | Write a test that fails when a collector mutates live state | red before, green after |
| 5 | collectibles | A stdlib-only core change plus its test | green; no new dependency |
| 6 | collectibles | Repair the doc set until `icm_check.py` exits 0 | exit 0 |

**Protocol.**

1. Freeze the repo state. Record the commit in the result row.
2. Run the same task text in both arms. Alternate the order: A first on odd tasks, B first on even tasks, so a warm cache does not favour one arm.
3. Run one warm-up per arm and discard it. Then one counted run per arm per task. Six tasks × 2 arms = 12 counted runs.
4. Judge blind. Rename outputs `run-01` … `run-12`; grade against the pass check without knowing the arm.
5. Record per run: total tokens (input, output, cache), cost in USD, pass or fail, wall time, tool calls, and the number of times a person had to intervene.
6. Take cost and tokens from each lane's own run record. Use the `_route_runs/` JSONL for a `/route` lane, and the JSON usage block for a Claude Code run. Do not estimate.

**Pass condition.** Arm A cuts **at least 25% net token or cost** at **parity or better pass rate**. A pass on one task class does not generalise. Change the global default only for the class that passed.

**Stop rule.** Arm A fails two tasks in a row on the same class → stop and record the number. A stopped run is a result.

**Prior this tests.** The FreeHand paper reports +5.1 points at 49% lower cost across 11 frontier settings. A community port reports 44% lower cost on 6 bug-fix tasks. Our own queue carries the counter-measurement: Claude Code ran at **2.1× Pi for no gain**. The bake-off decides which number applies here.

**Result table.** Empty until the run.

| # | Commit | Arm | Tokens | Cost | Pass | Time | Interventions |
|---|---|---|---:|---:|---|---:|---:|

### Zero-footprint check

| Check | Result |
|---|---|
| New MCP servers | **0.** No `.mcp.json` change, no `claude mcp add` |
| New daemons or background services | **0.** Both scripts are one-shot |
| New hooks | **0.** The user hooks in `~/.claude/settings.json` are unchanged |
| New packages | **0.** Standard library only |
| New always-loaded context | **0 bytes.** The tools are read on demand, and this brief is a page, not a rule file |

The net effect is negative on prompt weight and zero on runtime weight. Nothing here needs a rollback step: delete the two files and the footprint is gone.

## Batch 2026-12-08 — 1 of 2 slots spent

Eval 2026-12-08, 20 URLs. One Track B admission, no watches added.

### 6. `atuin` — HARNESS_PILOT (1/2) — **OPEN**

**Repo:** `atuinsh/atuin` · MIT · URL 18 · v18.27.0 (2026-12-09) · 32,965 stars.

**Phase-0: PASS, bounded.**

| Check | Result |
|---|---|
| LICENSE | **MIT** — `gh api repos/atuinsh/atuin/license --jq '.license.spdx_id'` |
| Offline mode | Documented in the FAQ: with `update_check` off and sync unconfigured, no network requests of its own |
| Config surface | `update_check`, `auto_sync`, `sync_address`, `daemon.enabled`, `daemon.autostart` all exposed |
| Secret filters | `history_filter`, `cwd_filter`, `command_filter`, `sensitive_files`, `redact_patterns`, `capture_tools` |
| Bloat delta | **Net-negative**: one Rust binary replaces Ctrl-R hunting and ad-hoc terminal-log digging |
| Daemon conflict | **The agent-session and MCP features need the daemon.** This pilot runs without it |

**Mandatory guardrails. All land in the same commit as the install.**

```toml
update_check = false
auto_sync = false
# no sync_address configured
[daemon]
enabled = false
autostart = false
```

Secret filtering:

```toml
history_filter = ["--password", "Authorization:", "-H \"X-Api-Key", "--token"]
redact_patterns = [
  '(?i)(sk-[A-Za-z0-9]{20,})',
  '(?i)(ghp_[A-Za-z0-9]{20,})',
  '(?i)((?:api[_-]?key|token|secret)\s*[=:]\s*)\S+',
]
```

**Scope.** Shell-history index only. No daemon, no thread capture, no output capture, no MCP server, no sync. If any of those is wanted later, it is a separate pilot with its own decision.

**Bake-off gate.** 7-day recall across `atto`, `seo-pulse` and `collectibles`: a fixed 10-command list, each retrieved by query. Pass needs ≥10/10 recall, zero network traffic in a recorded session, no daemon process, and a planted fake key that never appears in the index or the database.

**Nothing installs until the operator approves the pilot.** The entry is a spec, not an install record.

## Batch 2026-12-10 — 2 of 2 slots spent

Eval "Multi-Wiki Batch Resource Evaluation", 20 items. Two Track B admissions, two watches. Four `UNVERIFIED_RETRIEVAL` items were resolved by local pre-fetch.

### 7. macOS Spotlight exclusion — HARNESS_EXTRACT (1/2) — **COMPLETE 2026-12-12**

**Source:** Image 1, X post by Mikael Henriksson (@mhenrixon), 2026-12-08.
**Zero-footprint. Nothing installs.**

**Runbook.**

1. Add `/Users/claudiobarone/Projects` to **System Settings → Spotlight → Search Privacy**.
2. Name ephemeral worktree parents with a `.noindex` suffix.
3. Optional: `tmutil addexclusion` on the same paths.
4. **Do not** use `.metadata_never_index`; it no longer works reliably.
5. **Do not** run `sudo mdutil -a -i off`; it breaks Finder and Mail search.

**Bake-off gate.** `mdfind -onlyin /Users/claudiobarone/Projects "README.md"` returns empty. During a parallel 3-agent Claude Code run, `mds_stores` stays under 15% CPU and disk reads stay idle. Roll back by removing the privacy entry.

**Result — 2026-12-10.** Applied through System Settings → Spotlight → Search Privacy.

| Check | Before | After |
|---|---:|---:|
| `mdfind -onlyin ~/Projects "README.md"` | 1,393 | **0** |
| `mdfind -onlyin ~/Projects "kMDItemFSName == '*'"` | n/a | **0** |
| `mds_stores` CPU at idle | n/a | **0.0%** |
| `/Applications` still indexed | 1 match | 1 match |
| `mdutil -s /` | enabled | **enabled** |

Scope confirmed: the exclusion applies to `Projects` only; the volume index stays on. No `.noindex` rename was made because no dedicated ephemeral worktree parent exists, and renaming `.claude/worktrees` would break active git worktrees. The loaded 3-agent concurrency measurement is still open; the idle figure is not proof of the loaded gain.

**Loaded check — 2026-12-12 (free local churn, no API run).** Created and modified 300 files in a scratch directory under `Projects`, sampled `mds_stores` once per second for five seconds, then deleted the scratch directory. `mds_stores` stayed at **0.0% CPU on all five samples**. `~/.claude/worktrees` does not exist, so there is no external worktree parent to suffix with `.noindex`. The repo-local `.claude/worktrees/` path sits under `Projects` and is covered by the exclusion. Do not rename it; git worktrees depend on that path.

### 8. `magnitude` — HARNESS_PILOT (2/2) — **CLOSED — ROLLED_BACK (Gate 2 FAIL: memory_shortage on 16 GB Mac)**

**Repo:** `magnitudedev/magnitude` · Apache-2.0 · URL 1 · 15,761 stars · pushed 2026-12-10.

| Check | Result |
|---|---|
| Top-level licence | **Apache-2.0**, licence file read |
| Local-first | README: prompts, files and models stay local; no keys, no internet after download |
| Telemetry grep | No hits for telemetry, analytics, posthog or sentry |
| Transitive Rust crates | **PASS with an MPL note** — 511 runtime crates; no GPL-only, AGPL, LGPL, SSPL, proprietary or missing licence. Three MPL-2.0 runtime crates are recorded below |
| Bloat delta | Net-additive; justified only by a measured cross-project cost cut |

**Gate 1 — crate audit, 2026-12-12 (read-only).** `cargo metadata` on a sparse clone; temp clone deleted after the run.

| Scope | Packages |
|---|---:|
| Workspace members | 75 |
| Runtime dependencies | 511 |
| Build/dev-only | 9 |
| Missing licence | **0** |

Flagged runtime crates:

| Crate | Version | Licence | Pulled by | Kind |
|---|---|---|---|---|
| `colored` | 3.1.1 | MPL-2.0 | `xet-runtime` | runtime |
| `option-ext` | 0.2.0 | MPL-2.0 | `dirs-sys` | runtime |
| `smartstring` | 1.0.1 | MPL-2.0+ | `glslang` | runtime |
| `self_cell` | 1.3.0 | Apache-2.0 OR GPL-2.0-only | `seismic` | runtime, Apache option applies |

**Verdict: PASS** on the named fail conditions. No GPL-only, AGPL, LGPL, SSPL, proprietary or missing-SPDX crate is in the runtime tree. The three MPL-2.0 crates are weak file-level copyleft and are not in the workspace's named ban list (GPL, AGPL, ODbL, CC BY-SA). Keep them unmodified; do not vendor their source into a product. Build/dev-only tree: 9 packages, 0 flagged.

**Status — 2026-12-12:** `CLOSED — ROLLED_BACK (Gate 2 FAIL: memory_shortage on 16 GB Mac)`.

**Gate 2 result — 2026-12-12.** CLI-only 0.3.28 installed. `Qwen3.5 4B (UD-Q4_K_XL)` pulled.

| Metric | Value |
|---|---|
| Disk in `~/.magnitude` | **4.8 GB** (models 4.3 GB; CLI 144 MB; releases 374 MB) |
| Minimum RAM at 32K `softCapMaxTokens` | **5.5 GB** |
| Free RAM under normal workstation load | **3.9–4.9 GB** |
| Load result | `memory_shortage` — clean refusal, zero swap, no OOM |
| Inference | never ran; no TTFT or decode metric |

The 32K cap reduced the estimate from 9.9 GB at 256K context to 5.5 GB, but the machine still could not load the model without closing running apps. No smaller model was tried; LFM3 1.7B was already ruled out as too weak for coding.

**Rollback.** Service stopped, `~/.magnitude` removed, PATH blocks removed from `.zshrc` and `.zprofile` with `.bak` backups. `df -k /` after cleanup: about 19.65 GiB free.

**Tooling note.** npm `@magnitudedev/cli` is **0.0.15**, deprecated, and has no `serve` command. The **0.3.28** standalone CLI-only installer supersedes it. Do not use the npm package for a future pilot.

**Scope.** CLI only. No desktop GUI, no MCP server, no hook, no skill. No 10-task bake-off was run.

## Track B — watched, no brief staged (batch 2026-12-10)

### `obsidian-llm-wiki` — HARNESS_WATCH

**Repo:** `GD4AI/obsidian-llm-wiki` · Apache-2.0 confirmed · 872 stars. **Blocker:** bloat accounting. An Obsidian plugin plus a Node CLI plus a multi-provider SDK is net-additive until it demonstrably replaces a curation script. Re-check only if the headless CLI replaces `wiki_lint.py` or the catalog slicer with measured savings.

### `jaz` — HARNESS_WATCH

**Repo:** `jaz-lang/jaz` · Apache-2.0 · 147 stars. **Blocker:** open issue #4 records the LiteLLM v1.107.0 supply-chain compromise, and the dependency remains. Keep the transferable finding now: **keep concurrent batch runs near parallelism 3 when they share a cache prefix.** Re-evaluate after #4 is resolved and the project reaches 500 stars or v1.0.

## Batch 2026-12-12 (batch A) — 2 of 2 slots spent

The second of two v10.16 batches to arrive that day. Its harness slots are separate from the batch-B admissions above (items 7 and 8), which a parallel session had already audited.

### 9. `cass` — HARNESS_EXTRACT (1/2)

**Repo:** `Dicklesworthstone/coding_agent_session_search` · ★1,345 · URL 17.

**Phase-0: PASS as extract, and the licence is why it must stay one.**

`LICENSE` reads **"MIT License (with OpenAI/Anthropic Rider)"**, Copyright 2026 Jeffrey Emanuel. That is not OSI MIT — the rider restricts use in competition with OpenAI or Anthropic products. Unsuitable for installation, fine for pattern extraction.

**What to take.** A ~15-line CLI contract convention, plus an optional ~60-line Python 3 stdlib SQLite FTS5 query script layered over the JSONL that item 10 produces.

**Bake-off gate:** under 100 ms local lexical recall over Claude Code session history. **Cite the rider in the record** so nobody later mistakes this for MIT and installs it.

### 10. Session extractors — HARNESS_EXTRACT (2/2)

**Repo:** `sybil-solutions/ai-data-extraction` · ★1,439 · URL 15. **Downgraded from HARNESS_PILOT by Phase-0.**

**Phase-0: FAILS Gate #4 — the repository has no licence at all.**

The document claimed "MIT, pure Python 3 stdlib zero-dep". Both halves are wrong, in different ways:

- **No `LICENSE` file exists.** The root holds `.github`, `.gitignore`, `README.md`, ten `extract_*.py` scripts, `filter_privacy.py` and `tests`. GitHub reports NO-LICENSE, which defaults to all-rights-reserved.
- **Not quite zero-dependency.** The extractors are genuinely stdlib — `extract_claude_code.py` imports only `json`, `sqlite3`, `pathlib`, `datetime`, `hashlib`, `platform`, `os`. But `requirements-privacy-filter.txt` pins `opf @ git+https://github.com/openai/privacy-filter.git@f7f00ca7...`, an out-of-PyPI git dependency for the privacy filter.

**So it becomes an extract, not a pilot.** Ten small stdlib parsers over documented session formats is an afternoon of clean-room work and carries no licence question at all.

**What to take:** which session files each agent CLI writes, how to read them read-only, and the shape of the SQLite/JSONL intermediate.

**Bake-off gate:** read-only parse of at least 95% of local Claude Code and Cursor sessions, zero database mutation, local secret scrubbing, and at least one concrete token-waste or `/route` fix surfaced from the data.

## Batch 2026-12-13 — 2 of 2 slots spent, three watches

Eval v10.16, 20 items. Two admissions, both Phase-0 audited.

### 11. `deja-vu` — HARNESS_PILOT (1/2)

**Repo:** `vshulcz/deja-vu` · **MIT** · ★1,829 · pushed 2026-12-13 · Go.

**Phase-0: PASS.** Single Go binary, no LLM calls, no API cost. It builds a retroactive day-one local index across Claude Code, Cursor and a long list of other harnesses, produces `/compact` recovery packets, supports `DEJA_OFFLINE=1`, and redacts secrets at index time.

**Bloat delta: net-additive** — one Go binary plus an optional multiplexed MCP tool. It becomes **net-negative only if** it replaces the ad-hoc handoff notes currently written by hand. That conditional is the whole bake-off: if the handoff markdown does not actually go away, this is a new component paying for itself with a convenience feature.

**Bake-off gate:** measure against the current handoff practice on at least three active repos. Pass only if the handoff notes are retired, not merely supplemented.

### 12. `mex` — HARNESS_EXTRACT (2/2)

**Repo:** `mex-memory/mex` · **MIT** · ★1,810 · pushed 2026-12-13 · TypeScript.

**Phase-0: PASS as extract. The package install is refused, and the refusal is the finding.**

The evaluation rejects installing the Node CLI because of **default-on telemetry and roughly 3% background usage**. That refusal is correct and stands: **do not install Node 22.17 or later for this.**

**What to take** is one small deterministic idea: a **one-bounce Stop-hook "second look"** that verifies modified code actually ran its tests, that generated files were not hand-edited, and that lockfiles match — plus a code-anchored rule-staleness check.

**Bloat delta: zero-footprint** — a ~40-line stateless shell or Python stdlib stop-hook check that replaces a manual step.

**Bake-off gate:** the check must catch a deliberately faked test run and a hand-edited generated file, and must not fire on a clean run.

### `ponytail` — HARNESS_WATCH

**Repo:** `DietrichGebert/ponytail` · MIT · ★210.6k. The star count is not the signal here. **Every benchmark is author-run**, there is hook/EDR friction at issue #1596, and the community reports test-thinning and lazy-drift at #1356 and #1563. Needs an **independent three-arm edge-case eval** before it moves. A very high star count with author-only benchmarks is a warning, not a credential.

### `firstmate` — HARNESS_WATCH

**Repo:** `kunchenguid/firstmate` · MIT · ★7.8k–8.4k · 383 open issues. Heavy fleet and tmux orchestration made for parallel work. **Trigger only when three or more parallel worktrees become a daily routine**; until then the overhead is paid for nothing.

### `herdr-jev` — HARNESS_WATCH

**Repo:** `flaviomartil/herdr-jev` · **MIT** · ★**271** · created 2026-09-18 · TypeScript. Jev-driven multi-model triage and Triad orchestration. Materially more substantial than a retry item usually turns out to be — the evaluation simply could not reach it. Still a watch, because Triad orchestration overlaps what `/route` already does.

## Not in this queue

The remaining 16 items in the v10.14 batch are Context or Pass and live only as source pages. Product routing for URL 11 (`socratic-tutor`) went to `briefs/flavororigins-upgrade-queue.md`. URL 13 (`caveling-2-mini`) is a Watch blocked on a Collectibles OCR bake-off.

## Boundaries

- No hook, plugin, skill or router is installed from this queue.
- No item here may touch the trust path. Routing trust rules live in `/route`, not here.
- Each pilot must name its measured baseline before it starts and its measured result before it is adopted.

## Batch 2026-12-22 — 2 of 2 slots spent, four watches

Eval v10.16, 20 items. Two admissions, both Phase-0 audited. URL 3 and Image 1 take both slots.

### 13. `demolab` deep-research SKILL.md — HARNESS_EXTRACT (1/2)

**Repo:** `google-gemini/demolab` · **Apache-2.0** · ★8,295 · pushed 2026-12-21 · Markdown skill only.

**Phase-0: PASS.** The GitHub API confirms Apache-2.0, 8,295 stars (the document's 6.6k is stale), pushed 2026-12-21, default branch main, not archived. `skills/deep-research/` contains only `SKILL.md`; the frontmatter declares `license: Apache-2.0`, and the 5-step protocol matches the document. The >90% judge-preference figure is vendor-reported and unverified.

**What to take:** the 5-step rule block — orient; parallel gather with ≤8–12 search/tool steps per worker; primary-source evidence with exact quotes; resolve gaps and cancel stalls, max 1 follow-up pass; synthesize in Simplified Technical English with inline citations, a 2-sentence top-line summary, and an Unresolved section.

**Bloat delta:** zero-footprint prompt rules only. Never install the full 4-skill plugin or run `npx skills add` (see Image 1).

**Bake-off gate:** 3 multi-source Claude Code eval prompts vs an unguided baseline — tool-call count, stall incidents, primary-source verification.

### 14. Image 1 — skills.sh "LeaderboardCoup" — HARNESS_EXTRACT (2/2)

**Source:** uploaded screenshot (batch 2026-12-22) · policy/advisory (N/A licence).

**Phase-0:** the JFrog research post is live (HTTP 200), and the escalated numbers appear in it.

**Bloat delta: net-negative.** Replaces `npx skills find` and third-party Safe-badge trust with a 4-rule manual allowlist plus a `node_modules/` ban.

**Bake-off gate:** one-time read-only local IOC scan across `~/.agents`, `~/.claude`, `~/.cursor`, `~/.codex` and `Projects/*` for `surge.sh`, unfamiliar `-kit` origins, or `node_modules/@tsconfig/strictest/index.js`.

### `speedshop/agent-plane` — HARNESS_WATCH

**Repo:** `speedshop/agent-plane` · UNVERIFIED_RETRIEVAL. Licence and stars NOT FOUND; 2 open issues (#206, #207). ~2 GiB fixed control-plane RAM, commit `490fb82` has failing CI. Re-check after the local `gh repo view` pre-fetch and #206 closure.

### `alexjamesgodfrey/sbxctl` — HARNESS_WATCH

**Repo:** `alexjamesgodfrey/sbxctl` · UNVERIFIED_RETRIEVAL. GitHub metadata NOT FOUND. Cloud-first "sleepable cloud dev sandboxes"; fails the local-first bar unless a self-hosted mode exists. Re-check after the local `gh repo view` pre-fetch.

### `claude.dev` Opus 5.6 guide — HARNESS_WATCH

**URL:** `claude.dev/blog/getting-the-most-out-of-opus-5-6/`. Blocker: 30-day retention/ZDR gate, the claude.dev post is unretrieved, and OrcaRouter catalog lag is documented. Keep both extract slots until ZDR eligibility and a single-module bake-off are confirmed.

### `benchflow-ai/awesome-evals` — HARNESS_WATCH

**Repo:** `benchflow-ai/awesome-evals` · ★1,388 · CC0-1.0 cited, not re-verified. A curated list, not a linter; `PATTERNS.md` and live `LICENSE` are unverified. Re-check only after a direct read of both files.

## Not in this queue

The other 13 items in the 2026-12-22 batch are not CCC items and live only as source pages in their own domains.
