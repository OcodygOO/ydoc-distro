#!/usr/bin/env bash
# Simple test placeholder showing how to invoke the installer inside a running image
# Not executed in CI yet; for manual testing with QEMU
set -euo pipefail
if [ -z "$1" ]; then
  echo "usage: $0 <ssh user@host>"
  exit 2
fi
ssh "$1" sudo /usr/local/bin/installer.sh
