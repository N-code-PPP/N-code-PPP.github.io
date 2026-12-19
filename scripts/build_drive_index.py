import json
import sys
from pathlib import Path


def build_index(drive_dir, index_path):
    drive_dir = Path(drive_dir)
    index_path = Path(index_path)
    files = sorted(
        f"drive/{path.relative_to(drive_dir).as_posix()}"
        for path in drive_dir.rglob("*")
        if path.is_file() and path.suffix.lower() in {".html", ".htm"}
    )
    index_path.write_text(json.dumps(files, ensure_ascii=False, indent=2) + "\n")


def main():
    build_index(sys.argv[1], sys.argv[2])


if __name__ == "__main__":
    main()
