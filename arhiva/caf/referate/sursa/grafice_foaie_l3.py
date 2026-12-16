"""L3: cele 3 grafice model la scara 1:1, pe foaia milimetrica Herlitz A4 a lui Traian.

Foaia (masurata din poza, 16 dec 2026): caroiaj 18 x 28 cm, linii la 1 mm / 5 mm / 1 cm, margini
stanga 2,0 cm, dreapta 1,0 cm, jos 0,8 cm, sus 0,9 cm; semne la 5, 10, 15 cm deasupra si la 5…25 cm in stanga
(masurate de sus). Originea axelor e la 2 cm de marginea stanga si 2 cm de marginea de jos a caroiajului.
Iesire: caf/Lucrarea 3/CAF L3 graficul N model.pdf (N = 1, 2, 3), cate o pagina A4.
"""
import math
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.collections import LineCollection  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

import calcule as C  # noqa: E402

AICI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(AICI, "..", "..", "..", "..", "caf", "Lucrarea 3"))
CM = 1 / 2.54
PAG_W, PAG_H = 21.0, 29.7
GX, GY, GW, GH = 2.0, 0.8, 18.0, 28.0  # caroiajul pe pagina (cm)
OX, OY = GX + 2.0, GY + 2.0  # originea axelor pe pagina (cm)
FIN, MED, MAJ = "#fbe0c8", "#f5bf93", "#ee9d5f"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "mathtext.fontset": "dejavusans"})


def virgula(v, nd=1):
    return f"{v:.{nd}f}".replace(".", ",").replace("-", "−")


def foaie():
    fig = plt.figure(figsize=(PAG_W * CM, PAG_H * CM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, PAG_W)
    ax.set_ylim(0, PAG_H)
    ax.set_axis_off()
    linii = {FIN: [], MED: [], MAJ: []}
    for k in range(int(GW * 10) + 1):
        c = MAJ if k % 10 == 0 else (MED if k % 5 == 0 else FIN)
        linii[c].append([(GX + k / 10, GY), (GX + k / 10, GY + GH)])
    for k in range(int(GH * 10) + 1):
        c = MAJ if k % 10 == 0 else (MED if k % 5 == 0 else FIN)
        linii[c].append([(GX, GY + k / 10), (GX + GW, GY + k / 10)])
    for c, lw in ((FIN, 0.15), (MED, 0.3), (MAJ, 0.55)):
        ax.add_collection(LineCollection(linii[c], colors=c, linewidths=lw, zorder=0))
    ax.add_patch(plt.Rectangle((GX, GY), GW, GH, fill=False, ec=MAJ, lw=0.9, zorder=0))
    for d in (5, 10, 15):  # semnele de pe marginea de sus
        ax.plot([GX + d] * 2, [GY + GH, GY + GH + 0.3], color=MAJ, lw=0.6)
    for d in (5, 10, 15, 20, 25):  # semnele din stanga, masurate de sus
        ax.plot([GX - 0.3, GX], [GY + GH - d] * 2, color=MAJ, lw=0.6)
    return fig, ax


def axe(ax, lx, ly, xt, yt, titlu_x, titlu_y):
    """lx, ly = lungimea axelor in cm; xt / yt = [(pozitie cm, eticheta)]."""
    for a, b in (((OX, OY), (OX + lx + 0.6, OY)), ((OX, OY), (OX, OY + ly + 0.6))):
        ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", lw=0.9, color="k", mutation_scale=9,
                                                        shrinkA=0, shrinkB=0))
    for p, e in xt:
        ax.plot([OX + p] * 2, [OY - 0.12, OY + 0.12], "k-", lw=0.8)
        ax.text(OX + p, OY - 0.3, e, ha="center", va="top", fontsize=8)
    for p, e in yt:
        ax.plot([OX - 0.12, OX + 0.12], [OY + p] * 2, "k-", lw=0.8)
        ax.text(OX - 0.25, OY + p, e, ha="right", va="center", fontsize=8)
    ax.text(OX + lx + 0.6, OY - 0.75, titlu_x, ha="right", va="top", fontsize=9)
    ax.text(OX + 0.25, OY + ly + 0.6, titlu_y, ha="left", va="center", fontsize=9)


def puncte(ax, pts):
    ax.plot([OX + x for x, _ in pts], [OY + y for _, y in pts], "o", color="k", ms=2.8, zorder=5)


def dreapta(ax, a, b, eticheta, poz):
    ax.plot([OX + a[0], OX + b[0]], [OY + a[1], OY + b[1]], "k-", lw=0.9, zorder=4)
    ax.text(OX + poz[0], OY + poz[1], eticheta, fontsize=8, ha="left", va="center")


def caseta(ax, x0, y0, w, h, scara, pts, dr):
    """Caseta gri (nu se copiaza): scara si coordonatele punctelor in mm fata de origine."""
    ax.add_patch(FancyBboxPatch((OX + x0, OY + y0), w, h, boxstyle="round,pad=0,rounding_size=0.15",
                                fc="#ececec", ec="#9a9a9a", lw=0.5, zorder=6))
    g = "#333333"
    y = OY + y0 + h - 0.35
    ax.text(OX + x0 + 0.2, y, "Pentru tine (nu se copiază)", fontsize=7, weight="bold", color=g, zorder=7, va="center")
    for r in scara:
        y -= 0.38
        ax.text(OX + x0 + 0.2, y, r, fontsize=6.6, color=g, zorder=7, va="center")
    y -= 0.5
    ax.text(OX + x0 + 0.2, y, "Punctele, în mm de la origine (x →, y ↑):", fontsize=6.6, color=g, zorder=7, va="center")
    y -= 0.42
    col = [0.55, 1.75, 2.95]  # i, x, y in fiecare grupa
    for grupa in (0, 1):
        dx = OX + x0 + 0.2 + grupa * (w / 2)
        for c, e in zip(col, ("i", "x", "y")):
            ax.text(dx + c, y, e, fontsize=6.6, color=g, ha="right", weight="bold", zorder=7, va="center")
    for k in range(12):
        yy = y - 0.36 * (k + 1)
        for grupa in (0, 1):
            i = k + 12 * grupa
            dx = OX + x0 + 0.2 + grupa * (w / 2)
            xm, ym = pts[i][0] * 10, pts[i][1] * 10
            for c, e in zip(col, (str(i + 1), virgula(xm), virgula(ym))):
                ax.text(dx + c, yy, e, fontsize=6.6, color=g, ha="right", zorder=7, va="center")
    yy = y - 0.36 * 13 - 0.15
    ax.text(OX + x0 + 0.2, yy, dr, fontsize=6.6, color=g, zorder=7, va="center")


def salveaza(fig, n):
    fig.savefig(os.path.join(OUT, f"CAF L3 graficul {n} model.pdf"))
    plt.close(fig)


CO = C.L3_COORD  # i, t, F, ln t, -ln R, ln(-ln R), z
T_CM = 1.5 / 100  # 1,5 cm = 100 h (axa t, graficele 1 si 3)


def graficul_1():
    ycm = 6.0  # 3 cm = 0,5
    fig, ax = foaie()
    axe(ax, 15, 21, [(k * 1.5, str(k * 100)) for k in range(11)], [(k * 3, virgula(k * 0.5)) for k in range(8)],
        "t [h]", r"$y = -\ln\,\hat{R}(t)$")
    pts = [(c[1] * T_CM, c[4] * ycm) for c in CO]
    puncte(ax, pts)
    yd = C.L3_LAMBDA * 1000 * ycm
    dreapta(ax, (0, 0), (15, yd), "dreapta y = λt,  λ = 0,001821 h⁻¹", (10.4, 6.0))
    caseta(ax, 0.4, 12.6, 7.6, 8.2,
           ["Axa t: 1,5 cm = 100 h (0 … 1000 h)", "Axa y: 3 cm = 0,5 (0 … 3,5)",
            "Originea: 2 cm de la marginea stângă și",
            "2 cm de la marginea de jos a caroiajului"],
           pts, f"Dreapta: (0; 0) și (150; {virgula(yd * 10)})")
    salveaza(fig, 1)


def graficul_2():
    x0, xcm = 4.5, 6.0  # 3 cm = 0,5
    y0, ycm = -3.5, 4.0  # 2 cm = 0,5
    fig, ax = foaie()
    axe(ax, 15, 20, [(k * 3, virgula(x0 + k * 0.5)) for k in range(6)], [(k * 2, virgula(y0 + k * 0.5)) for k in range(11)],
        r"$x = \ln\,t$", r"$y = \ln(-\ln\,\hat{R}(t))$")
    pts = [((c[3] - x0) * xcm, (c[5] - y0) * ycm) for c in CO]
    puncte(ax, pts)
    ln_eta = math.log(C.L3_ETA)
    xa, xb = ln_eta - 3.5 / C.L3_BETA, ln_eta + 1.5 / C.L3_BETA
    a, b = ((xa - x0) * xcm, 0), ((xb - x0) * xcm, 20)
    dreapta(ax, a, b, "dreapta: panta β ≈ 2,97", (9.6, 2.0))
    caseta(ax, 0.4, 11.8, 7.6, 8.2,
           ["Axa x: 3 cm = 0,5 (4,5 … 7,0)", "Axa y: 2 cm = 0,5 (−3,5 … 1,5)",
            "Originea (4,5; −3,5): 2 cm de la marginea stângă",
            "și 2 cm de la marginea de jos a caroiajului"],
           pts, f"Dreapta: ({virgula(a[0] * 10)}; 0) și ({virgula(b[0] * 10)}; 200)")
    salveaza(fig, 2)


def graficul_3():
    y0, ycm = -2.0, 5.0  # 2,5 cm = 0,5
    fig, ax = foaie()
    axe(ax, 15, 20, [(k * 1.5, str(k * 100)) for k in range(11)], [(k * 2.5, virgula(y0 + k * 0.5)) for k in range(9)],
        "t [h]", r"$z = \Phi^{-1}(\hat{F}(t))$")
    pts = [(c[1] * T_CM, (c[6] - y0) * ycm) for c in CO]
    puncte(ax, pts)
    ta, tb = C.L3_MU + y0 * C.L3_SIGMA, C.L3_MU - y0 * C.L3_SIGMA
    a, b = (ta * T_CM, 0), (tb * T_CM, 20)
    dreapta(ax, a, b, "dreapta: μ = 549 h, σ ≈ 205 h", (9.0, 2.0))
    caseta(ax, 0.4, 11.5, 7.6, 8.2,
           ["Axa t: 1,5 cm = 100 h (0 … 1000 h)", "Axa z: 2,5 cm = 0,5 (−2 … 2)",
            "Originea (0; −2): 2 cm de la marginea stângă",
            "și 2 cm de la marginea de jos a caroiajului"],
           pts, f"Dreapta: ({virgula(a[0] * 10)}; 0) și ({virgula(b[0] * 10)}; 200)")
    salveaza(fig, 3)


if __name__ == "__main__":
    graficul_1()
    graficul_2()
    graficul_3()
    print(sorted(f for f in os.listdir(OUT) if "model" in f))
