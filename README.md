# Arknights Story Summary Database

Database ringkasan cerita Arknights yang ditulis agar enak dibaca seperti cerita, dengan detail informasi tetap terjaga. Bukan dialog per stage.

## Alur kerja

Video YouTube summary per chapter -> transcript (VTT) -> cerita naratif -> disimpan di repo.

## Struktur

```
en/                 Isi berbahasa Inggris
id/                 Isi berbahasa Indonesia (struktur sama dengan en/)
  archive/          Transkrip mentah (.vtt), hanya dibaca
  stories/          Cerita lengkap yang enak dibaca (Story + Pembahasan)
  fast-summaries/   Ringkasan cepat 1-2 paragraf
scripts/            Script untuk tugas berulang (extract & validate transkrip)
sources.yaml        Daftar sumber video
.kiro/              Konfigurasi agent dan skill Kiro
```

Transkrip disimpan di pohon bahasa transkripnya (video berbahasa Inggris: `en/archive/`). Story dan Fast Summary dibuat di kedua bahasa dari transkrip yang sama.

Contoh `chapter-00`:

- `en/archive/main-story/chapter-00/chapter-00.vtt`
- `en/stories/main-story/chapter-00/chapter-00.md` dan `id/stories/main-story/chapter-00/chapter-00.md`
- `en/fast-summaries/main-story/chapter-00/chapter-00.md` dan `id/fast-summaries/main-story/chapter-00/chapter-00.md`

## Alur kerja

1. `python scripts/extract_transcript.py <url> --out en/archive/<kategori>/<id>/<id>.vtt` (butuh `pip install yt-dlp`).
2. `python scripts/validate_transcript.py <file.vtt>`.
3. Agent `story-narrator` menulis Story dan Fast Summary en dan id.

`sources.md` adalah catatan pribadi dan di-ignore git.
## Status

Tahap persiapan repository. Konten belum ditambahkan.

