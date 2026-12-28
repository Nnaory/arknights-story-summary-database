# Arknights Story Summary Database

Database ringkasan cerita Arknights yang ditulis agar enak dibaca seperti cerita, dengan detail informasi tetap terjaga. Bukan dialog per stage. Tersedia dalam bahasa Inggris (`en/`) dan Indonesia (`id/`).

## Isi

Setiap chapter punya dua dokumen per bahasa:

- `story.md`: **Cerita** (narasi) dan **Pembahasan** (penjelasan di akhir).
- `fast-summary.md`: ringkasan 1-2 paragraf.

```
en/main-story/chapter-00/story.md
en/main-story/chapter-00/fast-summary.md
id/main-story/chapter-00/story.md
id/main-story/chapter-00/fast-summary.md
```

## Cara dibuat

Dialog resmi game (bahasa Inggris) -> cerita mentah (`dialog-to-story`) -> ringkasan (`story-summarizer`) -> poles (`story-revisitor`) -> terjemahan (`story-translator`) -> `en/` dan `id/`. Alur lengkap di [docs/workflow.md](docs/workflow.md). Dialog sumber tidak disertakan di repo. Asal data dan cara mengambil ulang ada di [docs/data-source.md](docs/data-source.md). Panduan untuk agent ada di [AGENTS.md](AGENTS.md).

```
archive/   dialog sumber, cerita mentah, bible (lokal, tidak di-commit)
work/      catatan kerja agent (lokal, tidak di-commit)
en/ id/    hasil akhir
scripts/   fetch_dialog.py, validate_dialog.py, check_output.py
.kiro/     agent dan skill Kiro
```

## Status

Tahap uji coba. Konten baru Chapter 0 (draf).

Cerita dan karakter Arknights adalah milik Hypergryph/Yostar. Proyek ini adalah ringkasan penggemar tidak resmi.