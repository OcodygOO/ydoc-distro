#!/usr/bin/env bash
set -euo pipefail

echo "This is a prototype installer. It will use 'bin' to add packages from a repo."
read -p "Enter URL to bin repo (e.g. http://server:8000): " REPO
mkdir -p /tmp/bin-install
/bin install "$REPO/testpkg-1.0.tar"
echo "Installation (prototype) finished."
