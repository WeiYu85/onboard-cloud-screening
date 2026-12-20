"""Write sha256 checksums for the data cache or checkpoint files.

Usage:
    python scripts/make_checksums.py dataset-cache --out docs/dataset-checksums.txt
    python scripts/make_checksums.py models --out docs/model-checksums.txt
Verify later with:  sha256sum -c docs/model-checksums.txt  (run from the directory the paths are relative to)
"""
import argparse
import hashlib
from pathlib import Path

DEFAULT_EXT = {".npy", ".pt", ".csv", ".onnx"}


def sha256(path: Path, chunk: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while block := f.read(chunk):
            h.update(block)
    return h.hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--ext", nargs="*", default=sorted(DEFAULT_EXT), help="file extensions to include")
    args = ap.parse_args()
    exts = {e if e.startswith(".") else "." + e for e in args.ext}
    files = sorted(p for p in args.folder.rglob("*") if p.is_file() and p.suffix in exts)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w") as out:
        for p in files:
            digest = sha256(p)
            out.write(f"{digest}  {p.as_posix()}\n")
            print(digest[:12], p)
    print(f"wrote {len(files)} checksums to {args.out}")


if __name__ == "__main__":
    main()
