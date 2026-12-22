---
title: "tl;dr sec — [tl;dr sec] #358 - Dynamic Weird Machine Programming, AWS re:Invent Security Talks, AI for Security Improvements at Scale (2026-12-17)"
type: source
related:
  - concepts/agentic-offensive-security-kill-chain.md
  - concepts/llm-vulnerability-discovery.md
  - concepts/soc-operations.md
  - concepts/mcp-security-posture.md
  - concepts/ai-for-cybersecurity.md
updated: 2026-12-22
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/cybersec/newsletter-rss-tldrsec-2026-12-17-tldr-sec-358---dynamic-weird-machine-programming.md
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | [tl;dr sec] #358 - Dynamic Weird Machine Programming, AWS re:Invent Security Talks, AI for Security Improvements at Scale |
| Author / Publisher | Clint Gibler — tl;dr sec (beehiiv RSS) |
| Type | RSS newsletter (free tier; full capture) |
| Published | 2026-12-17 |
| URL | https://tldrsec.com/p/tldr-sec-358 |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/newsletter-rss-tldrsec-2026-12-17-tldr-sec-358---dynamic-weird-machine-programming.md` |
| Read status | read |

## Narrative

Last issue of 2026. The opening note and the sponsor block are not security research. The security items below are newsletter summaries of linked posts. All counts and results are single-newsletter claims. `[TENTATIVE]`

### AppSec — dynamic weird machine programming

OpenAI's Dave Aitel introduces "dynamic weird machine programming": a reasoning model changes its payload and exploit technique for the live target, for example by acting on disclosed heap memory contents. Against an NGINX HTTP/2 vulnerability, GPT-6 Cyber reached code execution in every trial where a conventional exploit consistently failed. The thesis: the gap between "vulnerable" and "reliably exploitable" is shrinking, so per-target custom exploit work may no longer be a blocker. `[Source: newsletter-rss-tldrsec-2026-12-17-tldr-sec-358---dynamic-weird-machine-programming.md]`

Gibler co-wrote the post with Aitel and made its diagrams. Aitel has more posts planned.

### AppSec — Plaid's four-week agentic Code Yellow

Plaid ran an engineering-wide "Code Yellow" from Sept 25 to Oct 23 with frontier-model agents for code scanning, runtime testing, hypothesis-led testing, and exploratory testing. The first scans used at least 300 billion tokens for about $250,000. Agents found cross-team interaction issues, so the work was scoped by architecture and trust boundaries instead of repo boundaries. Tenets include giving agents architecture context, targeting security properties, and separating discovery from severity assessment. `[Source: newsletter-rss-tldrsec-2026-12-17-tldr-sec-358---dynamic-weird-machine-programming.md]`

### Cloud Security — AWS MadPot data on AI targets

A 12-month AWS MadPot honeypot review reports that internet-exposed AI systems (self-hosted inference servers, model gateways, MCP servers) are the fastest-growing target. `[TENTATIVE]`

| Claim | Value |
|-------|-------|
| Exploit attempts against known AI CVEs, Q1 to Q3 2026 | about 800% growth (680K to 6.2M) |
| Growth for other technologies | about 80% |
| AI-targeted exploits new to the data | more than 70% |
| Median time for an exploit to reach a new sensor | 19.5 hours (2024) to 107 minutes (2026) |

One decoy MCP server saw an attacker try to plant fake tool definitions with hidden instructions. A second MCP honeypot saw an apparently autonomous AI agent use a credential-stealing tool 348 ms after reading the tool list. It then made 94 actions in 12.7 minutes without a syntax error, including scheduled-job persistence, AWS resource enumeration, and five exfiltration attempts. `[Source: newsletter-rss-tldrsec-2026-12-17-tldr-sec-358---dynamic-weird-machine-programming.md]` The post lists five defensive steps: lock down AI services before launch, monitor AI use per identity, treat agent tools as untrusted and immutable, scan AI infrastructure, and use AI agents for defense.

### Blue Team — detection engineering and agentic SOC triage

- **McDonald's** (Matt Clemons): scaled detection engineering by building reliable systems instead of individual detections.
- **Elastic agentic SOC**: AI verdict accuracy rose from 60% to 92% through context enrichment, not a model change. Context includes rule investigation guides, Workday user risk data, and 30-day closure reasons. Three agents handle pattern finding, L1 investigation, and summary, with a feedback loop from past incorrect verdicts. Reported recommendations: use ES|QL queries for predictable lookups, prefer multiple agents over one agent with skills, and hand agents pre-fetched data. `[Source: newsletter-rss-tldrsec-2026-12-17-tldr-sec-358---dynamic-weird-machine-programming.md]`

### AI + Security — tooling and logic-bug research

- **intuit/NightFalcon**: agentic security review for Claude Code, Codex, and Cursor, with nine phases from attack-surface mapping to PoC testing.
- **Gemini Titanium**: new Gemini model; a 14.6 point pentesting gain over Gemini 4 Neon is reported.
- **Trail of Bits** (Fredrik Dahlgren): six months of AI agents built tooling from scratch for the Miden zkVM in Miden Assembly (MASM). The set includes an LSP server, a decompiler, a static analysis engine, and a Lean formal model. The static analysis found 400+ type validation issues and one high-severity bug; the Lean work produced 95 machine-checked proofs and caught two subtle bugs.
- **Anthropic** (Fleischer, Matrosov, Carlini, Nasr): four LLM logic-bug approaches on 21 historical bugs (SQLite, zstd, brotli, image-png) and new 0-days. In the blind setting, Claude Mythos 5 plain agentic code review found 11 of 21 bugs and informal correctness proofs found 8. LLM-generated fuzzing asserts and LLM-driven symbolic execution found none. Reported 0-days include a Caliptra ROM TOCTOU, a macOS DesktopServicesHelper privilege escalation, Rust compiler type-safety bugs, and 100+ eBPF verifier soundness bugs. Gibler notes possible training-data contamination and questions the grading rule. `[Source: newsletter-rss-tldrsec-2026-12-17-tldr-sec-358---dynamic-weird-machine-programming.md]`

### Sponsor items and other notes

TruffleHog's Secrets Revocation Program sponsor item reports 21,981 live keys on GitLab and Bitbucket; 81% still worked after six months. In October, issuers revoked verified keys directly. The AWS re:Invent 2026 security playlist from Daniel Grzelak has 117 videos. The accessibility note covers OpenAI SkyDive, a computer-use method. The Misc links are not security material.

### Judgement

High relevance. The dynamic weird machine item is the strongest signal: it links to @concepts/agentic-offensive-security-kill-chain.md and widens @concepts/llm-vulnerability-discovery.md from bug finding to reliable exploitation. The MadPot MCP honeypot data fits @concepts/mcp-security-posture.md. The Elastic triage report fits @concepts/soc-operations.md.

## Snippets

> "In tests against an NGINX HTTP/2 vulnerability, GPT‑6 Cyber achieved code execution in every trial under conditions where a conventional exploit consistently failed." [Source: newsletter-rss-tldrsec-2026-12-17-tldr-sec-358---dynamic-weird-machine-programming.md]

> "Dave argues that the gap between "vulnerable" and "reliably exploitable" is shrinking" [Source: newsletter-rss-tldrsec-2026-12-17-tldr-sec-358---dynamic-weird-machine-programming.md]

> "exploit attempts against known AI CVEs growing about 800% from Q1 to Q3 2026 (680K to 6.2M) versus about 80% for other technologies." [Source: newsletter-rss-tldrsec-2026-12-17-tldr-sec-358---dynamic-weird-machine-programming.md]

> "an apparently autonomous AI agent identified and used a credential-stealing tool within 348 ms of reading the tool list" [Source: newsletter-rss-tldrsec-2026-12-17-tldr-sec-358---dynamic-weird-machine-programming.md]

## Dead Ends

None. The capture is complete for the free RSS tier.
