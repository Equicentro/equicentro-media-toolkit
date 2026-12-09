"""Local media inventory and exact duplicate detection (Python 3.9+)."""
import argparse
import hashlib
import json
from pathlib import Path

EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".tiff", ".heic", ".mp4", ".mov", ".avi", ".mkv", ".wav", ".mp3"}

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def inventory(root):
    root = Path(root).resolve()
    if not root.is_dir():
        raise ValueError("Input must be a directory")
    files, groups, errors = [], {}, []
    for path in sorted(root.rglob("*")):
        if path.is_symlink() or not path.is_file() or path.suffix.lower() not in EXTENSIONS:
            continue
        relative = path.relative_to(root).as_posix()
        try:
            size = path.stat().st_size
            checksum = digest(path)
            files.append({"path": relative, "bytes": size, "sha256": checksum})
            groups.setdefault(checksum, []).append(relative)
        except OSError as exc:
            errors.append({"path": relative, "error": type(exc).__name__})
    return {"files": files, "duplicates": [v for v in groups.values() if len(v) > 1], "errors": errors}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    print(json.dumps(inventory(args.directory), ensure_ascii=True, indent=2))

if __name__ == "__main__":
    main()
