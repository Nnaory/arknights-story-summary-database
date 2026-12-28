# Metode Pemadatan

Memadatkan 5.000-8.000 kata cerita mentah menjadi 1.600-2.500 kata cerita yang mengalir bukan sekadar memendekkan kalimat. Yang dilakukan adalah **menyusun ulang per adegan**: memutuskan apa yang dibutuhkan pembaca, lalu menceritakannya dengan hemat.

Teknik diadaptasi dari `danjdewhurst/story-skills` (MIT): `revision-continuity` ("cut to a word count", "cut a subplot", reverse outline, audit dengan kutipan kedua sisi konflik), `line-editing` (tiap perubahan beralasan), dan `scene-craft` (eksposisi, waktu, pembukaan).

## 1. Anggaran

Dari prompt: `normal_max` (batas normal, 35% dari kata dialog, bagian Story saja; toleransi sampai 45% hanya dengan density-note, diurus revisitor), `target_words` (sekitar 32% dari kata dialog) dan batas bawah (28%). Tujuannya berada antara 30% dan 35%. Terlalu pendek (di bawah 28%) membuat teks menjadi sinopsis dan menghilangkan detail adegan inti, jadi pakai seluruh anggaran untuk adegan inti. Kamu tidak punya alat menghitung kata, jadi pakai ukuran kasar:

- 1 kalimat ≈ 18-22 kata. 1 paragraf (4-5 kalimat) ≈ 90 kata.
- `target_words` / 90 = jumlah paragraf bagian Story. Contoh: target 2.200 kata ≈ 24 paragraf.
- Pantau jumlah paragraf per babak terhadap anggaran. Koordinator akan mengukur hasil sebenarnya dan bisa mengembalikan Story untuk dipadatkan jika melebihi batas, jadi condong ke bawah target.

## 2. Reverse outline

1. Baca `bible.md` dulu (kata ganti, cast, glosarium, hal tidak jelas), lalu baca `story-raw.md` sampai akhir (gunakan `offset`/`limit` bila perlu).
2. Tulis `work/<kat>/<id>/sum-outline.md`: daftar **adegan** (kelompok kejadian yang berkesinambungan, bukan stage). Tiap adegan: stage yang dicakup, satu kalimat "apa yang berubah", bobot (**inti / pendukung / latar**), anggaran paragraf.
3. Bobot menentukan anggaran: inti 2-4 paragraf, pendukung 1-2 paragraf, latar 0-1 kalimat (atau digabung ke adegan tetangga).
4. Kelompokkan adegan menjadi 6-12 babak (subjudul `###`). Jumlah babak boleh lebih sedikit dari jumlah stage.

## 3. Seleksi

**Wajib dipertahankan** (inti): kejadian plot, keputusan, pengungkapan, perubahan hubungan/afiliasi/status, informasi dunia yang eksplisit, konsekuensi, titik balik karakter, janji, ancaman, pertempuran penting dan hasilnya.

**Digabung atau dipersingkat**: tukar-ucapan panjang yang hasilnya satu keputusan menjadi satu kalimat hasil; eksposisi berulang menjadi satu klausa di titik yang relevan, sisanya ke Discussion; deskripsi berurutan menjadi satu kalimat.

**Dibuang**: basa-basi, candaan yang tidak mengubah situasi, tutorial gameplay, pengulangan, kutipan yang hanya memberi warna.

Cek tiap adegan: "Jika adegan ini dihapus, apakah pembaca kehilangan sebab atau akibat?" Jika tidak, buang atau gabung.

## 4. Menulis ulang

Tulis per adegan, bukan per paragraf mentah. Terapkan `narrative-style.md` bagian 0: narasi menyatakan fakta, kata kerja pelaporan jarang (maksimal dua kalimat "X said that" per paragraf), kutipan langsung sekitar satu per adegan, awal kalimat bervariasi.

Hal yang sering salah saat memadatkan:
- Memendekkan setiap kalimat mentah satu per satu sehingga hasilnya tetap berurutan "A lalu B lalu C". Susun ulang berdasarkan situasi.
- Menghapus sebab sehingga akibat terasa melompat. Sebab pendek lebih baik daripada tanpa sebab.
- Menghapus tanda keraguan lalu menyatakannya sebagai fakta. Hal yang tidak jelas tetap tidak ditulis sebagai fakta.
- Mengubah kata ganti atau menyebut karakter dengan kata ganti tanpa bukti. Ikuti tabel di `bible.md`.
- Memakai nama atau kode stage sebagai subjudul.

## 5. Discussion

Susun dari `bible.md` dan outline: Key Events (satu baris per butir, berurutan), Characters, Terms and Lore, Motivations, Conflicts and Consequences, Source Notes (dari daftar Unclear di bible yang masih relevan, diberi nomor, `uncertain_items` sama dengan jumlahnya). Discussion tidak dihitung dalam batas panjang tetapi tetap ringkas.

## 6. Audit mandiri

1. **Fakta**: tiap kejadian, nama, dan kutipan di Story ada di cerita mentah. Kutipan verbatim (periksa asli di file stage bila ragu).
2. **Kronologi dan status**: urutan sama dengan cerita mentah. Tidak ada karakter yang bertindak setelah pergi atau tahu sebelum diberi tahu.
3. **Kelengkapan inti**: semua adegan berbobot inti di outline ada.
4. **Kata ganti**: telusuri tiap he/she/his/her/him terhadap tabel di `bible.md`.
5. **Gaya**: daftar periksa `narrative-style.md` bagian 9. Tidak ada rantai kata kerja pelaporan. Tidak ada subjudul bernama stage.
6. **Panjang**: perkiraan jumlah paragraf bagian Story terhadap anggaran (di antara batas bawah dan `max_words`).
7. **Kata kerja pelaporan** (`narrative-style.md` bagian 0b): telusuri tiap paragraf. Paragraf dengan lebih dari dua kalimat berpola "X said that..." ditulis ulang dengan pernyataan langsung, sebab-akibat, atau hasil. Target di bawah 15 per 1.000 kata.
8. **Detail tanpa dasar**: cari kata inderawi (bedside, frantic, smiled, grinned, trembled, sighed, nodded, glared, coldly, warmly, sharply) dan setiap deskripsi lokasi/aksi fisik. Pastikan ada di cerita mentah/dialog atau hapus.
9. **Sudut pandang pemain**: pastikan kata "player", "dialogue option", "pilihan pemain" tidak ada di bagian Story.
10. **Penanda**: tidak ada `[?: ...]` atau komentar stage tersisa di file final.

Catat temuan dan perbaikan di `work/<kat>/<id>/sum-progress.md`.

## 7. Fast Summary

Setelah Story lolos audit. Turunkan dari Story: situasi awal, konflik utama, perkembangan penting, hasil. 1-2 paragraf, 100-250 kata, tanpa dialog, tanpa kutipan, ejaan sama dengan Story.

## 8. Revisi atas permintaan koordinator

Prompt revisi menyebut angka hasil ukur (mis. "Story 2.650 kata, batas 2.400") atau temuan lain. Kerjakan perubahan terarah pada `story.md` yang ada (penggantian teks terarah, bukan menulis ulang seluruhnya), dengan cara: gabungkan adegan pendukung, buang adegan latar, ringkas eksposisi. Jangan menghapus adegan inti. Lalu perbarui Fast Summary bila perlu.

## 9. Laporan akhir

Singkat: path file, perkiraan paragraf bagian Story dan babak, jumlah butir Source Notes, bagian yang berisiko (adegan inti yang dipadatkan keras), kesulitan terhadap skill.

## 10. Mode bagian (chapter besar)

Untuk chapter yang dipecah menjadi bagian oleh koordinator (`parts.json`).

1. **Anggaran.** Prompt memberi anggaran bagian (`part_target`, `part_max`, `part_min`): bagian dari anggaran chapter yang sebanding dengan kata dialog bagian itu. Tulis bagian dalam rentang itu.
2. **Masukan.** Baca `bible.md` dan `story-raw.part-NN.md`. Bagian N>1: baca juga **dua paragraf terakhir** `work/<kat>/<id>/part-(N-1)-story.md` untuk ritme, suara, dan penanda sambungan, dan `part-(N-1)-notes.md` untuk menjaga nomor butir Source Notes konsisten.
3. **Hasil bagian.** `work/<kat>/<id>/part-NN-story.md`: hanya subjudul `###` dan paragraf (aturan gaya sama, narrative-style.md). Subjudul netral, tanpa kode stage. `work/<kat>/<id>/part-NN-notes.md`: daftar bernomor Key Events untuk bagian itu dan daftar butir Source Notes bagian itu (rujuk nomor butir `bible.md`).
4. **Seleksi per bagian.** Lakukan reverse outline per bagian (bagian 2 dan 3 di atas). Adegan inti per bagian tidak boleh dihilangkan hanya karena anggaran bagian itu; jika terlalu ketat, padatkan adegan pendukung bagian lain di tugas berikutnya hanya bila masih ada anggaran.
5. **Bagian terakhir: perakitan.**
   - Baca semua `part-*-story.md` dan `part-*-notes.md`.
   - Tulis `en/<kat>/<id>/story.md`: front matter, `# Judul`, `## Story` (gabungan semua bagian berurutan), `## Discussion` (Key Events seluruh chapter 10-25 butir pilihan, Characters, Terms and Lore, Motivations/Conflicts/Consequences dari `bible.md`, Source Notes gabungan yang dinomori ulang berurutan). Isi `uncertain_items` sama dengan jumlah butir.
   - Perbaiki sambungan antar bagian (kalimat pembuka bagian berikutnya tidak mengulang penutup bagian sebelumnya). Jangan mengubah isi.
   - Tulis `fast-summary.md` untuk seluruh chapter: 1-2 paragraf, hanya fakta di Story.
   - Jumlah kata Story gabungan harus di bawah `normal_max` chapter. Jika di atas, padatkan bagian yang paling tidak inti sebelum menyimpan.
6. **Catatan kerja.** `work/<kat>/<id>/sum-progress.md` mencatat bagian yang selesai (resume).
