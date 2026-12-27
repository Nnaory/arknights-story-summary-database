# Gaya Penulisan Narasi

Gaya: hybrid antara narasi bergaya novel dan penceritaan informatif. Detail, mengalir, tidak bertele-tele. Bahasa penulisan: English (`en`) dan Indonesia (`id`). Nama, istilah, dan judul resmi game dipertahankan dalam ejaan aslinya di kedua bahasa.

Berlaku untuk kedua bahasa: aturan gaya sama, tetapi tulis dengan idiom bahasa itu. Versi `id` bukan terjemahan harfiah. Versi `en` memakai tense lampau (simple past), dan versi `id` memakai bentuk lampau natural bahasa Indonesia (tanpa penanda waktu yang tidak ada di sumber). Contoh kutipan dalam dokumen ini memakai bahasa Indonesia sebagai ilustrasi.

## 0. Cerita, bukan notulen (aturan terpenting)

Sumber berupa dialog. Kesalahan paling umum adalah menceritakan ulang dialog baris demi baris ("A berkata bahwa..., lalu B menjawab bahwa..., kemudian A menambahkan..."). Hasilnya akurat tetapi terbaca seperti notulen rapat. Itu **gagal** memenuhi tujuan proyek.

Aturan:

1. **Bercerita per adegan, bukan per stage atau per penutur.** Rangkum apa yang terjadi dan berubah dalam adegan, bukan siapa mengucapkan apa secara berurutan. Satu adegan = satu situasi, satu perubahan.
2. **Narasi menyatakan fakta, dialog tidak dikutip ulang untuk menyampaikannya.** Tulis "Reunion menyerbu fasilitas dan komunikasi terputus", bukan "Seorang penjaga melapor bahwa ada penyusup, dan Amiya berkata bahwa komunikasi terputus".
3. **Batasi kata kerja pelaporan.** Dalam satu paragraf, jangan lebih dari dua kalimat berpola "X berkata/menjelaskan/menjawab bahwa". Ganti dengan pernyataan langsung, kontras, atau sebab-akibat ("Karena X, Y memutuskan Z").
4. **Gabungkan tukar-ucapan menjadi satu kalimat hasil.** Lima baris tanya-jawab yang berujung pada satu keputusan menjadi satu kalimat tentang keputusan itu dan alasannya.
5. **Kutipan langsung jarang dan berbobot.** Maksimal sekitar satu kutipan per adegan, hanya untuk titik balik, pengungkapan, ancaman, janji, atau ciri khas karakter. Tidak ada kutipan hanya agar terasa "hidup".
6. **Variasikan awal kalimat dan ritme.** Hindari deretan kalimat yang diawali nama pembicara. Campur kalimat panjang dan pendek.
7. **Ceritakan kepentingan, bukan urutan ucap.** Boleh menggeser urutan penyajian di dalam satu adegan (mis. menyebut tujuan lebih dulu, lalu cara) selama tidak mengubah urutan kejadian atau pengetahuan karakter.
8. **Eksposisi menjadi lore yang menyatu.** Penjelasan panjang dari dialog diringkas menjadi satu-dua kalimat di titik yang relevan. Sisanya masuk Pembahasan.

Contoh (dari isi Chapter 0, hanya ilustrasi gaya).

Buruk (notulen):
> Amiya asked why Reunion was doing this. Dobermann called them wolves in sheep's clothing finally baring their fangs. Dobermann saw the attack as planned. The facility where Doctor had been rescued was supposed to be top secret and had been infiltrated anyway, so Reunion might already have spread through the whole city.

Baik (cerita):
> Reunion was tearing Chernobog apart house by house, and Amiya could not understand why. Dobermann could: this was no riot but an operation planned for months. Even the facility where Doctor had been found, supposed to be a secret, had been breached. Reunion might already hold the whole city.

Perhatikan: fakta sama, tetapi urutan berdasarkan situasi, kata kerja pelaporan nyaris tidak ada, dan satu kutipan dilepas.

Uji paragraf: bacakan tanpa tahu sumbernya. Jika terdengar seperti daftar siapa-berkata-apa, tulis ulang.
## 1. Sudut pandang dan tense

- Sudut pandang orang ketiga, narator mengikuti urutan kejadian di sumber.
- Tense lampau yang konsisten ("Doctor melangkah masuk...", bukan campuran lampau dan kini).
- Narator boleh berpindah fokus antar karakter hanya jika sumber juga berpindah fokus. Jangan masuk ke pikiran karakter kecuali sumber menyatakan isi pikirannya.

## 2. Keseimbangan novel dan informatif

| Aspek | Novel-like | Informatif |
|---|---|---|
| Adegan | Transisi, ritme, suasana yang bersumber dari kejadian | Siapa, di mana, kapan, apa yang terjadi |
| Karakter | Reaksi, keputusan, dan konflik yang tampak di sumber | Peran, afiliasi, hubungan, tujuan |
| Dunia | Dihadirkan lewat kejadian | Dijelaskan ringkas saat pertama muncul |

Aturan praktis: bercerita dulu, menjelaskan seperlunya. Penjelasan istilah panjang dipindah ke bagian Pembahasan, di Cerita cukup satu klausa agar pembaca tidak tersesat.

Suasana boleh dibangun dari hal yang disebut atau jelas tersirat sumber (cuaca, tempat, tekanan situasi). Jangan menambah detail sensorik baru yang menjadi "fakta" (warna, bau, ekspresi spesifik) bila sumber tidak menyebutnya.

## 3. Detail tanpa bertele-tele (seleksi wajib)

Pertahankan:
- Urutan kejadian dan sebab-akibatnya.
- Motivasi, konflik, perkembangan plot, dan konsekuensi.
- Keputusan penting, pengkhianatan, pengungkapan, perubahan status/aliansi.
- Angka, nama, tempat, dan istilah yang punya fungsi cerita.

Ringkas atau buang:
- Eksposisi yang diulang di sumber dengan kata berbeda.
- Dialog basa-basi, pengulangan, dan candaan yang tidak mengubah situasi.
- Baris tutorial gameplay (instruksi menaruh operator, penjelasan tombol, mekanik pertempuran) kecuali memuat informasi dunia atau karakter yang dinyatakan eksplisit.
- Pilihan dialog pemain yang tidak mengubah isi (lihat lore-guidelines bagian 6).

Uji tiap paragraf: jika dihapus, apakah pembaca kehilangan informasi cerita? Jika tidak, hapus.

Panjang bagian Story maksimal 35% dari jumlah kata dialog sumber (kata ucapan saja; diukur dengan `scripts/check_output.py`), dengan batas bawah sekitar 20%. Melampaui batas berarti terlalu dekat dengan dialog. Bagian yang bobotnya "latar" cukup satu-dua kalimat.

## 4. Struktur dan alur

- Bagi Cerita menjadi adegan atau babak dengan subjudul `###` bila sumber punya pergantian lokasi, waktu, atau fokus yang jelas. Subjudul pendek dan netral, tanpa spoiler yang tidak dinyatakan sumber.
- Satu paragraf, satu gagasan. Paragraf biasanya 3-6 kalimat.
- Buka adegan dengan penempatan (siapa, di mana, situasi), tutup dengan perubahan atau konsekuensi.
- Gunakan kalimat penghubung agar antar adegan terasa mengalir. Jangan loncat tanpa transisi.
- Hindari awalan berulang ("Lalu... Kemudian... Setelah itu..." berderet). Variasikan ritme kalimat.
- Pertahankan kejutan sebagaimana urutan sumber. Jangan membocorkan pengungkapan lebih awal.

## 5. Penanganan dialog

Pertahankan sebagai kutipan langsung jika dialog:
- Memuat pengungkapan, keputusan, ancaman, janji, atau pernyataan nilai/prinsip karakter.
- Menjadi titik balik adegan atau ciri khas karakter.
- Kalimat itu singkat dan terkenal sebagai momen penting (maksimal 1-2 kalimat per kutipan). Jangan menyalin adegan panjang. Sisanya diparafrasekan.

Ringkas menjadi narasi tidak langsung jika dialog:
- Berupa eksposisi panjang yang bisa dirangkum tanpa kehilangan fakta.
- Berulang, atau hanya basa-basi.

Terjemahan kutipan:
- Versi `id` menerjemahkan semua kutipan dengan makna dan nada yang sama. Hanya nama, istilah resmi, dan semboyan yang disebut sebagai nama (mis. nama organisasi) yang tidak diterjemahkan. Jangan menaruh teks Inggris dalam tanda kurung di samping terjemahan.

Aturan:
- Kutipan langsung hanya untuk kata-kata yang benar-benar ada di sumber. Boleh dirapikan (hapus gagap, pengulangan, kata pengisi) dan diterjemahkan, tetapi makna dan nada tidak berubah.
- Jangan menciptakan dialog baru, dan jangan mengubah narasi tidak langsung menjadi kutipan langsung yang seolah-olah diucapkan.
- Jika sumber tidak jelas siapa yang berbicara, jangan menetapkan pembicara. Tulis dengan aman ("terdengar suara yang menyatakan...") atau tandai di Catatan sumber.
- Pembicara selalu jelas dari kalimatnya. Tag dialog sederhana ("kata", "jawab") sudah cukup.

## 6. Suara karakter

Buat catatan singkat internal untuk karakter yang sering muncul dari apa yang terlihat di sumber: gaya bicara (formal, ketus, tenang), kebiasaan, sikap terhadap lawan bicara. Terapkan konsisten di seluruh dokumen.

- Jangan menyeragamkan semua karakter ke satu nada narator.
- Jangan membuat karakter terdengar berbeda dari sumber demi dramatisasi (misal membuat tenang menjadi emosional).
- Sapaan dan gelar (Doctor, Amiya, dsb.) mengikuti cara sumber dan tetap sama sepanjang dokumen.
- Jika sumber hanya memberi sedikit gaya bicara, tulis netral. Jangan menciptakan ciri khas.

## 7. Pengungkapan dan ketegangan

- Sampaikan informasi pada titik yang sama dengan sumber, sehingga pembaca mengetahuinya pada urutan yang sama dengan pemain.
- Boleh menekankan ketegangan lewat pemilihan kata dan ritme kalimat, tidak lewat fakta tambahan.
- Akhiri Cerita pada titik akhir chapter di sumber, termasuk cliffhanger bila ada. Jangan menambah penutup yang menyimpulkan lebih dari sumber.

## 8. Hal yang dihindari

- Pembukaan klise dan penutup moral yang tidak ada di sumber.
- Pujian atau opini ("sungguh tragis", "momen yang epik"). Biarkan kejadian yang bicara.
- Gaya melebih-lebihkan, kata pamer, dan majas berlapis.
- Meta-komentar tentang game, stage, file sumber, atau proses penulisan di bagian Cerita. Cerita ditulis sebagai kisah, bukan laporan stage.
- Perubahan tense atau sudut pandang di tengah dokumen.

## 9. Daftar periksa gaya sebelum selesai

- [ ] Cerita terbaca seperti narasi, bukan daftar baris dialog atau urutan stage (bagian 0).
- [ ] Tidak ada paragraf dengan lebih dari dua kalimat berpola "X berkata/menjelaskan bahwa".
- [ ] Kutipan langsung maksimal sekitar satu per adegan.
- [ ] Panjang Story di bawah 35% dari jumlah kata dialog sumber.
- [ ] Versi `id` tidak memuat bahasa Inggris selain nama dan istilah resmi.
- [ ] Tidak ada paragraf yang bisa dihapus tanpa kehilangan informasi.
- [ ] Dialog yang dikutip ada di sumber dan punya nilai naratif.
- [ ] Tense dan sudut pandang konsisten.
- [ ] Suara tiap karakter konsisten dan tidak ditambah sendiri.
- [ ] Ejaan nama dan istilah seragam.

## 10. Sumber berupa cerita mentah dari dialog

Masukanmu adalah `story-raw.md` (prosa mentah, kronologis) dan `bible.md`. Keduanya berasal dari dialog yang tidak memuat deskripsi adegan, aksi, atau ekspresi.

- Aksi fisik dan lokasi hanya ditulis jika ada di cerita mentah. Jangan menambah gerak, ekspresi, atau pemandangan.
- Transisi antar babak dibuat netral dan hanya jika urutan mendukungnya.
- Pertempuran (`[Battle begins]` di dialog, "a battle began" di cerita mentah) ditulis sebagai terjadinya pertempuran. Jalannya hanya jika disebut, dan hasilnya hanya jika dinyatakan kemudian.
- Kualitas novel-like datang dari ritme, seleksi, dan sambungan sebab-akibat yang bersumber dari isi, bukan dari detail inderawi baru.
- Tanda `[?: ...]` di cerita mentah tidak boleh dibawa mentah ke Story. Selesaikan dengan menulis netral atau menghilangkan, dan pastikan masuk Source Notes bila bermakna.