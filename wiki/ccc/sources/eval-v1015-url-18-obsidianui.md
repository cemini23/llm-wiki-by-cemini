---
title: "eval v10.15 URL 18 — Atharvsinh-codez/ObsidianUI (UI component pack, Gate #3 Pass)"
type: source
related:
  - sources/eval-v1015-url-06-devika.md
  - sources/eval-v1015-url-09-jellyfin.md
  - sources/eval-v1015-url-10-newpipe.md
  - sources/eval-v1015-url-12-win11debloat.md
updated: 2026-12-06
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|-------|-------|
| Source type | URL — GitHub repository |
| Title | Atharvsinh-codez/ObsidianUI |
| URL | https://github.com/Atharvsinh-codez/ObsidianUI |
| License | MIT |
| Stars / commits / issues | 649 stars, 35 forks, 4 contributors including `factory-droid[bot]`. Last commit 4 days before evaluation (a Cloudflare `wrangler` account-id pin, with CI failing). 0 open issues observed, 1 open PR. |
| Tier | Pass |
| Harness verdict | NONE |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Multi-Wiki Repo and Prompt Evaluation.docx` — this item is a section inside that document, not a separate file. |
| Retrieved | 2026-12-06 |
| Read status | skimmed (evaluated from the eval document, not read at source) |

## Narrative

### Verdict: Pass, on Gate #3

ObsidianUI is a React 19 / Next.js 16.3.4 / Tailwind v4 / Nextra 4 component library. It ships blocks, landing-page templates, a shadcn-compatible registry, `llms.txt`, a local stdio MCP server (`npm run mcp`), and Factory / Droid agent scaffolding (`AGENTS.md` at 2.17 KB, `ACEBUILDER.md`, 9 repo-local skills).

The verdict is Pass because **Gate #3 excludes generic UI component packs.** The gate text bars "generic UI style packs, cosmetic presets, or redundant wrappers" from the Workstation Harness. A component library is exactly that shape.

Two supporting facts:

- **Framework mismatch.** `Projects/Atlas101/` (FlavorOrigins) runs on Astro SSG, not Next.js 16 / Nextra 4. The components would not drop in.
- **No product gap.** No Priority #1–#3 product has a React component-library bottleneck.

### Why the agent scaffolding does not rescue it

The repository ships an MCP server, `AGENTS.md`, and nine repo-local skills. That surface looks like harness material. It is not: the scaffolding exists to sell the component library, and it encodes nothing about this workspace. Extracting it would import the pack it serves.

### Filing note

Filing records the Gate #3 exclusion so the next batch does not reopen a UI pack on the strength of its agent-facing extras.

### Sibling Pass items

Filed with @sources/eval-v1015-url-06-devika.md (safety), @sources/eval-v1015-url-09-jellyfin.md (copyleft), @sources/eval-v1015-url-10-newpipe.md (copyleft), and @sources/eval-v1015-url-12-win11debloat.md (platform).
