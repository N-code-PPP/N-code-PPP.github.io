from datetime import datetime, timezone
import json
import sys
from pathlib import Path


def build_index(drive_dir, index_path):
    drive_dir = Path(drive_dir)
    index_path = Path(index_path)
    files = []
    for path in sorted(drive_dir.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in {".html", ".htm"}:
            continue
        stat = path.stat()
        files.append(
            {
                "path": f"drive/{path.relative_to(drive_dir).as_posix()}",
                "size": stat.st_size,
                "last_modified": datetime.fromtimestamp(
                    stat.st_mtime, timezone.utc
                ).isoformat(timespec="seconds").replace("+00:00", "Z"),
            }
        )
    index_path.write_text(json.dumps(files, ensure_ascii=False, indent=2) + "\n")


def main():
    build_index(sys.argv[1], sys.argv[2])


if __name__ == "__main__":
    main()
