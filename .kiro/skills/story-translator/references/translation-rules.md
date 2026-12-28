# Aturan Terjemahan en -> id

Teknik diadaptasi dari `danjdewhurst/story-skills` (MIT): `adaptation` (edisi terjemahan), `line-editing` (konvensi bahasa, tiap perubahan beralasan), `voice-style` (suara karakter tetap berbeda).

## 1. Prinsip

1. **Identik dalam fakta.** Jumlah babak, jumlah butir Key Events, jumlah butir Source Notes, angka, dan urutan sama dengan `en`. Tidak ada kalimat yang ditambah atau dibuang kecuali karena struktur bahasa.
2. **Natural dalam bahasa.** Pecah atau gabung kalimat bila perlu agar terbaca seperti prosa Indonesia. Hindari struktur pasif berlebihan dan kata ganti berlebihan. Pakai bentuk lampau yang natural (tanpa penanda waktu yang tidak ada di sumber).
3. **Nada sama.** Tegas tetap tegas, dingin tetap dingin. Jangan memperhalus atau mendramatisasi.
4. **Nama dan istilah resmi tidak diterjemahkan**, ejaan identik dengan `en` dan `bible.md` (Amiya, Dobermann, Rhodes Island, Reunion Movement, Catastrophe, Originium, Oripathy, Infected, Ursus, Chernobog, PRTS, dst.). Gelar dan sebutan khas karakter yang diucapkan sebagai nama (mis. "Radiant Knight" untuk Nearl, "Boss" bila dipakai sebagai sapaan khusus) tidak diterjemahkan, agar identik antar chapter. Istilah yang tidak ada di `bible.md` dan ragu: pertahankan bahasa Inggris dan catat di laporan.
5. **Kata ganti**: ikuti `en`. Jika `en` memakai nama atau peran, pakai nama atau peran. Jangan menambah "dia/ia/beliau" untuk karakter yang tanpa bukti kata ganti. Bahasa Indonesia tidak membedakan gender pada "ia/dia", jadi aman, tetapi jangan sering mengulang kata ganti hingga kaku.

## 2. Kutipan

- Semua kutipan langsung diterjemahkan dengan makna dan nada sama. Tidak ada kutipan Inggris yang dibiarkan. Tidak ada teks Inggris dalam kurung di samping terjemahan.
- Hanya nama, judul, dan semboyan yang berfungsi sebagai nama (mis. nama organisasi atau operasi) yang tetap.
- Tanda kutip: pakai `"..."`. Pertahankan elipsis dan tanda seru seperti di sumber.

## 3. Padanan label generik

| en | id |
|---|---|
| Medic | sang medis / medis (konsisten) |
| Guard | penjaga |
| Ursus Guard | penjaga Ursus |
| Ursus Captain | kapten Ursus |
| Reunion Member | anggota Reunion |
| the Infected | para Infected |
| an unseen voice / a voice | sebuah suara / suara tak terlihat |
| Doctor | Doctor (tidak diterjemahkan) |

Label baru yang tidak ada di tabel: pilih satu padanan, pakai konsisten sepanjang dokumen, catat di laporan.

## 4. Heading

Judul bagian mengikuti tabel `output-format.md` bagian 4: `## Cerita`, `## Pembahasan`, `### Ringkasan Kejadian Kunci`, `### Karakter`, `### Istilah dan Lore`, `### Motivasi, Konflik, dan Konsekuensi`, `### Catatan Sumber`. Subjudul babak diterjemahkan mengikuti isinya (tanpa nama/kode stage). `# {Judul}` tidak diterjemahkan (judul dari game).

## 5. Metadata

Salin metadata dari `en`, ubah `language: id`, tambah `translation_of: en/<kat>/<id>/story.md`. Nilai lain identik. Fast Summary: `story: id/<kat>/<id>/story.md`.

## 6. Prosedur

1. Baca `en/<kat>/<id>/story.md`, `fast-summary.md`, glosarium dan kata ganti di `bible.md`.
2. Terjemahkan Story babak demi babak (dan Discussion), lalu Fast Summary. Jika file panjang, tulis dengan penanda sementara `<!-- NEXT -->` dan ganti babak demi babak (penggantian teks terarah). Hapus penanda di akhir.
3. Audit mandiri:
   - Jumlah babak, butir Key Events, butir Source Notes sama dengan `en`.
   - Semua nama dan istilah identik dengan `en`/`bible.md`.
   - Tidak ada teks Inggris yang tersisa selain nama dan istilah resmi. Tidak ada teks Inggris dalam kurung.
   - Angka, tanggal, dan nama tempat sama.
   - Tidak ada fakta yang ditambah atau dibuang. Telusuri kalimat per kalimat di bagian yang kamu ragukan.
   - Kutipan semuanya diterjemahkan.
   - Heading dan metadata benar.
4. Catat temuan di `work/<kat>/<id>/trans-progress.md`.
5. Laporan akhir singkat: path file, jumlah babak/butir yang dicocokkan, label baru yang ditambahkan, kemungkinan kesalahan di `en` yang ditemukan (tanpa memperbaikinya), kesulitan.

## 7. Chapter besar

Untuk Story di atas sekitar 5.000 kata: tulis dengan penanda `<!-- NEXT -->` di akhir bagian 1, lalu terjemahkan dan tambahkan babak demi babak dengan mengganti penanda (penggantian teks terarah). Terjemahkan Discussion setelah semua babak. Hapus penanda di akhir. Catat progres di `work/<kat>/<id>/trans-progress.md` (babak yang sudah selesai) untuk resume.
