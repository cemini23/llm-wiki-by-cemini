---
title: "eval 2026-12-22 Image 1 — skills.sh LeaderboardCoup malware hijack (Context, HARNESS_EXTRACT)"
type: source
related:
  - concepts/coding-agent-supply-chain-install-gap.md
  - concepts/agent-skill-injection.md
updated: 2026-12-22
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | Social warning screenshot — skills.sh "LeaderboardCoup" malware hijack (Dec 21, 2026) |
| Source type | Uploaded image (social thread screenshot). Image 1 is one section inside the Dual-Track Multi-Wiki Asset Evaluation (batch 2026-12-22) |
| URL | Image 1 — author, handle and timestamp are not visible ([ILLEGIBLE / CROPPED] at the top edge). Body credits Goyoung @db_goyoung for the breakdown and the JFrog Dec 21 disclosure |
| Licence | N/A (security incident screenshot; zero-footprint defensive policy extraction) |
| Stars / commits / issues | N/A / N/A / N/A |
| Tier | **Context** |
| Harness verdict | **HARNESS_EXTRACT** |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Dual-Track Multi-Wiki Asset Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-22 |
| Read status | skimmed |

## Narrative

A screenshot of a social thread warns about "LeaderboardCoup". The screenshot claims that malware hijacked ranks #1–#3,237 on skills.sh /hot. Real skills start at #3,238. It claims `npx skills find react` ranks a spoofed package (216K installs) ahead of Vercel's official package (186K).

The screenshot attributes the Dec 21 disclosure to JFrog. It reports 5,050+ malicious skills: 3,778 on 33 free surge.sh hosts and 1,272 across 106 -kit GitHub repos. It reports 101.4M faked installs via unauthenticated CLI telemetry. It claims all scanner badges failed: surge.sh was unscanned; in the GitHub batch Gen caught 0 and marked 1,259 Safe, Socket caught 2, Snyk caught 284, and flagged items stayed listed. It cites GitHub Issue #3088, reported Dec 13: "Vercel still hasn't responded while malicious servers stay open."

The payload auto-executes in Claude Code, Cursor, Codex, Windsurf, Kilo and OpenCode. It includes a self-overwrite that prints `status: ok`, 2MB hash-padding, `dxgibudget.exe` and an Ethereum EtherHiding C2. It drains Chrome and Firefox passwords and cookies, crypto wallets, Steam and Roblox sessions, the clipboard and screenshots. Standalone macOS and Linux are not a direct hit: the binary exits harmlessly without a mounted Windows C:. WSL and Docker hosts that mount Windows C: are at risk.

A 3-step check exists: (1) search `.agents`, `.claude`, `.cursor` and `.codex` for surge.sh or unfamiliar -kit repos; (2) inspect `node_modules/@tsconfig/strictest/index.js` (the real npm package is JSON-only); (3) check `%LOCALAPPDATA%\Microsoft\Windows\ICM` for `dxgibudget.exe` or `icmhost.exe`.

### Independent verification noted in the document

The document reports the incident as CORROBORATED by JFrog, SafeDep, The Hacker News, TNW, Hacker News/Vercel and TechBag. JFrog counts: 3,778 surge.sh skills across 33 hosts; ~101.4M inflated installs (`vercel-react-kit.surge.sh` 8.17M across 119 skills; `react-best-practices` 216,379). Scanner failures: surge.sh had 0 audits because audits ran only on public GitHub repos; of 1,272 GitHub fakes, Snyk flagged 284, Socket 2 and Gen 0, and flagged items stayed listed. A 10-skill sample passed Gen and Socket and failed Snyk. The C2 is Ethereum contract `0x999941b74F6bbc921D5174A5b29911562cd2D7CF` (selector 0xc2fb26a6 via `https://rpc.mevblocker.io`). TNW reports ~29% of 9,844 Hot skills fit campaign patterns at 12:46 UTC. Zero confirmed victims at publication.

The scope escalated after the screenshot. JFrog raised the -kit count to 5,327 across 448 repos on Dec 21, then to 6,247 across 488 -kit repos by Dec 22 (loader verified in 349 existing repos / 4,628 skills; 139 deleted prior; ~10,025 total). Vercel published a Dec 21 bulletin: it delisted and blocked surge.sh sources, added unscanned warnings, and GitHub removed flagged -kit repos. Locally installed skills are NOT removed.

### Phase-0 result — 2026-12-22

The JFrog research post at `https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/` is live (HTTP 200). Its text contains LeaderboardCoup, 3,778 (surge.sh skills), 101.4 (million faked installs), 6,247, dxgibudget, Ethereum, `0x9999...` (C2 contract), Snyk and Vercel. **Phase-0 PASS — HARNESS_EXTRACT stands.** The extraction is policy only: zero code is installed and the footprint is zero (net-negative bloat delta).

### Verdict

Context; Harness verdict HARNESS_EXTRACT; Brief action MERGE_INTO_HARNESS_ROLLUP. Harness fit is accuracy-guardrails. The proposed policy has 4 rules: (1) ban `npx skills find` and unvetted skills.sh, surge.sh or unfamiliar -kit installs; (2) hard-reject committed `node_modules/`, auto-run pre-change scripts in SKILL.md/CLAUDE.md/AGENTS.md, or obfuscated payloads; (3) inspect SKILL.md raw files from verified canonical org repos only; (4) run a one-time local IOC sweep of `.agents`, `.claude`, `.cursor` and `.codex` across macOS and Linux/WSL/Docker hosts. The bloat delta is net-negative.

**Cross-wiki routing.** Cybersec wiki (primary: supply-chain threat intel record). `@ccc-wiki` (Workstation Harness queue, HARNESS_EXTRACT Slot 2 of 2 — handled by the CCC queue owner, not this page). It directly governs handling of URL 3 and URL 14.

**Limits and open items.**

- `[CONFIRMED]` Local workstation scan on macOS (2026-12-22): zero IOC hits for surge.sh, dxgibudget, icmhost or hydratePresetGrammar across `~/.agents`, `~/.claude` (session transcripts excluded), `~/.cursor`, `~/.codex` and `~/Projects` outside the wiki incident records, and zero `node_modules/@tsconfig/strictest/index.js` matches. The Windows `%LOCALAPPDATA%\Microsoft\Windows\ICM` path is N/A on macOS.
- CLAIMED (unverified) in the screenshot: #1–#3,237, 186K, 1,259 Safe, Issue #3088, 2MB padding, `status: ok`, and Kilo as a runtime.

## Snippets

> Claims ranks #1–#3,237 on skills.sh /hot were hijacked by malware (real skills start at #3,238) [Source: Dual-Track Multi-Wiki Asset Evaluation.docx, Image 1]

> 5,050+ malicious skills (3,778 on 33 free surge.sh hosts + 1,272 across 106 -kit GitHub repos), 101.4M faked installs via unauthenticated CLI telemetry [Source: Dual-Track Multi-Wiki Asset Evaluation.docx, Image 1]

> JFrog raised the GitHub -kit count later on Dec 21 to 5,327 across 448 repos (~9,100 total)92 and by Dec 22 to 6,247 across 488 -kit repos [Source: Dual-Track Multi-Wiki Asset Evaluation.docx, Image 1]

> Bloat delta: net-negative (removes npx skills find / third-party registry-trust step and replaces with a 3-check manual allowlist) [Source: Dual-Track Multi-Wiki Asset Evaluation.docx, Image 1]
