import subprocess
import sys


def test_help_output():
    # Running the script should print usage for no args
    p = subprocess.run([sys.executable, 'meta-bin/recipes-core/bin/files/bin'], capture_output=True, text=True)
    assert 'usage: bin' in p.stdout
