#!/usr/bin/env bash
set -euo pipefail

ISO="$1"
GPG_KEY_ID="${GPG_KEY_ID:-}"
if [ -z "$ISO" ] || [ ! -f "$ISO" ]; then
  echo "Usage: $0 <iso> (set GPG_KEY_ID env or export it)"
  exit 2
fi
if [ -z "$GPG_KEY_ID" ]; then
  echo "GPG_KEY_ID not set. Export GPG_KEY_ID=id before running."
  exit 2
fi

gpg --output "$ISO.sig" --detach-sign --local-user "$GPG_KEY_ID" "$ISO"
sha256sum "$ISO" > "$ISO.sha256"

# Build a package index for any 'repo' included in build/iso/repo
if [ -d "build/iso/repo" ]; then
  python tools/make-index.py --repo build/iso/repo
  if [ -n "${GPG_KEY_ID}" ]; then
    gpg --output build/iso/repo/index.json.sig --detach-sign --local-user "$GPG_KEY_ID" build/iso/repo/index.json
  fi
fi

tar czf "release-$(basename "$ISO").tgz" "$ISO" "$ISO.sig" "$ISO.sha256"
echo "Release package created: release-$(basename "$ISO").tgz"