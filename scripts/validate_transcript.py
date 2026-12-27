#!/usr/bin/env python3
"""Validasi dasar file transkrip .vtt.

Contoh:
    python scripts/validate_transcript.py en/archive/main-story/chapter-00/chapter-00.vtt

Pemeriksaan: file ada dan tidak kosong, header WEBVTT, ada cue bertimestamp,
timestamp tidak mundur jauh, ada cukup teks. Keluar dengan kode 0 jika lolos,
1 jika gagal. Hanya membaca file, tidak mengubahnya.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

TS = r"(?:\d{1,2}:)?\d{2}:\d{2}\.\d{3}"
CUE_RE = re.compile(rf"^({TS})\s+-->\s+({TS})")
TAG_RE = re.compile(r"<[^>]+>")
MIN_WORDS = 50


def to_seconds(ts: str) -> float:
    parts = ts.split(":")
    h, m, s = ([0] * (3 - len(parts))) + [float(x) for x in parts]
    return h * 3600 + m * 60 + s


def validate(path: Path) -> tuple[list[str], dict]:
    errors: list[str] = []
    info: dict = {}
    if not path.is_file():
        return [f"file tidak ditemukan: {path}"], info
    raw = path.read_bytes()
    if not raw.strip():
        return ["file kosong"], info
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return ["bukan UTF-8 yang valid"], info

    lines = text.splitlines()
    if not lines or not lines[0].startswith("WEBVTT"):
        errors.append("header WEBVTT tidak ada")

    cues = 0
    last_end = 0.0
    backwards = 0
    unique: set[str] = set()
    words = 0
    prev_start = -1.0
    i = 0
    while i < len(lines):
        m = CUE_RE.match(lines[i])
        if m:
            cues += 1
            start, end = to_seconds(m.group(1)), to_seconds(m.group(2))
            if start + 1 < prev_start:
                backwards += 1
            prev_start = start
            last_end = max(last_end, end)
            i += 1
            while i < len(lines) and lines[i].strip():
                line = TAG_RE.sub("", lines[i]).strip()
                if line and line not in unique:
                    unique.add(line)
                    words += len(line.split())
                i += 1
        else:
            i += 1

    info = {
        "cues": cues,
        "unique_lines": len(unique),
        "words_unique": words,
        "duration_s": round(last_end),
    }
    if cues == 0:
        errors.append("tidak ada cue bertimestamp")
    if backwards > 0:
        errors.append(f"timestamp mundur pada {backwards} cue")
    if cues and words < MIN_WORDS:
        errors.append(f"teks terlalu sedikit ({words} kata unik)")
    return errors, info


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    errors, info = validate(Path(sys.argv[1]))
    if info:
        mm, ss = divmod(info["duration_s"], 60)
        print(
            f"cue: {info['cues']}, baris unik: {info['unique_lines']}, "
            f"kata unik: {info['words_unique']}, durasi: {mm}m{ss:02d}s"
        )
    if errors:
        for e in errors:
            print(f"GAGAL: {e}")
        return 1
    print("LOLOS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
