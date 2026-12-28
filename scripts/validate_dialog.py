#!/usr/bin/env python3
"""Validasi arsip dialog hasil scripts/fetch_dialog.py.

Contoh:
    python scripts/validate_dialog.py archive/main-story/chapter-00
    python scripts/validate_dialog.py archive/main-story/chapter-00/03-0-1-beg.txt

Pemeriksaan per file: header '# Stage:' dan '# Source:', ada baris dialog,
tidak ada sisa perintah skrip ('[Command(...)]') atau placeholder '{@...}'.
Untuk folder: awalan urutan NN- berurutan tanpa celah. Keluar 0 jika lolos, 1 jika gagal.
Hanya membaca file. Mencetak ringkasan (jumlah baris, daftar pembicara).
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

LEFTOVER_CMD = re.compile(r"^\[[A-Za-z_]+(\(|\])")
LINE_RE = re.compile(r"^(?P<who>[^:>\[#][^:]{0,60}): (?P<text>.+)$")
ORDER_RE = re.compile(r"^(\d{2})-")


def validate_file(path: Path) -> tuple[list[str], int, Counter]:
    errors: list[str] = []
    speakers: Counter = Counter()
    if not path.is_file():
        return [f"{path}: file tidak ditemukan"], 0, speakers
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        return [f"{path.name}: file kosong"], 0, speakers
    lines = text.splitlines()
    if not lines[0].startswith("# Stage:"):
        errors.append(f"{path.name}: header '# Stage:' tidak ada")
    if not any(l.startswith("# Source:") for l in lines[:6]):
        errors.append(f"{path.name}: header '# Source:' tidak ada")
    dialog = 0
    for n, line in enumerate(lines, 1):
        if not line or line.startswith("#") or line.startswith(">>") or line.startswith("[On-screen text]") or line == "[Battle begins]":
            continue
        if LEFTOVER_CMD.match(line):
            errors.append(f"{path.name}:{n}: sisa perintah skrip: {line[:60]}")
            continue
        if "{@" in line or "{{" in line:
            errors.append(f"{path.name}:{n}: placeholder belum diganti: {line[:60]}")
        m = LINE_RE.match(line)
        if m:
            dialog += 1
            speakers[m.group("who")] += 1
        else:
            errors.append(f"{path.name}:{n}: baris tidak dikenali: {line[:60]}")
    return errors, dialog, speakers


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    target = Path(sys.argv[1])
    files = sorted(target.glob("*.txt")) if target.is_dir() else [target]
    if not files:
        print(f"GAGAL: tidak ada file .txt di {target}")
        return 1

    errors: list[str] = []
    total = 0
    speakers: Counter = Counter()
    for f in files:
        e, d, s = validate_file(f)
        errors += e
        total += d
        speakers.update(s)
        print(f"  {f.name:34} {d:4} baris dialog" + ("  GAGAL" if e else ("  (stage tanpa dialog di data sumber)" if d == 0 else "")))

    if target.is_dir():
        nums = [int(m.group(1)) for f in files if (m := ORDER_RE.match(f.name))]
        if len(nums) != len(files):
            errors.append("ada file tanpa awalan urutan NN-")
        elif nums != list(range(1, len(nums) + 1)):
            errors.append(f"awalan urutan tidak berurutan: {nums}")

    if total == 0:
        errors.append("tidak ada baris dialog sama sekali")
    print(f"file: {len(files)}, baris dialog: {total}, pembicara: {len(speakers)}")
    print("pembicara: " + ", ".join(f"{k} ({v})" for k, v in speakers.most_common()))
    if errors:
        for e in errors[:30]:
            print(f"GAGAL: {e}")
        return 1
    print("LOLOS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
