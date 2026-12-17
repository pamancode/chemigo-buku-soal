"""Gambar SVG untuk sampul dan pembuka bab. Semua digambar dengan kode, tanpa file gambar."""

INK = '#1d2526'
ATOM = {  # (terang, gelap)
    'O': ('#ffb3a8', '#e0544a'), 'H': ('#ffffff', '#c9d4d6'), 'C': ('#7d8c90', '#2b3437'),
    'N': ('#b5d6ff', '#3d7fd6'), 'T': ('#b9f3e6', '#0f9b8e'), 'A': ('#ffe2a1', '#e9a23b'),
}


def defs(p):
    g = ''.join(f'<radialGradient id="{p}-{k}" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></radialGradient>' for k, (a, b) in ATOM.items())
    g += (f'<linearGradient id="{p}-kaca" x1="0" x2="1"><stop offset="0" stop-color="#ffffff" stop-opacity=".95"/><stop offset="1" stop-color="#dff3f0" stop-opacity=".75"/></linearGradient>'
          f'<linearGradient id="{p}-cair" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fd6c2"/><stop offset="1" stop-color="#0f766e"/></linearGradient>'
          f'<linearGradient id="{p}-cair2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd27a"/><stop offset="1" stop-color="#e98b3a"/></linearGradient>'
          f'<linearGradient id="{p}-langit" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e3f6f2"/><stop offset="1" stop-color="#fdf6ea"/></linearGradient>'
          f'<linearGradient id="{p}-logam" x1="0" x2="1"><stop offset="0" stop-color="#8a9a9d"/><stop offset=".5" stop-color="#e6ecec"/><stop offset="1" stop-color="#7b8b8e"/></linearGradient>')
    return f'<defs>{g}</defs>'


def atom(p, x, y, r, k, label=None):
    s = f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{p}-{k})" stroke="{INK}" stroke-opacity=".18" stroke-width="1.5"/>'
    s += f'<ellipse cx="{x - r * .35}" cy="{y - r * .4}" rx="{r * .28}" ry="{r * .16}" fill="#fff" opacity=".55"/>'
    if label:
        col = '#fff' if k in 'CNO' else INK
        s += f'<text x="{x}" y="{y + r * .32}" text-anchor="middle" font-size="{r * .85:.0f}" font-weight="700" fill="{col}" font-family="Literata,Georgia,serif">{label}</text>'
    return s


def bond(x1, y1, x2, y2, w=7):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#b9c4c6" stroke-width="{w}" stroke-linecap="round"/>'


def water(p, x, y, s=1):
    o, h = 26 * s, 17 * s
    dx, dy = 30 * s, 24 * s
    return bond(x, y, x - dx, y + dy) + bond(x, y, x + dx, y + dy) + atom(p, x - dx, y + dy, h, 'H', 'H') + atom(p, x + dx, y + dy, h, 'H', 'H') + atom(p, x, y, o, 'O', 'O')


def co2(p, x, y, s=1):
    d = 46 * s
    return (bond(x - d, y, x + d, y, 9 * s) + atom(p, x - d, y, 24 * s, 'O', 'O') + atom(p, x + d, y, 24 * s, 'O', 'O') + atom(p, x, y, 22 * s, 'C', 'C'))


def co(p, x, y, s=1):
    d = 23 * s
    return bond(x - d, y, x + d, y, 9 * s) + atom(p, x - d, y, 22 * s, 'C', 'C') + atom(p, x + d, y, 24 * s, 'O', 'O')


def svg(p, w, h, body, label):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">{defs(p)}{body}</svg>'


def latar(p, w, h):
    return (f'<rect width="{w}" height="{h}" rx="18" fill="url(#{p}-langit)"/>'
            f'<circle cx="{w * .82}" cy="{h * .2}" r="{h * .32}" fill="#ffe8c2" opacity=".55"/>'
            f'<circle cx="{w * .12}" cy="{h * .85}" r="{h * .28}" fill="#c8eee6" opacity=".6"/>')


def meja(w, h, y):
    return (f'<rect x="0" y="{y}" width="{w}" height="{h - y}" fill="#d7c2a3"/>'
            f'<rect x="0" y="{y}" width="{w}" height="6" fill="#ead9bf"/>'
            f'<rect x="0" y="{y + 6}" width="{w}" height="10" fill="#c2a985" opacity=".6"/>')


def labu_bulat(p, x, y, r, cair='cair'):
    """Labu dasar bulat bertutup, alasnya di y."""
    cy = y - r
    neck_w, neck_h = r * .42, r * .9
    s = f'<ellipse cx="{x + 4}" cy="{y + 2}" rx="{r * .8}" ry="{r * .14}" fill="{INK}" opacity=".15"/>'
    s += f'<clipPath id="{p}-k{x}"><circle cx="{x}" cy="{cy}" r="{r - 3}"/></clipPath>'
    s += f'<rect x="{x - neck_w / 2}" y="{cy - r - neck_h + 6}" width="{neck_w}" height="{neck_h}" fill="url(#{p}-kaca)" stroke="{INK}" stroke-opacity=".35" stroke-width="2"/>'
    s += f'<circle cx="{x}" cy="{cy}" r="{r}" fill="url(#{p}-kaca)" stroke="{INK}" stroke-opacity=".35" stroke-width="2"/>'
    s += f'<rect x="{x - r}" y="{cy + r * .1}" width="{2 * r}" height="{r}" fill="url(#{p}-{cair})" clip-path="url(#{p}-k{x})"/>'
    s += f'<ellipse cx="{x}" cy="{cy + r * .1}" rx="{r * .99}" ry="{r * .12}" fill="#fff" opacity=".35" clip-path="url(#{p}-k{x})"/>'
    s += f'<rect x="{x - neck_w * .62}" y="{cy - r - neck_h - 8}" width="{neck_w * 1.24}" height="{r * .32}" rx="4" fill="#8a5a3c"/>'
    s += f'<path d="M{x - r * .55} {cy - r * .35} q {r * .1} {-r * .3} {r * .4} {-r * .4}" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>'
    for i, (bx, by, br) in enumerate([(-.3, .45, .09), (.15, .6, .06), (.35, .35, .07), (-.05, .75, .05)]):
        s += f'<circle cx="{x + bx * r}" cy="{cy + by * r}" r="{br * r}" fill="#fff" opacity=".6"/>'
    return s


def erlenmeyer(p, x, y, w, h, cair='cair'):
    t = w * .17
    path = f'M{x - t} {y - h} L{x - t} {y - h * .62} L{x - w / 2} {y - 6} Q{x - w / 2} {y} {x - w / 2 + 8} {y} L{x + w / 2 - 8} {y} Q{x + w / 2} {y} {x + w / 2} {y - 6} L{x + t} {y - h * .62} L{x + t} {y - h} Z'
    lv = y - h * .42
    frac = (y - lv) / (h * .62)
    lx = t + (w / 2 - t) * (1 - frac)
    liquid = f'M{x - lx} {lv} L{x - w / 2 + 2} {y - 6} Q{x - w / 2 + 2} {y - 2} {x - w / 2 + 9} {y - 2} L{x + w / 2 - 9} {y - 2} Q{x + w / 2 - 2} {y - 2} {x + w / 2 - 2} {y - 6} L{x + lx} {lv} Z'
    s = f'<ellipse cx="{x + 6}" cy="{y + 3}" rx="{w * .55}" ry="{w * .07}" fill="{INK}" opacity=".15"/>'
    s += f'<path d="{path}" fill="url(#{p}-kaca)" stroke="{INK}" stroke-opacity=".35" stroke-width="2.5" stroke-linejoin="round"/>'
    s += f'<path d="{liquid}" fill="url(#{p}-{cair})"/>'
    s += f'<ellipse cx="{x}" cy="{lv}" rx="{lx}" ry="{w * .035}" fill="#fff" opacity=".4"/>'
    s += f'<rect x="{x - t - 4}" y="{y - h - 4}" width="{2 * t + 8}" height="8" rx="3" fill="#fff" stroke="{INK}" stroke-opacity=".3" stroke-width="2"/>'
    s += f'<path d="M{x - w * .3} {y - h * .2} L{x - t * .6} {y - h * .55}" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
    for bx, by, br in [(0, .7, .045), (.1, .82, .03), (-.12, .9, .035), (.04, 1.05, .05), (-.04, 1.25, .035)]:
        s += f'<circle cx="{x + bx * w}" cy="{y - by * h * .8 + h * .2}" r="{br * w}" fill="#fff" opacity=".7"/>' if by < .95 else f'<circle cx="{x + bx * w}" cy="{y - by * h * .8 + h * .2}" r="{br * w}" fill="#c8eee6" stroke="{INK}" stroke-opacity=".2"/>'
    return s


def gelas_kimia(p, x, y, w, h, cair='cair2'):
    s = f'<ellipse cx="{x + 5}" cy="{y + 3}" rx="{w * .6}" ry="{w * .08}" fill="{INK}" opacity=".15"/>'
    s += f'<rect x="{x - w / 2 + 3}" y="{y - h * .55}" width="{w - 6}" height="{h * .55 - 3}" fill="url(#{p}-{cair})"/>'
    s += f'<path d="M{x - w / 2 - 6} {y - h} L{x - w / 2} {y - h + 6} L{x - w / 2} {y - 4} Q{x - w / 2} {y} {x - w / 2 + 4} {y} L{x + w / 2 - 4} {y} Q{x + w / 2} {y} {x + w / 2} {y - 4} L{x + w / 2} {y - h}" fill="url(#{p}-kaca)" fill-opacity=".45" stroke="{INK}" stroke-opacity=".35" stroke-width="2.5" stroke-linejoin="round"/>'
    for i in range(1, 4):
        yy = y - h * i * .22
        s += f'<line x1="{x - w / 2 + 2}" y1="{yy}" x2="{x - w / 2 + w * .22}" y2="{yy}" stroke="{INK}" stroke-opacity=".35" stroke-width="2"/>'
    s += f'<ellipse cx="{x}" cy="{y - h * .55}" rx="{w / 2 - 3}" ry="4" fill="#fff" opacity=".4"/>'
    return s


def tabung(p, x, y, h, warna):
    return (f'<rect x="{x - 9}" y="{y - h}" width="18" height="{h}" rx="9" fill="url(#{p}-kaca)" stroke="{INK}" stroke-opacity=".35" stroke-width="2"/>'
            f'<rect x="{x - 7}" y="{y - h * .45}" width="14" height="{h * .45 - 2}" rx="7" fill="{warna}"/>')


# ---------------- Gambar ----------------

def sampul(p='sp'):
    W, H = 760, 400
    b = latar(p, W, H)
    b += water(p, 120, 95, .9) + co2(p, 620, 70, .8)
    b += f'<g opacity=".9">{atom(p, 690, 170, 14, "N")}{atom(p, 70, 220, 12, "T")}{atom(p, 300, 60, 10, "A")}{atom(p, 470, 120, 9, "O")}</g>'
    b += meja(W, H, 320)
    # rak tabung
    b += f'<rect x="545" y="292" width="150" height="14" rx="4" fill="#8a5a3c"/><rect x="552" y="306" width="10" height="16" fill="#6e4630"/><rect x="678" y="306" width="10" height="16" fill="#6e4630"/>'
    b += tabung(p, 575, 300, 110, '#f0776a') + tabung(p, 610, 300, 120, '#5fd6c2') + tabung(p, 645, 300, 100, '#f5b041') + tabung(p, 678, 300, 115, '#8fb8f0')
    b += f'<rect x="540" y="262" width="160" height="10" rx="4" fill="#a06b48"/>'
    b += gelas_kimia(p, 205, 320, 120, 130)
    b += erlenmeyer(p, 390, 320, 190, 250)
    b += f'<path d="M405 70 q 20 -25 0 -45 q -20 -20 5 -40" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/>'
    return svg(p, W, H, b, 'Ilustrasi meja laboratorium dengan labu Erlenmeyer, gelas kimia, tabung reaksi, dan molekul air serta karbon dioksida')


def lavoisier(p='lv'):
    W, H = 420, 300
    b = latar(p, W, H) + meja(W, H, 262)
    cx = W / 2
    b += f'<ellipse cx="{cx + 6}" cy="264" rx="70" ry="8" fill="{INK}" opacity=".15"/>'
    b += f'<path d="M{cx - 60} 262 Q{cx} 236 {cx + 60} 262 Z" fill="url(#{p}-logam)" stroke="{INK}" stroke-opacity=".3" stroke-width="2"/>'
    b += f'<rect x="{cx - 7}" y="70" width="14" height="180" rx="5" fill="url(#{p}-logam)" stroke="{INK}" stroke-opacity=".3" stroke-width="2"/>'
    b += f'<rect x="{cx - 150}" y="66" width="300" height="12" rx="6" fill="url(#{p}-logam)" stroke="{INK}" stroke-opacity=".3" stroke-width="2"/>'
    b += f'<circle cx="{cx}" cy="72" r="13" fill="#f5b041" stroke="{INK}" stroke-opacity=".3" stroke-width="2"/>'
    b += f'<path d="M{cx - 10} 52 L{cx} 30 L{cx + 10} 52 Z" fill="#f0776a"/>'
    for side, lbl, cair in [(-1, 'sebelum', 'cair2'), (1, 'sesudah', 'cair')]:
        px = cx + side * 130
        b += f'<line x1="{px}" y1="78" x2="{px - 45}" y2="190" stroke="{INK}" stroke-opacity=".4" stroke-width="2"/><line x1="{px}" y1="78" x2="{px + 45}" y2="190" stroke="{INK}" stroke-opacity=".4" stroke-width="2"/>'
        b += labu_bulat(p, px, 186, 34, cair)
        b += f'<path d="M{px - 58} 190 Q{px} 214 {px + 58} 190 Z" fill="url(#{p}-logam)" stroke="{INK}" stroke-opacity=".3" stroke-width="2"/>'
        b += f'<text x="{px}" y="238" text-anchor="middle" font-family="Literata,Georgia,serif" font-style="italic" font-size="17" fill="{INK}">{lbl}</text>'
    b += f'<text x="{cx}" y="290" text-anchor="middle" font-family="Literata,Georgia,serif" font-weight="700" font-size="17" fill="#0f766e">massa sebelum = massa sesudah</text>'
    return svg(p, W, H, b, 'Timbangan seimbang: labu tertutup sebelum dan sesudah reaksi sama beratnya')


def proust(p='pr'):
    W, H = 420, 300
    b = latar(p, W, H)
    b += water(p, 120, 95, 1.25) + water(p, 300, 110, .95)
    b += f'<g font-family="Literata,Georgia,serif" text-anchor="middle">'
    b += f'<rect x="120" y="222" width="180" height="56" rx="28" fill="#fff" stroke="#0f766e" stroke-width="2.5"/>'
    b += f'<text x="210" y="245" font-size="14" fill="{INK}" font-style="italic">massa H : massa O</text>'
    b += f'<text x="210" y="268" font-size="22" font-weight="700" fill="#0f766e">1 : 8</text></g>'
    b += f'<text x="120" y="190" font-family="Literata,Georgia,serif" font-size="15" fill="{INK}" font-style="italic" text-anchor="middle">air sumur</text>'
    b += f'<text x="300" y="190" font-family="Literata,Georgia,serif" font-size="15" fill="{INK}" font-style="italic" text-anchor="middle">air hujan</text>'
    return svg(p, W, H, b, 'Dua molekul air dari tempat berbeda dengan perbandingan massa hidrogen dan oksigen yang sama, 1 banding 8')


def dalton(p='dl'):
    W, H = 420, 300
    b = latar(p, W, H)
    b += co(p, 110, 120, 1.15) + co2(p, 300, 120, 1.0)
    b += f'<g font-family="Literata,Georgia,serif" text-anchor="middle" fill="{INK}">'
    b += f'<text x="110" y="180" font-size="22" font-weight="700">CO</text><text x="300" y="180" font-size="22" font-weight="700">CO₂</text>'
    b += f'<text x="110" y="204" font-size="14" font-style="italic">12 g C : 16 g O</text><text x="300" y="204" font-size="14" font-style="italic">12 g C : 32 g O</text></g>'
    b += f'<rect x="120" y="226" width="180" height="56" rx="28" fill="#fff" stroke="#0f766e" stroke-width="2.5"/>'
    b += f'<text x="210" y="249" text-anchor="middle" font-family="Literata,Georgia,serif" font-size="14" font-style="italic" fill="{INK}">perbandingan O</text>'
    b += f'<text x="210" y="272" text-anchor="middle" font-family="Literata,Georgia,serif" font-size="22" font-weight="700" fill="#0f766e">1 : 2</text>'
    return svg(p, W, H, b, 'Molekul CO dan CO2: untuk massa karbon yang sama, massa oksigennya berbanding 1 banding 2')


def balon(p, x, y, rx, ry, k, lbl, sub):
    s = f'<path d="M{x} {y + ry} q -8 30 6 55 q 10 20 -4 40" stroke="{INK}" stroke-opacity=".45" stroke-width="2" fill="none"/>'
    s += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#{p}-{k})" stroke="{INK}" stroke-opacity=".2" stroke-width="2"/>'
    s += f'<path d="M{x - 5} {y + ry - 1} L{x + 5} {y + ry - 1} L{x} {y + ry + 8} Z" fill="url(#{p}-{k})"/>'
    s += f'<ellipse cx="{x - rx * .4}" cy="{y - ry * .45}" rx="{rx * .2}" ry="{ry * .3}" fill="#fff" opacity=".55" transform="rotate(-20 {x - rx * .4} {y - ry * .45})"/>'
    s += f'<text x="{x}" y="{y + 7}" text-anchor="middle" font-family="Literata,Georgia,serif" font-size="20" font-weight="700" fill="{INK}">{lbl}</text>'
    s += f'<text x="{x}" y="{y + ry + 112}" text-anchor="middle" font-family="Literata,Georgia,serif" font-size="15" font-style="italic" fill="{INK}">{sub}</text>'
    return s


def gay(p='gl'):
    W, H = 420, 300
    b = latar(p, W, H)
    b += balon(p, 70, 95, 46, 58, 'H', '2 H₂', '2 volume')
    b += f'<text x="135" y="105" font-size="26" font-family="Literata,Georgia,serif" fill="{INK}" text-anchor="middle">+</text>'
    b += balon(p, 185, 110, 34, 42, 'O', 'O₂', '1 volume')
    b += f'<path d="M232 105 L268 105" stroke="#0f766e" stroke-width="4" stroke-linecap="round"/><path d="M260 96 L272 105 L260 114" stroke="#0f766e" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    b += balon(p, 335, 95, 46, 58, 'T', '2 H₂O', '2 volume')
    return svg(p, W, H, b, 'Balon gas: 2 volume hidrogen ditambah 1 volume oksigen menghasilkan 2 volume uap air')


GAMBAR = {'lav': lavoisier, 'pro': proust, 'dal': dalton, 'gay': gay}


def hiasan():
    return ('<div class="hiasan" aria-hidden="true"><svg viewBox="0 0 120 24" width="120" height="24">'
            '<line x1="0" y1="12" x2="40" y2="12" stroke="#0f766e" stroke-width="1.5"/><line x1="80" y1="12" x2="120" y2="12" stroke="#0f766e" stroke-width="1.5"/>'
            '<line x1="48" y1="12" x2="72" y2="12" stroke="#b9c4c6" stroke-width="3"/>'
            '<circle cx="48" cy="12" r="6" fill="#f0776a"/><circle cx="60" cy="12" r="8" fill="#0f766e"/><circle cx="72" cy="12" r="6" fill="#f0776a"/></svg></div>')
