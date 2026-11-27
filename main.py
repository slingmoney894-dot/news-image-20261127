"""Koran 27 November 2026 entrypoint.

Copies the pre-built newspaper image (entry.png, rendered at build time)
into the output directory. Standard library only; no rendering, no network.
"""
import hashlib
import os
import shutil
import sys

SOURCE_IMAGE = "entry.png"
EXPECTED_SIZE = 227968
EXPECTED_SHA256 = "df609b673bf3582195e0008964876d5eb3d0544a81cb06282dae59de0e9c0d71"


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def file_sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_IMAGE)
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")
    shutil.copyfile(source, dest)
    size = os.path.getsize(dest)
    if size != EXPECTED_SIZE:
        print(f"bad size: got {size}, expected {EXPECTED_SIZE}",
              file=sys.stderr)
        return 1
    digest = file_sha256(dest)
    if digest != EXPECTED_SHA256:
        print(f"bad sha256: got {digest}, expected {EXPECTED_SHA256}",
              file=sys.stderr)
        return 1
    print(f"wrote {dest} ({size} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
