import subprocess
import time
from pathlib import Path


def test_install_by_name(tmp_path):
    # create package
    src = tmp_path / 'src'
    src.mkdir()
    (src / 'f.txt').write_text('data')
    out = tmp_path / 'out'
    out.mkdir()
    subprocess.run(['python', 'tools/make-bin-pkg.py', 'pkgA', '1.0', str(src), str(out)], check=True)

    # build index and sign
    env = {'BIN_SIGN_KEY': ''}
    # avoid signing in env here; generate index
    subprocess.run(['python', 'tools/make-index.py', '--repo', str(out)], check=True)

    # start server
    from subprocess import Popen
    server = Popen(['python', 'tools/bin-server.py', '--repo', str(out), '--port', '8004'])
    try:
        time.sleep(0.5)
        env = {'BIN_REPO_DIR': str(tmp_path / 'repo'), 'BIN_REPO_URL': 'http://127.0.0.1:8004'}
        subprocess.run(['python', 'meta-bin/recipes-core/bin/files/bin', 'install', 'pkgA'], check=True, env={**env})
        repo = tmp_path / 'repo'
        assert (repo / 'f.txt').exists()
    finally:
        server.terminate()
