---
title: "FireAnt: Efficient On-Device Agentic Phone Control"
type: source
related:
  - concepts/agent-harness-castle-project.md
updated: 2026-12-06
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | FireAnt: Efficient on-device agentic phone control |
| Authors | Amir Jalalirad, Tribhuvanesh Orekondy, Aleix Torres-Camps, and others (Qualcomm AI Research) |
| Affiliation | Qualcomm AI Research |
| Type | arXiv preprint, cs.AI |
| arXiv | 2612.06285v1 (3 Dec 2026) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/game-dev/arxiv-2612.06285-fireant-efficient-on-device-agentic-phone-contro.pdf` |
| Retrieved | 2026-12-06 |
| Pages | 45 |
| Read status | read |

## Narrative

Most phone-control agents work through pixels: screenshot, find elements, tap coordinates. This costs context length, latency, and robustness against a UI redesign. FireAnt takes a different route. It treats efficiency as a property of the environment and the agent together, not of the agent alone.

The three pieces:

- **Mocked environment.** Target apps are mocked as lightweight FastAPI servers, not full GUI stacks. Data generation and training become cheap, parallel, and offline.
- **API-first agent.** The agent plans and acts only over structured APIs, never over pixels.
- **Portable Action Layer.** It reconciles the difference between the mock environment and the real on-device environment. The same policy deploys to either without retraining.

Results: the trained policy Pareto-dominates GUI-grounded and frontier general-purpose baselines on success rate versus efficiency, on both MobileWorld and MobileGym++. The paper also shows efficient control of real phone apps under on-device memory and latency limits.

**Relevance to game development: none.** The paper is about phone-app automation, and it has no game content. The only transferable idea is a general harness pattern: mock the target system as a cheap, structured API, train against the mock, and keep a thin layer that maps the mock to the real system so the same policy runs on both. This is not adopted here. Recorded so the idea is not lost, and marked not-adopted so it does not look like a castle-sim design input.

## Snippets

> "target applications are mocked as lightweight FastAPI servers rather than full GUI stacks ... the agent plans and acts exclusively over these structured APIs, never over pixels; and a Portable Action Layer reconciles the interface differences ... so the same policy deploys to either without retraining."
[Source: arxiv-2612.06285-fireant-efficient-on-device-agentic-phone-contro.pdf p.1]
