---
title: "Antenna design at a turning point — agents that choose their tools"
type: source
related:
  - concepts/corpus-overflow-out-of-scope.md
updated: 2026-12-03
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Antenna Design at a Turning Point: Giving general-purpose AI agents the freedom to choose their tools |
| Authors | Dominik Mair, Daniel Baumgarten (University of Innsbruck) |
| Venue | IEEE Antennas and Propagation Magazine, Industry Activities column (accepted for publication) |
| arXiv | 2611.37276 [cs.AI] |
| Version date | 2026-11-27 |
| Pages | 6 |
| Inbox location | `research to be indexed/seo/arxiv-2611.37276-antenna-design-at-a-turning-point-giving-general.pdf` |
| Read status | skimmed (full text) |

## Narrative

**No SEO link. This is an antenna-engineering commentary.**

The paper asks who should choose a design route for an antenna: the engineer, a fixed algorithm, or a general-purpose AI agent. The authors argue that an agent should get the same freedom an engineer has. For a familiar structure, the agent can start from a textbook model and tune a few parameters. For an unfamiliar structure, it can explore several geometries first.

### How the agent works

The agent is a large language model (Claude in Claude Code) that calls software tools in a loop. It starts a simulation, reads the result, and decides the next step. The tools are exposed through an **MCP (Model Context Protocol)** interface. The authors use an open-source environment called **Hertzon**, built on the **EMerge** finite-element solver. Hertzon offers geometry operations, simulations, and numerical optimization through MCP.

The agent can pick:

- a standard designer for a known topology,
- its own starting geometry,
- a numerical optimizer (trust-region or Nelder–Mead),
- or its own variants, chosen step by step.

A human engineer sets the goal and stays in the loop, reviewing results and giving hints.

### Two reported designs

A 2.45 GHz inset-fed patch on 1.6 mm FR4 uses the dedicated patch designer. The paper compares this with a tree-search-plus-Bayesian-optimizer agent from Cui et al., which used about 800 full-wave simulations per case. The Hertzon agent used 23–74 solves per change on its own variants.

### Why it is not SEO work

The subject is antenna geometry and full-wave simulation. The transferable idea is narrow: a general-purpose agent can choose among specialised tools that already hold domain knowledge. That idea is relevant to agent tooling, not to search or generative-engine visibility.

Filed here for inventory. The page makes no SEO claim.

## Snippets

> "Anyone whose solver offers its functions to such an agent through an MCP interface can try this today." [Source: arxiv-2611.37276 p.1]

> "Useful design autonomy depends on giving an agent access to suitable methods and allowing it to choose among them." [Source: arxiv-2611.37276 p.1]

## Dead Ends

- **Treating this as an SEO-tooling paper because it names MCP.** The MCP lesson is about solver access for a coding agent. It says nothing about crawling, indexing, or citation.
