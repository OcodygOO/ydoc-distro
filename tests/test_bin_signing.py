import subprocess
import tempfile
from pathlib import Path
import os


def test_signed_install(tmp_path):
    # create package source
    src = tmp_path / 'pkgsrc'
    src.mkdir()
    (src / 'file.txt').write_text('signed content')
    out = tmp_path / 'out'
    out.mkdir()

    # create a temporary GNUPG home and key
    gnupg_home = tmp_path / 'gnupg'
    gnupg_home.mkdir()
    # generate a key
    key_params = '''Key-Type: RSA
Key-Length: 1024
Name-Real: Test Signer
Name-Comment: test
Name-Email: test@example.com
Expire-Date: 0
%no-protection
%commit
'''
    (tmp_path / 'keyparams').write_text(key_params)
    subprocess.run(['gpg', '--batch', '--homedir', str(gnupg_home), '--generate-key', str(tmp_path / 'keyparams')], check=True)

    # get key id
    p = subprocess.run(['gpg', '--homedir', str(gnupg_home), '--list-keys', '--with-colons'], capture_output=True, text=True, check=True)
    keyid = None
    for line in p.stdout.splitlines():
        if line.startswith('pub'):
            keyid = line.split(':')[4]
            break
    assert keyid

    # make package signed
    env = {**dict(os.environ), 'BIN_SIGN_KEY': keyid}
    subprocess.run(['python', 'tools/make-bin-pkg.py', 'signedpkg', '1.0', str(src), str(out)], check=True, env=env)

    # start server
    server = subprocess.Popen(['python', 'tools/bin-server.py', '--repo', str(out), '--port', '8002'])
    try:
        import time, os
        time.sleep(0.5)
        # install package; set BIN_GNUPGHOME to our gnupg_home
        env2 = {'BIN_REPO_DIR': str(tmp_path / 'repo'), 'BIN_GNUPGHOME': str(gnupg_home)}
        # find package URL
        url = 'http://127.0.0.1:8002/signedpkg-1.0.tar'
        subprocess.run(['python', 'meta-bin/recipes-core/bin/files/bin', 'install', url], check=True, env={**env2})
        repo = tmp_path / 'repo'
        assert any(repo.iterdir())
    finally:
        server.terminate()
