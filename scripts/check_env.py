"""Compare installed package versions with the versions reported in the paper.

Usage: python scripts/check_env.py
Exit code is 1 if a pinned package is missing or differs.
"""
import sys
from importlib import metadata

PINNED = {
    "torch": "2.11.0",
    "timm": "1.0.30",
    "onnx": "1.23.2",
    "onnxruntime": "1.32.0",
    "mlstac": "0.1.7",
    "cloudsen12_models": "1.0.2",
    "georeader-spaceml": "2.4.3",
}
EXPECTED_PYTHON = (3, 13)


def main() -> int:
    ok = True
    py = sys.version_info[:2]
    flag = "ok " if py == EXPECTED_PYTHON else "DIFF"
    print(f"[{flag}] python {sys.version.split()[0]} (reported runs: {EXPECTED_PYTHON[0]}.{EXPECTED_PYTHON[1]})")
    ok &= py == EXPECTED_PYTHON
    for pkg, want in PINNED.items():
        try:
            have = metadata.version(pkg)
        except metadata.PackageNotFoundError:
            print(f"[MISS] {pkg} not installed (want {want})")
            ok = False
            continue
        match = have == want or have.startswith(want + "+")  # e.g. 2.11.0+cu130
        print(f"[{'ok ' if match else 'DIFF'}] {pkg} {have} (want {want})")
        ok &= match
    try:
        import torch

        print(f"       CUDA available: {torch.cuda.is_available()}")
    except Exception:
        pass
    print("environment matches" if ok else "environment differs from the reported one")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())