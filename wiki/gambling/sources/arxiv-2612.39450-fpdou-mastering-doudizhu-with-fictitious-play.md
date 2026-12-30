---
title: "FPDou: Mastering DouDizhu with Fictitious Play (arXiv 2612.39450)"
type: source
related:
  - concepts/opponent-modeling-imperfect-info.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/gambling/arxiv-2612.39450-fpdou-mastering-doudizhu-with-fictitious-play.pdf
---

## Raw Concept

| Field | Value |
|---|---|
| **Title** | FPDou: Mastering DouDizhu with Fictitious Play |
| **Authors** | Hongming Zhang, Fengshuo Bai, Sijia Cui, Jun Jin, Bo Xu, Martin Müller, Chao Gao |
| **Affiliation** | Institute of Automation, CAS; Shanghai Jiao Tong University / Zhongguancun Academy; University of Alberta and Amii; Edmonton Research Center, Huawei Canada |
| **Type** | Preprint, arXiv 2612.39450v1 [cs.AI] |
| **arXiv** | 2612.39450v1, 23 December 2026 |
| **Location** | `cemini-egress-fi:/opt/cemini-bulk/research/gambling/arxiv-2612.39450-fpdou-mastering-doudizhu-with-fictitious-play.pdf` |
| **URL** | https://arxiv.org/abs/2612.39450 |
| **Pages** | 32 |
| **Read status** | read |

## Narrative

### What the paper is

FPDou is a self-play deep-RL agent for **DouDizhu (Fighting the Landlord)**, a three-player imperfect-information shedding game: one Landlord plays against two cooperating Peasants. The paper argues that prior agents (DouZero, PerfectDou) use heuristic RL and ignore the non-stationarity of three-player simultaneous learning, which breaks best-response convergence. FPDou grounds its design in **Generalized Weakened Fictitious Play (GWFP)** (Leslie & Collins, 2006) instead. [Source: arxiv-2612.39450-fpdou-mastering-doudizhu-with-fictitious-play.pdf p.1]

### Method — four changes

- **Two-player zero-sum reformulation.** The two Peasants are treated as one unified player during training (they share card information), matching GWFP's two-player zero-sum assumption. [Source: … p.1]
- **Regularization for the training/test gap.** An L2 loss ties the feature vectors of the imperfect observation `s` and the perfect observation `s̄` (teammate hand included), so the policy learned under perfect training still works at test time with imperfect observation. [Source: … p.5]
- **Single-step GWFP update.** The primitive form of GWFP lets one Q-network learn the new ε-best response (on-policy) and the average of past responses (off-policy replay buffer) in one update, removing the need for separate SL and RL networks. [Source: … p.4]
- **Alternating on-/off-policy schedule.** The side currently learning its ε-best response trains on-policy against a fixed opponent; the other side trains off-policy from the replay buffer. This keeps the environment stationary, as GWFP requires. [Source: … p.4]
- **Distributional Q-network.** 8 return bins over win/loss and bomb counts let one model report both Winning Percentage (WP) and Average Difference in Points (ADP) without retraining. The CNN is 4.5 MB, against 18 MB for DouZero and 13.4 MB for PerfectDou (Table 1). [Source: … p.5]

### Results

Evaluation: 10,000 decks, each played twice with roles swapped, RLCard environment; WP > 0.5 and ADP > 0 favor the row agent. [Source: … p.6]

| Opponent | FPDou WP | FPDou ADP |
|---|---|---|
| PerfectDou | 0.520 | 0.100 |
| DouZero | 0.562 | 0.197 |
| DouZero-WP | 0.510 | 0.333 |
| SL | 0.684 | 0.996 |
| RLCard | 0.894 | 2.522 |
| Random | 0.993 | 3.107 |

Table 2 (p.6) ranks FPDou first by ADP. FPDou surpasses RLCard in 30 minutes, SL in 5 hours, DouZero in 2 days, and PerfectDou / DouZero-WP in 18 days (WP metric); on ADP the last is PerfectDou at 20 days (p.7). Training ran one month on one server (2 AMD EPYC 7313 CPUs, 6 GPUs), and the paper reports first place among **452 bots on Botzone** (p.1, p.7, p.27). Ablations show off-policy learning and the regularization term both matter, and that greedy play slightly beats ε-greedy; excessive exploration is unnecessary (p.7–8). Larger models help but slow training: a 19-block net reaches the best win rate at 3100 FPS against ~6000 FPS for the 5-block model used for the main results (p.8).

### Limitations (appendix)

The authors list three approximations: a finite replay buffer where GWFP needs an infinite one; a balanced-game assumption (win-rate threshold τ = 0.5 stands in for the unknown Nash value); and a 60-action truncated history that covers 99% of games (median length 33.96 steps). [Source: … p.23]

### Domain fit — weak

**Weak fit for gambling-wiki.** DouDizhu is a non-wagering card game; the paper has no sportsbook, casino, poker, DFS, best-ball, or prediction-market model, no betting data, and no price or line. The transferable idea is narrow and conceptual: GWFP-grounded self-play, with average-strategy consolidation and an alternating on-/off-policy schedule that restores stationarity in multi-agent learning. That idea is adjacent to the existing fictitious-play shelf on `@concepts/opponent-modeling-imperfect-info.md` and is not a betting model. No cross-link to `@osint-wiki`.

## Snippets

> "To address this, we introduce FPDou, a principled self-play algorithm that draws inspiration from Generalized Weakened Fictitious Play (GWFP) and adapts it for practical deep reinforcement learning." [Source: arxiv-2612.39450-fpdou-mastering-doudizhu-with-fictitious-play.pdf p.1]

> "Despite using a model 3× smaller than baselines, it outperforms all competitors on both WP and ADP when trained on a single server (32 CPUs, 6 GPUs)." [Source: … p.1]

> "In each iteration, one side is trained on-policy against a fixed opponent, while the other side is trained off-policy using data from the replay buffer." [Source: … p.2]

> "FPDou achieves a 52% WP and 0.1 ADP against PerfectDou, with larger performance improvements over other baselines." [Source: … p.7]

## Dead Ends

- Treating this as a betting or prediction-market model. There is no wagering, market, or price data.
- Importing the DouDizhu win-rate numbers into a poker bot. The game and rules differ; only the GWFP/game-solving method is transferable.
- Reading τ = 0.5 as a proven Nash threshold. The authors state the true equilibrium is unknown and this is an assumption.
