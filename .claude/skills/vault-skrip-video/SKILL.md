---
name: vault-skrip-video
description: Bina, isi dan selenggara "Vault Skrip Video" Taufik — website React (Vite) di GitHub Pages yang simpan skrip video pendek (reels/TikTok 60 saat) dengan cari, tapis siri & topik, salin satu klik, tanda dah rakam, dan TELEPROMPTER PERAKAM VIDEO (kamera depan, skrip scroll atas muka, tekan ● terus rakam 1080×1920 TikTok HD, suara dikuatkan, simpan terus ke Gallery). Repo taufikmusa/script-video, live di https://taufikmusa.github.io/script-video/. Guna skill ini SETIAP KALI Taufik upload .docx skrip video baru (cth "30 Skrip Video Pendek ... Batch 6", "Script_Video-02.docx") dan minta masukkan ke vault, atau sebut "vault skrip", "script vault", "teleprompter", "rakam video sambil baca skrip", "teleprompter kamera", "tambah skrip video", "Script-07", "siri baru", "skrip batch baru", "tanda dah rakam", "tukar topik skrip", atau minta ubah apa-apa ciri pada website skrip video. Guna juga bila Taufik nak BINA VAULT SKRIP BARU siap teleprompter perakam untuk projek/repo lain (template penuh dalam reference/, lihat §6). BERBEZA daripada vault-copywriting-builder (copywriting social media, Netlify, butang prompt gambar) — jangan campur.
---

# Vault Skrip Video

Perpustakaan peribadi skrip video pendek Taufik + teleprompter untuk rakam.

- **Repo:** `taufikmusa/script-video` (branch kerja & default: yang sedia ada dalam repo — semak `git branch -a`)
- **Live:** https://taufikmusa.github.io/script-video/
- **Stack:** Vite + React (JS) → GitHub → GitHub Pages via GitHub Actions (`.github/workflows/deploy.yml`, Pages Source = "GitHub Actions")
- **Kandungan (Sept 2026):** 384 skrip — Script-01 (12) + Script-02 hingga Script-06 (5 × 30) + Script-07 "Jual Emas" (30, gabungan 3 fail × 10) + Catchy-01 (12, id 223–234) + Catchy-02 (30, id 193–222) + Catchy-03 hingga Catchy-06 (CatchyScript Batch 2–5, topik 31–150, 4 × 30, id 235–354) + Catchy-07 "Jual Emas" (30, CatchyScript 3 fail Jual Emas Terpakai digabung: Jenama Lain → PG Jewel Hujung Minggu → 5 Checklist, id 355–384, slot harga). id global 1–384. **Asas-01** (45, id 385–429) = 5 fail "Koleksi 9 Skrip Viral Short 60 Saat" (Live 01, 7 Asas, Batch 2, 4, 5) digabung — diletak di DEPAN array supaya chip & kad keluar paling depan.
- **10 Okt 2026: 549 skrip.** Listicle-04 (30, id 520–549) = "Kompilasi 30 Skrip Listicle 60s Gaya Mentor Batch 3 (Topik 61–90)", tab sendiri. Listicle-05 (30, id 550–579) = Gaya Mentor Batch 2 (Topik 31–60), format sama. Listicle-06 (30, id 580–609) = Gaya Mentor Batch 4 (Topik 91–120). Listicle-07 (30, id 610–639) = Gaya Mentor Batch 5 (Topik 121–150). 14 Okt 2026: Listicle-08 hingga Listicle-12 (150, id 640–789) = "Koleksi 30 Skrip Listicle 60s" Set 1 (Ilmu & Falsafah Guru Emas), Set 2 (Kerjaya), Set 3 (Umur), Set 4 (Aktiviti Harian), Set 5 (Movie/Drama). Listicle-01 DIPINDAH ke Archive (dibuang dari `tabUtama`). Jumlah 789 skrip. Listicle-13 hingga 17 (150, id 790–939) = Set 6 Fenomena Dunia, Set 7 Boros/Simpanan Bocor, Set 8 Penyimpan Tunai & Inflasi, Set 9 Golongan Kaya, Set 10 5 Langkah Simpan Emas. Jumlah 939 skrip. Tab Listicle seterusnya = Listicle-18.
- **24 Okt 2026: GPT-Asas-01** (30, id 940–969) dari fail Markdown `Chat_GPT-Asas-01.md` — tab PALING DEPAN (`tabUtama[0]`). Listicle-02 DIPINDAH ke Archive. Jumlah 969 skrip. Format .md: tiada tajuk (kecuali satu skrip yang baris pertamanya tajuk), perenggan dipisah baris kosong, setiap skrip berakhir dengan `Dulu ragu, kini tahu. Jom simpan emas.` (atau `Tindakan!`) — itu jadi punchline. Buang escape markdown `\!` dan `*italik*`. Tajuk ditulis manual (ringkas ikut ayat pembuka) kerana fail tiada tajuk. Tiada converter khusus — dijana dengan skrip Python sekali guna; buat sama untuk fail .md GPT seterusnya (GPT-Asas-02 dsb).
- **25 Okt 2026: Mentor-01 & Mentor-02** (60, id 970–1029) dari `Skrip_Mentor_Asas_Set_01/02.docx` — DUA tab paling depan (`tabUtama` = Mentor-01, Mentor-02, GPT-Asas-01, Listicle-03…). Format docx sama seperti GPT .md: perenggan biasa tanpa tajuk/jadual, setiap skrip tamat dengan `Dulu ragu, kini tahu. Jom simpan emas.`; tajuk & topik ditulis manual. Skrip 174–212 patah (~1m05s–1m17s). Jumlah 1029 skrip. **Mentor-03** (30, id 1030–1059) dari `Skrip_Mentor_Asas_Set_04.docx` (Taufik namakan Mentor-03 walaupun fail Set 04) — tab ketiga selepas Mentor-02. Jumlah 1059. **Mentor-04** (30, id 1060–1089) dari `Skrip_Mentor_Asas_Set_05.docx` — tab keempat. Taufik sengaja langkau Set 03 (nombor tab Mentor TIDAK ikut nombor Set fail). Jumlah 1089. **Mentor-05** (30, id 1090–1119) dari `Skrip_Mentor_Asas_Set_06.docx` — tab kelima. Jumlah 1119. Mentor seterusnya = Mentor-06 (letak selepas Mentor-05).
- **31 Okt 2026: PG1S-01 & PG1S-02** (60, id 1120–1179) dari `30_Cerita_Skrip_Video_Pendek_Taufik_Musa.docx` (Set 1, #01–30) dan `Set_2_30_Cerita_Skrip_Akaun_GAP_Taufik_Musa.docx` (#31–60 → no 01–30) — DUA tab paling depan (`tabUtama` = PG1S-01, PG1S-02, Mentor-01…). Format listicle: heading `Skrip #NN: Tajuk`, jadual indeks `No. | Tajuk Cerita / Hook Utama | Tema & Fokus … | Patah` (converter kenal kolum tajuk melalui 'tajuk'+'hook'; kolum Tema jadi persona 🎯). Tiada garis pemisah — skrip tamat bila heading seterusnya. Jumlah 1179. **PG1S-03** (30, id 1180–1209) dari `Set_3_30_Cerita_Skrip_Profesion_Akaun_GAP_Taufik_Musa.docx` (#61–90 → no 01–30), heading `Skrip #61 [Profesion]: Tajuk`, kolum indeks `Profesion Sasaran` jadi persona 🎯; kolum `Tajuk Cerita & Fokus Akaun GAP` bercampur nota dalam kurungan, jadi converter guna tajuk HEADING bila heading huruf biasa (jadual hanya bila heading HURUF BESAR). Jumlah 1209. **1 Nov 2026: PG1S-04** (30, id 1210–1239) dari `Set_4_30_Cerita_Skrip_Situasi_Hidup_Akaun_GAP_Taufik_Musa.docx` (Situasi Hidup — persona 🎯 = situasi cth 'Merancang Perkahwinan', 'Musim Buka Sekolah'), converter terus jalan tanpa ubah. Jumlah 1239. **PG1S-05** (30, id 1240–1269) dari `Set_5_30_Cerita_Skrip_Bantahan_Akaun_GAP_Taufik_Musa.docx` (Bantahan/objection — persona 🎯 = bantahan cth 'Harga Emas Tengah Mahal', 'Takut Kena Bayar Zakat'), converter terus jalan. Jumlah 1269. Seterusnya = PG1S-06 (selepas PG1S-05). **9 Nov 2026: Kisah-01 … Kisah-05** (150, id 1270–1419) dari `Set_01…05_30_Skrip_Video_Mentor_Kisah_Benar.docx` (#01–150 → no 01–30 setiap tab) — LIMA tab paling depan (`tabUtama` = Kisah-01…05, PG1S-01…). Format baru 'Kisah Benar': heading `SKRIP VIDEO #NN (SET-0X) | LOKASI (TAHUN) | PRINSIP MENTOR: X`, baris tajuk, `Sumber Fakta: …`, jadual 1x1 = hook huruf besar (jadi `hook`), perenggan skrip, jadual `Kapsyen / Sign-Off` = tamat (tak masuk teks). Converter: `baca_kisah` (persona 🎯 = `LOKASI · PRINSIP`). Jumlah 1419. **Kisah-06** (30, id 1420–1449) dari `Set_06_30_Skrip_Video_Mentor_Kisah_Benar.docx`, selepas Kisah-05, converter terus jalan. Jumlah 1449. Seterusnya = Kisah-07 (selepas Kisah-06). **28 Nov 2026: Loop-01** (30, id 1450–1479) dari `30_Skrip_Pendek_Loop_Ilmu_Emas_Mentor_Set_01.docx` — tab PALING DEPAN (`tabUtama[0]`). Format 'Loop': jadual indeks 2 kolum `NN. Tajuk`, jadual 1x1 `SKRIP NN. TAJUK HURUF BESAR`, jadual 1x1 berisi skrip (satu baris = satu perenggan; skrip berakhir dengan soalan yang 'loop' balik ke ayat pembuka, cth `...?..Sebab`), perenggan sign-off `Taufik Musa | Dealer Public Gold` diabaikan. Converter: `baca_loop` (tajuk dari jadual indeks). Jumlah 1479. **Loop-02** (30, id 1480–1509) dari `30_Skrip_Pendek_Loop_Ilmu_Emas_Mentor_Set_02.docx`, selepas Loop-01, converter terus jalan. Jumlah 1509. Seterusnya = Loop-03 (selepas Loop-02). **2 Des 2026: Kisah-01 … Kisah-05 BARU** (150, id 1510–1659) — LIMA tab PALING DEPAN. Sumber: `30_Skrip_Emas_60_Saat_Paint_A_Scene.docx` (= Kisah-01, tiada nombor set), `..._Set_2_Mentor.docx` … `..._Set_5_Mentor.docx` (= Kisah-02 … 05). Formula Paint-a-Scene + V.I.R.A.L (+ ilmu mentor), 91–134 patah. Format perenggan biasa TANPA jadual: `Skrip NN: Tajuk` lalu satu baris = satu perenggan → converter `baca_perenggan`. Docx ada kesan cari-ganti 'kau'→'Anda' yang rosakkan perkataan: betulkan `aAndan`→`akaun`, `Andanter`→`kaunter` (semak regex `[a-z]Anda|Anda[a-z]`). **Kisah Benar lama (180, id 1270–1449) DITUKAR NAMA `Kisah-0N` → `Benar-01 … Benar-06`** (pilihan Taufik; rekod dah rakam ikut id jadi kekal). `tabUtama` = Kisah-01…05, Loop-01, Loop-02, Benar-01…06, PG1S-01… Jumlah 1659. Nota lama di atas yang sebut 'Kisah-01…06 Kisah Benar' kini merujuk Benar-01…06; siri Kisah seterusnya = Kisah-06. Taufik dah sahkan: KEKALKAN format butang tab (balut 2 sebaris di phone) walaupun tab bertambah — jangan tukar ke dropdown tanpa diminta.
- **Okt 2026: 519 skrip, susunan TAB.** Tab atas: `Listicle-01`, `Listicle-02`, `Listicle-03` (90 skrip listicle persona "5 ...", id 430–519) + `🗄 Archive` (SEMUA siri lain: Asas-01, Script-01..07, Catchy-01..07 = 429 skrip). Siri yang dapat tab sendiri disenaraikan dalam `export const tabUtama = [...]` di hujung `data.js`; siri yang tiada dalam senarai itu automatik masuk Archive. Bila Taufik minta set baru jadi tab sendiri → tambah nama siri dalam `tabUtama`. Bila dia minta "letak dalam archive" → buang dari `tabUtama`.

Folder `reference/` ada kod penuh yang berfungsi (salinan dari repo). Kalau repo dah ada, KERJA TERUS DALAM REPO — reference hanya untuk bina semula / projek baru.

## 1. Struktur repo

```
index.html               meta viewport, theme-color, favicon emoji 🎬
vite.config.js           base: './'  (WAJIB untuk GitHub Pages subpath)
.github/workflows/deploy.yml   build → upload-pages-artifact → deploy-pages
src/
  main.jsx
  App.jsx                senarai kad, cari, chip siri + topik, checkbox status, cadangan hari ni
  Teleprompter.jsx       overlay skrin penuh: kamera depan + skrip scroll rAF + rakam video 1080x1920
  util.js                localStorage try/catch, clipboard + fallback, kiraPatah, anggarMasa(165 ppm), tarikhMelayu
  index.css              token warna gelap-emas (--emas #C9A227, --bg #13110e)
  data.js                SEMUA skrip (array `skrip`)
tools/docx_ke_data.py    .docx → blok JS untuk data.js (auto-teka topik & tags)
```

## 2. Format satu skrip dalam `src/data.js`

```js
{
  id: 163,                 // UNIK global — ambil id terbesar + 1
  siri: "Script-07",       // nama set; satu fail docx = satu siri
  no: 1,                   // nombor dalam siri, mula 1 (dipapar "Script-07 · 01")
  topik: "Strategi Emas",  // salah satu 9 topik di bawah
  tajuk: "Tajuk ringkas",
  tags: ["gap", "inflasi"],// huruf kecil, untuk search
  hook: "Kenyataan Songsang / Kontrarian",   // PILIHAN — gaya hook dari jadual docx
  teks: `Babak 1...

Babak 2...

Punchline!`              // babak dipisah SATU baris kosong; perenggan terakhir = punchline
}
```

**Konvensyen yang Taufik dah tetapkan:**
- Setiap fail docx = satu siri `Script-NN` (dua digit). Script-01 = 12 skrip asal (Script_Video-01.docx, Tab 1–12). Batch 1 (fail tanpa nombor batch, topik 1–30) = Script-02, Batch 2 = Script-03 … Batch 5 = Script-06. Script-07 = 3 fail "10 Skrip Viral Jual Emas Terpakai" Batch 01–03 digabung (no 01–30, topik tetap "Jual Emas"). Siri baru seterusnya = Script-08.
- **Siri CatchyScript** (skrip 15–30 saat, formula Soalan? → Tindakan, okey? → Sebab, CTA tetap "Serendah RM100 je... Jangan simpan sorang sorang.") guna nama siri `Catchy-NN`, BUKAN Script-NN. Catchy-01 = versi CatchyScript Script_Video-01 (12 skrip, Tab 1–12), Catchy-02 = 30 skrip CatchyScript (Batch 1), Batch N = Catchy-0(N+1). Siri CatchyScript seterusnya = Catchy-08. Siri CatchyScript Jual Emas pun guna slot `{harga999}`/`{harga916}` + topik "Jual Emas" + `namaSiri`, dan CTA ditukar dari "Serendah RM100 je, klik link dekat bio, okey?" kepada "Daftar jadi ahli Public Gold Percuma, klik link dekat bio okey!" (Taufik minta untuk Catchy-07). `no` mula 01 setiap siri (converter keluarkan nombor docx 31–60 dsb — tolak jadi 1–30). Setiap baris (line break) = satu perenggan; punchline = `Jangan simpan sorang sorang.`; `hook: "CatchyScript (Soalan - Jawapan - Sebab)"`. Converter: `tools/catchy_ke_data.py` (baca document.xml terus, tak perlu python-docx).
- Beberapa fail boleh digabung jadi SATU siri bila Taufik minta — guna `--no-mula` supaya nombor bersambung.
- Nama siri pilihan (cth "Jual Emas") disimpan dalam `export const namaSiri = { "Script-07": "Jual Emas" }` di hujung `data.js`; chip papar `Script-07 · Jual Emas` dan nama ini boleh dicari. Siri yang Taufik beri nama dalam kurungan ("Script-07 (Jual Emas)") → tambah ke `namaSiri`, JANGAN tukar `siri`.
- `no` bermula 01 dalam SETIAP siri (bukan ikut nombor topik 31, 61 dalam docx).
- Punchline `★ Scam! ★` → buang bintang. Teleprompter besarkan & warnakan emas perenggan terakhir secara automatik.
- Em dash (—) dalam skrip DIBIARKAN (jadi isyarat jeda masa baca). Tukar ke koma hanya jika Taufik minta.
- Skrip bertindih antara Script-01 dan Script-02 dikekalkan (ayat sedikit berbeza) melainkan Taufik minta buang.

**10 topik (kekalkan nama tepat):** Kewangan Peribadi, Strategi Emas, Kenapa Emas, Bisnes & Dealer, Zakat & Syariah, Public Gold & GAP, Keluarga, Penipuan & Keselamatan, Barang Kemas, Jual Emas (topik paksa untuk Script-07). Senarai chip dijana automatik dari data — topik baru muncul sendiri, tapi elak cipta topik baru tanpa sebab.

## 3. Tambah batch docx baru (aliran kerja utama)

1. Kenal pasti format docx:
   - **Format batch** (paling biasa): heading `SKRIP NN: TAJUK HURUF BESAR`, jadual 1×3 selepasnya (Anggaran Masa | Gaya Hook | Kata Terakhir), senarai `Skrip NN: Tajuk [Punchline: X]` di awal (tajuk huruf biasa diambil dari sini), punchline `★ X! ★`.
   - **Format listicle Set** ("Koleksi 30 Skrip Listicle 60s SetN"): heading `Skrip 01: Tajuk` atau `Skrip 01 [Label]: Tajuk` (huruf kecil, label dalam kurungan siku), jadual ringkasan `No | <Tema Rujukan Mentor / Kerjaya Sasaran / Peringkat Umur / Aktiviti Harian / Judul Filem> | Tajuk Hook Skrip | Patah | Durasi`. Kolum label (apa-apa kolum selain No / Tajuk Hook / Patah / Durasi / Topik Asal / Sasaran — cth Ikon/Fenomena Global, Masalah/Tabiat Boros, Golongan Sasaran) disimpan sebagai `persona` (🎯). Converter: regex heading tidak sensitif huruf + kurungan pilihan; kolum persona dikenal melalui kata kunci persona/sudut/tema/kerjaya/umur/aktiviti/judul/filem.
   - **Format listicle mentor** ("Kompilasi 30 Skrip Listicle 60s Gaya Mentor"): sama macam listicle persona tapi heading `SKRIP 61: Tajuk` (tanpa `#`, nombor topik 61–90 → `no` 1–30), jadual ringkasan `No. | Topik Asal | Tajuk Hook Skrip (Teleprompter) | Sasaran | Perkataan` (Sasaran = "60s", BUKAN persona → tiada medan persona), pemisah `────`. Converter kenal jadual melalui kolum "Tajuk Hook".
   - **Format listicle persona** ("30 KOLEKSI SKRIP VIRAL SHORT" / Listicle): jadual ringkasan `No | Sasaran Persona | Tajuk Hook Skrip 60s | Bil. Patah`, perenggan `SKRIP #NN: TAJUK`, jadual 1×1 meta, perenggan skrip (satu perenggan = satu babak), garis `———` tamat skrip. Tajuk diambil dari jadual ringkasan; persona disimpan sebagai medan `persona` (dipapar 🎯 pada kad, boleh dicari). Converter kesan `SKRIP #NN:` dahulu.
   - **Format tab**: gaya "Title" (`Tab 1`, `Tab 2`) diikuti perenggan.
   - **Format angle** (siri Jual Emas): heading `Skrip NN: Angle Tajuk (...)`, jadual 1×1 meta bermula `⏱`, kemudian jadual 1×1 berisi skrip (satu baris = satu babak). Punchline melekat di ayat akhir `"...sehelai... Kertas!"` — converter pecahkan jadi perenggan `…sehelai...` + `Kertas!` supaya teleprompter besarkan kata terakhir sahaja. Prefix "Angle " dibuang dari tajuk. Jadual awal (penulis/kadar rujukan & ringkasan angle) diabaikan.
   - **Format viral** ("Koleksi 9 Skrip Viral Short 60 Saat"): jadual ringkasan `Skrip N: Tajuk` di awal, heading `SKRIP N: ...`, jadual meta 3 baris, perenggan "🎙️ TEKS SKRIP BERSIH", kemudian jadual 1×1 berisi skrip (satu perenggan = satu babak). Punchline `...bermula dengan... Sabar!` dipecah. `hook: "V.I.R.A.L (Jenny Hoyos)"`.
   Converter auto-kesan (ada "Skrip NN: Angle" → angle; ada jadual → batch; tiada → tab).
2. Jana blok:
   ```bash
   pip install python-docx
   python tools/docx_ke_data.py "fail.docx" --siri Script-08 --mula 193 > /tmp/blok.txt
   # gabung beberapa fail dalam satu siri + paksa topik:
   python tools/docx_ke_data.py b1.docx --siri Script-08 --mula 193 --no-mula 1  --topik "X" >> /tmp/blok.txt
   python tools/docx_ke_data.py b2.docx --siri Script-08 --mula 203 --no-mula 11 --topik "X" >> /tmp/blok.txt
   ```
   Semak juga setiap skrip: perenggan terakhir mesti punchline pendek (cth `Kertas!`).
   Output berakhir dengan koma — tampal sebelum `];` penutup ARRAY `skrip` dalam `src/data.js` (bukan selepas `namaSiri`) (buang koma terakhir sebelum `]` atau biar; JS terima trailing comma).
3. **Semak topik yang diteka** — converter guna kata kunci (tajuk dulu, kemudian isi) dan kadang tersasar (cth skrip "Bank Pusat Borong Emas" jatuh ke Public Gold & GAP sedangkan patut Kenapa Emas). Senaraikan `siri no topik tajuk` dan betulkan yang salah dengan tangan. Kali lepas ~14/150 perlu dibetulkan.
4. Sahkan:
   ```bash
   node -e "import('./src/data.js').then(({skrip})=>{const ids=skrip.map(s=>s.id);console.log(skrip.length, new Set(ids).size===ids.length?'id unik':'ID BERGANDA')})"
   npm run build
   ```
   Jumlah skrip setiap siri = jumlah dalam docx (biasanya 30).
5. Commit + push ke branch repo → Actions auto-deploy (~40s). Semak run berjaya (GitHub MCP `actions_list list_workflow_runs`). github.io disekat oleh proxy sandbox — jangan cuba curl; percaya status Actions.

## 4. Ciri UI (jangan pecahkan bila ubah)

- **Carian GLOBAL (25 Okt 2026, permintaan Taufik):** bila kotak carian ada teks, `senaraiPenuh` cari dalam SEMUA skrip (semua tab + Archive), abaikan tab/siri/topik aktif; status belum/dah rakam masih terpakai. Chip siri & topik disembunyikan semasa mencari, diganti nota "🔎 Mencari dalam semua tab + Archive" + butang "✕ Kosongkan carian". Klik mana-mana tab = kosongkan carian. Placeholder: "Cari semua N skrip…". Label kad (`Siri · NN`) beritahu skrip itu dari tab mana. Jangan kembalikan carian per-tab.

- **Butang 🖼️ Copy Prompt Thumbnail** (bawah butang Sticker): salin `PROMPT_THUMBNAIL` (src/prompt.js) dengan `{TAJUK}` diganti TAJUK skrip kad tu. Versi semasa (13 Okt 2026, verbatim dari Taufik): "GENERIC SOCIAL MEDIA THUMBNAIL PROMPT — FULL COLOUR VIRAL EDITION" — 9:16 1080×1920, headline besar atas/tengah-kiri, subjek lelaki foto realistik bawah-kanan, background PENUH WARNA ikut topik, palet ikut tajuk, frame putih premium. Perlukan 2 gambar dilampirkan: thumbnail contoh (DESIGN reference) + selfie (IDENTITY reference). Slot tajuk di seksyen 9: `TITLE: {TAJUK}` (asal `[INSERT YOUR TITLE HERE]`). Tajuk contoh yang Taufik tampal di hujung ("5 Kesilapan Bila Tiba-Tiba Dapat Duit Terpijak") DIBUANG supaya setiap kad hanya ada SATU tajuk. Tukar template → ganti teks antara backtick, kekal `{TAJUK}` tepat sekali.
- **Butang 🎨 Copy Prompt Image (Sticker)** (bawah Salin/Dah rakam): salin `PROMPT_STIKER` dari `src/prompt.js` (template "Generic AI Chibi Sticker Pack Generator — 9 Stickers (MINIMALIST FLAT DESIGN)" — versi flat 2D yang Taufik beri 11 Okt 2026, ganti versi 3D asal; verbatim kecuali rujukan "[image_6.png]" dibuang) dengan `{SKRIP}` diganti `teksPenuh(s)` (tajuk + skrip, slot harga dah diisi). Ganti guna fungsi (`replace("{SKRIP}", () => ...)`) supaya `$` dalam skrip selamat. Tukar template → edit `src/prompt.js` sahaja, jangan buang `{SKRIP}`.

- **Tajuk masuk dalam skrip (Salin & Baca skrip penuh):** `teksPenuh(s) = tajuk + "\n" + teks` — tajuk di baris pertama, TERUS diikuti perenggan pertama (satu newline, bukan baris kosong), kemudian babak dipisah baris kosong macam biasa. Ini dibuat dalam App.jsx, BUKAN dalam data.js — jangan tambah tajuk ke `teks` dalam data (nanti berganda). Teleprompter kekal baca `teks` sahaja (tanpa tajuk) kecuali Taufik minta.

- **Tab utama** (`TABS = [...tabUtama, "Archive"]`): butang besar bawah header, tab aktif disimpan localStorage key `tab`. Tukar tab reset siri/topik. Carian, chip topik, cadangan hari ni, kiraan dah rakam — semua dalam skop tab aktif. Chip siri hanya keluar bila tab ada >1 siri (Archive). Link `#skrip-<id>` auto pindah ke tab skrip tu.
- **Chip siri & topik BALUT ke bawah (scroll menegak) di semua saiz skrin** — Taufik TAK mahu chip swipe mendatar. Jangan tambah `flex-wrap: nowrap`/`overflow-x` pada `.chips`.

- **Slot harga buyback:** teks boleh ada `{harga999}` dan `{harga916}` (cth `emas 999 dibeli RM{harga999} segram`). App ganti dengan harga semasa di mana-mana — kad, Salin, teleprompter, carian. Kotak "💰 Harga buyback hari ni" (input 999 & 916 + tarikh dikemaskini) keluar bila senarai ditapis (siri/topik/carian) dan ada skrip bertanda harga. Nilai disimpan `localStorage` key `harga`; lalai dalam `export const hargaLalai` di hujung `data.js` (tukar lalai di sana kalau nak semua peranti dapat harga baru). **Batch Jual Emas baru: selepas jana blok, tukar harga RM999/916 yang tertulis (cth `RM542`, `RM497`) kepada `RM{harga999}` / `RM{harga916}`** — semak dengan grep, pastikan hanya nombor buyback yang ditukar.

- **Cari:** semua kata mesti ada (AND) merentas `siri · no`, tajuk, teks, tags, topik, hook. `script-03 07` cari terus nombor. Klik `#tag` = cari tag tu.
- **Chip siri** (border putus-putus) + **chip topik**; kiraan topik ikut siri dipilih. Chip balut ke baris baru (bukan swipe).
- **Checkbox "Belum rakam sahaja" / "Dah rakam sahaja"** — saling eksklusif (state `status`: semua|belum|dah). Kiraan kanan `x / N dah rakam (Script-NN)` ikut siri+topik semasa.
- **Kad:** label `Script-NN · 01`, durasi `~59s · 163 patah` (165 patah/minit), badge topik, 🎣 gaya hook, hook italic (perenggan pertama), tags, "Baca skrip penuh", butang 🎥 Rakam Video, 📋 Salin, ✓ Dah rakam.
- **Cadangan hari ni:** 1 skrip deterministik ikut tarikh, utamakan belum rakam.
- **Dah rakam** disimpan `localStorage` key `dahRakam` (per pelayar/peranti).
- **Pagination:** 30 kad + "Tunjuk lagi".
- **Link terus:** `#skrip-<id>` buka teleprompter.

### Teleprompter = PERAKAM VIDEO (Nov 2026, kehendak Taufik)
> **Status 25 Nov 2026: DISAHKAN BERFUNGSI oleh Taufik di iPhone** — rakam 1080×1920, enjin MP4 bersih (WebCodecs/Mediabunny), video tak lag lagi di CapCut, green screen ok. **Taufik SENTIASA guna Google Chrome di iPhone** (Chrome iOS = enjin WebKit macam Safari; baris info/panel hasil tunjuk enjin). Uji & reka untuk Chrome iOS dahulu; jangan cadang tukar ke Safari melainkan untuk diagnosis. Bar bawah Chrome (Ask Gemini / New tab / tabs) makan ruang skrin — kawalan rakam mesti muat di atasnya.
Butang kad `🎥 Rakam Video` buka overlay skrin penuh yang TERUS mod rakam (tiada mod teleprompter biasa, tiada butang 📷).
- **Kamera depan auto-buka** (`getUserMedia` `facingMode: "user"`, `width 1920 / height 1080` ideal — iPhone portrait bagi 1080×1920, 30fps). Preview `<video>` dicermin (scaleX -1) sebagai latar; teks atas gradient gelap, padding atas 18vh + garis mata 18% (dekat lensa supaya mata nampak pandang kamera). Baris info: `Kamera WxH → Rakam 1080×1920 HD`.
- **● = terus rakam + skrip scroll dari awal, TANPA kiraan 3-2-1.** ■ = stop. Auto-stop 1.5s selepas skrip tamat. Tap teks semasa rakam = pause/sambung scroll sahaja (rakaman jalan terus). ⟲ dikunci semasa rakam. Badge `● REC m:ss`.
- **Video TikTok 9:16 HD:** frame kamera dilukis ke `<canvas>` 1080×1920 (potong tengah, TAK dicermin) → `canvas.captureStream(30)` + trek audio → `MediaRecorder` 10 Mbps video / 160 kbps audio. mimeType pilih pertama disokong: mp4 (avc1/mp4a) → webm. iPhone Safari = MP4.
- **Suara:** `echoCancellation:false, noiseSuppression:false` (Taufik suka — bersih, tak tenggelam), `autoGainControl:true`, 48 kHz mono. Mic pelayar lebih perlahan dari app kamera → Web Audio: `GANDAAN_SUARA` 2.5 → compressor (-20dB, 4:1) → limiter (-2dB, 20:1) → `MediaStreamDestination`. AudioContext dicipta dalam handler klik ● (iOS perlukan gesture). Nak ubah kuat suara → tukar `GANDAAN_SUARA`.
- **Hasil:** panel preview + `⬇ Simpan / Share` (`navigator.share({files})` → iPhone "Save Video" ke Gallery; fallback `<a download>`), `⟲ Rakam semula`. Video TAK auto-simpan.
- Kamera gagal/ditolak → mesej + "Cuba lagi"; butang utama jadi ▶ (scroll sahaja).
- **Teks:** saiz lalai 18 (`saizKamera`), rata kiri, A−/A+ langkah 2 (min 18). Laju px/s = `laju × 0.15 × saiz` (laju lalai 5). Tetapan disimpan localStorage key `prompter2` (tukar nama key bila lalai baru mesti berkuat kuasa untuk pengguna sedia ada). Mod cermin teks (⇋) & teks tengah (≡) masih ada.
- Enjin scroll rAF dengan posisi pecahan (`posRef`), ikut semula `scrollTop` jika user tarik manual (>3px). Wake Lock (diminta semula bila tab visible). Perenggan terakhir = punchline emas besar.
- Kekunci / remote Bluetooth: Space/Enter = rakam/stop (atau main bila tiada kamera), ↑↓ laju, PageUp/PageDown & ←→ lompat 30%, +/- saiz, M cermin, R ulang, Esc tutup.
- **Green screen (24 Nov 2026):** pil `🟩 Green screen ON/OFF` dalam skrin rakam → `src/greenscreen.js`: MediaPipe `ImageSegmenter` (selfie_segmenter float16, `@mediapipe/tasks-vision@0.10.35` dimuat dinamik → chunk asing) jalan DALAM phone (GPU, fallback CPU). Fail dihos sendiri di `public/mediapipe/` (`selfie_segmenter.tflite` ~250KB dari storage.googleapis.com/mediapipe-models/image_segmenter/selfie_segmenter/float16/latest/, `vision_wasm_internal.js/.wasm` ~11MB disalin dari `node_modules/@mediapipe/tasks-vision/wasm/` — TAK masuk dalam .skill sebab besar; salin semula untuk projek baru). Topeng 288×512 (ambang conf 0.35–0.65) dibesarkan licin; latar = `#00FF00` (untuk chroma key CapCut) atau gambar studio; garis putih = topeng dianjak 16 arah (tebal `gsTebal` lalai 16, 6–48) diwarna putih. Gelung rAF SENTIASA lukis ke `<canvas>` 1080×1920 bila kamera sedia — canvas ni preview (bila GS on, atas `<video>`) DAN sumber `captureStream(30)` rakaman. Gambar studio: pilih dari Gallery → dipotong tengah jadi JPEG 1080×1920 → localStorage `gsGambar` (per peranti) & jadi lalai (`gsLatar: "gambar"`). Tetapan `gs, gsLatar, gsGaris, gsTebal` dalam `prompter2`. **Latar lalai = gambar studio Taufik** `public/latar/studio-navy.jpg` (25 Nov 2026: dinding navy, aksen emas, pokok, meja — dijana Taufik ikut prompt "variasi B navy + emas" supaya serasi lampu putih & garis putih; gambar bilik podcast warm sebelum ni ditolak "tak cantik"; tukar nama fail bila ganti supaya cache pelayar tak guna gambar lama; 1080×1920; TAK dalam .skill — projek baru letak gambar sendiri atau guna hijau). `gsLatar` lalai "gambar" (migrasi sekali `gsV2`). Gambar dari Gallery (localStorage `gsGambar`) mengatasi studio lalai; butang `↺ Studio asal` buang gambar sendiri & kembali ke studio-navy.jpg. Uji: `--use-file-for-fake-video-capture=<y4m orang>` (ffmpeg dari jpg potret), semak piksel sudut = 0,255,0.
- **25 Nov 2026 (Taufik):** latar green screen LALAI = **hijau** (`gsLatar: "hijau"`; studio navy masih pilihan "Studio"). Laju lalai 4 (langkah ±0.5, min 0.5). Migrasi sekali `gsV3` (hijau + laju 5→4). **Seret teks semasa rakam:** jari/tetikus pada teks (`onTouchStart/onMouseDown`) → `pegangRef` hentikan auto-scroll supaya boleh seret ke atas/bawah lancar; 400ms selepas lepas (tunggu momentum) scroll sambung dari kedudukan baru. Rakaman TAK terhenti. Tap teks semasa rakam = tiada kesan (dulu pause scroll — Taufik tak mahu terpause).
- **25 Nov 2026 — lag di CapCut & saiz fail:** punca lag = kadar frame berubah-ubah (VFR) kerana gelung lukis ikut rAF (iPhone 60/120Hz) + green screen berat → CapCut tukar ke CFR, jadi tersekat. Penyelesaian: gelung lukis dikunci **30fps tetap** (`FPS`, lukis hanya bila ≥ ~33ms sejak frame lepas), `captureStream(FPS)`; AI green screen adaptif — jalan setiap 1/2/3 frame ikut purata masa segmentasi (>12ms → 2, >24ms → 3) guna topeng terakhir, video tetap 30fps. Bitrate **6 Mbps video + 128 kbps audio** (≈46 MB/minit → 100 s ≈ 77 MB, sasaran Taufik < 100 MB). Panel hasil papar saiz MB. Semak dengan `ffprobe -count_frames` (biasa: 300 frame/10 s). Chromium headless tiada H.264 → keluar VP9; iPhone Safari = H.264.
- **25 Nov 2026 — enjin rakam MP4 bersih (lag CapCut masih berlaku selepas kunci 30fps):** punca sebenar = MediaRecorder Safari keluarkan MP4 BERFRAGMEN (moof) + cop masa frame tak sekata. Kini `src/perakam.js` guna WebCodecs melalui **Mediabunny** (`mediabunny@1.65.0`, import dinamik): `Output` + `Mp4OutputFormat({fastStart:'in-memory'})` + `BufferTarget`; `CanvasSource(canvas, {codec, bitrate: 6e6, keyFrameInterval: 1})` dengan `frameRate: 30`; audio dikuatkan → `MediaStreamAudioTrackSource`. Gelung lukis 30fps panggil `perakam.tick(now)` yang isi SETIAP slot 1/30 s hingga masa kini (frame terlepas = frame semasa diulang → CFR tepat & A/V selari; tertunda >45 → langkau). Codec pilih `avc`→`vp9`, `aac`→`opus` (`getFirstEncodable*Codec`); tiada WebCodecs → sandaran MediaRecorder lama. Selepas ■ papar "Menyiapkan video…" sementara `finalize()`. Baris info papar enjin, cth `MP4 bersih H.264/AAC 30fps` atau `MediaRecorder (sandaran)` — minta Taufik baca baris ni bila lapor masalah. Semakan ffprobe: 302 frame/10 s, 0 jarak frame luar 1/30, moov sebelum mdat, tiada moof.
- **25 Nov 2026 — screenshot iPhone (Chrome iOS):** badan nampak separuh lut sinar (hijau tembus muka) dalam cahaya malap → ambang topeng ditukar `(conf-0.2)/0.25` (≥0.45 = penuh) + lembut temporal 70/30 dengan frame lepas. Baris info enjin disembunyikan semasa rakam, jadi enjin kini dipapar juga dalam panel hasil ("Enjin: …").
- **2 Des 2026 — rakam di PC (Chrome desktop):** `PC = !matchMedia('(pointer: coarse)')` → kamera minta 3840×2160 ideal (webcam 4K beri potongan 9:16 tajam; phone kekal 1920×1080). Baris info tunjuk saiz potongan sebenar & amaran "(potongan W×H dibesarkan — kurang tajam)" bila < 90% 1920 (webcam 1080p biasa → 608×1080). `imageSmoothingQuality = "high"` pada canvas. Skrin lebar (`min-aspect-ratio: 3/4`): preview dalam bingkai 9:16 di tengah (sama macam hasil rakaman), teks max-width 640px dekat webcam.
- **PC tak clear (webcam 2K Taufik):** Chrome kadang beri resolusi bawah kemampuan webcam → selepas getUserMedia, PC baca `track.getCapabilities()` & `applyConstraints` ke width/height maksimum dengan `frameRate {min:24, ideal:30}` (fallback tanpa min). Info kini: `Kamera WxH NNfps (maks webcam WxH) → …`. Pil `🎞 Kualiti: Standard (~46MB/min)` / `Tinggi (~90MB/min)` = 6 vs 12 Mbps (`tetapan.kualiti`). Bitrate ialah had VBR — kandungan ringkas (fake device) guna jauh kurang, jadi tak boleh disahkan dalam ujian.
- **2 Des 2026 — PC Taufik: `Kamera 2560×1440 30fps`** (webcam 2K, guna penuh). Skrin lebar: SELURUH `.tp.tp-kamera` jadi lajur 9:16 di tengah (`width: min(100%, 56.25vh)`), luar lajur PUTIH via `box-shadow: 0 0 0 100vmax #fff` (Taufik tak mahu hitam). **🔍 Zum keluar** (pil kitar 100→90→80→70%, `tetapan.zum`): kawasan kamera = lebar penuh × tinggi zum·1920 berlabuh di bawah; potongan kamera lebih lebar (`potong(vw,vh, OUT_W/Hd)`) → orang nampak lebih jauh DAN lebih tajam (80% dari 2560×1440 = potongan 1012×1440 hampir 1:1). Ruang atas = latar green screen, atau tanpa GS = salinan kabur (`ctx.filter blur(40px)`). Canvas preview dipapar bila GS on ATAU zum < 1.
- **Uji (Playwright):** `--use-fake-ui-for-media-stream --use-fake-device-for-media-stream` + context `permissions:['camera','microphone']`; semak `.tp-hasil-video` videoWidth×videoHeight = 1080×1920. Uji kuat suara dengan `--use-file-for-fake-audio-capture=<wav perlahan>` + `decodeAudioData` RMS (raw 0.097 → 0.277, peak 0.65 tak clip). Belum pernah diuji automatik di iPhone sebenar — minta Taufik cuba.

## 5. Prinsip teknikal wajib

- JANGAN guna `toLocaleDateString('ms-MY')` — skrin putih di Safari. Guna `tarikhMelayu()` manual.
- SEMUA akses `localStorage` dalam try/catch (`muat`/`simpan` di util.js).
- Clipboard: `navigator.clipboard` bila secure context, fallback textarea + execCommand.
- `vite.config.js` mesti `base: './'`.
- Dalam `teks` template literal, escape `` ` `` dan `${` (converter dah buat).
- Uji di viewport 390×844 dengan Playwright (`executablePath` Chromium di `/opt/pw-browsers/chromium-*/chrome-linux*/chrome`, jangan `playwright install`); pastikan `scrollWidth` = 390 (tiada scroll mendatar) dan tiada `pageerror`.
- Selepas container reset, `node_modules` scratchpad hilang: tulis skrip ujian sebagai `.cjs` dengan `require('playwright')` (global) dan `chromium.launch()` tanpa executablePath; jalankan `npm ci` dalam repo dulu.
- Jangan `pkill -f "vite preview"` — ia boleh bunuh shell sendiri. Guna port baru.

## 6. Bina vault baru dari awal (projek / repo lain)

`reference/` = salinan PENUH kod semasa (24 Nov 2026) yang dah diuji build + rakam. Langkah:

1. Salin semua isi `reference/` ke root repo baru, kemudian:
   - `gitignore.txt` → `.gitignore`
   - `src/data.sample.js` → `src/data.js` (2 skrip contoh, `tabUtama = ["Script-01","Script-02"]`)
   - `tools/docx_ke_data.py` (docx → blok data.js, auto-kesan format) & `tools/catchy_ke_data.py` ikut serta.
2. `.github/workflows/deploy.yml`: tukar senarai `branches` kepada branch repo baru (biasanya `main`).
3. Jenama: tukar `<title>` + favicon dalam `index.html`, nama/tagline header dalam `src/App.jsx` (cari "Vault Skrip"), warna dalam `:root` `src/index.css` (`--emas`, `--bg`).
4. Ciri khusus Taufik yang boleh dibuang jika projek lain tak perlu: kotak harga buyback (`hargaLalai`, slot `{harga999}`), butang prompt Sticker/Thumbnail (`src/prompt.js` + butang dalam App.jsx). Teleprompter perakam TAK bergantung pada mana-mana ini.
5. `npm install && npm run build`, uji Playwright (§4, §5).
6. Push → repo Settings → Pages → Source: **GitHub Actions** → re-run workflow jika run pertama gagal.
7. URL: `https://<user>.github.io/<repo>/`. Kamera perlukan HTTPS — GitHub Pages dah HTTPS.
8. Isi skrip: ikut §3 (docx) atau tulis terus dalam `src/data.js` ikut format §2.

## 7. Masalah biasa

| Masalah | Punca / penyelesaian |
|---|---|
| Deploy pertama gagal | Pages belum set ke "GitHub Actions". Set, kemudian re-run workflow. |
| Run lama "cancelled" | `concurrency: pages` batalkan run lama bila push baru — normal, semak run terkini. |
| Deploy ditolak environment | Environment `github-pages` hanya benarkan branch default. Push ke branch default atau tambah branch dalam Settings → Environments. |
| Skrin putih | Error JS: koma hilang dalam data.js, backtick tak di-escape, atau locale API. Jalankan `npm run build` + node import data.js. |
| Harga dalam skrip basi | Skrip Jual Emas guna slot `{harga999}`/`{harga916}`; Taufik isi harga dalam kotak harga di app. Kalau ada skrip baru yang masih tulis harga tetap, tukar ke slot. |
| Tanda dah rakam hilang | localStorage per peranti — tukar phone/clear cache = hilang. Beritahu Taufik; sync antara peranti perlukan backend. |
