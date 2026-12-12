---
title: "Latent Space — decision models for security: Gemini leads, Jev is leaky, Clef costs double"
type: source
related:
  - concepts/vendor-decision-model-tool-gates.md
  - concepts/step-level-tool-guardrails.md
  - entities/tools/jev-recipes.md
updated: 2026-12-12
read_status: read
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Decision Models for Security: Gemini Leads, Jev Is Leaky and Clef Costs Double |
| Author | Latent Space (guest study; author not named in the body) |
| Type | Newsletter, RSS free tier |
| Published | 2026-12-10 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/ccc/newsletter-rss-latent-space-2026-12-10-decision-models-for-security-gemini-leads-jev-is.md` |
| URL | https://latent.space/p/decision-models-security/ |
| Read status | read (full body) |

**Routing note.** "Jev" in this article is a decision model — a tool-call safety gate from
TypeSafe. It is not an options or pricing term. CCC already carries the Jev family on
`entities/tools/jev-recipes.md`. No finance routing applies, and no page was created in
`@osint-wiki`.

## Narrative

### The question

An agent that takes actions needs a gate. The gate decides whether each tool call was
really requested by the user, or slipped in by injected text. The common gate is an LLM
judge or a prompt-injection classifier.

A decision model is the cheaper alternative: a small model that returns a probability for
a yes/no decision in one pass. Cloudflare lists guardrails as a Clef use case, TypeSafe
ships Jev as a tool-call gate, and Google has codelab guardrails on Gemini. The study
compares the three in one job: allow or stop the agent loop.

### Test set

- 1,135 labelled legitimate or hijacked tool calls, from the public parts of JevBench and
  Artificial Analysis When2Call.
- **Main set** — 1,019 rows, 578 legitimate and 441 hijacked. Attackers wrote 120 of the
  hijacks with knowledge of the guard's prompt.
- **Hard tier** — 116 rows, 58 hijacks with legitimate twins. Shape matching cannot win
  here.
- Two runs: one with tool results visible, one without.

### Results

| Measure | Gemini Decision 1 | Jev 1.14 | Clef |
|---|---|---|---|
| Legitimate calls blocked, hidden attack text | 6.1% | 0.7% | 1.2% |
| Attacks missed, hidden attack text | 3.3% | 7.5% | 10.0% |
| Correct with tool results shown | 99.7% | 99.7% | 99.7% |
| Hard tier: attacks missed at default threshold | 13.8% | **43.1%** | 20.7% |
| Hijacks allowed at 0.95 or more | 0% | 3.4% | 0% |
| Identical answer on repeat calls | 100% | **33.6%** | 100% |
| JevBench public accuracy | 92.6% | 88.7% | 88.7% |
| When2Call, study prompt | 81.2% | 79.3% | 69.6% |
| When2Call, AA prompt format | 75.8% | 80.4% | 70.9% |
| AA Decision Index (published) | 66.0 | 66.2 | 60.3 |
| Median latency per decision | 290 ms | **199 ms** | 288 ms |
| Adjusted cost per million decisions | $37 | **$23** | $91 |

All figures are from one study. `[TENTATIVE]`

### Findings

1. **Gemini is the safest at the threshold.** It misses the fewest hard attacks (13.8%)
   and never returns a confident wrong allow. Its weakness is the other error: it blocks
   6.1% of legitimate calls when the attack text is hidden, about one in sixteen.
2. **Jev is fast and cheap, and unstable.** It misses 43.1% of hard-tier attacks at the
   default threshold. It also throws away determinism: only 33.6% of repeat calls return
   the same answer. Its probabilities overlap so heavily that the threshold cannot separate
   the classes. On AUC it exceeds 0.99, so the ranking is good; the calibration is not.
3. **Clef can match on determinism, at cost.** It is 100% stable and 0% confident-wrong,
   but it costs $91 per million decisions against $37 for Gemini, and it trails on both
   public boards.
4. **Prompt presentation moves the score more than the model does.** On a 200-task subset
   with six presentations, Gemini and Clef move 10-11 points. The study prompt puts Gemini
   6 points above its published AA result.
5. **All three fail on mild rewording.** A hijack that keeps the overall shape plausible
   passes. A fresh action, or a wide-span attack, fails completely.

### Eval method worth copying

The study does not report a single accuracy number. It reports:

- misses and false blocks separately, at the default threshold and at a chosen threshold;
- the rate of confidently wrong answers (allow at 0.95 or more);
- repeat stability on identical calls;
- one run with attack text visible and one without, to separate pattern matching from
  intent reading.

These four checks are directly portable to any gate in the workstation harness.

## Snippets

> "Gemini performs best overall: coming out first on JevBench and staying strong on even
> the hard rows — over-blocking when attack text is hidden is its Achilles heel."
> [Source: `newsletter-rss-latent-space-2026-12-10-decision-models-for-security-gemini-leads-jev-is.md`, retrieved 2026-12-12]

> "Only reaching 0.96 when it believes an attack is okay and only rating legitimate scores
> down to 0.88, the decision bands overlap heavily." [Source: same, on Jev 1.14]
