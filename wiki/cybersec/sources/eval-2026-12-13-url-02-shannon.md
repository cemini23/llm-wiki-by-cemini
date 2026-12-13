---
title: "eval 2026-12-13 URL 2 — KeygraphHQ/shannon (Extract, AGPL-3.0 clean-room)"
type: source
related:
  - concepts/ai-pentest-harness-landscape.md
updated: 2026-12-13
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | KeygraphHQ/shannon |
| Source type | URL — GitHub repository. URL 2 is one section inside the Cemini Multi-Wiki Repo Evaluation (batch 2026-12-13) |
| URL | https://github.com/KeygraphHQ/shannon |
| Licence | **AGPL-3.0** confirmed. A commercial licence is also offered. The companion GitHub Action `KeygraphHQ/shannon-action` is Apache-2.0 |
| Stars / commits / issues | **53,188 stars**. Last push 2026-12-02. v3.7.0 released about two weeks before 2026-12-13. Issue count not found |
| Tier | **Extract** |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Repo Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-13 |
| Read status | skimmed (evaluation document, Phase-0 licence confirmation) |

## Narrative

An autonomous AI pentester for web applications and APIs. It runs locally by CLI (`npx @keygraph/shannon@latest`) or in CI/CD through the Apache-2.0 GitHub Action. It supports BYOK providers: Anthropic, OpenAI, xAI through Bedrock or Azure, AWS Bedrock, OpenAI Codex subscriptions, and custom base URLs. Keygraph does not proxy model traffic.

Three mechanisms are worth extraction:

1. **Two-stage, source-aware trust-boundary mapping.** Stage one reads the source code and maps the architecture and its trust boundaries. Stage two drives browser-automated live exploitation against the mapped surface. The mapping comes before the attack, not after it.
2. **"No exploit, no report" gate.** A finding reaches the report only when a reproducible proof-of-concept exploit confirms it. This removes speculative, false-positive scanner noise.
3. **Dual-status SARIF 2.1.0 output.** The report lists both proven exploits and unexploited leads, each with an explicit status. Reports also exist as PDF, Markdown and JSON. The tool supports resumable workspaces and authenticated login, TOTP and email flows.

### Phase-0 confirmation — 2026-12-13

Phase-0 confirms the licence and the star count. `KeygraphHQ/shannon` is **AGPL-3.0**, with **53,188 stars**, last pushed **2026-12-02**. The document's Extract grade is correct, and the licence is the reason. AGPL-3.0 forbids vendoring of any kind. No code enters the workspace. The pattern is re-implemented clean-room.

### Why the extract is clean-room only

The workspace runs an owned local lab on abliterated models. That lab avoids cloud safety refusals. The extraction target is the pattern, not the code:

- Map source-level trust boundaries first, then attack the live surface.
- Admit a finding to the report only after a reproducible PoC proves it.
- Emit SARIF 2.1.0 with an explicit `exploited` or `unexploited` status per finding.

These upgrades raise report signal-to-noise in the owned lab. They cost $0 in API fees when they run on local models. A direct cloud run costs tokens for about 1 to 1.5 hours of active scanning. That is a budget decision, not a licence issue.

### Open questions

- `[NEEDS VERIFICATION 2026-12-13]` A third-party podcast listing claims a 96.15% success rate. No primary benchmark methodology is available. Do not repeat the figure.
- `[OPEN QUESTION 2026-12-13]` Local abliterated models were not tested against the tool-use reliability threshold. The clean-room pattern does not depend on this result.
