---
title: "eval v10.15 URL 1 — andrewyng/openworker (local-first desktop agent coworker)"
type: source
related:
  - concepts/agent-harness-operational-definition.md
  - concepts/bounded-authority-auditable-trajectories.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Source type | URL — GitHub repository |
| Title | andrewyng/openworker |
| URL | https://github.com/andrewyng/openworker |
| License | MIT, cited by a third party. The repository LICENSE file was not read directly. `[NEEDS VERIFICATION 2026-12-06]` |
| Stars / commits / issues | 21.3k stars, 3.1k forks. Last commit NOT FOUND; a Dec 5, 2026 blog notes a v0.3.1 open beta. Issue and PR numbers reach 262; the exact open count is NOT FOUND. |
| Tier | Context |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### What it is

A local-first desktop AI coworker and an embeddable agent SDK. The stack has four parts:

- a Python agent server built on aisuite
- a Tauri + React GUI
- a Rust speech-to-text sidecar
- an embeddable SDK (`@openworkerai/harness-sdk`) for TypeScript or an embedded Rust runtime

It supports bring-your-own-model across Anthropic, OpenAI, Google Gemini, OpenRouter, and local Ollama. A third-party review cites 30 tool-calling models across 13 providers. It also supports MCP integrations and NVIDIA OpenShell / macOS command sandboxing.

### The pattern worth keeping

Two design choices are the reason this page exists:

1. **Typed tool risk classes.** Four classes: read, write_local, exec, and a hard floor for irreversible operations. The hard floor requires human sign-off.
2. **An unattended Inbox.** Approval requests park in a queue that the user drains later. This separates autonomy from user attention without raising the autonomy ceiling, and it keeps approval provenance.

This is a governance pattern for approval, not a capability. It is the same problem that @concepts/bounded-authority-auditable-trajectories.md describes from another direction.

### Why it is Context and not a candidate

The harness track records a **net-additive** bloat delta. A Tauri app, a Python server, a Rust sidecar, and an OpenShell container layer duplicate the lean terminal Claude Code + Cursor workstation. There is no efficiency or accuracy gain to justify it.

The product track records no gap beaten. The evaluation marks every overlap as low or none, and the surfaces table sets only `ccc=YES`.

### Open questions

- The licence is quoted from a third-party tutorial. Confirm the LICENSE file.
- The exact open issue count is NOT FOUND.
- Windows builds are not code-signed. The project is an open beta with provider and SDK internals that change often.

Routing: wiki-only. CCC wiki is the only surface. A partial route to the Cybersec wiki exists for the sandbox pattern, but this ingest does not write outside `wiki/ccc/`.
