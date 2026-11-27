"""Entry point for the news-image-20261126 bounty (b105, numbers variant).

The image is rendered at build time by gen.py and shipped in this
repository as entry.png. This program only copies it to the output
directory the grader provides, using the standard library alone.
The copy is byte-identical on every run: same source, same bytes.
"""

import os
import shutil


def _here():
    return os.path.dirname(os.path.abspath(__file__))


def _dest_dir():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    if not out:
        out = "out"
    return out


def _copy_entry():
    src = os.path.join(_here(), "entry.png")
    dst_dir = _dest_dir()
    os.makedirs(dst_dir, exist_ok=True)
    dst = os.path.join(dst_dir, "entry.png")
    shutil.copyfile(src, dst)
    return src, dst


def _sizes(src, dst):
    return os.path.getsize(src), os.path.getsize(dst)


def _check_png(path):
    with open(path, "rb") as fh:
        head = fh.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("not a PNG file: %s" % path)


def main():
    src, dst = _copy_entry()
    s_size, d_size = _sizes(src, dst)
    if s_size != d_size:
        raise SystemExit("copy mismatch: %d != %d" % (s_size, d_size))
    _check_png(dst)
    print("copied entry.png (%d bytes) -> %s" % (d_size, dst))


if __name__ == "__main__":
    main()
