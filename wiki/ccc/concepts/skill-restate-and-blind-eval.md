---
title: "A skill restates the task, then blind comparison grades it"
type: concept
related:
  - sources/newsletter-rss-latent-space-2026-12-04-deep-dive-on-grok-bot-10-lauren-tan-matt-palmer.md
  - entities/tools/grok-bot.md
  - concepts/thin-harness-fat-skills-garrytan.md
  - concepts/agent-code-review-economics.md
  - concepts/agent-prose-audit-protocol.md
  - sources/eval-v1015-image-01-poteto-prose-audit.md
updated: 2026-12-06
maturity: draft
---

## Raw Concept

Question this page answers: what two cheap habits make a reusable agent skill more reliable?

Synthesised from `@sources/newsletter-rss-latent-space-2026-12-04-deep-dive-on-grok-bot-10-lauren-tan-matt-palmer.md`, which is show notes only. Detail is thin. [TENTATIVE]

## Narrative

Two practices are named in the episode segment list.

**1. The skill restates the task before it starts.** The skill rewrites the request in its own words, then does the work. A misread instruction is caught at the start, where the correction is cheap, rather than at the end, where the output is already wrong.

This is a small preflight. It costs one short generation and it makes the skill's reading of the task inspectable. It also gives the reviewer a concrete object to correct.

**2. Blind comparison with a rubric grades the skill.** Skill quality is judged by comparing outputs on the same task without knowing which skill produced which. A rubric fixes the criteria. The episode also names **SkillOpt** as a skill-optimisation step.

The habit matters because a skill author is a bad judge of a skill. A blind pair removes the author's preference from the score.

**Third claim, not recorded.** The segment list includes "what the harness still owns as the models get better", but the capture is show notes, so the argument is missing. [OPEN QUESTION 2026-12-06: get the transcript for that segment]

**Why it matters here.** This wiki already treats a skill as an institutional-memory artefact. A restate step and a blind rubric are two low-cost gates that fit the existing skill-vetting pattern. See `@concepts/thin-harness-fat-skills-garrytan.md`.

**Same habit, applied to text volume.** @concepts/agent-prose-audit-protocol.md uses blind grading on instruction files rather than on skill output: three text conditions, blinded artefacts, a separate judge. The shared rule is that the arm which produced the output stays hidden from the grader.
