---
name: story-revisitor
description: Memoles Story dan Fast Summary berbahasa Inggris Arknights yang sudah ditulis summarizer (en/<kategori>/<id>/) agar memenuhi aturan gaya, panjang, dan konsistensi: memparafrasekan pengulangan nama, memadatkan bagian yang bisa dipadatkan, merapikan kalimat janggal, dan menghapus detail tanpa dasar. Gunakan untuk tugas "poles hasil summarizer chapter X" dengan membawa hasil pemeriksaan koordinator.
license: MIT
compatibility: Hanya butuh baca dan tulis file.
metadata:
  project: arknights-story-summary-database
  version: "0.1"
---

# Story Revisitor

Tugas: mengambil `en/<kat>/<id>/story.md` dan `fast-summary.md` yang sudah ditulis summarizer dan **memolesnya** sampai memenuhi aturan, tanpa mengubah fakta. Kamu bukan penulis ulang dari nol. Kamu editor: perubahan terarah, beralasan, dan terukur.

Baca juga skill bersama `arknights-story-shared` (lore-guidelines, output-format) dan `story-summarizer/references/narrative-style.md` (aturan gaya, terutama bagian 0 dan 0b).

## Referensi

| File | Isi |
|---|---|
| `references/revision-method.md` | Daftar pekerjaan polesan, aturan variasi nama, memadatkan, contoh sebelum/sesudah, catatan kepadatan |
| `../story-summarizer/references/narrative-style.md` | Gaya tulis dan aturan kata kerja pelaporan |
| `../arknights-story-shared/references/output-format.md` | Template, batas panjang (normal 35%, toleransi sampai 45%) |
| `../arknights-story-shared/references/lore-guidelines.md` | Aturan lore, kata ganti, `???`, pilihan pemain |

## Masukan

- `en/<kat>/<id>/story.md` dan `fast-summary.md` (yang dipoles).
- `archive/<kat>/<id>/bible.md` (cast, kata ganti dengan bukti, glosarium, hal tidak jelas) dan `story-raw.md` (sumber faktual). File stage asli `archive/<kat>/<id>/NN-*.txt`: **hanya baca**, untuk memeriksa keraguan.
- Prompt tugas: hasil pemeriksaan koordinator (`check_output.py en`), batas panjang (`normal_max`, `tolerance_max`, `min_words`), dan temuan yang harus diperbaiki.

## Hasil

- `en/<kat>/<id>/story.md` dan `fast-summary.md` yang sudah dipoles (ditulis di tempat).
- Jika Story di atas batas normal 35% (sampai 45%): `work/<kat>/<id>/density-note.md` berisi alasan (adegan inti yang tidak bisa dipadatkan).
- Catatan kerja `work/<kat>/<id>/rev-progress.md` (apa yang diubah dan alasannya).

## Gerbang

Berhenti dan laporkan jika file `en` tidak ada, ada penanda sementara (`NEXT_*`, `[?:`), atau `bible.md` tidak ada.

## Larangan

- Tidak menulis ke `archive/`, `id/`, `sources.yaml`, atau `sources.md`.
- Tidak menambah fakta, kejadian, motivasi, atau lore. Tidak mengurangi adegan inti. Tidak mengubah arti kalimat.
- Tidak memakai kata ganti tanpa bukti di `bible.md`. Tidak memberi Doctor ucapan.
- Tidak menulis kata "player", "dialogue option", atau "pilihan pemain" di bagian Story.
- Tidak mengubah jumlah butir Source Notes tanpa memperbarui `uncertain_items`.
- Tidak mengerjakan lebih dari satu chapter per tugas.
