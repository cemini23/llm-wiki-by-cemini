---
title: "A High-Order Compact ADI-IMEX Penalty Method for American Put Option Pricing under the Bates Model (2612.10106)"
type: source
related:
  - concepts/american-option-pide-numerical-methods.md
updated: 2026-12-08
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | A High-Order Compact ADI–IMEX Penalty Method for American Put Option Pricing under the Bates Stochastic Volatility Jump-Diffusion Model |
| Authors | Neda Bagheri Renani, Daniel Ševčovič (Comenius University, Bratislava) |
| Type | arXiv preprint, q-fin.PR (numerical analysis) |
| arXiv | 2612.10106v1, 6 Dec 2026 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/arxiv-2612.10106-a-high-order-compact-adi-imex-penalty-method-for.pdf` |
| Pages | 22 |
| Read status | read |

## Narrative

### What the problem is

An American put under the Bates model has three hard features at once: stochastic volatility, price jumps, and early exercise. After a log transform and time reversal, the pricing problem becomes a two-dimensional obstacle partial integro-differential equation (PIDE). It carries mixed derivatives, degeneracy near zero variance, a nonlocal jump integral, and a free boundary.

### What the method is

| Component | Choice |
|---|---|
| Spatial discretisation | fourth-order compact finite differences (HOC) |
| Time stepping | Douglas-type ADI splitting, θ = 1/2 |
| Mixed derivative | treated explicitly |
| Jump term | treated explicitly (IMEX) |
| Early exercise | monotone Moreau–Yosida-type penalty |

### What the paper actually proves

The authors prove conditional ε-convergence for an **auxiliary one-step penalised problem with fixed data**, under an explicit M-matrix assumption on the discrete local operator. That is a narrow result.

The paper then says so directly. Its own conclusion states that this does not establish a general convergence order for the complete recursively computed Douglas ADI-IMEX penalty scheme. The numerical experiments show sensitivity to spatial resolution, particularly in the out-of-the-money region, and small violations of the finite-penalty obstacle.

### Does it have a real pricing application

Yes, and the verdict is mixed.

- **It is not pure method.** The target is a live problem: American puts on a jump-diffusion with stochastic volatility. The European Bates benchmark is checked against independent Fourier-inversion prices, and the American Heston limit is checked by grid refinement.
- **It is method-first.** The contribution is numerical. The economic content is zero.
- **Its own evidence is incomplete.** The authors call the results "evidence of the computational behavior", not convergence. A reader who needs a production pricer cannot take this as validated.

So the honest grade is: a useful reference for how to structure an American Bates solver, and not an adopted method. The ADI-IMEX split plus penalty is standard; the fourth-order compact operator is the new part; the convergence theory is a fragment.

This page links to `@concepts/american-option-pide-numerical-methods.md`, which compares it with the spectral and Markov-chain approaches already in the wiki.

[OPEN QUESTION 2026-12-08] No run-time comparison against the existing CTMC or spectral methods is in the paper. The paper reports grid refinement and accuracy only.

## Snippets

> "They do not establish a general convergence order for the complete Douglas ADI-IMEX penalty scheme." — [Source: arxiv-2612.10106-a-high-order-compact-adi-imex-penalty-method-for.pdf p.1]

> "The results reveal grid sensitivity and small violations of finite-penalty obstacles." — [Source: same, p.1]

> "this theoretical result concerns the auxiliary fixed-data problem and does not, by itself, establish convergence of the complete recursively computed Douglas ADI-IMEX scheme" — [Source: same, p.21]
