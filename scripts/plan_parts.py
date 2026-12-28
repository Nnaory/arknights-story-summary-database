#!/usr/bin/env python3
"""Rencana pemecahan chapter besar menjadi bagian (part) berdasarkan rentang stage.

Contoh:
    python scripts/plan_parts.py main-story/chapter-06            # tampilkan rencana
    python scripts/plan_parts.py main-story/chapter-06 --write    # tulis archive/main-story/chapter-06/parts.json

Aturan: chapter dengan kata dialog <= 20.000 tidak dipecah (satu bagian). Di atas itu dipecah menjadi
ceil(W / 18.000) bagian dengan ukuran kira-kira sama. Pemotongan dilakukan di batas stage, dengan
preferensi sesudah stage "end" (After Operation) atau interlude, sebelum stage "beg" berikutnya.
parts.json dimiliki koordinator; agent hanya membacanya.
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

LINE_RE = re.compile(r"^[^:>\[#][^:]{0,60}: (.+)$")
PART_THRESHOLD = 20000
PART_TARGET = 18000


def stage_words(path: Path) -> int:
    n = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        m = LINE_RE.match(line)
        if m:
            n += len(m.group(1).split())
    return n


def plan(files: list[Path]) -> list[dict]:
    words = [stage_words(f) for f in files]
    total = sum(words)
    if total <= PART_THRESHOLD:
        return [make_part(1, files, words, 0, len(files))]
    m = math.ceil(total / PART_TARGET)
    ideal = total / m
    cuts: list[int] = []
    acc = 0.0
    last = 0
    for i, w in enumerate(words):
        acc += w
        if len(cuts) >= m - 1:
            break
        if acc >= ideal * (len(cuts) + 1) - 1:
            # cari batas terbaik di sekitar i (sesudah stage i atau sesudah stage terdekat yang berakhiran -end)
            best = i + 1
            for j in range(i, min(i + 4, len(files) - 1)):
                name = files[j].stem
                nxt = files[j + 1].stem
                if name.endswith("-end") or "interlude" in name:
                    if nxt.endswith("-beg") or "interlude" in nxt:
                        best = j + 1
                        break
            if best > last:
                cuts.append(best)
                last = best
    bounds = [0] + cuts + [len(files)]
    return [make_part(k + 1, files, words, bounds[k], bounds[k + 1]) for k in range(len(bounds) - 1)]


def make_part(n: int, files: list[Path], words: list[int], a: int, b: int) -> dict:
    return {
        "part": n,
        "first": files[a].stem,
        "last": files[b - 1].stem,
        "stages": b - a,
        "dialog_words": sum(words[a:b]),
        "d2s": "pending",
        "summary": "pending",
    }


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__)
        return 1
    unit = args[0].strip("/")
    folder = Path("archive") / unit
    files = sorted(folder.glob("*.txt"))
    if not files:
        print(f"GAGAL: tidak ada file stage di {folder}")
        return 1
    parts = plan(files)
    total = sum(p["dialog_words"] for p in parts)
    print(f"{unit}: {len(files)} stage, {total} kata dialog -> {len(parts)} bagian")
    for p in parts:
        print(f"  bagian {p['part']}: {p['first']} .. {p['last']}  ({p['stages']} stage, {p['dialog_words']} kata)")
    if "--write" in sys.argv:
        out = folder / "parts.json"
        out.write_text(json.dumps({"unit": unit, "parts": parts}, indent=1), encoding="utf-8")
        print(f"ditulis: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
