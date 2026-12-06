---
title: "Scrolltide AI Studio skill — scroll-driven website skill pack (Context)"
type: source
related:
  - "@seo-wiki/concepts/on-page-seo-local.md"
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | scrolltide/ai-studio-skill |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki Repo and Prompt Evaluation v10.15 |
| URL | https://github.com/scrolltide/ai-studio-skill |
| License | Mixed. MIT for the skill instructions, house style, patterns, and `scripts/scrollshot.mjs`. Proprietary Copyright Scrolltide for the 9 bundled library builds and downloaded assets. GitHub does not recognise it as a single SPDX licence. |
| Stars / commits / issues | 460–465 stars; v1.0.0 on 23 Nov 2026; 1 contributor; 0 open issues |
| Tier | Context |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-06 |

## Narrative

A Claude Code plugin and Claude.ai skill for building scroll-driven websites. The package includes the full source of 9 shipped Scrolltide builds (`library/`), a house style measured across 317 published builds (`house-style.md`), vanilla JS scroll patterns (`patterns/`), a Node + Playwright + Chromium checkpoint QA script (`scripts/scrollshot.mjs`), and handoff prompts (`handoff.md`) for Lovable, Bolt, v0, and Cursor. The default output stack is Vite + React, Tailwind CSS, Lenis, and Framer Motion. A paid Scrolltide MCP server is optional on Yearly and Lifetime plans.

`scrollshot.mjs` captures the 0, 25, 50, 75, and 100 percent scroll positions on desktop and mobile. It flags stuck pinned stages, sideways scroll, missing fonts, and broken assets. That multi-checkpoint visual regression pattern is the only part with reuse value here.

The evaluation grades the item Context. The skill has no product fit. Heavy scroll-film landing pages conflict with Core Web Vitals and the fast static-atlas UX in FlavorOrigins. The harness verdict is NONE: Gate #3 excludes UI style packs, the repository is 13 days old with one contributor, and it is a funnel to paid MCP plans.

**Licence caution.** The licence is mixed. The 9 bundled library builds are proprietary and their redistribution as templates is prohibited. The pack cannot be vendored. Only a clean-room reading of the MIT `scripts/scrollshot.mjs` patterns is possible. Check the exact contents of the LICENSE file before any extraction `[NEEDS VERIFICATION 2026-12-06]`.

The repository is 13 days old as of 2026-12-06 and has one contributor. Treat all claims about it as young and single-source.
