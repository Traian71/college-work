# Genereaza "CAF L5 rezolvare.xlsx" (ruleaza din radacina repo-ului). Varianta simpla, ca la clasa (cerinta lui Traian).
# λp luat de pe sqconline.com (Reliability -> MIL-HDBK-217, Resistor MTBF / Capacitor MTBF), 3 dec 2026:
#   rezistor RL (fixed, film), calitate R, 0.5 W din 1 W; condensator CK (fixed, ceramic), 1 uF, calitate R, 1 V nominal, 5 V aplicat, 100 ohm
#   medii: laborator = GB 20 °C, aerian = AIF 40 °C, naval = NS 60 °C
# Variante (tot de pe site): 30 °C, calitate S, rezistor 0.25 W, condensator 0.5 V.
# Varianta veche, cu factorii pi si observatii: genereaza_l5_v1_detaliat.py
import math
import openpyxl
from openpyxl.chart import ScatterChart, Reference, Series
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.drawing.line import LineProperties
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment

IESIRE = 'caf/Lucrarea 5/CAF L5 rezolvare.xlsx'

medii = [('Laborator', 20), ('Aerian', 40), ('Naval', 60)]
lR = [0.000329, 0.009279, 0.005785]          # rezistor
lC = [0.045481, 1.654289, 1.683068]          # condensator
lR_025 = [0.000191, 0.005378, 0.003353]      # rezistor 0,25 W
lC_05 = [0.000124, 0.004505, 0.004583]       # condensator 0,5 V

gri = PatternFill('solid', fgColor='D9D9D9')
sub = Side(style='thin')
chenar = Border(left=sub, right=sub, top=sub, bottom=sub)
bold = Font(bold=True)
centru = Alignment(horizontal='center', vertical='center', wrap_text=True)


def antet(rand, col, texte):
    for k, txt in enumerate(texte):
        c = ws.cell(rand, col + k, txt)
        c.font = bold
        c.fill = gri
        c.border = chenar
        c.alignment = centru


def celula(rand, col, val, fmt=None):
    c = ws.cell(rand, col, val)
    c.border = chenar
    c.alignment = centru
    if fmt:
        c.number_format = fmt


def titlu(ref, val):
    ws[ref] = val
    ws[ref].font = bold


wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'Aplicatie'
ws['A1'] = 'Lucrarea 5 – Fiabilitate previzională'
ws['A1'].font = Font(bold=True, size=12)

# 1. model serie
titlu('A3', '1. Model serie: λsistem = 4·λR + 3·λC + λT')
gros = Side(style='medium')
for k, b in enumerate(['C', 'R', 'R', 'T', 'R', 'R', 'C', 'C']):
    c = ws.cell(4, 2 + k, b)
    c.border = Border(left=gros, right=gros, top=gros, bottom=gros)
    c.alignment = centru
    c.font = bold
ws['A4'] = 'intrare →'
ws['J4'] = '→ ieșire'

# 2. λp
titlu('A6', '2. Rata de defectare λp (defectări/10⁶ ore)')
antet(7, 1, ['Mediul', 'Temperatura (°C)', 'Rezistor', 'Condensator'])
for k, (m, t) in enumerate(medii):
    celula(8 + k, 1, m)
    celula(8 + k, 2, t)
    celula(8 + k, 3, lR[k], '0.000000')
    celula(8 + k, 4, lC[k], '0.000000')

# 3. R(t)
titlu('A12', '3. R(t) = exp(−λp·10⁻⁶·t)')
antet(13, 1, ['t (ore)', 'Rezistor', '', '', 'Condensator', '', ''])
antet(14, 1, ['', 'Laborator', 'Aerian', 'Naval', 'Laborator', 'Aerian', 'Naval'])
ws.merge_cells('B13:D13')
ws.merge_cells('E13:G13')
ws.merge_cells('A13:A14')
for i in range(11):
    r = 15 + i
    t = 100 * i
    celula(r, 1, t)
    for j in range(3):
        celula(r, 2 + j, math.exp(-lR[j] * 1e-6 * t), '0.00000000')
        celula(r, 5 + j, math.exp(-lC[j] * 1e-6 * t), '0.000000')


def grafic(nume, col0, ymin, fmt):
    ch = ScatterChart()
    ch.title = nume
    ch.style = 2
    ch.x_axis.title = 't (ore)'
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
    x = Reference(ws, min_col=1, min_row=15, max_row=25)
    for j in range(3):
        y = Reference(ws, min_col=col0 + j, min_row=14, max_row=25)
        s = Series(y, x, title_from_data=True)
        s.marker.symbol = 'circle'
        s.marker.size = 4
        ch.series.append(s)
    ch.width = 12
    ch.height = 7.5
    return ch


ws.add_chart(grafic('Rezistor', 2, 0.99999, '0.000000'), 'A27')
ws.add_chart(grafic('Condensator', 5, 0.998, '0.0000'), 'E27')

# 4. variatia lui λp (mediul aerian)
titlu('A43', '4. λp în mediul aerian la schimbarea unui parametru')
antet(44, 1, ['', 'Rezistor', 'Condensator'])
var4 = [('40 °C, calitate R', 0.009279, 1.654289), ('30 °C', 0.008413, 1.077985), ('calitate S', 0.002784, 0.496287)]
for k, (nume, a, b) in enumerate(var4):
    celula(45 + k, 1, nume)
    celula(45 + k, 2, a, '0.000000')
    celula(45 + k, 3, b, '0.000000')
ws['A48'] = 'λp scade la temperatură mai mică (mult mai tare la condensator) și de 3,3 ori la calitate S.'

# 5. reducerea solicitarii electrice
titlu('A50', '5. Reducerea solicitării electrice')
antet(51, 1, ['Mediul', 'Rezistor 0,5 W', 'Rezistor 0,25 W', 'Condensator 5 V', 'Condensator 0,5 V'])
for k, (m, t) in enumerate(medii):
    celula(52 + k, 1, m)
    celula(52 + k, 2, lR[k], '0.000000')
    celula(52 + k, 3, lR_025[k], '0.000000')
    celula(52 + k, 4, lC[k], '0.000000')
    celula(52 + k, 5, lC_05[k], '0.000000')
ws['A55'] = 'Rezistor: λp scade cu ~42%. Condensator: 5 V era peste tensiunea nominală de 1 V; la 0,5 V λp scade de ~367 de ori.'

ws.column_dimensions['A'].width = 16
for c in 'BCDEFGHI':
    ws.column_dimensions[c].width = 13
ws.page_setup.fitToWidth = 1
ws.page_setup.fitToHeight = 0
ws.sheet_properties.pageSetUpPr.fitToPage = True

wb.save(IESIRE)
print('ok')
