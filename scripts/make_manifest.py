#!/usr/bin/env python3
"""Buat daftar file stage (manifest) untuk satu atau semua chapter di archive/.

Agent tidak punya alat untuk melihat isi folder, jadi nama file stage harus dibaca dari manifest
(`archive/<kategori>/<id>/stages.md`), bukan ditebak. Nama stage tidak berurutan (mis. 5-5 dan 5-8 tidak
punya cerita), jadi menebak nama file menghasilkan banyak kegagalan membaca.

Contoh:
    python scripts/make_manifest.py main-story/chapter-05
    python scripts/make_manifest.py --all
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

LINE_RE = re.compile(r"^[^:>\[#][^:]{0,60}: (.+)$")


def build(folder: Path) -> str:
    files = sorted(folder.glob("*.txt"))
    rows = []
    total = 0
    for i, f in enumerate(files, 1):
        text = f.read_text(encoding="utf-8").splitlines()
        title = next((l[len("# Stage:"):].strip() for l in text if l.startswith("# Stage:")), "")
        words = sum(len(m.group(1).split()) for l in text if (m := LINE_RE.match(l)))
        total += words
        rows.append(f"| {i:02d} | `{f.name}` | {words} | {title} |")
    head = [
        f"# Stage manifest: {folder.parent.name}/{folder.name}",
        "",
        f"{len(files)} file stage, {total} kata dialog. Baca file stage dengan nama persis seperti di tabel ini (path: `{folder.as_posix()}/<nama>`).",
        "Jangan menebak nama file: nomor stage di game tidak berurutan.",
        "",
        "| No | File | Kata dialog | Judul stage |",
        "|---|---|---|---|",
    ]
    return "\n".join(head + rows) + "\n"


def main() -> int:
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 1
    base = Path("archive")
    targets: list[Path] = []
    if args[0] == "--all":
        for cat in sorted(p for p in base.iterdir() if p.is_dir()):
            targets += sorted(p for p in cat.iterdir() if p.is_dir())
    else:
        targets = [base / args[0].strip("/")]
    for folder in targets:
        if not any(folder.glob("*.txt")):
            print(f"lewati (tanpa .txt): {folder}")
            continue
        (folder / "stages.md").write_text(build(folder), encoding="utf-8", newline="\n")
        print(f"ditulis: {folder / 'stages.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
