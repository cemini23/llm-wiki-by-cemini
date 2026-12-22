---
title: Real options with endogenous technical expiry and renewal
type: concept
related:
  - sources/arxiv-2612.24839-real-options-with-endogenous-technical-expiry-a.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: how should an investor time an irreversible installation when the installation date also fixes when the equipment expires and must be replaced?

From Andrea Molent (arXiv 2612.24839, 15 December 2026). Source: `@sources/arxiv-2612.24839-real-options-with-endogenous-technical-expiry-a.md`.

## Narrative

Standard real-options models compare "invest now" with "wait" under one project life. This paper links the initial investment to a sequence of future renewal opportunities. The installed asset has a finite technical life shorter than the economic horizon. The installation date determines the absolute expiry date, and at expiry the owner either replaces the equipment at a cost or stops using it.

Method. Active installations are grouped by absolute expiry date, giving a cohort-based dynamic programme with one irreversible entry, permanent cessation, and renewal only at technical expiry. The author derives structural properties of value functions, including monotonicity and convexity in fuel prices, a recursion for the loss from technical expiry, and a counterexample to a single-threshold entry region. The numerical method is a positive hybrid tree/PDE-FFT scheme combining moment-matched integrated-variance cubature, a spectral kernel for correlated fuel prices, and stochastic discounting.

Application. The worked example is petrol-to-LPG vehicle conversion under stochastic fuel prices, taxes and equipment costs. At the reference price state, immediate conversion is optimal in all ten renewal-allowed scenarios. At 7,500 km/year, a 20-year horizon raises the value from EUR 2,308 to EUR 6,101, while the advantage of immediate entry falls from EUR 368 to EUR 353. A longer horizon can increase the opportunity value without increasing the incentive to invest today.

Limits: the author notes some CIR diagnostics miss tolerance, and model uncertainty exceeds grid-refinement error. The results depend on zero energy-risk premium and fixed assumptions. [TENTATIVE] Single-author applied valuation study; this is energy-project methodology, not a trading signal.
