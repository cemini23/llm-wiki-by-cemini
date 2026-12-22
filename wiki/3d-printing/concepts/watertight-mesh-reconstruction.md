---
title: Watertight Mesh Reconstruction from Multi-View Images
type: concept
related:
  - sources/arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.md
  - concepts/ai-design-tools.md
maturity: draft
updated: 2026-12-22
---

## Raw Concept

Question this page answers: how do you turn multi-view images into a mesh that a slicer accepts with no repair?

Opened on the 2026-12-22 ingest of @sources/arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.md. This is a computer-graphics result with a direct printing consequence.

## Narrative

A watertight mesh is a closed boundary-free 2-manifold surface with no self-intersections. The strict test is BE = NE = NV = SI = ΔCC = 0: boundary edges, non-manifold edges, non-manifold vertices, self-intersections, and wrong connected components [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.2]. For 3D printing, boundary edges cause slicing failures, non-manifold edges block finite-element meshing, and self-intersections break collision checks [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.1].

### The VoxWeave pattern

@sources/arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.md separates topology from geometry. A rule-based conversion module builds a watertight Bézier surface from occupied voxels before any data-driven refinement. Stage-2 rendering optimization then moves control points but cannot change patch connectivity [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.3].

The paper calls the opposite failure "rendering cheating": the renders look correct while the mesh has holes, floating artifacts, or self-intersections. It reports a 100% watertight rate on seven test objects, against 85.71% for the best baseline, and 0.8269 × 10⁻³ Chamfer distance against 0.9083 for ExMesh* [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.9]. These numbers come from a synthetic set on one RTX 3080. Treat them as a one-source result [TENTATIVE].

### Why it belongs here

Most consumer scan and AI-mesh pipelines end in a repair step. A representation that enforces topology by construction removes that step. The paper prints one example without repair, but it reports no printer or settings [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.18]. The neighbour page @concepts/ai-design-tools.md covers prompt-to-mesh generators, which optimize plausibility rather than manifoldness.

### Limits

One patch per occupied voxel makes thin features dependent on voxel size. The method needs manual tuning of voxel size, Marching Cubes resolution, and loss weights. It does not handle open surfaces or unbounded scenes, and it uses an unlit texture model [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.13].

## Snippets

> "Watertightness is not merely a quality preference but a functional requirement in downstream applications such as 3D printing, physical simulation, and industrial design." [Source: arxiv-2612.20533-voxweave-watertight-mesh-reconstruction-via-diff.pdf p.1]
