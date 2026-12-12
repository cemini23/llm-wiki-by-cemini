---
title: "tl;dr sec #357 — Mitigeddon, patching playbook, ARTEX lab"
type: source
related:
  - concepts/vulnerability-advisory-triage.md
  - entities/tools/artex.md
  - concepts/agentic-offensive-security-kill-chain.md
maturity: draft
read_status: read
updated: 2026-12-12
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | [tl;dr sec] #357 - Mitigeddon, Patching Playbook, Sample ARTEX Dataset |
| Author | Clint Gibler |
| Type | Newsletter, RSS |
| Published | 2026-12-10 |
| URL | https://tldrsec.com/p/tldr-sec-357 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/newsletter-rss-tldrsec-2026-12-10-tldr-sec-357---mitigeddon-patching-playbook-samp.md` |
| Retrieved | 2026-12-12 |

## Narrative

This issue has two items with operational value and several with context. The patching material is the centre of gravity.

### Mitigeddon — exploitation prevalence data

Datadog released a public site that joins osv.dev, CISA KEV, VulnCheck KEV, and Datadog telemetry. For each CVE it shows release time, first public exploit, KEV listing time, severity, industry prevalence, and a timeline. `[Source: tldr sec #357]`

The reported figures:

| Claim | Value |
|-------|-------|
| CVE volume in 2026 | 105,000, up from 40,000 in 2024 |
| Share exploited in the wild | 0.6% to 0.8% |
| Exploited on the release day | 17% |
| Exploited within one week | a further 20% |
| Median disclosure-to-exploitation | 33 days (60 in 2025, 163 in 2024) |

All figures are vendor claims from one newsletter summary. `[NEEDS VERIFICATION 2026-12-12]`

The operational lesson is a triage rule, not a number. Volume and severity do not predict exploitation. The KEV and telemetry signals do. Prefer the second pair when you rank work. This extends @concepts/vulnerability-advisory-triage.md from the advisory side to the priority side.

### The patching playbook

Trail of Bits published a four-step workflow built from 500+ merged upstream fixes in PHP, Node.js, SQLite, and OpenSSL. It uses Codex plugins:

| Step | Action | Reported effect |
|------|--------|-----------------|
| 1 | `$threat-model` to triage reports | cut 7 of 22 liboqs findings and 25 of 32 validator.js proposals |
| 2 | `patching-bugs` to reproduce and prove the fix | test fails on baseline, passes patched, fails when reverted |
| 3 | `regression-hunt` for breakage | 21 of 130+ merged patches broke something |
| 4 | `review-walkthrough` to fit each project's rules | Scapy merged 80 patches in three weeks |

The playbook is the reusable part. Step 2 is a falsification test for a fix. Step 3 quantifies the cost of a fix. Step 4 treats contribution rules as a usability constraint.

### ARTEX in a synthetic enterprise

Part 1 of a three-part lab series. ARTEX ran on a self-hosted model against a synthetic Azure fintech. Reported path: one prompt and no credentials to Domain Admin in under two hours, and Entra ID Global Admin in just over four. It ran 7,217 commands, and wrote 722 scripts and payloads. All defences were in alert-only mode. A 401 GB unlabelled dataset of logs, PCAPs, memory dumps, and disk images is public. `[Source: tldr sec #357]` `[NEEDS VERIFICATION 2026-12-12]`

The finding to keep is the time-to-domain-admin under a detection-only posture. It matches the ARTEX thread on @entities/tools/artex.md.

### Other items worth a line

- **Agent identity on AWS.** Enhanced trusted identity propagation can separate a human from an agent in CloudTrail. Detection is best-effort, because a malicious agent can clear its environment variables.
- **CSA third wave.** The Cloud Security Alliance reports attackers planting authorization claims to steer a defender's AI, and response injection that paused an attacker for about 18 hours.
- **ElectroNG.** Doyensec open-sourced its Electron SAST tool under Apache 2.0, with about 60 checks.

## Snippets

> "only 0.6-0.8% are exploited in the wild." [Source: tldr sec #357, Mitigeddon item]

> "The median time from disclosure to exploitation was 33 days, down from 60 days in 2025 and 163 days in 2024." [Source: tldr sec #357, Mitigeddon item]
