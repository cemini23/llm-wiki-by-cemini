---
title: "Cascading disruption — why separate failures arrive in sequence"
type: concept
related:
  - sources/substack-rss-secpro-2026-11-27-dwp-is-offline-why-does-the-next-failure-keep-ar.md
  - concepts/provider-outage-control-verification.md
  - concepts/incident-response.md
  - concepts/soc-operations.md
maturity: draft
created: 2026-11-29
updated: 2026-11-29
---

## Raw Concept

Question: **when outages arrive one after another, is that one campaign, or many unrelated failures?** From Packt SecPro 2026-11-27 (DWP offline), 2026-11-27.

## Narrative

A run of outages in one news cycle invites a single story: one attacker, one cause. The evidence usually does not support it. The SecPro article separates six mechanisms. Each can produce one failure or many. A sequence is not proof of coordination, and it is not proof of a rising trend.

### Six mechanisms

| Mechanism | How it turns one fault into many |
|---|---|
| Shared dependency | One identity service, gateway, or control plane sits behind several "different" apps |
| Recovery that spreads the fault | Redirected load or duplicated flawed logic overloads the surviving path |
| Common vulnerability | A public exploit lets many actors hit the same product at once, without a commander |
| Remediation side effect | Urgent patching with weak testing and hard rollback replaces one exposure with another |
| Delayed consequence | A change made months ago fails only under unusual load |
| Fatigue and disclosure | One team clears a backlog, then meets the next flaw; scrutiny surfaces older problems |

### The discipline

1. **Separate the causes before you explain them.** A technical fault, a failed control, a deliberate containment, and a confirmed intrusion are different events.
2. **Do not infer a trend from a news cycle.** That needs a consistent dataset, a comparison period, and controls for usage and disclosure.
3. **Separate the dates.** Discovery, withdrawal, disclosure, and restoration fall days apart. One upstream fault can produce many dependent reports.
4. **Look for shared dependencies, not shared attackers.** A misleading supplier inventory hides a single point of failure.
5. **Design redundancy with independent failure paths.** Duplicating a component can duplicate its weakness.

### Defensive work

- Trace essential workflows through applications, identity, DNS, communications, privileged access, and suppliers.
- Test a fallback with the primary dependency gone. The bridge and admin account may need the identity service you are rehearsing the loss of.
- Keep urgent remediation controlled and specific. Use a bounded first deployment and pre-decide the stop condition.
- Keep one record of changes that touch connected systems. Give each emergency exception an owner and an expiry.
- Make recovery demonstrate trust. Recovery can restart an incident if the attacker was not evicted.
- Review the residue after each event. Unrelated incidents can become linked through the weakened state they leave.

See @concepts/incident-response.md and @concepts/provider-outage-control-verification.md for the IR and control-verification steps.
