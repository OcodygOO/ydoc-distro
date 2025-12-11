#!/usr/bin/env bash
set -euo pipefail

# Create build dir and minimal conf for a qemux86-64 build
TOPDIR=$(pwd)
POKY_DIR=${TOPDIR}/poky
# If poky not in repo, fall back to common container location
if [ ! -d "$POKY_DIR" ]; then
  if [ -d "/home/builder/poky" ]; then
    POKY_DIR="/home/builder/poky"
  else
    echo "poky not found in $POKY_DIR. Please clone poky into the repo or run in Docker which clones it."
    exit 2
  fi
fi

# initialize build environment (this creates build/conf)
source ${POKY_DIR}/oe-init-build-env build >/dev/null

# write local.conf
cat > build/conf/local.conf <<'EOF'
MACHINE ??= "qemux86-64"
BB_NUMBER_THREADS = "4"
PARALLEL_MAKE = "-j 4"
# Minimal distro settings for prototype
INHERIT += "rm_work"
EOF

# write bblayers.conf, include our meta-bin layer
BBLAYERS_CONF=build/conf/bblayers.conf
if ! grep -q "meta-bin" "$BBLAYERS_CONF"; then
  # append our layer
  sed -n '1,200p' "$BBLAYERS_CONF" > "$BBLAYERS_CONF.tmp"
  cat >> "$BBLAYERS_CONF.tmp" <<EOF
  
  # Added by setup-yocto.sh
  
  ${TOPDIR}/meta-bin \
EOF
  mv "$BBLAYERS_CONF.tmp" "$BBLAYERS_CONF"
  echo "Added meta-bin to bblayers.conf"
fi

echo "Yocto build dir prepared at build/"