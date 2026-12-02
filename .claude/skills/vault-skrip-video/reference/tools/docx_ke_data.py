"""
Tukar fail .docx skrip jadi blok JS yang boleh ditampal terus dalam src/data.js.

Sokong 3 format:
  A) Setiap skrip bermula dengan heading gaya "Title" (cth "Tab 1", "Tab 2")
  B) Format batch "SKRIP 01: TAJUK" + senarai "Skrip 01: Tajuk [Punchline: X]"
     + jadual (Anggaran Masa | Gaya Hook | Punchline)
  C) Format angle: heading "Skrip 01: Angle Tajuk (...)" + jadual 1x1 meta (⏱ ...)
     + jadual 1x1 berisi isi skrip (satu baris = satu babak, punchline "... Kata!")

Guna:
    pip install python-docx
    python tools/docx_ke_data.py Batch_6.docx --siri Script-07 --mula 163 >> blok.txt

--siri  = nama siri (dipapar dalam app + boleh tapis)
--mula  = id global pertama (ambil id terbesar dalam data.js + 1)
Topik & tags diteka automatik ikut kata kunci. Semak & betulkan kalau perlu.
"""
import argparse, json, re
import docx

# ---------- Teka topik (ikut tajuk dulu, kemudian isi) ----------
TOPIK = [
    ("Penipuan & Keselamatan", ["palsu", "curi", "penipuan", "sindiket", "scam", "ponzi", "skim", "tidak dikenali",
                                "sijil makmal", "lokap", "genneva", "silver luar negara", "cop 916", "tulen"]),
    ("Barang Kemas", ["barang kemas", "pg jewel", "rantai", "perhiasan"]),
    ("Zakat & Syariah", ["zakat", "faraid", "pusaka", "warisan", "syariah", "haji", "maskahwin", "muamalat",
                         "amal jariah", "masjid", "ar-rahnu", "pajak", "dinar"]),
    ("Bisnes & Dealer", ["dealer", "bisnes", "pgbo", "g100", "refer", "seminar", "prospek", "guru emas",
                         "pengasas", "founder", "mentor", "peniaga", "durian"]),
    ("Keluarga", ["anak", "isteri", "suami", "kahwin", "perkahwinan", "wanita", "ibu tunggal", "bujang",
                  "adik-beradik", "keluarga", "duit raya", "junior"]),
    ("Kewangan Peribadi", ["hutang", "gaji", "bonus", "menabung", "bocor", "kwsp", "kad kredit", "bnpl",
                           "kecemasan", "belanja", "ego", "alasan", "tabiat", "habits", "mindset", "kopi",
                           "buku kewangan", "keyakinan", "mengeluh", "kemewahan", "asb", "penjawat awam",
                           "profesional", "pinjam", "rm100,000", "kesempitan", "kaya"]),
    ("Public Gold & GAP", ["gap", "public gold", "kilang", "trx", "git", "beli balik", "epp", "auto-debit"]),
    ("Strategi Emas", ["strategi", "dca", "harga emas", "graf", "jual", "fomo", "saiz", "kesilapan", "day trading",
                       "matlamat", "100 gram", "1 gram", "monitor", "hartanah", "saham", "rumah", "formula", "asas"]),
    ("Kenapa Emas", ["inflasi", "1971", "krisis", "mata wang", "ringgit", "sejarah", "perang", "bank pusat",
                     "gawat", "darurat", "siber", "internet", "nilai", "insurans", "cukai", "tunai", "duit kertas"]),
]

# Kata kunci untuk tags (cari dalam tajuk + isi)
TAGS = ["gap", "pg jewel", "barang kemas", "susut nilai", "inflasi", "zakat", "ar-rahnu", "pajak", "hutang",
        "kad kredit", "bnpl", "gaji", "bonus", "kwsp", "asb", "tabung haji", "haji", "hartanah", "rumah",
        "saham", "dinar", "1971", "krisis", "perang", "ringgit", "penipuan", "palsu", "scam", "skim", "916",
        "999", "dealer", "bisnes", "g100", "anak", "wanita", "isteri", "kahwin", "pusaka", "faraid",
        "kecemasan", "auto-debit", "epp", "dca", "fomo", "psikologi", "disiplin", "sejarah", "kilang",
        "beli balik", "cukai", "syariah", "sedekah", "masjid", "ibu tunggal", "bujang", "pelajar", "ptptn",
        "durian", "robert kiyosaki", "azizi ali", "seminar", "inflasi makanan", "emas digital",
        "resit", "patah", "jenama lain", "hujung minggu", "cawangan", "spread", "tunai", "menara kl"]


def teka_topik(tajuk, teks):
    t, x = tajuk.lower(), teks.lower()
    for sumber in (t, x):
        skor = [(sum(sumber.count(k) for k in kk), nama) for nama, kk in TOPIK]
        terbaik = max(skor, key=lambda s: s[0])
        if terbaik[0] > 0:
            return terbaik[1]
    return "Kenapa Emas"


def teka_tags(tajuk, teks, topik):
    hay = (tajuk + " " + teks).lower()
    tags = [k for k in TAGS if re.search(r"(?<![\w-])" + re.escape(k) + r"(?![\w-])", hay)]
    return tags[:8]


def teks_para(el):
    return "".join(x.text or "" for x in el.iter() if x.tag.endswith("}t")).strip()


def baca_batch(d):
    """Format B: SKRIP NN heading + jadual meta."""
    tajuk_senarai = {}
    for p in d.paragraphs:
        m = re.match(r"Skrip (\d+): (.*?)\s*\[Punchline: (.*?)\]\s*$", p.text.strip())
        if m:
            tajuk_senarai[int(m.group(1))] = m.group(2)
    jadual = iter(d.tables)
    skrip, semasa = [], None
    for el in d.element.body.iterchildren():
        tag = el.tag.split("}")[1]
        if tag == "p":
            txt = teks_para(el)
            m = re.match(r"SKRIP (\d+):\s*(.*)", txt)
            if m:
                n = int(m.group(1))
                semasa = {"tajuk": tajuk_senarai.get(n, m.group(2).title()), "p": [], "hook": ""}
                skrip.append(semasa)
            elif semasa is not None and txt:
                semasa["p"].append(txt.replace("★", "").strip())
        elif tag == "tbl" and semasa is not None:
            sel = [c.text for c in next(jadual).rows[0].cells]
            if len(sel) > 1 and "\n" in sel[1]:
                semasa["hook"] = sel[1].split("\n", 1)[1].strip()
    return skrip


def pisah_punchline(p):
    """'Nilai emas pada sehelai... Kertas!' -> ['Nilai emas pada sehelai...', 'Kertas!']"""
    if not p:
        return p
    m = re.match(r"^(.*\.\.\.)\s*([^.]{1,40}!)$", p[-1])
    return p[:-1] + [m.group(1), m.group(2)] if m else p


def baca_angle(d):
    """Format C: heading 'Skrip NN: Angle ...' + jadual meta + jadual isi."""
    jadual = iter(d.tables)
    skrip, semasa = [], None
    for el in d.element.body.iterchildren():
        tag = el.tag.split("}")[1]
        if tag == "p":
            m = re.match(r"Skrip (\d+):\s*(?:Angle\s+)?(.*)", teks_para(el))
            if m:
                semasa = {"tajuk": m.group(2).strip(), "p": [], "hook": ""}
                skrip.append(semasa)
        elif tag == "tbl":
            t = next(jadual)
            if semasa is None or len(t.rows) != 1 or len(t.columns) != 1:
                continue
            isi = t.rows[0].cells[0].text.strip()
            if isi.startswith("⏱") or semasa["p"]:
                continue
            semasa["p"] = pisah_punchline([x.strip() for x in isi.split("\n") if x.strip()])
    return skrip


def baca_viral(d):
    """Format D: 'Koleksi 9 Skrip Viral Short' — jadual ringkasan, heading SKRIP NN, jadual meta 3 baris,
    kemudian jadual 1x1 berisi teks skrip (satu perenggan = satu babak)."""
    jadual = list(d.tables)
    tajuk_senarai = {}
    for r in jadual[0].rows[1:]:
        m = re.match(r"Skrip (\d+):\s*(.*)", r.cells[0].text.strip())
        if m:
            tajuk_senarai[int(m.group(1))] = m.group(2).strip()
    jadual = iter(jadual)
    skrip, semasa = [], None
    for el in d.element.body.iterchildren():
        tag = el.tag.split("}")[1]
        if tag == "p":
            m = re.match(r"SKRIP (\d+):\s*(.*)", teks_para(el))
            if m:
                n = int(m.group(1))
                semasa = {"tajuk": tajuk_senarai.get(n, m.group(2).title()), "p": [],
                          "hook": "V.I.R.A.L (Jenny Hoyos)"}
                skrip.append(semasa)
        elif tag == "tbl":
            t = next(jadual)
            if semasa is None or len(t.rows) != 1 or len(t.columns) != 1 or semasa["p"]:
                continue
            semasa["p"] = pisah_punchline([p.text.strip() for p in t.rows[0].cells[0].paragraphs if p.text.strip()])
    return skrip


def baca_listicle(d):
    """Format listicle: jadual ringkasan (No | ... | Tajuk Hook ... | ...), perenggan
    'SKRIP #NN: TAJUK' atau 'SKRIP 61: Tajuk', jadual 1x1 meta, perenggan skrip,
    garis '———' / '────' = tamat skrip. Persona diambil dari kolum 'Persona'/'Sudut' (jika ada)."""
    tajuk, persona = {}, {}
    for t in d.tables:
        kepala = [c.text.strip().lower() for c in t.rows[0].cells]
        if len(kepala) < 3 or not kepala[0].startswith("no"):
            continue
        i_tajuk = next((i for i, k in enumerate(kepala) if "tajuk" in k), None)
        # Kolum "persona" = kolum label pertama selain No / Tajuk Hook / Patah / Durasi
        # (cth Persona, Kerjaya, Peringkat Umur, Judul Filem, Ikon / Fenomena Global, Golongan Sasaran)
        BUKAN = ("tajuk", "patah", "perkataan", "durasi", "topik asal")
        i_persona = next((i for i, k in enumerate(kepala)
                          if i > 0 and k != "sasaran" and not any(x in k for x in BUKAN)), None)
        if i_tajuk is None:
            continue
        for r in t.rows[1:]:
            c = [x.text.strip() for x in r.cells]
            m = re.match(r"#?(\d+)", c[0])
            if m:
                tajuk[int(m.group(1))] = c[i_tajuk]
                if i_persona is not None:
                    persona[int(m.group(1))] = c[i_persona]
    skrip, semasa = [], None
    for el in d.element.body.iterchildren():
        if el.tag.split("}")[1] != "p":
            continue
        txt = teks_para(el)
        m = re.match(r"SKRIP #?(\d+)\s*(?:\[[^\]]*\])?\s*:\s*(.*)", txt, re.I)
        if m:
            n = int(m.group(1))
            h = m.group(2).strip()
            # Heading huruf biasa = tajuk bersih; heading HURUF BESAR (format lama) -> guna jadual indeks
            semasa = {"tajuk": h if (h and h != h.upper()) else tajuk.get(n, h.title()), "p": [], "hook": "",
                      "persona": persona.get(n, "")}
            skrip.append(semasa)
        elif semasa is not None and txt and not re.fullmatch(r"[—─\-_]{5,}", txt):
            semasa["p"].append(txt)
        elif semasa is not None and txt:
            semasa = None   # garis pemisah = tamat skrip
    return skrip


def baca_kisah(d):
    """Format Kisah Benar: 'SKRIP VIDEO #NN | LOKASI (TAHUN) | PRINSIP MENTOR: X', baris tajuk,
    'Sumber Fakta: ...', jadual 1x1 hook (huruf besar), perenggan skrip, jadual 'Kapsyen / Sign-Off' = tamat."""
    from docx.table import Table
    from docx.text.paragraph import Paragraph
    skrip, s, tahap = [], None, None
    for el in d.element.body.iterchildren():
        if el.tag.endswith("}p"):
            t = Paragraph(el, d).text.strip()
            if not t:
                continue
            m = re.match(r"SKRIP VIDEO #(\d+)[^|]*\|\s*(.*?)\s*\|\s*PRINSIP MENTOR:\s*(.*)", t)
            if m:
                s = {"tajuk": "", "p": [], "persona": f"{m[2]} · {m[3].strip()}", "hook": ""}
                skrip.append(s); tahap = "tajuk"
            elif s is None or tahap is None:
                continue
            elif tahap == "tajuk":
                s["tajuk"] = t; tahap = "sumber"
            elif not t.startswith("Sumber Fakta"):
                s["p"].append(t)
            else:
                tahap = "hook"
        elif el.tag.endswith("}tbl") and s is not None and tahap is not None:
            tb = Table(el, d)
            txt = tb.cell(0, 0).text.strip() if len(tb.rows) == 1 and len(tb.columns) == 1 else ""
            if txt.startswith("Kapsyen"):
                tahap = None
            elif tahap == "hook" and txt:
                s["hook"] = " ".join(txt.split()); tahap = "teks"
    return skrip


def baca_loop(d):
    """Format Loop: jadual indeks 'NN. Tajuk' (2 kolum), jadual 1x1 'SKRIP NN. TAJUK HURUF BESAR',
    jadual 1x1 berisi skrip (satu baris = satu perenggan), perenggan sign-off (diabaikan)."""
    tajuk = {}
    for t in d.tables:
        if len(t.columns) == 2 and len(t.rows) > 3:
            for row in t.rows:
                for c in row.cells:
                    m = re.match(r"(\d+)\.\s*(.+)", c.text.strip())
                    if m:
                        tajuk[int(m[1])] = m[2].strip()
    skrip, n = [], None
    for t in d.tables:
        if len(t.rows) != 1 or len(t.columns) != 1:
            continue
        txt = t.cell(0, 0).text.strip()
        m = re.match(r"SKRIP\s+(\d+)\.\s*(.+)", txt)
        if m:
            n = int(m[1])
            skrip.append({"tajuk": tajuk.get(n, m[2].strip().title()), "p": [], "hook": ""})
        elif n is not None and skrip and not skrip[-1]["p"]:
            skrip[-1]["p"] = [l.strip() for l in txt.split("\n") if l.strip()]
    return skrip


def baca_perenggan(d):
    """Format perenggan biasa TANPA jadual: heading 'Skrip NN: Tajuk', kemudian satu baris = satu
    perenggan sehingga heading seterusnya (cth '30 Skrip Emas 60 Saat Paint-a-Scene / Set N Mentor')."""
    skrip = []
    for p in d.paragraphs:
        t = p.text.strip()
        if not t:
            continue
        m = re.match(r"Skrip\s+#?(\d+)\s*:\s*(.+)", t, re.I)
        if m:
            skrip.append({"tajuk": m[2].strip(), "p": [], "hook": ""})
        elif skrip:
            skrip[-1]["p"].append(t)
    return skrip


def kesan_format(d):
    if not d.tables and any(re.match(r"Skrip\s+#?\d+\s*:", p.text.strip(), re.I) for p in d.paragraphs):
        return baca_perenggan(d)
    if any(len(t.rows) == 1 and len(t.columns) == 1 and re.match(r"SKRIP\s+\d+\.\s", t.cell(0, 0).text.strip()) for t in d.tables):
        return baca_loop(d)
    if any(re.match(r"SKRIP VIDEO #\d+.*PRINSIP MENTOR:", p.text.strip()) for p in d.paragraphs):
        return baca_kisah(d)
    if any(re.match(r"SKRIP #\d+\s*(?:\[[^\]]*\])?\s*:", p.text.strip(), re.I) for p in d.paragraphs) or any(
            "tajuk" in c.text.lower() and "hook" in c.text.lower() for t in d.tables for c in t.rows[0].cells):
        return baca_listicle(d)
    if any("TEKS SKRIP BERSIH" in p.text for p in d.paragraphs):
        return baca_viral(d)
    if any(re.match(r"Skrip \d+:\s*Angle", p.text.strip()) for p in d.paragraphs):
        return baca_angle(d)
    return baca_batch(d) if d.tables else baca_tab(d)


def baca_tab(d):
    """Format A: heading 'Title' setiap skrip."""
    skrip, semasa = [], None
    for p in d.paragraphs:
        t = p.text.strip()
        if p.style.name == "Title":
            semasa = {"tajuk": "", "p": [], "hook": ""}
            skrip.append(semasa)
        elif t and semasa is not None:
            semasa["p"].append(t)
    for s in skrip:
        s["tajuk"] = s["p"][0][:70] if s["p"] else "Tanpa tajuk"
    return skrip


def blok_js(skrip, siri, mula, topik_tetap=None, no_mula=1):
    out = []
    for i, s in enumerate(skrip):
        teks = "\n\n".join(s["p"])
        topik = topik_tetap or teka_topik(s["tajuk"], teks)
        medan = [
            f"    id: {mula + i},",
            f"    siri: {json.dumps(siri)},",
            f"    no: {no_mula + i},",
            f"    topik: {json.dumps(topik, ensure_ascii=False)},",
            f"    tajuk: {json.dumps(s['tajuk'], ensure_ascii=False)},",
            f"    tags: {json.dumps(teka_tags(s['tajuk'], teks, topik), ensure_ascii=False)},",
        ]
        if s.get("persona"):
            medan.append(f"    persona: {json.dumps(s['persona'], ensure_ascii=False)},")
        if s.get("hook"):
            medan.append(f"    hook: {json.dumps(s['hook'], ensure_ascii=False)},")
        medan.append("    teks: `" + teks.replace("\\", "\\\\").replace("`", "\\`").replace("${", "\\${") + "`")
        out.append("  {\n" + "\n".join(medan) + "\n  }")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("fail")
    ap.add_argument("--siri", required=True)
    ap.add_argument("--mula", type=int, default=1)
    ap.add_argument("--no-mula", type=int, default=1, help="nombor pertama dalam siri (bila satu siri gabung beberapa fail)")
    ap.add_argument("--topik", help="paksa semua skrip guna topik ini")
    a = ap.parse_args()
    d = docx.Document(a.fail)
    skrip = kesan_format(d)
    print(",\n".join(blok_js(skrip, a.siri, a.mula, a.topik, a.no_mula)) + ",")
