import json
import os
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from scripts.build_drive_index import build_index


class BuildDriveIndexTest(unittest.TestCase):
    def test_lists_nested_html_files_and_ignores_other_assets(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            drive_dir = root / "drive"
            (drive_dir / "nested").mkdir(parents=True)
            home = drive_dir / "index.HTML"
            home.write_text("<h1>Home</h1>")
            modified = datetime(2024, 1, 2, 3, 4, 5, tzinfo=timezone.utc)
            os.utime(home, (modified.timestamp(), modified.timestamp()))
            (drive_dir / "nested" / "about.htm").write_text("<h1>About</h1>")
            (drive_dir / "nested" / "style.css").write_text("body {}")
            output = root / "files.json"

            build_index(drive_dir, output)

            self.assertEqual(
                json.loads(output.read_text()),
                [
                    {
                        "path": "drive/index.HTML",
                        "size": len("<h1>Home</h1>"),
                        "last_modified": "2024-01-02T03:04:05Z",
                    },
                    {
                        "path": "drive/nested/about.htm",
                        "size": len("<h1>About</h1>"),
                        "last_modified": datetime.fromtimestamp(
                            (drive_dir / "nested" / "about.htm").stat().st_mtime,
                            timezone.utc,
                        ).isoformat(timespec="seconds").replace("+00:00", "Z"),
                    },
                ],
            )


if __name__ == "__main__":
    unittest.main()
