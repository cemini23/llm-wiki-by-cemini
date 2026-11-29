---
title: "Latent-in-the-Middle — security of cross-model latent handoff (arXiv:2611.34278)"
type: source
related:
  - concepts/cross-model-latent-handoff-security.md
  - entities/tools/chasm.md
  - concepts/prompt-injection-detector-calibration.md
  - concepts/indirect-prompt-injection-boundary.md
  - concepts/defender-centric-jailbreak-utility.md
updated: 2026-11-29
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Latent-in-the-Middle: On the Security of Cross-Model Latent Communication in Multi-Agent Systems |
| Authors | Manit Baser, Vyoman Jain, Rachel Yeo Hui Min, Xianglin Yang, Meenatchi Sundaram Muthu Selva Annamalai, Dinil Mon Divakaran (NUS, SUTD, U. Toronto, A*STAR IAIC) |
| Type | arXiv preprint, cs.CR |
| arXiv ID | 2611.34278v1 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2611.34278-latent-in-the-middle-on-the-security-of-cross-mo.pdf` |
| Retrieved | 2026-11-26 |
| Pages | 18 |
| Read status | read — full text, key results 2026-11-29 |

## Narrative

Cross-model KV-cache transfer lets one model read the internal state of another. A learned mapper rewrites a source model's KV cache into the target model's space. The target then answers from a cache it never encoded. The paper asks whether that breaks safety alignment.

The handoff has three parts. The source model prefills the context. The mapper translates the cache. The target model decodes from it. Each part is an attack surface, so the authors build CHASM to organize attacks by entry point.

**Jailbreaks, zero-shot (J1 to J3).** A published template, a model switch, or an attacker-controlled source raises HarmBench attack success rate by up to +69.2 percentage points. The attacker does not touch the target model or the deployed mapper. An untrusted source succeeds in all 24 settings. Transfer alone raises success by up to 24.6 pp within a model family.

**Mapper-aware white-box attack (J4).** Suffixes optimized through the mapper cross 90% ASR on every target through the SwaT (Chat) renderers. Ordinary GCG on the standalone target reaches at most 65.0%, and 37.5% in the headline comparison. The mapper hands the attacker a stronger gradient path.

**Indirect prompt injection.** The injection ASR of Meta-SecAlign-8B on AlpacaFarm rises from 0.4% natively to about 30% through the four FineWeb-calibrated mappers. It reaches 44.2% through SwaT (Chat) when a 3B subagent encodes the content. The main agent never computes its own representation of the fetched page. The pipeline is only as robust as the agent that reads the content.

**Defense.** HANDOFFGUARD is a low-rank correction of the mapped cache. It brings attacker-controlled sources within 4.5 points of native HarmBench ASR across all families, at negligible utility loss. A costly adaptive attack that fine-tunes the source model still succeeds.

**Extra findings.** A mapped cache leaks the prompt. A mapper can be backdoored. Repeated handoffs erode the target model's capability.

**Scope and limits.** Three model families (Qwen3, Llama 3, Ministral 3) and four mapper types, calibrated on two corpora, for 24 settings. The defense is evaluated, not deployed. The hosted mapped-prefill service is cited but not tested.

**Defensive relevance.** Latent handoffs are a design choice for cost. The paper shows that they move the trust boundary. A hardened model cannot protect content it never encoded. Teams that route work across models must treat the source model and the mapper as part of the safety perimeter.

## Snippets

> "a target model that follows only 0.4% of benchmark prompt injections natively, follows up to 44.2% when transferred through a mapper from a source model."
[Source: arXiv:2611.34278v1 abstract]

> "The pipeline is only as robust as the agent that reads the content."
[Source: arXiv:2611.34278v1 §1]
