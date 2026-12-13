---
title: "eval 2026-12-13 URL 1 — twobirdsfly/Hentai-Park (Pass, Dead End)"
type: source
related:
  - concepts/ai-game-dev-tool-stack-2026.md
updated: 2026-12-13
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | twobirdsfly/Hentai-Park |
| Source type | URL — GitHub repository. URL 1 is one section inside the Cemini Multi-Wiki Repo Evaluation (batch 2026-12-13) |
| URL | https://github.com/twobirdsfly/Hentai-Park |
| Licence | **AGPL-3.0** |
| Stars / commits / issues | About 10.7k stars and 1.3k forks. Active in December 2026; merged PRs on 2026-12-12. Issue count not found |
| Tier | **Pass** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Repo Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-13 |
| Read status | skimmed (evaluation document, not read at source) |

## Narrative

A cross-platform adult-media aggregator client. It searches and ranks images, videos, audio, novels and game resources across third-party sites. It also downloads files offline, translates text, and offers privacy controls.

The stack is a native Rust core (`park-ffi`, `park-runtime`, `park-net`). Clients exist in Kotlin for Android, Swift for Apple, TypeScript and React for the web, and C# for Windows. Only the Android build is a recommended production build.

It has no fit with the castle-sim or RTS work. It solves no product gap. It adds no workflow leverage.

Two gates fail:

1. **Licence.** AGPL-3.0 copyleft blocks vendoring of any kind.
2. **Business risk.** Third-party site scraping carries legal and reputational risk. The return is zero.

**Verdict: Pass.** No brief. Wiki only.

## Dead Ends

Do not re-evaluate Hentai-Park on its star curve. The repository gained about 10,400 stars from 2026-11-14 to 2026-12-13, and that growth is not evidence of fit. The grade fails on scope and licence, not on maturity. The wiki keeps no adult-media tooling, and no active project needs it.

Routing: wiki-only; no brief. No cross-wiki route.
