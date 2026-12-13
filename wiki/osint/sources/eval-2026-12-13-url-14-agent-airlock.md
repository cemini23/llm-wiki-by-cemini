---
title: "eval 2026-12-13 URL 14 — sattyamjjain/agent-airlock (capability-union exfiltration boundary, Extract)"
type: source
related:
  - concepts/agent-authorization-stack.md
updated: 2026-12-13
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | sattyamjjain/agent-airlock |
| Source type | URL — GitHub repository. Section "URL 14" inside the batch evaluation document (batch 2026-12-13) |
| URL | https://github.com/sattyamjjain/agent-airlock |
| License | **Apache-2.0** (Phase-0 verification, 2026-12-13). The evaluation document said MIT; the Phase-0 check is authoritative |
| Stars / commits / issues | **21 stars** (the document said 16; it has moved). Pushed **2026-12-13**. The document recorded 3 forks, a single developer, and a v0.10.3–v0.10.6 release line |
| Tier | **Extract** |
| Harness verdict | **HARNESS_WATCH** — no brief staged |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Repo Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-13 |
| Read status | skimmed |

## Narrative

### What it is

A Python in-process library. One Pydantic `@Airlock()` decorator adds a deterministic
contract and firewall layer to AI-agent tool calls and MCP servers. It provides strict
argument type validation with no silent coercion, ghost-argument stripping, LLM-readable
retry errors, PII and secret masking, rate limits and cost caps, a `.pth` startup-hook
inspection, an OWASP Agentic Top-10 (2026) coverage matrix, and a CVE regression bench
(`egress-bench`).

### The one thing to extract

The **Capability-Union Exfiltration Boundary**. It denies a tool call when the union of
capabilities across leases matches `{filesystem_read | credential_access}` combined with
`{non-allowlisted network_egress}`. A denied call names the triggering prior lease. An
auditable `UnionOverride` escape hatch exists for authorized use.

Pair that with **strict schema validation** and **ghost-argument stripping**. Together they
close two gaps that the current atto-mcp and local-abliterated-lab executor layers leave
open: a cross-call data-exfiltration path, and malformed tool calls that silently pass.

### Why it is Extract, not vendor

- **Maturity.** **21 stars** and a single developer. That is the reason not to vendor the
  package. It is also why no brief stages it as a dependency.
- **SBOM CVEs.** The document reports a CNCF SeeBOM scan of the v0.8.91 optional and MCP
  dependencies: 110 packages and 149 vulnerabilities, 15 critical. A clean-room stdlib
  extraction avoids that surface completely.
- **Weak model-in-the-loop gain.** The author's own Claude 5.5 AgentDojo evaluation showed a
  near-null attack-success reduction (+0–1%) at a +14% benign-refusal cost.

The clean-room code is about 50 lines of stdlib Python. It hardens atto-mcp vault privacy
and the local-abliterated-lab executor scope. Track B stays at HARNESS_WATCH: revisit only
above 250 stars, with multi-maintainer governance, a clean SBOM on v0.10.6 or later, and a
benign-refusal cost under 3%.

### Boundary

This page records the pattern for the OSINT wiki. It does not edit the atto or
local-abliterated-lab rollups; the operator writes those.

### Open questions

- `[NEEDS VERIFICATION 2026-12-13]` The current atto-mcp tool-call validation wrapper, so
  the clean-room capability-union leases bind to the local vault read tools and the
  local-only Antenati IIIF constraints.
