---
title: "VoxWeave: Watertight Mesh Reconstruction via Differentiable Parametric Surfaces (arXiv 2612.20533)"
type: source
related:
  - concepts/watertight-mesh-reconstruction.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | VoxWeave: Watertight Mesh Reconstruction via Differentiable Parametric Surfaces |
| Authors | Dongdong Bai, Tiantian Liu (Independent Researcher), Junyu Liu, Jupeng Luo, Chang Liu, Tianyu Huang |
| Affiliation | Beijing Institute of Technology, China; Tiantian Liu is independent |
| Type | Preprint, arXiv 2612.20533v1 [cs.CV], 13 Dec 2026 |
| arXiv | 2612.20533 (2026-12-13) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf` |
| URL | https://arxiv.org/abs/2612.20533 |
| Pages | 20 |
| Read status | read |

## Narrative

VoxWeave reconstructs watertight meshes from multi-view images. It targets the topological defects that block 3D printing and simulation: boundary edges, non-manifold edges and vertices, self-intersections, and wrong connected components [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.1].

### Method

The paper treats watertightness as a discrete topological property. Gradient-based optimization cannot guarantee it, so VoxWeave separates topology building from geometric refinement. It uses a hybrid representation: occupied voxels on a regular grid, plus one bicubic Bézier patch per occupied voxel [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.1].

- **Stage 1.** Train a lightweight NeRF model and extract occupied voxels as a coarse topological scaffold (3k iterations).
- **Conversion.** A rule-based module patches occupied voxels into a globally watertight Bézier surface by pairing boundary-curve control-point groups. The patch count equals the voxel count [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.1].
- **Stage 2.** Jointly optimize Bézier control points and a 2048×2048 texture image with differentiable rendering (12k iterations). Four normal- and area-based regularizers suppress self-intersections and sliver triangles [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.10].

### Results

The strict criterion is BE = NE = NV = SI = ΔCC = 0. On the authors' synthetic set of seven objects (single RTX 3080, 10 GB), VoxWeave is the only method with 100% watertight rate. The next best is ExMesh* at 85.71%; GGGS is 57.14% [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.9].

| Metric (average) | VoxWeave | Best baseline | Note |
|---|---|---|---|
| Watertight rate | 100% | 85.71% (ExMesh*) | all seven objects have zero BE, NE, NV, SI, ΔCC |
| CD (×10⁻³) | 0.8269 | 0.9083 (ExMesh*) | lowest |
| F-score | 0.5564 | 0.5572 (MILo) | MILo is higher |
| PSNR / SSIM / LPIPS | 40.30 / 0.9911 / 0.0098 | 39.78 / 0.9911 / 0.0119 | highest PSNR, best LPIPS |
| Training time | 4.42 min | 12.26 min (2DGS) | FastGS is 2.23 min for NVS only |

[Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.9]

On the Myles depth-supervised set, FlexiCubes reports self-intersections of 0.2816%, 0.4007%, and 0.0071%, while VoxWeave reports 0 on all three objects. VoxWeave also has lower CD and higher F-score on all three [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.11]. It uses 33,540 to 148,086 learnable parameters against 6.6M to 25.1M for FlexiCubes, with 3.01–3.02 GB memory and 2.95–6.06 min training time against 9.60–11.46 GB and 51.95–67.42 min [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.11].

### Fit and limits

This is a computer-graphics and vision paper. The 3D-printing value is the output: Appendix C.2 reports one printed copy that needs no mesh repair. The paper gives no printer, material, layer height, or slicer settings, and its 100% watertight rate is on seven synthetic objects [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.18]. Treat it as a scan-to-print pipeline candidate, not a process paper. [TENTATIVE — one source; synthetic evaluation; no print parameters]

Limits stated by the authors: one patch per voxel needs small voxels for thin or sharp features; results depend on Marching Cubes resolution, voxel size, and loss weights; the unlit texture model cannot handle complex materials or lighting; open surfaces and unbounded scenes are out of scope [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.13].

## Snippets

> "We call this rendering-geometry mismatch rendering cheating: the multi-view renderings look plausible while the mesh is defective (Figures 2 and 11)." [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.3]

> "As summarized in Table 3, our method is the only method that satisfies the strict watertightness condition (BE = NE = NV = SI = ΔCC = 0) for all seven test objects." [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.10]

> "Because our reconstructions are watertight, they can be printed directly without mesh repair." [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.18]
