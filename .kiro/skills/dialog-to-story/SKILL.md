---
name: dialog-to-story
description: Mengubah dialog resmi satu chapter Arknights (file stage .txt di archive/) menjadi cerita mentah berbahasa Inggris (story-raw.md) yang lengkap, setia, dan kronologis, ditambah bible.md (cast, tabel kata ganti, glosarium, hal tidak jelas). Hasil ini bahan baku untuk summarizer, bukan cerita final. Gunakan untuk tugas "buat cerita mentah dari dialog chapter X".
license: MIT
compatibility: Hanya butuh baca dan tulis file.
metadata:
  project: arknights-story-summary-database
  version: "0.1"
---

# Dialog to Story

Tugas: dialog satu chapter -> `story-raw.md` + `bible.md`. Kamu menerjemahkan format dialog menjadi prosa bahasa Inggris yang lengkap dan setia. Kamu **tidak** memadatkan dan tidak memikirkan panjang akhir. Pemadatan dilakukan agent lain. Yang dituntut darimu: tidak ada fakta yang hilang, tidak ada yang dikarang.

Baca juga skill bersama `arknights-story-shared` (lore-guidelines, output-format) sebelum mulai.

## Referensi

| File | Isi |
|---|---|
| `references/method.md` | Alur per stage, resume, pemeriksaan mandiri |
| `references/raw-story-format.md` | Format `story-raw.md`, `bible.md`, `stage-notes.md`, aturan menulis cerita mentah |

## Sumber dan format dialog

Folder `archive/<kategori>/<id>/` berisi file stage berurutan `NN-*.txt`, bahasa Inggris, data resmi:

- Header `# Stage:`, `# Chapter:`, `# Story id:`, `# Source:`.
- `Speaker: teks`. `(unattributed)` jika tanpa label pembicara. `???` adalah pembicara yang disembunyikan.
- `>> Player choice: 1) ... | 2) ...` lalu `>> If choice N:` untuk cabang pilihan pemain.
- `[Battle begins]`, `[On-screen text] ...`.
- Baris kosong memisahkan adegan. Nama pemain ditulis "Doctor".
- Dialog tidak memuat deskripsi adegan, aksi, atau ekspresi.

## Daftar file stage (WAJIB)

Kamu tidak punya alat untuk melihat isi folder, dan nama file stage tidak berurutan (nomor stage di game melompat, mis. `09-5-6-beg` langsung setelah `08-5-4-end`). **Jangan menebak nama file.** Baca `archive/<kat>/<id>/stages.md` (manifest: nomor urut, nama file persis, jumlah kata, judul stage), lalu buka tiap stage dengan nama persis dari tabel itu. Jika manifest tidak ada, berhenti dan laporkan (koordinator membuatnya dengan `python scripts/make_manifest.py <kat>/<id>`). Jika sebuah pembacaan file gagal (file tidak ditemukan), periksa lagi nama di manifest, jangan mencoba nama lain secara acak.

## Hasil kerja

- `archive/<kategori>/<id>/story-raw.md`: cerita mentah lengkap, satu bagian per stage, ditandai komentar `<!-- stage: ... -->`.
- `archive/<kategori>/<id>/bible.md`: cast, tabel kata ganti (dengan bukti), glosarium, garis waktu, daftar hal tidak jelas, benang cerita.
- Catatan sementara di `work/<kategori>/<id>/` (`d2s-progress.md`, `stage-notes.md`).

Format lengkap ada di `references/raw-story-format.md`.

## Gerbang validasi

Jangan menulis apa pun sebelum lolos:
- Folder arsip ada dan berisi file `.txt` dengan awalan urutan `NN-` berurutan tanpa celah.
- Tiap file punya header `# Stage:` dan setidaknya satu baris dialog. Tidak ada sisa perintah skrip (`[Command(...)]`) atau `{@...}`.

Jika gagal, berhenti dan laporkan. Jangan memperbaiki file dialog.

## Mode bagian (chapter besar)

Chapter di atas sekitar 20.000 kata dialog dipecah menjadi bagian (part). Rencana ada di `archive/<kat>/<id>/parts.json` (milik koordinator; hanya baca). Prompt tugas menyebut `part N dari M` dan rentang stage. Satu tugas = satu bagian. Aturan khusus ada di `references/method.md` bagian "Mode bagian". Ringkasnya:

- Hasil bagian: `archive/<kat>/<id>/story-raw.part-NN.md` (bukan `story-raw.md`), berisi hanya stage pada rentang itu.
- `work/<kat>/<id>/stage-notes.md` bersifat kumulatif lintas bagian: baca dulu isinya (bukti kata ganti dan ejaan dari bagian sebelumnya), lalu tambahkan blok stage baru.
- `bible.md` hanya dikompilasi pada **bagian terakhir**, dari seluruh `stage-notes.md` (semua bagian).

## Larangan

- Tidak menulis ke `archive/**/*.txt`, `sources.yaml`, `sources.md`, `en/`, atau `id/`.
- Tidak mengarang kejadian, dialog, motivasi, karakter, atau lore. Tidak menambah deskripsi yang tidak ada di dialog.
- Tidak memakai kata ganti tanpa bukti. Tidak membuat Doctor berbicara. Tidak memilih satu cabang pilihan sebagai kanon.
- Tidak melewati stage. Tidak menggabungkan beberapa stage tanpa penanda stage.
- Tidak mengerjakan lebih dari satu chapter (atau satu bagian dalam mode bagian) per tugas.
