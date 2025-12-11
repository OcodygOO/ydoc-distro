import subprocess
from pathlib import Path


def test_dep_install(tmp_path):
    # create library package
    libsrc = tmp_path / 'libsrc'
    libsrc.mkdir()
    (libsrc / 'lib.txt').write_text('lib')
    out = tmp_path / 'out'
    out.mkdir()
    subprocess.run(['python', 'tools/make-bin-pkg.py', 'libpkg', '1.0', str(libsrc), str(out)], check=True)

    # create app package that depends on libpkg-1.0.tar
    appsrc = tmp_path / 'appsrc'
    appsrc.mkdir()
    (appsrc / 'app.txt').write_text('app')
    # write metadata explicitly
    (appsrc / 'metadata.json').write_text('{"depends": ["libpkg-1.0.tar"]}')
    subprocess.run(['python', 'tools/make-bin-pkg.py', 'apppkg', '1.0', str(appsrc), str(out)], check=True)

    # start server
    from subprocess import Popen
    server = Popen(['python', 'tools/bin-server.py', '--repo', str(out), '--port', '8003'])
    try:
        import time, os
        time.sleep(0.5)
        env = {'BIN_REPO_DIR': str(tmp_path / 'repo'), 'BIN_GNUPGHOME': str(tmp_path / 'gnupg')}
        # install app package; it should pull libpkg automatically
        subprocess.run(['python', 'meta-bin/recipes-core/bin/files/bin', 'install', 'http://127.0.0.1:8003/apppkg-1.0.tar'], check=True, env={**env}, capture_output=True, text=True)
        repo = tmp_path / 'repo'
        assert (repo / 'lib.txt').exists()
        assert (repo / 'app.txt').exists()
    finally:
        server.terminate()
