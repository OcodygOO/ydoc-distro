`bin` package manager (prototype)

- Packages are tarballs that extract into the repository root, stored under `/var/lib/bin/<pkgname>` on the target.
- Installer is a simple prototype that downloads a tarball and extracts it.
- Future work: package metadata, versioning, dependencies, package server + signing.
