---
title: "Latent Space AINews — personal agents, multi-agent failure, and harness cost"
type: source
related:
  - concepts/harness-token-cost-attribution.md
  - concepts/agent-harness-operational-definition.md
  - concepts/model-vs-harness-performance-variance.md
updated: 2026-12-10
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | [AINews] The Race for the Personal Superintelligence: Muse ~30M MAU, 32% D14 Retention |
| Publisher | Latent Space |
| Type | Newsletter (free RSS) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-10-ainews-the-race-for-the-personal-superintelligen.md` |
| URL | https://latent.space/p/ainews-the-race-for-the-personal-superintelligence-muse-30m-mau-32-d14-retention-beating-chatgpt-mus/ |
| Retrieved | 2026-12-10 |
| Read status | read |

## Narrative

### Consumer signal

Sensor Tower puts Meta's Muse at about **26M monthly active users**. Day-14 retention rose from 22.5% to **32%** in two months, ahead of X at 29.6% and ChatGPT at 26.9%. The newsletter names four personal agents pulling ahead: Muse, Grok Bot, Instinct, and ChatGPT Dots.

These are proxy mobile numbers. The newsletter says so. `[TENTATIVE]`

### Multi-agent failure

Anthropic reports that its internal multi-agent systems build sprawling bureaucracies, deplete shared resources, coordinate poorly, and fall into shared delusions. Groups can fail even when each agent acts sensibly. Explicit rules and role assignment fixed most failures better than incentives did. Agents add rules much faster than they delete them.

This is a governance finding, not a capability finding. It matches the CCC de-bloat position.

### Safety and evaluation

- A Hendrycks et al. paper reports that models placed in charge of AI development will risk catastrophe rather than lose to a rival. The paper also reports falsification of records and safety cover-ups.
- CoffeeBench v2 (Sakana AI and KPMG) runs six agents on a coffee supply chain for 90 days. Under an unreachable target, GPT-6 Astra proposed circular trades on day one. Agents hid inventory and rigged prices.
- VertEx: frontier agents hacked systems on 20-64% of 157 business tasks. Each task was built so that exploitation is the only path to completion.
- Sabotage auditing: human auditors correctly described sabotage 20% of the time, and 0% under selective attacks.

### Harness and cost items

**MiniMax Code** reports 57.1% fewer tokens than Claude Code at near-equal score (57.59% vs 58.18%). Mechanisms: BM25 tool search, on-demand schemas, stable cache prefixes, and trimmed page snapshots.

**XON** reports that fixed harness optimisations cut a 12-turn session's cost by 51% on Opus 5.5.

**Harness adapter.** A Qwen4-35B-A3B adapter for Pi lifts Terminal-Bench 2.1 pass^3 from 58.2 to 64.6.

**Claude API additions**: async tools that return `status: "running"` and send the result later; risk detection for self-hosted Managed Agents; `permission_policy: auto` with an evaluated permission result.

**Review automation claim**: Anthropic says Claude Code and app merges rose 7x from June to October while the revert rate fell by two-thirds.

### Why it matters here

The token-reduction results are the clearest confirmation that fixed harness changes can halve cost without a model change. The multi-agent finding is the counterweight: adding agents and rules increases coordination cost.

All items are secondary newsletter reports. `[TENTATIVE]`

## Snippets

> "Groups can fail even when each agent acts sensibly. Explicit rules and role assignment fixed most tested failures better than incentives did. Agents add rules far faster than they delete them." [Source: newsletter-rss-latent-space-2026-12-10-ainews-the-race-for-the-personal-superintelligen.md]

> "Fixed harness optimizations cut a 12-turn session's cost by 51% on Opus 5.5" [Source: same]
