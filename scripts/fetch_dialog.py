#!/usr/bin/env python3
"""Unduh dialog resmi Arknights (EN) per stage dan simpan sebagai teks bersih.

Sumber data: repo GitHub Kengxxiao/ArknightsGameData_YoStar, folder en_US
(data yang sama dengan situs https://050644zf.github.io/ArknightsStoryTextReader/).
Lihat docs/data-source.md untuk penjelasan lengkap.

Contoh:
    python scripts/fetch_dialog.py --list
    python scripts/fetch_dialog.py main_0                  # -> archive/main-story/chapter-00/
    python scripts/fetch_dialog.py main_0 --dry-run        # hanya tampilkan daftar stage
    python scripts/fetch_dialog.py main_0 --force          # timpa file yang sudah ada

Satu file per stage, diberi awalan urutan: 01-interlude-1.txt, 03-0-1-beg.txt, 04-0-1-end.txt.
Hanya pustaka standar Python. Tidak menimpa file yang sudah ada kecuali --force.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

REPO = "Kengxxiao/ArknightsGameData_YoStar"
REF = "main"
SERVER = "en_US"
RAW = f"https://raw.githubusercontent.com/{REPO}/{{ref}}/{SERVER}/gamedata"
CACHE = Path(tempfile.gettempdir()) / "astr-cache"
CACHE_TTL = 24 * 3600

ATTR_RE = r'{}\s*=\s*"((?:[^"\\]|\\.)*)"'
CMD_RE = re.compile(r"^\[(?P<cmd>[A-Za-z_]+)(?:\((?P<args>.*?)\))?\]\s*(?P<text>.*)$")
NAME_RE = re.compile(r'^\[name\s*=\s*"((?:[^"\\]|\\.)*)"[^\]]*\]\s*(.*)$')
TAG_RE = re.compile(r"</?[A-Za-z][A-Za-z0-9]*(?:=[^>]*)?>")


# ---------------------------------------------------------------- jaringan
def http_get(url: str, retries: int = 3) -> str:
    last: Exception | None = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "arknights-story-summary-database"})
            with urllib.request.urlopen(req, timeout=90) as r:
                return r.read().decode("utf-8")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                raise
            last = e
        except Exception as e:  # noqa: BLE001
            last = e
        time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"gagal mengunduh {url}: {last}")


def load_index(ref: str) -> dict:
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / f"story_review_table-{ref}.json"
    if path.exists() and time.time() - path.stat().st_mtime < CACHE_TTL:
        return json.loads(path.read_text(encoding="utf-8"))
    text = http_get(RAW.format(ref=ref) + "/excel/story_review_table.json")
    path.write_text(text, encoding="utf-8")
    return json.loads(text)


def resolve_sha(ref: str) -> str:
    try:
        data = json.loads(http_get(f"https://api.github.com/repos/{REPO}/commits/{ref}", retries=1))
        return data["sha"][:10]
    except Exception:  # noqa: BLE001
        return ref


# ---------------------------------------------------------------- konversi
def clean_text(s: str) -> str:
    s = TAG_RE.sub("", s)
    s = s.replace("</>", "").replace("<>", "")
    s = re.sub(r"Dr\.\s*\{@nickname\}", "Doctor", s, flags=re.I)
    s = re.sub(r"\{@nickname\}", "Doctor", s, flags=re.I)
    return re.sub(r"\s+", " ", s).strip()


def attr(args: str | None, name: str) -> str | None:
    if not args:
        return None
    m = re.search(ATTR_RE.format(re.escape(name)), args)
    return m.group(1) if m else None


def convert(raw: str) -> tuple[str, dict]:
    """Ubah skrip game menjadi baris dialog bersih. Mengembalikan (teks, statistik)."""
    out: list[str] = []
    stats = {"dialog_lines": 0, "choices": 0}
    pending_blank = False

    def emit(line: str) -> None:
        nonlocal pending_blank
        if pending_blank and out and out[-1] != "":
            out.append("")
        pending_blank = False
        out.append(line)

    for line in raw.splitlines():
        line = line.strip()
        if not line.startswith("["):
            if line:  # teks tanpa perintah
                emit(f"(unattributed): {clean_text(line)}")
                stats["dialog_lines"] += 1
            continue
        nm = NAME_RE.match(line)
        if nm:
            body = clean_text(nm.group(2))
            if body:
                emit(f"{nm.group(1).strip() or '(unattributed)'}: {body}")
                stats["dialog_lines"] += 1
            continue
        m = CMD_RE.match(line)
        if not m:
            continue
        cmd = m.group("cmd")
        args = m.group("args")
        text = m.group("text")
        low = cmd.lower()

        if low == "multiline":
            body = clean_text(text)
            if body:
                emit(f"{attr(args, 'name') or '(unattributed)'}: {body}")
                stats["dialog_lines"] += 1
        elif low == "decision":
            opts = (attr(args, "options") or "").split(";")
            emit(">> Player choice: " + " | ".join(f"{i}) {clean_text(o)}" for i, o in enumerate(opts, 1)))
            stats["choices"] += 1
        elif low == "predicate":
            refs = (attr(args, "references") or "").replace(";", ", ")
            emit(f">> If choice {refs}:")
        elif low in ("delay", "charslot", "camerashake", "cameraeffect", "playsound", "playmusic", "stopmusic", "image", "imagetween", "blocker", "character", "dialog", "skiptothis", "gotopage", "tutorial"):
            continue
        elif low in ("subtitle", "sticker", "animtext"):
            body = clean_text(attr(args, "text") or text)
            if body:
                emit(f"[On-screen text] {body}")
        elif low == "startbattle":
            emit("[Battle begins]")
        elif low == "background" and attr(args, "image"):
            pending_blank = True  # pergantian latar = pemisah adegan
        elif low == "header":
            continue
        elif text.strip() and low not in ("character", "dialog", "image", "blocker"):
            # perintah tak dikenal yang membawa teks: sertakan agar tidak hilang diam-diam
            emit(f"[{cmd}] {clean_text(text)}")
    while out and out[-1] == "":
        out.pop()
    return "\n".join(out) + "\n", stats


# ---------------------------------------------------------------- penamaan
def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def stage_filename(entry: dict, order: int, counters: dict) -> str:
    code = (entry.get("storyCode") or "").strip()
    tag = entry.get("avgTag") or ""
    if code:
        suffix = {"Before Operation": "beg", "After Operation": "end"}.get(tag, slug(tag) or "stage")
        base = f"{slug(code)}-{suffix}"
    else:
        key = slug(tag) or "story"
        counters[key] = counters.get(key, 0) + 1
        base = f"{key}-{counters[key]}"
    return f"{order:02d}-{base}.txt"


def default_target(entry_id: str) -> tuple[str, str]:
    m = re.fullmatch(r"main_(\d+)", entry_id)
    if m:
        return "main-story", f"chapter-{int(m.group(1)):02d}"
    return "side-stories", slug(entry_id)


# ---------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entry", nargs="?", help="Id entri di indeks, mis. main_0")
    ap.add_argument("--list", action="store_true", help="Tampilkan semua entri main story dan keluar")
    ap.add_argument("--category", help="main-story | side-stories (default dari id entri)")
    ap.add_argument("--id", dest="out_id", help="Id unit, mis. chapter-00 (default dari id entri)")
    ap.add_argument("--root", default="archive", help="Folder arsip (default: archive)")
    ap.add_argument("--ref", default=REF, help="Branch/commit sumber (default: main)")
    ap.add_argument("--force", action="store_true", help="Timpa file yang sudah ada")
    ap.add_argument("--dry-run", action="store_true", help="Hanya tampilkan rencana")
    args = ap.parse_args()

    index = load_index(args.ref)

    if args.list:
        for key, val in index.items():
            if re.fullmatch(r"main_\d+", key):
                print(f"{key:10} {len(val['infoUnlockDatas']):3} stage  {val['name']}")
        return 0
    if not args.entry:
        ap.error("butuh id entri (mis. main_0) atau --list")
    if args.entry not in index:
        print(f"ERROR: entri '{args.entry}' tidak ada di indeks", file=sys.stderr)
        return 1

    entry = index[args.entry]
    stages = sorted(entry["infoUnlockDatas"], key=lambda e: e["storySort"])
    cat_default, id_default = default_target(args.entry)
    category = args.category or cat_default
    out_id = args.out_id or id_default
    outdir = Path(args.root) / category / out_id
    sha = resolve_sha(args.ref)

    print(f"{args.entry}: {entry['name']} -> {outdir} ({len(stages)} stage, sumber {REPO}@{sha})")
    counters: dict = {}
    plan = [(stage_filename(s, i, counters), s) for i, s in enumerate(stages, 1)]
    if args.dry_run:
        for fname, s in plan:
            print(f"  {fname:34} {s['storyName']} [{s.get('avgTag')}]")
        return 0

    outdir.mkdir(parents=True, exist_ok=True)
    written = skipped = 0
    for fname, s in plan:
        target = outdir / fname
        if target.exists() and not args.force:
            print(f"  lewati (sudah ada): {fname}")
            skipped += 1
            continue
        url = RAW.format(ref=args.ref) + f"/story/{s['storyTxt']}.txt"
        try:
            raw = http_get(url)
        except urllib.error.HTTPError as e:
            print(f"ERROR: {url} -> HTTP {e.code}", file=sys.stderr)
            return 1
        body, stats = convert(raw)
        title = s["storyName"] + (f" ({s['avgTag']})" if s.get("avgTag") else "")
        code = (s.get("storyCode") or "").strip()
        header = [
            f"# Stage: {code + ' ' if code else ''}{title}",
            f"# Chapter: {args.entry} - {entry['name']}",
            f"# Story id: {s['storyId']}",
            f"# Source: {url.replace('/' + args.ref + '/', '/' + sha + '/', 1)}",
            "",
        ]
        target.write_text("\n".join(header) + body, encoding="utf-8", newline="\n")
        print(f"  ok  {fname:34} {stats['dialog_lines']:4} baris, {stats['choices']} pilihan")
        written += 1
    try:
        sys.path.insert(0, str(Path(__file__).parent))
        from make_manifest import build  # noqa: E402

        (outdir / "stages.md").write_text(build(outdir), encoding="utf-8", newline="\n")
    except Exception as e:  # noqa: BLE001
        print(f"peringatan: gagal menulis stages.md: {e}")
    print(f"selesai: {written} ditulis, {skipped} dilewati")
    return 0


if __name__ == "__main__":
    sys.exit(main())
