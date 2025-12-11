#!/usr/bin/env bash
set -euo pipefail

# Run the full unit test suite inside the Docker image
if [ -z "${1:-}" ]; then
  IMAGE=yocto-proto
else
  IMAGE=$1
fi

docker run --rm -v "$(pwd)":/home/builder/yocto -w /home/builder/yocto $IMAGE bash -lc "python -m pytest -q tests || true"
