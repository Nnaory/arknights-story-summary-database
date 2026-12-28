---
name: arknights-story-shared
description: Aturan bersama untuk semua agent penulis cerita Arknights di repo ini (dialog-to-story, story-summarizer, story-translator). Memuat aturan akurasi lore, ejaan, kata ganti, pembicara ???, pilihan pemain, kronologi, serta format output (path, metadata, template Story dan Fast Summary). Gunakan setiap kali menulis, memadatkan, atau menerjemahkan cerita Arknights dari dialog resmi.
license: MIT
compatibility: Hanya butuh baca dan tulis file.
metadata:
  project: arknights-story-summary-database
  version: "0.3"
---

# Arknights Story: aturan bersama

Skill ini dibaca oleh ketiga agent penulis. Tiap agent juga punya skill perannya sendiri. Jika ada konflik, aturan yang lebih ketat berlaku.

## Referensi

| File | Isi |
|---|---|
| `references/lore-guidelines.md` | Hierarki sumber, larangan mengarang, tingkat kepastian, ejaan, kata ganti, `???`, pilihan pemain, kronologi |
| `references/output-format.md` | Lokasi file, status, metadata, template Story dan Fast Summary, batas panjang |

## Ringkasan aturan yang tidak boleh dilanggar

1. Dialog resmi di `archive/<kategori>/<id>/NN-*.txt` adalah satu-satunya dasar fakta. Cerita mentah (`story-raw.md`) dan `bible.md` hanyalah turunan. Jika berbeda dengan dialog, dialog yang benar.
2. Jangan mengarang kejadian, dialog, motivasi, karakter, atau lore. Jangan memakai pengetahuan di luar dialog.
3. Ejaan nama persis seperti di dialog. Satu entitas satu ejaan, identik di `en` dan `id`.
4. Kata ganti hanya jika ada bukti di dialog (lihat tabel kata ganti di `bible.md`). Doctor selalu netral dan tidak pernah diberi ucapan.
5. `???` dan `(unattributed)` tidak ditetapkan identitasnya tanpa bukti. Pilihan pemain tidak dijadikan kanon.
6. Yang tidak jelas dicatat, tidak ditebak. Catatan itu berakhir sebagai Catatan Sumber / Source Notes di Story final.
7. Tidak menulis ke `archive/**/*.txt`, `sources.yaml`, atau `sources.md`.
8. Kutipan pendek dan selektif. Tidak menyalin adegan panjang.

- **Nama file stage**: baca `archive/<kat>/<id>/stages.md` untuk nama persis (nomor stage tidak berurutan, tidak ada alat daftar folder). Jangan menebak nama.
