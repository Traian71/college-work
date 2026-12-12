"""Graficele model pentru referatele CAF (cum trebuie sa arate desenul pe hartia milimetrica / probabilistica)."""
import math
import os
from statistics import NormalDist

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

import calcule as C  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "grafice")
os.makedirs(OUT, exist_ok=True)
CM = 1 / 2.54
MM_MIN, MM_MAJ = "#f6d3b8", "#e39b6b"
plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 9})


def hartie_mm(xlim, ylim, x_per_cm, y_per_cm, xticks, yticks, xlabel, ylabel, fmt_y=None, fmt_x=None):
    """Figura la scara reala: 1 cm din desen = 1 cm pe hartia milimetrica."""
    w = (xlim[1] - xlim[0]) / x_per_cm
    h = (ylim[1] - ylim[0]) / y_per_cm
    ml, mb, mr, mt = 2.3, 1.4, 0.6, 0.5
    fig = plt.figure(figsize=((w + ml + mr) * CM, (h + mb + mt) * CM), dpi=200)
    ax = fig.add_axes([ml / (w + ml + mr), mb / (h + mb + mt), w / (w + ml + mr), h / (h + mb + mt)])
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    for k in range(int(round(w * 10)) + 1):
        x = xlim[0] + k * x_per_cm / 10
        ax.axvline(x, color=MM_MAJ if k % 10 == 0 else MM_MIN, lw=0.7 if k % 10 == 0 else (0.45 if k % 5 == 0 else 0.25), zorder=0)
    for k in range(int(round(h * 10)) + 1):
        y = ylim[0] + k * y_per_cm / 10
        ax.axhline(y, color=MM_MAJ if k % 10 == 0 else MM_MIN, lw=0.7 if k % 10 == 0 else (0.45 if k % 5 == 0 else 0.25), zorder=0)
    ax.set_xticks(xticks)
    ax.set_yticks(yticks)
    if fmt_y:
        ax.set_yticklabels([fmt_y(v) for v in yticks])
    if fmt_x:
        ax.set_xticklabels([fmt_x(v) for v in xticks])
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    for s in ax.spines.values():
        s.set_color("#444")
    return fig, ax


def salveaza(fig, nume):
    fig.savefig(os.path.join(OUT, nume), dpi=200)
    plt.close(fig)


def virgula(v, nd=1):
    return f"{v:.{nd}f}".replace(".", ",")


# ------------------------------------------------------------------ L1: caracteristicile operative
def l1_oc():
    fig, ax = hartie_mm((0, 28), (0, 1), 2, 0.1, list(range(0, 29, 2)), [i / 10 for i in range(11)],
                        "p [%]", "Pacc", fmt_y=lambda v: virgula(v))
    stil = {0.15: "o-", 0.65: "s-", 2.5: "^-", 10: "D-"}
    for aql, n, c in C.L1_OC:
        ax.plot(C.L1_OC_P[aql], C.PACC, stil[aql], ms=3, lw=1, color="k",
                label=f"AQL = {virgula(aql, 2 if aql < 1 else 1)} % (n = {n}, A = {c})")
    ax.legend(loc="upper right", fontsize=7.5, framealpha=1)
    salveaza(fig, "L1_OC.png")


# ------------------------------------------------------------------ L2
def l2():
    fig, ax = hartie_mm((0, 3000), (0, 1), 200, 0.1, list(range(0, 3001, 200)), [i / 10 for i in range(11)],
                        "t [h]", "F(t), R(t)", fmt_y=lambda v: virgula(v))
    ax.plot(C.L2_T, C.L2_F, "o-", ms=2.2, lw=0.9, color="k", label="F(t) estimat")
    ax.plot(C.L2_T, C.L2_Rel, "s--", ms=2.2, lw=0.9, color="k", label="R(t) estimat")
    ax.legend(loc="center", bbox_to_anchor=(0.3, 0.5), fontsize=8, framealpha=1)
    salveaza(fig, "L2_F_R.png")

    fig, ax = hartie_mm((0, 3000), (0, 9e-4), 200, 1e-4, list(range(0, 3001, 200)), [i * 1e-4 for i in range(10)],
                        "t [h]", "f(t), z(t)  [10⁻⁴ h⁻¹]", fmt_y=lambda v: f"{v * 1e4:.0f}")
    tm = [t + 50 for t in C.L2_T[:-1]]
    ax.plot(tm, C.L2_f[:-1], "o-", ms=2.2, lw=0.9, color="k", label="f(t, t+Δt)")
    ax.plot(tm, C.L2_z[:-1], "s--", ms=2.2, lw=0.9, color="k", label="z(t, t+Δt)")
    ax.legend(loc="upper center", fontsize=8, framealpha=1)
    salveaza(fig, "L2_f_z.png")

    fig, ax = hartie_mm((0, 1000), (0.86, 1.0), 100, 0.02, list(range(0, 1001, 100)),
                        [0.86 + 0.02 * i for i in range(8)], "t [h]", "R(t)", fmt_y=lambda v: virgula(v, 2))
    ax.plot(C.P_T, C.P_Rel, "o-", ms=3, lw=1, color="k")
    salveaza(fig, "L2P_R.png")

    fig, ax = hartie_mm((0, 1000), (0, 4e-4), 100, 0.5e-4, list(range(0, 1001, 100)),
                        [i * 0.5e-4 for i in range(9)], "t [h]", "z(t)  [10⁻⁴ h⁻¹]", fmt_y=lambda v: virgula(v * 1e4))
    for (a, b, _), z in zip(C.P_INT, C.P_Z):
        ax.plot([a, b], [z, z], "k-", lw=1.4)
    for k in range(len(C.P_INT) - 1):
        ax.plot([C.P_INT[k][1]] * 2, [C.P_Z[k], C.P_Z[k + 1]], "k:", lw=0.8)
    salveaza(fig, "L2P_z.png")


# ------------------------------------------------------------------ L3: cele 3 hartii probabilistice
VERDE, ROSU = "#1f9d55", "#d9534f"


def l3():
    nd = NormalDist()
    t = C.L3_T
    F = C.L3_F

    # exponentiala: R pe scara logaritmica, t liniar
    fig, ax = plt.subplots(figsize=(8.5 * CM * 1.6, 10 * CM * 1.6), dpi=200)
    ax.set_yscale("log")
    ax.set_xlim(0, 1000)
    ax.set_ylim(1, 100)
    ax.set_xticks(range(0, 1001, 100))
    yt = [1, 2, 3, 4, 5, 6, 8, 10, 20, 30, 40, 50, 60, 70, 80, 100]
    ax.set_yticks(yt)
    ax.set_yticklabels([str(v) for v in yt])
    ax.minorticks_off()
    ax.grid(True, which="both", color=VERDE, lw=0.4)
    ax.axhline(36.8, color=ROSU, lw=0.8, ls="--")
    ax.text(1005, 36.8, "36,8 %\n(t = 1/λ)", fontsize=6.5, va="center", color=ROSU)
    ax.plot(t, [100 * (1 - f) for f in F], "ko", ms=3.2, label="puncte (tᵢ, R̂ = 100 − 4i %)")
    xs = list(range(0, 1001, 10))
    ax.plot(xs, [100 * math.exp(-C.L3_LAMBDA * x) for x in xs], "k-", lw=1, label="dreapta R = e^(−λt), λ = 0,001821 h⁻¹")
    ax.set_xlabel("t [h]  (axa liniară)")
    ax.set_ylabel("R(t) [%]  (axa logaritmică)")
    ax.legend(fontsize=6.5, loc="lower left", framealpha=1)
    ax.set_title("Hârtia exponențială: punctele NU stau pe o dreaptă", fontsize=8)
    fig.tight_layout()
    salveaza(fig, "L3_exp.png")

    # Weibull: x = ln t (o decada 100-1000), y = ln(-ln(1-F))
    def yw(p):
        return math.log(-math.log(1 - p))

    fig, ax = plt.subplots(figsize=(8.5 * CM * 1.6, 10 * CM * 1.6), dpi=200)
    ax.set_xscale("log")
    ax.set_xlim(100, 1000)
    pct = [1, 2, 3, 5, 10, 20, 30, 40, 50, 63.2, 70, 80, 90, 95, 99]
    ax.set_ylim(yw(0.01), yw(0.99))
    ax.set_yticks([yw(p / 100) for p in pct])
    ax.set_yticklabels([("63,2" if p == 63.2 else str(p)) for p in pct])
    xt = list(range(100, 1001, 100))
    ax.set_xticks(xt)
    ax.set_xticklabels(["" if v in (700, 900) else str(v) for v in xt])
    ax.minorticks_off()
    ax.grid(True, color=VERDE, lw=0.4)
    ax.axhline(yw(0.632), color=ROSU, lw=0.8, ls="--")
    ax.plot(t, [yw(f) for f in F], "ko", ms=3.2, label="puncte (tᵢ, F̂ = i/25)")
    xs = [100 * 10 ** (k / 100) for k in range(101)]
    ax.plot(xs, [C.L3_BETA * math.log(x / C.L3_ETA) for x in xs], "k-", lw=1,
            label=f"dreapta: β ≈ {virgula(C.L3_BETA, 2)}, η ≈ {C.L3_ETA:.0f} h")
    ax.axvline(C.L3_ETA, color=ROSU, lw=0.8, ls="--")
    ax.text(C.L3_ETA * 1.02, yw(0.015), "η ≈ 613 h", color=ROSU, fontsize=7)
    ax.set_xlabel("t [h]  (o decadă: 100 … 1000)")
    ax.set_ylabel("F(t) [%]")
    ax.legend(fontsize=6.5, loc="upper left", framealpha=1)
    ax.set_title("Hârtia Weibull: punctele stau cel mai bine pe dreaptă", fontsize=8)
    fig.tight_layout()
    salveaza(fig, "L3_weibull.png")

    # normala: y = z(F)
    fig, ax = plt.subplots(figsize=(8.5 * CM * 1.6, 10 * CM * 1.6), dpi=200)
    ax.set_xlim(0, 1100)
    pct = [1, 2, 5, 10, 20, 30, 40, 50, 60, 70, 80, 90, 95, 98, 99]
    ax.set_ylim(nd.inv_cdf(0.01), nd.inv_cdf(0.99))
    ax.set_yticks([nd.inv_cdf(p / 100) for p in pct])
    ax.set_yticklabels([str(p) for p in pct])
    ax.set_xticks(range(0, 1101, 100))
    ax.grid(True, color=VERDE, lw=0.4)
    ax.plot(t, [nd.inv_cdf(f) for f in F], "ko", ms=3.2, label="puncte (tᵢ, F̂ = i/25)")
    xs = list(range(0, 1101, 10))
    ax.plot(xs, [(x - C.L3_MU) / C.L3_SIGMA for x in xs], "k-", lw=1, label="dreapta: μ = 549 h, σ ≈ 205 h")
    ax.axhline(0, color=ROSU, lw=0.8, ls="--")
    ax.axvline(C.L3_MU, color=ROSU, lw=0.8, ls="--")
    ax.text(C.L3_MU + 10, nd.inv_cdf(0.015), "μ = 549 h (la 50 %)", color=ROSU, fontsize=7)
    ax.set_xlabel("t [h]  (axa liniară)")
    ax.set_ylabel("F(t) [%]")
    ax.legend(fontsize=6.5, loc="upper left", framealpha=1)
    ax.set_title("Hârtia normală: aproape de dreaptă (abatere mai mare la capete)", fontsize=8)
    fig.tight_layout()
    salveaza(fig, "L3_normal.png")


# ------------------------------------------------------------------ L3 pe milimetric simplu (coordonatele liniarizate)
def l3_mm():
    t = C.L3_T
    co = C.L3_COORD  # i, t, F, ln t, -ln R, ln(-ln R), z

    fig, ax = hartie_mm((0, 1000), (0, 3.5), 100, 0.25, list(range(0, 1001, 100)), [k * 0.5 for k in range(8)],
                        "t [h]", "y = −ln R̂(t)", fmt_y=lambda v: virgula(v))
    ax.plot(t, [c[4] for c in co], "ko", ms=3)
    ax.plot([0, 1000], [0, C.L3_LAMBDA * 1000], "k-", lw=1, label="dreapta y = λt, λ = 0,001821 h⁻¹")
    ax.legend(loc="upper left", fontsize=7.5, framealpha=1)
    salveaza(fig, "L3_mm_exp.png")

    def fx(v):
        return virgula(v)

    fig, ax = hartie_mm((4.6, 7.0), (-3.5, 1.5), 0.2, 0.5, [4.6 + 0.2 * k for k in range(13)],
                        [-3.5 + 0.5 * k for k in range(11)], "x = ln t", "y = ln(−ln R̂(t))", fmt_y=fx, fmt_x=fx)
    ax.plot([c[3] for c in co], [c[5] for c in co], "ko", ms=3)
    ln_eta = math.log(C.L3_ETA)
    x0, x1 = ln_eta - 3.5 / C.L3_BETA, ln_eta + 1.5 / C.L3_BETA
    ax.plot([x0, x1], [-3.5, 1.5], "k-", lw=1, label=f"dreapta: panta β ≈ {virgula(C.L3_BETA, 2)}")
    ax.legend(loc="upper left", fontsize=7.5, framealpha=1)
    salveaza(fig, "L3_mm_weibull.png")

    fig, ax = hartie_mm((0, 1000), (-2.5, 2.5), 100, 0.5, list(range(0, 1001, 100)), [-2.5 + 0.5 * k for k in range(11)],
                        "t [h]", "z = Φ⁻¹(F̂(t))", fmt_y=fx)
    ax.plot(t, [c[6] for c in co], "ko", ms=3)
    ta, tb = C.L3_MU - 2.5 * C.L3_SIGMA, C.L3_MU + 2.5 * C.L3_SIGMA
    ax.plot([max(ta, 0), min(tb, 1000)], [(max(ta, 0) - C.L3_MU) / C.L3_SIGMA, (min(tb, 1000) - C.L3_MU) / C.L3_SIGMA],
            "k-", lw=1, label="dreapta: μ = 549 h, σ ≈ 205 h")
    ax.legend(loc="upper left", fontsize=7.5, framealpha=1)
    salveaza(fig, "L3_mm_normal.png")


# ------------------------------------------------------------------ L5
def l5():
    stil = {"Laborator": "o-", "Aerian": "s-", "Naval": "^-"}
    et = {"Laborator": "laborator 20 °C", "Aerian": "aerian 40 °C", "Naval": "naval 60 °C"}
    fig, ax = hartie_mm((0, 1000), (0.999990, 1.0), 100, 0.000001, list(range(0, 1001, 100)),
                        [0.999990 + i * 1e-6 for i in range(11)], "t [h]", "R(t) – rezistor",
                        fmt_y=lambda v: virgula(v, 6))
    for m in ("Laborator", "Aerian", "Naval"):
        ax.plot(C.L5_T, C.L5_REL["R"][m], stil[m], ms=2.5, lw=0.9, color="k", label=et[m])
    ax.legend(loc="lower left", fontsize=7.5, framealpha=1)
    salveaza(fig, "L5_R_rezistor.png")

    fig, ax = hartie_mm((0, 1000), (0.9982, 1.0), 100, 0.0002, list(range(0, 1001, 100)),
                        [0.9982 + i * 0.0002 for i in range(10)], "t [h]", "R(t) – condensator",
                        fmt_y=lambda v: virgula(v, 4))
    for m in ("Laborator", "Aerian", "Naval"):
        ax.plot(C.L5_T, C.L5_REL["C"][m], stil[m], ms=2.5, lw=0.9, color="k", label=et[m])
    ax.legend(loc="lower left", fontsize=7.5, framealpha=1)
    salveaza(fig, "L5_R_condensator.png")


if __name__ == "__main__":
    l1_oc()
    l2()
    l3()
    l3_mm()
    l5()
    print(sorted(os.listdir(OUT)))
