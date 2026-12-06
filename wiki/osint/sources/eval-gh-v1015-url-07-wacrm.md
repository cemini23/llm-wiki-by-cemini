---
title: "ArnasDon/wacrm — self-hosted WhatsApp CRM template (Pass, Dead End)"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | ArnasDon/wacrm |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki GitHub Repo Evaluation (batch 2026-12-06) |
| URL | https://github.com/ArnasDon/wacrm |
| License | MIT (per wacrm.tech; the GitHub LICENSE file was not fetched) |
| Stars / commits / issues | 3.5k stars (7.4k forks); last commit NOT FOUND; open issues NOT FOUND |
| Tier | Pass |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-06 |

## Narrative

wacrm is a self-hostable WhatsApp Business API CRM template. The stack is Next.js, Supabase (Postgres plus pgvector), Tailwind CSS, Meta webhooks, and a REST API. An optional MCP server sits in `mcp-server/`. The product features are a shared inbox, Kanban deals, broadcasts, and no-code automations.

The evaluation grades the item Pass. No active product runs a WhatsApp sales desk or a support team, so there is no revenue fit. The licence gate returns `CLOUD_LOCK_REJECT`: the template needs the Meta WhatsApp Business API and hosted Supabase, so it cannot run local-first.

Two 2026 security flaws are recorded. CVE-2026-49141 is a multi-tenant row-level-security authorization bypass through the service-role client. It is patched in PR #194. CVE-2026-67530 affects `send_webhook` automation validation in version 0.7.0 and earlier.

## Dead Ends

Do not retry this repository. The WhatsApp CRM lane does not exist in the portfolio. The cloud lock alone stops a local-first install. If a messaging CRM is ever needed, start from a different base; the RLS-bypass history is a poor foundation.
