"""PDF-ul master CAF: temele 1-4 si referatele L1-L5 (scanul de mana + tabelele din Excel + dreptele de la L3).

Ruleaza din radacina repo-ului:
    uv run --no-project --with pymupdf,pillow,numpy,scipy python arhiva/caf/referate/sursa/master_pdf.py [--separate]
Intrari: caf/teme/teme_lucrari.pdf (17 pagini), caf/Lucrarea 3/foaie-milimetrica.pdf (ordinea din scan: I, III, II) si
sursa/excel_export/*.pdf (zonele din CAF LN rezolvare.xlsx, exportate din Excel cu exporta_excel.ps1).
Iesire: caf/CAF teme si referate.pdf; cu --separate si cate un PDF pe tema / lucrare, in folderul dat dupa --separate.

Paginile se taie "printre randuri" (scrisul e inclinat, deci taietura urmeaza drumul cu cea mai putina cerneala), iar
bucatile se aseaza una sub alta cu tabelele intre ele. Coordonatele y sunt in pixeli la latimea de 800 px a paginii.
"""
import io
import os
import sys

import numpy as np
import pymupdf
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd

AICI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AICI, "..", "..", "..", ".."))
sys.path.insert(0, AICI)
import calcule as C  # noqa: E402

XL = os.path.join(AICI, "excel_export")
IESIRE = os.path.join(REPO, "caf", "CAF teme si referate.pdf")
LAT = 1400  # latimea paginii scanate in PDF (px), ~170 dpi
K = LAT / 800
PW, PH = 595.0, 842.0  # A4 in puncte
PT = PW / LAT  # puncte pe pixel
CALITATE = 76
DIAG = False


def extrage(cale):
    d = pymupdf.open(cale)
    return [Image.open(io.BytesIO(d.extract_image(p.get_images(full=True)[0][0])["image"])).convert("RGB") for p in d]


def fara_margini(im, frac):
    """scoate marginile care nu sunt hartie (fundalul negru / covorul prins in scan)"""
    a = np.asarray(im).astype(np.int16)
    h, w, _ = a.shape
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    lum = a.mean(2)
    rau = (lum < 105) | ((r > b + 28) & (lum < 215)) | ((g > b + 28) & (lum < 215))
    zona = np.zeros((h, w), bool)
    m = int(frac * w)
    zona[:m] = zona[-int(1.6 * m):] = True
    zona[:, :m] = zona[:, -m:] = True
    rau = nd.binary_closing(rau & zona, iterations=3, border_value=1) & zona
    et, _ = nd.label(rau)
    la_margine = np.unique(np.concatenate([et[:2].ravel(), et[-2:].ravel(), et[:, :2].ravel(), et[:, -2:].ravel()]))
    rau = np.isin(et, la_margine[la_margine > 0])
    rau = nd.binary_dilation(rau, iterations=7)
    out = a.copy()
    out[rau] = 250
    return Image.fromarray(out.astype(np.uint8)), rau


def alb(im, rau):
    """hartia devine alba uniform (umbrele scanului dispar), cerneala ramane"""
    a = np.asarray(im).astype(np.float32)
    h, w, _ = a.shape
    mic = np.asarray(im.resize((w // 8, h // 8), Image.BOX)).astype(np.float32)
    fund = np.stack([nd.gaussian_filter(nd.percentile_filter(mic[..., c], 80, size=15), 6) for c in range(3)], -1)
    fund = np.asarray(Image.fromarray(np.clip(fund, 1, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32)
    n = np.clip(a / np.maximum(fund, 60) * 255 * 1.035, 0, 255)
    n[rau] = 255
    n = 255 * (n / 255) ** 1.35  # scrisul putin mai inchis
    # dungile ramase pe marginea foii: componente lipite de margine sau linii lungi si subtiri de-a lungul ei
    m = int(0.03 * w)
    et, _ = nd.label(n.mean(2) < 236, structure=np.ones((3, 3)))
    for e, s in enumerate(nd.find_objects(et), 1):
        y0, y1, x0, x1 = s[0].start, s[0].stop, s[1].start, s[1].stop
        hh, ww = y1 - y0, x1 - x0
        lat = x1 <= m or x0 >= w - m
        vert = y1 <= m or y0 >= h - int(1.6 * m)
        lipit = min(x0, w - x1, y0, h - y1) < 10
        lunga = (lat and hh > 45 and hh > 4 * ww) or (y0 >= h - int(1.6 * m) and ww > 45 and ww > 4 * hh)  # nu si sus: chenarul „2 pasi"
        if (lat or vert) and (lipit or lunga):
            # litera atinge rar marginea; se scrie in raport ca sa se verifice
            c = n[s][et[s] == e]
            if not lipit and DIAG:
                print(f"   dunga: x {x0 / w * 800:.0f}-{x1 / w * 800:.0f}, y {y0 / w * 800:.0f}-{y1 / w * 800:.0f}, B-R {c[:, 2].mean() - c[:, 0].mean():.0f}, lum {c.mean():.0f}")
            if c[:, 2].mean() - c[:, 0].mean() > 22 and max(hh, ww) < 90 and len(c) > 60:
                print(f"   sters langa margine: x {x0 / w * 800:.0f}-{x1 / w * 800:.0f}, y {y0 / w * 800:.0f}-{y1 / w * 800:.0f}")
            p = nd.binary_dilation(np.pad(et[s] == e, 3), iterations=3)
            yy, xx = np.where(p)
            yy, xx = yy + y0 - 3, xx + x0 - 3
            k = (yy >= 0) & (yy < h) & (xx >= 0) & (xx < w)
            n[yy[k], xx[k]] = 255
    return Image.fromarray(n.astype(np.uint8))


def pagina_scan(im):
    im, rau = fara_margini(im, 0.03)
    return alb(im, rau).resize((LAT, round(im.height * LAT / im.width)), Image.LANCZOS)


def cusatura(im, y0, y1, prin=None):
    """drumul stanga-dreapta prin banda [y0, y1] (px la 800) care trece prin cat mai putina cerneala;
    prin = (x, y) obliga drumul sa treaca pe acolo (de ex. pe sub o virgula)"""
    a, b = int(y0 * K), int(y1 * K)
    g = 255 - np.asarray(im.convert("L")).astype(np.float32)[a:b]
    cost = np.where(g > 28, g, 0) + 0.02
    cost = nd.maximum_filter(cost, size=(5, 3))
    if prin:
        cost[np.arange(b - a) != int(prin[1] * K) - a, int(prin[0] * K)] = 1e6
    n, w = cost.shape
    ac, ant = cost[:, 0].copy(), np.zeros((n, w), np.int32)
    idx = np.arange(n)
    for x in range(1, w):
        best, arg = ac.copy(), idx.copy()
        for d in (-2, -1, 1, 2):
            v = np.full(n, np.inf, np.float32)
            if d > 0:
                v[d:] = ac[:-d]
            else:
                v[:d] = ac[-d:]
            v += 0.03 * abs(d)
            mai = v < best
            best[mai], arg[mai] = v[mai], (idx - d)[mai]
        ant[:, x] = arg
        ac = best + cost[:, x]
    y = np.zeros(w, np.int32)
    y[-1] = int(ac.argmin())
    for x in range(w - 1, 0, -1):
        y[x - 1] = ant[y[x], x]
    peste = int((g[y, np.arange(w)] > 60).sum())
    return y + a, peste


def bucati(im, benzi):
    """taie pagina la benzile date; intoarce len(benzi)+1 bucati, fiecare cu restul facut alb"""
    h, w = im.height, im.width
    linii = [np.zeros(w, np.int32)]
    for y0, y1, *prin in benzi:
        c, peste = cusatura(im, y0, y1, *prin)
        if peste:
            print(f"   atentie: taietura {y0}-{y1} trece prin {peste} px de cerneala")
        linii.append(c)
    linii.append(np.full(w, h, np.int32))
    a = np.asarray(im)
    yy = np.arange(h)[:, None]
    rez = []
    for s, j in zip(linii, linii[1:]):
        p = np.where(((yy >= s) & (yy < j))[..., None], a, 255).astype(np.uint8)
        rez.append(Image.fromarray(p[int(s.min()):int(j.max())]))
    return rez


def strange(im, sus=True, jos=True, pad=8):
    """scoate randurile goale de sus / jos"""
    g = np.asarray(im.convert("L")) < 190
    r = np.where(nd.uniform_filter1d(g.sum(1).astype(float), 3) > 2)[0]
    y0 = max(0, r[0] - pad) if sus else 0
    y1 = min(im.height, r[-1] + pad) if jos else im.height
    return im.crop((0, y0, im.width, y1))


# ---------------------------------------------------------------- asezarea in pagina
class Doc:
    def __init__(self):
        self.d = pymupdf.open()
        self.cuprins = []
        self.xl = {}
        self.p = None
        self.y = 0.0

    def capitol(self, nume):
        self.cuprins.append([1, nume, self.d.page_count + 1])

    def noua(self, sus=34):
        self.p = self.d.new_page(width=PW, height=PH)
        self.y = sus

    def jpeg(self, im):
        b = io.BytesIO()
        im.save(b, "JPEG", quality=CALITATE, optimize=True, dpi=(170, 170))
        return b.getvalue()

    def intreaga(self, im):
        self.noua(0)
        s = min(PW / im.width, PH / im.height)
        w, h = im.width * s, im.height * s
        self.p.insert_image(pymupdf.Rect((PW - w) / 2, 0, (PW + w) / 2, h), stream=self.jpeg(im))

    def scan(self, im, dupa=8):
        h = im.height * PT
        assert self.y + h <= PH + 2, f"nu incape bucata: {self.y + h:.0f}"
        self.p.insert_image(pymupdf.Rect(0, self.y, PW, self.y + h), stream=self.jpeg(im))
        self.y += h + dupa

    def zona(self, nume):
        """dreptunghiul ocupat in PDF-ul exportat din Excel"""
        if nume not in self.xl:
            d = pymupdf.open(os.path.join(XL, nume + ".pdf"))
            pm = d[0].get_pixmap(dpi=144)
            a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.width, pm.n)[..., :3].min(2) < 250
            r, c = np.where(a.any(1))[0], np.where(a.any(0))[0]
            self.xl[nume] = (d, pymupdf.Rect(c[0] / 2 - 1, r[0] / 2 - 1, c[-1] / 2 + 1.5, r[-1] / 2 + 1.5))
        return self.xl[nume]

    def excel(self, *nume, et=None, lat=520, marime=1.0, dupa=14, x0=None):
        """unul sau mai multe tabele / grafice pe acelasi rand, cel mult `lat` puncte latime in total"""
        z = [self.zona(n) for n in nume]
        gol = 12
        s = min(marime, (lat - gol * (len(z) - 1)) / sum(r.width for _, r in z))
        tot = sum(r.width * s for _, r in z) + gol * (len(z) - 1)
        h = max(r.height * s for _, r in z)
        assert self.y + h <= PH - 8, f"nu incape {nume}: {self.y + h:.0f}"
        x = (PW - tot) / 2 if x0 is None else x0
        if et:
            self.p.insert_text((max(14, x - 20), self.y + 10), et, fontname="helv", fontsize=11)
        for d, r in z:
            self.p.show_pdf_page(pymupdf.Rect(x, self.y, x + r.width * s, self.y + r.height * s), d, 0, clip=r)
            x += r.width * s + gol
        self.y += h + dupa


# ---------------------------------------------------------------- L3: dreptele pe foile milimetrice
def foaie_cu_dreapta(im, puncte, cal, prin_origine=False):
    """cal = 3 repere (x, y, px la 800, py la 800); dreapta de regresie se trage de la marginea de jos a axei y"""
    a = np.asarray(im).astype(int).copy()
    m = int(0.022 * im.width)
    # marginea scanului (in afara caroiajului) ia culoarea hartiei de langa ea
    a[:, :m] = nd.gaussian_filter1d(np.median(a[:, m:m + 9], 1), 9, axis=0)[:, None]
    a[:, -m:] = nd.gaussian_filter1d(np.median(a[:, -m - 9:-m], 1), 9, axis=0)[:, None]
    a[:m] = nd.gaussian_filter1d(np.median(a[m:m + 9], 0), 9, axis=0)[None]
    a[-m:] = nd.gaussian_filter1d(np.median(a[-m - 9:-m], 0), 9, axis=0)[None]
    k = im.width / 800
    d = np.array(puncte)
    A = np.linalg.solve(np.array([[c[0], c[1], 1] for c in cal], float), np.array([[c[2] * k, c[3] * k] for c in cal]))
    et, n = nd.label(a[..., 0] < 175, structure=np.ones((3, 3)))
    arie = nd.sum(et > 0, et, range(1, n + 1))
    cm = np.array(nd.center_of_mass(et > 0, et, range(1, n + 1)))[:, ::-1][(arie >= 8) & (arie < 220)]
    X = np.c_[d, np.ones(len(d))]
    for r in (26, 20, 20, 20):  # coordonatele se aliniaza la punctele desenate de Traian
        dist = np.linalg.norm(cm[None] - (X @ A)[:, None], axis=2)
        j, g = dist.argmin(1), dist.min(1) < r
        A = np.linalg.lstsq(X[g], cm[j][g], rcond=None)[0]
    if prin_origine:
        m, b = (d[:, 0] * d[:, 1]).sum() / (d[:, 0] ** 2).sum(), 0.0
    else:
        m, b = np.polyfit(d[:, 0], d[:, 1], 1)
    (xmin, ymin), xmax, ymax = cal[0][:2], cal[1][0], cal[2][1]
    xa = max(xmin, (ymin - b) / m)
    xb = min(xmax, (ymax - b) / m)
    cap = np.array([[xa, m * xa + b, 1], [xb, m * xb + b, 1]]) @ A
    # culoarea pixului = cea a axei y
    x0, y0, y1 = int(cal[0][2] * k), int((cal[2][3] + 60) * k), int((cal[0][3] - 60) * k)
    banda = a[y0:y1, x0 - 10:x0 + 11]
    cul = np.median(np.array([r[r.sum(1).argmin()] for r in banda]), 0)
    cul = np.array([min(cul[0], cul[2] - 35), min(cul[1], cul[2] - 45), cul[2]])  # violetul pixului, fara galbenul caroiajului
    print("   culoare pix", cul)
    S = 4
    masca = Image.new("L", (im.width * S, im.height * S), 0)
    ImageDraw.Draw(masca).line([tuple(v * S for v in cap[0]), tuple(v * S for v in cap[1])], fill=255, width=round(2.3 * S))
    masca = masca.resize(im.size, Image.BOX).filter(ImageFilter.GaussianBlur(0.6))
    rng = np.random.default_rng(3)
    zg = nd.gaussian_filter(rng.normal(0, 1, (im.height, im.width)), 1.5)
    al = np.asarray(masca).astype(np.float32) / 255 * np.clip(0.92 + zg * 0.25, 0.6, 1)
    out = a * (1 - al[..., None]) + cul * al[..., None]
    print(f"   puncte gasite {int(g.sum())}/24; dreapta: panta {m:.6g}, termen liber {b:.5g}")
    rez = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
    return rez.resize((LAT, round(rez.height * LAT / rez.width)), Image.LANCZOS)


# ---------------------------------------------------------------- documentul
def construieste():
    T = [None] + [pagina_scan(p) for p in extrage(os.path.join(REPO, "caf", "teme", "teme_lucrari.pdf"))]
    M = extrage(os.path.join(REPO, "caf", "Lucrarea 3", "foaie-milimetrica.pdf"))
    D = Doc()

    for nume, pag in (("Tema 1", (1, 2)), ("Tema 2", (3, 4)), ("Tema 3", (5, 6)), ("Tema 4", (7, 8))):
        D.capitol(nume)
        for p in pag:
            D.intreaga(T[p])

    # ---- L1: pag. 9, 10, 12 din scan (12 e continuarea lui 10)
    D.capitol("Lucrarea 1")
    D.intreaga(T[9])
    a, _, b, c = bucati(T[10], [(350, 376), (616, 640), (752, 784)])  # _ = tabelul mazgalit, scos complet
    D.noua(0)
    D.scan(strange(a, sus=False), 6)
    D.excel("L1_2", lat=545, dupa=8)
    D.scan(strange(b), 6)
    D.excel("L1_3", lat=545, dupa=8)
    D.scan(strange(c))
    a, b = bucati(T[12], [(190, 250)])
    D.noua(0)
    D.scan(strange(a, sus=False), 10)
    D.excel("L1_4", dupa=26)
    D.excel("L1_5", et="5)", lat=500, dupa=14)
    D.excel("L1_5g", lat=500)
    D.noua(24)
    D.scan(strange(b))

    # ---- L2: pag. 11 + Excel
    D.capitol("Lucrarea 2")
    D.intreaga(T[11])
    D.noua()
    D.excel("L2_a", et="1.", marime=0.98, dupa=22)
    D.excel("L2_q", marime=0.98)
    D.noua()
    D.excel("L2_g1", et="2.", lat=510, dupa=22)
    D.excel("L2_g2", et="3.", lat=510, dupa=30)
    D.excel("L2_p1", lat=510)
    D.noua()
    D.excel("L2_p2", lat=510, dupa=26)
    D.excel("L2_pg", lat=530)

    # ---- L3: pag. 13 + foile I, II, III + Excel
    D.capitol("Lucrarea 3")
    D.intreaga(T[13])
    co = C.L3_COORD  # i, t, F, ln t, -ln R, ln(-ln R), z
    D.intreaga(foaie_cu_dreapta(M[0], [(c[1], c[4]) for c in co],
                                ((0, 0, 153, 1030), (1000, 0, 724, 1032), (0, 3.5, 153, 228)), prin_origine=True))
    D.intreaga(foaie_cu_dreapta(M[2], [(c[3], c[5]) for c in co],
                                ((4.5, -3.5, 150, 1014), (7, -3.5, 720, 1013), (4.5, 1.5, 154, 260))))
    D.intreaga(foaie_cu_dreapta(M[1], [(c[1], c[6]) for c in co],
                                ((0, -2, 157, 1054), (1000, -2, 727, 1053), (0, 2, 154, 277))))
    D.noua()
    D.excel("L3_a", dupa=26)
    D.excel("L3_i", lat=510)

    # ---- L4: pag. 14, 15 + Excel
    D.capitol("Lucrarea 4")
    a, _ = bucati(T[14], [(1088, 1112)])  # jos: un inceput de rand taiat de marginea foii
    D.intreaga(a)
    a, b, c, d, e = bucati(T[15], [(66, 112), (170, 215), (556, 592, (556, 578)), (1040, 1085)])
    D.noua(0)
    D.scan(strange(a, sus=False), 8)
    D.excel("L4_1", et="1)", dupa=14)
    D.scan(strange(b), 8)
    D.excel("L4_2", dupa=18)
    D.excel("L4_3", et="3)", dupa=14)
    D.scan(strange(c))
    D.noua(26)
    D.scan(strange(d), 10)
    D.excel("L4_5", dupa=14)
    D.scan(strange(e))

    # ---- L5: pag. 16, 17 + Excel
    D.capitol("Lucrarea 5")
    a, b = bucati(T[16], [(972, 1014)])
    D.noua(0)
    D.scan(strange(a, sus=False))
    D.noua()
    D.excel("L5_1", et="1.", dupa=24)
    D.excel("L5_2", et="2.", dupa=24)
    D.excel("L5_3", et="3.", dupa=20)
    D.excel("L5_3g1", "L5_3g2", lat=545)
    D.noua(26)
    D.scan(strange(b), 10)
    D.excel("L5_4", dupa=24)
    D.scan(strange(bucati(T[17], [(155, 185)])[0]), 10)
    D.excel("L5_5")

    D.d.set_toc(D.cuprins)
    D.d.set_metadata({"title": "CAF - teme si referate", "author": "File-Mitita Traian, 441A"})
    return D


if __name__ == "__main__":
    D = construieste()
    D.d.save(IESIRE, garbage=4, deflate=True)
    print("scris", IESIRE, D.d.page_count, "pagini", round(os.path.getsize(IESIRE) / 1e6, 1), "MB", D.cuprins)
    if "--separate" in sys.argv:
        loc = sys.argv[sys.argv.index("--separate") + 1]
        os.makedirs(loc, exist_ok=True)
        cap = D.cuprins + [[1, "", D.d.page_count + 1]]
        for (_, nume, p), (_, _, q) in zip(cap, cap[1:]):
            s = pymupdf.open()
            s.insert_pdf(D.d, from_page=p - 1, to_page=q - 2)
            f = os.path.join(loc, f"CAF {nume} - File-Mitita Traian 441A.pdf")
            s.save(f, garbage=4, deflate=True)
            print("scris", f, s.page_count, "pagini", round(os.path.getsize(f) / 1e6, 1), "MB")
