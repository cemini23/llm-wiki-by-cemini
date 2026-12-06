---
title: "eval v10.15 URL 13 — Jakeschincariol/instagram-agent-skill (honest AUC, unmaintained)"
type: source
related:
  - concepts/skill-vetting.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Source type | URL — GitHub repository (Claude Code skill pack) |
| Title | Jakeschincariol/instagram-agent-skill |
| URL | https://github.com/Jakeschincariol/instagram-agent-skill |
| License | MIT |
| Stars / commits / issues | 10,912 (AgentCraft) to 11,559 gained over 61 days (Trendshift, Dec 5, 2026); about 1.4k–1.8k forks. Last commit Sep 13, 2026 (v1.0); 0 merged PRs in 61 days. 60 open issues, 25 open PRs. |
| Tier | Context |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### What it is

Thirteen MIT Claude Code skills for Instagram work (`/ig-reel`, `/ig-viral`, `/ig-caption`, `/ig-human`, `/ig-audit`, `/ig-reply`, and others), plus five offline stdlib Python 3 CLI tools: a hook scorer, a beat timer, a caption linter, a zero-width / AI-tell humaniser driven by `slop.json`, and a local AI-detection heuristics panel. A voice file at `~/.claude/instagram/voice.md` drives the set.

The design is deliberately harmless: it never posts, logs in, or auto-scrapes. Nothing gets posted until the operator says yes. It enforces `{{your number}}` placeholders so the model cannot invent a statistic.

### The published ablation — record the number honestly

The README reports a self-test on 74 real hooks.

- The hook scorer catches deliberately weak hooks at AUC 0.83.
- On well-formed hooks it barely beats a coin flip: AUC 0.56.
- Only the SPECIFICITY band separated by 60 median points. The STAKES and ADDRESS bands had identical medians.

So the tool is good at finding bad hooks and close to useless at picking winners among decent ones. The evaluation cites this as a rare case of a skill author publishing the negative half of their own result. Treat the tool as a weak-hook detector only.

### Why Context and not a Pass

The idea is worth keeping even though the pack is not installable. Three patterns transfer:

1. Offline, human-gated tools with no credentials.
2. A no-fabrication placeholder that fails visibly.
3. Evaluating a prompt scorer against a held-out set, and publishing the losing number.

Installing 13 Instagram skills would breach the Gate #3 anti-bloat rule, so the pack is not adopted.

### Maintenance fact

Unmaintained since Sep 13, 2026. Zero PRs merged in 61 days while 25 bugfix PRs wait, including 6 broken hook regexes and bundled-script path resolution bugs. Do not build on it.

### Relation to the audit checklist

Filed against @concepts/skill-vetting.md: this is an audit outcome for a third-party skill pack, with the licence, the maintenance state, and the author's own metric on record.

### Open question

- [OPEN QUESTION 2026-12-06] Re-produce the AUC 0.56 / 0.83 split locally before citing it outside this page. The numbers are the author's own and were not re-run here.
