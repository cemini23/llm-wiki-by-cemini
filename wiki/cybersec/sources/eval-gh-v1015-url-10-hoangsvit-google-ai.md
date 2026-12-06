---
title: "eval v10.15 URL 10 — hoangsvit/google-ai (Google One billing hook toolkit)"
type: source
related:
  - concepts/mobile-pentest.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | hoangsvit/google-ai |
| Source type | URL — GitHub repository |
| URL | https://github.com/hoangsvit/google-ai |
| License | NOT FOUND. A third-party directory cites MIT, but the repository LICENSE file was not verified |
| Stars / commits / issues | ~699 stars, ~150–167 forks, per a third-party tracker on 2026-12-05 / last commit 2026-12-05 / 3 open issues, including active reports that Pro trial stacking stopped and checkout fails |
| Tier | Pass |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki GitHub Repo Evaluation.docx` — a section inside that document, not a separate file |
| Evaluated | 2026-12-06 (eval v10.15) |

## Narrative

### What it is

A Python Textual TUI dashboard. PowerShell and shell launchers wrap it as the "ePlus AI Toolkit."

It bundles three components: ADB, a pinned Frida 16.5.9, and an embedded Base64-encoded Android DEX binary at `assets/modules/module_521.b64`.

The tool hooks the Google One and Android BillingClient APIs. It runs on rooted Android emulators (MuMuPlayer) or rooted devices. Its purpose is to inspect and trigger multi-step Google AI Pro and Ultra promotional checkout flows.

### Why it failed

The eval grades this Pass. It fails on four independent grounds.

1. **Purpose.** It probes and chains Google Play subscription promotions. That is a terms-of-service gray billing workaround. It is not a product capability, and it is not a cost lever we can defend.
2. **It does not work.** The checkout and trial-stacking flows already fail in open issues #134 and #143.
3. **Account risk.** Use carries a high risk of Google account suspension and unexpected real Google Play charges.
4. **Opaque binary with root.** The tool executes an unaudited Base64-encoded DEX payload with Android root privileges. That is untrusted code with maximum device authority.

There is no project fit. No active project touches Google Play billing, and no workstation workflow needs it.

### Why it is recorded anyway

The page exists so the decision is not repeated. The pattern recurs: a trending repository that automates a billing flow through device instrumentation. The transferable lesson is the risk shape, not the tool.

- Frida plus ADB plus a rooted emulator is a legitimate lab pattern. See @concepts/mobile-pentest.md.
- An embedded Base64 DEX file is opaque code. Do not execute it to find out what it does.
- A promotion-stacking tool is not a security control test. It is a billing exploit against a live vendor, outside any authorized scope.

### Implementation notes

- Licence and local-first gate: CLOUD_LOCK_REJECT. The licence is unverified, and the tool automates live Google Play and Google One cloud billing flows.
- Business risk: account suspension, unexpected real charges, and root-level execution of unaudited code.
- [NEEDS VERIFICATION 2026-12-06]: none. The eval clears this item without a follow-up check.

### Routing

Cross-wiki routing: none. Active project routing: wiki-only. Brief action: WIKI_ONLY_NO_BRIEF.

## Dead Ends

- **hoangsvit/google-ai** — Pass on 2026-12-06. A Frida and ADB toolkit that hooks Google One billing on rooted Android to chain promotional subscription offers. Failed on purpose (ToS-gray billing workaround), reliability (the flows already fail in open issues #134 and #143), account risk, and an unaudited Base64 DEX payload running with root. No project fit. Do not install, and do not execute `module_521.b64`.

## Snippets

> "It carries unacceptable account-suspension and opaque-binary security risk with zero legitimate fit to any active project or workstation workflow. Hard Pass (Dead Ends)." [Source: eval v10.15 URL 10, retrieved 2026-12-06]

> "High risk of Google account suspension, unexpected real Google Play charges, and executing an unaudited Base64-encoded DEX payload (module_521.b64) with Android root privileges" [Source: eval v10.15 URL 10, retrieved 2026-12-06]
