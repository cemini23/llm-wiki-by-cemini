---
title: "eval 2026-12-12 URL 15 — sybil-solutions/ai-data-extraction (session extractors, HARNESS_EXTRACT after Gate #4 failure)"
type: source
related:
  - sources/eval-2026-12-12-url-17-cass.md
updated: 2026-12-12
read_status: skimmed
maturity: draft
---

## Raw Concept

| Field | Value |
|---|---|
| Title | sybil-solutions/ai-data-extraction |
| Source type | URL — GitHub repository, evaluated in the Cemini Multi-Wiki Batch Evaluation (batch 2026-12-12) |
| URL | https://github.com/sybil-solutions/ai-data-extraction |
| License | **No licence file at all.** GitHub reports NO-LICENSE, which defaults to all rights reserved |
| Stars / commits / issues | 1,439 stars. Last push 2026-10-07. 2 open issues. Python |
| Tier | **Context** |
| Harness verdict | **HARNESS_EXTRACT** — downgraded from HARNESS_PILOT |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/osint/Cemini Multi-Wiki Batch Evaluation.docx` — this item is a section inside that document |
| Retrieved | 2026-12-12 |
| Read status | skimmed (evaluation document, repository root, Phase-0 licence check) |

## Narrative

A set of Python scripts that export local coding-agent session histories to JSONL. They
cover Claude Code, Cursor (GUI and CLI), Codex, Gemini CLI, OpenCode (CLI and Desktop),
Windsurf, Trae, Continue, Pi, OMP and Droid. Each export can include user and assistant
turns, code diffs, file selections, tool calls and results, timestamps, project paths,
model and provider metadata, and token and cost fields where the source stores them. The
scripts do not modify the source files.

A `corpus_to_skills.py` script distils repeated session patterns into candidate skills. An
optional `filter_privacy.py` needs Python 3.10+ and a local Hugging Face model of about
2.8 GB.

### The Gate #4 failure — 2026-12-12

The evaluation document graded the item HARNESS_PILOT. It claimed "MIT, pure Python 3
standard library, zero dependencies". Phase-0 checked the repository and fails the
licence gate.

| Check | Result |
|---|---|
| Licence file | **Absent.** The root holds only `.github`, `.gitignore`, `README.md`, ten `extract_*.py` scripts, `filter_privacy.py` and `tests` |
| GitHub licence field | **NO-LICENSE**, which defaults to all rights reserved |
| Standard-library claim | **Partly true.** `extract_claude_code.py` imports only `json`, `sqlite3`, `pathlib`, `datetime`, `hashlib`, `platform` and `os` |
| Zero-dependency claim | **False for the privacy filter.** `requirements-privacy-filter.txt` pins `opf` to a git URL: `git+https://github.com/openai/privacy-filter.git@f7f00ca7...`. This is outside PyPI |

An unlicensed repository cannot be piloted. All rights reserved forbids use, copying and
modification without permission. Gate #4 is a hard gate, so the pilot verdict does not
survive.

### Why HARNESS_EXTRACT

The scripts are small. Each is a parser over a known session format: about ten of them,
standard library only. The value is the pattern, not the code. A clean-room rewrite is
about an hour of work.

The pattern worth taking:

- A per-agent extractor that reads one known store and writes one common JSONL schema.
- Read-only access to the source store.
- A separate, optional privacy filter that stays out of the parsing path.
- A corpus-to-skill step that turns repeated sessions into candidate rules.

### Why not higher than Context

- **Track A.** No customer product needs this.
- **Maturity.** The Claude Code extractor was last updated about a year before the
  evaluation. The Cursor extractor was updated about two months before.
- **Safety.** Exported transcripts contain API keys, proprietary code and private paths.
  Store them on an encrypted local volume only, and scan for secrets before any analysis.

### Open questions

- `[NEEDS VERIFICATION 2026-12-12]` Whether `extract_claude_code.py` handles the late-2026
  Claude Code JSONL schema fields. The file is older than the Cursor extractor.
- `[OPEN QUESTION 2026-12-12]` A clean-room rewrite under a permissive licence was not
  done. It is the next step if the pattern is adopted.
