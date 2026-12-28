# Daftar Tugas (urutan pengerjaan)

Antrian pekerjaan proyek. Status per chapter yang sebenarnya ada di `sources.yaml` (hanya koordinator yang mengubahnya). Dokumen ini mencatat urutan batch, ukuran chapter hasil pengukuran, alasan pembagian, dan hal yang harus diputuskan sebelum batch berikutnya. Alur dan peran agent: `docs/workflow.md`.

## Aturan batch

- Satu batch kecil dikerjakan sampai selesai, dievaluasi, lalu batch berikutnya dimulai.
- Di dalam batch tiap agent punya antrian sendiri (urut nomor chapter) dan mengerjakan satu chapter pada satu waktu. Agent berbeda bekerja bersamaan pada chapter berbeda.
- Sebelum batch: unduh dialog semua chapter di batch, validasi, hitung kata dialog, dan tulis anggaran panjang tiap chapter.
- Sesudah batch: laporan statistik (`check_output.py`), waktu per agent, temuan, lalu perbaikan skill bila perlu. Commit; push setelah pemilik membaca hasil.

## Ukuran chapter main story (diukur dari dialog yang sudah diunduh)

Kata dialog = kata ucapan saja (tanpa nama pembicara dan header), diukur seperti `check_output.py`.

| Chapter | Judul | Stage | Kata dialog | Story 35% (aturan sekarang) |
|---|---|---|---|---|
| 0 | Evil Time Part 1 | 14 | 6.849 | 2.397 |
| 1 | Evil Time Part 2 | 12 | 4.721 | 1.652 |
| 2 | Separated Hearts | 20 | 7.585 | 2.654 |
| 3 | Stinging Shock | 16 | 7.743 | 2.710 |
| 4 | Burning Run | 20 | 8.574 | 3.000 |
| 5 | Necessary Solutions | 17 | 14.285 | 4.999 |
| 6 | Partial Necrosis | 27 | 34.311 | 12.008 |
| 7 | The Birth of Tragedy | 20 | 44.412 | 15.544 |
| 8 | Roaring Flare | 39 | 77.931 | 27.275 |
| 9 | Stormwatch | 20 | 43.767 | 15.318 |
| 10 | Shatterpoint | 28 | 61.503 | 21.526 |
| 11 | Return To Mist | 27 | 46.930 | 16.425 |
| 12 | All Quiet Under the Thunder | 27 | 49.847 | 17.446 |
| 13 | The Whirlpool that is Passion | 27 | 54.241 | 18.984 |
| 14 | Absolved Will Be the Seekers | 41 | 93.205 | 32.621 |
| 15 | Dissociative Recombination | 25 | 48.576 | 17.001 |

Chapter 0-4 kecil (5-9 ribu kata). Chapter 5 sampai 15 jauh lebih besar: total sekitar 569.000 kata dialog. Aturan 35% menghasilkan Story 5.000 sampai 32.000 kata per chapter, setara satu novela per chapter. Itu terlalu panjang untuk dibaca sebagai ringkasan, dan satu agent tidak bisa membaca cerita mentah sebesar itu sekaligus (cerita mentah sekitar 100% dari dialog, jadi chapter 8 sekitar 78.000 kata, chapter 14 sekitar 93.000 kata).

## Batch

| Batch | Chapter main story | Status |
|---|---|---|
| 1 | 0, 1 | selesai, written (uji coba alur) |
| 2 | 2, 3, 4 | selesai, written (draf, belum direview pemilik) |
| 3 | 5 (14k kata), 6 (34k kata), 7 (44k kata) | **menunggu keputusan kebijakan chapter besar (lihat bawah)** |
| 4 | 8 (78k), 9 (44k) | menunggu |
| 5 | 10 (62k), 11 (47k), 12 (50k) | menunggu |
| 6 | 13 (54k), 14 (93k), 15 (49k) | menunggu |
| 7+ | Side story / event | belum direncanakan (id event dan penamaan folder perlu diputuskan) |

Dialog chapter 0-15 sudah diunduh dan lolos `validate_dialog.py`. Satu stage (14-22 Before Operation) memang tidak punya teks di data sumber.

## Masalah yang harus diputuskan sebelum batch 3 (chapter besar)

1. **Kebijakan panjang Story untuk chapter besar.** Usul (skala bertingkat): 35% untuk 8.000 kata dialog pertama, 15% untuk sisanya, tanpa mengubah toleransi 45% pada bagian pertama. Contoh perkiraan Story: chapter 5 sekitar 3.700 kata, chapter 6 sekitar 6.700, chapter 8 sekitar 13.300, chapter 14 sekitar 15.000. Batas mutlak per chapter sekitar 10.000 kata bisa ditambahkan.
2. **Pemecahan per bagian (part).** Chapter di atas sekitar 20.000 kata dialog dipecah menjadi bagian berdasarkan rentang stage (sekitar 15.000-20.000 kata dialog per bagian). Tiap bagian melewati `dialog-to-story` (resume dengan rentang stage), `story-summarizer` (ringkasan bagian), lalu hasilnya digabung menjadi satu Story per chapter. Revisitor dan translator bekerja per bagian lalu gabungan. Ini membutuhkan perubahan skill dan `check_output.py` sebelum chapter 6 dan seterusnya.
3. **Waktu.** `dialog-to-story` memerlukan sekitar 1 menit per 1.000 kata dialog (8-9 menit untuk 8.000 kata). Total dialog chapter 5-15 sekitar 569.000 kata, jadi sekitar 9-10 jam untuk fase itu saja jika berurutan. Pilihan: tetap satu `dialog-to-story` pada satu waktu, atau izinkan dua instance paralel untuk chapter berbeda.
4. **Mutu.** Chapter besar memerlukan bible per bagian yang digabung, supaya kata ganti dan glosarium konsisten antar bagian.

## Urutan dalam satu batch (alur sekarang, untuk chapter kecil)

1. Koordinator: `fetch_dialog.py` untuk semua chapter batch, lalu `validate_dialog.py`, lalu hitung anggaran. Status `dialog-ready`.
2. `dialog-to-story`: chapter berurutan nomor, satu per satu.
3. Setiap chapter yang `raw-ready` dan lolos `check_output.py raw` masuk antrian `story-summarizer`.
4. Setiap chapter `summary-ready` masuk antrian `story-revisitor`. Koordinator menyertakan keluaran `check_output.py en` di prompt.
5. Setelah review koordinator disetujui, chapter masuk antrian `story-translator`.
6. Setelah `check_output.py id` lolos dan perbaikan kecil selesai: status `written`.

## Riwayat

- Batch 1: uji coba tiga alur (satu agent; tiga agent; empat agent dengan revisitor). Alur empat agent dipilih.
- Batch 2: chapter 2-4 lewat alur empat agent. Semua `written`, Story 32-34% dari dialog, kata kerja pelaporan 3-14 per 1.000 kata. Waktu agent sekitar 15-17 menit per chapter (jam dinding batch sekitar 36 menit). Perbaikan selama batch: tiga kesalahan klaim kecil di `en`/`id`, dan salah deteksi "record player" di skrip.
- Setelah batch 2: dialog chapter 5-15 diunduh, konverter ditambah penanganan `[delay]`, `[charslot]`, `[animtext]`, dan validator menerima stage tanpa dialog.
