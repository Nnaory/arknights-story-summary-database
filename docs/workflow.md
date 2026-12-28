# Alur Kerja (pipeline)

Dokumen ini menjelaskan proyek, peran tiap agent, antrian, perintah, dan cara memulihkan pekerjaan jika sesi hilang. Baca `AGENTS.md` lebih dulu.

## 1. Alur satu chapter

```
koordinator     : fetch dialog -> validate               => archive/<kat>/<id>/NN-*.txt                         dialog-ready
dialog-to-story : dialog -> cerita mentah + bible        => archive/<kat>/<id>/story-raw.md, bible.md           raw-writing -> raw-ready
koordinator     : check raw                              (skrip)
story-summarizer: raw + bible -> Story en + FS en        => en/<kat>/<id>/story.md, fast-summary.md             summarizing -> summary-ready
koordinator     : check en                               (skrip; rangkum temuan untuk revisitor)
story-revisitor : poles Story en + FS en                 => en/<kat>/<id>/ (di tempat), work/.../density-note.md polishing -> polish-ready
koordinator     : REVIEW (check en + baca selintas)      (setujui, atau kirim revisi lagi ke revisitor; maks 2 putaran)
story-translator: Story en -> Story id + FS id           => id/<kat>/<id>/story.md, fast-summary.md             translating -> written
koordinator     : check id (kebocoran Inggris, struktur, salah ketik)
pemilik         : membaca hasil -> status reviewed
```

Mengapa dipecah: satu agent yang membaca puluhan stage lalu menulis dua bahasa dengan audit bolak-balik membuat context membengkak dan lambat (percobaan awal: 1 jam 44 menit sampai 1 jam 53 menit per chapter). Memecah peran membuat tiap tugas sempit dan context kecil. Revisitor ada karena summarizer, setelah memadatkan, hampir selalu meninggalkan pengulangan nama (karena kata ganti tanpa bukti), kata kerja pelaporan berlebih, estimasi panjang yang meleset, dan kalimat janggal. Memolesnya adalah pekerjaan editor tersendiri.

## 2. Antrian

- Setiap agent memiliki antrian sendiri (daftar chapter dengan status masukan siap). Satu agent hanya mengerjakan **satu chapter pada satu waktu**.
- Agent berbeda bekerja bersamaan pada chapter berbeda.
- Koordinator menjalankan antrian pengambilan dialog sampai selesai untuk semua chapter yang diminta (mis. chapter 0-2), tanpa menunggu agent lain.
- **Tidak menunggu dan tidak polling.** Koordinator mengirim tugas lalu melanjutkan pekerjaan lain atau mengakhiri giliran. Notifikasi selesai memicu langkah berikutnya.

Aturan dispatch saat notifikasi sub-agent masuk (koordinator):
1. Jalankan pemeriksaan untuk keluaran agent itu (bagian 4). Perbaiki hal kecil sendiri atau kirim revisi bila perlu. Perbarui status.
2. Agent yang baru selesai: jika antriannya masih ada chapter dengan masukan siap, kirim chapter berikutnya.
3. Agent hilir: jika sedang diam dan chapter yang baru selesai siap untuknya, kirim tugas.
4. Catat waktu proses (`ranFor`) di `work/runs/<nama-percobaan>.md`.

## 3. Perintah koordinator

Agent tidak punya alat daftar folder. Setiap folder chapter di `archive/` harus punya `stages.md` (manifest nama file stage). `fetch_dialog.py` menulisnya otomatis; untuk chapter yang sudah ada: `python scripts/make_manifest.py --all`. Semua template tugas `dialog-to-story` dan agent lain yang membuka stage harus menyebut manifest ini.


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

**Setelah `story-summarizer`** (`check_output.py en`): kumpulkan semua baris `PERIKSA` sebagai temuan untuk revisitor. Jangan mengembalikan ke summarizer untuk polesan gaya (itu tugas revisitor). Kembalikan ke summarizer hanya jika file gagal total (struktur salah, fakta salah besar, atau di atas 45%).

**Setelah `story-revisitor`** (review koordinator, `check_output.py en`):
- Story 28-35% dari kata dialog; atau 35-45% **dengan** `work/<kat>/<id>/density-note.md` yang menjelaskan adegan inti. Di atas 45% tidak diterima.
- Kata kerja pelaporan di bawah 15 per 1.000 kata. Tidak ada kata sudut pandang pemain atau detail inderawi tanpa dasar. Past tense.
- Metadata lengkap, `uncertain_items` sama dengan jumlah butir Source Notes, Fast Summary 1-2 paragraf, tidak ada kode stage atau penanda sisa.
- Pengulangan nama: baca selintas satu atau dua babak panjang. Tidak ada kalimat berantai yang diawali nama yang sama lebih dari dua kali.
- Kalimat kata ganti yang ditandai skrip: periksa terhadap tabel `bible.md` (banyak salah deteksi).
- Jika belum memenuhi: kirim revisi lagi ke revisitor (maksimal dua putaran total). Jika masih belum, laporkan ke pemilik dengan angka.
- Perbaiki salah ketik dan hal kecil sendiri dengan penggantian teks terarah.

**Setelah `story-translator`** (`check_output.py id`): jumlah babak, butir Key Events, dan butir Catatan Sumber sama dengan `en`; tidak ada teks Inggris yang bocor; metadata benar. Baca selintas untuk salah ketik dan kebocoran bahasa, dan perbaiki langsung. Pastikan istilah yang sama (mis. "Radiant Knight") diterjemahkan konsisten antar chapter.

## 5. Status di `sources.yaml`

`pending` -> `dialog-ready` -> `raw-writing` -> `raw-ready` -> `summarizing` -> `summary-ready` -> `polishing` -> `polish-ready` -> `translating` -> `written` -> `reviewed`. Status khusus `failed` (alasan di `note`). `reviewed` hanya diubah pemilik.

Batas panjang bagian Story `en`: jalankan `python scripts/check_output.py budget <kat>/<id>`. Skala bertingkat: 35% untuk 8.000 kata dialog pertama + 15% untuk sisanya, `normal_max` maksimal 10.000 kata, `tolerance_max` maksimal 12.000 kata (hanya dengan density-note), `target` sekitar 91% `normal_max`, `min` 80% `normal_max`. Kata kerja pelaporan di bawah 15 per 1.000 kata.

Aturan toleransi: batas normal berlaku. Sampai `tolerance_max` hanya jika chapter berisi banyak adegan inti yang tidak bisa dipadatkan tanpa kehilangan sebab-akibat, dan hanya dengan `density-note.md` yang menyebut tiap adegan inti. Di atas `tolerance_max` tidak pernah.

## 6. Template tugas (isi prompt saat dispatch)

**dialog-to-story**
> Kerjakan chapter `<kat>/<id>` (judul: `<title>`). Dialog di `archive/<kat>/<id>/` (`<N>` stage, `<W>` kata ucapan; nama file stage persis ada di `archive/<kat>/<id>/stages.md`, jangan menebak). Ikuti skill dialog-to-story dan arknights-story-shared. Hasil: `archive/<kat>/<id>/story-raw.md` dan `bible.md`. Resume dari `work/<kat>/<id>/d2s-progress.md` bila ada. Semua path relatif terhadap root repo. Laporkan path, jumlah stage, jumlah hal tidak jelas, kata ganti tanpa bukti, dan kesulitan.

**story-summarizer**
> Kerjakan chapter `<kat>/<id>` (judul: `<title>`, `<N>` stage). Masukan: `archive/<kat>/<id>/story-raw.md` dan `bible.md`. Kata dialog sumber: `<W>`. normal_max `<M>` (batas normal bagian Story), target `<T>`, min `<L>`, perkiraan `<P>` paragraf. Past tense. Kata kerja pelaporan di bawah 15 per 1.000 kata. Ikuti skill story-summarizer dan arknights-story-shared. Hasil: `en/<kat>/<id>/story.md` dan `fast-summary.md`. (Polesan gaya dan pengulangan nama dikerjakan revisitor sesudahnya; fokus pada isi yang benar dan padat.)

**story-revisitor**
> Poles chapter `<kat>/<id>` (judul: `<title>`). Berkas: `en/<kat>/<id>/story.md` dan `fast-summary.md`. Kata dialog sumber `<W>`: normal_max `<M>`, tolerance_max `<TM>` (hanya dengan density-note), min `<L>`. Hasil `check_output.py en` saat ini: `<tempel keluaran>`. Ikuti skill story-revisitor dan arknights-story-shared. Prioritas: `<daftar temuan>`. Laporkan paragraf yang diubah per jenis polesan, perkiraan paragraf Story, dan apakah density-note dibuat.

**story-translator**
> Kerjakan chapter `<kat>/<id>` (judul: `<title>`). Masukan: `en/<kat>/<id>/story.md` dan `fast-summary.md`, glosarium dan kata ganti di `archive/<kat>/<id>/bible.md`. Ikuti skill story-translator dan arknights-story-shared. Hasil: `id/<kat>/<id>/story.md` dan `fast-summary.md`. Laporkan path, kecocokan jumlah babak/butir, label baru, kemungkinan kesalahan di en, kesulitan.

**Revisi lanjutan ke revisitor**
> Putaran `<n>` untuk `<kat>/<id>`. Hasil ukur: Story `<X>` kata (`<p>%`), kata kerja pelaporan `<r>`/1000. Temuan: `<daftar>`. Perbaiki terarah. Jangan menghapus adegan inti.

## 7. Pemulihan jika sesi hilang

1. Baca `sources.yaml` untuk status tiap chapter.
2. Periksa disk: `archive/<kat>/<id>/` (dialog, `story-raw.md`, `bible.md`), `en/` dan `id/`, dan progres di `work/<kat>/<id>/` (`d2s-progress.md`, `sum-progress.md`, `rev-progress.md`, `trans-progress.md`, `density-note.md`).
3. Status `raw-writing`, `summarizing`, `polishing`, atau `translating` tanpa keluaran lengkap berarti agent terputus. Kirim ulang tugas yang sama. Tiap agent melanjutkan dari progres yang tersimpan.
4. Jika `archive/` hilang (mesin baru), jalankan ulang `fetch_dialog.py`. Cerita mentah dan bible harus dibuat ulang oleh `dialog-to-story`. `en/` dan `id/` di git tetap aman.
5. Folder `work/_v*` adalah hasil percobaan lama (pembanding), bukan bagian alur.

## 8. Peran agent secara ringkas

- **dialog-to-story**: lengkap dan setia, bukan ringkas. Bekerja stage demi stage dan menulis ke disk setelah tiap stage. Menyusun bible (kata ganti dengan bukti, glosarium, hal tidak jelas). Tidak boleh menulis `en/`, `id/`, atau dialog.
- **story-summarizer**: memadatkan per adegan (bukan memendekkan kalimat), menulis Story en dan Fast Summary en dengan gaya cerita, fakta benar. Tidak boleh menulis `id/` atau arsip.
- **story-revisitor**: editor. Memvariasikan pengulangan nama (tanpa kata ganti tanpa bukti dan tanpa peran karangan), memadatkan bagian yang bisa dipadatkan, merapikan kalimat janggal, menghapus detail tanpa dasar, memperbarui Fast Summary. Tidak menambah fakta. Tidak boleh menulis `id/` atau arsip.
- **story-translator**: terjemahan faktual identik dan natural. Tidak boleh mengubah fakta atau memperbaiki `en` (hanya melaporkan).
- **koordinator**: tidak menulis cerita. Mengambil data, mengirim tugas, memeriksa dengan skrip, mereview hasil revisitor, memperbaiki salah ketik dan kebocoran bahasa, memperbarui status, mencatat waktu.

## 9. Chapter besar (mode bagian)

Chapter di atas 20.000 kata dialog dipecah menjadi bagian (sekitar 15.000-19.000 kata dialog tiap bagian) berdasarkan rentang stage.

1. Koordinator: `python scripts/check_output.py budget <kat>/<id>` (apakah perlu dipecah), lalu `python scripts/plan_parts.py <kat>/<id> --write` -> `archive/<kat>/<id>/parts.json`.
2. `dialog-to-story`: satu tugas per bagian, berurutan (bagian 1, 2, ..., M). Hasil `story-raw.part-NN.md`. Bible dikompilasi pada bagian terakhir dari `stage-notes.md` kumulatif.
3. Setelah semua bagian selesai dan `check_output.py raw` lolos: `story-summarizer` mengerjakan bagian satu per satu (`work/<kat>/<id>/part-NN-story.md`, `part-NN-notes.md`), dan tugas bagian terakhir merakit `en/.../story.md` dan `fast-summary.md`.
4. `story-revisitor` dan `story-translator`: satu tugas per chapter pada file gabungan, bekerja per babak dengan progres tersimpan.
5. Anggaran bagian untuk summarizer: bagi `normal_max`/`target`/`min` chapter sebanding dengan kata dialog bagian itu (`part_max = normal_max x kata_bagian / kata_chapter`).
6. Status di `sources.yaml` tetap level chapter. Progres bagian di `parts.json` (`d2s`, `summary`: `pending`/`done`), diperbarui koordinator.

## 10. Izin tanpa prompt (agar sub-agent tidak berhenti menunggu persetujuan)

Kiro memeriksa setiap pemanggilan alat sub-agent terhadap dua kebijakan: aturan agent itu sendiri **dan** kebijakan sesi induk (permissions.yaml user/workspace). Jika kebijakan sesi induk tidak punya aturan untuk suatu pemanggilan, Kiro bertanya ke pengguna walaupun aturan agent mengizinkannya. Akibatnya sub-agent berhenti menunggu klik "izinkan" jika pengguna tidak di depan layar (kasus nyata: summarizer chapter 5 memakan 1 jam 43 menit karena menunggu persetujuan).

Solusi: aturan `allow` yang sama ditaruh di permissions.yaml scope workspace. Salinan template ada di `docs/permissions.workspace.yaml`. Lokasi file aktif (per mesin): `~/.kiro/workspace-roots/<hash>/permissions.yaml`, dengan `<hash>` adalah folder workspace ini (cari folder yang `permissions.yaml`-nya berisi `workspaceTrusted: true`, atau yang namanya sama dengan folder sesi di `~/.kiro/sessions/`). Isi aturan:

- `subagent` allow untuk `dialog-to-story`, `story-summarizer`, `story-revisitor`, `story-translator`.
- `skill` allow untuk lima skill proyek.
- `fs_read` allow untuk `AGENTS.md`, `README.md`, `sources.yaml`, `docs/`, `archive/`, `work/`, `en/`, `id/`, `.kiro/`, `scripts/`.
- `fs_write` allow hanya untuk `en/`, `id/`, `work/`, `archive/**/story-raw.md`, `archive/**/story-raw.part-*.md`, `archive/**/bible.md`.
- `fs_write` **deny** untuk `archive/**/*.txt`, `archive/**/stages.md`, `archive/**/parts.json`, `sources.yaml`, `sources.md` (deny selalu menang).

Pada mesin atau workspace baru: salin `docs/permissions.workspace.yaml` ke lokasi di atas (ganti isi `rules`; pertahankan `workspaceTrusted: true`). Jika sub-agent tampak diam lama tanpa kemajuan di `work/`, kemungkinan ia menunggu persetujuan: periksa terminal sesi.
