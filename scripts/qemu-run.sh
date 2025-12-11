#!/usr/bin/env bash
set -euo pipefail

IMAGE=${1:-tmp/deploy/images/qemu64/mydesktop-image-qemux86-64.iso}
if [ ! -f "$IMAGE" ]; then
  echo "ISO not found: $IMAGE"
  exit 1
fi

qemu-system-x86_64 -m 2048 -cdrom "$IMAGE" -boot d -enable-kvm
