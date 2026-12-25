#!/usr/bin/env python3
"""Gate test: whole PNG, 1024x1024, <= 1 MiB, deterministic."""

import hashlib
import io

from PIL import Image

from main import render


def digest(img):
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    return hashlib.sha256(buf.getvalue()).hexdigest(), len(buf.getvalue())


def main():
    first = render()
    assert first.size == (1024, 1024), first.size
    assert first.mode == "RGB", first.mode
    hash1, size1 = digest(first)
    assert size1 <= 1_048_576, size1
    hash2, size2 = digest(render())
    assert hash1 == hash2, "render is not deterministic"
    print(f"OK: 1024x1024 PNG, {size1} bytes, sha256 {hash1[:16]}...")


if __name__ == "__main__":
    main()
