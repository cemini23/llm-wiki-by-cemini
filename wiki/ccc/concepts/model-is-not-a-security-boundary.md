---
title: "Containing the Autonomous Operator: A Defense-in-Depth Framework and Reference Architecture for Securing AI Agents on Kubernetes (CCC K421)"
type: concept
tags: [concept, k421]
keywords: [2610.02861, k421]
related:
  - sources/arxiv-containing-autonomous-operator-k8s-agent-security-2610.02861.md
  - concepts/phase1-adopt-wire.md
  - briefs/2026-10-05_ccc-k421-k425-sip-ready.md
  - sources/newsletter-rss-pragmatic-engineer-2026-11-12-the-pulse-what-can-we-learn-from-the-railway-hac.md
  - concepts/unintended-agent-communication-shared-resources.md
  - sources/arxiv-working-alone-unintended-agent-communication-2612.06991.md
  - sources/newsletter-rss-pragmatic-engineer-2026-12-09-building-a-bare-metal-cloud-provider-with-48-peo.md
  - entities/tools/railway.md
maturity: draft
wire_status: policy_wired
wire_target: ".cursor/rules/cemini-phase1-policy-wires.mdc"
created: 2026-10-05
updated: 2026-12-10
---

## Relations

- `@sources/arxiv-containing-autonomous-operator-k8s-agent-security-2610.02861.md`
- `@concepts/phase1-adopt-wire.md`
- `@briefs/2026-10-05_ccc-k421-k425-sip-ready.md`

## Raw Concept

K421: ADOPT principle; cybersec-primary — arXiv 2610.02861.

## Narrative

**Containing the Autonomous Operator — agent safety as an infrastructure problem.** The thesis is one sentence and everything follows from it: **the model is not a security boundary.** Alignment, system prompts, and input classifiers lower the probability of misbehavior but guarantee nothing, and their failure modes are adversarially discoverable. So an agent that operates a Kubernetes cluster must be secured the way multi-tenant platform security is secured — **assume the workload is hostile and constrain what it can reach, do, and exfiltrate.** The paper names what breaks: agents **collapse the data/control separation** that cloud-native security rests on, because content the agent merely *reads* — a log line, a ticket field, an annotation, a third-party MCP tool description — can redirect what it *does*. Its central design rule is to **break the combination of untrusted input, sensitive access, and external egress**; each alone is survivable, the three together are not. The framework is seven layers mapped onto native Kubernetes controls: workload identity, RBAC plus `ValidatingAdmissionPolicy`, gVisor/Kata sandboxing, **FQDN-aware egress policy**, an **agent/MCP gateway applying policy-as-code over tool arguments**, and eBPF runtime enforcement. **CCC relevance:** this is the infrastructure-side statement of the same principle CCC holds at the harness level — *gate the tool step, enforcement is external and fail-closed, model self-arbitration is not a boundary* (`cemini-invariants.mdc`). Pairs K402 MCP error surfaces / K403 Tracekit / K395 approval laundering / `@concepts/schema-bound-mcp-tool-surface.md` / `@concepts/untrusted-model-delegation-governance.md`. **Routing: cybersec-primary** — brief written to `@cybersecurity-wiki/`; CCC keeps the tool-boundary-mediation principle. No repo, no measured results (the paper reports a threat–control matrix and four attack walkthroughs, explicitly no attack-success or overhead figures). Runtime **`wont_wire`**; concept **`policy_wired`**.

## Snippets

> "See source page for arXiv 2610.02861 locators." [Source: CCC K421 synthesis]
