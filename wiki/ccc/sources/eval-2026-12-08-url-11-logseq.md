---
title: "eval 2026-12-08 URL 11 — logseq/logseq (AGPL-3.0 outliner, open security reports, Context)"
type: source
related:
  - concepts/agent-memory-stack-comparison.md
  - sources/eval-2026-12-08-url-10-siyuan.md
  - sources/eval-2026-12-08-url-12-khoj.md
  - sources/eval-2026-12-12-r-url-16-logseq.md
updated: 2026-12-10
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | logseq/logseq |
| Source type | URL — GitHub repository, evaluated in the Multi-Wiki 20-URL Dual-Track Evaluation (batch 2026-12-08) |
| URL | https://github.com/logseq/logseq |
| License | **AGPL-3.0**. Copyleft |
| Stars / commits / issues | 46,000 stars, 781 to 798 open issues (GitHub). Latest tag 2.0.1, 2026-07-13 (dev.to audit); a 2026-11-22 release per hewStack. Security score 36/100 (hewStack, third-party) |
| Tier | **Pass** — re-evaluated 2026-12-10 |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki 20-URL Dual-Track Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-08 |
| Read status | skimmed (evaluation document only) |

## Narrative

### What it is

A local-first outliner and knowledge-graph PKM application. Written mainly in Clojure. Three codebases: `logseq/logseq`, an OCaml parser (`mldoc`), and mobile v2.

### The two findings that decide the tier

1. **AGPL-3.0.** Same block as SiYuan. No embedding, no hosted modification without source release.
2. **October 2026 security reports.** Three open reports are named in the document:
   - #13777 — SCI arbitrary API and git-command invocation
   - #13594 — remote code execution through a `package.json` write
   - #13595 — account credential theft

A workstation holds the vault, the API keys, and the SSH access to the cold store. A local RCE in a desktop app is not a minor issue. hewStack gives it 36/100. That is a third-party score, and the direction matches the named reports.

### Why it loses to plain Markdown

The same comparison as SiYuan applies: git diffs, direct agent file access, zero daemon, zero lock-in. Logseq adds 781 to 798 open issues and a recent RCE class. The plain-text stack has none of these.

### The transferable lesson

An outliner with a query engine is a real idea: backlinks, block references, and a graph. But the workspace gets backlinks from `related:` in frontmatter, and it gets the graph from a resolver script. Those are 200 lines of Python and zero copyleft risk.

### Secondary routing

The document routes a minor note to the cybersecurity wiki on the SCI and RCE advisories. This ingest stays inside the assigned domain, so the note lives here. `[NEEDS VERIFICATION 2026-12-08]` Confirm the three issue numbers are still open and confirm their severity at source.

See `@concepts/agent-memory-stack-comparison.md`.

### Re-evaluated — 2026-12-10

Batch 2026-12-10, item 16. Two facts move the tier from Context to **Pass**:

1. **Storage changed.** As of v2.0.1 (2026-07-13), Logseq moved from plain Markdown files on disk to a graph database. Legacy file-based support moved to `logseq/og`.
2. **Maintenance signal is weak.** 966 open issues and pull requests, and two releases in twelve months.

Stars range 43.6k–45.4k across 2026 trackers. AGPL-3.0 and the open 2026 security reports still hold. A graph database breaks git diffs and direct Claude Code file access, which are the two properties the vault depends on. No brief.
