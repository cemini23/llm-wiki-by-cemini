#!/usr/bin/env python3
"""Stateless link, path and quote validator for multi-step repositories.

Standard library only. No daemon, no MCP server, no network call, no install step.
Run it, read the findings, exit.

    python3 -I tools/icm_check.py [ROOT] [options]

Checks every .md file under ROOT (dot-folders and build output are skipped):

  links    [text](path) targets resolve, relative to the file that holds them
  refs     inline @path/to/page.md references resolve, in the wiki order:
           documented-root, then the file's folder, then ROOT, then an alias
  related  frontmatter related: entries resolve the same way
  inputs   backticked paths in list items under an Inputs heading resolve
  quotes   "verbatim" (source position) appears in the raw source, with --quotes
           and a --raw folder; a cut (...) must not drop a negation

Exit 1 when anything is broken, 0 otherwise. Fenced code blocks are not read.

Derived from RinDig/icm-architect (MIT), scripts/links.py and scripts/quotes.py.
"""
from __future__ import annotations

import argparse
import bisect
import json
import os
import re
import sys
import urllib.parse
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

SKIP_DIRS = {
    "node_modules", "raw", "dist", "build", "target", "test-results",
    "_archive", "_templates", "_ingested-awaiting-archive", ".wrangler",
    ".pytest_cache", "__pycache__", "site-packages", "venv",
}
DOMAIN_ALIASES = (
    "osint", "image-gen", "seo", "3d-printing", "cybersec",
    "gambling", "game-dev", "ccc",
)
WEB_SCHEMES = ("http:", "https:", "mailto:", "tel:", "ftp:", "data:", "file:", "irc:", "ssh:")

LINK = re.compile(r"\[[^\]]*\]\((<[^>]+>|[^)\s]+)\)")
AT_REF = re.compile(r"(?<![\w@/])@((?:[A-Za-z0-9_.-]+/)*[A-Za-z0-9_.-]+\.md)\b")
TICK = re.compile(r"`([^`\s]+)`")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
FRONT_FIELD = re.compile(r"^(?:consumes|produces):\s*(.+)$", re.M)
FRONT_LIST = re.compile(r"^(\s*)-\s+(.+?)\s*$")
IMPORT = re.compile(r"^@(\S+\.md)\s*$")
TITLE_FIELD = re.compile(r"^title:\s*(.+)$", re.M)

TIME = r"\d+(?::\d+)+"
QUOTE = re.compile(r'"([^"\n]+?)"\s*\(([A-Za-z0-9_.-]+)(?:\s+([^)]*))?\)')
ANY_QUOTE = re.compile(r'"([^"\n]+)"')
POSITION = re.compile(rf"({TIME})(?:\s*[–-]\s*({TIME}))?")
PAGE_POSITION = re.compile(r"(?:\bpp?\.?|\bpages?)\s*(\d+)(?:\s*[–-]\s*(\d+))?", re.I)
PAGE_LINE = re.compile(r"^\s*\[?page\s+(\d+)\]?\s*$", re.I)
CITATION_LIKE = re.compile(rf"{TIME}|\bpp?\.?\s*\d+|\bpages?\b|§", re.I)
WORDS_HEADING = re.compile(r"#{1,6}\s*in\s+(their|his|her|the speaker'?s?)\s+words", re.I)
NEGATION = re.compile(
    r"\b(never|not|no|none|nothing|nobody|without|cannot|neither|nor|hardly|"
    r"cant|dont|doesnt|didnt|isnt|arent|wasnt|werent|wont|wouldnt|shouldnt|couldnt)\b"
)
NOT_NOTES = {"index.md", "_index.md", "log.md", "agents.md", "claude.md", "gemini.md", "context.md"}


class Report:
    def __init__(self):
        self.broken = []       # (file, kind, target)
        self.warnings = []     # strings
        self.cuts = []         # (where, quote, gaps)
        self.files = 0
        self.checked = 0
        self.external = 0

    def fail(self, rel, kind, target):
        self.broken.append((rel, kind, target))


def front_matter(text):
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[3:end], text[end + 4:]
    return "", text


def field(front, name):
    m = re.search(rf"^{name}:\s*(.+)$", front, re.M)
    if not m:
        return ""
    v = m.group(1).strip()
    if v[:1] not in "\"'":
        v = re.split(r"\s+#", v, maxsplit=1)[0]
    if len(v) > 1 and v[0] == v[-1] == '"':
        try:
            return json.loads(v)
        except ValueError:
            return v[1:-1]
    return v[1:-1] if len(v) > 1 and v[0] == v[-1] == "'" else v


def related_entries(front):
    """Entries under a related: block, or inside a related: [a, b] list."""
    entries, block = [], False
    for line in front.splitlines():
        if re.match(r"^related:\s*\[\s*\]?\s*$", line):
            continue
        m = re.match(r"^related:\s*\[(.*)\]\s*$", line)
        if m:
            return [x.strip().strip("\"'") for x in m.group(1).split(",") if x.strip()]
        if re.match(r"^related:\s*$", line):
            block = True
            continue
        if block:
            lm = FRONT_LIST.match(line)
            if lm and len(lm.group(1)) <= 4:
                entries.append(lm.group(2).strip().strip("\"'"))
                continue
            if line.strip():
                block = False
    return entries


def lines_outside_fences(body):
    fence = None
    for line in body.splitlines():
        s = line.lstrip()
        if s.startswith("```") or s.startswith("~~~"):
            mark = s[:3]
            fence = None if fence == mark else (fence or mark)
            continue
        if fence is None:
            yield line


def command_spans(line):
    """Backtick spans that hold a command, not a path: they contain whitespace."""
    return [m.span() for m in re.finditer(r"`[^`]*`", line) if re.search(r"\s", m.group(0))]


def in_command(pos, spans):
    return any(a <= pos < b for a, b in spans)


def looks_like_path(s):
    if any(c in s for c in "{}<>*?|") or re.match(r"^[a-z]+:", s):
        return False
    return "/" in s or bool(re.search(r"\.\w{1,5}$", s))


def wiki_tree(path):
    """The nearest enclosing wiki/<domain>/ folder, or None."""
    parts = path.parts
    for i in range(len(parts) - 2, -1, -1):
        if parts[i] == "wiki" and parts[i + 1] in DOMAIN_ALIASES:
            return Path(*parts[: i + 2])
    return None


def document_root(path, root):
    """The folder a page's relative links are written against.

    In a wiki tree that is wiki/<domain>/, whatever folder the walk started at;
    everywhere else it is the repo root.
    """
    tree = wiki_tree(path)
    if tree is not None:
        return tree
    try:
        rel = path.relative_to(root).parts
    except ValueError:
        return root
    if len(rel) > 1 and rel[0] in DOMAIN_ALIASES:
        return root / rel[0]
    return root


class Resolver:
    def __init__(self, root, wiki_root, aliases, briefs=None):
        self.root = root
        self.aliases = {}
        tree = wiki_tree(root)
        wiki = wiki_root or (tree.parent if tree else root / "wiki")
        if not wiki.is_dir():
            wiki = tree.parent if tree else root
        for name in DOMAIN_ALIASES:
            base = wiki / name
            if base.is_dir():
                self.aliases[f"{name}-wiki"] = base
        self.aliases.update(aliases)
        self.workspace = tree.parent.parent if tree else root
        self.briefs = briefs or (self.workspace / "briefs" if (self.workspace / "briefs").is_dir() else None)

    def brief_paths(self, target, doc_root):
        """@briefs/x.md and @<alias>/briefs/x.md follow the workspace brief rule."""
        m = re.match(r"^(?:([A-Za-z0-9_-]+)-wiki/)?briefs/(.+)$", target)
        if not m or not self.briefs:
            return []
        domain = m.group(1) or doc_root.name
        return [self.briefs / domain / m.group(2), self.briefs / m.group(2)]

    def resolve(self, target, holder, doc_root):
        """Return (resolved_path or None, status) where status is ok|missing|external."""
        target = target.split("#")[0]
        if not target:
            return holder, "ok"            # pure anchor
        if target.startswith("~") or re.match(r"^[A-Za-z]:[\\/]", target):
            return None, "external"        # home or absolute path, not the tree's
        for hit in self.brief_paths(target, doc_root):
            if hit.exists():
                return hit, "ok"
        first, sep, rest = target.partition("/")
        if sep and first in self.aliases:
            hit = self.aliases[first] / urllib.parse.unquote(rest)
            return (hit, "ok") if hit.exists() else (hit, "missing")
        for base in (holder.parent, doc_root, self.workspace, self.root):
            hit = (base / urllib.parse.unquote(target)).resolve()
            if hit.exists():
                return hit, "ok"
        if sep and first.endswith("-wiki"):
            return None, "external"        # a sibling wiki this run cannot see
        return (holder.parent / urllib.parse.unquote(target)).resolve(), "missing"


def load_sources(raw):
    files = {p.stem: p for p in sorted(raw.glob("*")) if p.is_file()} if raw and raw.is_dir() else {}
    aliases = raw.parent / "_meta" / "sources.txt" if raw else None
    notes = []
    if aliases and aliases.exists():
        for line in aliases.read_text(encoding="utf-8-sig").splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                key, name = (x.strip() for x in line.split("=", 1))
                if (raw / name).is_file():
                    files[key] = raw / name
                else:
                    notes.append(f"_meta/sources.txt: {key} -> {name} is not in the raw folder")
    sources = {}
    for key, path in files.items():
        text = path.read_text(encoding="utf-8-sig", errors="replace")
        paras = []
        for line in text.splitlines():
            m = re.match(rf"\s*(?:\*\*)?\[({TIME})\](?:\*\*)?\s*(.*)", line)
            if m:
                paras.append((secs(m.group(1)), norm(m.group(2))))
        if paras:
            sources[key] = ("timed", paras)
            continue
        pages, current = {}, None
        for line in text.splitlines():
            m = PAGE_LINE.match(line)
            if m:
                current = int(m.group(1))
                pages[current] = []
            elif current is not None:
                pages[current].append(line)
        if pages:
            sources[key] = ("paged", {n: norm(" ".join(lines)) for n, lines in pages.items()})
        else:
            sources[key] = ("plain", norm(text))
    return sources, notes


def norm(s):
    s = s.lower().replace("’", "'").replace("'", "")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", s)).strip()


def secs(t):
    n = 0
    for part in t.split(":"):
        n = n * 60 + int(part)
    return n


def straighten(text):
    return text.replace("“", '"').replace("”", '"')


def match_in_order(pieces, haystack):
    pos, gaps = 0, []
    for k, piece in enumerate(pieces):
        i = haystack.find(piece, pos)
        if i < 0:
            return piece, gaps
        if k:
            gaps.append(haystack[pos:i])
        pos = i + len(piece)
    return None, gaps


def check_quote(text, key, position, sources):
    pieces = [norm(p) for p in re.split(r"\.\.\.|…", text) if norm(p)]
    if len(pieces) > 1 and any(len(p.split()) < 2 for p in pieces):
        return "a piece of a cut quote is too short to verify", None, []
    kind, data = sources[key]
    if kind == "plain":
        missing, gaps = match_in_order(pieces, data)
        return (f"not found in the source: {missing[:60]}" if missing else None), None, gaps
    if kind == "paged":
        m = PAGE_POSITION.search(position or "")
        if not m:
            return "the citation has no page", None, []
        first, last = int(m.group(1)), int(m.group(2) or m.group(1))
        absent = [n for n in range(first, last + 1) if n not in data]
        if absent:
            return f"page {absent[0]} is not in the source", None, []
        missing, gaps = match_in_order(pieces, " ".join(data[n] for n in range(first, last + 1)))
        return (f"not found on the cited page: {missing[:60]}" if missing else None), None, gaps
    m = POSITION.search(position or "")
    if not m:
        return "the citation has no timestamp", None, []
    start, end = secs(m.group(1)), secs(m.group(2) or m.group(1))
    times = [t for t, _ in data]
    lo, hi = bisect.bisect_right(times, start) - 1, bisect.bisect_right(times, end) - 1
    wide = " ".join(p for _, p in data[max(0, lo - 1): hi + 2])
    missing, gaps = match_in_order(pieces, wide)
    if missing:
        return f"not found near that position: {missing[:60]}", None, gaps
    tight = " ".join(p for _, p in data[max(0, lo): hi + 1])
    if match_in_order(pieces, tight)[0]:
        return None, "found in a neighboring paragraph, not the cited one", gaps
    return None, None, gaps


def check_quotes(report, rel, body, sources, show_cuts):
    text_q, cited = straighten(body), set()
    for m in QUOTE.finditer(text_q):
        quote, key, position = m.group(1), m.group(2), m.group(3)
        cited.add(m.start())
        if key not in sources:
            if CITATION_LIKE.search(position or ""):
                report.fail(rel, "quote", f"unknown source key '{key}' for: {quote[:50]}")
            continue
        error, warn, gaps = check_quote(quote, key, position, sources)
        where = f"{rel} ({key} {position or ''})".replace(" )", ")")
        if error:
            report.fail(rel, "quote", error)
        if warn:
            report.warnings.append(f"{where}: {warn}")
        if "..." in quote or "…" in quote:
            report.cuts.append((where, quote, gaps))
            dropped = [g for g in gaps if NEGATION.search(g)]
            if dropped and not error:
                report.fail(rel, "quote", f"a cut drops a negation: ...{dropped[0][:60]}...")
    for m in ANY_QUOTE.finditer(text_q):
        if m.start() not in cited and len(m.group(1).split()) >= 8:
            report.warnings.append(f"{rel}: quoted words with no citation: {m.group(1)[:60]}")


def keep_out_patterns(root):
    path = root / "_meta" / "keep-out.txt"
    if not path.exists():
        return []
    lines = (x.strip() for x in path.read_text(encoding="utf-8-sig").splitlines())
    return [re.compile(r"(?<!\w)" + re.escape(p) + r"(?!\w)", re.I) for p in lines if p and not p.startswith("#")]


def check_words_sections(report, rel, body, sources):
    inside = False
    for line in straighten(body).splitlines():
        if line.lstrip().startswith("#"):
            inside = bool(WORDS_HEADING.match(line.strip()))
            continue
        if inside and re.match(r"\s*[-*]\s", line):
            if not any(m.group(2) in sources for m in QUOTE.finditer(line)):
                report.fail(rel, "quote", f"a bullet under 'In their words' has no cited quote: {line.strip()[:60]}")


def parse_args(argv):
    p = argparse.ArgumentParser(
        description="Validate links, @refs, related entries, input paths and quotes in a repo.",
        epilog="Exit 1 on findings, 0 when clean. Standard library only.",
    )
    p.add_argument("root", nargs="?", help="folder to walk; default is the repo that holds this script")
    p.add_argument("--skip", action="append", default=[], metavar="DIR", help="extra folder to skip (repeatable)")
    p.add_argument("--wiki-root", metavar="DIR", help="our wiki tree, so @<domain>-wiki/... refs resolve")
    p.add_argument("--briefs", metavar="DIR", help="workspace briefs folder for @briefs/... refs (default: <workspace>/briefs)")
    p.add_argument("--quotes", action="store_true", help="also check quoted lines against raw sources")
    p.add_argument("--raw", metavar="DIR", default="sources/raw", help="raw source folder for --quotes (default sources/raw)")
    p.add_argument("--show-cuts", action="store_true", help="list what every cut quote drops")
    p.add_argument("--json", action="store_true", help="machine-readable output")
    return p.parse_args(argv)


def main(argv=None):
    args = parse_args(argv if argv is not None else sys.argv[1:])
    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parent.parent
    if not root.is_dir():
        print(f"icm_check: {root} is not a folder", file=sys.stderr)
        return 2
    skip = SKIP_DIRS | set(args.skip)
    resolver = Resolver(
        root,
        Path(args.wiki_root).resolve() if args.wiki_root else None,
        {},
        Path(args.briefs).resolve() if args.briefs else None,
    )
    report = Report()

    sources, source_notes = ({}, [])
    if args.quotes:
        raw = (root / args.raw).resolve() if not Path(args.raw).is_absolute() else Path(args.raw)
        sources, source_notes = load_sources(raw)
        for note in source_notes:
            report.warnings.append(note)
    keep_out = keep_out_patterns(root)

    files = sorted(
        f for f in root.rglob("*.md")
        if not any(p.startswith(".") or p in skip for p in f.relative_to(root).parts[:-1])
    )
    report.files = len(files)

    def check_target(f, rel, doc_root, target, kind):
        if re.match(r"^[a-z]+:", target) or target.startswith("#") or "{" in target:
            return
        if target.startswith("path/to/"):
            return                          # a documentation placeholder, not a link
        report.checked += 1
        hit, status = resolver.resolve(target, f, doc_root)
        if status == "ok":
            return
        if status == "external":
            report.external += 1
            return
        report.fail(rel, kind, target)

    for f in files:
        rel = f.relative_to(root).as_posix()
        front, body = front_matter(f.read_text(encoding="utf-8-sig", errors="replace"))
        doc_root = document_root(f, root)

        for entry in related_entries(front):
            if entry and not entry.startswith("#"):
                check_target(f, rel, doc_root, entry, "related")
        for m in FRONT_FIELD.finditer(front):
            for target in re.findall(r"[^\s\[\],\"']+\.md\b", m.group(1)):
                check_target(f, rel, doc_root, target, "frontmatter")

        in_inputs = False
        for line in lines_outside_fences(body):
            h = HEADING.match(line)
            if h:
                in_inputs = h.group(2).strip().lower() == "inputs"
                continue
            imp = IMPORT.match(line.strip())
            if imp:
                check_target(f, rel, doc_root, imp.group(1), "import")
            for m in LINK.finditer(line):
                target = m.group(1)[1:-1] if m.group(1).startswith("<") else m.group(1)
                check_target(f, rel, doc_root, target, "link")
            spans = command_spans(line)
            for m in AT_REF.finditer(line):
                if in_command(m.start(), spans):
                    continue
                check_target(f, rel, doc_root, m.group(1), "ref")
            if in_inputs and re.match(r"\s*[-*]\s", line):
                strict = "reference" in line.lower()
                for m in TICK.finditer(line):
                    p = m.group(1)
                    if not looks_like_path(p):
                        continue
                    report.checked += 1
                    hits = [(f.parent / p).resolve(), (root / p).resolve()]
                    if not any(h.exists() or (not strict and h.parent.is_dir()) for h in hits):
                        report.fail(rel, "input", f"`{p}`")

        if keep_out and any(p.search(f.read_text(encoding="utf-8-sig", errors="replace")) for p in keep_out):
            report.fail(rel, "keep-out", "the file contains a phrase from _meta/keep-out.txt")
        if args.quotes and f.name.lower() not in NOT_NOTES and sources:
            check_words_sections(report, rel, body, sources)
            check_quotes(report, rel, body, sources, args.show_cuts)

    if args.json:
        print(json.dumps({
            "root": root.as_posix(),
            "files": report.files,
            "checked": report.checked,
            "external": report.external,
            "broken": [{"file": a, "kind": b, "target": c} for a, b, c in report.broken],
            "warnings": report.warnings,
        }, indent=2, ensure_ascii=False))
        return 1 if report.broken else 0

    for rel, kind, target in report.broken:
        print(f"{rel}: {kind} {target}")
    if args.show_cuts:
        for where, quote, gaps in report.cuts:
            print(f"  cut in {where}: \"{quote[:80]}\" drops: " + " | ".join(g[:50] for g in gaps))
    if report.warnings:
        print(f"{len(report.warnings)} warning(s), read them:")
        for w in report.warnings:
            print("  " + w)
    print(
        f"{report.files} files, {report.checked} targets checked, "
        f"{len(report.broken)} broken, {report.external} cross-tree refs skipped"
    )
    return 1 if report.broken else 0


if __name__ == "__main__":
    sys.exit(main())
