#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
SRC="$REPO_ROOT/skills"
DST="${CODEX_SKILLS_DIR:-${CODEX_HOME:-$HOME/.codex}/skills}"
CHECK_ONLY=0
PRUNE=0
MANIFEST_NAME=".metforge-install.txt"

usage() {
  printf '%s\n' \
    "Usage: scripts/install-codex-skills.sh [--check] [--prune] [--dest PATH]" \
    "" \
    "  --check      Compare installed MetForge skills without changing them." \
    "  --prune      Remove obsolete skills previously installed by this script." \
    "  --dest PATH  Override the Codex skills directory."
}

die() {
  printf 'error: %s\n' "$*" >&2
  exit 1
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --check) CHECK_ONLY=1 ;;
    --prune) PRUNE=1 ;;
    --dest)
      shift
      [ "$#" -gt 0 ] || die "--dest requires a directory"
      DST="$1"
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *) die "unknown argument: $1" ;;
  esac
  shift
done

[ -d "$SRC" ] || die "skills directory not found: $SRC"
command -v diff >/dev/null 2>&1 || die "diff is required"

skill_names() {
  for path in "$SRC"/*/; do
    [ -d "$path" ] || continue
    [ -f "$path/SKILL.md" ] || die "missing SKILL.md in $path"
    basename "$path"
  done | sort
}

verify() {
  local status=0
  while IFS= read -r name; do
    if [ ! -d "$DST/$name" ]; then
      printf 'MISSING  %s\n' "$name"
      status=1
    elif diff -qr "$SRC/$name" "$DST/$name" >/dev/null; then
      printf 'MATCH    %s\n' "$name"
    else
      printf 'DIFF     %s\n' "$name"
      status=1
    fi
  done <<< "$names"
  return "$status"
}

names="$(skill_names)"
manifest="$DST/$MANIFEST_NAME"
obsolete_skills() {
  [ -f "$manifest" ] || return 0
  while IFS= read -r old_name; do
    [[ "$old_name" =~ ^metforge-[a-z0-9-]+$ ]] || continue
    [ -d "$DST/$old_name" ] || continue
    if ! grep -Fxq -- "$old_name" <<< "$names"; then
      printf '%s\n' "$old_name"
    fi
  done < "$manifest"
}
obsolete="$(obsolete_skills)"

if [ "$CHECK_ONLY" -eq 1 ]; then
  status=0
  verify || status=1
  if [ -n "$obsolete" ]; then
    while IFS= read -r old_name; do
      printf 'OBSOLETE %s (use --prune)\n' "$old_name"
    done <<< "$obsolete"
    status=1
  fi
  exit "$status"
fi

mkdir -p "$DST"
command -v rsync >/dev/null 2>&1 || die "rsync is required for installation"

while IFS= read -r name; do
  mkdir -p "$DST/$name"
  rsync -a --delete "$SRC/$name/" "$DST/$name/"
  printf 'INSTALLED %s\n' "$name"
done <<< "$names"

if [ -n "$obsolete" ]; then
  while IFS= read -r old_name; do
    if [ "$PRUNE" -eq 1 ]; then
      rm -rf -- "$DST/$old_name"
      printf 'PRUNED    %s\n' "$old_name"
    else
      printf 'RETAINED  %s (use --prune)\n' "$old_name"
    fi
  done <<< "$obsolete"
fi

{
  printf '# Managed by MetForge\n'
  printf '%s\n' "$names"
  if [ "$PRUNE" -eq 0 ] && [ -n "$obsolete" ]; then
    printf '%s\n' "$obsolete"
  fi
} > "$manifest"

verify
