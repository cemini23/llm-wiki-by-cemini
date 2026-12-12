---
title: "Packt SecPro — On NemesIIS (CVE-2026-142748)"
type: source
related:
  - concepts/nemesiis-aspnet-code-injection-wave.md
  - concepts/vulnerability-advisory-triage.md
  - concepts/incident-response.md
maturity: draft
read_status: read
updated: 2026-12-12
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | On NemesIIS |
| Author | Packt SecPro |
| Type | Substack newsletter |
| Published | 2026-12-11 |
| URL | https://secpro.substack.com/p/on-nemesiis |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/cybersec/substack-rss-secpro-2026-12-11-on-nemesiis.md` |
| Retrieved | 2026-12-12 |

## Narrative

NemesIIS is the public name for a remote code-execution flaw in classic ASP.NET on .NET Framework. It is a vulnerability, not a tool, an actor, or a platform.

### The core facts

| Item | Value |
|------|-------|
| CVE | CVE-2026-142748 |
| CVSS | 9.8 |
| Component | ASP.NET dynamic compilation on .NET Framework |
| Out of scope | ASP.NET Core and modern .NET |
| Authentication | none required |
| User action | none required |
| Prerequisite | a reachable page that reaches dynamic compilation |

Potential exposure includes Exchange web services, SharePoint, RD Web Access, and WSUS. A product name does not prove that a deployment is exploitable. `[Source: substack-rss-secpro-2026-12-11-on-nemesiis.md]` `[NEEDS VERIFICATION 2026-12-12]`

### The bug in one paragraph

ASP.NET parses a page, generates source code, compiles it, and runs it. To map generated code back to the page, the Visual Basic generator writes a `#ExternalSource("filename", line)` directive. The vulnerable code writes the filename into that string without escaping it. If the filename can carry a quote or a line separator, the generated text becomes code. The published chain uses the Unicode line separator U+2028. `[Source: substack-rss-secpro-2026-12-11-on-nemesiis.md]`

Reaching the writer needs several path-handling mismatches. IIS and ASP.NET can disagree on multi-dot segments. Overlong paths take a different physical-path check. Cookieless session rewriting can move the path/query boundary. A stock ASPX file under WinSxS can act as the compilation carrier. `[Source: substack-rss-secpro-2026-12-11-on-nemesiis.md]`

### Why it is hard to confirm

Execution does not require a shell. The demonstration runs code in a type initializer and sets a response header. An HTTP 500 can follow a successful execution. A failed scanner request does not prove that a host is patched, and a 500 does not prove that it is not. `[Source: substack-rss-secpro-2026-12-11-on-nemesiis.md]`

### Exploitation evidence, by reporter

| Reporter | Observation | What it establishes |
|----------|-------------|---------------------|
| Check Point | more than 625,000 attempts in the first 30 hours | attempted exploitation, not success |
| Huntress | 3,247 servers across about 2,945 organisations | observed execution in its estate, not a global total |
| NOC | 961 attempts from 34 IPs, all blocked | attempts, no compromise in that set |

The counts use different methods and windows. Do not add them. `[Source: substack-rss-secpro-2026-12-11-on-nemesiis.md]` `[NEEDS VERIFICATION 2026-12-12]`

Follow-on activity is the stronger signal: webshells, cryptominers, credential and cloud-secret searches, machine-key collection, Cobalt Strike via an obfuscated PowerShell loader, and attempted Mallox ransomware as SYSTEM. Unit 42 reports TDGate (also `td-agent`) and FinalNimAgent, with a custom HTTP header command channel. `[NEEDS VERIFICATION 2026-12-12]`

### The two neighbouring CVEs

- **IIS2Bleed.** An HTTP.sys out-of-bounds read in HTTP/2 and HTTP/3 range handling. Under extra conditions it can disclose `web.config`, which may hold a machine key.
- **CVE-2026-105519.** An IIS access-restriction bypass that Microsoft says is actively exploited. It needs Forms authentication and configuration-based restrictions.

Three December vulnerabilities overlap in discussion. They need separate remediation entries, because the .NET Framework update and the Windows update fix different components. `[NEEDS VERIFICATION 2026-12-12]`

### Remediation

1. Install the applicable .NET Framework update.
2. Install the separate emergency IIS update where it applies.
3. Update affected third-party applications.
4. Restart the servers.
5. Verify the installed build and the completed restart on the host. A scanner probe is not proof.

Where patching cannot happen at once, restrict access to the service and remove unnecessary ASP.NET exposure. Azure WAF rules exist for known request patterns, but Microsoft calls them supplementary.

### Detection

Start from the event sequence and keep conclusions separate:

1. A suspicious URL proves an attempt.
2. A compilation event proves that processing reached a relevant stage.
3. A verified execution marker, an unexpected process, or a correlated action proves execution.

The article gives a Defender XDR query that looks for `vbc.exe`, `cmd.exe`, `powershell.exe`, `whoami.exe`, `certutil.exe`, `reg.exe`, and `sqlps.exe` started by `w3wp.exe`. Compilation can be legitimate after a deployment or a pool recycle, so context is required. The query is illustrative and was not validated on a live estate. `[Source: substack-rss-secpro-2026-12-11-on-nemesiis.md]`

### Recovery

Patch does not remove access. If a machine key was stolen, rotate it. Hunt for webshells, scheduled tasks, malicious assemblies, new accounts, and exposed credentials. Preserve evidence before a routine restart. Recover from a known-good state when host integrity is uncertain.

See @concepts/nemesiis-aspnet-code-injection-wave.md for the synthesis.

## Snippets

> "A request can cause execution and still finish with an error response." [Source: substack-rss-secpro-2026-12-11-on-nemesiis.md]

> "patching the original source-generation flaw leaves the stolen key in the attacker's possession." [Source: substack-rss-secpro-2026-12-11-on-nemesiis.md]
