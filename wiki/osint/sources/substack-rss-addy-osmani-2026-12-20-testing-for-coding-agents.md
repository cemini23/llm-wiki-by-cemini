---
title: "Addy Osmani's Blog — Testing for coding agents (2026-12-20)"
type: source
related:
  - concepts/agentic-code-quality-gates.md
  - concepts/agent-harness-verification-bottleneck.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-addy-osmani-2026-12-20-testing-for-coding-agents.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Testing for coding agents |
| Author | Addy Osmani (Addy Osmani's Blog) |
| Type | Substack, free RSS |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/substack-rss-addy-osmani-2026-12-20-testing-for-coding-agents.md` |
| URL | https://addyo.substack.com/p/testing-for-coding-agents |
| Published | 2026-12-20 |
| Read status | read |

## Narrative

### Core argument

The post argues that the most effective way to improve agent performance is to give the agent a way to check its own work. A validation loop lets the agent see a check fail, read the error, and retry before a human gets involved. More automated validation means more work can be delegated.

Osmani reports that about **90% of the Claude Code team's code is written and reviewed by Claude**. He argues that without verification loops a team can run one or two agents at a time, and with them dozens. This is a practitioner claim, not an audited figure. `[TENTATIVE]`

### What an agent needs from a check

- Run in one step, with no manual login or service start.
- Pass or fail clearly, with no interpretation needed.
- Include useful information on failure (for example, "Expected total $40, got $45").
- Be deterministic, so the agent cannot pass by re-running a flaky test.
- Be fast enough to run many times.

Type checkers, linters, and builds come first. Tests cover correctness.

### Test types covered

- **Unit and integration tests.** If the agent writes both code and test, it can get both wrong in the same direction. Give explicit inputs and expected outputs, and make the test fail first. Use real services where possible (for example, a real Postgres in a container), and mock only services you cannot control.
- **End-to-end tests.** The contract with the agent is "do not change the test, make this pass". This is harder to cheat because the test is outside the implementation. Seed each test with its own data, use reliable selectors, keep the environment hermetic, and treat flaky tests as bugs.
- **Property-based tests.** State invariants (round trips, boundaries, idempotence, consistency) and let a tool such as fast-check or Hypothesis generate cases. Examples given: a cart total never goes below zero, and processing a webhook twice equals processing it once.
- **TLA+ specs.** Model-check concurrency and distributed protocols before writing code. The worked example is a job queue where a stalled worker causes double billing. The spec checks the design, not the implementation.
- **Building an e2e suite with Claude Code.** A seven-step prompt: identify critical journeys, check the list, set up Playwright, make one journey pass with seeded data, add the rest one by one, run in a real browser, and add hooks so the agent cannot edit tests silently and must run the suite.

### Where it belongs

This is a software-engineering practice piece. It belongs in `osint-wiki` as an input to `concepts/agentic-code-quality-gates.md` and `concepts/agent-harness-verification-bottleneck.md`. The source capture is tagged for `ccc-wiki`; cross-wiki follow-up is for the orchestrator.

### Limits

- Single practitioner essay. The 90% claim is a team statement without a published measurement.
- The suggested workflow pieces (hooks, CLAUDE.md, CI) are advice, not tested here.

## Snippets

> "The most effective thing you can do to improve agent performance is to give it a way to check its work. This lets it self-correct. The more automated validation you can run, the more you can give to agents." [Source: substack-rss-addy-osmani-2026-12-20-testing-for-coding-agents.md]

> "About 90% of the Claude Code team’s code is written and reviewed by Claude. Without verification loops you can really only run one or two Claudes at a time, and with them you can run dozens." [Source: substack-rss-addy-osmani-2026-12-20-testing-for-coding-agents.md]

> "The quality of your test suite decides how much you can safely offload to agents, and you can also use them to write the tests you’re missing." [Source: substack-rss-addy-osmani-2026-12-20-testing-for-coding-agents.md]

## Dead Ends

- No GuruWatcher or CeminiSuite trading parameter. No alert threshold. Wiki context only.
