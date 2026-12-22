---
title: "eval 2026-12-22 URL 8 — claude.dev Opus 5.6 guide (Context, HARNESS_WATCH)"
type: source
related:
  - concepts/reasoning-effort-calibration.md
  - concepts/frontier-model-release-cadence.md
updated: 2026-12-22
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | claude.dev/blog/getting-the-most-out-of-opus-5-6/ |
| Source type | URL — blog post (body NOT retrieved). Section "URL 8" inside the batch evaluation document (batch 2026-12-22) |
| URL | https://claude.dev/blog/getting-the-most-out-of-opus-5-6/ |
| Licence | N/A (commercial proprietary model API and blog guidance) |
| Stars / commits / issues | N/A / N/A / N/A |
| Tier | **Context** |
| Harness verdict | **HARNESS_WATCH** |
| Brief action | **WIKI_ONLY_NO_BRIEF** |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Dual-Track Multi-Wiki Asset Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-22 |
| Read status | skimmed |

## Narrative

### What it is

The exact claude.dev post body was NOT retrieved, so any claude.dev-specific prompt templates remain unverified. Eight launch/ecosystem sources (Anthropic product page, AWS Bedrock blog, GitHub Copilot changelog, Devin, CodeRabbit, OrcaRouter, Flavio Copes, MindStudio) document Claude Opus 5.6 and Sonnet 5.6.

Date discrepancy: the Anthropic `/claude/opus` page displays Sep 22, 2026, while Copilot, Devin, OrcaRouter, Flavio, and MindStudio publish Dec 21–22, 2026 rollout notices.

### Key numbers — [TENTATIVE], not re-verified on 2026-12-22

- API pricing: `claude-opus-5-6` = $4/M input, $20/M output, $0.20/M cache read; Sonnet 5.6 = $2/M input, $10/M output. 1M context window, 128K max sync output, Oct 2026 cutoff. MindStudio cites a reported "fast mode" at 2x price for ~2.5x speed.
- Data retention: Opus 5.6 requires 30-day data retention by default for Anthropic's safety classifiers unless eligible for Zero Data Retention (ZDR). It returns HTTP 400 otherwise. Always-on adaptive thinking cannot be disabled.
- Artificial Analysis effort spread (via OrcaRouter): max = 65 index / 26.2 min / 199,000 output tokens vs medium = 59 / 4.6 min / 34,400 tokens (~5.8x output-token spread; xhigh = 62, high = 61, low = 59).
- CodeRabbit PR review harness: at Low effort, Opus 5.6 caught 73.0% of known issues (+8.5 pp vs Opus 5.5 xHigh) and Sonnet 5.6 caught 70.3% (+9.5 pp vs Sonnet 5.5 xHigh). The Low-to-xHigh difference is 1.3 pp per model. Recall across all tested levels is 73.0%–75.5% on Opus 5.6 and 70.3%–71.6% on Sonnet 5.6. Both flag more issues per PR, lowering precision.
- Five breaking API changes vs Opus 5.5 (OrcaRouter): thinking-block prefix immutability (editing earlier turns, dropping empty thinking blocks, or changing MCP tool lists mid-conversation triggers HTTP 400); new stop reason `schema_enforcement_failed`; nonstandard JSON Schema keywords like `nullable` return HTTP 400; `computer_20251124` returns 400 on Bedrock (move to `computer_toolset_20260801`); MCP server names with colons such as `localhost:8080` return HTTP 400. The `output-300k-2026-03-24` beta header no longer raises batch output.
- Vendor/partner benchmarks: Anthropic FrontierCode 2.0 medium chart 56% vs 31% (Opus 5.5); BenchCAD 2.1 65.3% to 91.4% (MindStudio separately cites Frontier Code 47.3 to 57.6). Devin reports Opus 5.6 best score at $3.12/task vs Opus 5.5 $12.82/task, and Sonnet 5.6 at 52.1% for $0.50/task.
- Hands-on caveats (MindStudio): excessive permission-seeking, scope creep, 10–15 min medium turns, runaway max mode without hard deadlines, and hallucination/self-correction loops. Sonnet 5.6 outperformed Opus 5.6 on a code-drawn SVG face test. AWS and Anthropic highlight native code-driven explainer video and 3D/CAD prototyping.

### Verdict reasoning

The exact claude.dev post text remains unretrieved, but 8 authoritative launch sources document specs, pricing, and breaking API changes. It stays capped at `HARNESS_WATCH` (preserving both HARNESS_EXTRACT slots) because the GA rollout is roughly 24–48 hours old, claude.dev-specific tips are unverified, OrcaRouter catalog lag is documented, mandatory 30-day retention requires ZDR confirmation before touching sensitive repos, and hands-on reports note permission-seeking and runaway max-mode quirks that need an internal bake-off first.

- **Harness fit:** routing.
- **Bloat delta:** zero-footprint (routing policy and API-compatibility checklist update only — no new plugin/daemon).
- **Privacy constraint:** do NOT route real Atto PII, Collectibles private images, or family-tree archives to Opus 5.6 without confirmed ZDR eligibility.
- **Bake-off gate:** (1) fetch the exact claude.dev post directly; (2) verify `claude-opus-5-6` availability, pricing, and ZDR policy on our OpenRouter/Anthropic account (OrcaRouter noted it was not yet in its 229-model catalogue as of Dec 22); (3) run 1 bounded single-module refactor bake-off comparing Opus 5.6 Low/Medium vs Sonnet 5.6 Low vs Opus 5.5 on token cost, wall-clock time, and scope creep.
- **Convenience check:** `curl -I -L https://claude.dev/blog/getting-the-most-out-of-opus-5-6/`

### Open questions

- `[NEEDS VERIFICATION 2026-12-22]` Direct fetch of `claude.dev/blog/getting-the-most-out-of-opus-5-6/`; OpenRouter listing and pricing parity; Anthropic ZDR eligibility on the current account; date discrepancy (Sep 22 on `/claude/opus` vs Dec 21 launch posts).

## Snippets

Verbatim quotes from URL 8 of the batch document:

> "Exact claude.dev post body was NOT retrieved, so any claude.dev-specific prompt templates remain unverified."

> "Critical data-retention rule: Opus 5.6 requires 30-day data retention by default for Anthropic's safety classifiers unless eligible for Zero Data Retention (ZDR), returning HTTP 400 otherwise26."

> "at Low effort, Opus 5.6 caught 73.0% of known issues (+8.5 pp vs. Opus 5.5 xHigh) and Sonnet 5.6 caught 70.3% (+9.5 pp vs. Sonnet 5.5 xHigh)"

> "It stays capped at HARNESS_WATCH (preserving both HARNESS_EXTRACT slots) because GA rollout is roughly 24–48 hours old, claude.dev-specific tips are unverified, OrcaRouter catalog lag is documented27, mandatory 30-day retention requires ZDR confirmation before touching sensitive repos"
