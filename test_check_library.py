import tempfile
import unittest
from pathlib import Path
from check_library import scan


class InventoryTest(unittest.TestCase):
    def test_counts_and_flags_support_files(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            platform = root / 'snes'
            support = platform / 'images'
            support.mkdir(parents=True)
            (platform / 'sample.bin').write_bytes(b'123')
            (support / 'label.txt').write_bytes(b'x')
            (root / 'ignored.txt').write_bytes(b'outside platform')
            self.assertEqual(scan(root), ([('snes', 2, 4, ['snes/images'])], []))


if __name__ == '__main__':
    unittest.main()
