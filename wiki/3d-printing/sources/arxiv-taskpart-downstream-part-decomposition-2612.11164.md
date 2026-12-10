---
title: "TaskPart — the downstream task decides how a 3D asset is split (2612.11164)"
type: source
related:
  - concepts/ai-design-tools.md
  - entities/tools/meshy.md
updated: 2026-12-10
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | TaskPart: Downstream-Oriented Part Decomposition of 3D Assets |
| Authors | Jiahao Chang, Chongjie Ye, Chuanyu Pan, Bowen Zhao, Hieu T. Nguyen, Yuanming Hu (Meshy AI), Xiaoguang Han (CUHK-Shenzhen) |
| Type | arXiv preprint, cs.CV |
| arXiv | 2612.11164v1 (7 Dec 2026) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.11164-taskpart-downstream-oriented-part-decomposition.pdf` |
| Retrieved | 2026-12-10 |
| Pages | 26 |
| Project page | https://jiahao620.github.io/TaskPart/ |

## Narrative

Generated assets arrive as one fused surface. The task that uses the asset needs parts, and each task needs a different split. An articulated object needs its moving components. A rigged character needs the body apart from what it carries. A printed figure needs pieces that print separately and join along inconspicuous seams. TaskPart makes the downstream task choose the parts.

**How it works.** A task is written as split rules: which parts to separate and where each part ends. A language model plans named parts under those rules. An image model segments the parts in six rendered views under the same rules. TexFuse, a flow model, treats the part labels as a texture in a structured 3D latent space and lifts the six views to one consistent surface segmentation. PartFill, a coarse-to-fine cascade of part-aware flow models, generates the full geometry of each part from the labelled surface. Changing the split rules re-splits the same asset for a different task. [Source: arxiv-2612.11164 §3]

**Decomposition quality.** On 135 PartObjaverse-Tiny objects the system leads every baseline.

| Method | Name accuracy | Per-name mIoU | F@2% | F@5% | Precision | Recall |
|---|---|---|---|---|---|---|
| PartLLM | .643 | .511 | – | – | – | – |
| OmniPart | – | .600 | .592 | .654 | .704 | .592 |
| Hunyuan3D-Part | – | .522 | .651 | .724 | .761 | .667 |
| CubePart | .734 | .544 | .677 | .730 | .714 | .706 |
| **TaskPart** | **.840** | **.698** | **.785** | **.835** | **.797** | **.821** |

Name accuracy is 10.6 points above CubePart and 19.7 above PartLLM. On 35 in-the-wild assets, two blinded LLM judges prefer TaskPart parts in 26 of 35 comparisons against CubePart, 35 of 35 against OmniPart, and 24 of 35 against Hunyuan3D-Part. [Source: arxiv-2612.11164 Tables 1–2]

**The print flow is the part that matters here.** A print split should hide its seams and let the pieces print with little support. The flow picks, for each piece, a stable bed pose that needs the least support while keeping support marks off surfaces seen from the front. It exports one STL per piece and a coloured 3MF of the assembled model. On 20 objects, measured against a greedy plane-cut baseline with the same number of pieces:

| Measure | TaskPart | Plane cuts |
|---|---|---|
| Cut line inside concave creases (seam least visible) | 68% | 14% |
| Cut faces as share of object surface | 15% | 52% |
| Support volume, 45° overhang, 150 mm print | 38.6 cm³ | 70.5 cm³ (whole object) |

Printing the pieces instead of the whole object cuts support volume by 45%. [Source: arxiv-2612.11164 §4.4.2, Figure 9]

**Honest reading.** This is a design-for-manufacture and print-preparation result, not a process result. The support estimate uses the standard 45° overhang rule and a 150 mm print, so the number is an FDM-shaped estimate. But the system never slices, never checks wall thickness against a nozzle, and never models a material. It splits a generative asset; a slicer still decides whether each piece prints. The seam-in-crease criterion is a visual preference, not a strength criterion, and no printed part is measured for joint strength. [TENTATIVE — no physical print validation]

**Why it belongs in this wiki.** Three things transfer to a hobby print pipeline today, without the model. First, put seams in concave creases, not on flat faces. Second, choose the bed pose that minimises support and hides support marks. Third, split before export, not after a failed print. The generative part is optional.

## Snippets

> "a 3D printer needs pieces that print separately and join along inconspicuous seams"
[Source: arxiv-2612.11164 §1]

> "Printing our pieces instead of the whole object reduces the support volume by 45% (38.6 against 70.5 cm3)."
[Source: arxiv-2612.11164 §4.4.2]

> "68% of our cut line lies in concave creases, where a seam is least visible, against 14% for plane cuts, and our cut faces amount to 15% of the object's surface, against 52%."
[Source: arxiv-2612.11164 §4.4.2]

## Dead Ends

- Expecting a printable result from the decomposition alone. The output is parts plus a 3MF grouping; joint clearance and tolerance are not modelled.
- Reading a higher F-score as a better print. F-score measures part geometry against a human annotation, not printability.
