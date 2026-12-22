---
title: "AuroRUA: Training VLMs into Open-Source Robot-Use Agents with Reflective Fine-Tuning (arXiv 2612.31345)"
type: source
related:
  - concepts/sim-to-real-robot-use-agents.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.31345-aurorua-training-vlms-into-open-source-robot-use.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | AuroRUA: Training VLMs into Open-Source Robot-Use Agents with Reflective Fine-Tuning |
| Authors | Rui Li, Zexin He, Chengkai Jin, Zhi Hou, Xingang Pan |
| Affiliation | S-Lab, Nanyang Technological University; ACE Robotics |
| Type | Preprint, arXiv:2612.31345v1 [cs.RO] |
| arXiv | 2612.31345, 18 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.31345-aurorua-training-vlms-into-open-source-robot-use.pdf` |
| URL | https://arxiv.org/abs/2612.31345 |
| Pages | 11 |
| Read status | read |

## Narrative

### What the paper is

AuroRUA is an open-source robot-use agent trained from a vision-language model [Source: arxiv-2612.31345-aurorua-training-vlms-into-open-source-robot-use.pdf p.1]. The paper has two pieces: a harness with a complementary, partly redundant toolset, and a self-training method called reflective fine-tuning (ReF2T).

### Method

- The harness offers alternative perception and execution solutions under tool failures while keeping the tool-calling protocol simple to learn.
- **ReF2T** guides exploration from the turn at the root of a failure and uses reflections from an audit agent to find alternative solutions.
- Training uses LIBERO assets in pure simulation with a single Franka arm.
- Generalization is tested on real AgileX Piper single-arm and bimanual setups with unseen objects and tasks.

### Key results

- AuroRUA reaches **80.9% success** on all four suites of LIBERO-PRO [p.2].
- On ManiSkill3 (cross-domain), it reaches **53.8%** against 47.7% for RoboRSI and 38.7% for PEAR [p.1].
- It executes **5-50x faster** than prior methods that use extensive reasoning [p.2].
- It handles tool-use errors unseen in training, such as IK rejection and a blocked approach, on the real robots [p.2, p.10].

### Why it matters and where it belongs

This is a ccc robot-use agent training source for @concepts/sim-to-real-robot-use-agents.md. It shows that a harness with complementary tools plus reflection-guided recovery training transfers from simulation to unseen embodiments.

### Limits

Training data and action diversity are limited. ReF2T restores simulator snapshots and uses privileged simulator states for failure audits, so it fits simulation better than real robots [p.10]. Author-only numbers are [TENTATIVE].

## Snippets

> "Quantitatively, AuroRUA achieves an 80.9% success rate on all four suites of LIBERO-PRO, with better generalization on ManiSkill3 than prior methods." [Source: arxiv-2612.31345-aurorua-training-vlms-into-open-source-robot-use.pdf p.2]

> "Additionally, AuroRUA executes 5–50× faster than prior methods with extensive reasoning." [Source: ... p.2]

> "ReF2T guides the agent on both where to explore, by resuming exploration from the turn at the root of the failure, and how to explore, by leveraging reflections from an audit agent" [Source: ... p.2]
