#!/usr/bin/env bash
set -euo pipefail

# Build a Docker container that contains a minimal Yocto environment and start a shell
docker build -t yocto-proto .

# Run an interactive container (bind current repo)
docker run --rm -it -v "$(pwd)":/home/builder/yocto -w /home/builder/yocto yocto-proto
