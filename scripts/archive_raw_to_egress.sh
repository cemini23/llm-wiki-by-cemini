#!/usr/bin/env bash
# archive_raw_to_egress.sh — post-ingest raw source archive (federation-wide).
#
# Replaces laptop .local/archives/research/ and sibling raw-sources/ retention.
# Librarian bulk host deleted 2026-06-14; canonical cold store is egress-fi.
#
# Usage:
#   bash scripts/archive_raw_to_egress.sh --wiki-id osint "research to be indexed/foo.pdf"
#   bash scripts/archive_raw_to_egress.sh --wiki-id gambling raw-sources/bar.pdf --keep-local
#
# Remote layout:
#   cemini-egress-fi:/opt/cemini-bulk/research/<wiki-id>/<basename>
#
# Source page Location field:
#   cemini-egress-fi:/opt/cemini-bulk/research/<wiki-id>/<basename>
#
# Wiki IDs (federation_paths.yaml): osint, ccc, seo, image-gen, gambling,
# game-dev, cybersec, 3d-printing

set -euo pipefail

# This script takes all input from arguments and reads nothing from stdin.
# ssh and scp DO read stdin, so a caller looping over a heredoc would have its
# file list drained by the first call and the loop would end after one iteration.
# That is how the K292 wave lost 9 of 10 papers before egress.
exec < /dev/null

EGRESS_HOST="${CEMINI_EGRESS_HOST:-cemini-egress-fi}"
REMOTE_BASE="${CEMINI_EGRESS_BULK:-/opt/cemini-bulk/research}"
KEEP_LOCAL=0
ALLOW_CROSS=0
WIKI_ID=""
DRY_RUN=0
VALID_WIKI_IDS="osint ccc seo image-gen gambling game-dev cybersec 3d-printing"

# Publication slug -> owning wiki. Generic feed prefixes do not imply osint.
# Longest names must be tried before their prefixes, so this list is ordered.
KNOWN_PUBS="the-closing-line event-horizon outlier-weekly seceng-weekly pragmatic-engineer sterling-sky latent-space capital-flows glitchspx apricitas moontower addy-osmani sparktoro tldrsec wublock secpro klement kyla lily-ray"

publication_wiki() {
  case "$1" in
    event-horizon|outlier-weekly|the-closing-line) echo gambling ;;
    secpro|tldrsec|seceng-weekly)               echo cybersec ;;
    latent-space|pragmatic-engineer)             echo ccc ;;
    sterling-sky|sparktoro)                      echo seo ;;
    wublock|klement|capital-flows|moontower|glitchspx|kyla|lily-ray|apricitas|addy-osmani) echo osint ;;
    *) return 1 ;;
  esac
}

# Tailnet keepalive (added 2026-10-08). The egress host is reached over
# Tailscale, and an idle link can go quiet mid-transfer — which makes scp sit
# on a dead connection until the TCP timeout, so the caller's loop dies with no
# FAILED line and a half-written remote file. 15s x 4 = fail in ~60s instead.
# Applied to every ssh/scp here, not just the transfer.
SSH_OPTS=(-o ServerAliveInterval=15 -o ServerAliveCountMax=4)

usage() {
  cat <<'EOF'
Usage: archive_raw_to_egress.sh [--wiki-id <id>] <local-file> [--keep-local]

  --wiki-id   Federation wiki id (osint, ccc, seo, image-gen, gambling,
              game-dev, cybersec, 3d-printing). Optional only for a generic
              feed whose publication slug is in the known map; required for
              every other generic feed.
  --keep-local  Do not delete the local file after successful scp
  --allow-cross-wiki
                Allow an explicit --wiki-id that differs from the publication
                map. Use only for a deliberate exception.
  --dry-run   Resolve the wiki id and exit without touching the network.

Environment:
  CEMINI_EGRESS_HOST  SSH alias (default: cemini-egress-fi)
  CEMINI_EGRESS_BULK  Remote research root (default: /opt/cemini-bulk/research)
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --wiki-id)
      WIKI_ID="${2:?--wiki-id requires a value}"
      shift 2
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    --keep-local)
      KEEP_LOCAL=1
      shift
      ;;
    --allow-cross-wiki)
      ALLOW_CROSS=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    --)
      shift
      break
      ;;
    -*)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 2
      ;;
    *)
      # Capture the first positional here rather than `break`-ing: the documented
      # usage puts flags AFTER the filename, and breaking made everything past it
      # unreachable -- which silently disabled --keep-local and deleted the file.
      if [[ -z "${LOCAL_FILE:-}" ]]; then
        LOCAL_FILE="$1"
        shift
      else
        echo "Unexpected argument: $1" >&2
        usage >&2
        exit 2
      fi
      ;;
  esac
done

LOCAL_FILE="${LOCAL_FILE:-}"
PROCESSED=0
if [[ -z "$LOCAL_FILE" ]]; then
  usage >&2
  exit 2
fi

# An unmatched glob reaches the script as a literal pattern. Fail loudly instead
# of letting a later stat or scp decide what happened.
case "$LOCAL_FILE" in
  *[\*\?\[]*)
    if [[ ! -e "$LOCAL_FILE" ]]; then
      echo "archive_raw_to_egress: unmatched glob or literal pattern: $LOCAL_FILE" >&2
      echo "No file matched. Pass a real path, or expand the pattern before the call." >&2
      exit 1
    fi
    ;;
esac

if [[ ! -f "$LOCAL_FILE" ]]; then
  echo "archive_raw_to_egress: file not found: $LOCAL_FILE" >&2
  exit 1
fi

if [[ ! -r "$LOCAL_FILE" ]]; then
  echo "archive_raw_to_egress: file is not readable: $LOCAL_FILE" >&2
  exit 1
fi

BASENAME="$(basename "$LOCAL_FILE")"

# --- generic feed publication map (2026-12-12) -------------------------
# A `substack-rss-*` or `newsletter-rss-*` prefix does not identify the owning
# wiki. Resolve it from the publication slug. Unknown slugs fail closed.
GENERIC=0
case "$BASENAME" in
  substack-rss-*|newsletter-rss-*) GENERIC=1 ;;
esac

if [[ "$GENERIC" -eq 1 ]]; then
  PUB=""
  for p in $KNOWN_PUBS; do
    case "$BASENAME" in
      "substack-rss-${p}-"*|"newsletter-rss-${p}-"*) PUB="$p"; break ;;
    esac
  done
  if [[ -n "$PUB" ]]; then
    DERIVED="$(publication_wiki "$PUB")" || DERIVED=""
    if [[ -z "$WIKI_ID" ]]; then
      WIKI_ID="$DERIVED"
      echo "==> derived --wiki-id ${WIKI_ID} from feed slug ${PUB}" >&2
    elif [[ "$WIKI_ID" != "$DERIVED" && "$ALLOW_CROSS" -eq 0 ]]; then
      cat >&2 <<ERR
archive_raw_to_egress: wiki-id does not match the publication map.
  file         $BASENAME
  publication  $PUB
  --wiki-id    $WIKI_ID
  expected     $DERIVED
Re-run with --wiki-id $DERIVED, or --allow-cross-wiki to override.
ERR
      exit 2
    fi
  elif [[ -z "$WIKI_ID" ]]; then
    cat >&2 <<ERR
archive_raw_to_egress: generic feed has no mapped publication slug.
  file  $BASENAME
Pass an explicit --wiki-id for this file. Valid ids:
  $VALID_WIKI_IDS
Known publication slugs:
  $KNOWN_PUBS
Add the publication to KNOWN_PUBS and publication_wiki() if it recurs.
ERR
    exit 2
  fi
fi

if [[ -z "$WIKI_ID" ]]; then
  echo "archive_raw_to_egress: --wiki-id is required for non-generic files." >&2
  echo "Valid ids: $VALID_WIKI_IDS" >&2
  exit 2
fi

case " $VALID_WIKI_IDS " in
  *" $WIKI_ID "*) ;;
  *)
    echo "archive_raw_to_egress: invalid --wiki-id '$WIKI_ID'." >&2
    echo "Valid ids: $VALID_WIKI_IDS" >&2
    exit 2
    ;;
esac

if [[ "$DRY_RUN" -eq 1 ]]; then
  echo "DRY_RUN wiki_id=$WIKI_ID file=$LOCAL_FILE"
  exit 0
fi

REMOTE_DIR="${REMOTE_BASE}/${WIKI_ID}"
REMOTE_PATH="${REMOTE_DIR}/${BASENAME}"

# --- tailnet preflight (2026-10-01; queue fallback 2026-11-16) ----------
# The egress host is Tailscale-only; public SSH is UFW-closed. A 3s probe
# decides fast. If the host is unreachable (tailnet down or a Hetzner billing
# hold), do not fail the ingest gate: queue the raw locally and exit 0.
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
QUEUE_ROOT="${REPO_ROOT}/research to be indexed/_pending_egress_sync/${WIKI_ID}"
if ! ssh "${SSH_OPTS[@]}" -o ConnectTimeout=3 -o BatchMode=yes "$EGRESS_HOST" true 2>/dev/null; then
  mkdir -p "$QUEUE_ROOT"
  if [[ "$KEEP_LOCAL" -eq 1 ]]; then
    cp -p "$LOCAL_FILE" "$QUEUE_ROOT/${BASENAME}"
  else
    mv "$LOCAL_FILE" "$QUEUE_ROOT/${BASENAME}"
  fi
  if [[ ! -f "${QUEUE_ROOT}/${BASENAME}" ]]; then
    echo "archive_raw_to_egress: queue copy missing after move: ${QUEUE_ROOT}/${BASENAME}" >&2
    exit 1
  fi
  PROCESSED=1
  echo "QUEUED_FOR_EGRESS_SYNC: ${EGRESS_HOST} unreachable (tailnet down or billing hold)"
  echo "  queued: ${QUEUE_ROOT}/${BASENAME}"
  echo "  replay: bash scripts/archive_raw_to_egress.sh --wiki-id ${WIKI_ID} '${QUEUE_ROOT}/${BASENAME}'"
  exit 0
fi

echo "==> Ensure ${EGRESS_HOST}:${REMOTE_DIR}"
ssh "${SSH_OPTS[@]}" "$EGRESS_HOST" "mkdir -p '${REMOTE_DIR}'"

echo "==> scp ${LOCAL_FILE} → ${EGRESS_HOST}:${REMOTE_PATH}"
scp "${SSH_OPTS[@]}" "$LOCAL_FILE" "${EGRESS_HOST}:${REMOTE_PATH}"

echo "==> verify remote size"
REMOTE_SIZE="$(ssh "${SSH_OPTS[@]}" "$EGRESS_HOST" "stat -c%s '${REMOTE_PATH}' 2>/dev/null || stat -f%z '${REMOTE_PATH}'")"
LOCAL_SIZE="$(stat -c%s "$LOCAL_FILE" 2>/dev/null || stat -f%z "$LOCAL_FILE")"
if [[ "$REMOTE_SIZE" != "$LOCAL_SIZE" ]]; then
  echo "archive_raw_to_egress: size mismatch local=${LOCAL_SIZE} remote=${REMOTE_SIZE}" >&2
  exit 1
fi
PROCESSED=1

if [[ "$KEEP_LOCAL" -eq 0 ]]; then
  rm -f "$LOCAL_FILE"
  echo "==> removed local copy: $LOCAL_FILE"
else
  echo "==> kept local copy (--keep-local)"
fi

if [[ "$PROCESSED" -ne 1 ]]; then
  echo "archive_raw_to_egress: no file was archived" >&2
  exit 1
fi

echo "Canonical: ${EGRESS_HOST}:${REMOTE_PATH}"
