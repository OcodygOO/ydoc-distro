#!/usr/bin/env bash
set -euo pipefail

TOPDIR=$(pwd)
POKY_DIR=${TOPDIR}/poky
if [ ! -d "$POKY_DIR" ]; then
  if [ -d "/home/builder/poky" ]; then
    POKY_DIR="/home/builder/poky"
  else
    echo "poky not found in $POKY_DIR"
    exit 2
  fi
fi

# initialize environment
source ${POKY_DIR}/oe-init-build-env build >/dev/null

if [ "${BITBAKE_DRY_RUN:-0}" = "1" ]; then
  echo "Running bitbake dry-run for mydesktop-image"
  bitbake -n mydesktop-image
else
  echo "Starting bitbake build for mydesktop-image (this may take a long time)"
  bitbake mydesktop-image -k
fi
