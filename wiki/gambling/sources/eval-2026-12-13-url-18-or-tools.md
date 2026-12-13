---
title: "eval 2026-12-13 URL 18 — google/or-tools (CP-SAT solver, Integrate downgraded to a justified-gap question)"
type: source
related:
  - entities/tools/pydfs-lineup-optimizer.md
  - entities/tools/ceminidfs.md
updated: 2026-12-13
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | google/or-tools |
| Source type | URL — GitHub repository. Section "URL 18" inside the batch evaluation document (batch 2026-12-13) |
| URL | https://github.com/google/or-tools |
| License | **Apache-2.0**, verified directly on GitHub (Phase-0, 2026-12-13) |
| Stars / commits / issues | **14,628 stars**, pushed **2026-12-13** (Phase-0 verification). The document could not find the flagship star count. Mature: v9.15 reference docs and an active forum; 45 open PRs |
| Tier | **Integrate — downgraded to a justified-gap question.** See the Parallel Implementation Problem below |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Repo Evaluation.docx` — this item is one section inside that file |
| Retrieved | 2026-12-13 |
| Read status | skimmed |

## Narrative

### What it is

Google's open-source C++ combinatorial optimization suite (v9.15), with native Python
(`pip install ortools`), C#/.NET, Java, Go, and OCaml wrappers. It includes:

- **CP-SAT** — a multi-threaded constraint-programming solver, a MiniZinc Challenge gold
  medalist every year since 2013.
- Glop simplex LP and PDLP large-scale LP/QP solvers.
- MathOpt / MPSolver unified MIP/LP wrappers that bind SCIP, HiGHS, GLPK, CPLEX, and Gurobi.
- Bin packing, knapsack, set covering, routing (TSP/VRP), and min-cost/max-flow graphs.

### The Parallel Implementation Problem — the main finding

The document grades this **Integrate** into CeminiDFS, but its own caveat says "verify the
existing solver before porting". Phase-0 checked that caveat, and the answer is that a solver
already exists.

`Projects/CeminiDFS/pyproject.toml` already declares:

```toml
optimize = ["pydfs-lineup-optimizer>=3.6"]
```

A DFS lineup optimizer is already a dependency. OR-Tools CP-SAT would be a **second solver
doing a job the project already assigns**. Two solvers is a maintenance surface, not a
capability gain, unless the first demonstrably fails.

So the Integrate is downgraded to a **justified-gap question**, not a verdict:

> Is exact multi-threaded 150-max portfolio optimisation — with global exposure caps and
> warm-started late-swap — something `pydfs-lineup-optimizer` demonstrably cannot do?

Add OR-Tools only if the answer is yes, with evidence. Do not "just add it".

### Why the claim is plausible but unproven

`pydfs-lineup-optimizer` is MIT, v3.6.1, and last pushed 2024-03: a maintenance lag. Its
documented role is lineup math with stacks, exposure limits, and multi-lineup generation; it
optimises points, not ownership, and does not simulate contests. That leaves open whether it
solves the exact multi-lineup portfolio problem with global exposure caps, or approximates
it. The answer decides the question. It has not been measured.

### Boundary notes

- Heavy compiled C++ wheel. Keep it inside the CeminiDFS virtualenv only.
- Never leak it into Collectibles (Python 3.12 stdlib-only ban) or the game-time production
  browser bundle.

### Open questions

- `[OPEN QUESTION 2026-12-13]` Can `pydfs-lineup-optimizer` do exact multi-threaded 150-max
  portfolio optimisation with global exposure caps and warm-started late-swap? Measure
  before any port. This is the gating test.
- `[NEEDS VERIFICATION 2026-12-13]` Read the CeminiDFS optimizer module to confirm which
  solver it actually calls: pydfs, PuLP, CBC, SciPy, or a greedy heuristic.
