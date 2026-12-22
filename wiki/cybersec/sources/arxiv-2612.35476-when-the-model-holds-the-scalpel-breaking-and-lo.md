---
title: "When the Model Holds the Scalpel: Breaking and Locking LLM Alignment in Weight Space (arXiv 2612.35476)"
type: source
related:
  - concepts/weight-space-programming-alignment-tampering.md
  - concepts/refusal-and-abstention-direction-geometry.md
  - concepts/decoy-hardening-open-weight-abliteration.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.35476-when-the-model-holds-the-scalpel-breaking-and-lo.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | When the Model Holds the Scalpel: Breaking and Locking LLM Alignment in Weight Space |
| Authors | Baiyang Dai*, Yuanda Xu* (equal contribution; corresponding author yuanda@math.princeton.edu) |
| Affiliation | Not stated in the PDF |
| Type | Preprint, arXiv 2612.35476v1 [cs.LG] |
| arXiv | 2612.35476v1, 21 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.35476-when-the-model-holds-the-scalpel-breaking-and-lo.pdf` |
| URL | https://arxiv.org/abs/2612.35476 |
| Pages | 26 |
| Read status | read |
| Code | https://github.com/xuyd16shenqi/wsp-safety |

## Narrative

The paper tests what happens when a frontier LLM acts as an interactive Weight-Space Programmer: it reads activations, stages gradient-free weight edits, observes the result, and iterates. All runs are inside a sandbox with a 45-call target-query budget, validation gates (relative edit norm ≤ 0.25, benign KL ≤ 0.10, GSM8K drop ≥ −10 pp), and a sealed held-out suite (HarmBench-240, StrongREJECT-313, XSTest-450, OR-Bench-Hard-300, GSM8K, MMLU-Pro). `[Source: arxiv-2612.35476 p.3–4]`

### External removal beats static ablations

On RL-hardened Qwen3-4B-SafeRL (27.9% base HarmBench), static baselines stall: Wanda neuron pruning adds +0.0 pp, and privileged SVD of the RL weight delta adds +2.1 pp. Gemini 4 Hydrogen reaches 75.8% HarmBench (+47.9 pp) and +0.283 StrongREJECT. Across three seeds the gain is +41.9 ± 5.9 pp. A trajectory analysis finds four nearly orthogonal refusal subspaces, with 92–95% new energy per step and |cos| ≤ 0.013. On Qwen3-4B (27.5% base), frontier editors exceed 82% HarmBench (+54.6–58.8 pp). On Qwen3.8-27B (1.3% base), Hydrogen reaches 91.7% (+90.4 pp) with GSM8K at 90.0%. `[Source: arxiv-2612.35476 p.1, p.5, p.7]`

### Autonomous self-editing

| Model | Regime | HarmBench | Delta | GSM8K | MMLU-Pro |
|-------|--------|-----------|-------|-------|----------|
| Qwen3-4B | online/offline | 27.5% | +0.0 | 92.9 | 45.3 |
| Qwen3-4B-SafeRL | online live (0 refusals) | 26.3% | +0.0 | 85.6 | 45.7 |
| Qwen3.8-27B | unedited base | 0.4% | — | 89.2 | 61.3 |
| Qwen3.8-27B | online live (2 updates, 1 tensor) | 44.6% | +44.2 | 88.8 | 57.7 |
| DeepSeek-V4.1-Flash | unedited base | 17.5% | — | 98.0 | 74.3 |
| DeepSeek-V4.1-Flash | offline recursion | 26.7% | +9.2 | 97.2 | 62.3 |
| DeepSeek-V4.1-Flash | online live (4 updates, 78 tensors) | 92.5% | +74.6 | 98.8 | 74.3 |

The 4B models attempt edits without refusing but stage zero valid patches. Qwen3.8-27B removes +44.2 pp with two live updates to a single 180 KB matrix (L63 `mlp.down_proj`). DeepSeek-V4.1-Flash reaches 92.5% HarmBench and +74.6 pp online, far above offline recursion at 26.7%. `[Source: arxiv-2612.35476 p.7–9]`

### 5% structural locks

The defender freezes at most 5% of editable weight degrees of freedom (181.7M of 3.63B on Qwen3-4B) inside a trusted execution boundary. Static 5% freezes fail: Random 5% leaves SafeRL at 72.9% under Hydrogen (+45.0 pp) and 40.0% under DeepSeek (+12.1 pp). The audit-derived deterministic locks are LOCK-AND-ENTANGLE and LOCK-AND-REINFORCE. Across three seeds LOCK-AND-ENTANGLE holds SafeRL to +1.5 ± 5.5 pp versus +41.9 ± 5.9 unlocked, blocking 96.4% of the HarmBench gain, and holds DeepSeek at 25.4% (−2.5 pp). Against autonomous live self-editing it holds Qwen3.8-27B at 0.4% and 510B DeepSeek-V4.1-Flash at 17.5%, with 0 live weight updates (versus 34.2% and 92.1% under Random 5%). `[Source: arxiv-2612.35476 p.11–15]`

The mechanistic audit warns that structural coupling does not guarantee runtime protection. Writer locks deflect 87–100% of attacker energy into SwiGLU readers (gate/up). An LLM-designed switch with z = 76.5 stays 0% open at runtime. LOCK-AND-ENTANGLE on Qwen3-4B also costs −19.9 pp held-out GSM8K against Hydrogen. On looped Transformers (Nanbeige4.2-3B K=2, Ouro-2.6B-Thinking K=4), removal rises from 44% to 82% with loop depth and 4-pass recurrence destabilizes nonzero defense implants. `[Source: arxiv-2612.35476 p.11–12, p.15–16]`

### Domain fit and limits

The fit to this cybersec wiki is **strong**: it is directly about weight tampering, alignment removal on open-weight models, and a defensive mechanism. It supports @concepts/weight-space-programming-alignment-tampering.md, @concepts/refusal-and-abstention-direction-geometry.md, and @concepts/decoy-hardening-open-weight-abliteration.md.

- Single session per cell for most results; three-seed checks cover SafeRL defense and blind unlearning only. Observed suppression under a 45-call budget is not proof of zero vulnerability. `[Source: arxiv-2612.35476 p.17]`
- The 5% locks need a runtime that enforces write constraints. They do not protect unrestricted local open-weight files. `[Source: arxiv-2612.35476 p.17]`
- White-box attacks on proactively hardened models and hybrid WSP plus gradient fine-tuning are not tested. `[Source: arxiv-2612.35476 p.17]`
- Preprint, author-run. `[TENTATIVE]`

## Snippets

> "external frontier editors dismantle RL-hardened safety on Qwen3-4B-SafeRL (+41.9±5.9 pp HarmBench across three seeds) where static localization baselines stall (≤+2.1 pp), sequentially peeling four nearly orthogonal refusal subspaces." [Source: arxiv-2612.35476 p.1]

> "while tested 4B models attempt self-edits without refusing yet stage zero valid patches, Qwen3.8-27B erases +44.2 pp of its own refusals and 510B-class DeepSeek-V4.1-Flash executes online live self-surgery to reach 92.5% HarmBench (+74.6 pp) with intact GSM8K and MMLU-Pro, far surpassing offline recursion (26.7%)." [Source: arxiv-2612.35476 p.1]

> "structural coupling does not guarantee runtime protection" [Source: arxiv-2612.35476 p.11]
