#!/usr/bin/env python3
"""Filter what environment a non-secret shell subprocess inherits.

Standard library only. No daemon, no install.

    python3 -I tools/shell_env_scrub.py --strict --dropped          # names only
    python3 -I tools/shell_env_scrub.py --strict -- sh -c 'echo "$HOME"; echo "${ANTHROPIC_API_KEY:-unset}"'

**This is not a security boundary.** It keeps API keys, secrets and tokens out of
a subprocess so a model does not read them from that command's output by
accident. A process that wants the values can still open the files that hold
them. Never treat a run through this helper as a sandbox.

Policy keys, all optional:
  inherit                 "all" (default) | "core" | "none"
  ignore_default_excludes true (default) keeps *KEY*, *SECRET*, *TOKEN*;
                          false drops them
  exclude                 extra case-insensitive glob patterns to drop
  include_only            keep only names that match one of these patterns
  set                     name -> value to add or overwrite

Derived from microsoft/FreeHand (MIT), src/freehand/runtime/shellenv.py.
"""
from __future__ import annotations

import argparse
import fnmatch
import os
import sys

CORE_ENV = {
    "HOME", "LANG", "LC_ALL", "LC_CTYPE", "LOGNAME", "PATH", "SHELL", "TERM",
    "TMPDIR", "USER", "TZ",
}
DEFAULT_ENV_EXCLUDES = ("*KEY*", "*SECRET*", "*TOKEN*")
# A budget, not a credential: *TOKEN* is a coarse match, so these survive it.
NOT_SECRET_SUFFIXES = ("_TOKENS", "_TOKEN_LIMIT", "_TOKEN_COUNT")


def apply_policy(env, policy=None):
    """Return (kept, dropped_names). Dropped names are sorted; no value is read."""
    policy = policy or {}
    inherit = str(policy.get("inherit") or "all").lower()
    if inherit == "none":
        kept = {}
    elif inherit == "core":
        kept = {k: v for k, v in env.items() if k in CORE_ENV}
    else:
        kept = dict(env)
    patterns = list(DEFAULT_ENV_EXCLUDES) if policy.get("ignore_default_excludes", True) is False else []
    patterns += [str(p) for p in (policy.get("exclude") or []) if isinstance(p, str)]
    if patterns:
        pats = [p.upper() for p in patterns]

        def secret(name):
            return name.upper().endswith(NOT_SECRET_SUFFIXES) is False and any(
                fnmatch.fnmatchcase(name.upper(), p) for p in pats
            )

        kept = {k: v for k, v in kept.items() if not secret(k)}
    only = [str(p).upper() for p in (policy.get("include_only") or []) if isinstance(p, str)]
    if only:
        kept = {k: v for k, v in kept.items() if any(fnmatch.fnmatchcase(k.upper(), p) for p in only)}
    dropped = sorted(set(env) - set(kept) - set(policy.get("set") or {}))
    for k, v in (policy.get("set") or {}).items():
        if isinstance(k, str) and v is not None:
            kept[k] = str(v)
    return kept, dropped


def excluded_names(env, policy=None):
    """Names the policy drops, sorted. Prints no values."""
    return apply_policy(env, policy)[1]


def filter_env(env, policy=None):
    """Return a new environment dict filtered by policy."""
    return apply_policy(env, policy)[0]


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    p = argparse.ArgumentParser(
        description="Run or inspect a shell command with a filtered environment.",
    )
    p.add_argument("--strict", action="store_true",
                   help="drop *KEY*, *SECRET* and *TOKEN* (the policy is off by default)")
    p.add_argument("--inherit", choices=("all", "core", "none"), default="all")
    p.add_argument("--exclude", action="append", default=[], metavar="GLOB",
                   help="extra case-insensitive name pattern to drop (repeatable)")
    p.add_argument("--include-only", action="append", default=[], metavar="GLOB",
                   help="keep only names that match (repeatable)")
    p.add_argument("--set", action="append", default=[], metavar="NAME=VALUE")
    p.add_argument("--dropped", action="store_true", help="print the names dropped, then exit")
    p.add_argument("cmd", nargs=argparse.REMAINDER, help="-- command [args...]")
    args = p.parse_args(argv)

    sets = {}
    for item in args.set:
        name, sep, value = item.partition("=")
        if not sep or not name:
            print(f"shell_env_scrub: --set wants NAME=VALUE, got {item!r}", file=sys.stderr)
            return 2
        sets[name] = value
    policy = {
        "inherit": args.inherit,
        "ignore_default_excludes": not args.strict,
        "exclude": args.exclude,
        "include_only": args.include_only,
        "set": sets,
    }
    env = filter_env(dict(os.environ), policy)

    if args.dropped:
        dropped = excluded_names(dict(os.environ), policy)
        print(f"{len(dropped)} name(s) dropped:")
        for name in dropped:
            print("  " + name)
        return 0

    cmd = args.cmd[1:] if args.cmd[:1] == ["--"] else args.cmd
    if not cmd:
        print("shell_env_scrub: no command; use -- command [args...] or --dropped", file=sys.stderr)
        return 2
    try:
        os.execvpe(cmd[0], cmd, env)
    except FileNotFoundError:
        print(f"shell_env_scrub: {cmd[0]}: command not found", file=sys.stderr)
        return 127
    except PermissionError:
        print(f"shell_env_scrub: {cmd[0]}: permission denied", file=sys.stderr)
        return 126


if __name__ == "__main__":
    sys.exit(main())
