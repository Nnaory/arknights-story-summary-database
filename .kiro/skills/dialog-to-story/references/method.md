# Metode Dialog to Story

Satu tugas = satu chapter. Bekerja stage demi stage, menulis hasil ke disk setelah tiap stage, sehingga context tetap kecil dan pekerjaan bisa dilanjutkan jika terputus.

Teknik diadaptasi dari `danjdewhurst/story-skills` (MIT): `chapter-writing` (tulis hanya dari konteks yang disetujui, cek tiap kalimat terhadap daftar fakta), `manuscript-bible` (ekstraksi cast, kejadian, status pengetahuan dengan bukti), dan `scene-craft` (eksposisi, flashback, waktu).

## Fase

### 0. Intake dan resume

1. Daftar file stage di `archive/<kategori>/<id>/`. Jalankan gerbang validasi (SKILL.md).
2. Jika `work/<kategori>/<id>/d2s-progress.md` sudah ada, baca dan **lanjutkan** dari stage berikutnya yang belum selesai. Jangan mengulang stage yang sudah ditandai.
3. Jika belum ada: buat
   - `archive/<kategori>/<id>/story-raw.md` dengan header dan penanda `<!-- NEXT_STAGE -->`,
   - `work/<kategori>/<id>/stage-notes.md` (kosong dengan judul),
   - `work/<kategori>/<id>/d2s-progress.md` berisi daftar stage dengan kotak centang.

### 1. Loop per stage (urut `01`, `02`, ...)

Untuk setiap file stage:

1. **Baca seluruh isi file** sampai baris terakhir (gunakan `offset`/`limit` jika perlu).
2. **Tinjau bukti kata ganti** dari stage ini dan yang sudah lewat (tabel kata ganti sementara di `stage-notes.md`).
3. **Tulis bagian cerita mentah** untuk stage itu ke `story-raw.md` dengan mengganti penanda `<!-- NEXT_STAGE -->` memakai bagian baru ditambah penanda lagi (penggantian teks terarah, bukan menulis ulang seluruh file).
4. **Periksa mandiri segera**, selagi stage itu masih di konteks: setiap kejadian, nama, angka, dan kutipan di bagian yang baru ditulis ada di stage itu; tidak ada detail inderawi atau aksi yang dikarang; kata ganti sesuai bukti; tidak ada ucapan Doctor yang dikarang; cabang pilihan ditangani sesuai aturan. Perbaiki langsung.
5. **Tambahkan catatan stage** ke `stage-notes.md`: karakter baru dan peran yang dinyatakan, istilah baru (ejaan persis), bukti kata ganti (kutip baris), hal tidak jelas, perubahan status (lokasi, afiliasi, siapa tahu apa), benang cerita yang dibuka/ditutup.
6. **Centang stage** di `d2s-progress.md`.

Jangan menahan beberapa stage di ingatan sebelum menulis. Tulis dan simpan per stage.

### 2. Kompilasi bible

Setelah semua stage selesai, susun `bible.md` dari `stage-notes.md` (bukan dari membaca ulang dialog atau cerita mentah). Format di `raw-story-format.md`. Konsolidasikan: satu baris per karakter, satu baris per istilah, satu tabel kata ganti final, daftar hal tidak jelas bernomor.

### 3. Penutupan

1. Hapus penanda `<!-- NEXT_STAGE -->` dari `story-raw.md`.
2. Pastikan jumlah komentar `<!-- stage: ... -->` sama dengan jumlah file stage dan urutannya sama.
3. Tandai selesai di `d2s-progress.md`.
4. Laporan akhir singkat: path file, jumlah stage, jumlah hal tidak jelas, kata ganti yang tidak berbukti, kesulitan.

## Aturan penting

- **Kata ganti**: hanya jika dialog menyatakannya (karakter lain berkata "she", "Miss", dst.). Jika bukti baru muncul di stage berikut, pakai mulai stage itu. Stage sebelumnya tetap memakai nama.
- **Pilihan pemain**: isi yang ada di semua cabang adalah fakta. Isi yang hanya ada di satu cabang ditulis netral atau ditandai `[?: branch-dependent]`. Doctor tidak diberi ucapan. Jika hanya ada satu opsi pilihan, perlakukan isi sesudahnya sebagai fakta dan catat sebagai tidak jelas di bible.
- **`???`**: tulis "an unseen voice" atau setara. Identitas baru ditetapkan jika dialog sesudahnya menyebut namanya atau karakter lain jelas menyapanya dengan nama itu, dan dicatat.
- **Tutorial gameplay**: satu kalimat saja kecuali memuat informasi dunia.
- Ejaan nama persis dari dialog.
