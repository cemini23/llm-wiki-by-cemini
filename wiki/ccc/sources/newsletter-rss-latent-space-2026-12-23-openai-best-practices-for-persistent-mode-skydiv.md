---
title: "Latent Space — OpenAI Best Practices for Persistent Mode, Skydive and Dots (2026-12-23)"
type: source
related:
  - concepts/agent-completion-verification-gates.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-23-openai-best-practices-for-persistent-mode-skydiv.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | OpenAI Best Practices for Persistent Mode, Skydive and Dots |
| Author/Publisher | Latent Space (interview with Vaibhav "VB" Srivastav, OpenAI EMEA Developer Experience and Community Lead) |
| Type | Newsletter, RSS free tier |
| Published | 2026-12-23T15:00:00Z |
| URL | https://latent.space/p/openai-agentic-modes/ |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-23-openai-best-practices-for-persistent-mode-skydiv.md` |
| Read status | read |

## Narrative

### Persistent mode

GPT-6.3 Astra added "persistent mode" in Codex and the Responses API. It lets a developer start one task that can "work independently for hours, sometimes for more than a day," reasoning about the task's progress while it works. Srivastav said a year ago models spent at best half an hour or 45 minutes on a task and then stopped. The previous workaround was goal mode, an agent working through turns toward a pre-defined outcome, which he called "quite lossy" because context is lost between turns. Persistent mode "spans the entire task into one singular gigantic turn." `[Source: newsletter-rss-latent-space-2026-12-23-openai-best-practices-for-persistent-mode-skydiv.md]` `[TENTATIVE]`

Use cases: Srivastav named code migration, codebase upgrades, and security audits of legacy or new code. As a personal example he said persistent mode removed 20,000–30,000 lines of code from OpenAI's developer documentation by matching and reusing components.

Verification is the key preparation. Srivastav said the developer must define what a good output is before the agent starts. Visual cases are easy; code refactoring is harder. For shaving seconds off a cold boot, the developer must specify exactly what is measured and what a good or bad output looks like, then let the agent run. He also listed AGENTS.md guidance and guardrails, plus access to relevant Slack, GitHub and Linear discussions.

### Skydive

Skydive is described as a 10x faster version of Computer Use, available on some paid plans in the ChatGPT desktop apps for Mac and Windows (more limited in the UK and Europe). It is designed for voice commands, with text also supported, and uses GPT-6.1 Terra, a model released in October 2026 for fast computer use. It streams video and audio instead of screenshots.

Two large costs: privacy (the user streams a live desktop feed) and cost (very token-intensive). Srivastav said engineers already use Skydive to explore and orchestrate workflows such as QA across app versions. It is strongest in synchronous workflows, for example viewing a new design from several user perspectives. The article calls Skydive the least mature of the three interaction modes.

### Dots

Srivastav calls his dot Max. Each morning he calls it for five minutes to summarize the last 12 or 24 hours: merged PRs, missing items, Slack priorities, and email needing a reply. Max only drafts responses; Srivastav sends them himself. Max monitors Slack channels through the day, helps organize a personal ChatGPT site (PRs to review, people to follow up with), and blocks 15-minute calendar slots. It also handles coding drudgery: "I just have Max babysit all of my PRs on CIs. And it has this standing instruction that if there's any error on CI, just fix those within my PR."

### The three modes

The article's takeaway: persistent mode is shaping into a major AI engineering trend of 2027 for any harness, and the key rule is to define what a good output is before a long run starts. Skydive is least mature; if cost falls and privacy concerns ease, voice mode and fast computer use may make synchronous workflows common.

## Snippets

> "What persistent mode essentially does is that it spans the entire task into one singular gigantic turn"
> [Source: newsletter-rss-latent-space-2026-12-23-openai-best-practices-for-persistent-mode-skydiv.md]

> "For these, you really need to go down to the details of what exactly is the thing that you're measuring."
> [Source: newsletter-rss-latent-space-2026-12-23-openai-best-practices-for-persistent-mode-skydiv.md]

> "Skydive, also launched this month, is a 10x faster version of Computer Use"
> [Source: newsletter-rss-latent-space-2026-12-23-openai-best-practices-for-persistent-mode-skydiv.md]

> "I just have Max babysit all of my PRs on CIs. And it has this standing instruction that if there's any error on CI, just fix those within my PR."
> [Source: newsletter-rss-latent-space-2026-12-23-openai-best-practices-for-persistent-mode-skydiv.md]
