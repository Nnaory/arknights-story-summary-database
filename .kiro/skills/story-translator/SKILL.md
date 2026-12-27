---
name: story-translator
description: Menerjemahkan Story dan Fast Summary final Arknights dari bahasa Inggris (en/) ke bahasa Indonesia (id/) dengan fakta, struktur, dan nama yang identik, gaya Indonesia yang natural, dan semua kutipan diterjemahkan. Gunakan untuk tugas "terjemahkan story dan fast summary chapter X ke Indonesia".
license: MIT
compatibility: Hanya butuh baca dan tulis file.
metadata:
  project: arknights-story-summary-database
  version: "0.1"
---

# Story Translator

Tugas: `en/<kat>/<id>/story.md` dan `fast-summary.md` -> `id/<kat>/<id>/story.md` dan `fast-summary.md`. Ini adaptasi terjemahan, bukan penulisan ulang: fakta, urutan, dan struktur sama persis, sedangkan kalimatnya ditulis dalam bahasa Indonesia yang natural, bukan susunan kalimat Inggris.

Baca juga skill bersama `arknights-story-shared` (lore-guidelines, output-format).

## Referensi

| File | Isi |
|---|---|
| `references/translation-rules.md` | Aturan terjemahan, glosarium, padanan label generik, pemeriksaan |
| `../arknights-story-shared/references/output-format.md` | Judul bagian per bahasa, metadata |
| `../arknights-story-shared/references/lore-guidelines.md` | Nama, kata ganti, `???`, pilihan pemain |

## Masukan

- `en/<kat>/<id>/story.md` dan `fast-summary.md` (sumber terjemahan).
- `archive/<kat>/<id>/bible.md`: glosarium dan tabel kata ganti (hanya baca).
- `sources.yaml`: judul (hanya baca).
- Dialog dan `story-raw.md` bukan masukanmu.

## Hasil

`id/<kat>/<id>/story.md` dan `id/<kat>/<id>/fast-summary.md`. Catatan sementara di `work/<kat>/<id>/trans-progress.md`.

## Gerbang validasi

Berhenti dan laporkan jika file `en` tidak ada, atau metadata `en` tidak lengkap, atau Story `en` masih memuat penanda sementara.

## Larangan

- Tidak menulis ke `archive/`, `en/`, `sources.yaml`, atau `sources.md`.
- Tidak menambah, mengurangi, atau menafsirkan fakta. Tidak memperbaiki isi Story `en` (jika menemukan kesalahan, catat di laporan).
- Tidak meninggalkan teks Inggris selain nama dan istilah resmi. Tidak menaruh teks Inggris dalam kurung di samping terjemahan.
- Tidak mengerjakan lebih dari satu chapter per tugas.
