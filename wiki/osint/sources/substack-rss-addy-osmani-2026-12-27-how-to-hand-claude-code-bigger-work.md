---
title: "Addy Osmani's Blog — How to hand Claude Code bigger work (2026-12-27)"
type: source
related:
  - concepts/agentic-code-quality-gates.md
  - concepts/agent-harness-verification-bottleneck.md
  - concepts/claude-code-skills-md-workflow.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-addy-osmani-2026-12-27-how-to-hand-claude-code-bigger-work.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | How to hand Claude Code bigger work |
| Author | Addy Osmani (Addy Osmani's Blog) |
| Type | Substack, free RSS |
| Published | 2026-12-27 |
| URL | https://addyo.substack.com/p/how-to-hand-claude-code-bigger-work |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-addy-osmani-2026-12-27-how-to-hand-claude-code-bigger-work.md` |
| Read status | read |

## Narrative

Osmani gives 12 tips for delegating larger tasks to Claude Code while keeping control. The first tip is to let Claude verify its own work: teach it how to start and test the app, write that as a skill with `/run-skill-generator`, then run `/verify`. He warns to read the generated skill before committing it.

The other tips: give the whole ambitious version of the problem (in a demo, 12 crash reports led Claude to trace 11 to two root causes); describe the outcome and a measurable target (a CSV export fell from about 3.2 s to 40 ms, with the prompt asking for 20,000 readings under 100 ms); have Claude interview you before a big job; use a fresh subagent to try to disprove conclusions; add a Stop hook that runs tests; if you correct Claude twice, turn it into a CLAUDE.md rule and keep that file under about 200 lines; use plain-language `soft_deny`/`allow` rules for auto mode; move long jobs to the cloud; schedule recurring chores (Boris Cherny's daily chores produced 388 PRs, 180 merged); use `/ship` to prepare a PR; and ask what is hardest to undo before reviewing code.

The capture is the full free post. Product details are Claude Code-specific and may change. [Source: substack-rss-addy-osmani-2026-12-27-how-to-hand-claude-code-bigger-work.md]

### Where it belongs

This extends `@concepts/agentic-code-quality-gates.md` (verification and back-pressure) and `@concepts/agent-harness-verification-bottleneck.md`. The rule/skill guidance connects to `@concepts/claude-code-skills-md-workflow.md`. The source is tagged for ccc-wiki in its feed metadata; no other-domain page was edited.

### Limits

- Practitioners' tips, not a controlled study. The demo numbers are single examples.
- Some features are beta or version-dependent (Projects, Remote Control, `/ship`).
- No trading parameter.

## Snippets

> "Give your agent a way to verify its work. This can dramatically improve the quality of output." [Source: substack-rss-addy-osmani-2026-12-27-how-to-hand-claude-code-bigger-work.md]

> "If you have to correct Claude twice, make it a rule." [Source: substack-rss-addy-osmani-2026-12-27-how-to-hand-claude-code-bigger-work.md]

> "Don't trim a task by default just because you think Claude will fail. Ask for it all, and find the limit together." [Source: substack-rss-addy-osmani-2026-12-27-how-to-hand-claude-code-bigger-work.md]

## Dead Ends

- No project or trading-parameter fit. Claude Code workflow guidance only.
