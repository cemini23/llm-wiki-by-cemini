---
title: "NullSlot: Open-World Modular LLMs with Hot-Swappable Parametric Extensions (arXiv 2612.34879)"
type: source
related:
  - concepts/prefix-frozen-adapter-routing-and-abstention.md
  - concepts/conditional-safety-adapter-routing.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.34879-nullslot-open-world-modular-llms-with-hot-swappa.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | NullSlot: Open-World Modular LLMs with Hot-Swappable Parametric Extensions |
| Authors | Erenkai Zhu, Yang Li, Xiaoxing Wang, Zehao Lin, Yuexian Li, Kai Chen, Junchi Yan |
| Affiliation | Shanghai Jiao Tong University; MemTensor (Shanghai) Technology Co., Ltd. |
| Type | Preprint, arXiv 2612.34879v1 [cs.LG] |
| arXiv | 2612.34879v1, 21 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.34879-nullslot-open-world-modular-llms-with-hot-swappa.pdf` |
| URL | https://arxiv.org/abs/2612.34879 |
| Pages | 49 |
| Read status | read |

## Narrative

NullSlot is a modular architecture for a frozen LLM. It keeps the first quarter of the layers free of adapters, routes from one pooled early-layer vector, and keeps each compiled skill in a default-off posterior adapter ("cartridge"). A two-stage gate, Pure-1C, nominates the top two skills with whitened prototypes, then checks whether the top match leads the runner-up with a Fisher-LDA projection score. If the check fails, the gate abstains and the base model runs unmodified. `[Source: arxiv-2612.34879 p.1, p.4–10]`

### Setup and results

| Item | Value |
|------|-------|
| Backbones | Qwen3.5-27B (hybrid dense) and Qwen3-30B-A3B-Instruct-2507 (48-layer, 128-expert sparse MoE) |
| Core skills | 52 real GitHub `SKILL.md` manuals; 312 questions; 1,022 regex checkpoints |
| Public prompts | 905 (IFEval, HumanEval, GSM8K), 0/905 activations |
| Unmounted sibling queries rejected | 61/65 (93.8%) on both backbones; 4.25× fewer false triggers than calibrated 4B RAG-LoRA (17/65 → 4/65) |
| Checkpoint recall vs frozen base | 24.66% → 48.92% (Dense); 21.82% → 46.97% (MoE) at α = 0.05 |
| Best static merge (TSV-M) | 36.79% Dense; 29.16% MoE (NullSlot +12–18 pp) |
| K = 1,000 exact routing (Core-52) | 71.5% Dense; 72.8% MoE vs 47.4% for 4B RAG-EV (+24.0–25.3 pp) |
| K = 1,000 paired mount–unmount success | 60.9–70.8% vs 28.2–29.5% for 4B FullDoc EV |
| Time-to-first-token | up to 5.5× faster than prompt retrieval; in-hook routing mean 0.25–0.44 ms |
| Lifecycle | 300 real cartridges across 6 stages; in-place 3-slot policy swap 0/708 drift; reinstall restores 808/808 decisions |

At the default operating point the gate doubles verified checkpoint recall over the unmodified base and has zero general-task activations. At 1,000 skills it beats the 4B retriever by more than 20 pp in exact routing and abstains cleanly after removal. In the 300-cartridge lifecycle, instant index masking takes 0.02 ms; closed-form refit takes 24.5 s (Dense) and 4.3 s (MoE). A merged LoRA locks onto one policy version per domain, while hot-swapped cartridges switch version cleanly. `[Source: arxiv-2612.34879 p.1, p.12–18]`

### Domain fit and limits

The fit to this cybersec wiki is **weak to moderate**. The paper is a model-architecture and serving-efficiency result, not a security result. It is adjacent to two security topics: separation of nomination from verification avoids activating a similar surviving skill after a target is retired; and reversible removal without editing base weights is a way to revoke a compiled capability. It informs @concepts/prefix-frozen-adapter-routing-and-abstention.md and is a structural parallel to @concepts/conditional-safety-adapter-routing.md.

- Activates at most one cartridge per request. In a 22-task Docker-verified multi-step agent diagnostic, single-turn Q&A distillation did not transfer: frozen base 4/22, Oracle Skill Prompting 6/22, single-turn Oracle Cartridge 2/22. `[Source: arxiv-2612.34879 p.25]`
- Empirical unseen near-OOD false-positive rate can exceed nominal α = 0.05 under domain shift (about 10–12% on BANKING77 Near-17). K = 150 MoE had 2/1,983 and 1/905 leaks before returning to 0/0/0 at K = 300. `[Source: arxiv-2612.34879 p.25]`
- Instant masking hides a skill but does not erase its traces from pooled statistics; strict deletion needs a closed-form refit. `[Source: arxiv-2612.34879 p.25]`

## Snippets

> "It doubles verified skill-check pass rate over the base model with zero general-task activations, rejects 93.8% of uninstalled related-skill queries (4.25× fewer wrong triggers than a calibrated 4B retriever), and cuts time-to-first-token up to 5.5× vs. prompt retrieval." [Source: arxiv-2612.34879 p.1]

> "At 1,000 skills, it beats that retriever by over 20 pp in exact routing while abstaining cleanly after removal, transfers to external benchmarks, and enables in-place policy swaps and exact restoration across 300 real cartridges." [Source: arxiv-2612.34879 p.1]

> "NullSlot activates at most one cartridge per request (g_M(x) ∈ {∅} ∪ M) and compiles manuals via single-turn Q&A self-distillation." [Source: arxiv-2612.34879 p.25]
