#!/usr/bin/env python3
"""Build the local gh pre-fetch manifest that Gates #5-#7 treat as ground truth."""

from __future__ import annotations

import argparse
import base64
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from urllib.parse import urlparse

GITHUB_RE = re.compile(r"^https?://(?:www\.)?github\.com/([^/\s]+)/([^/#?\s]+)", re.I)
ENV_ASSIGN_RE = re.compile(r"^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=", re.M)
ENV_WORD_RE = re.compile(r"\b([A-Z][A-Z0-9_]{2,})\b")
ENV_PATTERNS = [
    re.compile(r".*_KEY$"),
    re.compile(r".*_TOKEN$"),
    re.compile(r".*_SECRET$"),
    re.compile(r"^OPENAI"),
    re.compile(r"^ANTHROPIC"),
    re.compile(r"^GEMINI"),
    re.compile(r"^PERPLEXITY"),
    re.compile(r"^DATAFORSEO"),
    re.compile(r"^SERP"),
]
TARGET_FILES = (
    ".env.example",
    ".dev.vars.example",
    "pyproject.toml",
    "requirements.txt",
    "package.json",
    "Cargo.toml",
)
README_LIMIT = 2500
SKIP_STATUSES = {"EMPTY_REPO", "NOT_FOUND_OR_PRIVATE", "RATE_LIMITED", "ERROR", "GH_CLI_MISSING"}


def run_gh(args: list[str]) -> tuple[object | None, str | None]:
    try:
        proc = subprocess.run(
            ["gh", *args], capture_output=True, text=True, timeout=60
        )
    except FileNotFoundError:
        return None, "GH_CLI_MISSING"
    except subprocess.TimeoutExpired:
        return None, "GH_TIMEOUT"
    if proc.returncode != 0:
        err = (proc.stderr or proc.stdout or "").strip()
        return None, err or f"gh exited {proc.returncode}"
    try:
        return json.loads(proc.stdout), None
    except json.JSONDecodeError:
        return None, "GH_BAD_JSON"


def classify_error(err: str) -> str:
    low = err.lower()
    if "rate limit" in low:
        return "RATE_LIMITED"
    if any(tok in low for tok in ("not found", "404", "forbidden", "403")):
        return "NOT_FOUND_OR_PRIVATE"
    return "ERROR"


def match_env(name: str) -> bool:
    upper = name.upper()
    return any(p.match(upper) for p in ENV_PATTERNS)


def fetch_readme(owner: str, repo: str) -> tuple[str, str | None]:
    data, err = run_gh(["api", f"repos/{owner}/{repo}/readme"])
    if err or not isinstance(data, dict):
        return "", err
    content = data.get("content") or ""
    if not content or data.get("encoding") != "base64":
        return "", "README_NO_CONTENT"
    try:
        text = base64.b64decode(content).decode("utf-8", "replace")
    except (ValueError, TypeError):
        return "", "README_DECODE_FAILED"
    return clean_readme(text), None


def clean_readme(text: str) -> str:
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"<img\b[^>]*>", "", text, flags=re.I)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()[:README_LIMIT]


def fetch_file(owner: str, repo: str, path: str) -> str:
    data, err = run_gh(["api", f"repos/{owner}/{repo}/contents/{path}"])
    if err or not isinstance(data, dict):
        return ""
    content = data.get("content") or ""
    if not content or data.get("encoding") != "base64":
        return ""
    try:
        return base64.b64decode(content).decode("utf-8", "replace")
    except (ValueError, TypeError):
        return ""


def list_root(owner: str, repo: str) -> set[str]:
    data, err = run_gh(["api", f"repos/{owner}/{repo}/contents"])
    if err or not isinstance(data, list):
        return set()
    return {item.get("name", "") for item in data if isinstance(item, dict)}


def extract_env_vars(files: dict[str, str]) -> list[str]:
    found: set[str] = set()
    for name, text in files.items():
        if name in (".env.example", ".dev.vars.example"):
            for var in ENV_ASSIGN_RE.findall(text):
                if match_env(var):
                    found.add(var)
        for word in ENV_WORD_RE.findall(text):
            if match_env(word):
                found.add(word)
    return sorted(found)


def package_names(lines: list[str]) -> list[str]:
    names = []
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("-"):
            continue
        name = re.split(r"[<>=!~\[; ]", line, maxsplit=1)[0].strip()
        if name:
            names.append(name)
    return names


def dep_summary(files: dict[str, str]) -> str:
    if "requirements.txt" in files:
        names = package_names(files["requirements.txt"].splitlines())
        return "python: stdlib-only" if not names else format_deps("python", names)

    if "pyproject.toml" in files:
        text = files["pyproject.toml"]
        block = re.search(r"(?ms)^\s*dependencies\s*=\s*\[(.*?)\]", text)
        names = (
            package_names(re.findall(r"[\"']([^\"']+)[\"']", block.group(1)))
            if block
            else []
        )
        if not names:
            poetry = re.search(
                r"(?ms)^\[tool\.poetry\.dependencies\](.*?)(?:^\[|\Z)", text
            )
            if poetry:
                names = [
                    line.split("=")[0].strip()
                    for line in poetry.group(1).splitlines()
                    if "=" in line and not line.strip().startswith("python")
                ]
        return "python: stdlib-only" if not names else format_deps("python", names)

    if "package.json" in files:
        try:
            pkg = json.loads(files["package.json"])
        except json.JSONDecodeError:
            return "node: unparsed package.json"
        names = list(pkg.get("dependencies", {})) + list(pkg.get("devDependencies", {}))
        return "node: no deps" if not names else format_deps("node", names)

    if "Cargo.toml" in files:
        section = re.search(r"(?ms)^\[dependencies\](.*?)(?:^\[|\Z)", files["Cargo.toml"])
        names = [
            line.split("=")[0].strip()
            for line in (section.group(1).splitlines() if section else [])
            if "=" in line
        ]
        return "rust: no deps" if not names else format_deps("rust", names)

    return "unknown"


def format_deps(kind: str, names: list[str]) -> str:
    shown = ", ".join(names[:5])
    more = f", +{len(names) - 5} more" if len(names) > 5 else ""
    return f"{kind}: {len(names)} deps ({shown}{more})"


def prefetch_repo(url: str, rate_limited: bool) -> dict:
    match = GITHUB_RE.match(url)
    if not match:
        return {"url": url, "status": "NOT_GITHUB"}
    owner, repo = match.group(1), match.group(2).removesuffix(".git")
    entry: dict = {
        "url": url,
        "owner": owner,
        "repo": repo,
        "status": "ERROR",
        "size_kb": None,
        "stars": None,
        "open_issues": None,
        "pushed_at": None,
        "created_at": None,
        "archived": None,
        "is_template": None,
        "license": None,
        "language": None,
        "description": None,
        "default_branch": None,
        "env_vars": [],
        "dependencies": "unknown",
        "readme_excerpt": "",
        "errors": [],
    }
    if rate_limited:
        entry["status"] = "RATE_LIMITED"
        entry["errors"].append("Skipped: GitHub API rate limit already hit in this batch")
        return entry

    data, err = run_gh(["api", f"repos/{owner}/{repo}"])
    if err:
        entry["status"] = classify_error(err)
        entry["errors"].append(err)
        return entry
    if not isinstance(data, dict):
        entry["status"] = "ERROR"
        entry["errors"].append("Unexpected gh api response")
        return entry

    license_obj = data.get("license") or {}
    entry.update(
        size_kb=data.get("size"),
        stars=data.get("stargazers_count"),
        open_issues=data.get("open_issues_count"),
        pushed_at=data.get("pushed_at"),
        created_at=data.get("created_at"),
        archived=data.get("archived"),
        is_template=data.get("is_template"),
        license=license_obj.get("spdx_id") if isinstance(license_obj, dict) else None,
        language=data.get("language"),
        description=data.get("description"),
        default_branch=data.get("default_branch"),
    )

    if entry["size_kb"] == 0:
        entry["status"] = "EMPTY_REPO"
        return entry
    if entry["archived"]:
        entry["status"] = "ARCHIVED"
        return entry

    entry["status"] = "OK"

    readme, readme_err = fetch_readme(owner, repo)
    if readme_err:
        entry["errors"].append(readme_err)
    entry["readme_excerpt"] = readme

    files: dict[str, str] = {}
    root_files = list_root(owner, repo)
    for name in TARGET_FILES:
        if name in root_files:
            content = fetch_file(owner, repo, name)
            if content:
                files[name] = content
    entry["env_vars"] = extract_env_vars(files)
    entry["dependencies"] = dep_summary(files)
    return entry


def load_urls(path: str | None) -> list[str]:
    if path and path != "-":
        with open(path, encoding="utf-8") as handle:
            raw = handle.read()
    else:
        raw = sys.stdin.read()
    urls = []
    seen = set()
    for line in raw.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line not in seen:
            seen.add(line)
            urls.append(line)
    return urls


def is_github(url: str) -> bool:
    parsed = urlparse(url)
    return parsed.netloc.lower().removeprefix("www.") == "github.com" and bool(GITHUB_RE.match(url))


def render_markdown(repos: list[dict], non_github: list[str]) -> str:
    lines = ["# Eval batch pre-fetch manifest", ""]
    lines.append(f"Generated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}")
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append("| URL | Status | Size (KB) | Stars | License | Language | Pushed | API Keys Detected |")
    lines.append("|---|---|---|---|---|---|---|---|")
    for item in repos:
        keys = ", ".join(item["env_vars"]) or "none"
        lines.append(
            "| {url} | {status} | {size} | {stars} | {lic} | {lang} | {pushed} | {keys} |".format(
                url=item["url"],
                status=item["status"],
                size=item["size_kb"] if item["size_kb"] is not None else "—",
                stars=item["stars"] if item["stars"] is not None else "—",
                lic=item["license"] or "—",
                lang=item["language"] or "—",
                pushed=(item["pushed_at"] or "—")[:10],
                keys=keys,
            )
        )

    lines += ["", "## READY_FOR_EVAL", ""]
    ready = [item["url"] for item in repos if item["status"] not in SKIP_STATUSES]
    lines += [f"- {url}" for url in ready] or ["- none"]

    lines += ["", "## Repos", ""]
    for item in repos:
        lines += [f"### {item['owner']}/{item['repo']}", ""]
        lines.append(f"- URL: {item['url']}")
        lines.append(f"- Status: {item['status']}")
        lines.append(f"- Size: {item['size_kb']} KB")
        lines.append(f"- Stars: {item['stars']}")
        lines.append(f"- Open issues: {item['open_issues']}")
        lines.append(f"- License: {item['license'] or 'NOT FOUND'}")
        lines.append(f"- Language: {item['language'] or 'NOT FOUND'}")
        lines.append(f"- Pushed: {item['pushed_at'] or 'NOT FOUND'}")
        lines.append(f"- Created: {item['created_at'] or 'NOT FOUND'}")
        lines.append(f"- Archived: {item['archived']}")
        lines.append(f"- Template: {item['is_template']}")
        lines.append(f"- Default branch: {item['default_branch'] or 'NOT FOUND'}")
        lines.append(f"- Description: {item['description'] or 'none'}")
        lines.append(f"- Env vars: {', '.join(item['env_vars']) or 'none'}")
        lines.append(f"- Dependencies: {item['dependencies']}")
        if item["errors"]:
            lines.append(f"- Errors: {'; '.join(item['errors'])}")
        if item["readme_excerpt"]:
            lines += ["", "README excerpt:", "", "```text", item["readme_excerpt"], "```"]
        lines.append("")

    lines += ["## Non-GitHub URLs", ""]
    lines += [f"- {url}" for url in non_github] or ["- none"]
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a local gh pre-fetch manifest for the Multi-Wiki Evaluator."
    )
    parser.add_argument(
        "input", nargs="?", help="File of URLs, one per line. Omit or use - for stdin."
    )
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON.")
    args = parser.parse_args()

    urls = load_urls(args.input)
    github_urls = [u for u in urls if is_github(u)]
    non_github = [u for u in urls if not is_github(u)]

    repos = []
    rate_limited = False
    for url in github_urls:
        entry = prefetch_repo(url, rate_limited)
        if entry["status"] == "RATE_LIMITED" and entry.get("errors"):
            rate_limited = True
        repos.append(entry)

    if args.json:
        payload = {
            "generated": datetime.now(timezone.utc).isoformat(),
            "repos": repos,
            "non_github_urls": non_github,
            "ready_for_eval": [
                item["url"] for item in repos if item["status"] not in SKIP_STATUSES
            ],
        }
        print(json.dumps(payload, indent=2))
    else:
        print(render_markdown(repos, non_github))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
