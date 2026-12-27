# Format Output

Satu unit (satu chapter main story, atau satu bagian side story) menghasilkan **empat file**: Story dan Fast Summary, masing-masing dalam dua bahasa, **English (`en`)** dan **Indonesia (`id`)**. Semua Markdown UTF-8.

## 1. Bahasa dan alur dua bahasa

- Root repo punya dua pohon dengan struktur sama: `en/` dan `id/`. Isinya beda bahasa.
- Transkrip (`archive/`) disimpan di pohon bahasa transkrip itu sendiri. Transkrip berbahasa Inggris ada di `en/archive/`. Folder `id/archive/` hanya terisi jika ada transkrip berbahasa Indonesia.
- Urutan penulisan:
  1. Tulis Story `en` dari transkrip.
  2. Audit Story `en` terhadap transkrip (alur kerja SKILL.md).
  3. Tulis Story `id` sebagai padanan Story `en`: fakta, urutan, struktur, dan jumlah butir sama. Gaya mengikuti bahasa Indonesia yang natural, bukan terjemahan kata per kata. Jangan menambah atau mengurangi fakta. Audit ulang terhadap transkrip.
  4. Tulis Fast Summary `en` dari Story `en`, dan Fast Summary `id` dari Story `id`.
- Nama karakter, organisasi, tempat, dan istilah game identik di kedua bahasa (ejaan resmi/ejaan transkrip yang dipilih). Hanya kata umum yang diterjemahkan.
- Judul bagian ditulis dalam bahasa masing-masing:

| | `en` | `id` |
|---|---|---|
| Bagian 1 Story | `## Story` | `## Cerita` |
| Bagian 2 Story | `## Discussion` | `## Pembahasan` |
| Sub-bagian | Key Events, Characters, Terms and Lore, Motivations, Conflicts and Consequences, Source Notes | Ringkasan Kejadian Kunci, Karakter, Istilah dan Lore, Motivasi, Konflik, dan Konsekuensi, Catatan Sumber |
| Judul Fast Summary | `# {Title} (Fast Summary)` | `# {Judul} (Fast Summary)` |

## 2. Penamaan dan lokasi

Semua nama kebab-case huruf kecil. Id unit sama di semua lokasi dan kedua bahasa. `{lang}` adalah `en` atau `id`.

### Main story

Id: `chapter-NN` (dua digit, mulai `chapter-00`).

```
en/archive/main-story/chapter-00/chapter-00.vtt            (input, hanya dibaca)
{lang}/stories/main-story/chapter-00/chapter-00.md         (output Story)
{lang}/fast-summaries/main-story/chapter-00/chapter-00.md  (output Fast Summary)
```

### Side story

Id: `<slug-event>` (nama event dalam kebab-case, mis. `contingency-contract`). Jika satu event dibagi beberapa bagian: `<slug-event>-part-NN`.

```
en/archive/side-stories/<slug-event>/<slug-event>.vtt
{lang}/stories/side-stories/<slug-event>/<slug-event>.md
{lang}/fast-summaries/side-stories/<slug-event>/<slug-event>.md
```

Aturan:
- Folder dibuat bila belum ada.
- Id dan nama file berasal dari entri sumber (`sources.yaml`, atau instruksi pengguna bila belum ada). Jangan menciptakan id sendiri.
- Jangan menimpa file yang sudah ada kecuali pengguna meminta revisi. Laporkan bila sudah ada.
- Jangan menulis apa pun ke `archive/` di pohon bahasa mana pun.
- `sources.md` adalah catatan pribadi pengguna dan di-ignore git. Jangan diubah atau dikutip ke file output.

## 3. Metadata (front matter YAML)

Dipakai di Story dan Fast Summary. Isi hanya nilai yang diketahui. Jika tidak diketahui, isi `unknown`, jangan ditebak.

```yaml
---
type: story                        # story | fast-summary
category: main-story               # main-story | side-stories
id: chapter-00
title: "Chapter Title"             # dari sumber/instruksi; jika tidak ada: unknown
source_url: "https://..."          # dari sumber/instruksi; jika tidak ada: unknown
source_transcript: en/archive/main-story/chapter-00/chapter-00.vtt
transcript_kind: auto-caption      # manual | auto-caption | unknown
language: en                       # en | id
status: draft                      # draft | reviewed (reviewed hanya diubah manusia)
uncertain_items: 0                 # jumlah butir di Source Notes / Catatan Sumber (hanya Story)
---
```

Tambahan:
- Story `id`: `translation_of: en/stories/main-story/chapter-00/chapter-00.md`.
- Fast Summary: `type: fast-summary`, tanpa `uncertain_items`, ditambah `story: {lang}/stories/main-story/chapter-00/chapter-00.md`.
- Judul (`title`) di `en` dan `id` adalah judul yang sama dari sumber. Jangan diterjemahkan kecuali sumber memberi terjemahannya.

## 4. Template Story

Struktur wajib dan urutannya tetap: metadata, judul, bagian 1 (**Story** / **Cerita**), bagian 2 (**Discussion** / **Pembahasan**). Judul bagian sesuai tabel di bagian 1.

Contoh `id` (untuk `en`, ganti judul bagian sesuai tabel):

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

### Ringkasan Kejadian Kunci

{Daftar bernomor kejadian penting berurutan, satu baris tiap butir.}

### Karakter

{Karakter yang berperan di chapter ini: nama, peran/afiliasi dan apa yang dilakukan di chapter ini. Hanya yang dinyatakan sumber.}

### Istilah dan Lore

{Istilah, organisasi, tempat, atau konsep yang muncul, dijelaskan seperti yang dinyatakan sumber.}

### Motivasi, Konflik, dan Konsekuensi

{Penjelasan mengapa kejadian terjadi dan apa dampaknya. Pisahkan yang dinyatakan sumber dari interpretasi (beri label "Interpretasi:" / "Interpretation:").}

### Catatan Sumber

{Hal yang tidak jelas: nama yang kemungkinan salah dengar dan normalisasi yang dilakukan, bagian ambigu, kutipan komentar narator video yang dipakai. Jika tidak ada: "Tidak ada catatan." / "No notes."}
````

### Aturan isi

**Bagian 1 (Story / Cerita)**
- Satu-satunya tempat narasi. Tidak ada daftar poin, tabel, atau meta-komentar di sini.
- Panjang mengikuti isi chapter. Tidak ada target kata tetap. Detail penting tidak boleh dipotong demi pendek, dan pengisi tidak boleh ditambah demi panjang.
- Boleh memakai subjudul `###` untuk pergantian adegan, tidak wajib.

**Bagian 2 (Discussion / Pembahasan)**
- Berfungsi sebagai babak penjelasan di akhir, bukan pengulangan bagian 1. Tulis ringkas.
- Boleh memakai daftar dan tabel.
- Sub-bagian yang tidak punya isi dari sumber boleh dihilangkan, kecuali **Source Notes / Catatan Sumber** yang selalu ada.
- Isi tetap bersumber dari transkrip. Interpretasi dilabeli.

**Judul**
- `# {Judul}` memakai judul dari sumber/instruksi. Jika tidak ada: `Chapter NN` untuk main story, atau nama event untuk side story.

## 5. Template Fast Summary

````markdown
---
(metadata Fast Summary)
---

# {Judul} (Fast Summary)

{Paragraf 1: situasi awal dan konflik utama.}

{Paragraf 2 (opsional): perkembangan penting, hasil, dan konsekuensi.}
````

Aturan:
- 1-2 paragraf, sekitar 100-250 kata total (en) atau setara (id).
- Mencakup seluruh chapter, dari awal sampai akhir.
- Memuat: situasi awal, konflik utama, perkembangan penting, hasil/konsekuensi.
- Tanpa dialog, tanpa kutipan, tanpa subjudul tambahan, tanpa daftar.
- Diturunkan dari Story bahasa yang sama. Tidak boleh memuat fakta, nama, atau kesimpulan yang tidak ada di Story.
- Ejaan nama sama dengan Story.

## 6. Daftar periksa sebelum menyimpan

- [ ] Transkrip lolos validasi.
- [ ] Empat file ada: Story en, Story id, Fast Summary en, Fast Summary id. Path sesuai bagian 2.
- [ ] Metadata lengkap, nilai tidak diketahui `unknown`. `language` benar di tiap file.
- [ ] Story punya bagian 1 lalu bagian 2, dan Source Notes / Catatan Sumber ada.
- [ ] `uncertain_items` sama dengan jumlah butir di Source Notes / Catatan Sumber.
- [ ] Story `id` memuat fakta yang sama dengan Story `en` (tidak lebih, tidak kurang).
- [ ] Fast Summary hanya 1-2 paragraf dan selaras dengan Story bahasanya.
- [ ] Tidak ada file di `archive/` yang berubah.
