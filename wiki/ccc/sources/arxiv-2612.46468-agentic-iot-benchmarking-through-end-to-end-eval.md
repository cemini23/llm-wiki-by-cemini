---
title: "Agentic IoT Benchmarking Through End-to-End Evaluation of Small-Large Model Collaboration (arXiv 2612.46468)"
type: source
related:
  - concepts/frontier-led-slm-delegation.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.46468-agentic-iot-benchmarking-through-end-to-end-eval.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Agentic IoT Benchmarking Through End-to-End Evaluation of Small-Large Model Collaboration |
| Authors | Muzammil Behzad |
| Affiliation | King Fahd University of Petroleum & Minerals; SDAIA-KFUPM Joint Research Center for Artificial Intelligence |
| Type | Preprint, arXiv:2612.46468v1 [cs.AI] |
| arXiv | 2612.46468, 29 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.46468-agentic-iot-benchmarking-through-end-to-end-eval.pdf` |
| URL | https://arxiv.org/abs/2612.46468 |
| Pages | 12 |
| Read status | read |

## Narrative

### What the paper is

A review and position paper on end-to-end evaluation of IoT agents that pair an always-on small language model (SLM) with on-demand large language models [p.1]. It reviews agent benchmarks, efficiency benchmarks, LLM routing, and IoT/edge simulation [p.1].

### Method

- Formalizes the collaborative agent as a routed multi-tier decision process and defines metrics that decompose latency, energy, communication, and cost across device, network, edge, and cloud [p.1].
- Proposes a taxonomy with four dimensions and ten metric families, covering effectiveness, efficiency, collaboration and resilience, and trustworthiness and statistical validity; more than 20 metrics have formal definitions [p.1].
- Compares 19 agent, efficiency, routing, and IoT benchmarks and frameworks [p.1, p.2].
- Derives eight analytical insights with closed-form models or Monte-Carlo simulation [p.10].

### Key results

- Task success is covered by 16 of 19 resources and tool use by 12. Network/bandwidth effects by 1; disconnection by 2; SLM-LLM collaboration by 2.5; privacy by 0.5; security by 1. No resource spans both agent-benchmark and efficiency blocks [p.10].
- Even BFCL and HAL cover fewer than half of the fourteen dimensions [p.10].
- Router quality: an accurate router (σ = 0.1, APGR 0.69) recovers far less of the SLM-LLM gap than an oracle (0.88); a noisy router (0.62) is only modestly better than random (0.49) [p.10].
- Network RTT: when RTT equals one target-token time, speculative decoding pays off only above acceptance ~0.6; at four token times it never does [p.10].
- Energy: offloading a short text prompt is cheaper than local inference at almost any uplink rate, while an image or video costs more than local inference below roughly 0.1–1 Mb/s [p.10].
- Describes a reference evaluation harness, protocol, and reporting card [p.1].

### Why it matters and where it belongs

This is a ccc source for @concepts/frontier-led-slm-delegation.md. It is a survey, not an experiment: its value is the metric taxonomy and the coverage-gap table for SLM-LLM collaboration evaluation.

### Limits

The analytical effects are illustrative models under stated assumptions, not measured systems [p.10]. Coverage counts come from the author's literature selection. Author-only claims are [TENTATIVE].

## Snippets

> "Our comparison of nineteen benchmarks and frameworks finds broad coverage of task success and tool use, but limited evaluation of network conditions, disconnection, collaboration, privacy, and security." [Source: arxiv-2612.46468-agentic-iot-benchmarking-through-end-to-end-eval.pdf p.1]

> "Task success is covered by 16 of the 19 resources and tool use by 12, but ... network and bandwidth effects by one resource, disconnection by two ..., SLM-LLM collaboration by 2.5, privacy by 0.5, and security by one." [Source: arxiv-2612.46468-agentic-iot-benchmarking-through-end-to-end-eval.pdf p.10]

> "when the RTT equals one target-token time, speculation pays off only for acceptance rates above about 0.6, and at four token times it never does." [Source: arxiv-2612.46468-agentic-iot-benchmarking-through-end-to-end-eval.pdf p.10]
