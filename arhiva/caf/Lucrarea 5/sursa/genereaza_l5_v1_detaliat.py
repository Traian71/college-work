# Genereaza "CAF L5 rezolvare.xlsx" (ruleaza din radacina repo-ului).
# Factorii pi sunt cei dati de sqconline.com (Reliability -> MIL-HDBK-217, Resistor MTBF / Capacitor MTBF), 3 dec 2026:
#   rezistor RL (fixed, film, insulated), calitate R, P = 0.5 W din 1 W
#   condensator CK (fixed, ceramic, general purpose), 1 uF, calitate R, rated 1 V, applied 5 V, 100 ohm
import openpyxl
from openpyxl.chart import ScatterChart, Reference, Series
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.drawing.line import LineProperties
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment

IESIRE = 'caf/Lucrarea 5/CAF L5 rezolvare.xlsx'

gri = PatternFill('solid', fgColor='D9D9D9')
sub = Side(style='thin')
chenar = Border(left=sub, right=sub, top=sub, bottom=sub)
bold = Font(bold=True)
centru = Alignment(horizontal='center', vertical='center', wrap_text=True)
stanga = Alignment(horizontal='left', vertical='top', wrap_text=True)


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
    return c


def text(ws, ref, val, b=False):
    ws[ref] = val
    if b:
        ws[ref].font = bold


wb = openpyxl.Workbook()

# ---------------------------------------------------------------- 1. modelul
w1 = wb.active
w1.title = '1. Model'
text(w1, 'A1', 'Lucrarea 5 – Fiabilitatea previzională a componentelor electronice', True)
w1['A1'].font = Font(bold=True, size=12)
text(w1, 'A3', '1. Modelul structural de fiabilitate', True)
text(w1, 'A4', 'Sistemul are 4 rezistoare (R1–R4), 3 condensatoare (C1–C3) și un tranzistor (T). Defectarea oricărei '
               'componente duce la defectarea sistemului, deci se aplică modelul serie.')
w1['A4'].alignment = stanga
w1.merge_cells('A4:Q5')
w1.row_dimensions[4].height = 18

text(w1, 'A7', 'Graful asociat (model serie):', True)
blocuri = ['C1', 'R1', 'R2', 'T', 'R3', 'R4', 'C2', 'C3']
col = 1
w1.cell(9, col, 'Intrare').alignment = centru
col += 1
for b in blocuri:
    w1.cell(9, col, '→').alignment = centru
    col += 1
    c = w1.cell(9, col, b)
    c.border = Border(left=Side(style='medium'), right=Side(style='medium'), top=Side(style='medium'), bottom=Side(style='medium'))
    c.alignment = centru
    c.font = bold
    col += 1
w1.cell(9, col, '→').alignment = centru
w1.cell(9, col + 1, 'Ieșire').alignment = centru
w1.row_dimensions[9].height = 30
w1.column_dimensions['A'].width = 8
for k in range(2, col + 2):
    w1.column_dimensions[openpyxl.utils.get_column_letter(k)].width = 3 if k % 2 == 0 else 6
w1.column_dimensions[openpyxl.utils.get_column_letter(col + 1)].width = 8

text(w1, 'A11', 'Rata de defectare a sistemului = suma ratelor componentelor:')
text(w1, 'A12', 'λsistem = 4·λR + 3·λC + λT')
text(w1, 'A13', 'Rsistem(t) = R1(t)·R2(t)·…·R8(t) = exp(−λsistem·t),   MTBF = 1/λsistem')
for r in (12, 13):
    w1[f'A{r}'].font = Font(italic=True)

# ---------------------------------------------------------------- 2.-3. rata de defectare si R(t)
ws = wb.create_sheet('2-3. Calcul')
text(ws, 'A1', '2. Rata de defectare λp (sqconline.com, MIL-HDBK-217F Notice 2)', True)
ws['A1'].font = Font(bold=True, size=12)
text(ws, 'A2', 'Rezistor: fixed, film (RL), calitate R, P disipată 0,5 W, P nominală 1 W.   '
               'Condensator: fixed, ceramic (CK), 1 μF, calitate R, tensiune nominală 1 V, aplicată 5 V, 100 Ω.')

antet(ws, 4, 1, ['Mediul de funcționare', 'Temperatura (°C)', 'λp Rezistor (def/10⁶ h)', 'λp Condensator (def/10⁶ h)'])
medii = [('Laborator', 20), ('Aerian', 40), ('Naval', 60)]
for k, (m, t) in enumerate(medii):
    r = 5 + k
    celula(ws, r, 1, m)
    celula(ws, r, 2, t)
    celula(ws, r, 3, f'=PRODUCT(B{14 + k}:G{14 + k})', '0.000000')
    celula(ws, r, 4, f'=PRODUCT(B{19 + k}:G{19 + k})', '0.000000')

text(ws, 'A10', 'Factorii dați de calculator (λp = produsul lor):', True)
text(ws, 'A12', 'Rezistor: λp = λb·πT·πP·πS·πQ·πE', True)
antet(ws, 13, 1, ['Mediu', 'λb', 'πT', 'πP', 'πS', 'πQ', 'πE'])
R_PT = {20: 0.94822421643571, 40: 1.1610231367335, 60: 1.3874219605359}
R_PE = {'Laborator': 1, 'Aerian': 23, 'Naval': 12}
for k, (m, t) in enumerate(medii):
    r = 14 + k
    for j, v in enumerate([f'{m} (GB, {t} °C)' if m == 'Laborator' else (f'{m} (AIF, {t} °C)' if m == 'Aerian' else f'{m} (NS, {t} °C)'),
                           0.0037, R_PT[t], 0.76312960448028, 1.2306096426859, 0.1, R_PE[m]]):
        celula(ws, r, 1 + j, v, None if j == 0 else '0.0000')

text(ws, 'A17', 'Condensator: λp = λb·πT·πC·πV·πSR·πQ·πE  (πC = 1, πSR = 1)', True)
antet(ws, 18, 1, ['Mediu', 'λb', 'πT', 'πC', 'πV', 'πQ', 'πE'])
C_PT = {20: 0.7924754382869, 40: 1.9216700674172, 60: 4.1895026463804}
C_PE = {'Laborator': 1, 'Aerian': 15, 'Naval': 7}
for k, (m, t) in enumerate(medii):
    r = 19 + k
    for j, v in enumerate([ws.cell(14 + k, 1).value, 0.00099, C_PT[t], 1, 579.7037037037, 0.1, C_PE[m]]):
        celula(ws, r, 1 + j, v, None if j == 0 else '0.0000')

# R(t)
text(ws, 'A24', '3. Funcția de fiabilitate R(t) = exp(−λp·t)   (λp în def/10⁶ h, deci λ = λp·10⁻⁶ 1/h)', True)
text(ws, 'A26', 'Rezistor', True)
text(ws, 'F26', 'Condensator', True)
antet(ws, 27, 1, ['t (ore)', 'Laborator', 'Aerian', 'Naval'])
antet(ws, 27, 6, ['t (ore)', 'Laborator', 'Aerian', 'Naval'])
for i in range(11):
    r = 28 + i
    celula(ws, r, 1, 100 * i)
    celula(ws, r, 6, 100 * i)
    for j in range(3):
        celula(ws, r, 2 + j, f'=EXP(-$C${5 + j}*1E-6*$A{r})', '0.00000000')
        celula(ws, r, 7 + j, f'=EXP(-$D${5 + j}*1E-6*$F{r})', '0.000000')


def grafic(titlu, col_t, col0, ymin, fmt):
    ch = ScatterChart()
    ch.title = titlu
    ch.style = 2
    ch.x_axis.title = 't (ore)'
    ch.y_axis.title = 'R(t)'
    ch.x_axis.scaling.min = 0
    ch.x_axis.scaling.max = 1000
    ch.x_axis.majorUnit = 100
    ch.y_axis.scaling.min = ymin
    ch.y_axis.scaling.max = 1
    ch.y_axis.number_format = fmt
    ch.x_axis.delete = False
    ch.y_axis.delete = False
    ch.legend.position = 'b'
    ch.title.overlay = False
    ch.x_axis.majorGridlines = None
    ch.y_axis.majorGridlines.spPr = GraphicalProperties(ln=LineProperties(solidFill='D9D9D9'))
    x = Reference(ws, min_col=col_t, min_row=28, max_row=38)
    for j in range(3):
        y = Reference(ws, min_col=col0 + j, min_row=27, max_row=38)
        s = Series(y, x, title_from_data=True)
        s.marker.symbol = 'circle'
        s.marker.size = 5
        s.smooth = False
        ch.series.append(s)
    ch.width = 13
    ch.height = 9
    return ch


ws.add_chart(grafic('Rezistor – R(t) în cele 3 medii', 1, 2, 0.99999, '0.000000'), 'A41')
ws.add_chart(grafic('Condensator – R(t) în cele 3 medii', 6, 7, 0.998, '0.0000'), 'F41')

ws.column_dimensions['A'].width = 20
for c in 'BCDEFGHI':
    ws.column_dimensions[c].width = 13
ws.row_dimensions[4].height = 45

# ---------------------------------------------------------------- 4.-5. analiza
w4 = wb.create_sheet('4-5. Analiza')
text(w4, 'A1', '4. Variația lui λp la schimbarea unui parametru', True)
w4['A1'].font = Font(bold=True, size=12)
antet(w4, 3, 1, ['Componenta', 'Situația', 'Parametrul schimbat', 'λp inițial (def/10⁶ h)', 'λp nou (def/10⁶ h)', 'Variație'])
# (componenta, situatia, schimbarea, formula lambda initial, formula lambda nou)
var4 = [
    ('Rezistor', 'Aerian', 'temperatura 40 → 30 °C (πT = 1,0528)', "='2-3. Calcul'!C6", "='2-3. Calcul'!C6/'2-3. Calcul'!C15*1.0527541103577"),
    ('Rezistor', 'Naval', 'temperatura 60 → 30 °C (πT = 1,0528)', "='2-3. Calcul'!C7", "='2-3. Calcul'!C7/'2-3. Calcul'!C16*1.0527541103577"),
    ('Rezistor', 'Aerian', 'calitate R → S (πQ 0,1 → 0,03)', "='2-3. Calcul'!C6", "='2-3. Calcul'!C6*0.03/0.1"),
    ('Condensator', 'Aerian', 'temperatura 40 → 30 °C (πT = 1,2522)', "='2-3. Calcul'!D6", "='2-3. Calcul'!D6/'2-3. Calcul'!C20*1.252219284219"),
    ('Condensator', 'Naval', 'temperatura 60 → 30 °C (πT = 1,2522)', "='2-3. Calcul'!D7", "='2-3. Calcul'!D7/'2-3. Calcul'!C21*1.252219284219"),
    ('Condensator', 'Aerian', 'calitate R → S (πQ 0,1 → 0,03)', "='2-3. Calcul'!D6", "='2-3. Calcul'!D6*0.03/0.1"),
]
for k, (comp, sit, sch, f0, f1) in enumerate(var4):
    r = 4 + k
    celula(w4, r, 1, comp)
    celula(w4, r, 2, sit)
    celula(w4, r, 3, sch)
    celula(w4, r, 4, f0, '0.000000')
    celula(w4, r, 5, f1, '0.000000')
    celula(w4, r, 6, f'=E{r}/D{r}-1', '0.0%')

obs4 = [
    'Observații:',
    '• Scăderea temperaturii micșorează λp prin factorul πT. La condensatorul ceramic efectul e mult mai mare '
    '(−35% la aerian, −70% la naval) decât la rezistorul cu peliculă (−9%, −24%), pentru că energia de activare '
    'a condensatorului e mai mare, deci πT crește mai repede cu temperatura.',
    '• Un nivel de calitate mai bun (S în loc de R) reduce λp de 3,3 ori la ambele componente (πQ de la 0,1 la 0,03), '
    'indiferent de mediu.',
    '• Mediul contează cel mai mult: la aceeași componentă, λp în mediul aerian e de zeci de ori mai mare decât în '
    'laborator (πE = 23 la rezistor, 15 la condensator, față de 1).',
]
r = 11
for t in obs4:
    w4[f'A{r}'] = t
    w4[f'A{r}'].alignment = stanga
    w4.merge_cells(f'A{r}:F{r}')
    w4.row_dimensions[r].height = 15 if t == 'Observații:' else 45
    if t == 'Observații:':
        w4[f'A{r}'].font = bold
    r += 1

text(w4, 'A17', '5. Creșterea fiabilității prin reducerea solicitării electrice', True)
w4['A17'].font = Font(bold=True, size=12)
text(w4, 'A18', 'Rezistor: puterea disipată 0,5 W → 0,25 W (πP = 0,5824, πS = 0,9347).   '
                'Condensator: tensiunea aplicată 5 V → 0,5 V (S = 5 → 0,5, πV = 1,5787).')
antet(w4, 20, 1, ['Mediul', 'λp Rezistor 0,5 W', 'λp Rezistor 0,25 W', 'λp Condens. 5 V', 'λp Condens. 0,5 V'])
for k, (m, t) in enumerate(medii):
    r = 21 + k
    celula(w4, r, 1, f'{m} ({t} °C)')
    celula(w4, r, 2, f"='2-3. Calcul'!C{5 + k}", '0.000000')
    celula(w4, r, 3, f"='2-3. Calcul'!C{5 + k}/('2-3. Calcul'!D{14 + k}*'2-3. Calcul'!E{14 + k})*0.58236679323423*0.93473677915601", '0.000000')
    celula(w4, r, 4, f"='2-3. Calcul'!D{5 + k}", '0.000000')
    celula(w4, r, 5, f"='2-3. Calcul'!D{5 + k}/'2-3. Calcul'!E{19 + k}*1.5787037037037", '0.000000')

text(w4, 'A25', 'R(t) la 1000 h în mediul aerian:', True)
antet(w4, 26, 1, ['Componenta', 'înainte', 'după'])
celula(w4, 27, 1, 'Rezistor')
celula(w4, 27, 2, '=EXP(-B22*1E-6*1000)', '0.00000000')
celula(w4, 27, 3, '=EXP(-C22*1E-6*1000)', '0.00000000')
celula(w4, 28, 1, 'Condensator')
celula(w4, 28, 2, '=EXP(-D22*1E-6*1000)', '0.00000000')
celula(w4, 28, 3, '=EXP(-E22*1E-6*1000)', '0.00000000')

obs5 = [
    'Observații:',
    '• La rezistor, dacă puterea disipată scade la jumătate, λp scade cu aproximativ 42% în toate mediile '
    '(scad și πP, și πS). Practic: se alege un rezistor cu putere nominală mai mare (ex. 2 W pentru 0,5 W disipați).',
    '• La condensator tensiunea aplicată (5 V) era de 5 ori peste cea nominală (1 V), deci πV ≈ 580. Coborând la '
    '0,5 V (jumătate din nominal), λp scade de aproximativ 367 de ori. Practic: se alege un condensator cu tensiune '
    'nominală de cel puțin 2 ori tensiunea din circuit.',
    '• Concluzie: reducerea solicitărilor electrice (derating) crește fiabilitatea fără să schimbăm mediul de lucru.',
]
r = 30
for t in obs5:
    w4[f'A{r}'] = t
    w4[f'A{r}'].alignment = stanga
    w4.merge_cells(f'A{r}:F{r}')
    w4.row_dimensions[r].height = 15 if t == 'Observații:' else 45
    if t == 'Observații:':
        w4[f'A{r}'].font = bold
    r += 1

w4.column_dimensions['A'].width = 18
w4.column_dimensions['B'].width = 16
w4.column_dimensions['C'].width = 34
for c in 'DEF':
    w4.column_dimensions[c].width = 17
w4.row_dimensions[3].height = 32
w4.row_dimensions[20].height = 32

for sh in wb.worksheets:
    sh.page_setup.orientation = 'portrait'
    sh.page_setup.fitToWidth = 1
    sh.page_setup.fitToHeight = 0
    sh.sheet_properties.pageSetUpPr.fitToPage = True

wb.calculation.fullCalcOnLoad = True
wb.save(IESIRE)
print('ok')
