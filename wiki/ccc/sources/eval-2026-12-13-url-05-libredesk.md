---
title: "eval 2026-12-13 URL 5 — abhinavxd/libredesk (Context, self-hosted helpdesk)"
type: source
related:
  - concepts/cross-wiki-tool-eval-inventory.md
updated: 2026-12-13
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | abhinavxd/libredesk |
| Source type | URL — GitHub repository. URL 5 is one section inside the Cemini Multi-Wiki Repo Evaluation (batch 2026-12-13) |
| URL | https://github.com/abhinavxd/libredesk |
| Licence | **AGPL-3.0** |
| Stars / commits / issues | 3.9k stars. 455 forks. Active in December 2026; v2.9.x and v3.0.0 releases. 88–89 open issues and 58–60 open PRs |
| Tier | **Context** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Repo Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-13 |
| Read status | skimmed |

## Narrative

A self-hosted customer support desk. It ships as a single Go binary with a Vue.js 3 and Shadcn UI front end, on PostgreSQL and Redis. Features include a shared inbox (email and IMAP, a live chat widget, WhatsApp through the Meta Cloud API), a multilingual searchable help center, an AI chat assistant and agent copilot, SLA management, CSAT analytics, OIDC SSO and webhooks.

It is a capable open-source alternative to Intercom and Zendesk. It is Context only:

- **Licence.** AGPL-3.0 blocks product integration.
- **Weight.** It needs PostgreSQL and Redis, plus ongoing patching. Open IMAP bugs remain.
- **No gap.** Neither Atto nor Atlas101 faces a ticket-volume bottleneck today.

It is recorded as future operational optionality, not as an adopted component. It also needs a Go vulnerability review before any host decision.
