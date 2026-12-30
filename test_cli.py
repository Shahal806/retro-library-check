import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


def run_cli(*args):
    script = Path(__file__).with_name('check_library.py')
    return subprocess.run([sys.executable, script, *args], capture_output=True, text=True)


class CommandTests(unittest.TestCase):
    def test_check_library_report(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        root = Path(directory.name)
        for name in ('a', 'b'):
            (root / name).mkdir()
            (root / name / 'game').write_bytes(b'123')
        (root / 'ignored').write_bytes(b'x')
        result = run_cli(root)
        self.assertEqual(result.returncode, 0)
        self.assertIn('Total: 2 files | 6 bytes', result.stdout)
        self.assertEqual(run_cli(root / 'missing').returncode, 2)
