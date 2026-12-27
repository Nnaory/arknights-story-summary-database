# Panduan Lore, Akurasi, dan Konsistensi

Tujuan: hasil tulisan bisa dipercaya sebagai rujukan cerita. Satu kesalahan lore yang terlihat meyakinkan lebih merusak daripada satu celah yang diakui.

## 1. Hierarki sumber

1. **Transkrip `.vtt` chapter yang sedang ditulis.** Sumber utama dan satu-satunya dasar fakta.
2. Dokumen Story lain di `en/stories/` atau `id/stories/`: hanya untuk menyamakan ejaan nama dan istilah. Bukan untuk mengambil fakta yang tidak ada di transkrip saat ini.
3. Pengetahuan umum model tentang Arknights: **bukan sumber fakta**. Lihat bagian 4.

Jika transkrip dan Story lain berbeda, ikuti transkrip saat ini dan catat perbedaannya di Catatan sumber.

## 2. Larangan mengarang

Tidak boleh ditambahkan jika tidak ada di transkrip:
- Kejadian, aksi, atau urutan kejadian.
- Dialog atau kutipan.
- Motivasi, perasaan, atau isi pikiran karakter.
- Karakter, organisasi, tempat, atau benda.
- Sejarah dunia, penjelasan Originium/Catastrophe/Infected, dan latar lain.
- Sebab-akibat yang tidak dinyatakan sumber.
- Angka, tanggal, jumlah, dan durasi.

"Masuk akal" bukan alasan. Jika sumber tidak menyatakannya, tulis sebagai tidak jelas atau tinggalkan.

## 3. Tiga tingkat kepastian

Setiap informasi masuk salah satu tingkat. Perlakuan menulisnya berbeda.

| Tingkat | Ciri | Perlakuan |
|---|---|---|
| Terkonfirmasi | Dinyatakan jelas oleh transkrip | Ditulis sebagai fakta di Cerita |
| Tersirat kuat | Tidak diucapkan, tetapi kesimpulannya hampir tidak bisa lain dari kejadian di sumber | Boleh di Cerita dengan kata yang tidak melebihi sumber, atau di Pembahasan sebagai interpretasi yang dilabeli |
| Tidak jelas | Ambigu, kemungkinan salah dengar, kontradiktif, atau tidak diterangkan | Jangan ditulis sebagai fakta. Masuk Catatan sumber di Pembahasan |

Interpretasi atau analisis hanya boleh muncul di Pembahasan dan harus diberi label ("Interpretasi:" atau "Tidak dinyatakan sumber, tetapi...").

## 4. Pengetahuan di luar transkrip

Satu-satunya penggunaan yang diizinkan: **menormalkan ejaan nama atau istilah** yang jelas salah dengar oleh auto-caption.

Syarat:
- Konteks transkrip mendukung (misal nama muncul dengan peran yang cocok, atau ejaan lain di transkrip yang sama).
- Hanya mengubah ejaan, tidak menambah informasi.
- Setiap normalisasi yang tidak 100% pasti dicatat di Catatan sumber ("tertulis X di transkrip, ditulis Y").

Jika tidak yakin, pakai ejaan transkrip apa adanya dan tandai. Jangan menebak.

## 5. Nama, istilah, dan ejaan

- Satu entitas, satu ejaan, di seluruh dokumen (Cerita, Pembahasan, Fast Summary, metadata) dan identik antara versi `en` dan `id`.
- Pakai ejaan resmi bila sudah dipastikan lewat bagian 4. Jika belum pasti, pakai ejaan transkrip yang paling sering muncul dan konsisten.
- Nama karakter, organisasi, tempat, dan istilah game tidak diterjemahkan. Kata umum mengikuti bahasa dokumen.
- Saat istilah khusus pertama kali muncul di Cerita, beri penjelasan satu klausa hanya jika sumber menjelaskannya. Penjelasan lebih panjang masuk Pembahasan, tetap dari sumber.
- Gelar dan panggilan (Doctor, Chief, dsb.) ikut sumber. Jangan mengganti dengan nama bila sumber memakai gelar, dan sebaliknya.
- Jika dua nama tampak merujuk entitas yang sama tetapi sumber tidak menyatakannya, jangan menyatukan. Tandai sebagai tidak jelas.

## 6. Pembicara dan pandangan narator video

Transkrip berisi dua lapisan suara:
1. **Isi cerita**: kejadian dan dialog dalam game.
2. **Komentar pembuat video**: opini, pengantar, penutup, ajakan subscribe, teori, perbandingan dengan chapter lain.

Hanya lapisan 1 menjadi isi Cerita. Lapisan 2:
- Dibuang jika berupa basa-basi, promosi, atau ajakan.
- Dapat masuk Pembahasan hanya jika berupa penjelasan faktual yang membantu memahami cerita. Beri label ("Menurut narator video: ...") dan perlakukan sebagai tingkat tersirat/tidak jelas jika tidak berasal dari kejadian game.
- Teori atau spekulasi pembuat video tidak pernah menjadi fakta.

Jika tidak jelas apakah suatu kalimat berasal dari game atau komentar video, tandai di Catatan sumber.

## 7. Kronologi

- Pertahankan urutan sumber. Tandai flashback, mimpi, atau ingatan sebagai demikian bila sumber menandainya.
- Jangan memberi tanggal, hari, atau lama waktu yang tidak disebut sumber. Gunakan penanda relatif yang diucapkan sumber ("keesokan harinya" hanya jika sumber menyatakannya).
- Keadaan karakter (hidup/mati, luka, lokasi, afiliasi, pengetahuan) harus konsisten sepanjang dokumen:
  - Karakter tidak muncul setelah gugur atau pergi tanpa penjelasan sumber.
  - Karakter tidak bertindak atas informasi yang belum diketahuinya pada titik itu.
  - Perubahan afiliasi atau status ditulis pada titik terjadinya.
- Jika kronologi sumber sendiri membingungkan, pertahankan urutan sumber dan catat kebingungannya.

## 8. Konsistensi karakter

- Tindakan karakter di Cerita harus sesuai dengan yang dinyatakan sumber. Jangan membuat karakter melakukan atau mengatakan hal yang berlawanan dengan sifat yang ditampilkan sumber demi alur yang lebih halus.
- Hubungan antar karakter (atasan-bawahan, kawan-lawan, saudara) ditulis hanya jika dinyatakan atau jelas dari kejadian.
- Karakter yang hanya disebut sekilas tetap ditulis sekilas. Jangan diberi latar atau peran.

## 9. Menangani transkrip yang cacat

Auto-caption sering bermasalah. Perlakuan:

| Masalah | Tindakan |
|---|---|
| Nama terdengar berbeda-beda antar cue | Pilih ejaan paling konsisten, catat variannya |
| Kalimat terputus atau tidak masuk akal | Jangan rekonstruksi. Tandai tidak jelas |
| Bagian terlewat/loncat | Jangan menyambung dengan tebakan |
| Angka atau istilah meragukan | Tandai |
| Teks berulang (rolling caption) | Gabungkan, bukan dianggap kejadian berulang |
| Transkrip jelas tidak sesuai chapter | Hentikan, laporkan (gerbang validasi) |

Jika terlalu banyak bagian tidak jelas sehingga cerita tidak bisa ditulis setia, hentikan dan laporkan ke pengguna alih-alih menambal dengan karangan.

## 10. Daftar periksa audit lore

- [ ] Setiap kejadian punya dasar di transkrip.
- [ ] Setiap kutipan dialog ada di transkrip.
- [ ] Tidak ada motivasi atau isi pikiran yang tidak dinyatakan.
- [ ] Ejaan nama dan istilah seragam. Normalisasi tercatat.
- [ ] Kronologi sama dengan sumber. Status karakter konsisten.
- [ ] Komentar pembuat video tidak bocor ke Cerita sebagai fakta.
- [ ] Semua yang tidak jelas ada di Catatan sumber.
- [ ] Interpretasi di Pembahasan diberi label.

