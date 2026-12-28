# AGENTS.md: panduan untuk agent

Dibaca otomatis oleh agent Kiro. Pemilik repo berbicara dalam bahasa Indonesia, jadi balas dalam bahasa Indonesia. Isi di `en/` dan `id/` mengikuti bahasa foldernya. Rincian alur kerja, antrian, template tugas, dan pemulihan sesi ada di **`docs/workflow.md`**. Asal data dialog ada di `docs/data-source.md`. Urutan batch dan chapter yang akan dikerjakan ada di **`docs/tasks.md`**.

## Tujuan

Database ringkasan cerita Arknights (bukan dialog per stage): setiap chapter menjadi cerita yang enak dibaca seperti novel dengan detail informasi terjaga. Per chapter ada Story (Story/Cerita + Discussion/Pembahasan) dan Fast Summary 1-2 paragraf, dalam bahasa Inggris dan Indonesia.

## Lima peran, satu antrian tiap agent

| Peran | Tugas | Masukan -> Keluaran |
|---|---|---|
| **Koordinator** (agent utama) | Ambil dialog, validasi, kirim tugas, periksa tiap hasil dengan skrip, perbaiki salah ketik dan kebocoran bahasa, perbarui status | `sources.yaml` -> `archive/.../NN-*.txt`, status |
| **`dialog-to-story`** | Dialog menjadi cerita mentah lengkap + bible | `archive/.../NN-*.txt` -> `archive/.../story-raw.md`, `bible.md` |
| **`story-summarizer`** | Memadatkan cerita mentah menjadi Story en + Fast Summary en | `story-raw.md`, `bible.md` -> `en/.../story.md`, `fast-summary.md` |
| **`story-revisitor`** | Memoles hasil summarizer: variasi pengulangan nama, memadatkan, merapikan, menghapus detail tanpa dasar | `en/.../*.md` + temuan koordinator -> `en/.../*.md` (di tempat) |
| **`story-translator`** | Menerjemahkan Story dan Fast Summary en ke id | `en/.../*.md`, `bible.md` -> `id/.../story.md`, `fast-summary.md` |

Alur satu chapter: `fetch` (koordinator) -> `dialog-to-story` -> cek -> `story-summarizer` -> cek -> `story-revisitor` -> **review koordinator** -> `story-translator` -> cek.

Aturan panjang bagian Story `en`: **skala bertingkat** (35% untuk 8.000 kata dialog pertama + 15% untuk sisanya; maksimal normal 10.000 kata). Toleransi sampai +29% (maks 12.000 kata) hanya jika chapter berisi banyak adegan inti, dengan `work/<kat>/<id>/density-note.md`. Hitung dengan `python scripts/check_output.py budget <kat>/<id>`. Kata kerja pelaporan di bawah 15 per 1.000 kata. Past tense. **Chapter di atas 20.000 kata dialog dipecah menjadi bagian** (lihat `docs/workflow.md` bagian 9).

Model kerja:
- Tiap agent punya **antrian sendiri** dan mengerjakan **satu chapter pada satu waktu**. Satu agent tidak pernah memegang dua tugas.
- Agent berbeda boleh bekerja bersamaan pada chapter berbeda (pipeline).
- Tiap agent mulai ketika masukannya siap: summarizer setelah ada `story-raw.md`, revisitor setelah Story en lolos cek awal, translator setelah Story en lolos review koordinator.
- Koordinator tidak menunggu dan tidak polling. Notifikasi selesai dari sub-agent datang sendiri dan memicu langkah berikutnya.

## Struktur

```
AGENTS.md  README.md  sources.yaml (status; hanya koordinator yang menulis)  sources.md (pribadi, di-ignore)
docs/      data-source.md  workflow.md  tasks.md
archive/   dialog + story-raw.md + bible.md   (lokal, di-ignore git)
work/      catatan kerja dan progres agent     (lokal, di-ignore git)
en/ id/    hasil akhir yang di-commit: <kategori>/<id>/story.md dan fast-summary.md
scripts/   fetch_dialog.py  validate_dialog.py  check_output.py  plan_parts.py  make_manifest.py
.kiro/     agents/ dan skills/ (arknights-story-shared, dialog-to-story, story-summarizer, story-revisitor, story-translator)
```

Kategori: `main-story` atau `side-stories`. Id main story: `chapter-NN`.

## Aturan umum

- Agent tidak punya alat daftar folder: nama file stage dibaca dari `archive/<kat>/<id>/stages.md` (dibuat `fetch_dialog.py` atau `make_manifest.py`), jangan ditebak.
- Dialog di `archive/` adalah satu-satunya dasar fakta. Jangan menambah lore dari ingatan.
- Hak cipta: dialog, cerita mentah, dan catatan tidak di-commit. Story hanya memuat kutipan pendek dan selektif.
- Sub-agent berjalan tanpa prompt izin berkat permissions.yaml workspace (template `docs/permissions.workspace.yaml`, penjelasan `docs/workflow.md` bagian 10). Jika sub-agent berhenti lama tanpa kemajuan, periksa apakah ia menunggu izin.
- Hanya koordinator yang mengubah `sources.yaml`. Tidak ada agent yang mengubah `sources.md`.
- Laporan akhir tiap batch: singkat saja (hasil secara umum dan ada masalah atau tidak). Tanpa tabel statistik dan perbandingan, kecuali diminta pemilik. Statistik tetap dicatat di `work/runs/` untuk keperluan internal.
- Jangan commit atau push tanpa diminta pemilik.
- Bila ragu pada keputusan yang berdampak, tanyakan ke pemilik dengan format: pertanyaan lalu rekomendasi.
- Jika sesi hilang: baca `docs/workflow.md` bagian "Pemulihan", lalu pulihkan keadaan dari disk.
