---
title: "Agent prose audit protocol — inventory, convert to code, blind ablation, enforce"
type: concept
related:
  - sources/eval-v1015-image-01-poteto-prose-audit.md
  - concepts/skill-restate-and-blind-eval.md
  - sources/eval-v1015-url-02-ratchet.md
  - sources/eval-v1014-url-08-ratchet.md
updated: 2026-12-06
maturity: draft
---

## Raw Concept

Question this page answers: how do you decide which agent-facing text in a repository earns its context window, and prove the answer?

Source: @sources/eval-v1015-image-01-poteto-prose-audit.md — a four-step prompt posted by lauren (@poteto) on X, 3 Dec 2026. The evaluation graded it HARNESS_EXTRACT on the harness track and Context on the product track. The page is durable so the protocol survives without the screenshot.

## Narrative

### The problem it answers

Agent repositories accumulate prose: `AGENTS.md`, `CLAUDE.md`, `.cursor` rules, spec and architecture markdown, skills. Some of that text restates the code. Some of it is a rule a compiler or linter could hold. Some of it is genuine judgment. Nobody measures the split, so the text only grows.

The protocol replaces the judgment call with an inventory, a conversion, and a blinded test.

### Step 1 — Inventory and classify

List every document, rule, and skill file with its byte size. Classify each claim into one of three buckets:

- **(a) Restates code or types.** Delete it.
- **(b) Mechanically enforceable.** Convert it into a linter, a compiler check, a typed API, or a test. Then delete the prose.
- **(c) Irreducible judgment call.** A candidate to keep, and only if it is concise.

The three-way split is the load-bearing part. Most agent files mix all three, and the mixture is what makes them hard to trim.

### Step 2 — Prune and enforce

Move the enforceable rules into CI, lints, or tests first. Delete the dead prose. Shrink the root instructions to only what automated checks cannot catch.

Order matters. Enforce first, then delete. Deleting first invites a regression that the prose was holding back.

### Step 3 — Blinded ablation eval

1. Pick 1–2 representative real repository tasks, with an objective rubric and stress tests.
2. Pre-register a prune rule. Example: drop the larger text set unless its median beats the smaller set by 2 points or more.
3. Run 3 fresh isolated replicates per condition, on clean commits that differ **only** in the text under test:
   - **A** — full current instructions and skills.
   - **B** — domain-only instructions.
   - **C** — minimal root instructions only, with zero skills and no extra docs.
4. Audit the raw transcripts for leaks. Verify which files the agent actually opened, against which files merely sat in the system prompt.
5. Grade blinded diffs and built artefacts only. Strip branch names, SHAs, and notes. Use a separate judge model, plus automated probe tests.

Every choice here removes a way the test can lie: a condition that differs in two places, a text file the agent never read, or a grader that knows which arm produced the diff.

### Step 4 — Scorecard and enforce

Report the scorecard. Name the documents and skills that were never opened. Name where extra text hurt and where it helped. Delete everything that fails the pre-registered rule. Turn every recurring failure mode into a test or a lint, not into new prose.

### Empirical backing the evaluation cited

**ETH Zurich, arXiv:2602.11988** (Feb 2026), listed as "Are Repository-Level Context Files Helpful for Coding Agents?". It reports three numbers:

- Context files raised inference cost by more than 20% on average across several LLMs.
- LLM-generated context files cut task success by about 3%: +3.92 steps and +23% cost on a 138-issue Python benchmark.
- Human-written context files raised success by about 4%, and still raised cost by up to 19%.

**A 288-run two-agent ablation** (aclanthology.org/2026.realm-1.5.pdf; 15 Claude tasks and 17 Codex tasks, 3 strategies, 3 repeats). It observed a bounded null correctness effect: at most 10 percentage points for Claude, at most 15 for Codex. That paper notes the earlier literature is mixed.

The two results differ in magnitude. Take the shared instruction, not either number: measure in the repository you are about to change. [TENTATIVE: both figures are cited from the evaluation, which summarised them; neither paper was read here.]

### Cost control

Steps 1–2 are cheap and run everywhere. Step 3 costs 3 conditions x 3 replicates x 2 tasks = 18 isolated agent runs, plus judging. The evaluation splits the protocol in two:

- **Tier 1** — Steps 1 and 2 across the highest-churn repositories. Target: at least 40% fewer root-instruction bytes, and at least 3 hard-ban rules moved into CI or tests.
- **Tier 2** — Step 3 only, as a gate before adding or keeping any instruction or skill bundle larger than 3 KB.

### How it sits beside the other gates here

The blind-comparison habit is the same one recorded in @concepts/skill-restate-and-blind-eval.md: grade an output without knowing which arm made it. This page adds the byte inventory and the transcript open-rate check.

The protocol is also the precondition for a runtime guardrail. Once the checkable rules live in lints and tests, only command and path rules remain for a tool-call enforcer (@sources/eval-v1015-url-02-ratchet.md). Run this protocol first.

### Limits

- The protocol measures text volume against task success. It does not measure the cost of a wrong deletion; a rule that was load-bearing and rarely triggered can be lost quietly.
- Three replicates per condition is a small sample. The pre-registered rule protects against over-reading noise, not against noise.
- Step 5 grades artefacts and diffs. A rule that stops an agent from doing something unsafe can pass with no visible artefact change.

## Snippets

> "Audit all unstructured agent-facing text in this repo (AGENTS.md, skills, cursor rules, architecture/spec markdown docs) and replace as much of it as possible with executable code, types, lints, and tests. Then prove empirically what text actually earns its context window."
> [Source: Multi-Wiki Repo and Prompt Evaluation.docx, Image 1, 2026-12-06]

> "turn recurring failure modes into tests or lints, not new prose"
> [Source: Multi-Wiki Repo and Prompt Evaluation.docx, Image 1 — Step 4]
