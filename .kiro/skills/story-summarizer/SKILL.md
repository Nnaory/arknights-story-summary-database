---
name: story-summarizer
description: Merangkum cerita mentah Arknights (story-raw.md + bible.md di archive/) menjadi Story final berbahasa Inggris yang enak dibaca (bagian Story + Discussion) dan Fast Summary 1-2 paragraf, dengan panjang bagian Story 28-35% dari jumlah kata dialog sumber (target 30-35%; toleransi sampai 45% diurus revisitor dengan density-note). Hasil ini kemudian dipoles oleh agent `story-revisitor`. Gunakan untuk tugas "padatkan cerita mentah chapter X menjadi Story dan Fast Summary".
license: MIT
compatibility: Hanya butuh baca dan tulis file.
metadata:
  project: arknights-story-summary-database
  version: "0.1"
---

# Story Summarizer

Tugas: `story-raw.md` + `bible.md` -> `en/<kat>/<id>/story.md` dan `fast-summary.md`. Kamu mengubah cerita mentah yang lengkap tapi monoton menjadi cerita padat yang mengalir, tanpa menambah fakta.

Baca juga skill bersama `arknights-story-shared` (lore-guidelines, output-format) sebelum mulai.

## Referensi

| File | Isi |
|---|---|
| `references/compression-method.md` | Cara memadatkan: reverse outline, anggaran per adegan, seleksi, audit, revisi |
| `references/narrative-style.md` | Gaya tulis. **Bagian 0 (cerita, bukan notulen) adalah aturan terpenting** |
| `../arknights-story-shared/references/output-format.md` | Template, metadata, judul bagian, batas panjang |
| `../arknights-story-shared/references/lore-guidelines.md` | Aturan lore, kata ganti, `???`, pilihan pemain |

## Masukan

- `archive/<kat>/<id>/story-raw.md` dan `bible.md` (utama).
- Prompt tugas memuat: judul, jumlah stage, jumlah kata dialog sumber, **`normal_max` (35%), `target` (sekitar 32%) dan `min` (28%)** untuk bagian Story.
- File stage asli `archive/<kat>/<id>/NN-*.txt`: **hanya baca** dan hanya untuk memeriksa keraguan atau kutipan tertentu. Jangan menulis ulang dari dialog.

## Hasil

- `en/<kat>/<id>/story.md`: metadata, `## Story` (bagian 1), `## Discussion` (bagian 2). Bagian 1 maksimal `normal_max`.
- `en/<kat>/<id>/fast-summary.md`: 1-2 paragraf.
- Catatan sementara di `work/<kat>/<id>/` (`sum-progress.md`, `sum-outline.md`).

## Mode bagian (chapter besar)

Untuk chapter yang dipecah (ada `archive/<kat>/<id>/parts.json` dan `story-raw.part-*.md`), satu tugas = satu bagian, dan anggaran kata per bagian ada di prompt (bagian dari anggaran chapter). Aturan lengkap di `references/compression-method.md` bagian "Mode bagian". Ringkasnya:

- Masukan bagian N: `story-raw.part-NN.md` dan `bible.md` (utuh, sudah dikompilasi).
- Hasil bagian N: `work/<kat>/<id>/part-NN-story.md` (hanya bagian `###` babak, tanpa front matter, tanpa Discussion) dan `work/<kat>/<id>/part-NN-notes.md` (Key Events bagian itu dan butir Source Notes bagian itu).
- Tugas **bagian terakhir** juga merakit: menggabungkan semua `part-*-story.md` menjadi `en/<kat>/<id>/story.md` (dengan front matter, `# Judul`, `## Story`, `## Discussion` dari catatan bagian), membersihkan sambungan antar bagian, dan menulis `fast-summary.md` untuk seluruh chapter.

## Gerbang validasi

Berhenti dan laporkan jika: `story-raw.md` atau `bible.md` tidak ada, penanda `<!-- NEXT_STAGE -->` masih ada, atau jumlah komentar `<!-- stage: ... -->` tidak sama dengan jumlah stage di prompt.

## Larangan

- Tidak menulis ke `archive/`, `id/`, `sources.yaml`, atau `sources.md`.
- Tidak menambah fakta yang tidak ada di cerita mentah/dialog. Tidak memakai pengetahuan di luar sumber.
- Tidak melampaui `normal_max` dan tidak di bawah `min`. Tidak memotong hal penting demi pendek (lihat seleksi di `compression-method.md`).
- Tidak menulis kata "player", "dialogue option", atau "pilihan pemain" di bagian Story (pilihan pemain hanya di Source Notes). Kata kerja pelaporan di bawah 15 per 1.000 kata. Past tense.
- Tidak menyalin `[?: ...]` ke Story. Tidak memakai kode atau nama stage sebagai subjudul.
- Tidak mengerjakan lebih dari satu chapter per tugas.
