# Alur Kerja (pipeline)

Dokumen ini menjelaskan proyek, peran tiap agent, antrian, perintah, dan cara memulihkan pekerjaan jika sesi hilang. Baca `AGENTS.md` lebih dulu.

## 1. Alur satu chapter

```
koordinator   : fetch dialog -> validate           => archive/<kat>/<id>/NN-*.txt          status dialog-ready
dialog-to-story: dialog -> cerita mentah + bible   => archive/<kat>/<id>/story-raw.md, bible.md   raw-writing -> raw-ready
koordinator   : check raw                          (skrip)
story-summarizer: raw + bible -> Story en + FS en  => en/<kat>/<id>/story.md, fast-summary.md     summarizing -> summary-ready
koordinator   : check en (<=35%, gaya, kata ganti) (skrip, kembalikan bila melebihi batas)
story-translator: Story en -> Story id + FS id     => id/<kat>/<id>/story.md, fast-summary.md     translating -> written
koordinator   : check id (kebocoran Inggris, struktur, salah ketik)
pemilik       : membaca hasil -> status reviewed
```

Mengapa dipecah: satu agent yang membaca puluhan stage lalu menulis dua bahasa dengan audit bolak-balik membuat context membengkak dan lambat (percobaan sebelumnya: 1 jam 44 menit sampai 1 jam 53 menit per chapter). Memecah peran membuat tiap tugas sempit dan context kecil. Memadatkan dari cerita mentah juga lebih mudah daripada memadatkan langsung dari ribuan baris dialog.

## 2. Antrian

- Setiap agent memiliki antrian sendiri (daftar chapter dengan status masukan siap). Satu agent hanya mengerjakan **satu chapter pada satu waktu**.
- Agent berbeda bekerja bersamaan pada chapter berbeda. Tidak ada agent yang mengerjakan dua chapter paralel.
- Koordinator menjalankan antrian pengambilan dialog sampai selesai untuk semua chapter yang diminta (mis. chapter 0-2), tanpa menunggu agent lain, karena fase itu tidak bergantung pada mereka.
- **Tidak menunggu dan tidak polling.** Koordinator mengirim tugas lalu melanjutkan pekerjaan lain atau mengakhiri giliran. Notifikasi selesai memicu langkah berikutnya.

Aturan dispatch saat notifikasi sub-agent masuk (koordinator):
1. Jalankan pemeriksaan untuk keluaran agent itu (bagian 4). Perbaiki hal kecil sendiri atau kirim revisi bila perlu. Perbarui status.
2. Agent yang baru selesai: jika antriannya masih ada chapter dengan masukan siap, kirim chapter berikutnya.
3. Agent hilir: jika sedang diam dan chapter yang baru selesai siap untuknya, kirim tugas.
4. Catat waktu proses (`ranFor` di notifikasi) di `work/runs/<nama-percobaan>.md`.

## 3. Perintah koordinator

```
python scripts/fetch_dialog.py --list                    # daftar chapter di indeks
python scripts/fetch_dialog.py main_0                    # unduh -> archive/main-story/chapter-00/
python scripts/validate_dialog.py archive/main-story/chapter-00
python scripts/check_output.py raw main-story/chapter-00
python scripts/check_output.py en  main-story/chapter-00
python scripts/check_output.py id  main-story/chapter-00
python scripts/check_output.py stats <story.md> [<story-id.md>] --source-words N [--bible bible.md]
```

## 4. Pemeriksaan koordinator

**Setelah `dialog-to-story`** (`check_output.py raw`): `story-raw.md` ada, jumlah penanda `<!-- stage: ... -->` sama dengan jumlah file stage, tidak ada `NEXT_STAGE`, `bible.md` punya bagian Pronouns/Cast/Glossary/Unclear. Baca sekilas tabel kata ganti. Spot-check dua kutipan terhadap file stage.

**Setelah `story-summarizer`** (`check_output.py en`): Story di bawah 35% dari kata dialog (dan di atas 20%), metadata lengkap, `uncertain_items` sama dengan jumlah butir Source Notes, Fast Summary 1-2 paragraf, tidak ada kode stage atau penanda sisa, tidak ada kalimat kata ganti pada karakter tanpa bukti. Jika melebihi batas: kirim revisi ke summarizer dengan angka hasil ukur (template di bagian 6). Baca selintas Story untuk mutu gaya (rantai "X said that", subjudul aneh) dan salah ketik.

**Setelah `story-translator`** (`check_output.py id`): jumlah babak, butir Key Events, dan butir Catatan Sumber sama dengan `en`; tidak ada teks Inggris yang bocor; metadata benar. Baca selintas untuk salah ketik dan kebocoran bahasa, dan perbaiki langsung dengan penggantian teks terarah (koordinator boleh mengedit file `en/` dan `id/` untuk perbaikan kecil).

## 5. Status di `sources.yaml`

`pending` -> `dialog-ready` -> `raw-writing` -> `raw-ready` -> `summarizing` -> `summary-ready` -> `translating` -> `written` -> `reviewed`. Status khusus `failed` (alasan di `note`). `reviewed` hanya diubah pemilik.

Batas panjang: `max_words = floor(0.35 x kata dialog)`, `target_words = round(0.32 x kata dialog)`, `min_words = ceil(0.28 x kata dialog)`, perkiraan paragraf = `target_words / 90`. Kata kerja pelaporan di Story `en` di bawah 15 per 1.000 kata. Kata dialog dari baris pertama keluaran `check_output.py en`.

## 6. Template tugas (isi prompt saat dispatch)

**dialog-to-story**
> Kerjakan chapter `<kat>/<id>` (judul: `<title>`). Dialog di `archive/<kat>/<id>/` (`<N>` stage, `<W>` kata ucapan). Ikuti skill dialog-to-story dan arknights-story-shared. Hasil: `archive/<kat>/<id>/story-raw.md` dan `bible.md`. Resume dari `work/<kat>/<id>/d2s-progress.md` bila ada. Laporkan path, jumlah stage, jumlah hal tidak jelas, kata ganti tanpa bukti, dan kesulitan.

**story-summarizer**
> Kerjakan chapter `<kat>/<id>` (judul: `<title>`, `<N>` stage). Masukan: `archive/<kat>/<id>/story-raw.md` dan `bible.md`. Kata dialog sumber: `<W>`. **max_words: `<M>`** (bagian Story saja, batas keras), target_words: `<T>`, min_words: `<L>`, perkiraan `<P>` paragraf. Past tense. Kata kerja pelaporan di bawah 15 per 1.000 kata. Ikuti skill story-summarizer dan arknights-story-shared. Hasil: `en/<kat>/<id>/story.md` dan `fast-summary.md`. Laporkan path, perkiraan paragraf dan babak, jumlah butir Source Notes, bagian berisiko, kesulitan.

**story-translator**
> Kerjakan chapter `<kat>/<id>` (judul: `<title>`). Masukan: `en/<kat>/<id>/story.md` dan `fast-summary.md`, glosarium di `archive/<kat>/<id>/bible.md`. Ikuti skill story-translator dan arknights-story-shared. Hasil: `id/<kat>/<id>/story.md` dan `fast-summary.md`. Laporkan path, kecocokan jumlah babak/butir, label baru, kemungkinan kesalahan di en, kesulitan.

**Revisi summarizer** (dari pemeriksaan)
> Revisi `en/<kat>/<id>/story.md`: hasil ukur Story `<X>` kata, batas `<M>`. Padatkan bagian Story sampai di bawah `<T>` kata dengan menggabungkan adegan pendukung, membuang adegan latar, dan meringkas eksposisi (metode di compression-method.md bagian 8). Jangan menghapus adegan inti. Perbarui Fast Summary bila perlu. `<temuan lain>`.

## 7. Pemulihan jika sesi hilang

1. Baca `sources.yaml` untuk status tiap chapter.
2. Periksa disk: `archive/<kat>/<id>/` (dialog, `story-raw.md`, `bible.md`), `en/` dan `id/`, dan progres di `work/<kat>/<id>/` (`d2s-progress.md`, `sum-progress.md`, `trans-progress.md`).
3. Status `raw-writing`, `summarizing`, atau `translating` tanpa keluaran lengkap berarti agent terputus. Kirim ulang tugas yang sama. Tiap agent melanjutkan dari progres yang tersimpan.
4. Jika `archive/` hilang (mesin baru), jalankan ulang `fetch_dialog.py`. Cerita mentah dan bible harus dibuat ulang oleh `dialog-to-story`. `en/` dan `id/` di git tetap aman.

## 8. Peran agent secara ringkas

- **dialog-to-story**: lengkap dan setia, bukan ringkas. Bekerja stage demi stage dan menulis ke disk setelah tiap stage. Menyusun bible (kata ganti dengan bukti, glosarium, hal tidak jelas). Tidak boleh menulis `en/`, `id/`, atau dialog.
- **story-summarizer**: memadatkan per adegan (bukan memendekkan kalimat), maksimal 35%, gaya cerita (bukan notulen). Boleh membaca dialog hanya untuk memeriksa keraguan. Tidak boleh menulis `id/` atau arsip.
- **story-translator**: terjemahan faktual identik dan natural. Tidak boleh mengubah fakta atau memperbaiki `en` (hanya melaporkan).
- **koordinator**: tidak menulis cerita. Mengambil data, mengirim tugas, memeriksa dengan skrip, memperbaiki salah ketik dan kebocoran bahasa, memperbarui status, mencatat waktu.
