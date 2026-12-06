---
title: "eval v10.15 Image 1 — lauren (@poteto) 4-step agent prose audit and blinded ablation"
type: source
related:
  - concepts/agent-prose-audit-protocol.md
  - concepts/skill-restate-and-blind-eval.md
  - sources/eval-v1015-url-02-ratchet.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Source type | Uploaded image — prompt screenshot |
| Title | X post by lauren (@poteto), 4:01 PM · Dec 3, 2026 — 4-step agent-facing prose audit and blinded ablation eval |
| Author | lauren (@poteto). Secondary coverage identifies Lauren Tan, who leads engineering for Grok Bot. |
| URL | X post, Dec 3, 2026 — 2M views. Corroborated via vibecoding.8cast.io, pimenov.ai, bounds.dev, and a `/no-prose` skill listing on SkillsDirectory at 5,929 stars. |
| License | N/A — standalone prompt and workflow methodology, clean-room extraction. |
| Stars / commits / issues | N/A — image only. The post reached 2M views on Dec 3, 2026 and inspired the `backnotprop-no-prose` listing on SkillsDirectory. |
| Tier | Context (Track A) |
| Harness verdict | HARNESS_EXTRACT (Track B) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### What it is

A short, four-step prompt. It audits all unstructured agent-facing text in a repository, replaces as much as possible with executable code, types, lints, and tests, then proves empirically what text earns its context window.

The lead directive is one sentence: audit `AGENTS.md`, skills, `.cursor` rules, and architecture or spec markdown; replace as much as possible with executable checks; then prove which text pays for itself.

The four steps are recorded in full on @concepts/agent-prose-audit-protocol.md. In short: inventory with byte sizes, classify each claim, prune and enforce, run a blinded ablation with three conditions, then publish a scorecard and enforce it.

### Why the verdict is HARNESS_EXTRACT

The item clears all four Gate #3 criteria.

1. **Independent empirical backing.** A second group measured the same effect (see below).
2. **Zero runtime and licence risk.** It is a prompt, not a binary.
3. **Net-negative bloat.** It deletes existing prompt text across eight or more repositories.
4. **Deterministic accuracy gain.** It converts checkable rules into compiler, lint, and test failures.

The product tier stays Context, because the protocol does not ship inside a customer-facing product.

### The empirical backing the evaluation cited

**ETH Zurich, arXiv:2602.11988** (Feb 2026). The arXiv listing title is "Are Repository-Level Context Files Helpful for Coding Agents?"; the evaluation refers to it as "Evaluating AGENTS.md". Reported findings:

- Repository-level context files raised inference cost by more than 20% on average across several LLMs.
- LLM-generated context files cut task success by about 3%: +3.92 steps and +23% cost on a 138-issue Python benchmark.
- Human-written context files raised success by about 4%, and still raised cost by up to 19%.

**A 288-run two-agent ablation** (aclanthology.org/2026.realm-1.5.pdf; 15 Claude tasks and 17 Codex tasks, 3 strategies, 3 repeats). It observed a bounded null correctness effect: at most 10 percentage points for Claude and at most 15 for Codex. That paper notes the prior literature is mixed.

The two results do not agree in size. The first says context text can hurt. The second says it changes correctness by little. Both support the same action: measure locally instead of trusting the file.

### The cost caution the evaluation raised

Step 3 runs 3 conditions x 3 replicates x 2 tasks = 18 isolated agent runs, plus judging. On a small repository that burns tokens for no decision. The evaluation's answer is a two-tier split:

- **Tier 1 (Steps 1–2)** runs at once across Priority #1 repositories: `Projects/atto/`, `Projects/Atlas101/`, `Projects/seo-pulse/`, `Projects/collectibles/`. Target: at least 40% reduction in root-instruction bytes, and at least 3 hard-ban rules converted to CI or tests.
- **Tier 2 (Step 3)** runs only as a gate before adding or keeping any instruction or skill bundle larger than 3 KB.

### Order with the other harness item

Run the audit first, then re-check ratchet. Delete dead prose and move every compiler-checkable rule into a native check. Only residual command and path rules could later justify a runtime hook binary (@sources/eval-v1015-url-02-ratchet.md).

### Phase-0 result — 2026-12-06

**Cleared.** This item carries no third-party code, no dependency and no licence surface — it is a four-step protocol transcribed from a public post. There is nothing to vendor, so the zero-copyleft, local-first and ISDOW commercial-drift checks are all **not applicable** rather than passing.

The bloat delta is net-negative by construction: the protocol deletes instructions. It adds no runtime, no hook and no daemon.

**Status: TIER 1 COMPLETE.** Measured 2026-12-06, root = `AGENTS.md` + `CLAUDE.md`:

| Repo | Root | Total | Change | Enforcement added |
|---|---|---|---|---|
| atto | 34,591 → 2,145 B | 159,315 → 3,430 B | −93.8% / −97.8% | 4 hard bans fail→pass |
| collectibles | 1,856 → 1,739 B | 3,210 → 3,007 B | −6.3% | `test_stdlib_only_core.py` |
| Atlas101 | 123 → 123 B | 123 → 123 B | 0%, already lean | `check-licenses.mjs` fail→pass |
| seo-pulse | 0 → 0 B | 0 → 0 B | n/a | `test_no_live_mutation.py` |

The target was 40% root reduction and 3 hard-ban conversions. atto beat the byte target many times over; every repo met the enforcement half.

**atto's second cut came from relocation, not deletion.** The 3.8 KB workflow table moved to `docs/agent-playbook.md`, read on demand rather than loaded every turn. Root is `AGENTS.md` 1,821 B plus `CLAUDE.md` 324 B.

**Tier 2: NOT TRIGGERED / CLOSED** on the root basis — atto's 2,145 B clears the 3,072 B line with 927 B of margin. One number stays visible: the *total* is 3,430 B, 358 B over the line, and the gap is the always-applied `.cursor/rules/atto-agent.mdc` at 1,285 B. The closure holds on root, not on total.

### Open work

- [OPEN QUESTION 2026-12-06] Measure the baseline byte sizes of `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/**`, and active skills in each target repo before its Tier 1 run, so the before-and-after saving is a measured number rather than a claim. This is part of the Tier 1 run itself, not a blocker on it.
- [OPEN QUESTION 2026-12-06] Does the quoted prompt match the original post? The evaluation transcribed it from a screenshot; the full thread was not read.

## Snippets

> "Audit all unstructured agent-facing text in this repo (AGENTS.md, skills, cursor rules, architecture/spec markdown docs) and replace as much of it as possible with executable code, types, lints, and tests. Then prove empirically what text actually earns its context window."
> [Source: Multi-Wiki Repo and Prompt Evaluation.docx, Image 1 — transcription of lauren (@poteto) X post, 2026-12-03]

> "pre-register a prune rule (e.g., drop the larger text set unless its median beats the smaller set by >=2 points)"
> [Source: Multi-Wiki Repo and Prompt Evaluation.docx, Image 1 — Step 3]
