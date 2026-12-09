#!/usr/bin/env python3
"""20-query acceptance benchmark for scripts/wiki_catalog_slice.py."""

from __future__ import annotations

import importlib.util
import statistics
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
INDEX = REPO / "wiki" / "osint" / "index.md"

spec = importlib.util.spec_from_file_location(
    "wiki_catalog_slice_bench", REPO / "scripts" / "wiki_catalog_slice.py"
)
slice_mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = slice_mod
spec.loader.exec_module(slice_mod)

QUERIES = [
    ("genealogy archival records", ["sources/arxiv-2610.00633-genealogy-db-constraints-2026-10-02.md"]),
    ("Antenati deep link grammar", ["concepts/antenati-deep-link-grammar.md"]),
    ("Italian civil register extraction", ["sources/gemini-italian-civil-register-extraction-2026-07-21.md"]),
    ("atto HTR wave", ["concepts/k280-atto-htr-wave.md"]),
    ("coffee atlas specification", ["sources/atlas-coffee-specification-2026-11-26.md"]),
    ("world spirits atlas specification", ["sources/world-spirits-atlas-specification-2026-11-25.md"]),
    ("Kalshi CFTC charges", ["sources/substack-rss-wublock-2026-11-14-weekly-project-updates-cftc-weighs-charges-again.md"]),
    ("Polymarket market making", ["concepts/polymarket-market-making-architectures.md"]),
    ("prediction market regulation", ["concepts/prediction-market-regulation-2026.md"]),
    ("DFS lineup slate", ["sources/operator-dfs-slate-2026-11-22.md"]),
    ("DFS parlay wave", ["concepts/k279-dfs-parlays-wave.md"]),
    ("prompt caching context optimization", ["concepts/mcp-context-optimization.md"]),
    ("LLM routing bandit", ["sources/arxiv-ballad-bandit-llm-routing-heuristic-discovery-2611.17241.md"]),
    ("13F hedge fund holdings", ["sources/13f-q1-2026-hedge-fund-holdings.md"]),
    ("GuruWatcher production readiness", ["sources/guruwatcher-production-readiness-audit-2026-09-03.md"]),
    ("Sharpe portfolio ratio", ["sources/sortino-3-4-3.md"]),
    ("video generation agent", ["sources/arxiv-2609.24997-videogen-agent-2026-09-22.md"]),
    ("card comps grading", ["concepts/card-comps-and-grading-option-value.md"]),
    ("agent harness evaluation", ["sources/2026-11-16-deep-research-link-eval-agentic-harnesses.md"]),
    ("Polymarket tickertracker data", ["sources/substack-rss-event-horizon-2026-10-05-episode-35-prediction-market-data-tickertracker.md"]),
]


def main() -> int:
    text, entries = slice_mod.parse_index(INDEX)
    source_lines = set(text.splitlines())
    baseline_bytes = len(text.encode("utf-8"))
    baseline_tokens = baseline_bytes / 4
    results = []

    for query, expected in QUERIES:
        rows, matched = slice_mod.select(entries, query, slice_mod.DEFAULT_MAX_ROWS)
        kept, broken = slice_mod.resolve(rows, INDEX.parent)
        slice_bytes = sum(len(row.raw.encode("utf-8")) for row in kept) + len(kept)
        invented = sum(1 for row in kept if row.raw not in source_lines)
        missing = sum(
            1 for row in kept if not (INDEX.parent / row.path).exists()
        )
        hit = sum(1 for path in expected if any(row.path == path for row in kept))
        reduction = 0.0
        if baseline_bytes:
            reduction = round((1 - slice_bytes / baseline_bytes) * 100, 2)
        results.append(
            {
                "query": query,
                "matched": matched,
                "emitted": len(kept),
                "bytes": slice_bytes,
                "tokens": round(slice_bytes / 4),
                "reduction": reduction,
                "hit": hit,
                "expected": len(expected),
                "invented": invented,
                "missing": missing,
                "broken": len(broken),
            }
        )

    print(f"baseline: {baseline_bytes} bytes, ~{round(baseline_tokens)} tokens, {len(entries)} entries")
    print()
    print("| # | Query | Rows | Bytes | Tokens | Reduction | Hit | Invented | Missing |")
    print("|---|---|---:|---:|---:|---:|---|---:|---:|")
    for i, result in enumerate(results, 1):
        print(
            f"| {i} | {result['query']} | {result['emitted']} | {result['bytes']} | "
            f"{result['tokens']} | {result['reduction']}% | {result['hit']}/{result['expected']} | "
            f"{result['invented']} | {result['missing']} |"
        )

    reductions = [result["reduction"] for result in results]
    avg = round(statistics.mean(reductions), 2)
    median = round(statistics.median(reductions), 2)
    total_invented = sum(result["invented"] for result in results)
    total_missing = sum(result["missing"] for result in results)
    total_hit = sum(result["hit"] for result in results)
    total_expected = sum(result["expected"] for result in results)
    checks = sum(result["emitted"] for result in results)

    print()
    print(
        f"reduction: mean {avg}% · median {median}% · min {min(reductions)}% · max {max(reductions)}%"
    )
    print(f"hit-rate: {total_hit}/{total_expected} expected rows found")
    print(f"invented rows: {total_invented}")
    print(f"paths checked: {checks} · missing: {total_missing}")

    if avg < 70:
        print("FAIL: average reduction below 70%")
        return 1
    if total_invented:
        print("FAIL: invented rows present")
        return 1
    if total_missing:
        print("FAIL: missing paths present")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
