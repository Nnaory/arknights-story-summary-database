# AGENTS.md: panduan untuk agent

Dibaca otomatis oleh agent Kiro. Pemilik repo berbicara dalam bahasa Indonesia, jadi balas dalam bahasa Indonesia. Isi di `en/` dan `id/` mengikuti bahasa foldernya. Rincian alur kerja, antrian, dan template tugas ada di **`docs/workflow.md`**. Asal data dialog ada di `docs/data-source.md`.

## Tujuan

Database ringkasan cerita Arknights (bukan dialog per stage): setiap chapter menjadi cerita yang enak dibaca seperti novel dengan detail informasi terjaga. Per chapter ada Story (Story/Cerita + Discussion/Pembahasan) dan Fast Summary 1-2 paragraf, dalam bahasa Inggris dan Indonesia.

## Empat agent, satu antrian tiap agent

| Agent | Tugas | Masukan -> Keluaran |
|---|---|---|
| **Koordinator** (agent utama) | Ambil dialog, validasi, kirim tugas ke agent lain, periksa tiap hasil dengan skrip, perbaiki kebocoran bahasa dan salah ketik, perbarui status | `sources.yaml` -> `archive/.../NN-*.txt`, status |
| **`dialog-to-story`** | Dialog menjadi cerita mentah lengkap + bible | `archive/.../NN-*.txt` -> `archive/.../story-raw.md`, `bible.md` |
| **`story-summarizer`** | Memadatkan cerita mentah menjadi Story final en (28-35% dari kata dialog, kata kerja pelaporan di bawah 15/1000 kata) + Fast Summary en | `story-raw.md`, `bible.md` -> `en/.../story.md`, `fast-summary.md` |
| **`story-translator`** | Menerjemahkan Story dan Fast Summary en ke id | `en/.../*.md`, `bible.md` -> `id/.../story.md`, `fast-summary.md` |

Model kerja:
- Tiap agent punya **antrian sendiri** dan mengerjakan **satu chapter pada satu waktu**. Satu agent tidak pernah memegang dua tugas sekaligus.
- Agent berbeda boleh bekerja bersamaan pada chapter berbeda (mis. translator mengerjakan chapter 0 sementara summarizer mengerjakan chapter 1).
- Tiap agent mulai bekerja ketika tugas masuk antriannya: summarizer setelah ada `story-raw.md`, translator setelah ada Story en yang lolos pemeriksaan.
- Koordinator tidak menunggu dan tidak polling. Notifikasi selesai dari sub-agent datang sendiri. Setiap notifikasi memicu langkah berikutnya: periksa hasil, lalu kirim tugas berikutnya untuk agent yang baru selesai (bila antriannya ada isi) dan untuk agent hilir (bila agent hilir sedang diam).

## Struktur

```
AGENTS.md  README.md  sources.yaml (status; hanya koordinator yang menulis)  sources.md (pribadi, di-ignore)
docs/      data-source.md  workflow.md
archive/   dialog + story-raw.md + bible.md   (lokal, di-ignore git)
work/      catatan kerja dan progres agent     (lokal, di-ignore git)
en/ id/    hasil akhir yang di-commit: <kategori>/<id>/story.md dan fast-summary.md
scripts/   fetch_dialog.py  validate_dialog.py  check_output.py
.kiro/     agents/ dan skills/ (arknights-story-shared, dialog-to-story, story-summarizer, story-translator)
```

Kategori: `main-story` atau `side-stories`. Id main story: `chapter-NN`.

## Aturan umum

- Dialog di `archive/` adalah satu-satunya dasar fakta. Jangan menambah lore dari ingatan.
- Hak cipta: dialog, cerita mentah, dan catatan tidak di-commit. Story hanya memuat kutipan pendek dan selektif.
- Hanya koordinator yang mengubah `sources.yaml`. Tidak ada agent yang mengubah `sources.md`.
- Jangan commit atau push tanpa diminta pemilik.
- Bila ragu pada keputusan yang berdampak, tanyakan ke pemilik dengan format: pertanyaan lalu rekomendasi.
- Jika sesi hilang: baca `docs/workflow.md` bagian "Pemulihan", lalu pulihkan keadaan dari disk (status di `sources.yaml`, file di `archive/` dan `en/`, `id/`, progres di `work/`).
