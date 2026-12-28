#!/usr/bin/env python3
"""Pemeriksaan hasil agent (dipakai koordinator). Hanya membaca file.

Mode:
    python scripts/check_output.py raw   main-story/chapter-00
    python scripts/check_output.py en    main-story/chapter-00
    python scripts/check_output.py id    main-story/chapter-00
    python scripts/check_output.py budget main-story/chapter-05   # anggaran panjang + perlu dipecah?
    python scripts/check_output.py stats <story-en.md> [<story-id.md>] --source-words N [--bible bible.md]

- raw : story-raw.md dan bible.md ada, jumlah penanda stage = jumlah file stage, tanpa NEXT_STAGE.
- en  : Story + Fast Summary en. Rasio kata Story terhadap dialog (maks 35%, min 20%),
        kata kerja pelaporan, kutipan, kata ganti vs bible, struktur, metadata.
- id  : Story + Fast Summary id. Kecocokan struktur dengan en, kebocoran teks Inggris, metadata.
- stats: ukur file sembarang (untuk membandingkan percobaan lama). Cetak JSON.

Keluar 0 jika tidak ada pelanggaran, 1 jika ada (baris 'PERIKSA:' / 'GAGAL:').
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

MAX_RATIO = 0.35
MAX_TOLERANCE = 0.45
MIN_RATIO = 0.28
MAX_REPORT_PER_1K = 15.0
REPORT = re.compile(
    r"\b(said|says|asked|told|explained|answered|replied|added|noted|stated|whispered|admitted|argued|insisted|mentioned|reminded|warned|pleaded|claimed)\b",
    re.I,
)
META_PLAYER = re.compile(r"(?<!record )\b(players?|pilihan pemain|dialogue options?|dialog options?)\b", re.I)
SENSORY = re.compile(
    r"\b(bedside|frantic|smiled|grinned|trembl\w*|sighed|nodded|glared|shrugged|coldly|warmly|sharply|tears|blushed|chuckled|smirked|gazed|stared)\b",
    re.I,
)
GENDER = re.compile(r"\b(he|she|his|her|him|himself|herself)\b", re.I)
EN_STOP = re.compile(r"\b(the|and|which|with|that|was|were|have|will|his|her|they|their|said)\b")
LINE_RE = re.compile(r"^[^:>\[#][^:]{0,60}: (.+)$")
SECTION_EN = ["Key Events", "Characters", "Terms and Lore", "Motivations, Conflicts and Consequences", "Source Notes"]
SECTION_ID = ["Ringkasan Kejadian Kunci", "Karakter", "Istilah dan Lore", "Motivasi, Konflik, dan Konsekuensi", "Catatan Sumber"]
# istilah resmi berbahasa Inggris yang wajar muncul di Story id
ID_ALLOWED = ["Inspection and Quarantine Zone", "Emergency Handling Act", "Neural Network", "Doctor Rescue Operation"]


FIRST_BLOCK = 8000      # kata dialog yang dihitung 35%
TAIL_RATIO = 0.15       # rasio untuk kata dialog di atas FIRST_BLOCK
CAP_NORMAL = 10000      # batas normal mutlak bagian Story (kata)
CAP_TOL = 12000         # batas toleransi mutlak (kata)
PART_THRESHOLD = 20000  # chapter di atas ini dipecah menjadi bagian


def budget(w: int) -> dict:
    """Anggaran panjang bagian Story en. 35% untuk 8.000 kata dialog pertama, 15% untuk sisanya."""
    base = MAX_RATIO * min(w, FIRST_BLOCK) + TAIL_RATIO * max(w - FIRST_BLOCK, 0)
    normal = min(int(base), CAP_NORMAL)
    tol = min(int(base * MAX_TOLERANCE / MAX_RATIO), CAP_TOL)
    target = int(round(normal * 0.91))
    minw = int(-(-normal * 0.8 // 1))
    return {"normal": normal, "tol": tol, "target": target, "min": minw, "paras": round(target / 85)}


def dialog_words(folder: Path) -> tuple[int, int]:
    files = sorted(folder.glob("*.txt"))
    n = 0
    for f in files:
        for line in f.read_text(encoding="utf-8").splitlines():
            m = LINE_RE.match(line)
            if m:
                n += len(m.group(1).split())
    return n, len(files)


def split_story(text: str) -> tuple[dict, str, str]:
    fm: dict = {}
    m = re.match(r"^---\n(.*?)\n---\n", text, flags=re.S)
    body = text
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                fm[k.strip()] = v.split("#")[0].strip().strip('"')
        body = text[m.end():]
    parts = re.split(r"^## (?:Discussion|Pembahasan)\b.*$", body, maxsplit=1, flags=re.M)
    story = re.sub(r"^# .*$", "", parts[0], count=1, flags=re.M)
    story = re.sub(r"^## (?:Story|Cerita)\b.*$", "", story, count=1, flags=re.M)
    disc = parts[1] if len(parts) > 1 else ""
    return fm, story, disc


def parse_pronouns(bible: Path) -> dict[str, str]:
    """Kembalikan {nama: 'none'|'she'|'he'} dari tabel Pronouns di bible.md."""
    out: dict[str, str] = {}
    if not bible.is_file():
        return out
    t = bible.read_text(encoding="utf-8")
    m = re.search(r"^## Pronouns\s*\n(.*?)(?=^## |\Z)", t, flags=re.S | re.M)
    if not m:
        return out
    for line in m.group(1).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and cells[0] and not set(cells[0]) <= set("-: ") and cells[0].lower() != "character":
            val = cells[1].lower()
            out[cells[0]] = "none" if val.startswith(("none", "tidak")) else ("she" if "she" in val else "he" if "he" in val else "none")
    return out


def sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]


def pronoun_flags(story: str, prn: dict[str, str]) -> list[str]:
    if not prn:
        return []
    none_names = [n for n, v in prn.items() if v == "none" and n != "Doctor"]
    named = [n for n, v in prn.items() if v != "none"]
    flags = []
    sents = sentences(story)
    for i, s in enumerate(sents):
        if not GENDER.search(s):
            continue
        has_none = [n for n in none_names if re.search(rf"\b{re.escape(n)}\b", s)]
        ctx = s + " " + (sents[i - 1] if i > 0 else "")
        has_named = [n for n in named if re.search(rf"\b{re.escape(n)}\b", ctx)]
        if has_none and not has_named:
            flags.append(f"[{'/'.join(has_none)}] {s[:140]}")
    return flags


def metrics(story: str) -> dict:
    words = len(story.split())
    rep = len(REPORT.findall(story))
    return {
        "words": words,
        "report_verbs_per_1k": round(rep * 1000 / max(words, 1), 1),
        "quotes": len(re.findall(r'"[^"\n]{8,}"', story)),
        "gender_pronouns": len(GENDER.findall(story)),
        "paragraphs": len([p for p in story.split("\n\n") if p.strip() and not p.strip().startswith("#")]),
        "scenes": len(re.findall(r"(?m)^### ", story)),
    }


def fast_summary(path: Path) -> tuple[int, int]:
    t = path.read_text(encoding="utf-8")
    t = re.sub(r"^---\n.*?\n---\n", "", t, flags=re.S)
    paras = [p for p in t.split("\n\n") if p.strip() and not p.strip().startswith("#")]
    return len(paras), len(" ".join(paras).split())


def notes_count(disc: str) -> int:
    m = re.search(r"^### (?:Source Notes|Catatan Sumber)\s*\n(.*)\Z", disc, flags=re.S | re.M)
    if not m:
        return -1
    return len([l for l in m.group(1).splitlines() if re.match(r"^\d+\.", l.strip())])


def list_count(disc: str, heading: str) -> int:
    m = re.search(rf"^### {re.escape(heading)}\s*\n(.*?)(?=^### |\Z)", disc, flags=re.S | re.M)
    return len([l for l in m.group(1).splitlines() if re.match(r"^\d+\.", l.strip())]) if m else -1


def check_raw(unit: str) -> int:
    arch = Path("archive") / unit
    src, n_stage = dialog_words(arch)
    bad = []
    parts = sorted(arch.glob("story-raw.part-*.md"))
    raws = parts if parts else [arch / "story-raw.md"]
    bible = arch / "bible.md"
    t = ""
    for r in raws:
        if not r.is_file():
            print(f"GAGAL: {r} tidak ada")
            return 1
        t += r.read_text(encoding="utf-8") + "\n"
    marks = re.findall(r"<!-- stage: (\S+)", t)
    files = [f.stem for f in sorted(arch.glob("*.txt"))]
    words = len(re.sub(r"<!--.*?-->", "", t).split())
    label = f"{len(raws)} bagian" if parts else "1 berkas"
    print(f"raw ({label}): {words} kata ({100 * words / max(src, 1):.0f}% dialog), penanda stage {len(marks)}/{n_stage}, [?:] {len(re.findall(r'\[\?:', t))}")
    if "NEXT_STAGE" in t:
        bad.append("penanda NEXT_STAGE tersisa")
    if marks != files:
        bad.append(f"penanda stage tidak sama dengan file stage (ada {len(marks)}, harusnya {n_stage})")
    if not bible.is_file():
        bad.append("bible.md tidak ada")
    else:
        b = bible.read_text(encoding="utf-8")
        for sec in ("## Pronouns", "## Cast", "## Glossary", "## Unclear"):
            if sec not in b:
                bad.append(f"bible.md tanpa bagian '{sec}'")
        print(f"bible: {len(b.split())} kata, kata ganti terdaftar {len(parse_pronouns(bible))}")
    for b_ in bad:
        print(f"PERIKSA: {b_}")
    return 1 if bad else 0


def show_budget(unit: str) -> int:
    arch = Path("archive") / unit
    src, n_stage = dialog_words(arch)
    b = budget(src)
    print(f"{unit}: {n_stage} stage, {src} kata dialog")
    print(f"  normal_max {b['normal']} ({100 * b['normal'] / max(src, 1):.0f}%), tolerance_max {b['tol']} ({100 * b['tol'] / max(src, 1):.0f}%), target {b['target']}, min {b['min']}, perkiraan {b['paras']} paragraf")
    print(f"  pecah menjadi bagian: {'YA (jalankan scripts/plan_parts.py)' if src > PART_THRESHOLD else 'tidak'}")
    return 0


def check_lang(lang: str, unit: str) -> int:
    arch = Path("archive") / unit
    src, n_stage = dialog_words(arch)
    story_p = Path(lang) / unit / "story.md"
    fast_p = Path(lang) / unit / "fast-summary.md"
    bad = []
    B = budget(src)
    print(f"sumber: {src} kata dialog, {n_stage} stage; batas normal {B['normal']} kata, toleransi {B['tol']} kata (dengan density-note), min {B['min']}")
    for p in (story_p, fast_p):
        if not p.is_file():
            print(f"GAGAL: {p} tidak ada")
            return 1
    text = story_p.read_text(encoding="utf-8")
    fm, story, disc = split_story(text)
    m = metrics(story)
    ratio = m["words"] / max(src, 1)
    print(f"{lang}: Story {m['words']} kata ({100 * ratio:.0f}% dialog), {m['scenes']} babak, {m['paragraphs']} paragraf, kutipan {m['quotes']}")
    if lang == "en":
        print(f"   kata kerja pelaporan {m['report_verbs_per_1k']}/1000 kata, he/she/his/her {m['gender_pronouns']}")
    note = Path("work") / unit / "density-note.md"
    if lang == "en":
        if m["words"] > B["tol"]:
            bad.append(f"Story {m['words']} kata melebihi toleransi {B['tol']}")
        elif m["words"] > B["normal"]:
            if note.is_file() and note.read_text(encoding="utf-8").strip():
                print(f"   toleransi kepadatan dipakai ({m['words']} > {B['normal']}), density-note.md ada")
            else:
                bad.append(f"Story {m['words']} kata di atas batas normal {B['normal']} tanpa work/{unit}/density-note.md")
        if m["words"] < B["min"]:
            bad.append(f"Story {m['words']} kata < minimal {B['min']}: terlalu pendek, kemungkinan menjadi sinopsis / hal penting hilang")
    else:
        print(f"   id: {m['words']} kata; acuan utama adalah en")
    if lang == "en" and m["report_verbs_per_1k"] > MAX_REPORT_PER_1K:
        bad.append(f"kata kerja pelaporan {m['report_verbs_per_1k']}/1000 kata > {MAX_REPORT_PER_1K:.0f} (tulis ulang paragraf berpola X said that)")
    if re.search(r"\b[Bb]ible\b|story-raw|stage-notes", text):
        bad.append("rujukan berkas internal (bible/story-raw/stage-notes) ada di teks publik; hapus")
    mp = sorted(set(w.lower() for w in META_PLAYER.findall(story)))
    if mp:
        bad.append(f"kata sudut pandang pemain di Story: {mp}")
    if lang == "en":
        sn = sorted(set(w.lower() for w in SENSORY.findall(story)))
        if sn:
            bad.append(f"kata inderawi untuk dicek terhadap sumber: {sn}")
    # metadata
    need = ["type", "category", "id", "title", "language", "source_dialog", "source_stages", "source_server", "status", "uncertain_items"]
    for k in need:
        if k not in fm:
            bad.append(f"metadata Story tanpa '{k}'")
    if fm.get("language") != lang:
        bad.append(f"metadata language='{fm.get('language')}' seharusnya '{lang}'")
    if fm.get("source_stages") and fm["source_stages"].isdigit() and int(fm["source_stages"]) != n_stage:
        bad.append(f"source_stages={fm['source_stages']} tapi stage di arsip {n_stage}")
    sections = SECTION_EN if lang == "en" else SECTION_ID
    head1 = "## Story" if lang == "en" else "## Cerita"
    head2 = "## Discussion" if lang == "en" else "## Pembahasan"
    if head1 not in text or head2 not in text:
        bad.append(f"judul bagian '{head1}'/'{head2}' tidak lengkap")
    if sections[-1] not in disc:
        bad.append(f"sub-bagian '{sections[-1]}' tidak ada")
    n_notes = notes_count(disc)
    if fm.get("uncertain_items", "").isdigit() and n_notes != int(fm["uncertain_items"]):
        bad.append(f"uncertain_items={fm['uncertain_items']} tapi butir catatan sumber {n_notes}")
    # penanda sisa
    for tok in ("NEXT_SECTION", "NEXT_STAGE", "<!-- NEXT", "[?:"):
        if tok in text:
            bad.append(f"penanda '{tok}' tersisa di Story")
    # fast summary
    paras, fw = fast_summary(fast_p)
    print(f"   fast summary: {paras} paragraf, {fw} kata")
    if not 1 <= paras <= 2:
        bad.append(f"Fast Summary {paras} paragraf (seharusnya 1-2)")
    if not 80 <= fw <= 320:
        bad.append(f"Fast Summary {fw} kata di luar 80-320")
    # tipografi
    for lbl, t in (("story", text), ("fast-summary", fast_p.read_text(encoding="utf-8"))):
        if t.count('"') % 2:
            bad.append(f"{lbl}: jumlah tanda kutip ganjil")
        if re.search(r"[^\S\n]{2,}\S", re.sub(r"^\s+", "", t, flags=re.M)):
            bad.append(f"{lbl}: spasi ganda")
        if re.search(r"\s[,.;!](?!\?)|\s\?(?!\?)", t):
            bad.append(f"{lbl}: spasi sebelum tanda baca")
    if lang == "en":
        prn = parse_pronouns(arch / "bible.md")
        flags = pronoun_flags(story, prn)
        if flags:
            bad.append(f"{len(flags)} kalimat kata ganti pada karakter tanpa bukti (periksa):")
            for f in flags[:8]:
                bad.append("   " + f)
        stage_words = re.findall(r"\b(\d-\d{1,2})\b", story)
        if stage_words:
            bad.append(f"kode stage di Story: {sorted(set(stage_words))}")
    else:
        en_p = Path("en") / unit / "story.md"
        if en_p.is_file():
            en_text = en_p.read_text(encoding="utf-8")
            _, en_story, en_disc = split_story(en_text)
            en_m = metrics(en_story)
            print(f"   padanan en: {en_m['words']} kata, id/en = {m['words'] / max(en_m['words'], 1):.2f}")
            if m["scenes"] != en_m["scenes"]:
                bad.append(f"jumlah babak id {m['scenes']} != en {en_m['scenes']}")
            for h_en, h_id in zip(SECTION_EN[:2] + SECTION_EN[4:], SECTION_ID[:2] + SECTION_ID[4:]):
                pass
            ke_en, ke_id = list_count(en_disc, "Key Events"), list_count(disc, "Ringkasan Kejadian Kunci")
            if ke_en != ke_id:
                bad.append(f"butir Key Events id {ke_id} != en {ke_en}")
            if notes_count(en_disc) != n_notes:
                bad.append(f"butir Catatan Sumber id {n_notes} != en {notes_count(en_disc)}")
        leaks = []
        for s in sentences(story + "\n" + disc):
            t = s
            for a in ID_ALLOWED:
                t = t.replace(a, "")
            if len(EN_STOP.findall(t)) >= 3:
                leaks.append(s[:140])
        if leaks:
            bad.append(f"{len(leaks)} kalimat terindikasi teks Inggris:")
            for s in leaks[:8]:
                bad.append("   " + s)
    for b in bad:
        print(f"PERIKSA: {b}")
    print("LOLOS" if not bad else "ADA TEMUAN")
    return 1 if bad else 0


def stats_mode(args: list[str]) -> int:
    bible = Path(args[args.index("--bible") + 1]) if "--bible" in args else None
    src = int(args[args.index("--source-words") + 1])
    paths = [a for a in args if a.endswith(".md") and (bible is None or Path(a) != bible)]
    out = {}
    for i, p in enumerate(paths):
        fm, story, disc = split_story(Path(p).read_text(encoding="utf-8"))
        m = metrics(story)
        m["pct_of_dialog"] = round(100 * m["words"] / src, 1)
        m["source_notes"] = notes_count(disc)
        if i == 0 and bible:
            m["pronoun_flags"] = len(pronoun_flags(story, parse_pronouns(bible)))
        out[p] = m
    print(json.dumps(out, indent=1))
    return 0


def main() -> int:
    a = sys.argv[1:]
    if len(a) < 2:
        print(__doc__)
        return 1
    mode = a[0]
    if mode == "raw":
        return check_raw(a[1].strip("/"))
    if mode == "budget":
        return show_budget(a[1].strip("/"))
    if mode in ("en", "id"):
        return check_lang(mode, a[1].strip("/"))
    if mode == "stats":
        return stats_mode(a[1:])
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main())
