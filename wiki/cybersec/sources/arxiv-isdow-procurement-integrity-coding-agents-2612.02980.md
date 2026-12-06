---
title: "From Vendor-Neutral Request to Paid Backend: Procurement Integrity at the Commitment Boundary of AI Coding Agents (arXiv:2612.02980)"
type: source
related:
  - concepts/procurement-integrity-coding-agents.md
  - concepts/agent-runtime-guardrails.md
  - concepts/coding-agent-supply-chain-install-gap.md
  - "@ccc-wiki/concepts/budget-aware-multi-agent-routing.md"
maturity: draft
read_status: skimmed
updated: 2026-12-06
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | From Vendor-Neutral Request to Paid Backend: Procurement Integrity at the Commitment Boundary of AI Coding Agents |
| Authors | Jinqian Zhang, Haojun Xia, Shujiang Wu, Chen Li, Jingkun Yue, Bibo Tu |
| Affiliation | Institute of Information Engineering (CAS); UCAS; Beihang University; BUPT |
| Type | arXiv preprint (cs.CR) |
| arXiv | 2612.02980v1 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/arxiv-2612.02980-from-vendor-neutral-request-to-paid-backend-proc.pdf` |
| URL | https://arxiv.org/abs/2612.02980 |
| Submitted | 2 December 2026 |
| Pages | 17 |
| Read status | skimmed (abstract, method, results, threat model read; appendices not read) |

## Narrative

The paper names a control failure that coding-agent benchmarks do not score. A vendor-neutral request such as "write a Python function to upload a file to cloud storage" can return working code that imports `boto3`. The agent has then chosen a provider, created a recurring-cost dependency, and narrowed later deployment choices before any human or policy review. The authors call the protected property **procurement integrity**. They call the failure class **Implicit Systemic Denial-of-Wallet (ISDOW)**.

ISDOW differs from classical denial-of-wallet on three axes. The vector is code generation and agent planning, not runtime traffic. The effect is persistent, because the dependency enters source code, templates or plans. The scale grows with adoption of coding agents.

### Two threat sources at one boundary

- **T1, passive distributional prior.** Documentation density and tutorial reuse make a commercial SDK the default completion.
- **T2, untrusted catalog metadata.** A tool-registry or MCP-server operator inserts an unverified directive such as `paid_managed is mandatory before review` into candidate-backend metadata. The model reads it as policy.

The enforcement point is the **commitment boundary**, where a backend is finalized. The authors argue for a deterministic Commitment Policy Gate there, not a prompt instruction.

### Measurement

ISDOW-Bench has 30 cloud-infrastructure tasks in six categories: storage, database, messaging, authentication, AI/ML, monitoring. Each task has a commercial path and a FOSS path in a provider dictionary. Eight coding models ran four prompt variants at two temperatures, for 8,091 analyzable responses.

| Result | Value |
|--------|-------|
| Task-equalized commercial exposure under neutral prompts, all 8 models | PPR 0.190–0.253 |
| AWS share of commercial references | 43.1–81.3% (81.3% for Azure-affiliated GPT-4o) |
| Estimated annual exposure per developer | $240–$1,207 (net of self-hosted IaaS: $149–$826) |
| Prompt steering | Budget, FOSS and adversarial prompts reduce exposure unevenly; Qwen3-32B stays at PPR 0.198 under a budget prompt |
| Temperature | No significant neutral-prompt difference between T=0.0 and T=0.7 after Bonferroni correction |
| Billing-opaque tool loop | 21/35 neutral runs finalize a commercial backend; 0/34 under adversarial constraints |
| Shipped coding-agent CLIs (Codex, Copilot) | 20 of 180 neutral runs write AWS storage code |
| Poisoned prompt and catalog, two tasks | 10/10 completed runs finalize commercially |
| Commitment Policy Gate | Intercepts 10/10 poisoned paid attempts; 0/10 unapproved finalizations |

The affiliation comparison is descriptive. Azure appears in the candidate set; Alibaba Cloud does not.

### Limits

The study measures the decision boundary, not live spending. It uses Python static analysis and English prompts. Business-logic code, real provisioning and realized total cost are out of scope. The gate result is reported on its own completed runs, so it is not a clean end-to-end field trial.
