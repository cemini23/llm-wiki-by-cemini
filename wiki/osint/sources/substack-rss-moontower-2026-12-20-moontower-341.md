---
title: "Moontower Meta — Moontower #341 (2026-12-20)"
type: source
related:
  - concepts/socratic-tutor-agent-skill.md
  - concepts/agent-skills-procedural-anchoring.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-moontower-2026-12-20-moontower-341.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Moontower #341 |
| Author | Moontower Meta (Kris Abdelmessih) |
| Type | Substack, free RSS |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-moontower-2026-12-20-moontower-341.md` |
| URL | https://moontowermeta.com/moontower-341/ |
| Published | 2026-12-20 |
| Read status | read |

## Narrative

### Holiday issue

The author says Moontower will take the next few weeks off and return in January, as it has for seven years.

### A tutor for the break

The lead item points to **Jane Street's open-source `socratic-tutor` skill** (`SKILL.md` on GitHub, published in November). Drop it into Claude Code or paste it as a prompt, then say "teach me" on a topic.

Behaviour described:

- Breaks a topic into **4 to 10 subskills** and runs a short diagnostic first.
- Places the learner on a map from **0 (unaware) to 5 (can teach / handle edge cases)**.
- Asks one question at a time and waits.
- Uses retrieval practice (a level goes up only after 2+ independent checks, at least one from unprompted recall), spacing and interleaving, generation, and productive struggle.
- "No fake competence": vague or partially correct answers do not pass; it does not attribute insight the learner did not express, and it does not flatter. It explains after 2-3 failed attempts and re-tests from another angle.

The author calls it about 100 lines of instructions and says it was humbling on a question about volatility scaling with √n.

### 2026 reader favourites

Top overall: "the sound of inevitability" (on Leopold), "oil options and the raw gamma paradox", "phantom zone", "after this post you will be sizing bets in your head", "So you're interested in trading…". Top paid posts include "market maker privilege", "how a high implied vol can be cheap", "using tick data for spot-vol correlations", "A devilish question for option sellers", "sticky vs floating strike". A long by-topic list follows (options pricing and vol, market making, sizing trades, hedging and tails, macro, personal investing, careers, everything else), with free/paywalled labels.

### Other items

- **Option Trench Bootcamp**: free course made from 34 episodes (about 30 hours) of The Option Trench with Erik Smolinski, arranged in 9 phases with transcripts, questions, and progress tracking.
- Links: Investment Beginnings course; guest spots on Excess Returns, The Alpha Exchange, and Bet The Process.
- Weekly recap links: "lower doesn't mean cheaper" and "The Acceptance Rate Fallacy".

### Where it belongs

Feeds `concepts/socratic-tutor-agent-skill.md` (the agent skill pattern) and `concepts/agent-skills-procedural-anchoring.md`. The favourites list is an index only.

### Limits

- Newsletter issue. Paywalled posts appear as titles and links only; their content is not captured. `[TENTATIVE]`
- The skill file itself was not read here.

## Snippets

> "It breaks the topic into 4 to 10 subskills, runs a short diagnostic before it teaches anything, and puts you on a map from 0 (unaware) to 5 (can teach it / handle edge cases)." [Source: substack-rss-moontower-2026-12-20-moontower-341.md]

> "No fake competence: A vague or partially-correct answer is not correct. It won’t attribute to the user any insight they did not actually express. And: Do not flatter." [Source: substack-rss-moontower-2026-12-20-moontower-341.md]

> "100 lines of instructions paired with an LLM’s pre-trained knowledge is the best (and most tireless) tutor you’ll find." [Source: substack-rss-moontower-2026-12-20-moontower-341.md]

## Dead Ends

- No GuruWatcher or CeminiSuite parameter. A learning/tooling issue.
