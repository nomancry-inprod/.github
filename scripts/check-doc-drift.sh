#!/usr/bin/env bash
# Git-based documentation drift detector for nomancry-inprod repositories.
# Reads a TSV file (code_path<TAB>doc_path) and reports: current | stale | can't tell.
set -euo pipefail

map_file="${1:-docs/drift-map.tsv}"
strict_mode="${2:-}"

if [ ! -f "$map_file" ]; then
  echo "check-doc-drift: map file not found: $map_file" >&2
  exit 1
fi

shallow_file="$(git rev-parse --git-path shallow)"
stale_count=0
unknown_count=0
current_count=0

while IFS=$'\t' read -r code_path doc_path; do
  [[ -z "${code_path:-}" || "$code_path" =~ ^# ]] && continue
  if [ -z "${doc_path:-}" ]; then
    echo "can't tell: malformed row (missing doc_path for $code_path)"
    unknown_count=$((unknown_count + 1))
    continue
  fi

  code="$(git log -1 --format=%H -- "$code_path" 2>/dev/null || true)"
  doc="$(git log -1 --format=%H -- "$doc_path" 2>/dev/null || true)"

  if [ -z "$code" ] || [ -z "$doc" ]; then
    echo "can't tell: no commit touches $code_path or $doc_path"
    unknown_count=$((unknown_count + 1))
  elif [ -f "$shallow_file" ] && grep -qx -e "$code" -e "$doc" "$shallow_file"; then
    echo "can't tell: shallow clone boundary hit ($code_path <-> $doc_path); fetch full history"
    unknown_count=$((unknown_count + 1))
  elif [ "$code" = "$doc" ]; then
    echo "current: $doc_path (changed together with $code_path)"
    current_count=$((current_count + 1))
  elif git merge-base --is-ancestor "$doc" "$code" 2>/dev/null; then
    echo "stale: $code_path changed after $doc_path"
    stale_count=$((stale_count + 1))
  elif git merge-base --is-ancestor "$code" "$doc" 2>/dev/null; then
    echo "current: $doc_path updated after $code_path"
    current_count=$((current_count + 1))
  else
    echo "can't tell: divergent or unordered history ($code_path <-> $doc_path)"
    unknown_count=$((unknown_count + 1))
  fi
done < "$map_file"

echo "summary: current=$current_count stale=$stale_count cant_tell=$unknown_count"

if [ "$strict_mode" = "--strict" ] && [ "$stale_count" -gt 0 ]; then
  exit 1
fi
