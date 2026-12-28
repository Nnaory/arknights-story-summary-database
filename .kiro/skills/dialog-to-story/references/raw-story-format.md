# Format Cerita Mentah, Bible, dan Catatan

Semua berbahasa Inggris. File ini tidak di-commit. Pembacanya agent lain, bukan pembaca akhir.

## 1. `story-raw.md`

```markdown
# RAW STORY: {Title} ({id})

> Raw draft for the summarizer. Not for publication. Source: archive/{kat}/{id}/ ({N} stages).

<!-- stage: 01-interlude-1 | Prologue, Part 1 -->
{prosa stage 01}

<!-- stage: 02-interlude-2 | Prologue, Part 2 -->
{prosa stage 02}

<!-- NEXT_STAGE -->
```

Tiap stage punya satu komentar `<!-- stage: NN-nama | judul stage -->` (nama = nama file tanpa `.txt`, judul dari header `# Stage:`). Penanda `<!-- NEXT_STAGE -->` dihapus di akhir.

### Aturan menulis cerita mentah

- Bahasa Inggris, orang ketiga, past tense, prosa (bukan format dialog).
- **Lengkap**: semua kejadian, keputusan, pengungkapan, perubahan hubungan, informasi dunia, dan konsekuensi di stage itu. Jangan meringkas agresif. Tidak ada target panjang, tetapi tulis sebagai parafrase padat, bukan salinan dialog. Cerita mentah yang melebihi sekitar 100% dari kata dialog stage itu berarti dialog hampir disalin: padatkan kalimatnya tanpa menghilangkan fakta.
- **Kutipan**: ucapan penting (titik balik, pengungkapan, ancaman, janji, prinsip, ciri khas karakter) boleh dikutip verbatim, pendek. Sisanya diparafrasekan.
- Pertahankan urutan baris dialog. Jangan menyusun ulang kronologi atau pengetahuan karakter.
- Tidak ada deskripsi adegan, aksi, ekspresi, atau suasana yang tidak ada di dialog. Transisi netral diperbolehkan.
- Tidak ada interpretasi atau opini. Hal yang tidak jelas ditandai inline dengan `[?: catatan singkat]`, misalnya `[?: speaker is ???]` atau `[?: branch-dependent line]`. Summarizer akan mengubahnya menjadi Source Notes.
- Kata ganti dan ejaan sesuai `bible.md` / aturan.
- Gaya boleh monoton dan kronologis. Yang penting lengkap dan benar.

## 2. `stage-notes.md` (di `work/<kat>/<id>/`)

Catatan padat, satu blok per stage:

```markdown
## 03-0-1-beg (0-1 Collapse, Before Operation)
- New characters: Name (role as stated), ...
- Terms: Term (as stated: ...), ...
- Pronoun evidence: Name -> she ("quote", stage/line); ...
- Unclear: ...
- State changes: ...
- Threads: opened ... / closed ...
```

## 3. `bible.md` (di `archive/<kat>/<id>/`)

```markdown
# Bible: {Title} ({id})

## Pronouns
| Character | Pronoun | Evidence |
|---|---|---|
| Doctor | none (use "Doctor") | rule |
| Amiya | she/her | 10-end Dobermann: "She's already carrying the weight" |
| Dobermann | none (use name) | no evidence |

## Cast
| Name | Role as stated | First stage | Notes |

## Glossary
| Term | Spelling | As stated by the dialog |

## Timeline (one line per stage)
- 01: ...

## Unclear (numbered; becomes Source Notes)
1. ...

## Threads
- Opened/closed ...
```

Aturan bible:
- Satu baris per karakter dan per istilah. Ejaan persis dari dialog.
- Tabel kata ganti hanya memuat karakter yang muncul berulang. Kolom bukti mengutip baris dialog. Tanpa bukti: `none (use name)`.
- Daftar Unclear memuat semua `[?: ...]` dari cerita mentah, digabung dan diberi nomor, dengan rujukan stage.
- Tidak ada interpretasi di bible. Hanya fakta yang dinyatakan dialog dan hal tidak jelas.

## 4. Mode bagian (chapter besar)

- File: `story-raw.part-01.md`, `story-raw.part-02.md`, ... (menggantikan `story-raw.md`). Format isi sama dengan bagian 1, header `# RAW STORY: {Title} ({id}) - part N/M`.
- Penanda `<!-- stage: ... -->` tetap satu per stage. Urutan lintas bagian harus sama dengan urutan file stage.
- `stage-notes.md` kumulatif seluruh bagian. `bible.md` tunggal untuk seluruh chapter, ditulis oleh tugas bagian terakhir.
