#!/usr/bin/env python3
"""Simple HTTP server that serves bin packages and an index.json
Usage: bin-server.py --repo DIR --port 8000
"""
import argparse
import json
from http.server import SimpleHTTPRequestHandler, HTTPServer
from pathlib import Path

class RepoHandler(SimpleHTTPRequestHandler):
    def list_index(self, repo_dir):
        packages = []
        for f in sorted(repo_dir.glob('*.tar')):
            sha256 = None
            sig = (f.with_suffix(f.suffix + '.sig')).name if (f.with_suffix(f.suffix + '.sig')).exists() else None
            try:
                import hashlib
                h = hashlib.sha256()
                with open(f, 'rb') as fh:
                    for chunk in iter(lambda: fh.read(8192), b''):
                        h.update(chunk)
                sha256 = h.hexdigest()
            except Exception:
                sha256 = None
            packages.append({'file': f.name, 'sha256': sha256, 'sig': sig})
        return {'packages': packages}

    def do_GET(self):
        if self.path in ('/index.json', '/'):
            repo_dir = self.server.repo_dir
            idx = self.list_index(repo_dir)
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(idx).encode())
            return
        return super().do_GET()

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default='repo')
    ap.add_argument('--port', type=int, default=8000)
    args = ap.parse_args()
    repo = Path(args.repo)
    repo.mkdir(parents=True, exist_ok=True)
    srv = HTTPServer(('0.0.0.0', args.port), RepoHandler)
    srv.repo_dir = repo
    print('Serving', repo, 'on port', args.port)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        srv.server_close()
