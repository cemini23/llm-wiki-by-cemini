---
title: "RealHDR — AIGC-synthesized realistic degradations for historical document restoration (arXiv 2612.17201)"
type: source
related:
  - concepts/aigc-degradation-synthesis-and-authenticity.md
updated: 2026-12-12
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.17201-realhdr-aigc-synthesized-realistic-degradations.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | RealHDR: AIGC-Synthesized Realistic Degradations and Radical-Aware DiTs for Color Historical Document Restoration |
| Authors | Huiguo He, Ruixiang Ji, Jiantao Zhang, Cheng Da, Changqian Yu, Lianwen Jin |
| Affiliation | South China University of Technology; Kolors Team, KlingAI Research |
| Type | Preprint, arXiv 2612.17201v1 [cs.CV] |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.17201-realhdr-aigc-synthesized-realistic-degradations.pdf` |
| URL | https://arxiv.org/abs/2612.17201 |
| Code | https://github.com/hehuiguo/RealHDR |
| Published | 2026-12-10 |
| Read status | read (pages 1-6) |

## Narrative

### What the paper is

RealHDR restores damaged Chinese historical documents. The task is to recover the correct glyphs while it leaves intact regions unchanged. Two problems block progress. First, no paired clean/degraded images exist, because damage cannot be reversed. Second, existing models ignore the radical-level structure of Chinese characters.

### Where this page belongs

The method serves **image generation**, not OSINT. Its core contribution is a way to build a paired image dataset with a commercial AIGC editor, plus a Diffusion Transformer trained on it. The detail belongs in `@image-gen-wiki`. This page records only the OSINT-relevant facts and does not copy the method.

### The AIGC degradation step

The authors call the pipeline **AIGC-RDS** (AIGC-based Realistic Degradation Synthesis). It runs four stages:

1. Collect color pages and crop text-rich regions with an OCR-guided method.
2. Curate clean crops with a CLIP ViT-B/32 plus SVM screen, then a manual review.
3. Apply an image editing model to each clean crop to add degradations.
4. Filter bad edits and correct residual color drift.

The editing model is **Nano Banana Pro** [Source: arxiv 2612.17201 p.3]. The pipeline samples four to six degradations from a pool of fourteen types: water damage, paper loss, edge loss, oxidation, ink fading, cracks, creases, fragmentation and abrasion, among others. It forces the output resolution to match the input, so intact regions stay aligned.

### Why the filters matter for authenticity

The authors state that AIGC edits are not reliable pairs on their own. They report three failure modes:

- The edit can move, scale or rewrite non-target characters.
- The edit can shift global color.
- The edit can look realistic yet fail to align with its clean source at pixel level.

They catch the first with OCR plus RANSAC geometric verification. They catch the second with a tile-level LAB ΔE check. They correct the third with **damage-preserving color correction** (DPCC), which estimates a global Lab shift from pixels outside the damage mask and applies it to the edited image. Then they composite the corrected edit back through a feathered mask, so pixels outside the mask exactly match the clean crop.

That is the OSINT-relevant point. A commercial editor can produce a degradation that looks real, and the producer still needs a separate check to confirm that the text content and the pixel alignment are unchanged. The paper measures this failure mode; it does not only assert it.

### Dataset and benchmark

| Item | Value |
|---|---|
| Clean crops verified | 2,655 |
| Candidate pairs after editing | 13,275 |
| Rejected by quality filters | 1,229 |
| Valid pairs | 12,046 |
| Training pairs | 11,046 |
| Synthetic test set | 1,000 |
| Real-world benchmark (RealHDR-Bench) | 340 genuinely damaged crops (219 in-domain, 121 out-of-domain) |

Sources for the clean crops are Yongle Dadian, Dunhuang manuscripts, M5HisDoc and MTHv2. Each collection supplies 15.6% to 30.0% of the pairs. [Source: arxiv 2612.17201 p.3-4]

### Realism result

Synthetic degradation realism on the same clean crops:

| Synthesis | FID (lower is better) | KID (lower is better, x100) |
|---|---|---|
| Rule-based (DiffHDR) | 198.28 | 11.12 |
| AIGC-RDS (this paper) | 103.64 | 2.46 |

The abstract states a **47.7% FID reduction** over rule-based synthesis. [Source: arxiv 2612.17201 p.1, p.4 Table 1]

### Restoration result

Overall score on the 340-crop real benchmark:

| Method | FID | KID (x100) | Character accuracy |
|---|---|---|---|
| DiffHDR (AAAI 2025) | 34.77 | 1.11 | 0.6408 |
| AutoHDR (ACL 2025) | 33.06 | 0.92 | 0.6331 |
| UniHIR (ACL 2026) | 47.53 | 1.77 | 0.5355 |
| RealHDR | 28.02 | 0.80 | 0.8761 |

The paper states a 15.2% FID reduction and a 23.53 percentage-point accuracy gain over the best competitor. [Source: arxiv 2612.17201 p.5 Table 2]

The restoration model is a **Radical-Aware Diffusion Transformer** (RA-DiT) built on FLUX.1-dev, with rank-16 LoRA adapters at 1024x1024 for 40K steps. A blinded human study with nine raters reports 84.2% to 93.0% wins on glyph correctness against the three baselines. [Source: arxiv 2612.17201 p.6 Table 4]

### Limits

- The evaluation uses glyph identity and location as given inputs. The paper does not test a setting where the model must also locate the damaged character.
- The real-world benchmark has no pixel-aligned clean ground truth. Distributional metrics use 1,467 style-matched clean crops from other regions as a reference set.
- All numbers are the authors' own. No independent replication exists on 2026-12-12. `[TENTATIVE]`

## Snippets

> "However, imperfect instruction following and VAE compression can alter intact content and shift its color, so an edit can look realistic yet fail to align with its clean source at the pixel level." [Source: arxiv 2612.17201 p.2]

> "AIGC-RDS reduces FID by 47.7% over rule-based synthesis." [Source: arxiv 2612.17201 p.1]

> "A text-preservation check runs the same OCR model … with RANSAC geometric verification to detect displacement, scaling, or rewriting of non-target characters, and a global color-shift check uses tile-level LAB ΔE to reject severe color drift." [Source: arxiv 2612.17201 p.3]
