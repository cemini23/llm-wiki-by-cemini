"""Shared helpers for Macro Charts RSS + email inbox drops."""

from __future__ import annotations

import html
import json
import re
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

REPO_ROOT = Path(__file__).resolve().parent.parent
INBOX = REPO_ROOT / "research to be indexed"
DEFAULT_STATE_PATH = REPO_ROOT / ".local/state/macro-charts-posts.json"


def slugify(text: str, max_len: int = 48) -> str:
    s = re.sub(r"[^\w\s-]", "", text.lower())
    s = re.sub(r"[\s_]+", "-", s).strip("-")
    return (s[:max_len] or "issue").rstrip("-")


def html_to_text(fragment: str) -> str:
    text = re.sub(r"(?is)<(script|style).*?>.*?</\1>", " ", fragment)
    text = re.sub(r"(?i)<br\s*/?>", "\n", text)
    text = re.sub(r"(?i)</p>", "\n\n", text)
    text = re.sub(r"(?i)</h[1-6]>", "\n\n", text)
    text = re.sub(r"<[^>]+>", " ", text)
    return html.unescape(re.sub(r"[ \t]+\n", "\n", text)).strip()


def normalize_post_url(url: str) -> str:
    parsed = urlparse(url.strip())
    path = parsed.path.rstrip("/")
    return f"{parsed.netloc.lower()}{path}"


def post_slug_from_url(url: str) -> str:
    m = re.search(r"/p/([a-zA-Z0-9_-]+)", url)
    return m.group(1) if m else slugify(url)


def read_post_state(path: Path = DEFAULT_STATE_PATH) -> dict[str, Any]:
    if not path.is_file():
        return {"posts": {}}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if "posts" not in data:
            data["posts"] = {}
        return data
    except (json.JSONDecodeError, OSError):
        return {"posts": {}}


def write_post_state(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True), encoding="utf-8")


def post_already_exported(state: dict[str, Any], url: str, *, prefer_source: str | None = None) -> bool:
    """Return True if we should skip exporting this URL.

    Email (paid) exports win over RSS when the same post URL was only captured as RSS.
    """
    key = normalize_post_url(url)
    entry = (state.get("posts") or {}).get(key)
    if not entry:
        return False
    if prefer_source == "email" and str(entry.get("source", "")).startswith("rss"):
        return False
    return True


def title_date_key(title: str, date_part: str) -> str:
    """Identity of a post that survives a re-slug.

    Substack re-slugs published posts, so the same article can arrive twice
    under different URLs. Tokens are sorted because the re-slug also reorders
    the words. The match is exact rather than fuzzy on purpose: a near-match
    would suppress a genuinely new post, which costs more than a missed
    duplicate.
    """
    tokens = re.findall(r"[a-z0-9]+", (title or "").lower())
    return f"{' '.join(sorted(tokens))}|{date_part}"


def post_already_exported_title(
    state: dict[str, Any], title: str, date_part: str
) -> bool:
    """Return True if a post with this title and date was already exported."""
    key = title_date_key(title, date_part)
    return key in (state.get("title_keys") or {})


def record_post_export(
    state: dict[str, Any],
    url: str,
    *,
    source: str,
    filename: str,
    title: str | None = None,
    date_part: str | None = None,
) -> None:
    key = normalize_post_url(url)
    state.setdefault("posts", {})[key] = {
        "source": source,
        "filename": filename,
        "url": url,
    }
    if title and date_part:
        state.setdefault("title_keys", {})[title_date_key(title, date_part)] = filename


_INBOX_TEXT_CACHE: dict[Path, str] | None = None
_NEWSLETTER_PREFIXES = ("macro-charts-", "substack-rss-", "newsletter-rss-")


def _inbox_texts() -> dict[Path, str]:
    """Every newsletter file under the inbox tree, read once per process.

    The holding area nests its files by domain
    (`_ingested-awaiting-archive/<domain>/`), so a flat glob saw none of the
    posts that were ingested but not yet archived. Without this, a lost state
    file re-exports every recent post.
    """
    global _INBOX_TEXT_CACHE
    if _INBOX_TEXT_CACHE is not None:
        return _INBOX_TEXT_CACHE
    out: dict[Path, str] = {}
    if INBOX.is_dir():
        for path in INBOX.rglob("*.md"):
            if any(part.startswith(".") for part in path.relative_to(INBOX).parts):
                continue
            if not path.name.startswith(_NEWSLETTER_PREFIXES):
                continue
            out[path] = path.read_text(encoding="utf-8", errors="replace")
    _INBOX_TEXT_CACHE = out
    return out


def inbox_has_url(url: str) -> bool:
    slug = post_slug_from_url(url)
    for path, text in _inbox_texts().items():
        if url in text or slug in path.name:
            return True
    return False


def _inbox_source_title(text: str) -> str | None:
    """The post's own title, without the feed-name prefix the frontmatter adds."""
    m = re.search(r"^source_title:[ \t]*[\"']?(.+?)[\"']?[ \t]*$", text, re.M)
    if m:
        return m.group(1)
    m = re.search(r"^title:[ \t]*[\"']?(.+?)[\"']?[ \t]*$", text, re.M)
    if not m:
        return None
    raw = m.group(1)
    return raw.rsplit(" — ", 1)[-1] if " — " in raw else raw


def inbox_has_title_date(title: str, date_part: str) -> bool:
    """Return True if an inbox file for this date already carries this title.

    Covers the re-slug case the URL check cannot see: the same article cannot
    share both a date and a token-for-token title with a different post.
    """
    key = title_date_key(title, date_part)
    for path, text in _inbox_texts().items():
        if date_part not in path.name:
            continue
        candidate = _inbox_source_title(text)
        if candidate and title_date_key(candidate, date_part) == key:
            return True
    return False


def trigger_inbox_notify() -> None:
    import subprocess

    script = REPO_ROOT / "scripts" / "inbox_notify.sh"
    if script.is_file():
        subprocess.run(["/bin/bash", str(script)], check=False)


def is_rss_teaser_only(html_content: str, plain: str, link: str = "") -> bool:
    """Substack free RSS items often end with a Read more link when body is truncated."""
    blob = f"{html_content}\n{plain}\n{link}".lower()
    if "read more" not in blob:
        return False
    return "/p/" in blob or "substack.com" in blob
