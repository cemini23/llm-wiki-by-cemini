---
title: "Pragmatic Engineer — what is a software factory, 1968 to 2026"
type: source
related:
  - concepts/claude-code-software-factory.md
  - concepts/agent-code-review-economics.md
updated: 2026-12-10
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | What's a "software factory" anyway? |
| Author | Gergely Orosz |
| Publisher | The Pragmatic Engineer |
| Type | Newsletter (free RSS teaser; full post may be paywalled) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-pragmatic-engineer-2026-12-08-whats-a-software-factory-anyway.md` |
| URL | https://newsletter.pragmaticengineer.com/p/what-is-a-software-factory |
| Retrieved | 2026-12-10 (published 2026-12-08) |
| Read status | read (teaser) |

## Narrative

This is the best short history of the software-factory idea. It gives a useful correction to the current agent narrative.

### The idea is old

- **1968**: Bob Bemer coins "software factory" in "The economics of software production". He wants standard tools and measurement, not automation.
- **1968**: Douglas McIlroy proposes mass-produced software modules at the NATO conference. Reuse and abstraction are too weak at the time.
- **1970s**: Hitachi builds the first working software factory. Late projects fall from 74% in 1970 to 7% in 1974. The gain comes from training programmers and managers in standard practice, not from automation. When Hitachi invests in tools, the late rate rises to 13-19%.
- **1976-1978**: SDC builds "The Software Factory" in Santa Monica. Nine of ten projects finish on time. The tenth, for the LAPD, breaks it: domain ignorance, scope creep, a two-year requirements phase, and obsolete hardware. SDC returns to dedicated teams.
- **2020s**: CI/CD, automated testing, and observability reach the old factory goals. Nobody calls them software factories.

### The agent era

- **Mid-2025**: Geoffrey Huntley publishes the Ralph loop: `while :; do cat PROMPT.md | claude-code ; done`. The loop is deterministic, the output is not.
- **Early 2026**: "Loop engineering" becomes a buzzword, then disappears. Orosz's explanation: Codex, Claude Code, and other harnesses absorbed looping behind one command, so most developers no longer build the loop.
- **Mid-2026**: "Dark factory" gains traction. Dex Horthy spends much of a year building one. It works for a few months, then the codebase becomes too complex to understand and bugs cannot be fixed. He throws it away. His replacement is **dark loops, not a dark factory**: automate the review-to-fix cycle, keep humans in the loop.
- OpenAI, Ramp, Stripe, Uber, and Monzo publish their own "software factories": cloud coding harnesses, AI review, agentic monitoring, AI SRE. Orosz's reading is that this is better tooling and more automation, not a new factory.
- Vendors now sell software factories: Factory, Warp, and Entire (Trails).

### The counter-position

Lauren Tan, the most prolific contributor to Grok Bot, reports 10,000 PRs per month. She attributes it to engineering rigour, static analysis, verification, and formal methods, not to a factory. She says the phrase should be retired.

### Why it matters

The historical pattern is stable: factory programmes fail when they assume that standard process plus automation replaces domain understanding. They succeed when they improve tools and training and keep a human feedback loop. Agent software factories repeat the same test.

## Snippets

> "The dark factory comes from this idea that there are factories where everything is automated by robots... But the full dark factory where you don't read any code." [Source: newsletter-rss-pragmatic-engineer-2026-12-08-whats-a-software-factory-anyway.md]

> "By 1974, only seven percent of projects were behind schedule compared to 74% in 1970; a circa 10x improvement... All without much focus on automation." [Source: same]
