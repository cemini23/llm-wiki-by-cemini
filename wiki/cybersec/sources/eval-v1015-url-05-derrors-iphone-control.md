---
title: "eval v10.15 URL 5 — Derrors/iphone-control (Rust iOS MCP daemon)"
type: source
related:
  - concepts/mcp-security-posture.md
  - concepts/mobile-pentest.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Derrors/iphone-control |
| Source type | URL — GitHub repository |
| URL | https://github.com/Derrors/iphone-control |
| License | MIT |
| Stars / commits / issues | 400 stars, 77 forks / active (Dependabot commit `1c73b61`, v0.2.0 or newer releases) / 2 open issues |
| Tier | Context |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — a section in that document, not a separate file |
| Evaluated | 2026-12-06 (eval v10.15) |

## Narrative

### What it is

A single-binary Rust daemon with four parts: the daemon, an MCP server, a bundled Claude Code Agent Skill plugin, and an optional live browser viewer. An AI agent uses it to drive real iPhones and iPads over USB or Wi-Fi from macOS or Linux. It needs no Xcode and no jailbreak. It replaces Derrors/iphone-control-toolkit.

On iOS 27 and later it uses the native Accessibility Service, HID, CoreDevice and hardware video at about 60 fps. That path needs no Apple ID and no signing. On iOS 17 to 26 it falls back to WebDriverAgent with automatic re-signing. That fallback needs a dedicated free Apple ID and an Anisette server.

The repository also supports parallel multi-device instances, 20-step `iphone_batch` calls, installers signed with Ed25519 and SHA-256, Unix control sockets at mode 0600, and gitleaks in CI.

### HARD BAN — CeminiParlays

**Do not use this tool, or any iOS control daemon, against Projects/CeminiParlays.**

CeminiParlays holds two hard bans: no auto-fill or auto-submit of slips, and the operator types lines plus displayed American odds. An iOS control daemon that can drive a mobile sportsbook or pick'em app is exactly the auto-fill path that project forbids. The eval records no compliant revenue path.

### Revenue lens

- Revenue hypothesis: none compliant. No Priority #1 to #3 project needs physical iOS device UI automation.
- Revenue confidence: none. Revenue timeline: speculative.
- Project fit: none. A minor authorized-device mobile testing reference for the local-abliterated-lab only.
- Shipped-stack gap beaten: NONE — ALREADY COVERED.
- Integration play: wiki-only.

### Why it is worth a page

The eval keeps this item for one reason. The repository documents its own limits honestly. SECURITY.md states that an auto-unlock option stores the passcode in plaintext on disk. It also states that a prompt-level `iphone_confirm` instruction is not hard enforcement, because an agent can skip the step.

That is the same conclusion as @concepts/mcp-security-posture.md: approval must be enforced at the execution layer, not in the prompt. It also gives a concrete iOS device automation case to @concepts/mobile-pentest.md.

### Tier under the dual-track rubric

Context. Harness verdict NONE. Physical iOS automation gives zero leverage across the macOS terminal, CLI, SSG and Python coding harness.

### Implementation notes

- License and local-first gate: PASS_PERMISSIVE. MIT, local USB or Wi-Fi daemon. The iOS 17 to 26 fallback needs a free Apple ID and an Anisette server.
- Business risk: high operational blast radius if it connects to a personal phone. `iphone_web_eval` can read non-HttpOnly cookies and localStorage. Auto-unlock writes the passcode in plaintext. MCP confirmation is not enforced.
- Strictly prohibited for CeminiParlays.

### Routing

Cross-wiki routing: Cybersec wiki primary, CCC wiki for the MCP threat-model documentation pattern. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.

## Snippets

> "explicitly documents why prompt-level iphone_confirm instructions are NOT hard enforcement" [Source: eval v10.15 URL 5, retrieved 2026-12-06]
