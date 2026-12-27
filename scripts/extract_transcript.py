#!/usr/bin/env python3
"""Unduh subtitle YouTube sebagai .vtt memakai yt-dlp.

Contoh:
    python scripts/extract_transcript.py https://youtu.be/UBLMlCGUh_M \
        --out en/archive/main-story/chapter-00/chapter-00.vtt

Subtitle manual dipakai lebih dulu. Jika tidak ada, subtitle otomatis (auto-caption).
Jika keduanya tidak ada, skrip keluar dengan kode 2 tanpa membuat file.
Skrip tidak menimpa file yang sudah ada kecuali dengan --force.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EXIT_OK = 0
EXIT_ERROR = 1
EXIT_NO_SUBTITLE = 2
EXIT_EXISTS = 3


def run_ytdlp(url: str, lang: str, auto: bool, outdir: Path) -> list[Path]:
    cmd = [
        sys.executable, "-m", "yt_dlp",
        "--skip-download",
        "--no-playlist",
        "--sub-format", "vtt",
        "--sub-langs", lang,
        "--write-auto-subs" if auto else "--write-subs",
        "-o", str(outdir / "%(id)s.%(ext)s"),
        url,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        sys.stderr.write(proc.stderr)
        raise RuntimeError(f"yt-dlp gagal (kode {proc.returncode})")
    return sorted(outdir.glob("*.vtt"))


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("url")
    p.add_argument("--out", required=True, help="Path tujuan .vtt, mis. en/archive/main-story/chapter-00/chapter-00.vtt")
    p.add_argument("--lang", default="en", help="Kode bahasa subtitle (default: en)")
    p.add_argument("--force", action="store_true", help="Timpa file tujuan bila sudah ada")
    args = p.parse_args()

    out = Path(args.out)
    if out.suffix != ".vtt":
        print("ERROR: --out harus berakhiran .vtt", file=sys.stderr)
        return EXIT_ERROR
    if out.exists() and not args.force:
        print(f"ERROR: {out} sudah ada (pakai --force untuk menimpa)", file=sys.stderr)
        return EXIT_EXISTS

    with tempfile.TemporaryDirectory() as tmp:
        tmpdir = Path(tmp)
        kind = "manual"
        try:
            files = run_ytdlp(args.url, args.lang, auto=False, outdir=tmpdir)
            if not files:
                kind = "auto-caption"
                files = run_ytdlp(args.url, args.lang, auto=True, outdir=tmpdir)
        except RuntimeError as e:
            print(f"ERROR: {e}", file=sys.stderr)
            return EXIT_ERROR

        if not files:
            print(f"TIDAK ADA SUBTITLE untuk bahasa '{args.lang}': {args.url}", file=sys.stderr)
            return EXIT_NO_SUBTITLE

        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(files[0], out)

    print(f"OK: {out} (sumber subtitle: {kind}, bahasa: {args.lang})")
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
