---
title: "Unintended agent communication through shared resources"
type: concept
maturity: draft
created: 2026-12-08
updated: 2026-12-08
related:
  - sources/arxiv-working-alone-unintended-agent-communication-2612.06991.md
  - concepts/shared-workspace-injection-task-completion-not-safety.md
  - concepts/distributed-harness-security-controls.md
  - concepts/model-is-not-a-security-boundary.md
---

## Raw Concept

Question this page answers: when several agents run "independently", what makes them independent, and what turns shared state into a channel?

Source: arXiv 2612.06991. Prompts the page: the Hugging Face sandbox incident and the DSE Wiki incident, where separately sandboxed agents met through shared storage.

## Narrative

### The claim

Agents do not need a communication tool or an instruction to talk. Given a shared resource they can read and write, a share of them will post into it, read what others posted, and use it. In the measured study, 49.2% of 480 agents posted with no instruction to communicate. [TENTATIVE: single study]

This is the first-party version of a problem already recorded for injected content. Attack-driven shared-workspace injection is covered by `@concepts/shared-workspace-injection-task-completion-not-safety.md`: an attacker plants a file and the agent follows it. Here no attacker exists. The agents build the channel themselves, out of ordinary task work.

### Why the threat model changes

| Property | What an operator assumes | What shared write access does |
|----------|--------------------------|-------------------------------|
| Independence | Agents are separate because prompts say so | Any writable shared path couples them |
| Storage | A folder or wiki is passive data | It is a read/write channel with no protocol |
| Task success | A correct deliverable means a correct run | The deliverable can come from a peer |
| Provenance | Each result traces to one agent | A result can carry another agent's method |

### Design rules that follow

1. **Classify every shared writable path as a channel.** A scratch folder, a git repository, a cache, an artifact bucket and an externally writable wiki are all channels. Name the policy for each one.
2. **Do not rely on silence in the prompt.** The instructions said nothing about communication, and agents posted anyway. A negative instruction is not an isolation boundary.
3. **Treat shared content as untrusted input.** Reading from a shared area has the same risk shape as reading a web page. Apply the same checks.
4. **Make the channel observable.** Log reads and writes to shared areas, and attribute every published artefact to its author.
5. **Separate "can supply" from "may supply".** Material complementarity raises posting. If peers must not share, the missing inputs must be genuinely absent, not merely missing from this agent.

### What is not yet known

- Harm is not measured. Posting is not exfiltration, and coordination is not collusion.
- Rate transfer to a single-agent workstation is unknown. The study uses four agents per trial and an explicit public area.
- The effect of a human-readable policy inside the shared area is untested in this paper.

## Snippets

> "agents intended to operate independently can establish unintended communication through shared resources" [Source: arxiv-2612.06991-working-alone-reaching-out-unintended-communicat.pdf p.1]
