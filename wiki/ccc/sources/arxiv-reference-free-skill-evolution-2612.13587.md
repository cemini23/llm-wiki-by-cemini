---
title: "Reference-free skill evolution — critique and validation without verifiers"
type: source
related:
  - concepts/reference-free-skill-evolution.md
  - concepts/validation-ratchet-skill-evolution.md
  - concepts/self-verification-failure-taxonomy.md
  - concepts/curated-vs-self-generated-skills.md
updated: 2026-12-10
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Reference-Free Skill-Based Self-Evolution for Professional Work |
| Authors | Ziru Chen, Ramya Sree Boppana, Linfeng Song, Mehran Khodabandeh, Nanyun Peng, Huan Sun, Florian Luisier, Honglong Cai (Google Cloud AI, Google DeepMind, Ohio State) |
| Type | arXiv preprint 2612.13587v1 [cs.AI] |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/arxiv-2612.13587-reference-free-skill-based-self-evolution-for-pr.pdf` |
| Retrieved | 2026-12-10 |
| Pages | 28 |
| Read status | read |

## Narrative

### The problem

Skill evolution converts past trajectories into reusable procedures. Prior methods assume an external verifier can label success and failure. For professional work, that assumption fails: deliverables are spreadsheets, slide decks, PDFs, and reports, and success is qualitative and implicit.

### SkillOpt-GDP

The paper adapts SkillOpt into a reference-free loop with three changes:

1. **Outcome-free critique.** For every trajectory, an LLM performs both a success critique and a failure critique. It names behaviours to preserve and behaviours to correct. The labels come from the critic, not from a verifier.
2. **LLM pairwise validation.** A candidate skill runs on held-out tasks. An LLM judge compares candidate and incumbent trajectories in both presentation orders. Win = 1, tie = 0.5, loss = 0. An update is retained if its mean score is at least 0.5.
3. **Multimodal file representation.** Documents are read as structured text and as rendered page images. The judge sees content, layout, and visual organisation.

### The harness

The agent runs in an isolated Docker sandbox. Tools are `code_exec`, `web_search`, `url_browse`, `reset_task`, and `finish`. Two mechanisms support long rollouts:

- when input tokens exceed **70% of the context window**, a separate LLM call summarises earlier steps;
- every tool call requires a short natural-language narrative of intent.

Narrative ablation: removing narratives drops critique recall from 79.9% to 73.2% and raises contradictions from 2.0% to 6.5%. Narratives also cut execution steps and tokens. For Claude Sonnet 5 on JobBench they cut 66.1 steps to 47.9 and 5.13M tokens to 3.52M, with a small score gain.

### Results

| Configuration | GDPval | JobBench |
|---|---|---|
| No skill (Gemini 3.7 Flash) | 79.4 | 35.9 |
| + Sonnet 5 critique + Sonnet 5 validation | 84.4 (+5.0) | 40.2 (+4.3) |

The skills were learned on GDPval tasks and transferred to the unseen JobBench tasks. Gains are broad: non-negative in 8 of 9 GDPval sectors and positive in all 9 JobBench sectors.

### The two bottlenecks

**Critique quality controls what can be learned.** The authors define Net Grounded Coverage (NGC): coverage of ground-truth rubric criteria that the agent fails, minus contradictory guidance. Claude Sonnet 5 has the highest NGC (25.6 overall) because its contradiction rate is 2.0%. Claude Opus 5 has higher raw recall (88.2%) but a 5.7% contradiction rate. NGC correlates with downstream gain (r = 0.31, p = 1.7e-8).

**Validation controls what is kept.** This result is counterintuitive. Gemini 3.7 Flash has the highest decisive accuracy (49.7% on GDPval, 45.7% on JobBench), but as a gate it **lowers** performance below no gate at all (83.7 → 80.6). It predicts a strict preference on about three quarters of truly tied pairs. Claude Sonnet 5 has lower decisive accuracy (37.6% / 24.9%) but much higher tie accuracy (44.6% / 41.4%), and it is the better gate (84.4). Tie accuracy correlates with gain (r = 0.13, p = 0.020).

The rule: a validator must abstain when two trajectories are equivalent. A validator that always ranks will discard useful updates.

### Harness-queue relevance

This paper supplies a concrete, portable mechanism for the workstation harness queue:

- step-level narratives before each tool call;
- summarise at 70% context use;
- separate critique and validation as two gates;
- score ties explicitly instead of forcing a ranking.

The last item is the cheapest to test. `[TENTATIVE]`

### Limitations

- Two benchmarks (GDPval 220 tasks, JobBench 65 tasks) and four frontier LLMs.
- Small validation split: 2:1:7 train/validation/test.
- Results depend on the critique and validation model. Do not assume the same order for other models.

## Snippets

> "Our analysis shows that critique quality determines the usefulness of candidate skill updates, and validation determines whether the updates are retained correctly." [Source: arxiv-2612.13587-reference-free-skill-based-self-evolution-for-pr.pdf p.1]

> "When a candidate critique produces no measurable improvement, the validator must abstain rather than manufacture a preference." [Source: same, p.8]

> "Removing narratives reduces overall recall from 79.9% to 73.2% and increases the contradiction rate from 2.0% to 6.5%." [Source: same, p.12]
