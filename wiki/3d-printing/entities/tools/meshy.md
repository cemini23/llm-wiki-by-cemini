---
title: Meshy
type: entity
tags: [AI, generative-3D, SaaS, conditional-go-tier, text-to-3D, image-to-3D]
keywords: [Meshy, meshy.ai, 3MF, MakerWorld, Bambu Studio, image-to-3D]
related:
  - concepts/ai-design-tools.md
  - entities/tools/hi3d.md
  - entities/tools/tripo-ai.md
  - sources/2026-bambu-toolchain-audit.md
  - sources/2026-hi3d-maker-toolkit-phase0.md
  - sources/arxiv-taskpart-downstream-part-decomposition-2612.11164.md
maturity: draft
created: 2026-06-25
updated: 2026-12-10
---

## Relations

@concepts/ai-design-tools.md @sources/2026-bambu-toolchain-audit.md @entities/tools/hi3d.md @entities/tools/tripo-ai.md

## Raw Concept

Text/image-to-3D SaaS cited in @sources/2026-bambu-toolchain-audit.md audit pipeline. Phase-0 re-confirmed 2026-06-25 from digest recurrence + industry press: **CONDITIONAL-GO** (decorative pipeline only). No standalone GitHub audit — proprietary cloud.

## Narrative

### What it is

Meshy (`meshy.ai`) — text-to-3D and image-to-3D with Bambu Studio / MakerWorld integration path (audit + 2026 press). Free tier + subscription.

### Phase-0 checklist [TENTATIVE 2026-06-25 — audit + marketing pages; no repo audit]

| Check | Result |
|-------|--------|
| License | Proprietary SaaS |
| Domain fit | AI design tool — decorative assets |
| Failure mode | Cloud-only; mesh quality variable; community "slop" risk |
| Verdict | **CONDITIONAL-GO** — same decorative-only + manifold-check rules as @concepts/ai-design-tools.md |

### Differentiator vs Hi3D / Tripo

Meshy's **MakerWorld / Bambu** integration is the ecosystem hook Hi3D lacks (per @sources/2026-hi3d-maker-toolkit-phase0.md competitive note). Hi3D leads on **auto segmentation**; Tripo on speed + rigging/texturing depth.

### Research arm — TaskPart (2026-12-10)

Meshy AI published @sources/arxiv-taskpart-downstream-part-decomposition-2612.11164.md with CUHK-Shenzhen on 2026-12-07. The paper makes the downstream task choose the part split, instead of a fixed granularity parameter or a text name. Its print flow cuts support volume by 45% on 20 test objects and puts 68% of its cut line in concave creases.

Two readings. First, it is the research direction of the Hi3D "Print by Parts" feature, so the same product gap is now documented from the vendor side. Second, it is a paper, not a shipped feature: no code repository is stated in the text, and the export path is per-piece STL plus a coloured 3MF. Treat the method as a reference and the product claim as unchanged. [NEEDS VERIFICATION 2026-12-10 — whether TaskPart code is released]

## Snippets

> "Meshy integrated with Bambu Lab's MakerWorld platform, enabling users to convert photos directly into print-ready models without any design software."
[Source: https://3dprintingindustry.com/news/hi3d-enhances-its-maker-toolkit-targeting-the-gap-between-ai-and-printing-252390/ (retrieved 2026-06-25)]
