#!/usr/bin/env python3
"""Create a simple bin package tarball.
Usage: make-bin-pkg.py <pkgname> <version> <source-dir> <out-dir>
Creates <out-dir>/<pkgname>-<version>.tar containing the source-dir contents and a metadata.json
"""
import json
import sys
import tarfile
import os
from pathlib import Path

if __name__ == '__main__':
    if len(sys.argv) < 5:
        print('usage: make-bin-pkg.py <pkgname> <version> <source-dir> <out-dir>')
        sys.exit(1)
    pkgname, version, source, out = sys.argv[1:5]
    source = Path(source)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    # optional dependencies via env BIN_DEPENDS (comma-separated package filenames)
    deps = os.environ.get('BIN_DEPENDS')
    metadata = {'name': pkgname, 'version': version}
    if deps:
        metadata['depends'] = [d.strip() for d in deps.split(',') if d.strip()]
    (source / 'metadata.json').write_text(json.dumps(metadata))
    tarpath = out / f"{pkgname}-{version}.tar"
    with tarfile.open(tarpath, 'w') as tf:
        for p in source.rglob('*'):
            tf.add(p, arcname=p.relative_to(source))

    # optional signing
    gpg_key = os.environ.get('BIN_SIGN_KEY')
    if gpg_key:
        sigpath = out / f"{pkgname}-{version}.tar.sig"
        import subprocess
        subprocess.check_call(['gpg', '--output', str(sigpath), '--detach-sign', '--local-user', gpg_key, str(tarpath)])
        print('Signed', sigpath)

    print('Created', tarpath)
