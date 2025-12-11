#!/usr/bin/env python3
"""Create an index.json describing packages in a repo directory."""
import argparse
import json
from pathlib import Path
import hashlib

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default='repo')
    ap.add_argument('--out', default=None)
    args = ap.parse_args()
    repo = Path(args.repo)
    idx = {'packages': []}
    for f in sorted(repo.glob('*.tar')):
        h = hashlib.sha256()
        with open(f, 'rb') as fh:
            for chunk in iter(lambda: fh.read(8192), b''):
                h.update(chunk)
        sig = None
        if (f.with_suffix(f.suffix + '.sig')).exists():
            sig = (f.with_suffix(f.suffix + '.sig')).name
        idx['packages'].append({'file': f.name, 'sha256': h.hexdigest(), 'sig': sig})
    outpath = Path(args.out) if args.out else repo / 'index.json'
    outpath.write_text(json.dumps(idx, indent=2))
    print('Wrote', outpath)

    # optional signing of index
    gpg_key = os.environ.get('BIN_SIGN_KEY')
    if gpg_key:
        import subprocess
        subprocess.check_call(['gpg', '--output', str(outpath) + '.sig', '--detach-sign', '--local-user', gpg_key, str(outpath)])
        print('Signed index as', str(outpath) + '.sig')
