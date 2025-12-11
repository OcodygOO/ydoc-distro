import subprocess
import tempfile
from pathlib import Path


def test_make_pkg(tmp_path):
    src = tmp_path / 'pkgsrc'
    src.mkdir()
    (src / 'hello.txt').write_text('hello')

    out = tmp_path / 'out'
    out.mkdir()
    p = subprocess.run(['python', 'tools/make-bin-pkg.py', 'mypkg', '0.1', str(src), str(out)], check=True)
    tar = out / 'mypkg-0.1.tar'
    assert tar.exists()


def test_server_and_install(tmp_path, monkeypatch):
    # create package
    src = tmp_path / 'pkgsrc'
    src.mkdir()
    (src / 'file.txt').write_text('content')
    out = tmp_path / 'out'
    out.mkdir()
    subprocess.run(['python', 'tools/make-bin-pkg.py', 'testpkg', '1.0', str(src), str(out)], check=True)

    # start server
    from subprocess import Popen
    server = Popen(['python', 'tools/bin-server.py', '--repo', str(out), '--port', '8001'])

    try:
        import time
        time.sleep(0.5)
        # install using bin script with custom repo dir
        env = {'BIN_REPO_DIR': str(tmp_path / 'repo')}
        p = subprocess.run(['python', 'meta-bin/recipes-core/bin/files/bin', 'install', 'http://127.0.0.1:8001/testpkg-1.0.tar'], check=True, env={**env}, capture_output=True, text=True)
        repo_path = tmp_path / 'repo'
        assert (repo_path / 'file.txt').exists() or any(repo_path.iterdir())
    finally:
        server.terminate()
