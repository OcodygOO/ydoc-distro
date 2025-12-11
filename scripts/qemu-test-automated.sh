#!/usr/bin/env bash
set -euo pipefail

# Quick QEMU test runner (prototype). Requires a bootable ISO and qemu-system-x86_64.
ISO=${1:-tmp/deploy/images/qemu64/mydesktop-image-qemux86-64.iso}
SSH_USER=${2:-root}

if [ ! -f "$ISO" ]; then
  echo "ISO not found: $ISO"
  exit 2
fi

if ! command -v qemu-system-x86_64 >/dev/null 2>&1; then
  echo "qemu-system-x86_64 not found"
  exit 3
fi

# Launch QEMU with user networking and a forwarding port for SSH
qemu-system-x86_64 -m 2048 -cdrom "$ISO" -boot d -netdev user,id=net0,hostfwd=tcp::2222-:22 -device e1000,netdev=net0 -nographic &
QEMU_PID=$!

echo "Waiting for SSH on localhost:2222..."
for i in $(seq 1 60); do
  if nc -z 127.0.0.1 2222 2>/dev/null; then
    echo "SSH is up"
    break
  fi
  sleep 2
done

# Run the installer script if SSH is available
if nc -z 127.0.0.1 2222 2>/dev/null; then
  echo "Running installer via SSH (passwordless login required in image)"
  ssh -o StrictHostKeyChecking=no -p 2222 ${SSH_USER}@127.0.0.1 sudo /usr/local/bin/installer.sh || true
else
  echo "SSH not available; consider using serial console to interact with the image"
fi

kill $QEMU_PID || true
