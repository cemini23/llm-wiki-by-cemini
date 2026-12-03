---
title: "eval v10.14 URL 11 — Jane Street socratic-tutor (Socratic mastery protocol)"
type: source
related:
  - concepts/agent-skills-taxonomy.md
  - "@osint-wiki/concepts/atlas-engine.md"
updated: 2026-12-03
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | janestreet/agent_skills — socratic-tutor |
| Source URL | https://github.com/janestreet/agent_skills/tree/master/socratic-tutor |
| Type | GitHub repository — plain-text SKILL.md |
| Tier | v10.14: Extract. v10.15 Track B: Extract. |
| Primary fit | CCC wiki (pedagogical prompt pattern; product-routed to FlavorOrigins) |
| Evaluated | 2026-12-03 (eval v10.14) |
| File | `eval-v1014-url-11-socratic-tutor.md` |

## Narrative

### What it is

A plain-text, host-agnostic `SKILL.md` Socratic tutoring protocol. It has zero code and zero daemon dependencies.

Protocol elements:

- An explicit intent guard.
- 4–10 subskill decomposition, or a two-level tree.
- A pre-teaching diagnostic of 3–5 questions.
- A 6-level earned mastery map, from level 0 (unaware) through level 5 (edge-case handling and teachable clarity), rendered with ASCII progress bars.
- A strict one-question-at-a-time maieutic teaching loop, with devil's advocate challenges and no flattery.
- Surprise interleaved spaced review that lowers levels on failure.
- A final mixed integrative assessment.
- Portable "save state" and "resume from:" session serialization.

Metrics: 14.8k stars (992 forks). socratic-tutor published Nov 3, 2026. CONTRIBUTING.md updated 3 days before the crawl; exact latest commit timestamp NOT FOUND. 142 open issues.

License: MIT.

### Revenue lens

- Revenue hypothesis: directly upgrades the FlavorOrigins Priority #1 hospitality, bar, and service study-tool monetization pillar. It extends static FSRS flashcards into structured Socratic terroir and service-mastery drills: diagnostic placement, 0–5 subskill mastery maps, adversarial pairing and production reasoning, and cartridge-grounded downloadable study prompt packs.
- Revenue confidence: medium.
- Revenue timeline: 30 days.
- Project fit: FlavorOrigins (`Projects/Atlas101`).
- Shipped-stack gap beaten: the planned hospitality, bar, and service FSRS flashcard and sensory study tools test atomic recall only. They lack a diagnostic placement flow, causal and adversarial reasoning verification, an earned 0–5 mastery rubric, and a portable zero-backend study-session state machine.
- Integration play: standalone.
- Improvement: clean-room extraction of the MIT-licensed Socratic state machine and mastery rubric into the FlavorOrigins cartridge compiler (`Projects/Atlas101`). The output is cartridge-grounded Socratic Study Packs for Spirits, Spices, Coffee & Tea, and Wine. Mastery-level demotions can couple to FSRS card scheduling. Zero workstation harness installation.

### Tier under the dual-track rubric

v10.14: Extract. v10.15 Track B: Extract. Product-routed to FlavorOrigins.

Reasoning: unlike general coding-agent skills blocked by Gate #3, this MIT-licensed protocol can be extracted directly into an active Priority #1 product, `Projects/Atlas101` (FlavorOrigins), without touching the local workstation harness. Compiling cartridge-grounded Socratic mastery drills from Zod-validated Spirits, Spices, Coffee-Tea, and Wine data strengthens the ad-free hospitality study-tool revenue path at near-zero marginal serving cost.

The link to @osint-wiki/concepts/atlas-engine.md fits: FlavorOrigins is the Atlas101 cartridge product, and the study packs are generated from the same cartridge data.

### Implementation notes

- License and local-first gate: PASS_PERMISSIVE.
- Business risk: LLM hallucinations if hospitality learners paste generated prompt packs into weak third-party chat models. Mitigate by embedding Zod-verified cartridge ground-truth facts and explicit citation constraints inside every exported FlavorOrigins Socratic pack.
- [NEEDS VERIFICATION 2026-12-03]: whether the FlavorOrigins hospitality study-tool roadmap prioritizes downloadable BYO-LLM cartridge prompt packs (zero inference cost) first, or an interactive client-side / FSRS-linked drill UI.

### Routing

Cross-wiki routing: CCC wiki (pedagogical prompt state machine) plus the SEO wiki (high-Information-Gain study-tool differentiation). Product brief merged into `Projects/Atlas101/briefs/flavororigins-upgrade-queue.md`. Active project routing: flavororigins. Brief action: MERGE_INTO_PROJECT_ROLLUP.
