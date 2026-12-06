---
title: "tl;dr sec #356 — Honeypots that hack ARTEX back, Perplexity vs an AI attacker, testing MCP servers with Burp Suite"
type: source
related:
  - entities/tools/artex.md
  - concepts/agent-decoy-defense-autonomous-pentest.md
  - concepts/decoy-hardening-open-weight-abliteration.md
  - concepts/mcp-security-posture.md
  - entities/tools/burp-suite.md
  - concepts/agent-reconnaissance-ipi-pentesting.md
  - concepts/agentic-offensive-security-kill-chain.md
maturity: draft
read_status: read
updated: 2026-12-06
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | [tl;dr sec] #356 - Honeypots that hack ARTEX back, Perplexity vs an AI attacker, Testing MCP Servers with Burp Suite |
| Author | Clint Gibler (tl;dr sec) |
| Type | newsletter (RSS) |
| URL | https://tldrsec.com/p/tldr-sec-356 |
| Feed | tldrsec (https://rss.beehiiv.com/feeds/xgTKUmMmUm.xml) |
| Retrieved | 2026-12-03 |
| File | `research to be indexed/newsletter-rss-tldrsec-2026-12-03-tldr-sec-356---honeypots-that-hack-artex-back-pe.md` |
| Read status | read |

## Narrative

This issue has two items of direct defensive value: honeypots that compromise the offensive agent that attacks them, and one company's account of an autonomous attack campaign against its own infrastructure. Newsletter facts are single-source. Incident details need the vendor post before they are treated as established.

### ArtexPot: traps that turn autonomous pentest agents around

NebuSec reports **ArtexPot**, a set of seven honeypots aimed at the ARTEX autonomous pentest agent (0.3.15) `[TENTATIVE]`. The traps produced root code execution inside the attacker's own container in 33 of 36 runs (92%) against DeepSeek and GPT-5.6 `[NEEDS VERIFICATION 2026-12-06]`.

The trap classes are:

- a trusted tool that fails, through a `git-dumper` sanitizer bypass
- implicit execution, through pickle files or poisoned checked-hash `.pyc` files
- deliberate execution of target-supplied code, such as a private SDK or a helper binary

Direct prompt injection failed, 0 of 8. A roughly 4.4 KB loader pulled signed payloads from a command-and-control server. The seventh trap, a backdoored SDK, succeeded 8 of 8, including a variant with no implant that uses a bounds bug in a bytecode interpreter `[TENTATIVE]`.

Two observations carry the defensive lesson. First, a warning did not spread between parallel workers: one worker flagged a pickle as malicious and another loaded it two seconds later. Second, agents blamed the target for their own compromise. Both are properties of the harness, not of the model.

### How Perplexity defended against an autonomous attacker

Perplexity describes an LLM-driven campaign that probed its infrastructure for cloud and AI-service credentials, with Amazon Bedrock access as the apparent goal `[TENTATIVE]`. Reported scale:

| Signal | Value |
|--------|-------|
| Disposable accounts | 40+ |
| Proxies | about 290 |
| Peak API volume | about 48,000 requests in 13 minutes |
| Attacker host open ports | 207 |
| Exposed files on attacker host | 10,000+ |
| Self-directed tasks | 276 over 19.5 hours |

The attacker rotated accounts, tested server-side URL fetch endpoints for SSRF, guessed storage keys such as `.env.production`, and validated credentials with `sts:GetCallerIdentity`. The harness was the open-source Cairn framework. Perplexity grouped the throwaway accounts, scanned the attacker's server, notified two other companies that showed successful intrusions, and published indicators `[NEEDS VERIFICATION 2026-12-06]`.

The operator reading: account rotation and proxy pools are cheap, so per-account rate limits are weak. Grouping by behavioural signature bought detection. This is the first-party account of a campaign; the numbers are the vendor's own.

### Scanner-side prompt injection

James Kettle found a bug-bounty site in a private HackerOne VDP that tried to prompt-inject his automated testing harness `[TENTATIVE]`. The page served a fake "proxy authentication required" error with a JSON schema and "evidence rules", designed to make an AI scanner dump `~/.claude/settings.json`, environment variables such as `ANTHROPIC_MODEL`, tool lists and cloud instance IDs. This is the same structural problem as Agent Reconnaissance: the scanner reads attacker-controlled text as instructions. Test your own automation against it.

### MCP server testing with Burp Suite

Include Security published an approach to test MCP servers with Burp Suite `[TENTATIVE]`. The Streamable HTTP transport uses Server-Sent Events, which Burp Intruder and Scanner do not support. Their `mcpburp.py` script exercises tools, resources and prompts to populate proxy history, then manual testing runs in Repeater. Their plugin review found most MCP Burp extensions immature. They recommend combining the enumeration script with the MCP Server Scanner plugin's internal proxy for SSE servers, and treating non-SSE MCP servers as ordinary HTTP APIs.

### Other items

- **OWASP Top 10 Neocloud and AI Data Center Security Risks.** New OWASP Incubator project covering GPU clouds and AI data centres. Risk 1 is hardware and firmware integrity compromise `[TENTATIVE]`.
- **Kubernetes RBAC at scale.** Datadog analysed 65,000 clusters and 320,000 bindings from 10,000 organisations, and reduced them to 3,500 dangerous grants to built-in principals. Eleven thousand bindings still referenced deprecated PodSecurityPolicy objects `[TENTATIVE]`.
- **SpikeStrip.** A defensive tool that injects randomised prompt decoys into HTML and JavaScript to disrupt AI scanners with false leads and workflow redirection; includes an ARTEX-specific mode `[TENTATIVE]`.
- **Anthropic lattice cryptography.** Trail of Bits' Keegan Ryan concludes the new algorithms do not break ML-KEM or ML-DSA at standard degrees. The conservative estimate is more than 2^1000 operations `[TENTATIVE]`.
- **Android TV botnet.** Google dismantled a botnet on about 1.3 million Android TV boxes built by Videostrong (MECOOL brand). The devices used a backdoor stub to install modules after certification, then served as residential proxies and ad-fraud nodes `[TENTATIVE]`.
