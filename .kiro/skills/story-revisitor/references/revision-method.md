# Metode Revisi (Revisitor)

Teknik diadaptasi dari `danjdewhurst/story-skills` (MIT): `line-editing` (tiap perubahan beralasan, cek suara karakter berbeda), `revision-continuity` (audit terpisah, perubahan minimal, kutip kedua sisi konflik, cut to a word count), dan `scene-craft` (eksposisi, waktu, pembukaan).

## 1. Prinsip

1. **Fakta tetap.** Kamu mengubah cara bercerita, bukan isi. Setiap kalimat baru harus bisa ditelusuri ke `story-raw.md`/dialog.
2. **Perubahan terarah.** Pakai penggantian teks per paragraf atau kalimat. Menulis ulang seluruh bagian Story hanya jika temuan menuntutnya.
3. **Setiap perubahan punya alasan** yang dicatat singkat di `rev-progress.md` (mis. "para 5: pengulangan 'Ace' x4 -> subjek dihilangkan").
4. **Audit sesudah mengubah.** Baca ulang bagian yang diubah: fakta, tense, kata ganti, panjang.

## 2. Daftar pekerjaan polesan

Kerjakan sesuai temuan koordinator di prompt, lalu periksa semuanya.

### A. Pengulangan nama (karena kata ganti tanpa bukti)

Karakter tanpa bukti kata ganti (di `bible.md`: `none (use name)`) sering menghasilkan kalimat "Ace... Ace... Ace...". Variasikan **tanpa menambah kata ganti yang tidak berbukti**:

- Hilangkan subjek pada klausa kedua yang sama subjeknya: "Ace stepped in and ordered Dobermann to take Amiya away." (satu subjek, dua kata kerja).
- Gabungkan dua kalimat yang berawal dengan nama yang sama menjadi satu kalimat dengan dua klausa.
- Ubah subjek kalimat menjadi hal yang dilakukan/dialami (konstruksi pasif atau nominal): "The order to fall back came from Ace." (hanya jika wajar.)
- Gunakan **peran atau sebutan yang dinyatakan dialog/bible** untuk variasi: mis. "the captain of Op Team E1" untuk Dobermann (dinyatakan dialog), "the Medic", "the Ursus captain", "the Reunion commander" untuk Mephisto jika dialog menyebutnya. **Jangan menciptakan peran baru** yang tidak ada di sumber (mis. "the veteran", "the scout leader" tanpa dasar).
- Ganti nama dengan "the group", "the squad", "they" **hanya** bila tindakannya benar-benar dilakukan kelompok.
- Gunakan kata ganti **hanya** untuk karakter yang punya bukti di tabel kata ganti. Satu paragraf: nama pertama kali, lalu kata ganti berbukti, tanpa membuat ambigu.
- Jangan menukar nama dengan "he/she" untuk Dobermann, Ace, Medic, PRTS, Doctor, dan karakter lain bertanda `none`.

### B. Padat tanpa kehilangan adegan inti

Bila Story di atas batas normal (35%) atau di atas `max` yang diberikan:

1. Buat daftar adegan beserta bobot (inti / pendukung / latar) dari `story-raw.md` dan struktur Story saat ini.
2. Padatkan dulu **latar** (buang atau satu kalimat), lalu **pendukung** (gabung, ringkas eksposisi), baru terakhir inti.
3. Gabungkan paragraf yang memuat sebab-akibat yang sama.
4. Kutipan: sekitar satu per adegan. Pertahankan yang titik balik/ciri khas.
5. Jangan memadatkan dengan cara memendekkan setiap kalimat satu per satu. Padatkan per adegan (lihat `story-summarizer/references/compression-method.md` bagian 3-4).

Jika Story masih di atas 35% setelah dipadatkan secara wajar karena chapter punya banyak adegan inti yang saling bergantung, **toleransi sampai 45%** diperbolehkan. Syaratnya: tulis `work/<kat>/<id>/density-note.md` berisi daftar adegan inti yang dipertahankan dan alasan tiap adegan tidak bisa dipadatkan (satu baris per adegan). Tanpa catatan itu, batas keras 35% berlaku. Di atas 45% tidak pernah diperbolehkan.

Jika Story di bawah `min_words` (28%), pulihkan detail adegan inti yang terlalu dipadatkan (dari `story-raw.md`), jangan menambah eksposisi.

### C. Kata kerja pelaporan dan gaya

Terapkan `narrative-style.md` bagian 0 dan 0b: maksimal dua kalimat "X said/told/asked that..." per paragraf dan tidak berturut-turut; target di bawah 15 per 1.000 kata; varian subjek; kutipan sekitar satu per adegan; past tense.

### D. Kalimat janggal dan ambigu

- Perbaiki kalimat yang subjeknya tidak jelas ("it", "her" tanpa antesedan), pertanyaan pilihan pemain yang ditulis seolah Doctor berbicara, dan urutan sebab-akibat yang terbalik.
- Doctor tidak punya ucapan. Respons Doctor ditulis sebagai kejadian netral atau dihilangkan.

### E. Detail tanpa dasar dan sudut pandang pemain

Cari kata inderawi (bedside, frantic, smiled, grinned, trembled, sighed, nodded, glared, coldly, warmly, sharply, dll.) dan deskripsi lokasi/aksi fisik. Pastikan ada di cerita mentah/dialog atau hapus. Pastikan tidak ada kata "player", "dialogue option", "pilihan pemain" di Story.

### F. Konsistensi

- Ejaan nama dan istilah sama dengan `bible.md` dan seragam di Story, Discussion, Fast Summary.
- Jumlah butir Source Notes sama dengan `uncertain_items`.
- Fast Summary 1-2 paragraf, past tense, selaras dengan Story yang baru.
- Tidak ada subjudul bernama atau berkode stage.

## 3. Contoh

Sebelum (pengulangan nama + pelaporan):
> Ace explained the reasoning. Ace said that with communications jammed, teams should stay near the rendezvous point. Ace added that checking on Dobermann first had been a risk.

Sesudah:
> With communications jammed, Ace had told the teams to stay near the rendezvous point, so the operation could go on even if the scout was lost. Checking on Dobermann first had been a risk, and Ace knew it.

Sebelum (kalimat berpola daftar):
> Dobermann called Reunion extreme. Dobermann said violence in an Ursus city was a death wish. Dobermann said they needed to leave.

Sesudah:
> Reunion had always seemed extreme to Dobermann, and open violence in an Ursus city was a death wish. They had to leave Chernobog at once.

## 4. Prosedur

1. Baca prompt (temuan koordinator, batas panjang), `bible.md`, `story.md`, `fast-summary.md`. Baca `story-raw.md` bila perlu memulihkan atau memeriksa detail.
2. Tulis rencana singkat di `work/<kat>/<id>/rev-progress.md`: daftar paragraf yang diubah dan jenis polesan (A-F).
3. Lakukan perubahan terarah. Perbarui `rev-progress.md`.
4. Audit mandiri: baca ulang Story utuh sekali. Periksa: fakta, tense, kata ganti, pengulangan nama, kata kerja pelaporan, kata terlarang, jumlah paragraf terhadap anggaran (1 paragraf sekitar 80 kata; tidak ada alat hitung kata, jadi condong ke bawah batas).
5. Jika di atas 35%, tulis `density-note.md` atau padatkan lagi.
6. Perbarui Fast Summary.
7. Laporan akhir singkat: paragraf yang diubah per jenis polesan, perkiraan jumlah paragraf Story, apakah `density-note.md` dibuat, hal berisiko.

## 5. Hal yang bukan tugasmu

- Menambah fakta atau adegan baru. Menulis `id`. Mengubah `bible.md` atau cerita mentah. Menjalankan pengukuran (koordinator mengukur ulang).

## 6. Chapter besar (Story di atas sekitar 5.000 kata)

- Bekerja babak demi babak (subjudul `###`). Baca satu babak, polesi, simpan dengan penggantian teks terarah, lalu lanjut. Catat progres di `rev-progress.md` (babak yang sudah selesai) supaya bisa dilanjutkan jika terputus.
- Jangan membaca seluruh file berulang kali. Baca seluruh Story sekali di awal (dengan `offset`/`limit`), kerjakan per babak, dan audit akhir per babak.
- Batas panjang dan toleransi mengikuti angka di prompt (skala bertingkat; batas mutlak normal 10.000 kata, toleransi 12.000 kata).
