# Genereaza "caf/Lucrarea 1/CAF L1 rezolvare.xlsx" din sablonul profesorului "CAF L1.xltx" (ruleaza din radacina repo-ului).
# Cererea lui Traian (12 dec 2026): doar tabelele sablonului completate + graficul facut de Excel, fara enunturi,
# fara randuri de text si fara formule complicate. Textul (exemplele de defecte, algoritmii pentru d = 0, 1, 2,
# comparatia normal / sever, intrebarile) e in partea scrisa de mana, deci sheet-ul Tema1 e scos.
# Planurile: MIL-STD-105E, N = 5000 -> litera L (nivel II, control normal); AQL 0,15 sageata in jos (planul M),
# AQL 10 sageata in sus (planul K). Curbele OC: p la Pacc dat, cu Poisson (ca Tabelul X din MIL-STD-105E),
# din arhiva/caf/referate/sursa/calcule.py, scrise ca valori.
import os
import sys

import openpyxl
from openpyxl.chart import Reference, ScatterChart, Series
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.drawing.line import LineProperties
from openpyxl.styles import Alignment

sys.path.insert(0, os.path.join('arhiva', 'caf', 'referate', 'sursa'))
import calcule as C  # noqa: E402

SABLON = 'caf/Lucrarea 1/CAF L1.xltx'
IESIRE = 'caf/Lucrarea 1/CAF L1 rezolvare.xlsx'
H = '#'  # acceptarea nu e permisa la pasul respectiv (sondaj multiplu)

# simplu n, A, R | dublu n, A1, R1, A2, R2 | multiplu n, A1, R1, ..., A7, R7
PLANURI = {
    0.15: [315, 1, 2, 200, 0, 2, 1, 2, 80, H, 2, H, 2, 0, 2, 0, 3, 1, 3, 1, 3, 2, 3],
    0.65: [200, 3, 4, 125, 1, 4, 4, 5, 50, H, 3, 0, 3, 1, 4, 2, 5, 3, 6, 4, 6, 6, 7],
    2.5: [200, 10, 11, 125, 5, 9, 12, 13, 50, 0, 5, 3, 8, 6, 10, 8, 13, 11, 15, 14, 17, 18, 19],
    10: [125, 21, 22, 80, 11, 16, 26, 27, 32, 2, 9, 7, 14, 13, 19, 19, 25, 25, 29, 31, 33, 37, 38],
}
centru = Alignment(horizontal='center', vertical='center')

wb = openpyxl.load_workbook(SABLON)
wb.template = False
wb.remove(wb['Tema1'])

# 2) planurile pentru cele 4 categorii de defecte
ws = wb['Tema2']
ws.unmerge_cells('A4:A5')
ws.unmerge_cells('A6:A7')
ws['A4'] = 5000
ws.merge_cells('A4:A7')
ws['A4'].alignment = centru
for k, aql in enumerate((0.15, 0.65, 2.5, 10)):
    for j, v in enumerate(PLANURI[aql]):
        ws.cell(4 + k, 4 + j, v).alignment = centru

# 3) N = 5000, AQL = 0,65%
ws = wb['Tema3']
ws['A4'] = 5000
for j, v in enumerate(PLANURI[0.65]):
    ws.cell(4, 3 + j, v).alignment = centru

# 4) N = 20000, AQL = 1% (litera M), normal / sever
ws = wb['Tema4']
ws['A4'] = 20000
for j, v in enumerate([315, 7, 8, 315, 5, 6]):
    ws.cell(4, 3 + j, v).alignment = centru

# 5) caracteristicile operative (p in %)
ws = wb['Tema5']
ws['C1'] = 5000
ws['C2'] = 'L'
for k, aql in enumerate((0.15, 0.65, 2.5, 10)):
    for j, p in enumerate(C.L1_OC_P[aql]):
        c = ws.cell(6 + k, 3 + j, round(p, 3))
        c.number_format = '0.000'
        c.alignment = centru

ch = ScatterChart()
ch.title = 'Pacc(p)'
ch.style = 2
ch.x_axis.title = 'p (%)'
ch.y_axis.title = 'Pacc'
ch.x_axis.scaling.min = 0
ch.x_axis.scaling.max = 28
ch.x_axis.majorUnit = 2
ch.x_axis.number_format = '0'
ch.y_axis.number_format = '0.0'
ch.y_axis.scaling.min = 0
ch.y_axis.scaling.max = 1
ch.y_axis.majorUnit = 0.1
ch.x_axis.delete = False
ch.y_axis.delete = False
ch.title.overlay = False
ch.legend.position = 'r'
ch.x_axis.majorGridlines = None
ch.y_axis.majorGridlines.spPr = GraphicalProperties(ln=LineProperties(solidFill='D9D9D9'))
y = Reference(ws, min_col=3, max_col=11, min_row=5, max_row=5)
for k, aql in enumerate(('0,15', '0,65', '2,5', '10')):
    x = Reference(ws, min_col=3, max_col=11, min_row=6 + k, max_row=6 + k)
    s = Series(y, x, title=f'AQL {aql}%')
    s.marker.symbol = 'circle'
    s.marker.size = 4
    s.smooth = False
    ch.series.append(s)
ch.width = 18
ch.height = 10
ws.add_chart(ch, 'A11')

wb.active = 0
wb.save(IESIRE)
print('scris', IESIRE)
