Host setup (Ubuntu / WSL2 / Docker)

- Recommended: Ubuntu 22.04 or WSL2 with kernel accel & nested virtualization.
- Install required packages (example for Ubuntu):

```bash
sudo apt update
sudo apt install -y git cpio python3 python3-pip build-essential gpg rsync wget xz-utils unzip texinfo
```

- Yocto requires a lot of disk space; allocate at least 50GB.
- We provide a Dockerfile for reproducible builds. Use `scripts/docker-build.sh` to start a build container.
- Create a GPG key to sign artifacts:

```bash
gpg --full-generate-key
# Note your key ID for signing in the release workflow
```
