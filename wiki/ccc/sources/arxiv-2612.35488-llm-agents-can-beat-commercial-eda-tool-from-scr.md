---
title: "LLM Agents Can Beat Commercial EDA Tool from Scratch (arXiv 2612.35488)"
type: source
related:
  - concepts/llm-agent-eda-tool-development.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.35488-llm-agents-can-beat-commercial-eda-tool-from-scr.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | LLM Agents Can Beat Commercial EDA Tool from Scratch |
| Authors | Ming Chen, Chengrui Gao, Rong-Xi Tan, Peng Xie, Ruo-Tong Chen, Xi Lin, Haoyuan Xu, Haopu Shang, Siyuan Xu, Mingxuan Yuan, Ke Xue, Chao Qian |
| Affiliation | State Key Laboratory of Novel Software Technology, Nanjing University; School of Artificial Intelligence, Nanjing University; Huawei Noah's Ark Lab |
| Type | Preprint, arXiv:2612.35488v1 [cs.LG] |
| arXiv | 2612.35488, 21 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.35488-llm-agents-can-beat-commercial-eda-tool-from-scr.pdf` |
| URL | https://arxiv.org/abs/2612.35488 |
| Pages | 34 |
| Read status | read |

## Narrative

### What the paper is

This paper tests whether an LLM agent can build a full-chip physical design tool from scratch and beat both OpenROAD and a leading commercial EDA flow [Source: arxiv-2612.35488-llm-agents-can-beat-commercial-eda-tool-from-scr.pdf p.1]. The agent (GPT-6.3-Astra) gets only the input design and standard programming tools, with no existing placement or routing engine, reference implementation, or human-written skills [p.1].

### Method

- The agent writes and refines C++ for placement, clock tree synthesis, and routing, guided only by PPA metrics and verification reports [p.1, p.7].
- An independent evaluator runs commercial EDA checks: DRC, electrical DRV, formal equivalence (CEC), and static timing analysis [p.1-2].
- Evaluation covers seven RISC-V designs from OpenROAD-flow-scripts at 45 nm and 7 nm (14 design-technology pairs), recursive self-improvement across five public designs, transfer to five open-weight models, the ISPD 2026 contest, and face-to-face 3D ICs [p.1, p.7-10].

### Key results

- On all 14 design-technology pairs, the agent's tools beat OpenROAD and the commercial flow on all five PPA metrics with zero physical DRC and zero electrical DRV; all layouts pass Double CEC [p.1, p.8].
- The tools meet setup timing on 12 of 14 pairs, versus 10 for the commercial flow and one for OpenROAD [p.8]. The only miss is bp_multi, where the worst setup violation falls from 690 to 254 ps at 45 nm and from 172 to 17 ps at 7 nm versus commercial [p.8].
- RSI scaffold: the agent refines a shared tool codebase and skill playbook across five public designs, beats the commercial flow on both held-out designs, and reaches a 1.81× speedup on ariane136 [p.9]. All five open-weight models (DeepSeek-V4.1-Flash-1214, MiniMax-M4, Kimi-K3.1-Pro, MiMo-V2.6-Pro, Hy4) obtain zero-DRC layouts on ariane136 from the scaffold, while none succeeds from scratch [p.1, p.10].
- In eight hours, a single timing optimizer beats the ISPD 2026 human winner on all 12 benchmarks [p.15].
- Face-to-face 3D ICs: all eight layouts pass verification with about 40% smaller per-die footprint than the commercial 2D baseline; five match or improve the baseline in setup timing, power, and routed wirelength [p.1, p.15].

### Why it matters and where it belongs

This is a ccc agentic-engineering source for the new concept @concepts/llm-agent-eda-tool-development.md. It is a strong case of external verification plus a reusable scaffold driving recursive improvement on industrial software.

### Limits

Seven of the eight 3D layouts still fail setup timing, and on ariane the tool-assisted layout lags the 2D baseline in setup slack and power [p.15]. From-scratch 3D does not outperform tool-assisted 3D on the three designs evaluated under both settings [p.15]. Open-weight models fail from scratch without the scaffold [p.10]. Author-only numbers are [TENTATIVE].

## Snippets

> "Guided solely by PPA and verification feedback, GPT-6.3-Astra develops separate physical design tools in C++ for seven RISC-V designs at both 45 nm and 7 nm, outperforming both OpenROAD and a leading commercial tool on all five PPA metrics with zero physical DRC and electrical DRV violations." [Source: arxiv-2612.35488-llm-agents-can-beat-commercial-eda-tool-from-scr.pdf p.1]

> "With this scaffold, the agent beats the commercial flow over PPA metrics with a 1.81× speedup on an unseen design." [Source: arxiv-2612.35488-llm-agents-can-beat-commercial-eda-tool-from-scr.pdf p.1]

> "Starting from scratch, none of the five open-weight models produces a legal, fully routed layout on either design within the allotted time, yielding no PPA measurements across the ten runs." [Source: arxiv-2612.35488-llm-agents-can-beat-commercial-eda-tool-from-scr.pdf p.10]

> "In eight hours, the agent develops a single timing optimizer that outperforms the ISPD 2026 human winner on all 12 benchmarks." [Source: arxiv-2612.35488-llm-agents-can-beat-commercial-eda-tool-from-scr.pdf p.15]
