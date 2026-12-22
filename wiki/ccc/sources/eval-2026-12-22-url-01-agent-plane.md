---
title: "eval 2026-12-22 URL 1 — speedshop/agent-plane (UNVERIFIED_RETRIEVAL, HARNESS_WATCH)"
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
| Title | speedshop/agent-plane |
| Source type | URL — GitHub repository. Section "URL 1" inside the batch evaluation document (batch 2026-12-22) |
| URL | https://github.com/speedshop/agent-plane |
| Licence | **NOT FOUND**. Sibling repo `speedshop/agent-plane-t3` displays MIT, but that does not confirm this repo's SPDX licence |
| Stars / commits / issues | Stars: **NOT FOUND**. Commits: `c3b1e0c` on `spec/2_dispatcher.md` (indexed "4 hours ago", CI success, approx. 2026-12-22); `490fb82` on `PERF.md` (indexed "yesterday", CI failure). **2 open issues** (#206 dirty-tree launch from local, #207 onboarding prompt), 1 open PR |
| Tier | **UNVERIFIED_RETRIEVAL** |
| Harness verdict | **HARNESS_WATCH** |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Dual-Track Multi-Wiki Asset Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-22 |
| Read status | skimmed |

## Narrative

### What it is

A multi-harness AI agent isolation backend and control plane (`ap` CLI), maintained under speedshop by nateberkopec1. Each session gets separated trusted harness and workspace execution boundaries. The README describes two microVMs per session: one harness microVM for Claude Code, Codex, Pi, or agy, and one sandbox microVM. `spec/3_provisioner.md` specifies that on shared compute surfaces each sandbox runs in its own VM/microVM and the harness runs outside them, with no repo checkout, no Docker socket, and no local filesystem/shell tool. All calls route through an MCP gateway, model gateway, and secret proxy. The proxy mints short-lived tokens so agents never read raw keys.

It supports Apple Silicon macOS (Hypervisor.framework), Linux KVM, and remote AWS/GCP/Modal/Daytona/Nomad.

### Key numbers

- Memory: the README states ~2 GiB fixed control-plane RAM plus ~128 MiB per active session microVM. `PERF.md` budgets <=64 MiB per sandbox microVM. The 128 MiB session figure may reflect two microVMs per session; this is unconfirmed.
- Latency targets: <=100 ms up-front launch refusals and small file ops; <=10 s warm snapshot wake.

### Verdict reasoning

The document could not confirm the repo's own SPDX licence or star count. This triggers Gate #5 (`UNVERIFIED_RETRIEVAL` + Retry Queue) rather than a blind Pass. On Track B, active architectural churn caps it at `HARNESS_WATCH`: the project is dropping client-run sessions and local Nomad, commit `490fb822` has a failing CI, and #206 dirty-tree launch is open. The ~2 GiB fixed control-plane RAM overhead also counts against a pilot.

- **Harness fit:** accuracy-guardrails.
- **Bloat delta:** net-additive (~2 GiB fixed control-plane RAM, 64–128 MiB per active VM/session, `ap` daemon, Hypervisor/KVM lifecycle).
- **Bake-off gate:** confirm a permissive SPDX licence via `gh repo view`; wait for #206 to close and README churn to settle; run a bounded Apple Silicon macOS bake-off comparing native Claude Code against `ap new claude` on one repo, including a secret-proxy isolation test against env and `.env` exfiltration.
- **Brief action:** RETRY_LOCAL_PREFETCH.
- **Cross-wiki routing:** Cybersec wiki (secret-proxy and VM isolation architecture); CCC wiki/workstation-harness (watch item).

### Retry command — run locally with the `gh` CLI

```
gh repo view speedshop/agent-plane --json nameWithOwner,licenseInfo,stargazerCount,pushedAt,diskUsage,issues,defaultBranchRef
```

Inspect LICENSE, `.env.example`, `.dev.vars.example`, README, and size. Grade Pass if `diskUsage == 0`.

### Open questions

- `[NEEDS VERIFICATION 2026-12-22]` SPDX LICENSE file; stargazers_count; live commit timestamps; current Anthropic ToS alignment for `--subscription` token proxying; resolution of #206.

## Snippets

Verbatim quotes from URL 1 of the batch document:

> "Multi-harness AI agent isolation backend and control plane (ap CLI) maintained under speedshop by nateberkopec1."

> "Memory overhead is stated as ~2 GiB fixed control-plane RAM plus ~128 MiB per active session microVM in the README1, whereas PERF.md budgets <=64 MiB per sandbox microVM2"

> "License: NOT FOUND (Sibling repo speedshop/agent-plane-t3 displays an MIT license6, which does not confirm the SPDX license of speedshop/agent-plane itself.)"

> "Although README, PERF.md, specs, and issues were retrieved for speedshop/agent-plane1, its own SPDX license and star count remain unconfirmed, triggering Gate #5 (UNVERIFIED_RETRIEVAL + Retry Queue) rather than a blind Pass."
