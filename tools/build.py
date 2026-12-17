#!/usr/bin/env python3
"""Membuat halaman buku soal dari data/soal.json.
Pakai (dari folder repo): python3 tools/build.py"""
import json, html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ilustrasi as IL

D = json.load(open('data/soal.json', encoding='utf-8'))
SB = json.load(open('data/soal_buku.json', encoding='utf-8'))
OS_SITASI = ("Flowers, P., Theopold, K., Langley, R., &amp; Robinson, W. R. (2019). <i>Chemistry 2e</i>. Houston, Texas: OpenStax. "
             "Access for free at https://openstax.org/books/chemistry-2e/pages/1-introduction")
E = html.escape

BUKU = ("Puspaningsih, A. R., Tjahjadarmawan, E., &amp; Krisdianti, N. R. (2021). "
        "<i>Ilmu Pengetahuan Alam untuk SMA Kelas X</i>. Jakarta: Pusat Kurikulum dan Perbukuan, "
        "Badan Penelitian dan Pengembangan dan Perbukuan, Kementerian Pendidikan, Kebudayaan, Riset, dan Teknologi. "
        "Cetakan pertama. ISBN 978-602-244-380-3 (Jilid 1).")
BUKU_PENDEK = "Buku IPA SMA Kelas X (Kemendikbudristek, 2021), Bab 4"
OPENSTAX = ("Flowers, P., Theopold, K., Langley, R., &amp; Robinson, W. R. (2019). <i>Chemistry 2e</i>. Houston, Texas: OpenStax. "
            "Subbab 9.2 “Relating Pressure, Volume, Amount, and Temperature: The Ideal Gas Law”, bagian “Standard Conditions of Temperature and Pressure”. "
            '<a href="https://openstax.org/books/chemistry-2e/pages/9-2-relating-pressure-volume-amount-and-temperature-the-ideal-gas-law">openstax.org</a>. '
            "Lisensi CC BY-NC-SA 4.0.")
BAGIAN = {  # judul subbab persis seperti di buku acuan, dengan halaman
 'lav': ('Hukum Kekekalan Massa (Hukum Lavoisier)', '88–89'),
 'pro': ('Hukum Perbandingan Tetap (Hukum Proust)', '92–93'),
 'dal': ('Hukum Perbandingan Berganda (Hukum Dalton)', '93–95'),
 'gay': ('Hukum Perbandingan Volume (Hukum Gay Lussac)', '95–96'),
}
BAGIAN_KHUSUS = {
 ('lav', 'pembakaran'): ('Aktivitas 4.2 Reaksi Pembakaran Logam” dan “Hukum Kekekalan Massa (Hukum Lavoisier)', '84–89'),
 ('lav', 'massa bertambah'): ('Aktivitas 4.2 Reaksi Pembakaran Logam” dan “Hukum Kekekalan Massa (Hukum Lavoisier)', '84–85, 88–89'),
 ('pro', 'persen massa'): ('Massa atom relatif dan Massa Molekul Relatif” dan “Hukum Perbandingan Tetap (Hukum Proust)', '90–93'),
 ('gay', 'konsep'): ('Bilangan Avogadro dan Jumlah Mol” dan “Hukum Perbandingan Volume (Hukum Gay Lussac)', '82, 95–96'),
 ('gay', 'hipotesis avogadro'): ('Bilangan Avogadro dan Jumlah Mol', '82–83'),
 ('gay', 'jumlah atom'): ('Bilangan Avogadro dan Jumlah Mol', '82–83'),
 ('gay', 'mr'): ('Massa atom relatif dan Massa Molekul Relatif', '90–91'),
 ('gay', 'massa dari mol'): ('Hubungan massa satu mol zat terhadap massa molekul rata-rata relatif', '91–92'),
 ('gay', 'mol dari massa'): ('Hubungan massa satu mol zat terhadap massa molekul rata-rata relatif', '91–92'),
}

def sumber_soal(t, key, q):
    asal = f'Soal {E(q["id"])} disusun oleh program ChemiGo (bukan dari buku atau UN).'
    if key == 'STP':
        return (f'<p class="sumber"><b>Sumber.</b> {asal} Materi: Flowers dkk. (2019), <i>Chemistry 2e</i>, OpenStax, '
                f'subbab 9.2, bagian “Standard Conditions of Temperature and Pressure”: STP = 273,15 K (0 °C) dan 1 atm, 1 mol gas ≈ 22,4 L. '
                f'Konsep mol: buku IPA SMA Kelas X (Kemendikbudristek, 2021), Bab 4, hal. 82–83.</p>')
    judul, hal = BAGIAN_KHUSUS.get((t, key), BAGIAN[t])
    return (f'<p class="sumber"><b>Sumber.</b> {asal} Materi: Puspaningsih dkk. (2021), <i>Ilmu Pengetahuan Alam untuk SMA Kelas X</i>, '
            f'Kemendikbudristek, Bab 4 “Hukum Dasar Kimia di Sekitar Kita”, subbab “{judul}”, hal. {hal}.</p>')

BAB = [
 dict(t='lav', no=1, file='bab-1.html', judul='Hukum Kekekalan Massa', tokoh='Lavoisier', hal='88–89',
  teori=[
   "Dalam ruang (sistem) tertutup, massa zat sebelum reaksi sama dengan massa zat sesudah reaksi. Reaksi kimia hanya menyusun ulang atom-atom, tidak menciptakan atau memusnahkan massa.",
   "Lavoisier membuktikannya dengan menimbang wadah tertutup: massa merkuri ditambah massa oksigen sama dengan massa merkuri oksida yang terbentuk. Temuan ini sekaligus mematahkan teori flogiston.",
   "Kalau wadahnya terbuka, timbangan bisa turun (ada gas yang keluar) atau naik (ada oksigen dari udara yang ikut bereaksi). Massanya tetap kekal; hanya saja ada zat yang keluar atau masuk tanpa ikut ditimbang."],
  rumus=["massa total pereaksi = massa total hasil reaksi (sistem tertutup)",
         "massa pereaksi yang bereaksi = massa awal − massa sisa"],
  rujuk="Bab 4, hal. 84–89: Aktivitas 4.2 pembakaran pita magnesium (hal. 84–85), sejarah teori flogiston (hal. 86–87), Hukum Lavoisier (hal. 88–89), contoh soal Zn + S (hal. 89)."),
 dict(t='pro', no=2, file='bab-2.html', judul='Hukum Perbandingan Tetap', tokoh='Proust', hal='92–93',
  teori=[
   "Satu senyawa selalu tersusun dari unsur-unsur dengan perbandingan massa yang tetap, dari mana pun asalnya dan bagaimanapun cara membuatnya.",
   "Contoh di buku: air selalu tersusun dari hidrogen dan oksigen dengan perbandingan massa 1 : 8. Jika 2 g hidrogen dicampur dengan 8 g oksigen, yang bereaksi hanya 1 g hidrogen, jadi tersisa 1 g hidrogen.",
   "Kalau jumlah pereaksi tidak pas dengan perbandingannya, salah satu pereaksi akan habis lebih dulu (pereaksi pembatas) dan pereaksi lainnya bersisa."],
  rumus=["massa unsur X dalam senyawa = (bagian X ÷ jumlah semua bagian) × massa senyawa",
         "persen massa X = (bagian X ÷ jumlah semua bagian) × 100%"],
  rujuk="Bab 4, hal. 90–93: massa atom relatif dan Mr (hal. 90–92), Hukum Proust dengan contoh air 1 : 8 (hal. 92), contoh kalsium oksida (hal. 93)."),
 dict(t='dal', no=3, file='bab-3.html', judul='Hukum Perbandingan Berganda', tokoh='Dalton', hal='93–95',
  teori=[
   "Dua unsur bisa membentuk lebih dari satu senyawa, misalnya karbon dan oksigen membentuk CO dan CO₂.",
   "Jika massa salah satu unsur dibuat sama di kedua senyawa, massa unsur yang lain berbanding sebagai bilangan bulat dan sederhana.",
   "Contoh: pada CO dan CO₂, untuk 12 g karbon yang sama, massa oksigennya 16 g dan 32 g, jadi perbandingannya 1 : 2."],
  rumus=["Langkah 1: samakan massa unsur pertama (bagi atau kalikan)",
         "Langkah 2: bandingkan massa unsur kedua, lalu sederhanakan jadi bilangan bulat"],
  rujuk="Bab 4, hal. 93–95: teori atom Dalton dan Hukum Perbandingan Berganda (hal. 93–94), contoh senyawa nitrogen–oksigen (hal. 94), latihan menyimpulkan (hal. 95)."),
 dict(t='gay', no=4, file='bab-4.html', judul='Hukum Perbandingan Volume dan Konsep Mol', tokoh='Gay-Lussac & Avogadro', hal='82–83, 90–92, 95–96',
  teori=[
   "Gay-Lussac: pada suhu dan tekanan yang sama, volume gas-gas yang bereaksi dan gas hasil reaksi berbanding sebagai bilangan bulat dan sederhana. Perbandingan itu sama dengan perbandingan koefisien reaksinya. Contoh: 2 H₂ + O₂ → 2 H₂O, perbandingan volumenya 2 : 1 : 2.",
   "Avogadro: pada suhu dan tekanan yang sama, gas-gas bervolume sama mengandung jumlah partikel (molekul) yang sama. Koefisien reaksi juga menunjukkan perbandingan jumlah mol.",
   "Satu mol zat berisi partikel sebanyak bilangan Avogadro. Buku acuan memakai Nₐ = 6,022 × 10²³; soal di sini membulatkannya menjadi 6,02 × 10²³. Massa 1 mol zat (dalam gram) sama dengan Ar atau Mr zat itu."],
  rumus=["V gas dicari = V gas diketahui × (koefisien dicari ÷ koefisien diketahui)",
         "jumlah partikel N = n × 6,02 × 10²³",
         "Mr = jumlah (Ar × banyak atom)",
         "n = massa ÷ Mr  dan  massa = n × Mr"],
  rujuk="Bab 4: bilangan Avogadro dan jumlah mol (hal. 82–83), Ar, Mr, dan hubungan mol dengan massa (hal. 90–92), Hukum Gay-Lussac (hal. 95–96)."),
]

LABEL = {
 'lav': [('konsep','Soal konsep','88–89'),('massa campuran','Massa campuran (pelarutan)','88–89'),
         ('massa produk','Menghitung massa hasil reaksi','88–89'),('pereaksi hilang','Mencari massa pereaksi yang belum diketahui','89'),
         ('pembakaran','Reaksi pembakaran','84–89'),('gas lepas','Wadah terbuka: gas yang keluar','88–89'),
         ('massa bertambah','Massa bertambah karena oksigen dari udara','84–85, 88'),('pereaksi sisa','Pereaksi yang tersisa','89')],
 'pro': [('konsep','Soal konsep','92–93'),('persen massa','Persen massa unsur','92–93'),
         ('fraksi massa','Massa unsur di dalam senyawa','92–93'),('massa unsur kedua','Mencari massa unsur pasangannya','92–93'),
         ('pereaksi berlebih','Pereaksi berlebih dan massa hasil maksimum','92'),('pereaksi sisa','Zat yang tersisa','92')],
 'dal': [('konsep','Soal konsep','93–95'),('faktor perbandingan','Membandingkan massa yang sudah sama','94'),
         ('normalisasi massa','Menyamakan massa unsur lalu membandingkan','94'),('massa unsur kedua','Mencari massa unsur di senyawa kedua','94')],
 'gay': [('konsep','Soal konsep','82, 95–96'),('hipotesis avogadro','Hipotesis Avogadro: volume dan jumlah molekul','82'),
         ('volume gas','Perbandingan volume gas','95–96'),('volume produk','Volume gas hasil reaksi','95–96'),
         ('gas sisa','Gas yang tersisa','95–96'),('jumlah atom','Jumlah partikel dari jumlah mol','82–83'),
         ('mr','Massa molekul relatif (Mr)','90–91'),('massa dari mol','Massa dari jumlah mol','91–92'),
         ('mol dari massa','Jumlah mol dari massa','91–92'),
         ('STP','Pengayaan: volume gas pada keadaan STP',None)],
}

def cap(s): return s[:1].upper() + s[1:]

def is_stp(q): return 'STP' in q['q'] or any('22,4' in x for x in q['x'])

HEAD = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#0f766e">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" href="ikon/favicon.png">
<link rel="apple-touch-icon" href="ikon/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Buku Soal">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;0,7..72,700;1,7..72,400&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/buku.css">
</head>
<body>
<a class="skip" href="#isi">Langsung ke isi</a>
<header class="bar"><div class="wrap">
 <a class="brand" href="index.html">ChemiGo · Buku Soal</a>
 <nav>{nav}</nav>
</div></header>
"""
FOOT = """<footer class="foot"><div class="wrap">
 <p>Soal disusun otomatis oleh program ChemiGo, bukan diambil dari buku atau soal ujian. Teori ditulis ulang dan merujuk ke {buku}. <a href="sumber.html">Sumber dan catatan</a></p>
</div></footer>
<script src="assets/buku.js"></script>
</body>
</html>
"""

IKON = {  # ikon garis 24x24 untuk menu bawah
 'index.html': '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
 'bab-1.html': '<path d="M12 4v16M5 20h14M4 7h16"/><path d="M4 7l-2.5 6a3 3 0 0 0 5 0zM20 7l-2.5 6a3 3 0 0 0 5 0z"/>',
 'bab-2.html': '<circle cx="12" cy="10" r="4"/><circle cx="6" cy="17" r="2.5"/><circle cx="18" cy="17" r="2.5"/><path d="M9.5 12.5l-2 2.5M14.5 12.5l2 2.5"/>',
 'bab-3.html': '<circle cx="5" cy="12" r="2.6"/><circle cx="11" cy="12" r="2.6"/><circle cx="17" cy="8" r="2.6"/><circle cx="17" cy="16" r="2.6"/><path d="M7.6 12h.8M13.3 10.8l1.6-1.4M13.3 13.2l1.6 1.4"/>',
 'bab-4.html': '<ellipse cx="9" cy="9" rx="4.5" ry="5.5"/><ellipse cx="17" cy="11" rx="3.5" ry="4.3"/><path d="M9 14.5c-.5 2 1 3.5 0 6.5M17 15.3c-.4 1.6.8 2.8 0 5"/>',
 'sumber.html': '<path d="M5 4h10l4 4v12H5z"/><path d="M15 4v4h4M8 12h8M8 16h8"/>',
}

def nav_bawah(active):
    items = [('index.html', 'Beranda')] + [(b['file'], f"Bab {b['no']}") for b in BAB] + [('sumber.html', 'Sumber')]
    return '<nav class="bawah" aria-label="Menu utama">' + ''.join(
        f'<a href="{f}"{" aria-current=page" if f == active else ""}><svg viewBox="0 0 24 24" aria-hidden="true">{IKON[f]}</svg><span>{n}</span></a>'
        for f, n in items) + '</nav>'

def nav(active):
    items = [('index.html', 'Daftar isi')] + [(b['file'], f"Bab {b['no']}") for b in BAB] + [('sumber.html', 'Sumber')]
    return ''.join(f'<a href="{f}"{" aria-current=page" if f == active else ""}>{n}</a>' for f, n in items)

def page(fname, title, desc, body):
    open(fname, 'w', encoding='utf-8').write(
        HEAD.format(title=E(title), desc=E(desc), nav=nav(fname)) + body + nav_bawah(fname) + FOOT.format(buku=BUKU_PENDEK))

def soal_html(q, n, t, key):
    x = q['x'][1:]
    wi = x.index('Kenapa pilihan lain salah:') if 'Kenapa pilihan lain salah:' in x else len(x)
    steps, whys = x[:wi], x[wi + 1:]
    abcd = 'ABCD'
    opts = ''.join(f'<li><b>{abcd[i]}.</b> {E(o)}</li>' for i, o in enumerate(q['o']))
    st = ''.join(f'<li>{E(s)}</li>' for s in steps)
    wh = ''.join(f'<li>{E(s)}</li>' for s in whys)
    return f'''<article class="soal" id="{E(q['id'])}">
 <p class="nomor"><span class="n">{n}.</span> <span class="tag">Tingkat {q['lvl']}</span> <span class="kode">{E(q['id'])}</span></p>
 <p class="tanya">{E(q['q'])}</p>
 <ol class="opsi">{opts}</ol>
 {sumber_soal(t, key, q)}
 <details class="jawab" open>
  <summary>Jawaban: <b>{abcd[q['a']]}. {E(q['o'][q['a']])}</b></summary>
  <p class="ringkas">{E(q['e'])}</p>
  <p class="sub">Pembahasan</p>
  <ol class="langkah">{st}</ol>
  {f'<p class="sub">Kenapa pilihan lain salah</p><ul class="salah">{wh}</ul>' if wh else ''}
  <p class="petunjuk">Petunjuk untuk siswa: {E(q['h'])}</p>
 </details>
</article>'''

def gambar_os21():
    def bola(x, y, r, c):
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#1d2526" stroke-opacity=".25" stroke-width="1.5"/>'
    G, B = '#3fae5a', '#3d7fd6'
    s = bola(40, 50, 22, G) + '<text x="80" y="57" font-size="22" text-anchor="middle">+</text>' + bola(108, 50, 14, B) + bola(134, 50, 14, B)
    s += '<path d="M170 50h40m-10-8 10 8-10 8" stroke="#1d2526" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    s += bola(250, 50, 22, G) + bola(282, 50, 14, B) + '<text x="320" y="57" font-size="22" text-anchor="middle">+</text>' + bola(358, 50, 22, G) + bola(390, 50, 14, B)
    return f'<figure class="gbr-soal"><svg viewBox="0 0 420 100" role="img" aria-label="Satu bola hijau ditambah dua bola biru yang bergandeng menjadi dua pasang bola hijau-biru">{s}</svg><figcaption>Gambar digambar ulang dari soal aslinya.</figcaption></figure>'

SUMBER_BUKU = {
 'os': dict(nama='Chemistry 2e (OpenStax)', lis='CC BY-NC-SA 4.0',
   sitasi="Flowers, P., Theopold, K., Langley, R., &amp; Robinson, W. R. (2019). <i>Chemistry 2e</i>. Houston, Texas: OpenStax. Access for free at https://openstax.org/books/chemistry-2e/pages/1-introduction"),
 'ball': dict(nama='Introductory Chemistry (Saylor Academy)', lis='CC BY-NC-SA 3.0',
   sitasi="Saylor Academy. (2012). <i>Introductory Chemistry</i> (v. 1.0). Diadaptasi oleh Saylor Academy; nama penulis asli tidak dicantumkan atas permintaan penulisnya"),
 'hill': dict(nama='Chemistry for Changing Times (LibreTexts)', lis='CC BY-NC-SA 4.0',
   sitasi="LibreTexts. <i>Chemistry for Changing Times</i> (Hill and McCreary). Kontributor halaman: Binod Shrestha, Marisa Alviar-Agnew, Henry Agnew"),
 'ws': dict(nama='Lembar kerja LibreTexts (Mark Draganjac)', lis='CC BY-NC-SA 4.0',
   sitasi="Draganjac, M. (Arkansas State University). <i>Gases: Law of Combining Volumes (Worksheet)</i>. LibreTexts"),
}

def lokasi(q):
    if q.get('lokasi'): return E(q['lokasi'])
    return f"Bab {q['bagian'].split('.')[0]} Exercises, subbab {E(q['bagian'])}, soal nomor {q['no']}"

def kelompok(q):
    if q['bab'] != 'gay': return None
    if q.get('stp'): return 'Volume gas pada STP (pengayaan)'
    if q['id'].startswith(('LT-WS', 'OS-9-7')): return 'Perbandingan volume gas (Gay-Lussac)'
    if q['id'].startswith(('SA-6.4', 'OS-9-42')): return 'Hipotesis Avogadro'
    return 'Konsep mol, Mr, dan jumlah partikel'

def soal_buku_html(q, n):
    sb = SUMBER_BUKU[q['src']]
    tabel = ''
    if q.get('tabel'):
        t = q['tabel']
        tabel = '<div class="scroll"><table class="stack"><thead><tr>' + ''.join(f'<th>{E(c)}</th>' for c in t[0]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{E(c)}</td>' for c in r) + '</tr>' for r in t[1:]) + '</tbody></table></div>'
    gbr = gambar_os21() if q.get('gambar') == 'os21' else ''
    resmi = 'pembahasan resmi lembar kerja' if q['src'] == 'ws' else 'kunci resmi buku'
    kunci = (f'<span class="resmi">Jawaban: {resmi}</span>' if q['kunci_resmi']
             else '<span class="susun">Jawaban: buku tidak memberi kunci untuk nomor ini, jawaban dihitung ChemiGo</span>')
    bah = ''.join(f'<li>{E(x)}</li>' for x in q['bahas'])
    return f'''<article class="soal buku" id="{E(q['id'])}">
 <p class="nomor"><span class="n">{n}.</span> <span class="tag tag-buku">Soal buku teks</span> <span class="kode">{E(q['id'])}</span></p>
 <p class="tanya">{E(q['q'])}</p>
 {gbr}{tabel}
 <details class="asli"><summary>Teks asli (bahasa Inggris)</summary><p>{E(q['asli'])}</p></details>
 <p class="sumber sumber-buku"><b>Sumber soal.</b> {sb['sitasi']}. {lokasi(q)}. <a href="{q['url']}">Buka halaman soal</a>. Diterjemahkan ke bahasa Indonesia; lisensi {sb['lis']}.</p>
 <details class="jawab" open>
  <summary>Jawaban: <b>{E(q['jawab'])}</b></summary>
  <p class="ket-kunci">{kunci}</p>
  <p class="sub">Pembahasan (disusun ChemiGo)</p>
  <ol class="langkah">{bah}</ol>
 </details>
</article>'''

ALAT = '''<div class="alat" role="toolbar" aria-label="Pengaturan tampilan">
 <button type="button" id="tgl" aria-pressed="false">Sembunyikan jawaban</button>
 <button type="button" id="cetak">Cetak halaman ini</button>
</div>'''

# ---------- Bab ----------
for bi, b in enumerate(BAB):
    qs = D[b['t']]
    groups = []
    for key, label, hal in LABEL[b['t']]:
        if key == 'STP': g = [q for q in qs if is_stp(q)]
        else: g = [q for q in qs if q['skill'] == key and not is_stp(q)]
        if g: groups.append((key, label, hal, g))
    assert sum(len(g[3]) for g in groups) == len(qs), b['t']
    nb = sum(1 for q in SB if q['bab'] == b['t'])
    toc = (f'<li><a href="#buku"><b>Soal dari buku teks</b></a> <span>{nb} soal</span></li>' if nb else '') + ''.join(f'<li><a href="#j-{i}">{E(l)}</a> <span>{len(g)} soal</span></li>' for i, (k, l, h, g) in enumerate(groups))
    teori = ''.join(f'<p>{E(p)}</p>' for p in b['teori'])
    rumus = ''.join(f'<li>{E(r)}</li>' for r in b['rumus'])
    bk = [q for q in SB if q['bab'] == b['t']]
    n = 0; secs = []
    if bk:
        items = []
        kl = None
        for q in bk:
            if kelompok(q) != kl:
                kl = kelompok(q); items.append(f'<h3 class="kel">{E(kl)}</h3>')
            n += 1; items.append(soal_buku_html(q, n))
        asal = sorted({SUMBER_BUKU[q['src']]['nama'] for q in bk})
        secs.append(f'<section class="jenis dari-buku" id="buku"><p class="babno">Bagian A</p><h2>Soal dari buku teks</h2><p class="ref">Soal-soal ini diambil dari buku teks berlisensi terbuka ({E(", ".join(asal))}) dan diterjemahkan ke bahasa Indonesia. Tiap soal menyebut buku, subbab, dan nomor aslinya, dan teks aslinya bisa dibuka.</p>{"".join(items)}</section>')
        secs.append('<div class="bagian-b"><p class="babno">Bagian B</p><h2>Latihan tambahan</h2><p class="ref">Soal di bagian ini disusun oleh program ChemiGo. Materinya merujuk ke buku IPA SMA Kelas X (Kemendikbudristek, 2021); subbab dan halamannya tertulis di tiap soal. Semua hitungan dan kunci jawabannya diperiksa otomatis oleh program.</p></div>')
    for i, (k, l, h, g) in enumerate(groups):
        ref = (f'<p class="ref">Rujukan buku acuan: Bab 4, hal. {h}.</p>' if h else
               '<p class="ref pengayaan">Pengayaan. Volume molar gas pada STP (22,4 L/mol) tidak dibahas di buku IPA SMA Kelas X. Rujukan materi bagian ini: OpenStax <i>Chemistry 2e</i>, subbab 9.2. Pakai sebagai tantangan tambahan, atau kalau sekolah memakai buku lain yang membahasnya.</p>')
        items = []
        for q in g:
            n += 1; items.append(soal_html(q, n, b['t'], k))
        secs.append(f'{IL.hiasan() if i else ""}<section class="jenis" id="j-{i}"><h2>{E(l)}</h2>{ref}{"".join(items)}</section>')
    prev = f'<a href="{BAB[bi-1]["file"]}">← Bab {BAB[bi-1]["no"]}</a>' if bi else '<a href="index.html">← Daftar isi</a>'
    nxt = f'<a href="{BAB[bi+1]["file"]}">Bab {BAB[bi+1]["no"]} →</a>' if bi < len(BAB) - 1 else '<a href="sumber.html">Sumber →</a>'
    body = f'''<main id="isi">
<section class="pembuka"><div class="wrap">
 <div class="teks">
  <p class="angka" aria-hidden="true">{b['no']}</p>
  <p class="babno">Bab {b['no']} · {E(b['tokoh'])}</p>
  <h1>{E(b['judul'])}</h1>
  <p class="lead">{sum(1 for q in SB if q['bab'] == b['t'])} soal dari buku teks dan {len(qs)} latihan tambahan, lengkap dengan jawaban, pembahasan, dan sumber tiap soal.</p>
 </div>
 <figure class="gambar">{IL.GAMBAR[b['t']]()}</figure>
</div></section>
<div class="wrap">
 {ALAT}
 <section class="teori">
  <h2>Ringkasan teori</h2>
  {teori}
  <div class="rumus"><p class="sub">Yang perlu diingat</p><ul>{rumus}</ul></div>
  <p class="ref">Rujukan: {BUKU_PENDEK}. {E(cap(b['rujuk'].split(': ',1)[1]))}</p>
 </section>
 <section class="isi-bab"><h2>Isi bab ini</h2><ol class="toc">{toc}</ol></section>
 {''.join(secs)}
 <p class="pindah">{prev}{nxt}</p>
</div>
</main>
'''
    page(b['file'], f"Bab {b['no']} {b['judul']} · ChemiGo Buku Soal",
         f"{len(qs)} soal {b['judul']} ({b['tokoh']}) untuk SMA kelas X, lengkap dengan jawaban dan pembahasan.", body)

# ---------- Daftar isi ----------
total = sum(len(v) for v in D.values())
cards = ''.join(f'''<li><a href="{b['file']}"><span class="mini" aria-hidden="true">{IL.GAMBAR[b['t']]('m' + b['t'])}</span><span class="bn">Bab {b['no']}</span><b>{E(b['judul'])}</b><span class="tk">{E(b['tokoh'])} · {len(D[b['t']])} soal · buku hal. {b['hal']}</span></a></li>''' for b in BAB)
body = f'''<main id="isi">
<section class="sampul"><div class="wrap">
 <p class="babno">Hukum dasar kimia · SMA kelas X</p>
 <h1>Buku Soal ChemiGo</h1>
 <p class="lead">{total} soal pilihan ganda tentang empat hukum dasar kimia, masing-masing dengan kunci jawaban, pembahasan langkah demi langkah, dan alasan kenapa pilihan lain salah. Dibuat untuk dibaca, dicatat, dan dipakai mengajar: tanpa timer dan tanpa game.</p>
 <figure class="plat">{IL.sampul()}</figure>
</div></section>
<div class="wrap">
 <section><h2>Daftar isi</h2><ol class="bab">{cards}<li><a href="sumber.html"><span class="mini kosong" aria-hidden="true"></span><span class="bn">Lampiran</span><b>Sumber dan catatan</b><span class="tk">Buku acuan, cara soal dibuat, catatan untuk guru</span></a></li></ol></section>
 <section class="pasang" id="pasang"><h2>Pasang di HP</h2>
  <p>Buku soal ini bisa dipasang di layar utama HP seperti aplikasi, dan tetap bisa dibuka walaupun tidak ada internet.</p>
  <p><button type="button" id="pasang-btn" hidden>Pasang di HP</button> <span id="pasang-ok" hidden>Sudah terpasang. Buka dari ikon <b>Buku Soal</b> di layar utama.</span></p>
  <ul>
   <li><b>Android (Chrome):</b> tekan tombol di atas. Kalau tombolnya tidak muncul, tekan menu titik tiga di pojok kanan atas, lalu pilih <i>Tambahkan ke layar utama</i> atau <i>Instal aplikasi</i>.</li>
   <li><b>iPhone / iPad (Safari):</b> tekan tombol Bagikan (kotak dengan panah ke atas), lalu pilih <i>Tambah ke Layar Utama</i>.</li>
   <li><b>Laptop (Chrome / Edge):</b> tekan ikon pasang di ujung kanan kolom alamat.</li>
  </ul>
 </section>
 <section class="cara"><h2>Cara memakai</h2>
  <ul>
   <li><b>Belajar sendiri:</b> tekan <i>Sembunyikan jawaban</i>, kerjakan soalnya, lalu buka jawaban satu per satu dengan menekan tulisan “Jawaban”.</li>
   <li><b>Mengajar:</b> tiap bab dibuka dengan ringkasan teori dan rujukan halaman buku. Soal dikelompokkan menurut jenisnya dan diurutkan, jadi mudah dipilih untuk contoh di kelas.</li>
   <li><b>Mencetak:</b> tekan <i>Cetak halaman ini</i>. Kalau jawaban sedang disembunyikan, yang tercetak hanya lembar soal; kalau ditampilkan, ikut tercetak kunci dan pembahasannya.</li>
   <li><b>Kode soal</b> (misalnya M-LAV-003) sama dengan kode di aplikasi ChemiGo, jadi kalau menemukan soal yang salah cukup sebutkan kodenya.</li>
  </ul>
 </section>
 <section class="cara"><h2>Dari mana soal-soal ini?</h2>
  <p>Soal <b>tidak diambil</b> dari buku pelajaran atau soal ujian. Semua soal disusun otomatis oleh program ChemiGo dari pola soal untuk tiap hukum, dan semua angkanya dihitung oleh program sehingga kunci jawabannya selalu cocok dengan soal.</p>
  <p>Ringkasan teori ditulis ulang dengan kata-kata sendiri dan merujuk ke halaman buku acuan: {BUKU}</p>
  <p><b>Bagian A tiap bab: soal dari buku teks.</b> {len(SB)} soal diambil dari buku teks berlisensi terbuka (OpenStax <i>Chemistry 2e</i>, Saylor Academy <i>Introductory Chemistry</i>, dan LibreTexts), diterjemahkan ke bahasa Indonesia, lengkap dengan nomor soal, tautan ke halaman aslinya, dan teks asli bahasa Inggrisnya.</p>
  <p><b>Bagian B: latihan tambahan.</b> <b>Setiap soal punya baris “Sumber”</b> yang menyebut kode soal dan subbab serta halaman buku acuan tempat materinya dibahas. Soal pengayaan volume gas pada STP merujuk ke buku terbuka OpenStax <i>Chemistry 2e</i>, subbab 9.2, karena materi itu tidak ada di buku acuan.</p>
 </section>
</div>
</main>
'''
page('index.html', 'Buku Soal ChemiGo', f'{total} soal hukum dasar kimia SMA kelas X dengan jawaban dan pembahasan lengkap, merujuk ke buku IPA kelas X Kemendikbudristek.', body)

# ---------- Sumber ----------
rows = ''.join(f'<tr><td>Bab {b["no"]} {E(b["judul"])}</td><td>{E(cap(b["rujuk"].split(": ",1)[1]))}</td></tr>' for b in BAB)
body = f'''<main id="isi">
<section class="judul"><div class="wrap"><p class="babno">Lampiran</p><h1>Sumber dan catatan</h1></div></section>
<div class="wrap">
 <section><h2>Buku acuan</h2><p class="pustaka">{BUKU}</p><p class="pustaka">Khusus soal pengayaan volume gas pada STP: {OPENSTAX}</p>
  <p>Buku ini adalah buku teks utama Kurikulum Merdeka untuk SMA kelas X. Materi hukum dasar kimia ada di <b>Bab 4 “Hukum Dasar Kimia di Sekitar Kita”, halaman 75–104</b>. Nomor halaman yang disebut di buku soal ini adalah nomor yang tercetak di halaman buku cetakan pertama 2021. Edisi revisi bisa saja punya nomor halaman yang berbeda.</p>
  <p>Hak cipta buku ada pada Kementerian Pendidikan, Kebudayaan, Riset, dan Teknologi. Karena itu isi buku tidak disalin ke sini. Teorinya ditulis ulang dan hanya ditunjukkan halamannya.</p>
 </section>
 <section><h2>Sumber soal buku teks</h2>
  <p>Bagian A tiap bab berisi {len(SB)} soal yang disalin dan diterjemahkan dari sumber berikut. Semuanya berlisensi terbuka: boleh disalin dan diterjemahkan asal sumbernya disebut, tidak dijual, dan hasilnya dibagikan dengan lisensi yang sama. Karena itu Bagian A berlisensi CC BY-NC-SA 4.0.</p>
  <div class="scroll"><table><thead><tr><th>Sumber</th><th>Soal yang dipakai</th><th>Lisensi</th></tr></thead><tbody>
   <tr><td>{SUMBER_BUKU['os']['sitasi']}</td><td>Bab 2 (2.1) no. 1–4; Bab 3 (3.1) no. 3, 7, 9, 11, 13, 21, 23, 27, 31; Bab 3 (3.2) no. 33, 35, 39; Bab 9 (9.2) no. 42; Bab 9 (9.3) no. 55, 60, 71, 72, 74, 76, 77</td><td><a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a></td></tr>
   <tr><td>{SUMBER_BUKU['ball']['sitasi']}. <a href="https://saylordotorg.github.io/text_introductory-chemistry/">saylordotorg.github.io</a></td><td>Bab 5 (5.2 The Mole) no. 1, 3, 5, 7, 9, 11, 13, 15, 17, 19; Bab 6 (6.4 Other Gas Laws) no. 2, 5, 6, 7, 8</td><td><a href="https://creativecommons.org/licenses/by-nc-sa/3.0/">CC BY-NC-SA 3.0</a></td></tr>
   <tr><td>{SUMBER_BUKU['hill']['sitasi']}. <a href="https://chem.libretexts.org/Bookshelves/Introductory_Chemistry/Chemistry_for_Changing_Times_(Hill_and_McCreary)">chem.libretexts.org</a></td><td>Subbab 2.2, Exercise 1</td><td>CC BY-NC-SA 4.0</td></tr>
   <tr><td>{SUMBER_BUKU['ws']['sitasi']}. <a href="https://chem.libretexts.org/Ancillary_Materials/Worksheets/Worksheets%3A_General_Chemistry/Worksheets%3A_General_Chemistry_(Traditional)/Gases%3A_Law_of_Combining_Volumes_(Worksheet)">chem.libretexts.org</a></td><td>Q4 dan Q7</td><td>CC BY-NC-SA 4.0</td></tr>
  </tbody></table></div>
  <ul>
   <li>Jawaban bertanda “kunci resmi” diambil dari kunci jawaban buku aslinya, lalu dihitung ulang oleh ChemiGo. Buku-buku ini hanya memberi kunci untuk soal bernomor ganjil. Untuk nomor lainnya jawaban dihitung ChemiGo dan ditandai di tiap soal. Semua pembahasan disusun ChemiGo.</li>
   <li>Pada buku Saylor, “Gay-Lussac’s law” berarti hubungan tekanan dan suhu gas, bukan hukum perbandingan volume. Soal-soal itu tidak dipakai.</li>
   <li>Lembar kerja LibreTexts juga punya soal lain; Q1 dan Q5 tidak dipakai karena teks soalnya tidak lengkap, dan Q6 tidak dipakai karena rumus dan persamaan reaksinya keliru.</li>
   <li>Gambar pada soal OpenStax nomor 1 digambar ulang dari gambar aslinya.</li>
   <li>Para penerbit tersebut tidak terlibat dalam pembuatan buku soal ini, dan nama mereka tidak termasuk dalam lisensi CC.</li>
  </ul>
 </section>
 <section><h2>Rujukan per bab</h2><div class="scroll"><table><thead><tr><th>Bab di buku soal</th><th>Bagian buku acuan</th></tr></thead><tbody>{rows}</tbody></table></div></section>
 <section><h2>Cara soal dibuat</h2>
  <ul>
   <li>Semua soal disusun oleh program ChemiGo dari pola soal untuk tiap hukum. Angka dan cerita pembukanya diacak, jadi tidak ada dua soal yang sama.</li>
   <li>Kunci jawaban dan pembahasan dihitung oleh program, jadi selalu cocok dengan angka di soal. Pilihan yang salah sengaja dibuat dari kesalahan hitung yang sering terjadi, dan tiap pilihan salah diberi alasannya.</li>
   <li>Soal tidak diambil dari buku pelajaran, Ujian Nasional, atau sumber lain. Semua tokoh di dalam soal adalah tokoh rekaan.</li>
   <li>Soal yang sama dipakai di menu Materi pada aplikasi ChemiGo, dengan kode soal yang sama.</li>
  </ul>
 </section>
 <section><h2>Catatan untuk guru</h2>
  <ul>
   <li><b>Konsep mol:</b> buku acuan memakai bilangan Avogadro 6,022 × 10²³. Soal di sini memakai 6,02 × 10²³, jadi angka di beberapa jawaban bisa sedikit berbeda dari hitungan dengan tiga desimal.</li>
   <li><b>Volume gas pada STP (22,4 L/mol)</b> tidak dibahas di buku acuan. Soal-soalnya dikumpulkan di bagian “Pengayaan” pada akhir Bab 4.</li>
   <li><b>Contoh hukum Dalton di buku acuan (hal. 94):</b> perbandingan massa nitrogen senyawa 1 terhadap senyawa 2 ditulis 2,62 : 0,655 = 1 : 4. Hasil pembagiannya 4 : 1.</li>
   <li><b>Proyek lahan rawa di buku acuan (hal. 99):</b> tertulis “100 ha = 100 m × 100 m = 10.000 m²”. 10.000 m² sama dengan 1 ha.</li>
  </ul>
 </section>
 <section><h2>Lapor soal yang salah</h2><p>Kalau menemukan soal, kunci, atau pembahasan yang keliru, sebutkan kode soalnya (misalnya M-LAV-003) di bagian Issues repositori ini.</p></section>
</div>
</main>
'''
page('sumber.html', 'Sumber dan catatan · ChemiGo Buku Soal', 'Buku acuan, cara soal dibuat, dan catatan untuk guru.', body)
print('ok', total)

# ---------- PWA: service worker ----------
import hashlib, glob
FILES = ['./', 'index.html', 'sumber.html'] + [b['file'] for b in BAB] + ['assets/buku.css', 'assets/buku.js', 'manifest.webmanifest'] + sorted(f for f in glob.glob('ikon/*.png') if 'sumber' not in f)
h = hashlib.sha1()
for f in FILES[1:]:
    h.update(open(f, 'rb').read())
VER = h.hexdigest()[:10]
sw = open('tools/sw-template.js', encoding='utf-8').read().replace('__VER__', VER).replace('__FILES__', json.dumps(FILES))
open('sw.js', 'w', encoding='utf-8').write(sw)
print('sw', VER, len(FILES), 'file')
