---
title: "The NemesIIS wave — ASP.NET code injection, three CVEs, one exposure question"
type: concept
related:
  - sources/substack-rss-secpro-2026-12-11-on-nemesiis.md
  - concepts/vulnerability-advisory-triage.md
  - concepts/incident-response.md
  - concepts/threat-hunting.md
  - sources/substack-rss-secpro-2026-12-18-nemesiis-when-the-exploit-moves-faster-than-the.md
maturity: draft
updated: 2026-12-22
---

## Raw Concept

The question this page answers: **how should a defender work a fast-moving critical IIS/ASP.NET vulnerability while the advisory picture is still changing?** Primary source: @sources/substack-rss-secpro-2026-12-11-on-nemesiis.md (Packt SecPro, 2026-12-11).

## Narrative

NemesIIS (CVE-2026-142748) is a code-injection flaw in classic ASP.NET dynamic compilation. It is unauthenticated and needs no user action. A successful request can run code in the application pool identity. Because the flaw sits in the compiler path, an ordinary input filter is not enough: the request can be valid at the edge and still reach the generator in a different form.

The wave is a case study in advisory speed. Microsoft's first advisory said exploitation was not detected. Responders reported exploitation the next day. A separate emergency IIS update followed on 10 December. An operator who took the first statement as settled lost reaction time.

### The three things not to merge

| Item | What it is | Why it is separate |
|------|-----------|--------------------|
| CVE-2026-142748 (NemesIIS) | ASP.NET dynamic compilation code injection | Fixed by the .NET Framework update |
| Emergency IIS update | Separate IIS component fix | Microsoft says it is a different fix |
| CVE-2026-105519 | IIS access-restriction bypass | Needs Forms auth and config restrictions |
| IIS2Bleed | HTTP.sys OOB read in HTTP/2 and HTTP/3 | Different mechanism; can expose `web.config` |

An advisory that names several products does not prove that a given deployment is exploitable. This is the scoping trap that @concepts/vulnerability-advisory-triage.md records, applied to a live wave. `[NEEDS VERIFICATION 2026-12-12]`

### Exposure and compromise are two questions

The recovery trap is to treat a patch as closure. Machine-key theft changes the question. If an attacker copied the ASP.NET validation key, a patch to the source-generation flaw does not remove the ability to forge ViewState. Key rotation must follow containment, with attention to live sessions and protected data.

The same separation applies to evidence. A suspicious URL is an attempt. A compilation event is a stage reached. A marker or an unexpected child process is execution. Keep the three in different fields of the incident record.

### Detection that survives a changing chain

The published chain uses specific artifacts: U+2028, multi-dot path segments, cookieless tokens, WinSxS references. TrustedSec reproduced a variant that used none of the stock artifacts. So a hunt built only on those strings will miss variants.

Use two layers:

1. **Behaviour.** Processes started by `w3wp.exe`, new assemblies, outbound connections after a compile.
2. **Request shape.** Raw and decoded URLs, path and query kept separate, plus the compile event.

Neither layer is proof alone. Compilation is normal after a deployment or a pool recycle.

### Response order

1. Inventory the actual runtime and the compilation target, not the installed framework version.
2. Apply both the Framework update and the IIS update where each applies.
3. Restart and verify on the host.
4. If exposure is confirmed, preserve evidence, then rotate keys and credentials.
5. Hunt for persistence: webshells, scheduled tasks, malicious assemblies, new accounts.
6. Record the exposure window, the packages installed, and the gaps in visibility.

This follows the incident-response lifecycle and the prior-compromise step in the triage sequence. See @concepts/incident-response.md and @concepts/threat-hunting.md.

### Honest limits

- One newsletter summary of a fast-moving event. The CVE identifiers, the CVSS score, the affected version list, and every vendor count are single-source here. `[TENTATIVE]` `[NEEDS VERIFICATION 2026-12-12]`
- The article cites 20 sources. They were not fetched for this page.
- No independent validation of the detection query was performed.

## Snippets

> "Product names alone don't establish whether a particular deployment is exploitable." [Source: substack-rss-secpro-2026-12-11-on-nemesiis.md]

> "blocking a particular delivery method doesn't establish that the existing command channel has been removed." [Source: substack-rss-secpro-2026-12-11-on-nemesiis.md]
