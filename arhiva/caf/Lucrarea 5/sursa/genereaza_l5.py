# Genereaza "CAF L5 rezolvare.xlsx" (ruleaza din radacina repo-ului).
# Un sheet pe exercitiu (Ex1..Ex7), fara titluri sau text explicativ (cerinta lui Traian), doar ce cere fisa.
# Ex2-5: λp de pe sqconline.com (MIL-HDBK-217, Resistor / Capacitor MTBF), 3 dec 2026:
#   rezistor RL (fixed, film), calitate R, 0.5 W din 1 W; condensator CK (fixed, ceramic), 1 uF, calitate R, 1 V nominal,
#   5 V aplicat, 100 ohm; laborator = GB 20 °C, aerian = AIF 40 °C, naval = NS 60 °C.
# Ex6-7 (bonus): modelele RDF 2000 (UTE C 80-810), calculate mai jos.
# Variante vechi: genereaza_l5_v1_detaliat.py (cu factori si observatii), v2 = varianta simpla pe un singur sheet (in git).
import math
import openpyxl
from openpyxl.chart import ScatterChart, Reference, Series
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.drawing.line import LineProperties
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment

IESIRE = 'caf/Lucrarea 5/CAF L5 rezolvare.xlsx'

medii = [('Laborator', 20), ('Aerian', 40), ('Naval', 60)]
lR = [0.000329, 0.009279, 0.005785]
lC = [0.045481, 1.654289, 1.683068]
lR_025 = [0.000191, 0.005378, 0.003353]
lC_05 = [0.000124, 0.004505, 0.004583]

gri = PatternFill('solid', fgColor='D9D9D9')
sub = Side(style='thin')
chenar = Border(left=sub, right=sub, top=sub, bottom=sub)
bold = Font(bold=True)
centru = Alignment(horizontal='center', vertical='center', wrap_text=True)

wb = openpyxl.Workbook()
wb.remove(wb.active)


def antet(ws, rand, col, texte):
    for k, txt in enumerate(texte):
        c = ws.cell(rand, col + k, txt)
        c.font = bold
        c.fill = gri
        c.border = chenar
        c.alignment = centru


def celula(ws, rand, col, val, fmt=None):
    c = ws.cell(rand, col, val)
    c.border = chenar
    c.alignment = centru
    if fmt:
        c.number_format = fmt


def latimi(ws, w):
    for k, x in enumerate(w):
        ws.column_dimensions[openpyxl.utils.get_column_letter(k + 1)].width = x


# ---------------------------------------------------------------- Ex1
ws = wb.create_sheet('Ex1')
ws['A1'] = 'Model serie'
gros = Side(style='medium')
col = 1
for k, b in enumerate(['C', 'R', 'R', 'T', 'R', 'R', 'C', 'C']):
    ws.cell(3, col, '→').alignment = centru
    c = ws.cell(3, col + 1, b)
    c.border = Border(left=gros, right=gros, top=gros, bottom=gros)
    c.alignment = centru
    c.font = bold
    col += 2
ws.cell(3, col, '→').alignment = centru
ws.row_dimensions[3].height = 28
latimi(ws, [4, 6] * 8 + [4])
ws.column_dimensions['A'].width = 4

# ---------------------------------------------------------------- Ex2
ws = wb.create_sheet('Ex2')
antet(ws, 1, 1, ['Mediul de funcționare', 'Temperatura (°C)', 'λp (10⁻⁶/h)', ''])
antet(ws, 2, 1, ['', '', 'Rezistor', 'Condensator'])
ws.merge_cells('A1:A2')
ws.merge_cells('B1:B2')
ws.merge_cells('C1:D1')
for k, (m, t) in enumerate(medii):
    celula(ws, 3 + k, 1, m)
    celula(ws, 3 + k, 2, t)
    celula(ws, 3 + k, 3, lR[k], '0.000000')
    celula(ws, 3 + k, 4, lC[k], '0.000000')
latimi(ws, [22, 16, 14, 14])

# ---------------------------------------------------------------- Ex3
ws = wb.create_sheet('Ex3')
antet(ws, 1, 1, ['t (h)', 'Rezistor', '', '', 'Condensator', '', ''])
antet(ws, 2, 1, ['', 'Laborator', 'Aerian', 'Naval', 'Laborator', 'Aerian', 'Naval'])
ws.merge_cells('A1:A2')
ws.merge_cells('B1:D1')
ws.merge_cells('E1:G1')
for i in range(11):
    r = 3 + i
    t = 100 * i
    celula(ws, r, 1, t)
    for j in range(3):
        celula(ws, r, 2 + j, math.exp(-lR[j] * 1e-6 * t), '0.00000000')
        celula(ws, r, 5 + j, math.exp(-lC[j] * 1e-6 * t), '0.000000')


def grafic(nume, col0, ymin, fmt):
    ch = ScatterChart()
    ch.title = nume
    ch.style = 2
    ch.x_axis.title = 't (h)'
    ch.y_axis.title = 'R(t)'
    ch.x_axis.scaling.min = 0
    ch.x_axis.scaling.max = 1000
    ch.x_axis.majorUnit = 200
    ch.y_axis.scaling.min = ymin
    ch.y_axis.scaling.max = 1
    ch.y_axis.number_format = fmt
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.legend.position = 'r'
    ch.title.overlay = False
    ch.x_axis.majorGridlines = None
    ch.y_axis.majorGridlines.spPr = GraphicalProperties(ln=LineProperties(solidFill='D9D9D9'))
    x = Reference(ws, min_col=1, min_row=3, max_row=13)
    for j in range(3):
        s = Series(Reference(ws, min_col=col0 + j, min_row=2, max_row=13), x, title_from_data=True)
        s.marker.symbol = 'circle'
        s.marker.size = 4
        ch.series.append(s)
    ch.width = 12
    ch.height = 7.5
    return ch


ws.add_chart(grafic('Rezistor', 2, 0.99999, '0.000000'), 'A15')
ws.add_chart(grafic('Condensator', 5, 0.998, '0.0000'), 'A31')
latimi(ws, [10] + [13] * 6)

# ---------------------------------------------------------------- Ex4
ws = wb.create_sheet('Ex4')
antet(ws, 1, 1, ['', 'λp Rezistor (10⁻⁶/h)', 'λp Condensator (10⁻⁶/h)'])
var4 = [('Aerian, 40 °C', 0.009279, 1.654289), ('Aerian, 30 °C', 0.008413, 1.077985),
        ('Naval, 60 °C', 0.005785, 1.683068), ('Naval, 30 °C', 0.004390, 0.503060),
        ('Aerian, calitate R', 0.009279, 1.654289), ('Aerian, calitate S', 0.002784, 0.496287)]
for k, (n, a, b) in enumerate(var4):
    celula(ws, 2 + k, 1, n)
    celula(ws, 2 + k, 2, a, '0.000000')
    celula(ws, 2 + k, 3, b, '0.000000')
latimi(ws, [20, 22, 24])

# ---------------------------------------------------------------- Ex5
ws = wb.create_sheet('Ex5')
antet(ws, 1, 1, ['Mediul', 'λp Rezistor (10⁻⁶/h)', '', 'λp Condensator (10⁻⁶/h)', ''])
antet(ws, 2, 1, ['', '0,5 W', '0,25 W', '5 V', '0,5 V'])
ws.merge_cells('A1:A2')
ws.merge_cells('B1:C1')
ws.merge_cells('D1:E1')
for k, (m, t) in enumerate(medii):
    celula(ws, 3 + k, 1, m)
    celula(ws, 3 + k, 2, lR[k], '0.000000')
    celula(ws, 3 + k, 3, lR_025[k], '0.000000')
    celula(ws, 3 + k, 4, lC[k], '0.000000')
    celula(ws, 3 + k, 5, lC_05[k], '0.000000')
latimi(ws, [14, 13, 13, 13, 13])


# ---------------------------------------------------------------- Ex6 (RDF 2000)
def pi_n(n):
    return n ** 0.76 if n <= 8760 else 1.7 * n ** 0.6


# dioda de semnal 1N4148, capsula DO-35: λ0 = 0.07 FIT, λB = 2.5 FIT, Rja = 400 °C/W, πU = 1, neinterfata (πI·λEOS = 0)
# CI bipolar liniar LM741 (N = 20 tranzistoare), fabricat 2020 (a = 22): λ1 = 2.2e-2, λ2 = 3.3 FIT; PDIL 8: λ3 = 9 + 0.09·8;
#   Rja = (0.23 + 0.66K)(10 + 1520/(S+3)), K = 1.4 (convectie naturala); FR4 (16) / epoxy (21.5): πα = 0.06·5.5^1.68
# favorabil: tac = 30 °C, putere mica, functionare permanenta, n = 365 cicluri/an, ΔT = 8 °C (clima Franta)
# nefavorabil: tac = 70 °C, putere mare, pornit/oprit de 2 ori pe zi (n = 730), ΔT = ΔTj/3 + tac − tae (tae = 15 °C);
#   CI folosit ca interfata (cai ferate): λEOS = 100 FIT, πI = 1
K = 1.4
S8 = 8
Rja_ci = (0.23 + 0.66 * K) * (10 + 1520 / (S8 + 3))
l3 = 9 + 0.09 * S8
pa = 0.06 * abs(16 - 21.5) ** 1.68


def dioda(tac, P, n, nefav):
    tj = tac + 400 * P
    dT = (400 * P) / 3 + tac - 15 if nefav else 8
    pt = math.exp(4640 * (1 / 313 - 1 / (tj + 273)))
    die = 1 * 0.07 * pt * 1
    pack = 2.75e-3 * pi_n(n) * dT ** 0.68 * 2.5
    return dict(tac=tac, P=P, tj=tj, pt=pt, n=n, dT=dT, eos=0, die=die, pack=pack, over=0, lam=die + pack)


def ci(tac, P, n, nefav):
    tj = tac + Rja_ci * P
    dT = (Rja_ci * P) / 3 + tac - 15 if nefav else 8
    pt = math.exp(4640 * (1 / 328 - 1 / (tj + 273)))
    die = (2.2e-2 * 20 * math.exp(-0.35 * 22) + 3.3) * pt * 1
    pack = 2.75e-3 * pa * pi_n(n) * dT ** 0.68 * l3
    eos = 100 if nefav else 0
    return dict(tac=tac, P=P, tj=tj, pt=pt, n=n, dT=dT, eos=eos, die=die, pack=pack, over=eos, lam=die + pack + eos)


cazuri = [dioda(30, 0.01, 365, False), dioda(70, 0.1, 730, True), ci(30, 0.05, 365, False), ci(70, 0.3, 730, True)]

ws = wb.create_sheet('Ex6')
ws['A1'] = 'Diodă (1N4148, DO-35):  λ = [πU·λ0·Σ(πt)i·τi/(τon+τoff) + 2,75·10⁻³·Σ(πn)i·(ΔTi)^0,68·λB + πI·λEOS]·10⁻⁹/h'
ws['A2'] = 'CI (LM741, bipolar liniar, PDIL 8):  λ = [(λ1·N·e^(−0,35a) + λ2)·Σ(πt)i·τi/(τon+τoff) + 2,75·10⁻³·πα·Σ(πn)i·(ΔTi)^0,68·λ3 + πI·λEOS]·10⁻⁹/h'
antet(ws, 4, 1, ['', 'Diodă', '', 'CI', ''])
antet(ws, 5, 1, ['', 'favorabil', 'nefavorabil', 'favorabil', 'nefavorabil'])
ws.merge_cells('B4:C4')
ws.merge_cells('D4:E4')
randuri = [('tac (°C)', 'tac', '0'), ('P (W)', 'P', '0.00'), ('tj (°C)', 'tj', '0.0'), ('πt', 'pt', '0.000'),
           ('n (cicluri/an)', 'n', '0'), ('ΔT (°C)', 'dT', '0.0'), ('λEOS (FIT)', 'eos', '0'),
           ('λdie (FIT)', 'die', '0.000'), ('λpackage (FIT)', 'pack', '0.000'), ('λoverstress (FIT)', 'over', '0'),
           ('λ (FIT)', 'lam', '0.00')]
for k, (et, cheie, fmt) in enumerate(randuri):
    celula(ws, 6 + k, 1, et)
    for j, c in enumerate(cazuri):
        celula(ws, 6 + k, 2 + j, c[cheie], fmt)
r0 = 6 + len(randuri) + 1
fixe = [('Diodă', 'λ0 = 0,07 FIT;  λB = 2,5 FIT;  Rja = 400 °C/W;  πU = 1;  τon = 1, τoff = 0'),
        ('CI', f'λ1 = 2,2·10⁻² FIT;  N = 20;  a = 22;  λ2 = 3,3 FIT;  λ3 = {l3:.2f} FIT;  Rja = {Rja_ci:.0f} °C/W;  '
               f'πα = {pa:.2f};  τon = 1, τoff = 0')]
for k, (a, b) in enumerate(fixe):
    ws.cell(r0 + k, 1, a)
    ws.cell(r0 + k, 2, b)
latimi(ws, [18, 13, 13, 13, 13])

# ---------------------------------------------------------------- Ex7 (RDF 2000, circuit hibrid)
# amplificator hibrid pe substrat de alumina (αC = 6.5), montat pe FR4 (αS = 16); componente adaugate: CI-ul si 2 diode
# din Ex6 (cazul favorabil); 6 rezistoare cu pelicula groasa, toleranta 1-5% (πi = 1.5); tA = 30 °C;
# n = 365, ΔT = 8 °C; terminale pe un rand (πp = 1), D = 25 mm; S = 6 cm², Nt = 4 gauri, 20 conexiuni (Np = 10),
# latime trasee 0.35 mm (πL = 2), 0 incrucisari, ≤ 2 straturi (πc = 1), fara condensatoare depuse
lamS = [cazuri[2]['lam'], cazuri[0]['lam'], cazuri[0]['lam']]
aS, aC, pp, D = 16, 6.5, 1, 25
S, Nt, Np, piL, Nx, pic = 6, 4, 10, 2, 0, 1
Re, Rm, pii, Cd, tA = 6, 0, 1.5, 0, 30
ciclu = 2.7e-3 * pi_n(365) * 8 ** 0.68
pt_h = math.exp(1740 * (1 / 303 - 1 / (273 + tA)))
A_add = sum(lamS)
A_pack = 0.023 * abs(aS - aC) ** 1.68 * ciclu * 0.2 * pp * D ** 1.57
A = A_add + A_pack
B_int = 5e-3 * pic * (Nt * math.sqrt(1 + Nt / S) + Np * (1 + 0.1 * math.sqrt(S)) / 3 * piL + 0.8 * Nx)
B_dep = pt_h * ((0.01 * Re + 0.04 * Rm) * pii + 0.1 * Cd)
B = (B_int + B_dep) * (1 + ciclu)

ws = wb.create_sheet('Ex7')
ws['A1'] = 'λ = (A + B)·10⁻⁹/h'
ws['A2'] = 'A = ΣλS + 0,023·|αS − αC|^1,68 · 2,7·10⁻³·Σ(πn)i·(ΔTi)^0,68 · 0,2·πp·D^1,57'
ws['A3'] = 'B = {5·10⁻³·πc·[Nt·√(1 + Nt/S) + Np·(1 + 0,1·√S)/3·πL + 0,8·Nx] + πt·[Σ(0,01·Re + 0,04·Rm)·πi + 0,1·C]} · (1 + 2,7·10⁻³·Σ(πn)i·(ΔTi)^0,68)'
antet(ws, 5, 1, ['Mărime', 'Valoare'])
date7 = [('λS CI (FIT)', lamS[0], '0.00'), ('λS diodă (FIT) × 2', lamS[1], '0.00'), ('αS (ppm/°C)', aS, '0.0'),
         ('αC (ppm/°C)', aC, '0.0'), ('n (cicluri/an)', 365, '0'), ('ΔT (°C)', 8, '0'), ('πp', pp, '0'),
         ('D (mm)', D, '0'), ('S (cm²)', S, '0'), ('Nt', Nt, '0'), ('Np', Np, '0'), ('πL', piL, '0'), ('Nx', Nx, '0'),
         ('πc', pic, '0'), ('tA (°C)', tA, '0'), ('πt', pt_h, '0.000'), ('Re', Re, '0'), ('Rm', Rm, '0'),
         ('πi', pii, '0.0'), ('C', Cd, '0'),
         ('ΣλS (FIT)', A_add, '0.00'), ('A package (FIT)', A_pack, '0.00'), ('A (FIT)', A, '0.00'),
         ('B (FIT)', B, '0.000'), ('λ (FIT)', A + B, '0.00')]
for k, (et, v, fmt) in enumerate(date7):
    celula(ws, 6 + k, 1, et)
    celula(ws, 6 + k, 2, v, fmt)
for r in range(6 + len(date7) - 5, 6 + len(date7)):
    ws.cell(r, 1).font = bold
    ws.cell(r, 2).font = bold
latimi(ws, [22, 12])

for sh in wb.worksheets:
    sh.page_setup.fitToWidth = 1
    sh.page_setup.fitToHeight = 0
    sh.sheet_properties.pageSetUpPr.fitToPage = True

wb.save(IESIRE)
for c in cazuri:
    print({k: round(v, 3) for k, v in c.items()})
print('A', A_add, A_pack, 'B', B_int, B_dep, B, 'lambda', A + B)
