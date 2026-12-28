# Format dan Lokasi File

Satu unit (satu chapter main story, atau satu event side story) melewati empat agent (dialog-to-story, story-summarizer, story-revisitor, story-translator) dan menghasilkan file berikut.

## 1. Lokasi file dan siapa yang menulisnya

`<kat>` = `main-story` atau `side-stories`. `<id>` = `chapter-NN` atau slug event.

| File | Isi | Ditulis oleh | Di-commit |
|---|---|---|---|
| `archive/<kat>/<id>/NN-*.txt` | Dialog resmi per stage (English) | koordinator (skrip) | tidak |
| `archive/<kat>/<id>/story-raw.md` (atau `story-raw.part-NN.md` untuk chapter besar) | Cerita mentah, lengkap, kronologis | `dialog-to-story` | tidak |
| `archive/<kat>/<id>/parts.json` | Rencana bagian (hanya chapter besar) | koordinator (`scripts/plan_parts.py`) | tidak |
| `archive/<kat>/<id>/bible.md` | Cast, kata ganti, glosarium, catatan | `dialog-to-story` | tidak |
| `en/<kat>/<id>/story.md` | Story final English (Story + Discussion) | `story-summarizer`, dipoles `story-revisitor` | ya |
| `en/<kat>/<id>/fast-summary.md` | Fast Summary English | `story-summarizer`, dipoles `story-revisitor` | ya |
| `id/<kat>/<id>/story.md` | Story final Indonesia (Cerita + Pembahasan) | `story-translator` | ya |
| `id/<kat>/<id>/fast-summary.md` | Fast Summary Indonesia | `story-translator` | ya |
| `work/<kat>/<id>/...` | Catatan kerja dan progres tiap agent; `density-note.md` bila Story di atas batas normal; `part-NN-story.md` dan `part-NN-notes.md` untuk chapter besar | agent masing-masing | tidak |

Aturan:
- Id unit berasal dari `sources.yaml`. Jangan menciptakan id sendiri.
- Jangan menimpa file output yang sudah ada kecuali tugas eksplisit meminta revisi.
- Jangan menulis ke `archive/**/*.txt`, `sources.yaml`, dan `sources.md`.
- Hanya agent yang tercantum sebagai penulis yang boleh menulis file itu.

## 2. Status unit di `sources.yaml` (hanya koordinator yang mengubah)

`pending` -> `dialog-ready` -> `raw-writing` -> `raw-ready` -> `summarizing` -> `summary-ready` -> `polishing` -> `polish-ready` -> `translating` -> `written` -> `reviewed`. Status khusus: `failed`.

## 3. Metadata (front matter YAML) untuk file final

Isi hanya nilai yang diketahui. Jika tidak diketahui, isi `unknown`.

```yaml
---
type: story                        # story | fast-summary
category: main-story               # main-story | side-stories
id: chapter-00
title: "Evil Time Part 1"          # dari sources.yaml, tidak diterjemahkan
language: en                       # en | id
source_dialog: archive/main-story/chapter-00/
source_stages: 14
source_server: en_US
status: draft                      # draft | reviewed (reviewed hanya diubah manusia)
uncertain_items: 9                 # jumlah butir Source Notes / Catatan Sumber (hanya Story)
---
```

Tambahan:
- Story `id`: `translation_of: en/main-story/chapter-00/story.md`.
- Fast Summary: tanpa `uncertain_items`, ditambah `story: {lang}/main-story/chapter-00/story.md`.

## 4. Judul bagian per bahasa

| | `en` | `id` |
|---|---|---|
| Bagian 1 Story | `## Story` | `## Cerita` |
| Bagian 2 Story | `## Discussion` | `## Pembahasan` |
| Sub-bagian | `### Key Events`, `### Characters`, `### Terms and Lore`, `### Motivations, Conflicts and Consequences`, `### Source Notes` | `### Ringkasan Kejadian Kunci`, `### Karakter`, `### Istilah dan Lore`, `### Motivasi, Konflik, dan Konsekuensi`, `### Catatan Sumber` |
| Judul Fast Summary | `# {Title}: Fast Summary` | `# {Judul}: Fast Summary` |

## 5. Template Story final

````markdown
---
(metadata Story)
---

# {Judul}

## Story            (id: Cerita)

### {Subjudul babak 1}

{Narasi per adegan. Lihat story-summarizer/references/narrative-style.md.}

### {Subjudul babak 2}

{Paragraf...}

## Discussion       (id: Pembahasan)

### Key Events
{Daftar bernomor, satu baris per butir, berurutan.}

### Characters
{Nama, peran/afiliasi yang dinyatakan, apa yang dilakukan di chapter ini.}

### Terms and Lore
{Istilah, organisasi, tempat, konsep seperti dinyatakan dialog.}

### Motivations, Conflicts and Consequences
{Mengapa kejadian terjadi dan dampaknya. Interpretasi diberi label "Interpretation:" / "Interpretasi:".}

### Source Notes
{Butir bernomor: hal tidak jelas, `???`, ucapan tanpa pembicara, cabang pilihan pemain, stage yang tidak punya teks. Jika tidak ada: "No notes." / "Tidak ada catatan."}
````

Aturan isi:
- Bagian 1 adalah satu-satunya tempat narasi: tanpa daftar poin, tabel, atau meta-komentar.
- Subjudul bagian 1 netral. Jangan memakai nama atau kode stage (mis. "0-1", "Collapse") dan jangan membocorkan hal yang belum terjadi.
- Bagian 2 ringkas. Boleh daftar dan tabel. Sub-bagian tanpa isi boleh dihilangkan, kecuali Source Notes / Catatan Sumber.
- `uncertain_items` sama dengan jumlah butir Source Notes.
- Teks publik (Story, Discussion, Fast Summary) tidak boleh menyebut berkas internal: jangan menulis "bible", "Unclear N", "story-raw", "stage-notes", atau nama berkas arsip. Source Notes menjelaskan ketidakjelasan dengan kalimat biasa, tanpa rujukan nomor ke bible.

## 6. Batas panjang (diukur oleh `scripts/check_output.py`)

- **Bagian 1 (Story/Cerita) di `en`: anggaran skala bertingkat.** Dasar = 35% untuk 8.000 kata dialog pertama + 15% untuk kata dialog di atas itu. `normal_max` = dasar, dengan batas mutlak 10.000 kata. `tolerance_max` = dasar x 45/35, batas mutlak 12.000 kata, hanya jika chapter berisi banyak adegan inti dan dengan `work/<kat>/<id>/density-note.md` (daftar adegan inti dan alasan tidak bisa dipadatkan). `target` = sekitar 91% dari `normal_max`. `min` = 80% dari `normal_max`. Di bawah `min` teks menjadi sinopsis dan hampir pasti ada hal penting yang hilang. Hitung dengan `python scripts/check_output.py budget <kat>/<id>`. Contoh: 7.600 kata dialog -> normal 2.660; 14.285 -> 3.742; 34.311 -> 6.746; 77.931 -> 10.000 (batas mutlak).
- Yang dihitung hanya kata ucapan di dialog (tanpa nama pembicara dan header) dan hanya bagian 1 Story final. Pembahasan tidak dihitung.
- Versi `id` mengikuti `en` (selisih kecil karena bahasa wajar). Jangan ditambah atau dikurangi isinya.
- Cerita mentah (`story-raw.md`) tidak dibatasi panjangnya, tetapi harus parafrase, bukan salinan dialog (kira-kira tidak melebihi 100% dari kata dialog).
- Kata kerja pelaporan di Story `en`: di bawah 15 per 1.000 kata (diukur oleh skrip).
- Fast Summary: 1-2 paragraf, sekitar 100-250 kata (en) atau setara (id). Tanpa dialog, kutipan, atau daftar. Diturunkan dari Story bahasa yang sama.

## 7. Template Fast Summary

````markdown
---
(metadata Fast Summary)
---

# {Judul}: Fast Summary

{Paragraf 1: situasi awal dan konflik utama.}

{Paragraf 2 (opsional): perkembangan penting, hasil, dan konsekuensi.}
````
