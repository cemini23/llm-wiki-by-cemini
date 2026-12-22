---
title: "eval 2026-12-22 URL 7 — alexjamesgodfrey/sbxctl (UNVERIFIED_RETRIEVAL, HARNESS_WATCH)"
type: source
related:
  - concepts/agent-vm-sandboxing.md
updated: 2026-12-22
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | alexjamesgodfrey/sbxctl |
| Source type | URL — GitHub repository. Section "URL 7" inside the batch evaluation document (batch 2026-12-22) |
| URL | https://github.com/alexjamesgodfrey/sbxctl |
| Licence | **NOT FOUND** |
| Stars / commits / issues | **NOT FOUND / NOT FOUND / NOT FOUND** (document; still UNVERIFIED_RETRIEVAL on 2026-12-22) |
| Tier | **UNVERIFIED_RETRIEVAL** |
| Harness verdict | **HARNESS_WATCH** |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Dual-Track Multi-Wiki Asset Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-22 |
| Read status | skimmed |

## Narrative

### What it is

`sbxctl` / `sbx` CLI for "sleepable cloud dev sandboxes" that sleep when idle, wake in seconds with persistent disk, surface in T3 Code and Rex, and keep "credentials at the network edge, never inside a sandbox". The document verified this via the official landing page `https://sbxctl.dev/` (linked directly to github.com/alexjamesgodfrey/sbxctl) and author profile alexjamesgodfrey (48 repos, 11 followers, Palo Alto).

It ships `curl -fsSL https://sbxctl.dev/install | bash` (macOS/Linux, `~/.sbx/bin`), `sbx config import team.toml`, `.sbxctl/config.toml`, `sbx up/ls/sleep/tui/doctor`, `sbx skill show`, and `sbxctl.dev/llms.txt`.

The document rejects `pkg.go.dev/github.com/Makepad-fr/sbxctl` as a different repository slug. None of its Go 1.27 or Docker Sandboxes SDK details apply.

### Verdict reasoning

GitHub metadata (LICENSE, stars, commits, issues, source tree, backend requirements) could not be confirmed. This triggers Gate #5 (`UNVERIFIED_RETRIEVAL` + Retry Queue). It caps at `HARNESS_WATCH` because it presents as a single-dev cloud-first sandbox tool with account sign-in and metered cloud usage. This fails Gate #3's local-first bar unless a self-hostable mode exists.

- **Harness fit:** accuracy-guardrails.
- **Leverage claim:** sleepable sandboxes that hold credentials at the network edge aim to block untrusted coding-agent skills from reading raw API keys. This overlaps in security goal with URL 1 (`speedshop/agent-plane`).
- **Bloat delta:** net-additive (adds the `sbx` CLI + remote cloud sandbox infra, auth sign-in, and cloud billing surface).
- **Cost / API Billing Gate:** BUDGET_DECISION_REQUIRED (cloud sandbox compute costs and provider keys are unverified).
- **Bake-off gate:** pre-fetch GitHub metadata via `gh repo view` before any pilot consideration; verify SPDX licence, commit cadence, maturity, local/self-hosted option, and underlying cloud compute cost.
- **Business risk:** the `curl | bash` installer pattern and mandatory cloud sign-in/hosting create supply-chain and data-egress risk for private Atto/Collectibles data.
- **Brief action:** RETRY_LOCAL_PREFETCH.

### Retry command — run locally with the `gh` CLI

```
gh repo view alexjamesgodfrey/sbxctl --json nameWithOwner,licenseInfo,stargazerCount,pushedAt,diskUsage,issues,defaultBranchRef
```

Inspect LICENSE, `.env.example`, `.dev.vars.example`, README, and size. Grade Pass if `diskUsage == 0`.

### Open questions

- `[NEEDS VERIFICATION 2026-12-22]` SPDX license, GitHub stars/commit history, local/self-hosted option, cloud provider backend, and pricing.

## Snippets

Verbatim quotes from URL 7 of the batch document:

> "sbxctl / sbx CLI for "sleepable cloud dev sandboxes" that sleep when idle, wake in seconds with persistent disk, surface in T3 Code and Rex, and keep "credentials at the network edge, never inside a sandbox"23."

> "(NOTE: Reject pkg.go.dev/github.com/Makepad-fr/sbxctl24 as a different repository slug — none of its Go 1.27 or Docker Sandboxes SDK details apply here.)"

> "It caps at HARNESS_WATCH because it presents as a single-dev cloud-first sandbox tool with account sign-in and metered cloud usage23, failing Gate #3's local-first bar unless self-hostable mode exists."

> "curl | bash installer pattern and mandatory cloud sign-in/hosting create supply-chain and data-egress risk for private Atto/Collectibles data."
