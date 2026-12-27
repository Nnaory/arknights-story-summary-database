# Arknights Story Summary Database

Database ringkasan cerita Arknights yang ditulis agar enak dibaca seperti cerita, dengan detail informasi tetap terjaga. Bukan dialog per stage.

## Alur kerja

Video YouTube summary per chapter -> transcript (VTT) -> cerita naratif -> disimpan di repo.

## Struktur

```
archive/         Transcript mentah (.vtt)
stories/         Cerita lengkap yang enak dibaca
fast-summaries/  Ringkasan cepat
scripts/         Script untuk tugas berulang
sources.yaml     Daftar sumber video
.kiro/           Konfigurasi agent dan skill Kiro
```

Setiap chapter punya tiga berkas dengan nama yang sama, contoh `chapter-00`:

- `archive/main-story/chapter-00/chapter-00.vtt`
- `stories/main-story/chapter-00/chapter-00.md`
- `fast-summaries/main-story/chapter-00/chapter-00.md`

## Status

Tahap persiapan repository. Konten belum ditambahkan.
