#!/usr/bin/env python3
"""Entrypoint for the make.fun "Today's News in One Image" entry.

Writes one PNG, /output/entry.png, summing up the world news of
Sunday 6 December 2026 as a single newspaper-style page.

The image is drawn offline by draw_poster.py from news embedded in
this repository, and the rendered file ships here as entry.png. This
entrypoint only copies that file into the grader's output directory
and checks it against the gate: a whole PNG, at most 1024x1024 px and
at most 1,048,576 bytes. It uses no network, no clock and no random
input, so every run writes the same bytes.

The output directory is created if missing but never removed: the
grader mounts it and runs this entry as an unprivileged user.

Both the shipped file and the copy it writes are checked, so a bad
copy (a truncated write, a wrong file) fails loudly here instead of
passing a gate check on a file the grader never sees.
"""

import hashlib
import os
import shutil
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024

SHIPPED = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")


def png_dimensions(path):
    """Read width and height from a PNG header without decoding it."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk where expected")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def check_gate(path, label):
    """Fail (return an error string) unless path passes the gate."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        return f"{label}: {size} bytes, over the {MAX_BYTES} byte cap"
    width, height = png_dimensions(path)
    if width > MAX_SIDE or height > MAX_SIDE:
        return (f"{label}: {width}x{height}, over the "
                f"{MAX_SIDE}x{MAX_SIDE} cap")
    return None


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")

    problem = check_gate(SHIPPED, "shipped entry.png")
    if problem:
        print(f"gate fail: {problem}", file=sys.stderr)
        return 1

    shutil.copyfile(SHIPPED, dest)

    problem = check_gate(dest, "written entry.png")
    if problem:
        print(f"gate fail: {problem}", file=sys.stderr)
        return 1
    if sha256_file(dest) != sha256_file(SHIPPED):
        print("copy check fail: output differs from shipped entry.png",
              file=sys.stderr)
        return 1

    size = os.path.getsize(dest)
    width, height = png_dimensions(dest)
    print(f"wrote {dest} ({width}x{height}, {size} bytes, "
          f"sha256 {sha256_file(dest)[:16]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
