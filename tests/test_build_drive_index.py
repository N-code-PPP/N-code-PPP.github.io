import json
import tempfile
import unittest
from pathlib import Path

from scripts.build_drive_index import build_index


class BuildDriveIndexTest(unittest.TestCase):
    def test_lists_nested_html_files_and_ignores_other_assets(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            drive_dir = root / "drive"
            (drive_dir / "nested").mkdir(parents=True)
            (drive_dir / "index.HTML").write_text("<h1>Home</h1>")
            (drive_dir / "nested" / "about.htm").write_text("<h1>About</h1>")
            (drive_dir / "nested" / "style.css").write_text("body {}")
            output = root / "files.json"

            build_index(drive_dir, output)

            self.assertEqual(
                json.loads(output.read_text()),
                ["drive/index.HTML", "drive/nested/about.htm"],
            )


if __name__ == "__main__":
    unittest.main()
