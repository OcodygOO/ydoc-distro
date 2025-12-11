#!/usr/bin/env bash
set -euo pipefail

ISO=${1:-}
GPG_KEY_ID=${GPG_KEY_ID:-}
OUT=${2:-release}

mkdir -p "$OUT"
if [ -n "$ISO" ] && [ -f "$ISO" ]; then
  cp "$ISO" "$OUT/"
  if [ -n "$GPG_KEY_ID" ]; then
    gpg --output "$OUT/$(basename "$ISO").sig" --detach-sign --local-user "$GPG_KEY_ID" "$OUT/$(basename "$ISO")"
  fi
fi

# include repo if present
if [ -d build/iso/repo ]; then
  python tools/make-index.py --repo build/iso/repo
  cp -r build/iso/repo "$OUT/"
  if [ -n "$GPG_KEY_ID" ]; then
    gpg --output "$OUT/repo/index.json.sig" --detach-sign --local-user "$GPG_KEY_ID" "$OUT/repo/index.json"
  fi
fi

tar czf "$OUT.tgz" -C "$OUT" .
echo "Created release package: $OUT.tgz"
