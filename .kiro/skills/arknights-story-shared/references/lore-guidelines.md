# Panduan Lore, Akurasi, dan Konsistensi

Tujuan: hasil tulisan bisa dipercaya sebagai rujukan cerita. Satu kesalahan lore yang terlihat meyakinkan lebih merusak daripada satu celah yang diakui.

## 1. Hierarki sumber

1. **Dialog resmi chapter yang sedang ditulis** (`archive/<kategori>/<id>/*.txt`). Satu-satunya dasar fakta.
2. Turunan dari dialog: `story-raw.md`, `bible.md` (di folder arsip yang sama), catatan di `work/`, dan Story `en` final. Ini bukan sumber baru. Jika berbeda dengan dialog, dialog yang benar. Agent hilir (summarizer, translator) boleh mempercayai turunan ini, tetapi harus membuka file stage asli (hanya baca) bila menemukan keraguan.
3. Story chapter lain di `en/` atau `id/`: hanya untuk menyamakan ejaan nama dan istilah. Bukan sumber fakta untuk chapter ini.
4. Pengetahuan umum model tentang Arknights: **bukan sumber fakta**. Jangan dipakai untuk mengisi celah, menjelaskan latar, atau menghubungkan chapter.

Karena dialog berasal dari data resmi, ejaan nama dan istilah di dalamnya adalah ejaan yang benar. Pakai persis seperti tertulis ("Dobermann", bukan "Doberman"). Tidak ada normalisasi nama.

## 2. Larangan mengarang

Tidak boleh ditambahkan jika tidak ada di dialog:
- Kejadian, aksi, ekspresi, atau urutan kejadian.
- Dialog atau kutipan.
- Motivasi, perasaan, atau isi pikiran karakter.
- Karakter, organisasi, tempat, atau benda.
- Sejarah dunia, penjelasan Originium/Catastrophe/Infected, dan latar lain.
- Sebab-akibat yang tidak dinyatakan.
- Angka, tanggal, jumlah, dan durasi.

"Masuk akal" atau "saya tahu dari game" bukan alasan. Jika dialog tidak menyatakannya, tulis sebagai tidak jelas atau tinggalkan.

## 3. Tiga tingkat kepastian

| Tingkat | Ciri | Perlakuan |
|---|---|---|
| Terkonfirmasi | Dinyatakan jelas oleh dialog | Ditulis sebagai fakta di Cerita |
| Tersirat kuat | Tidak diucapkan, tetapi hampir tidak ada kesimpulan lain dari dialog | Boleh di Cerita dengan kata yang tidak melebihi sumber, atau di Pembahasan sebagai interpretasi berlabel |
| Tidak jelas | Ambigu, tidak diterangkan, atau bergantung pada konteks visual yang tidak ada di teks | Jangan ditulis sebagai fakta. Masuk Catatan Sumber |

Interpretasi atau analisis hanya boleh di Pembahasan dan diberi label ("Interpretasi:" / "Interpretation:").

## 4. Nama, istilah, dan ejaan

- Satu entitas, satu ejaan, di seluruh dokumen dan identik antara versi `en` dan `id`.
- Nama karakter, organisasi, tempat, dan istilah game tidak diterjemahkan. Kata umum mengikuti bahasa dokumen.
- Pembicara diberi label generik di data ("Guard", "Reunion Member", "Female"). Pakai label itu sebagai deskripsi ("seorang penjaga", "seorang anggota Reunion"). Jangan menyamakan dua label dengan satu orang kecuali dialog menyatakannya.
- Kata ganti: jika dialog tidak menyebut jenis kelamin atau kata ganti karakter, pakai nama atau perannya ("Doctor", "Ace", "Dobermann", "sang medis"), bukan "he/she" atau "dia". Kata ganti hanya dipakai jika dialog menyatakannya (misalnya karakter lain menyebut "she" atau "Miss"). Variasikan dengan peran, penghilangan subjek, atau struktur kalimat agar tidak kaku. Doctor ditulis netral.
- `???` adalah pembicara yang identitasnya disembunyikan oleh game. Anggap `???` adalah karakter tertentu **hanya** jika baris dialog sesudahnya (di stage yang sama atau berikutnya) menyebut nama itu atau karakter lain jelas menyapanya dengan nama itu. Jika begitu, tulis sebagai karakter itu sejak titik penyebutan dan catat di Catatan Sumber. Jika tidak, tulis "sosok tak dikenal"/"an unseen voice" dan catat. Jangan menyimpulkan dari gaya bicara atau situasi. Tulis sebagai "sosok tak dikenal" atau setara, dan jangan menebak identitasnya. Jika identitas terungkap pada baris dialog berikutnya, tulis sejak titik pengungkapan.
- `(unattributed)` adalah ucapan tanpa label pembicara (bisa narasi atau suara tanpa nama). Jangan menetapkan pembicara. Tulis sebagai suara/ucapan tanpa nama bila perlu, dan catat bila penting bagi cerita.
- Nama pemain ditulis "Doctor". Doctor tidak punya dialog sendiri. Jangan membuat Doctor berbicara atau mengambil keputusan yang tidak dinyatakan lawan bicara.
- Saat istilah khusus pertama kali muncul di Cerita, beri penjelasan satu klausa hanya jika dialog menjelaskannya. Penjelasan lebih panjang masuk Pembahasan, tetap dari dialog.
- Jika dua nama tampak merujuk entitas yang sama tetapi dialog tidak menyatakannya, jangan disatukan.

## 5. Pilihan dialog pemain dan cabang

Data memuat baris `>> Player choice: 1) ... | 2) ...` dan blok `>> If choice N:`.

- Doctor diam. Pilihan hanyalah respons yang dipilih pemain, dan hanya satu yang terjadi. Jangan menulis isi pilihan sebagai ucapan Doctor.
- Isi yang ada di **semua** cabang (`>> If choice 1, 2, 3:`) adalah fakta.
- Isi yang hanya ada di satu cabang bergantung pada pilihan pemain. Tulis netral ("Amiya menanggapi dengan..."), pakai bagian yang sama makna di semua cabang, dan catat perbedaannya di Catatan Sumber bila berpengaruh pada cerita.
- Jangan memilih satu cabang sebagai kanon.

## 6. Pertempuran dan tutorial

- `[Battle begins]`: ada pertempuran di titik itu. Dialog sebelum dan sesudahnya menentukan isi kejadian. Jangan mengarang jalannya.
- Stage "Before Operation" dan "After Operation" berpasangan. Stage sesudah operasi menyatakan hasilnya.
- Baris tutorial gameplay diringkas atau dibuang, kecuali memuat informasi dunia atau karakter yang jelas.

## 7. Kronologi

- Pertahankan urutan stage (awalan `NN-`) dan urutan baris di dalam stage. Flashback, mimpi, atau ingatan ditulis sebagai demikian hanya jika dialog menandainya.
- Jangan memberi tanggal, hari, atau lama waktu yang tidak disebut. Gunakan penanda waktu yang diucapkan dialog.
- Keadaan karakter (hidup/mati, luka, lokasi, afiliasi, pengetahuan) harus konsisten sepanjang dokumen:
  - Karakter tidak muncul setelah gugur atau pergi tanpa penjelasan.
  - Karakter tidak bertindak atas informasi yang belum diketahuinya pada titik itu.
  - Perubahan afiliasi atau status ditulis pada titik terjadinya.
- Karakter yang hanya disebut (tidak hadir) dicatat sebagai disebut, bukan hadir.

## 8. Konsistensi karakter

- Tindakan karakter di Cerita sesuai dengan yang dinyatakan dialog. Jangan membuat karakter bertentangan dengan sifat yang tampak demi alur yang lebih halus.
- Hubungan antar karakter (atasan-bawahan, kawan-lawan, saudara) ditulis hanya jika dinyatakan atau jelas dari kejadian.
- Karakter yang hanya disebut sekilas tetap ditulis sekilas. Jangan diberi latar atau peran.

## 9. Data tidak lengkap

| Masalah | Tindakan |
|---|---|
| Baris terpotong atau diakhiri `...` tanpa kelanjutan | Pertahankan sebagaimana adanya. Jangan menyelesaikan kalimat |
| Konteks hanya terlihat di layar (siapa di mana, apa yang dilakukan) | Jangan menebak. Tulis dari yang diucapkan |
| Stage terlewat dalam urutan (mis. 0-3, 0-5 tidak ada) | Itu normal: tidak semua stage punya cerita. Jangan mengisi celah |
| Pembicara berubah label antar stage untuk orang yang sama | Gabungkan hanya jika dialog menyatakan |
| Berkas arsip rusak atau tidak lolos validasi | Hentikan dan laporkan |

## 10. Daftar periksa audit lore

- [ ] Setiap kejadian punya dasar di dialog (stage dan baris).
- [ ] Setiap kutipan ada di dialog dan singkat.
- [ ] Tidak ada motivasi atau isi pikiran yang tidak dinyatakan.
- [ ] Ejaan nama dan istilah sama dengan sumber dan seragam di semua dokumen.
- [ ] Kronologi sama dengan urutan stage. Status karakter konsisten.
- [ ] Tidak ada ucapan Doctor yang dikarang. Cabang pilihan tidak dipilih sebagai kanon.
- [ ] `???` dan `(unattributed)` tidak ditetapkan identitasnya tanpa dasar.
- [ ] Semua yang tidak jelas ada di Catatan Sumber.
- [ ] Interpretasi di Pembahasan diberi label.
