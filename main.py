#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI.

Writes one original short story (1-1000 characters, UTF-8) to
/output/entry.txt (or $ENTRY_OUTPUT / $OUTPUT_DIR/entry.txt).
Stdlib only; no network.
"""

import os
import sys

STORY = """Setiap sore, Pak Darma membuka kios kecil di ujung pasar dan menjual hujan dalam botol-botol kaca. Hujan gerimis untuk petani yang rindu bau tanah basah. Hujan deras untuk anak-anak yang ingin melompat di genangan. Suatu hari, seorang perempuan datang membawa botol kosong. "Saya mau hujan pada hari pernikahan ibu saya," katanya. "Hujan yang turun pelan, supaya payungnya tidak basah." Pak Darma mengangguk, mengambil botol paling belakang — hujan yang ia simpan sejak istrinya meninggal, hujan terakhir yang pernah mereka tonton bersama dari beranda. Ia menyerahkannya tanpa dibayar. Malam itu, untuk pertama kalinya dalam dua puluh tahun, Pak Darma menutup kiosnya lebih awal dan berjalan pulang di bawah langit yang cerah, sambil tersenyum."""


def output_path():
    if os.environ.get("ENTRY_OUTPUT"):
        return os.environ["ENTRY_OUTPUT"]
    if os.environ.get("OUTPUT_DIR"):
        return os.path.join(os.environ["OUTPUT_DIR"], "entry.txt")
    return "/output/entry.txt"


def main():
    text = STORY
    if not text or not text.strip():
        print("error: story is blank", file=sys.stderr)
        return 1
    if len(text) > 1000:
        print("error: story is %d chars, over the 1000-char cap" % len(text),
              file=sys.stderr)
        return 1
    if text.strip() != text:
        print("error: story has leading or trailing whitespace", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 for ch in text):
        print("error: story contains a control character", file=sys.stderr)
        return 1
    if not any(ch in ".!?" for ch in text):
        print("error: story has no sentence-ending punctuation", file=sys.stderr)
        return 1
    if sum(1 for ch in text if ch in ".!?") < 2:
        print("error: story needs at least 2 sentences", file=sys.stderr)
        return 1
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("error: written bytes differ from story", file=sys.stderr)
        return 1
    print("wrote %d chars (%d bytes) to %s" % (len(text), len(data), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
