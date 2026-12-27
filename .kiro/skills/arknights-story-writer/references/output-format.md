# Format Output

Dua file per unit (satu chapter main story, atau satu bagian side story): **Story** dan **Fast Summary**. Keduanya Markdown, UTF-8, bahasa Indonesia.

## 1. Penamaan dan lokasi

Semua nama kebab-case huruf kecil. Id unit sama di ketiga lokasi.

### Main story

Id: `chapter-NN` (dua digit, mulai `chapter-00`).

```
archive/main-story/chapter-00/chapter-00.vtt            (input, hanya dibaca)
stories/main-story/chapter-00/chapter-00.md             (output Story)
fast-summaries/main-story/chapter-00/chapter-00.md      (output Fast Summary)
```

### Side story

Id: `<slug-event>` (nama event dalam kebab-case, mis. `contingency-contract`). Jika satu event dibagi beberapa bagian: `<slug-event>-part-NN`.

```
archive/side-stories/<slug-event>/<slug-event>.vtt
stories/side-stories/<slug-event>/<slug-event>.md
fast-summaries/side-stories/<slug-event>/<slug-event>.md
```

Aturan:
- Folder dibuat bila belum ada.
- Id dan nama file harus berasal dari entri di `sources.yaml` bila ada. Jangan menciptakan id sendiri jika `sources.yaml` sudah menentukannya.
- Jangan menimpa file yang sudah ada kecuali pengguna meminta revisi. Laporkan bila sudah ada.
- Jangan menulis apa pun ke `archive/`.

## 2. Metadata (front matter YAML)

Dipakai di Story dan Fast Summary. Isi hanya nilai yang diketahui. Jika tidak diketahui, isi `unknown`, jangan ditebak.

```yaml
---
type: story                        # story | fast-summary
category: main-story               # main-story | side-stories
id: chapter-00
title: "Judul Chapter"             # dari sumber/sources.yaml; jika tidak ada: unknown
source_url: "https://..."          # dari sources.yaml; jika tidak ada: unknown
source_transcript: archive/main-story/chapter-00/chapter-00.vtt
language: id
status: draft                      # draft | reviewed (reviewed hanya diubah manusia)
uncertain_items: 0                 # jumlah butir di Catatan sumber (hanya Story)
---
```

Fast Summary memakai `type: fast-summary`, tanpa `uncertain_items`, dan menambah:

```yaml
story: stories/main-story/chapter-00/chapter-00.md
```

## 3. Template Story

Struktur wajib dan urutannya tetap: metadata, judul, **Cerita**, **Pembahasan**.

````markdown
---
(metadata Story)
---

# {Judul}

## Cerita

{Narasi. Fokus bercerita. Lihat narrative-style.md.}

### {Subjudul adegan 1 (opsional)}

{Paragraf...}

### {Subjudul adegan 2 (opsional)}

{Paragraf...}

## Pembahasan

### Ringkasan kejadian kunci

{Daftar bernomor kejadian penting berurutan, satu baris tiap butir.}

### Karakter

{Karakter yang berperan di chapter ini: nama, peran/afiliasi dan apa yang dilakukan di chapter ini. Hanya yang dinyatakan sumber.}

### Istilah dan lore

{Istilah, organisasi, tempat, atau konsep yang muncul, dijelaskan seperti yang dinyatakan sumber.}

### Motivasi, konflik, dan konsekuensi

{Penjelasan mengapa kejadian terjadi dan apa dampaknya. Pisahkan yang dinyatakan sumber dari interpretasi (beri label "Interpretasi:").}

### Catatan sumber

{Hal yang tidak jelas: nama yang kemungkinan salah dengar dan normalisasi yang dilakukan, bagian ambigu, kutipan komentar narator video yang dipakai. Jika tidak ada: "Tidak ada catatan."}
````

### Aturan isi

**Cerita**
- Satu-satunya tempat narasi. Tidak ada daftar poin, tabel, atau meta-komentar di sini.
- Panjang mengikuti isi chapter. Tidak ada target kata tetap. Detail penting tidak boleh dipotong demi pendek, dan pengisi tidak boleh ditambah demi panjang.
- Boleh memakai subjudul `###` untuk pergantian adegan, tidak wajib.

**Pembahasan**
- Berfungsi sebagai babak penjelasan di akhir, bukan pengulangan Cerita. Tulis ringkas.
- Boleh memakai daftar dan tabel.
- Sub-bagian yang tidak punya isi dari sumber boleh dihilangkan, kecuali **Catatan sumber** yang selalu ada.
- Isi tetap bersumber dari transkrip. Interpretasi dilabeli.

**Judul**
- `# {Judul}` memakai judul dari sumber/sources.yaml. Jika tidak ada: `Chapter NN` untuk main story, atau nama event untuk side story.

## 4. Template Fast Summary

````markdown
---
(metadata Fast Summary)
---

# {Judul} — Fast Summary

{Paragraf 1: situasi awal dan konflik utama.}

{Paragraf 2 (opsional): perkembangan penting, hasil, dan konsekuensi.}
````

Aturan:
- 1-2 paragraf, sekitar 100-250 kata total.
- Mencakup seluruh chapter, dari awal sampai akhir.
- Memuat: situasi awal, konflik utama, perkembangan penting, hasil/konsekuensi.
- Tanpa dialog, tanpa kutipan, tanpa subjudul tambahan, tanpa daftar.
- Diturunkan dari Story yang sudah dibuat. Tidak boleh memuat fakta, nama, atau kesimpulan yang tidak ada di Story.
- Ejaan nama sama dengan Story.

## 5. Daftar periksa sebelum menyimpan

- [ ] Transkrip lolos validasi.
- [ ] Path dan nama file sesuai bagian 1.
- [ ] Metadata lengkap, nilai tidak diketahui `unknown`.
- [ ] Story punya Cerita lalu Pembahasan, dan Catatan sumber ada.
- [ ] `uncertain_items` sama dengan jumlah butir di Catatan sumber.
- [ ] Fast Summary hanya 1-2 paragraf dan selaras dengan Story.
- [ ] Tidak ada file di `archive/` yang berubah.
