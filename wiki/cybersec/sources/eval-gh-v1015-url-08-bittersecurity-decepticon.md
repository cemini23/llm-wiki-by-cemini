---
title: "eval v10.15 URL 8 — BitterSecurity/Decepticon (autonomous red-team orchestration)"
type: source
related:
  - concepts/local-abliterated-llm-pentest-stack.md
  - entities/decepticon.md
  - concepts/agent-vm-sandboxing.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | BitterSecurity/Decepticon |
| Source type | URL — GitHub repository |
| URL | https://github.com/BitterSecurity/Decepticon |
| License | Apache-2.0 as stated by the eval. `[NEEDS VERIFICATION 2026-12-06]` — Phase-0 has not read the LICENSE file |
| Stars / commits / issues | 7.5k–7.7k stars, 1.5k forks / active; last commit within 12 hours of the December 2026 snapshot; releases through v2.2.2 on 2026-10-27 / 350 open issues |
| Tier | Extract |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — a section inside that document, not a separate file |
| Evaluated | 2026-12-06 (eval v10.15) |

## Narrative

### What it is

An autonomous red-team agent orchestrator. The implementation is Python with LangGraph. It deploys as a multi-container Docker Compose stack.

Release SBOMs cover eight container images: Kali sandbox, c2-sliver, langgraph, litellm, cli, web, rea and skillogy.

Stated design elements, as reported by the eval:

- A tier-based, credentials-aware fallback router. It supports local Ollama, OpenRouter, Anthropic, OpenAI and Gemini.
- 16 kill-chain specialist agents, each with a fresh per-objective context window.
- Persistent tmux session management with automatic interactive prompt detection for `msfconsole`, `sliver-client` and `evil-winrm`.
- An enforced read-only Rules of Engagement (RoE) contract, keyed to an exact root URL scope.

`[NEEDS VERIFICATION 2026-12-06]` — the dual-network design (sandbox-net separated from decepticon-net) comes from the eval text. Phase-0 has not read the Compose files to confirm it.

### Why the eval grades it Extract

This is the only cybersec-side Extract winner in the batch. It beats four concrete gaps in the shipped local-abliterated-lab planner + executor.

The eval stages clean-room extraction of five patterns. Do not deploy the 8-container stack.

1. **Persistent tmux interactive-shell prompt-detection controller.** Stateful offensive tools print prompts that a plain pipe reader cannot parse. A detector that recognises `msfconsole`, `sliver-client` and `evil-winrm` prompts turns a fragile command pipe into a reliable driver.
2. **Dual-network Kali sandbox isolation.** The orchestrator runs on `decepticon-net`. The Kali execution container runs on `sandbox-net`. The two networks are separate, so a compromised target or tool does not share a network path with the orchestrator. `[NEEDS VERIFICATION 2026-12-06]`
3. **Strict read-only RoE and scope-invalidation contract.** The contract binds execution to an exact root URL. A scope change invalidates approval rather than inheriting it. This is the property our harness needs most: scope lives in the harness, not in the prompt.
4. **Fresh per-objective context scoping.** Each objective starts with a clean context window. This limits both context bleed and stale assumptions across kill-chain phases.
5. **Target-output ChatML special-token neutralization.** Target output is untrusted text. Unescaped ChatML role tokens in that text can forge a role boundary. The eval cites CVE-2026-61732 as the defect class, fixed by a sanitization patch. `[NEEDS VERIFICATION 2026-12-06]` — the CVE record and the patch commit have not been checked.

The extracted pieces belong in @concepts/local-abliterated-llm-pentest-stack.md. The network separation pattern belongs with @concepts/agent-vm-sandboxing.md.

### Constraint (binding, not a suggestion)

Extraction is bound to two limits. Both are hard.

- **Authorized owned-lab scope only.** Use the patterns against owned targets with written scope. Do not point them at public bounty programs or third-party systems.
- **Local inference only.** Strip cloud OAuth and hosted SaaS references during extraction. The model endpoint must be local.

The constraint follows the ethics floor in the host concept page. Refusal removal is not authorization. An extracted executor is not authorization either.

### Security cautions

- Trending offensive repositories attract typosquat forks and malicious pull requests. Clone from the canonical `BitterSecurity` organisation only.
- The eval records that versions below 1.1.17 carried CVE-2026-61732: role-boundary forgery through unescaped ChatML tokens in crawled target output. `[NEEDS VERIFICATION 2026-12-06]`
- Do not run the orchestrator with cloud provider keys. The eval names key and prompt leakage as the reason for clean-room extraction instead of deployment.

### Relation to the existing entity page

This wiki already holds @entities/decepticon.md. That page records an earlier K45 v3 evaluation at 3.7k stars. This page records the v10.15 re-evaluation at 7.5k–7.7k stars, and the change from "extract LangGraph topology" to a five-pattern Extract. The two pages describe the same project at different dates.

### Implementation notes

- Licence and local-first gate: PASS_PERMISSIVE as stated (Apache-2.0), pending direct verification.
- Business risk: strict authorized-scope-only ban applies. Supply-chain risk on a trending offensive repository.
- [NEEDS VERIFICATION 2026-12-06]: the Apache-2.0 LICENSE file; the `sandbox-net` / `decepticon-net` Compose isolation; the CVE-2026-61732 record and fix commit `79ee2aaf22f4c36a5b1968f6ca3f8086b6e35b67`; the tmux prompt-detection module. **Phase-0 has not run.**
- Next step before any extraction: run a Phase-0 audit of the tmux prompt-detection module and the sanitization commit.

### Routing

Cross-wiki routing: Cybersec wiki primary. Active project routing: local-abliterated-lab. Brief action: MERGE_INTO_PROJECT_ROLLUP (`local-abliterated-lab-upgrade-queue.md`).

### Phase-0 result — 2026-12-06, PASS

| Check | Result |
|---|---|
| LICENSE file | **Apache-2.0 confirmed** via the GitHub API licence field, not only the eval text |
| Transitive licences | `uv.lock` scan finds **zero** GPL / AGPL / SSPL / ODbL entries |
| Local-first | Python; the repository requires no account. Note the dependency list pulls internal `decepticon-*` packages plus standard tooling |
| ISDOW commercial drift | No SaaS backend and no billing loop in the repository |
| Parallel implementation | Nothing in the lab covers shell-prompt detection or RoE scope invalidation |

Maturity: 7,753 stars, last push 2026-12-06, 13 open issues — active, not abandoned.

**Still unverified, and each one matters before extraction:**

- the dual-network isolation design `[NEEDS VERIFICATION 2026-12-06]` — read the Compose files, do not take the shape on trust
- the tmux prompt-detection module `[NEEDS VERIFICATION 2026-12-06]` — audit before copying, since it is the piece being taken
- the CVE-2026-61732 reference and its fix commit `[NEEDS VERIFICATION 2026-12-06]`

**Constraint.** Extract only, authorized owned-lab scope, local inference only. Do not deploy the orchestrator and do not point it at a target that is not owned.

## Snippets

> "clean-room extract persistent tmux interactive-shell prompt-detection controller, dual-network Kali sandbox isolation (sandbox-net vs decepticon-net), strict read-only RoE/scope-invalidation contract, fresh per-objective context scoping, and target-output ChatML special-token neutralization (CVE-2026-61732 mitigation), strictly bound to local inference and authorized owned-lab scope." [Source: eval v10.15 URL 8, retrieved 2026-12-06]

> "Because blindly deploying a trending multi-container offensive repo introduces supply-chain risk and cloud-provider key/prompt leakage, clean-room Extract (not raw Integrate) is the optimal, anti-bloat play under our authorized-scope-only hard ban." [Source: eval v10.15 URL 8, retrieved 2026-12-06]
