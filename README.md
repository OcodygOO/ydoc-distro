Yocto-based custom distro (prototype)

Goal: Build an x86_64 desktop Live ISO + installer with a custom package manager called `bin`.

Quick start (recommended: use Docker or a Linux host):

Requirements: Ubuntu 22.04 or WSL2 with kernel accel, Docker, Git, and enough disk space (>= 50GB).

To build in Docker (prototype):

```bash
# Build docker image and run the build script
scripts/docker-build.sh
```

What's included:
- `meta-bin/` - a Yocto layer with a prototype `bin` package and an image recipe
- `scripts/` - helpers for docker-based builds and QEMU testing
- `signing/` - signing helper scripts for artifacts

Next steps:
- Flesh out the `bin` package manager (repo format, remote server)
- Create a full-featured installer
- Configure CI to produce signed releases
