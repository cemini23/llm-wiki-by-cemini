---
title: "christian-byrne/python-interpreter-node — unsandboxed exec() ComfyUI node (Pass, Dead End)"
type: source
related:
  - runbooks/runpod-comfyui-setup.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | christian-byrne/python-interpreter-node |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki GitHub Repo Evaluation (batch 2026-12-06) |
| URL | https://github.com/christian-byrne/python-interpreter-node |
| License | NOT FOUND — no LICENSE file at the repository root |
| Stars / commits / issues | 75 stars (12 forks); last commit in 2025, marked inactive in an external catalog; 5 open issues |
| Tier | Pass |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-06 |

## Narrative

python-interpreter-node is a ComfyUI custom node. It is Python 3.10+ with Pillow and an Ace editor JavaScript front end. The node runs arbitrary Python `exec()` scripts inside a ComfyUI workflow graph. It exposes 14 wildcard I/O sockets (image1/2, mask1/2, text1/2, number1/2, any1–4), and each socket needs a `.to()` reassignment wrapper.

The evaluation grades the item Pass, even though the repository sits next to the ComfyUI stack that this wiki covers. The reason is specific. Three findings block it:

1. **Safety.** ComfyUI Manager flags the node `[UNSAFE]`. The `exec()` call runs with full user permissions and no sandbox.
2. **Licence.** There is no LICENSE file. A missing licence blocks Integrate and Pilot.
3. **Compatibility.** Issue reports show broken node display and saving on ComfyUI 0.3.43, and the repository is stale.

No shipped stack needs inline Python inside a graph. Collectibles uses Python 3.12 standard library plus RunPod Qwen2.5-VL. Atlas101 uses Astro with MapLibre and PMTiles. Game-Time uses permissive 2D sprite pipelines.

The ComfyUI lane itself is real. See `@runbooks/runpod-comfyui-setup.md` for how the workshop installs custom nodes. Use vetted nodes there, and do not use this one.

## Dead Ends

Do not install this node, and do not copy the `exec()` pattern into a custom node. If a graph needs Python logic, write a small typed node with a declared licence and no arbitrary code path. Do not treat the node as a sandbox boundary; it has none.
