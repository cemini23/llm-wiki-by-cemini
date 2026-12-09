#!/usr/bin/env python3
"""Deterministic, verbatim slicer for a wiki index.md catalog."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DEFAULT_INDEX = REPO / "wiki" / "osint" / "index.md"
DEFAULT_MAX_ROWS = 30
STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "how", "in",
    "is", "it", "of", "on", "or", "the", "to", "vs", "what", "why", "with",
}

TABLE_ROW_RE = re.compile(
    r"^\|\s*\[([^\]]+)\]\(([^)]+)\)\s*\|\s*(.*?)\s*\|\s*([^|]*)\|\s*$"
)
BULLET_RE = re.compile(r"^-\s*\[([^\]]+)\]\(([^)]+)\)\s*(?:—\s*(.*))?$")
SECTION_RE = re.compile(r"^##\s+(.*)$")
TERM_RE = re.compile(r"[a-z0-9]+")


@dataclass
class Entry:
    line_no: int
    raw: str
    title: str
    path: str
    summary: str
    section: str
    score: int = 0

    @property
    def resolved(self) -> Path | None:
        if self.path.startswith(("http://", "https://", "#")):
            return None
        return Path(self.path)


def stem(term: str) -> str:
    if len(term) > 4 and term.endswith("s") and not term.endswith("ss"):
        return term[:-1]
    return term


def terms(text: str) -> list[str]:
    return [stem(t) for t in TERM_RE.findall(text.lower()) if t not in STOPWORDS]


def parse_index(path: Path) -> tuple[str, list[Entry]]:
    text = path.read_text(encoding="utf-8")
    entries: list[Entry] = []
    section = ""
    for line_no, line in enumerate(text.splitlines(), start=1):
        header = SECTION_RE.match(line)
        if header:
            section = header.group(1).strip()
            continue
        match = TABLE_ROW_RE.match(line)
        if match:
            entries.append(
                Entry(line_no, line, match.group(1), match.group(2), match.group(3), section)
            )
            continue
        match = BULLET_RE.match(line)
        if match:
            entries.append(
                Entry(
                    line_no,
                    line,
                    match.group(1),
                    match.group(2),
                    match.group(3) or "",
                    section,
                )
            )
    return text, entries


def score_entry(entry: Entry, query_terms: list[str], phrase: str) -> int:
    title = entry.title.lower()
    slug = entry.path.lower()
    summary = entry.summary.lower()
    score = 0
    for term in query_terms:
        if term in title:
            score += 4
        if term in slug:
            score += 3
        if term in summary:
            score += 1
    if phrase:
        if phrase in title:
            score += 8
        if phrase in slug:
            score += 6
        if phrase in summary:
            score += 4
    joined = " ".join(query_terms)
    if query_terms and all(
        t in title or t in slug or t in summary for t in query_terms
    ):
        score += 5
    if title == phrase:
        score += 10
    return score


def dedupe(entries: list[Entry]) -> list[Entry]:
    seen: set[str] = set()
    kept: list[Entry] = []
    for entry in entries:
        key = entry.path.strip().lower()
        if key in seen:
            continue
        seen.add(key)
        kept.append(entry)
    return kept


def resolve(entries: list[Entry], base: Path) -> tuple[list[Entry], list[dict]]:
    kept: list[Entry] = []
    broken: list[dict] = []
    for entry in entries:
        target = entry.resolved
        if target is None:
            broken.append(
                {"line": entry.line_no, "path": entry.path, "reason": "external_or_anchor"}
            )
            continue
        if not (base / target).exists():
            broken.append(
                {"line": entry.line_no, "path": entry.path, "reason": "missing_on_disk"}
            )
            continue
        kept.append(entry)
    return kept, broken


def select(
    entries: list[Entry], query: str, max_rows: int
) -> tuple[list[Entry], int]:
    query_terms = terms(query)
    phrase = " ".join(query_terms)
    scored = []
    for entry in dedupe(entries):
        value = score_entry(entry, query_terms, phrase)
        if value > 0:
            entry.score = value
            scored.append(entry)
    scored.sort(key=lambda e: (-e.score, e.line_no))
    return scored[:max_rows], len(scored)


def stats_for(text: str, rows: list[Entry], matched: int, broken: list[dict]) -> dict:
    row_text = "\n".join(entry.raw for entry in rows)
    baseline_bytes = len(text.encode("utf-8"))
    slice_bytes = len(row_text.encode("utf-8"))
    reduction = 0.0
    if baseline_bytes:
        reduction = round((1 - slice_bytes / baseline_bytes) * 100, 2)
    return {
        "baseline_bytes": baseline_bytes,
        "baseline_tokens": round(baseline_bytes / 4),
        "slice_bytes": slice_bytes,
        "slice_tokens": round(slice_bytes / 4),
        "reduction_pct": reduction,
        "total_entries": None,
        "matched_entries": matched,
        "emitted_entries": len(rows),
        "verification": {"checked": len(rows), "broken": len(broken)},
    }


def emit_markdown(
    index_path: Path,
    query: str,
    rows: list[Entry],
    broken: list[dict],
    stats: dict,
    fallback: str | None,
) -> str:
    header = (
        f'<!-- wiki_catalog_slice index="{index_path}" query="{query}" '
        f'rows="{len(rows)} baseline_tokens="{stats["baseline_tokens"]}" '
        f'slice_tokens="{stats["slice_tokens"]}" '
        f'reduction="{stats["reduction_pct"]}%" broken="{len(broken)}" -->'
    )
    if not rows:
        return (
            f"{header}\n"
            f'FALLBACK: no rows matched "{query}" — read {fallback} in full.'
        )
    return header + "\n" + "\n".join(entry.raw for entry in rows)


def emit_json(
    index_path: Path,
    query: str,
    rows: list[Entry],
    broken: list[dict],
    stats: dict,
    fallback: str | None,
) -> str:
    payload = {
        "query": query,
        "index": str(index_path),
        "rows": [
            {
                "line": entry.line_no,
                "raw": entry.raw,
                "title": entry.title,
                "path": entry.path,
                "summary": entry.summary,
                "section": entry.section,
                "score": entry.score,
            }
            for entry in rows
        ],
        "broken_paths": broken,
        "stats": stats,
        "fallback": fallback,
    }
    return json.dumps(payload, indent=2, ensure_ascii=False)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Emit a deterministic, verbatim slice of a wiki index.md."
    )
    parser.add_argument("query", nargs="?", help="Search query. Omit with --full or --compact.")
    parser.add_argument("--slice", dest="slice_query", help="Alias for the positional query.")
    parser.add_argument("--index", type=Path, default=DEFAULT_INDEX, help="Path to index.md.")
    parser.add_argument("--max-rows", type=int, default=DEFAULT_MAX_ROWS)
    parser.add_argument("--json", action="store_true", help="Machine-readable output.")
    parser.add_argument("--full", action="store_true", help="Print the full index verbatim.")
    parser.add_argument(
        "--compact", action="store_true", help="Print every valid entry verbatim, deduped."
    )
    args = parser.parse_args(argv)

    query = args.slice_query or args.query
    if not args.full and not args.compact and not query:
        parser.error("give a query, --slice, --compact or --full")

    index_path = args.index
    if not index_path.is_absolute():
        index_path = (REPO / index_path).resolve()
    if not index_path.exists():
        print(f"error: index not found: {index_path}", file=sys.stderr)
        return 2

    text, entries = parse_index(index_path)
    base = index_path.parent

    if args.full:
        sys.stdout.write(text)
        return 0

    if args.compact:
        rows, broken = resolve(dedupe(entries), base)
        stats = stats_for(text, rows, len(rows), broken)
        stats["total_entries"] = len(entries)
        if args.json:
            print(emit_json(index_path, "", rows, broken, stats, None))
        else:
            print(emit_markdown(index_path, "", rows, broken, stats, None))
        return 0

    selected, matched = select(entries, query, args.max_rows)
    rows, broken = resolve(selected, base)
    stats = stats_for(text, rows, matched, broken)
    stats["total_entries"] = len(entries)
    fallback = str(index_path) if not rows else None
    if args.json:
        print(emit_json(index_path, query, rows, broken, stats, fallback))
    else:
        print(emit_markdown(index_path, query, rows, broken, stats, fallback))
        print(
            f"# {stats['emitted_entries']}/{matched} matched, "
            f"{stats['reduction_pct']}% token reduction, {len(broken)} broken",
            file=sys.stderr,
        )
        if fallback:
            print(f"# fallback: {fallback}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
