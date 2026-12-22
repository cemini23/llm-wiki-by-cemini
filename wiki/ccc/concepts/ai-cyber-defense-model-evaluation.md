---
title: "AI cyber-defense model evaluation — seven task axes"
type: concept
related:
  - sources/newsletter-rss-latent-space-2026-12-17-ainews-gemini-titanium-frontier-bluered-team-cyb.md
updated: 2026-12-22
maturity: draft
---

## Raw Concept

Question this page answers: how is a frontier cybersecurity model measured, and which axes
separate it from a general model?

Source: Latent Space AINews, Gemini Titanium (2026-12-17).

## Narrative

Gemini Titanium is Google DeepMind's cybersecurity model built with Wiz. Google describes it as
the first Gemini model trained to analyze malware, investigate security incidents and test the
defenses of AI systems. It is separate from the Gemini 4 family and gated to vetted users
through Fairwind Beacon.

The vendor evaluation report organizes performance into seven areas. Finding and fixing
software vulnerabilities covers: vulnerability discovery (Chrome CodeMender found 140 unknown
Chromium vulnerabilities), exploitability (ExploitBench PLUS: 33 of 52 Chrome JS-engine bugs
lead to code execution, 63.5% vs 7.7% for Gemini 4 Neon), penetration testing (WebExploitBench
v1.2: 65.9% found vs 51.3% for Neon) and patching (CWE-Bench v2: 77.1% pass@1). Three new
training areas cover reverse engineering (SRE-Bench 99.2%), security operations (85.2% on real
customer alerts; 79.9% on simulated incident root cause), and AI red teaming (65.3% of attempts
made other AI systems follow hidden instructions in untrusted content). A separate claim is
0.3% attack success at 15 attempts on Gray Swan Indirect Prompt Injection 2.0.

The benchmark shape is useful beyond Titanium. It separates finding a bug from proving it is
exploitable, from finding a usable patch, from defending an AI system under attack. All figures
are vendor-reported. `[TENTATIVE]` The model is restricted to critical infrastructure operators,
allied governments and authorized testers. API list price is $6 per 1M input tokens and $30 per
1M output tokens.
