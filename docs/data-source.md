# Sumber Data Dialog

Catatan ini menyimpan asal data dan cara mengambilnya ulang. Simpan di repo agar bisa dilanjutkan jika sesi kerja hilang.

## Sumber

| Item | Nilai |
|---|---|
| Situs pembaca (hanya untuk dilihat manusia) | https://050644zf.github.io/ArknightsStoryTextReader/#/en_US/menu/ms |
| Kode situs | https://github.com/050644zf/ArknightsStoryTextReader |
| **Data mentah yang dipakai** | https://github.com/Kengxxiao/ArknightsGameData_YoStar, folder `en_US/gamedata` (branch `main`) |
| Data lain terkait | `Kengxxiao/ArknightsGameData` (CN), `050644zf/ArknightsStoryJson` (hasil olahan situs), `050644zf/ASTR-Script` |
| Server/bahasa | `en_US` (teks resmi YoStar, bahasa Inggris) |

Situs pembaca dirender JavaScript sehingga tidak bisa diambil lewat `web_fetch`. Data yang dimuat situs itu berasal dari repo GitHub di atas, dan repo itulah yang diambil.

## Struktur data

- Indeks: `en_US/gamedata/excel/story_review_table.json` (sekitar 1,5 MB). Kunci `main_0`, `main_1`, ... adalah chapter main story. Tiap entri memuat `name` dan `infoUnlockDatas`: daftar stage berurutan (`storySort`), dengan `storyCode` (mis. `0-1`), `avgTag` (`Interlude`, `Before Operation`, `After Operation`), `storyName`, dan `storyTxt` (path file).
- Teks stage: `en_US/gamedata/story/<storyTxt>.txt`. Contoh URL mentah:
  `https://raw.githubusercontent.com/Kengxxiao/ArknightsGameData_YoStar/main/en_US/gamedata/story/obt/main/level_main_00-01_beg.txt`
- Format mentah: skrip game. Baris dialog `[name="Amiya"]  teks`, selain itu perintah visual/audio (`[Background(...)]`, `[Blocker(...)]`, `[Character(...)]`, ...). Pilihan pemain lewat `[Decision(options="a;b", values="1;2")]` dan cabang `[Predicate(references="1")]`. Placeholder nama pemain `{@nickname}`.
- Event/side story ada di indeks yang sama dengan kunci lain (id event). Belum dipakai.

## Cara mengambil ulang

Butuh Python 3 (hanya pustaka standar).

```
python scripts/fetch_dialog.py --list              # daftar chapter main story di indeks
python scripts/fetch_dialog.py main_0 --dry-run    # rencana file untuk chapter 0
python scripts/fetch_dialog.py main_0              # unduh ke archive/main-story/chapter-00/
python scripts/validate_dialog.py archive/main-story/chapter-00
```

Opsi: `--force` menimpa file yang ada, `--category`/`--id` mengganti tujuan, `--ref` memilih branch atau commit sumber. Indeks di-cache di folder temp selama 24 jam. Skrip mencatat commit sumber di header tiap file (`# Source:`).

## Aturan konversi (teks bersih)

- `[name="X"]  teks` menjadi `X: teks`. Nama kosong menjadi `(unattributed)`.
- `{@nickname}` menjadi `Doctor`. "Dr. {@nickname}" menjadi "Doctor".
- `[Decision]` menjadi `>> Player choice: 1) ... | 2) ...`. `[Predicate]` menjadi `>> If choice N:`.
- `[StartBattle]` menjadi `[Battle begins]`. `[Subtitle]`/`[Sticker]` menjadi `[On-screen text] ...`.
- Pergantian latar (`[Background(image=...)]`) menjadi baris kosong pemisah adegan.
- Perintah visual dan audio dibuang. Tag format teks dibuang.
- Hasil tidak mengandung narasi visual. Sumber ini hanya ucapan.

## Penamaan file arsip

`NN-<kode>-<beg|end>.txt` atau `NN-interlude-<n>.txt`. `NN` adalah urutan stage dalam chapter (`storySort`), supaya urutan alfabet sama dengan urutan baca. Contoh: `01-interlude-1.txt`, `03-0-1-beg.txt`, `04-0-1-end.txt`. Tidak semua stage punya cerita, jadi kode stage tidak berurutan (0-3 dan 0-5 tidak ada).

## Catatan hak cipta

Dialog adalah milik pemegang hak cipta game. `archive/` di-ignore git dan tidak di-commit. Yang dipublikasikan hanya ringkasan buatan sendiri dengan kutipan pendek.
