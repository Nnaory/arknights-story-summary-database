---
name: arknights-story-writer
description: Mengubah transkrip video summary cerita Arknights (.vtt) menjadi dokumen Story naratif (bagian Cerita + Pembahasan) dan Fast Summary 1-2 paragraf dalam Markdown, masing-masing dalam bahasa Inggris (en) dan Indonesia (id). Gunakan saat menulis, merevisi, atau memeriksa ulang Story atau Fast Summary Arknights dari transkrip di archive/, atau saat memeriksa akurasi lore, kronologi, dan konsistensi karakter hasil tulisan.
license: MIT
compatibility: Hanya butuh baca dan tulis file. Tidak butuh shell, jaringan, atau script.
metadata:
  project: arknights-story-summary-database
  version: "0.1"
---

# Arknights Story Writer

Skill untuk adaptasi transkrip menjadi cerita. Sumber kebenaran satu-satunya adalah transkrip `.vtt`. Tugasnya menulis ulang dengan baik, bukan menambah isi.

Teknik chapter writing, konsistensi suara, dan revisi/continuity diadaptasi dari repository `danjdewhurst/story-skills` (MIT), lalu disesuaikan untuk adaptasi dari sumber yang sudah ada, bukan penulisan fiksi orisinal.

## Referensi (baca sebelum menulis)

| File | Isi | Kapan dibaca |
|---|---|---|
| `references/narrative-style.md` | Gaya tulis, alur, dialog, suara karakter | Sebelum menulis Story |
| `references/lore-guidelines.md` | Akurasi lore, istilah, kronologi, larangan mengarang | Sebelum menulis dan saat audit |
| `references/output-format.md` | Template Story dan Fast Summary, metadata, penamaan file | Sebelum menyimpan file |

Baca ketiganya sekali di awal tiap sesi penulisan. Jangan menebak aturan yang sudah tertulis di sana.

## Prinsip inti

1. **Setia pada sumber.** Setiap kejadian, dialog, motivasi, nama, dan fakta lore harus punya dasar di transkrip. Kalau tidak ada dasarnya, jangan ditulis.
2. **Pisahkan yang pasti dari yang tidak jelas.** Transkrip auto-caption sering salah dengar. Tandai yang meragukan, jangan dihaluskan menjadi fakta.
3. **Kronologi tetap.** Urutan kejadian di Story mengikuti urutan di sumber. Flashback atau lompatan waktu ditulis sebagai flashback, bukan diurutkan ulang diam-diam.
4. **Mengalir, bukan transkripsi.** Gabungkan banyak baris subtitle menjadi adegan. Jangan satu subtitle satu paragraf.
5. **Suara karakter konsisten.** Cara bicara tiap karakter sama dari awal sampai akhir dokumen.
6. **Fast Summary diturunkan dari Story**, bukan dari transkrip lagi.

## Alur kerja

### 1. Validasi sumber (gerbang wajib)

Jangan menulis apa pun sebelum lolos. Periksa `<lang>/archive/<kategori>/<id>/<id>.vtt` (transkrip bahasa Inggris ada di `en/archive/`). Skrip bantu: `python scripts/validate_transcript.py <path>` bila shell tersedia, jika tidak periksa manual:

- File ada dan bisa dibaca.
- Diawali `WEBVTT` dan berisi cue bertimestamp dengan teks.
- Isinya tidak kosong dan tidak jelas rusak (bukan potongan acak, bukan bahasa yang sama sekali tidak terkait).
- Cakupannya masuk akal untuk chapter yang diminta (judul/isi cocok, bukan chapter lain, bukan terpotong di tengah).

Jika gagal, **berhenti**, jangan membuat file Story atau Fast Summary, dan laporkan alasan serta file yang bermasalah. Jangan memperbaiki, mengganti, atau menulis ke `archive/`.

### 2. Bersihkan baca (di kepala, bukan di file)

Auto-caption VTT biasanya mengulang baris (rolling captions) dan memuat tag waktu inline. Baca isinya sebagai teks utuh, buang duplikasi, abaikan tag. Jangan mengubah file `.vtt`.

### 3. Susun daftar fakta dan outline sebelum prosa

Dari transkrip, catat secara terpisah:

- **Kejadian** berurutan.
- **Karakter** dan peran, hubungan, motivasi yang dinyatakan di sumber.
- **Tempat, organisasi, istilah** beserta ejaan yang dipakai sumber.
- **Dialog penting** yang layak dipertahankan.
- **Hal tidak jelas**: nama yang kemungkinan salah dengar, bagian yang ambigu, lompatan yang tidak dijelaskan.

Lalu buat outline adegan: tujuan adegan, siapa yang terlibat, apa yang berubah, bagaimana adegan berakhir. Outline ini rujukan internal. Jangan dimasukkan ke file.

### 4. Tulis Story

Ikuti `references/narrative-style.md` dan template di `references/output-format.md`. Struktur: metadata, bagian **Cerita** / **Story** (fokus bercerita), bagian **Pembahasan** / **Discussion** (penjelasan di akhir). Tulis versi `en` dulu dari transkrip dan audit. Setelah lolos, tulis versi `id` sebagai padanan faktual versi `en` (aturan di `output-format.md` bagian 1), lalu audit ulang terhadap transkrip.

Selama menulis, cek tiap kalimat terhadap daftar fakta. Kalimat yang memuat fakta di luar daftar harus dipotong, termasuk sebab-akibat, latar sejarah, atau perasaan karakter yang tidak dinyatakan sumber. Transisi atau deskripsi suasana yang tidak menambah fakta boleh.

### 5. Revisi dan cek continuity

Setelah draf selesai, lakukan audit terpisah dari menulis (jangan menilai sambil menulis):

1. **Setia sumber.** Telusuri tiap kejadian, nama, dan dialog di Story ke bagian transkrip. Yang tidak terlacak dihapus atau ditandai tidak jelas.
2. **Kronologi.** Urutan Story sama dengan sumber. Tidak ada karakter yang bertindak setelah mati/pergi tanpa dasar, tidak ada yang tahu informasi sebelum mengetahuinya.
3. **Konsistensi karakter dan istilah.** Satu ejaan untuk satu nama di seluruh dokumen. Gelar, afiliasi, dan hubungan antar karakter tidak berubah tanpa alasan.
4. **Suara dan alur.** Tidak ada bagian yang terasa seperti daftar subtitle. Tidak ada pengulangan yang tidak perlu.
5. **Pemisahan fakta/ketidakjelasan.** Semua keraguan dari langkah 3 muncul di Pembahasan (bagian "Catatan sumber"), bukan tersamar di Cerita.

Jika ada temuan, perbaiki dengan perubahan minimal. Kutip kedua sisi konflik saat melaporkannya. Ulangi audit pada bagian yang diubah.

### 6. Tulis Fast Summary

Hanya setelah Story bahasa itu selesai dan lolos audit. Buat satu Fast Summary per bahasa, dari Story bahasanya. Turunkan dari Story, 1-2 paragraf, tanpa dialog, memuat situasi awal, konflik utama, perkembangan penting, dan hasil/konsekuensi. Tidak boleh memuat fakta yang tidak ada di Story.

### 7. Simpan dan laporkan

Simpan hanya ke `en/` dan `id/` pada folder `stories/` dan `fast-summaries/` sesuai penamaan di `references/output-format.md`. Jangan menimpa file yang sudah ada tanpa diminta. Jika file sudah ada, laporkan dan tanyakan atau tulis hanya bila diminta merevisi.

Laporan akhir singkat: empat file yang dibuat, jumlah hal tidak jelas yang ditandai, dan masalah validasi bila ada.

## Larangan

- Tidak menulis atau mengubah apa pun di `archive/` (di `en/` maupun `id/`).
- Tidak membuat Story dari transkrip yang belum tersedia atau tidak valid.
- Tidak mengarang kejadian, dialog, motivasi, karakter, atau lore.
- Tidak mengisi celah sumber dengan pengetahuan di luar transkrip, kecuali untuk menormalkan ejaan nama yang jelas salah dengar (aturan di `lore-guidelines.md`).
- Tidak menulis cerita alternatif di Fast Summary.

