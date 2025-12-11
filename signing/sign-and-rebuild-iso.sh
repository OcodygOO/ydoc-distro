#!/usr/bin/env bash
set -euo pipefail

# Prototype: build an ISO from a directory or sign an existing ISO image
# Usage: sign-and-rebuild-iso.sh <iso-or-dir>
TARGET="$1"
GPG_KEY_ID="${GPG_KEY_ID:-}"

if [ -z "$TARGET" ]; then
  echo "Usage: $0 <iso-file-or-directory>"
  exit 2
fi

if [ -d "$TARGET" ]; then
  # Build an ISO if xorriso is available
  if command -v xorriso >/dev/null 2>&1; then
    OUTISO="$(pwd)/build/iso/$(basename "${TARGET%/}").iso"
    mkdir -p "$(dirname "$OUTISO")"
    xorriso -as mkisofs -o "$OUTISO" -J -r "$TARGET"
    ISO="$OUTISO"
    echo "Built ISO: $ISO"
  else
    echo "xorriso not found; cannot build ISO from directory"
    exit 3
  fi
else
  ISO="$TARGET"
fi

if [ -z "$GPG_KEY_ID" ]; then
  echo "GPG_KEY_ID not set; skipping ISO signing"
else
  gpg --output "$ISO.sig" --detach-sign --local-user "$GPG_KEY_ID" "$ISO"
  echo "Signed: $ISO.sig"
fi

# Rebuild package repo index if present in build/iso/repo
if [ -d "$(dirname "$ISO")/repo" ]; then
  python ../tools/make-index.py --repo "$(dirname "$ISO")/repo"
fi

echo "Done."
