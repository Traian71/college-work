# Genereaza "caf/Lucrarea 4/CAF L4 rezolvare.xlsx" (ruleaza din radacina repo-ului).
# Cererea lui Traian (12 dec 2026): foarte simplu, ca la laborator: tabele cu titluri si calcule simple pe care le-ar
# putea tasta el, fara enunturi si fara text. Ex4 (formula Bayes, legaturi si taieturi minimale) si legaturile
# minimale de la Ex5 sunt in partea scrisa de mana (referatul de copiat).
# Ex5b (mesh): probabilitatea totala pe E, apoi dupa starea triunghiului B, C, G; p = 0,7, q = 0,3 si la diagonalele
# F...J. Rezultatul 0,9814 e verificat prin enumerarea celor 2^10 stari (arhiva/caf/referate/context.md).
import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

IESIRE = 'caf/Lucrarea 4/CAF L4 rezolvare.xlsx'

gri = PatternFill('solid', fgColor='D9D9D9')
sub = Side(style='thin')
chenar = Border(left=sub, right=sub, top=sub, bottom=sub)
centru = Alignment(horizontal='center', vertical='center', wrap_text=True)

wb = openpyxl.Workbook()
wb.remove(wb.active)


def antet(ws, rand, col, texte):
    for k, txt in enumerate(texte):
        c = ws.cell(rand, col + k, txt)
        c.font = Font(bold=True)
        c.fill = gri
        c.border = chenar
        c.alignment = centru


def rand(ws, r, col, valori, formate=None):
    for k, v in enumerate(valori):
        c = ws.cell(r, col + k, v)
        c.border = chenar
        c.alignment = centru
        if formate and formate[k]:
            c.number_format = formate[k]


def latimi(ws, w):
    for k, x in enumerate(w):
        ws.column_dimensions[openpyxl.utils.get_column_letter(k + 1)].width = x


# ---------------------------------------------------------------- Ex1 (serie, 1000 de componente)
ws = wb.create_sheet('Ex1')
antet(ws, 1, 1, ['N', 'λi (1/h)', 'λs (1/h)', 't (h)', 'Rs(t)', 'ms (h)'])
rand(ws, 2, 1, [1000, 0.00001, '=A2*B2', 50, '=EXP(-C2*D2)', '=1/C2'],
     [None, '0.00E+00', '0.00E+00', None, '0.0000', '0'])
latimi(ws, [10, 12, 12, 8, 10, 10])

# ---------------------------------------------------------------- Ex2 (doua componente)
ws = wb.create_sheet('Ex2')
antet(ws, 1, 1, ['Componenta', 'λ (1/h)', 'R(1000)'])
rand(ws, 2, 1, [1, 0.00003, '=EXP(-B2*1000)'], [None, '0.00E+00', '0.0000'])
rand(ws, 3, 1, [2, 0.00005, '=EXP(-B3*1000)'], [None, '0.00E+00', '0.0000'])
antet(ws, 5, 1, ['Rp(1000)', 'mp (h) paralel', 'ms (h) serie', 'mp / ms'])
rand(ws, 6, 1, ['=1-(1-C2)*(1-C3)', '=1/B2+1/B3-1/(B2+B3)', '=1/(B2+B3)', '=B6/C6'],
     ['0.0000', '0', '0', '0.00'])
latimi(ws, [14, 15, 13, 10])

# ---------------------------------------------------------------- Ex3 (sistem mixt, R = 0,98)
ws = wb.create_sheet('Ex3')
antet(ws, 1, 1, ['', 'R'])
rand(ws, 2, 1, ['A, B, …, H', 0.98], [None, '0.00'])
rand(ws, 3, 1, ['B, C în serie (la fel D, E)', '=B2*B2'], [None, '0.0000'])
rand(ws, 4, 1, ['BC paralel cu DE', '=1-(1-B3)*(1-B3)'], [None, '0.000000'])
rand(ws, 5, 1, ['ramura de sus (A și BC ∥ DE)', '=B2*B4'], [None, '0.000000'])
rand(ws, 6, 1, ['ramura de jos (F, G, H)', '=B2*B2*B2'], [None, '0.000000'])
rand(ws, 7, 1, ['Rsis', '=1-(1-B5)*(1-B6)'], [None, '0.0000'])
ws['A7'].font = Font(bold=True)
ws['B7'].font = Font(bold=True)
latimi(ws, [30, 12])

# ---------------------------------------------------------------- Ex5 (retele cu 5 noduri, R = 0,7)
ws = wb.create_sheet('Ex5')
antet(ws, 1, 1, ['Triunghiul B, C, G', 'Probabilitate', 'R (E defect)', 'Produs'])
rand(ws, 2, 1, ['3 sau 2 bune', '=0.343+0.441', '=0.973^2', '=B2*C2'], [None, '0.000', '0.0000', '0.0000'])
rand(ws, 3, 1, ['1 bun', '=3*0.7*0.09', '=1-(1-0.91^2)*0.51', '=B3*C3'], [None, '0.000', '0.0000', '0.0000'])
rand(ws, 4, 1, ['0 bune', '=0.3^3', '=1-0.51^3', '=B4*C4'], [None, '0.000', '0.0000', '0.0000'])
rand(ws, 5, 1, ["R'", '', '', '=D2+D3+D4'], [None, None, None, '0.0000'])

antet(ws, 7, 1, ['Rețea', 'R sistem', 'F = 1 − R'])
rand(ws, 8, 1, ['(a) inel', '=1-0.3*(1-0.7^4)', '=1-B8'], [None, '0.0000', '0.0000'])
rand(ws, 9, 1, ['(b) mesh', '=0.7+0.3*D5', '=1-B9'], [None, '0.0000', '0.0000'])
rand(ws, 10, 1, ['Fa / Fb', '', '=C8/C9'], [None, None, '0.0'])
latimi(ws, [20, 14, 18, 10])

wb.save(IESIRE)
print('scris', IESIRE)
