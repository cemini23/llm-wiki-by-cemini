---
title: "eval 2026-12-08 URL 14 — Google Labs Stitch Loop (proprietary waitlist agent, Context)"
type: source
related:
  - sources/eval-2026-12-08-url-20-swamp.md
updated: 2026-12-08
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Google Labs Stitch Loop |
| Source type | URL — web page, not a repository. Evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://stitch.google.com/loop/ |
| License | Proprietary Google Labs cloud service, waitlist gated. The companion `google-labs-code/stitch-skills` repository has licence NOT FOUND |
| Stars / commits / issues | Not applicable. Cloud waitlist |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document only) |

## Narrative

### What it is

An experimental always-on product and design-to-code agent from Google Labs. Access is through a global waitlist, with priority for Google AI Ultra accounts. The tagline: "Find what moves the needle. Loop until it does." The product claim: it "turns scattered signals into one clear priority, ships the fix, and monitors the metric".

Third-party coverage (Fello AI) puts the launch at 2026-11-18. TestingCatalog reports an internal codename, Jitro, and a link to Jules v2. Both are third-party claims. `[NEEDS VERIFICATION 2026-12-08]`

A companion open repository, `google-labs-code/stitch-skills`, is described by Activepieces as holding a `stitch-loop` skill that builds pages iteratively from a written brief. The licence is NOT FOUND.

### Why Context

The pattern is the interesting part. It is the same loop that `Projects/seo-pulse` runs:

1. Read the signal.
2. Pick one priority.
3. Ship the fix.
4. Watch the metric.

seo-pulse does steps 1 and 2 with deterministic collectors and Markdown tickets. Step 3 needs a human approval. Step 4 comes back through the next collector run.

The difference is control. Stitch Loop is closed, cloud-locked, waitlist gated, and it ships autonomously. The workspace rule is the opposite: a human gate before any live change.

### What fails

| Gate | Failure |
|---|---|
| Local-first | Cloud-only, Google account required |
| Human gate | Ships changes without approval |
| Zero cloud lock | No export, no self-host |
| Bloat accounting | An external control plane outside git and Claude Code |

### What to keep

The framing is worth one line in the comparison notes: "one clear priority, shipped, measured" is a good description of a telemetry-to-ticket loop. It is not a reason to adopt a closed agent.

`@sources/eval-2026-12-08-url-20-swamp.md` is the batch's other workflow-platform item. Both fail the same local-first gate for different reasons.

### Open questions

- `[NEEDS VERIFICATION 2026-12-08]` Check the `google-labs-code/stitch-skills` licence in a later batch, if the brief-to-UI pattern becomes relevant to Atlas101 or game-time.
- `[OPEN QUESTION 2026-12-08]` Does the loop pattern change any seo-pulse ticket format? Probably not; the ticket already names one priority per run.
