"""Calculele pentru referatele CAF L1-L5 (valorile care apar in foile de copiat si in grafice)."""
import math
from statistics import NormalDist

# ---------------------------------------------------------------- L1
PACC = [0.99, 0.95, 0.90, 0.75, 0.50, 0.25, 0.10, 0.05, 0.01]


def poi_cdf(c, m):
    return sum(math.exp(-m) * m ** k / math.factorial(k) for k in range(c + 1))


def p_for_pa(n, c, pa):
    """p (%) la care Pacc = pa pentru planul (n, c), cu Poisson (ca Tabelul X din MIL-STD-105E)."""
    lo, hi = 0.0, 500.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if poi_cdf(c, mid) > pa:
            lo = mid
        else:
            hi = mid
    return 100 * (lo + hi) / 2 / n


# N = 5000 -> litera L; AQL 0,15 sageata in jos (planul lui M), AQL 10 sageata in sus (planul lui K)
L1_OC = [  # (AQL, n, A)
    (0.15, 315, 1),
    (0.65, 200, 3),
    (2.5, 200, 10),
    (10, 125, 21),
]
L1_OC_P = {aql: [p_for_pa(n, c, pa) for pa in PACC] for aql, n, c in L1_OC}

# ---------------------------------------------------------------- L2
L2_N = 1000
L2_T = list(range(0, 3001, 100))
L2_R = [0, 50, 90, 122, 147, 167, 184, 200, 216, 231, 245, 260, 274, 288, 301, 315, 328, 341, 354, 368,
        380, 392, 405, 417, 430, 444, 460, 480, 505, 535, 575]
L2_DR = [None] + [L2_R[i] - L2_R[i - 1] for i in range(1, len(L2_R))]
L2_NT = [L2_N - r for r in L2_R]
L2_F = [r / L2_N for r in L2_R]
L2_Rel = [1 - f for f in L2_F]
# f si z pe intervalul (ti, ti + 100), puse pe randul lui ti
L2_f = [(L2_NT[i] - L2_NT[i + 1]) / (L2_N * 100) for i in range(len(L2_T) - 1)] + [None]
L2_z = [(L2_NT[i] - L2_NT[i + 1]) / (L2_NT[i] * 100) for i in range(len(L2_T) - 1)] + [None]


def l2_quantila(alfa):
    tinta = alfa * L2_N
    for i in range(1, len(L2_T)):
        if L2_R[i] >= tinta:
            t0, t1, r0, r1 = L2_T[i - 1], L2_T[i], L2_R[i - 1], L2_R[i]
            return t0, t1, r0, r1, t0 + (tinta - r0) / (r1 - r0) * (t1 - t0)
    return None


L2_R500_1500 = L2_Rel[15] / L2_Rel[5]
# orientativ pentru m: mijloacele intervalelor, doar pe cele r = 575 defectate
L2_SUM_TMID = sum(L2_DR[i] * (L2_T[i] - 50) for i in range(1, len(L2_T)))
L2_M_DEFECTATE = L2_SUM_TMID / L2_R[-1]
L2_M_MIN = (L2_SUM_TMID + (L2_N - L2_R[-1]) * 3000) / L2_N

# problema: n = 200, trunchiata la 1000 h
P_N = 200
P_INT = [(0, 100, 5), (100, 200, 7), (200, 400, 3), (400, 600, 2), (600, 800, 3), (800, 1000, 4)]
P_T = [0, 100, 200, 400, 600, 800, 1000]
P_R = [0]
for a, b, d in P_INT:
    P_R.append(P_R[-1] + d)
P_NT = [P_N - r for r in P_R]
P_Rel = [n / P_N for n in P_NT]
P_Z = [d / (P_NT[k] * (b - a)) for k, (a, b, d) in enumerate(P_INT)]

# ---------------------------------------------------------------- L3
L3_T = [115, 232, 328, 368, 393, 404, 421, 457, 483, 511, 527, 540, 560, 572, 598, 605, 619, 633, 660, 681,
        736, 791, 942, 1000]
L3_N = 24
L3_F = [i / (L3_N + 1) for i in range(1, L3_N + 1)]
L3_LAMBDA = 0.001821
L3_BETA = 2.974
L3_ALFA = 1.953e8
L3_ETA = L3_ALFA ** (1 / L3_BETA)
L3_MU = 549.0
L3_SIGMA = 205.08
ND = NormalDist()
L3_COORD = [  # i, t, F, ln t, -ln R, ln(-ln R), z
    (i + 1, t, F, math.log(t), -math.log(1 - F), math.log(-math.log(1 - F)), ND.inv_cdf(F))
    for i, (t, F) in enumerate(zip(L3_T, L3_F))
]


def l3_dmax():
    """Ecartul maxim |i/n - F(ti)|, ca aplicatia EMI."""
    rez = {}
    for nume, F in (
        ("exp", lambda t: 1 - math.exp(-L3_LAMBDA * t)),
        ("weibull", lambda t: 1 - math.exp(-t ** L3_BETA / L3_ALFA)),
        ("normal", lambda t: NormalDist(L3_MU, L3_SIGMA).cdf(t)),
    ):
        rez[nume] = max(abs((i + 1) / L3_N - F(t)) for i, t in enumerate(L3_T))
    return rez


L3_DMAX = l3_dmax()

# ---------------------------------------------------------------- L4
L4_EX1_R = math.exp(-1000 * 1e-5 * 50)
L4_EX1_M = 1 / (1000 * 1e-5)
_l1, _l2, _t = 3e-5, 5e-5, 1000
L4_EX2 = dict(R1=math.exp(-_l1 * _t), R2=math.exp(-_l2 * _t))
L4_EX2["Rp"] = 1 - (1 - L4_EX2["R1"]) * (1 - L4_EX2["R2"])
L4_EX2["mp"] = 1 / _l1 + 1 / _l2 - 1 / (_l1 + _l2)
L4_EX2["ms"] = 1 / (_l1 + _l2)
L4_EX2["Rs"] = math.exp(-(_l1 + _l2) * _t)
_r = 0.98
L4_EX3 = dict(RBC=_r * _r)
L4_EX3["Rpar"] = 1 - (1 - L4_EX3["RBC"]) ** 2
L4_EX3["Rsus"] = _r * L4_EX3["Rpar"]
L4_EX3["Rjos"] = _r ** 3
L4_EX3["R"] = 1 - (1 - L4_EX3["Rsus"]) * (1 - L4_EX3["Rjos"])
_p, _q = 0.7, 0.3
L4_EX5 = dict(Ra=1 - _q * (1 - _p ** 4))
L4_EX5["P3"] = _p ** 3 + 3 * _p ** 2 * _q
L4_EX5["P1"] = 3 * _p * _q ** 2
L4_EX5["P0"] = _q ** 3
L4_EX5["c3"] = (1 - _q ** 3) ** 2
L4_EX5["c1"] = 1 - (1 - (1 - _q ** 2) ** 2) * (1 - _p ** 2)
L4_EX5["c0"] = 1 - (1 - _p ** 2) ** 3
L4_EX5["Rp"] = L4_EX5["P3"] * L4_EX5["c3"] + L4_EX5["P1"] * L4_EX5["c1"] + L4_EX5["P0"] * L4_EX5["c0"]
L4_EX5["Rb"] = _p + _q * L4_EX5["Rp"]

# ---------------------------------------------------------------- L5 (lambda in 1e-6 / h, de pe sqconline)
L5_LAMBDA = {
    "R": {"Laborator": 0.000329, "Aerian": 0.009279, "Naval": 0.005785},
    "C": {"Laborator": 0.045481, "Aerian": 1.654289, "Naval": 1.683068},
}
L5_T = list(range(0, 1001, 100))
L5_REL = {c: {m: [math.exp(-l * 1e-6 * t) for t in L5_T] for m, l in d.items()} for c, d in L5_LAMBDA.items()}

if __name__ == "__main__":
    for aql, v in L1_OC_P.items():
        print("OC", aql, [round(x, 3) for x in v])
    print("L2 q", [l2_quantila(a) for a in (0.1, 0.5, 0.9)])
    print("L2 R(500,1500)", L2_R500_1500, "m def", L2_M_DEFECTATE, "m min", L2_M_MIN, L2_SUM_TMID)
    print("P R", P_R, P_NT, P_Rel, [f"{z:.3e}" for z in P_Z])
    print("L3 eta", L3_ETA, L3_DMAX)
    print("L4", L4_EX1_R, L4_EX1_M, L4_EX2, L4_EX3, L4_EX5)
