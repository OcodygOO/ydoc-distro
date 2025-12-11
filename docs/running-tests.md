Running the unit tests (recommended: inside Docker)

1) Build the Docker image:

```bash
./scripts/docker-build.sh
```

2) Run the full test suite inside the container (this will run signing and dependency tests which spawn a local HTTP server):

```bash
docker run --rm -v "$(pwd)":/home/builder/yocto -w /home/builder/yocto yocto-proto bash -lc "python -m pytest -q tests/test_bin.py tests/test_bin_packaging.py tests/test_bin_deps.py tests/test_bin_signing.py"
```

Notes:
- The signing tests create a temporary GPG home and use `gpg --homedir` to avoid modifying the host GPG keys.
- If Docker is not available, run the tests from a Linux host or inside WSL2 with Python and GPG installed.
