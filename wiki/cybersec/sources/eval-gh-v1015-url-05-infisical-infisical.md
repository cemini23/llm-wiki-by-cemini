---
title: "eval v10.15 URL 5 — Infisical/infisical (open-core secrets and identity platform)"
type: source
related:
  - concepts/mcp-security-posture.md
  - concepts/secret-masking-regression-tests.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Infisical/infisical |
| Source type | URL — GitHub repository |
| URL | https://github.com/Infisical/infisical |
| License | MIT Expat for the core codebase. Separate proprietary licence for enterprise features under `ee/` |
| Stars / commits / issues | ~30k stars per a community article; the vendor blog reported 25k in Feb 2026; exact live count NOT FOUND / last commit NOT FOUND, but the repo is active (issue #10176 opened 9 hours before the eval) / open issue count NOT FOUND |
| Tier | Context |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — a section inside that document, not a separate file |
| Evaluated | 2026-12-06 (eval v10.15) |

## Narrative

### What it is

A self-hostable secrets and identity platform. The feature set covers secrets management, a KMS, internal PKI, privileged access management, secret scanning, and identity governance for AI agents and MCP servers ("Agent Vault").

The stack is Node and TypeScript, Postgres, Redis and Docker Compose.

### What the eval says to know, and what to discount

The eval grades this Context for one reason. It is a mature reference for agent-credential governance. That idea is useful to the wiki. The shipping decision is not.

Two cautions apply.

1. **The RBAC paywall.** Late in 2026, self-hosters reported newly enforced Enterprise RBAC restrictions on custom roles. The Infisical founder said the feature was priced as paid since April 2024, but was previously unenforced. Custom roles now sit behind a commercial tier. The useful parts are therefore not fully open, even though they are in the same product.
2. **Open-core maintenance risk.** A vendor can enforce a licence boundary in a patch release. A design that depends on a paid feature can break on upgrade with no code change.

Do not read "MIT core" as "fully open product." The MIT licence covers the core codebase only. The `ee/` directory carries a separate proprietary licence.

### Why it does not fit our stack

The deployment needs Docker, Postgres and Redis plus a web dashboard. Our active projects are single-operator or local-first tools. They keep API tokens local without running database containers. Adding this stack is net-additive bloat for no gain.

The eval also records two open self-hosted bugs: `.env` export quoting mismatches, and Cloudflare account-token rejections.

### Relevance to the wiki

Two concept pages carry the transferable ideas:

- @concepts/mcp-security-posture.md — credential governance for agent and MCP identities.
- @concepts/secret-masking-regression-tests.md — proving a redactor does not leak its own fixtures. That is the check any secrets tool must pass.

### Implementation notes

- Licence and local-first gate: PASS_PERMISSIVE for the core (MIT). The `ee/` directory is proprietary. Local-first holds only if you self-host the full stack.
- Business risk: open-core feature gating on self-hosted instances. Open self-hosted bugs in `.env` export and Cloudflare token handling.
- [NEEDS VERIFICATION 2026-12-06]: exact live star count and open issue count. Also confirm the current `ee/` licence terms before any feature comparison.

### Routing

Cross-wiki routing: Cybersec wiki primary; CCC wiki secondary (agent credential governance reference). Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.

## Snippets

> "Infisical is a mature open-core secrets and identity security platform, but deploying a Postgres + Redis + Docker secrets server violates our anti-bloat discipline for solo-operated repos" [Source: eval v10.15 URL 5, retrieved 2026-12-06]

> "late-2026 self-hosted community friction over newly enforced Enterprise RBAC restrictions on custom roles (which Infisical's founder noted were priced as paid since April 2024 but previously unenforced) illustrates open-core maintenance risk" [Source: eval v10.15 URL 5, retrieved 2026-12-06]
