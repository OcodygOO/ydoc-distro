Release process (prototype)

1. Build ISO (run full Yocto build locally or via CI full-build workflow).
2. Generate package index inside build/iso/repo (if you include a repo in the ISO):

```bash
python tools/make-index.py --repo build/iso/repo
```

3. Sign the ISO and repo index (either locally or via CI GPG secret):

```bash
export GPG_KEY_ID=<your-key-id>
./signing/sign-and-rebuild-iso.sh build/iso
# or
./scripts/make-release.sh path/to/my.iso
```

4. Create a release and upload artifacts. CI `release` workflow can be used to sign and upload artifacts when creating a GitHub release. Configure `GPG_PRIVATE_KEY` and `GPG_KEY_ID` in repository secrets.
