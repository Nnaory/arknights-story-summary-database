# Daftar Tugas (urutan pengerjaan)

Antrian pekerjaan proyek. Status per chapter yang sebenarnya ada di `sources.yaml` (hanya koordinator yang mengubahnya). Dokumen ini mencatat urutan batch, ukuran chapter hasil pengukuran, alasan pembagian, dan hal yang harus diputuskan sebelum batch berikutnya. Alur dan peran agent: `docs/workflow.md`.

## Aturan batch

- Satu batch kecil dikerjakan sampai selesai, dievaluasi, lalu batch berikutnya dimulai.
- Di dalam batch tiap agent punya antrian sendiri (urut nomor chapter) dan mengerjakan satu chapter pada satu waktu. Agent berbeda bekerja bersamaan pada chapter berbeda.
- Sebelum batch: unduh dialog semua chapter di batch, validasi, hitung kata dialog, dan tulis anggaran panjang tiap chapter.
- Sesudah batch: laporan statistik (`check_output.py`), waktu per agent, temuan, lalu perbaikan skill bila perlu. Commit; push setelah pemilik membaca hasil.

## Ukuran chapter main story (diukur dari dialog yang sudah diunduh)

Kata dialog = kata ucapan saja (tanpa nama pembicara dan header), diukur seperti `check_output.py`.

| Chapter | Judul | Stage | Kata dialog | Story 35% (aturan lama, tidak dipakai lagi untuk chapter besar) |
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
| 3 | 5 (14k kata), 6 (34k kata, 2 bagian), 7 (44k kata, 3 bagian) | selesai, written (draf, belum direview pemilik) |
| 4 | 8 (78k, 5 bagian), 9 (44k, 3 bagian) | selesai, written (draf) |
| 5 | 10 (62k), 11 (47k), 12 (50k) | menunggu |
| 6 | 13 (54k), 14 (93k), 15 (49k) | menunggu |
| 7+ | Side story / event | belum direncanakan (id event dan penamaan folder perlu diputuskan) |

Dialog chapter 0-15 sudah diunduh dan lolos `validate_dialog.py`. Satu stage (14-22 Before Operation) memang tidak punya teks di data sumber.

## Kebijakan chapter besar (disetujui pemilik)

1. **Panjang Story skala bertingkat**: 35% untuk 8.000 kata dialog pertama + 15% untuk sisanya. normal_max maksimal 10.000 kata, tolerance_max maksimal 12.000 kata (hanya dengan density-note). target sekitar 91% normal_max, min 80% normal_max. Hitung: `python scripts/check_output.py budget <kat>/<id>`.
2. **Pemecahan per bagian (mode bagian)** untuk chapter di atas 20.000 kata dialog: `python scripts/plan_parts.py <kat>/<id> --write`. Detail alur: `docs/workflow.md` bagian 9.
3. **Satu instance per agent** pada satu waktu. Dua instance `dialog-to-story` paralel baru dipertimbangkan setelah waktu bagian pertama terukur.
4. **Chapter 5 sebagai uji** dengan alur sekarang (14.285 kata, satu bagian), lalu chapter 6 dan 7 dengan mode bagian.

### Anggaran chapter 5-15

| Chapter | Kata dialog | normal_max | tolerance_max | target | min | Bagian |
|---|---|---|---|---|---|---|
| 5 | 14285 | 3742 | 4812 | 3405 | 2994 | 1 |
| 6 | 34311 | 6746 | 8674 | 6139 | 5397 | 2 |
| 7 | 44412 | 8261 | 10622 | 7518 | 6609 | 3 |
| 8 | 77931 | 10000 | 12000 | 9100 | 8000 | 5 |
| 9 | 43767 | 8165 | 10497 | 7430 | 6532 | 3 |
| 10 | 61503 | 10000 | 12000 | 9100 | 8000 | 4 |
| 11 | 46930 | 8639 | 11107 | 7861 | 6912 | 3 |
| 12 | 49847 | 9077 | 11670 | 8260 | 7262 | 3 |
| 13 | 54241 | 9736 | 12000 | 8860 | 7789 | 4 |
| 14 | 93205 | 10000 | 12000 | 9100 | 8000 | 6 |
| 15 | 48576 | 8886 | 11425 | 8086 | 7109 | 3 |

Perkiraan waktu `dialog-to-story` sekitar 1 menit per 1.000 kata dialog; total chapter 5-15 sekitar 569.000 kata (sekitar 9-10 jam fase itu saja).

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
- Batch 3: chapter 5-7 selesai (jam dinding sekitar 232 menit, termasuk sekitar 3 jam menunggu izin yang sudah diperbaiki, lihat workflow.md bagian 10). Story en 3.471 / 6.416 / 8.120 kata (24% / 19% / 18% dari dialog), kata kerja pelaporan 5-9 per 1.000 kata. Mode bagian bekerja. Temuan: rujukan internal `(bible Unclear N)` bocor ke Source Notes chapter 6-7 (dibersihkan; checker kini menandainya).
- Batch 4: chapter 8-9 selesai. Dua instance dialog-to-story paralel berhasil. Hambatan: fs_write terputus pada file besar (perakitan chapter 8 butuh 57 menit); summarizer/revisitor/translator harus bekerja per babak dengan penggantian teks terarah untuk Story di atas sekitar 8.000 kata.
