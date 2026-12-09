import tempfile
import unittest
from pathlib import Path
from media_toolkit import inventory

class InventoryTests(unittest.TestCase):
    def test_duplicates_and_filtering(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "a.jpg").write_bytes(b"sample")
            (root / "b.png").write_bytes(b"sample")
            (root / "c.mp4").write_bytes(b"other")
            (root / "ignore.txt").write_bytes(b"sample")
            result = inventory(root)
            self.assertEqual(len(result["files"]), 3)
            self.assertEqual(result["duplicates"], [["a.jpg", "b.png"]])
            self.assertEqual(result["errors"], [])

    def test_empty_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(inventory(directory), {"files": [], "duplicates": [], "errors": []})

if __name__ == "__main__":
    unittest.main()
