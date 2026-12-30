---
title: "In-session voice harness — host adapter depth sets the ceiling"
type: concept
related:
  - sources/arxiv-amphionlive-full-duplex-voice-2612.13684.md
  - concepts/cross-process-plugin-agent-harness.md
  - concepts/voice-vs-keyboard-agent-input-robustness.md
  - sources/newsletter-rss-latent-space-2026-12-19-ainews-live-duplex-ai-from-openai-google-and-thi.md
  - sources/newsletter-rss-latent-space-2026-12-29-the-future-of-computing-is-a-conversation-kwindl.md
updated: 2026-12-30
maturity: draft
---

## Raw Concept

Question this page answers: how do you add a voice front end to an existing coding agent without replacing the agent?

From AmphionLive (`@sources/arxiv-amphionlive-full-duplex-voice-2612.13684.md`).

## Narrative

### The pattern

A shared orchestrator owns audio transport, turn-taking, barge-in, task delegation, and recording. Thin host adapters translate each agent's session history, draft state, and permission UI. The host keeps its own model, tools, repository context, and approvals.

### The depth ladder

Host extensibility decides the experience:

| Depth | Host examples | What is possible |
|---|---|---|
| Native | Pi, DeepSeek Harness | Live captions, push-to-talk, draft insertion, immediate abort, spoken approvals |
| Hybrid | Claude Code | External hooks plus a companion process: footer status, drafts, turn interruption; approvals stay native |
| Cooperative | Codex CLI | Tool server plus lifecycle hooks: status in tool outputs; no drafts or talk keys; redirects wait at tool boundaries |

The same orchestrator produces three different products. The host API, not the voice model, is the limiting factor.

### Mid-run steering

Hosts that accept mid-run input apply a spoken correction directly. Hosts that do not route the request to a parallel session, then queue or answer it. This is a usable fallback, but it is not steering.

### Design rules

1. Do not wrap the agent in a separate CLI. Attach in-session.
2. Share one runtime; keep adapters thin.
3. Design for the weakest host, then improve.
4. Keep permission prompts native. Voice approval is optional, not a replacement.

### Caveats

- The voice model still responds to side-talk and background speech.
- Delegation loses information at the handoff and at the spoken reply.
- This is input-surface tooling. It does not change planning or context management.

## Snippets

> "Each host retains its own coding model, tools, repository context, and permission prompts, while a shared orchestrator bridges spoken turns" [Source: arxiv-2612.13684-amphionlive-an-open-source-full-duplex-voice-int.pdf p.12]

> "without direct UI or prompt hooks, voice operates through a tool server and lifecycle hooks" [Source: same, p.14]
