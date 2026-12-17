# Generează sursa/referat_tc1.html (foaia de copiat de mână) din cifrele din Legea 43/2026, anexa nr. 1.
# Cifrele au fost citite din facsimil (MO nr. 242/27.III.2026): Titlul I p. 23, Partea I p. 24, II p. 29, III p. 32,
# Învățământ p. 33, Sănătate p. 35, Cultură p. 36, Asigurări p. 38, IV p. 39, V p. 42. Credite bugetare = credite
# de angajament la Titlul I.
# PDF: msedge --headless --print-to-pdf (vezi context.md).
from pathlib import Path

T = 87_657_342
PARTI = [
    ("I", "Servicii publice generale", 7_300_169),
    ("II", "Apărare, ordine publică și siguranță națională", 40_750_485),
    ("III", "Cheltuieli social-culturale", 38_170_486),
    ("IV", "Servicii și dezvoltare publică, locuințe, mediu și ape", 398_293),
    ("V", "Acțiuni economice", 1_037_909),
]
CAP = [
    ("65", "Învățământ", 34_941_221),
    ("66", "Sănătate", 2_522_695),
    ("67", "Cultură, recreere și religie", 134_470),
    ("68", "Asigurări și asistență socială", 572_100),
]
III = PARTI[2][2]
assert sum(v for *_, v in PARTI) == T and sum(v for *_, v in CAP) == III


def mii(x):
    return f"{x:,}".replace(",", ".")


def pr(x, z=2):
    return f"{x:.{z}f}".replace(".", ",")


def frac(sus, jos):
    return f'<span class="fr"><span>{sus}</span><span>{jos}</span></span>'


rand_parti = "".join(
    f"<tr><td>Partea a {r}-a – {n}</td><td>{mii(v)}</td><td>{pr(v / T * 100)}</td></tr>" for r, n, v in PARTI
)
calc_parti = "".join(
    f"<p>g<sub>{r}</sub> = {frac(mii(v), mii(T))} × 100 = {pr(v / T * 100)}%</p>" for r, _, v in PARTI
)
rand_cap = "".join(
    f"<tr><td>{c}.01 {n}</td><td>{mii(v)}</td><td>{pr(v / III * 100)}</td><td>{pr(v / T * 100)}</td></tr>"
    for c, n, v in CAP
)
calc_cap = "".join(
    f"<p>{n}: g<sub>{c}</sub> = {frac(mii(v), mii(III))} × 100 = {pr(v / III * 100)}%;&nbsp; "
    f"g′<sub>{c}</sub> = {frac(mii(v), mii(T))} × 100 = {pr(v / T * 100)}%</p>"
    for c, n, v in CAP
)
suma_cap_total = sum(round(v / T * 100, 2) for *_, v in CAP)

HTML = f"""<!doctype html>
<html lang="ro"><head><meta charset="utf-8"><title>TC1 – cheltuieli de personal 2026</title>
<style>
@page {{ size: A4; margin: 1.6cm 1.8cm; }}
body {{ font-family: "Calibri", sans-serif; font-size: 11pt; line-height: 1.35; margin: 0; }}
h1 {{ font-size: 13.5pt; text-align: center; margin: 0 0 2px; }}
.sub {{ text-align: center; margin: 0 0 10px; }}
h2 {{ font-size: 11.5pt; margin: 12px 0 4px; }}
p {{ margin: 0 0 4px; }}
table {{ border-collapse: collapse; margin: 4px 0 6px; }}
td, th {{ border: 1px solid #000; padding: 2px 6px; }}
td:not(:first-child), th:not(:first-child) {{ text-align: right; }}
tr.t td {{ font-weight: bold; }}
.fr {{ display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; margin: 0 2px; }}
.fr span:first-child {{ border-bottom: 1px solid #000; padding: 0 3px; }}
.fr span:last-child {{ padding: 0 3px; }}
</style></head><body>
<h1>Structura funcțională a cheltuielilor de personal din bugetul de stat pe anul 2026</h1>
<p class="sub">Maria Anastasia Tablică</p>

<p><b>Sursa datelor:</b> Legea nr. 43/2026 privind bugetul de stat pe anul 2026, anexa nr. 1 (sinteza), Titlul I
„Cheltuieli de personal”, credite bugetare, în mii lei.</p>

<h2>1. Valorile de plecare</h2>
<p>CP<sub>T</sub> = total cheltuieli de personal (Titlul I) = {mii(T)} mii lei</p>
<p>CP<sub>i</sub> = cheltuielile de personal din partea i (i = I, …, V)</p>
<p>CP<sub>T</sub> = CP<sub>I</sub> + CP<sub>II</sub> + CP<sub>III</sub> + CP<sub>IV</sub> + CP<sub>V</sub> =
{" + ".join(mii(v) for *_, v in PARTI)} = {mii(T)} mii lei</p>

<h2>2. Formula (ponderea / structura)</h2>
<p>g<sub>i</sub> = {frac("CP<sub>i</sub>", "CP<sub>T</sub>")} × 100 (%), iar Σ g<sub>i</sub> = 100%</p>

<h2>3. Calcule pe părți</h2>
{calc_parti}
<table><tr><th>Partea</th><th>Credite bugetare (mii lei)</th><th>Pondere (%)</th></tr>
{rand_parti}
<tr class="t"><td>Total Titlul I</td><td>{mii(T)}</td><td>100,00</td></tr></table>

<h2>4. Detaliere pe capitole – Partea a III-a Cheltuieli social-culturale</h2>
<p>g<sub>j</sub> = {frac("CP<sub>j</sub>", "CP<sub>III</sub>")} × 100 (ponderea în Partea a III-a);&nbsp;
g′<sub>j</sub> = {frac("CP<sub>j</sub>", "CP<sub>T</sub>")} × 100 (ponderea în totalul Titlului I)</p>
{calc_cap}
<table><tr><th>Capitolul</th><th>Credite bugetare (mii lei)</th><th>% din Partea a III-a</th><th>% din total Titlul I</th></tr>
{rand_cap}
<tr class="t"><td>Total Partea a III-a</td><td>{mii(III)}</td><td>100,00</td><td>{pr(III / T * 100)}</td></tr></table>
<p><b>Ajustare:</b> ponderile capitolelor în total, rotunjite, dau {pr(suma_cap_total)}%, nu {pr(III / T * 100)}%.
Diferența de 0,01 vine din rotunjire; ca suma să dea exact {pr(III / T * 100)}%, se ajustează capitolul cu ponderea cea mai mare,
Învățământul: 39,87% în loc de 39,86%.</p>

<h2>5. Interpretarea rezultatelor</h2>
<p>Cheltuielile de personal din bugetul de stat pe 2026 sunt de {mii(T)} mii lei (aproximativ 87,7 miliarde lei).
Aproape toate sunt concentrate în două părți: Partea a II-a (46,49%) și Partea a III-a (43,55%), care împreună au
90,03% din total. Partea a II-a este cea mai mare pentru că armata, poliția, jandarmeria, justiția și penitenciarele
au mulți angajați plătiți direct din bugetul de stat. Partea I (8,33%) cuprinde salariile din autoritățile publice
și din administrația centrală. Părțile a IV-a (0,45%) și a V-a (1,18%) au ponderi mici, deoarece în aceste domenii
banii merg mai ales la investiții, subvenții și transferuri, nu la salarii.</p>
<p>În Partea a III-a domină clar Învățământul: 91,54% din cheltuielile de personal social-culturale și 39,86% din
totalul Titlului I. Este domeniul cu cel mai mare număr de angajați plătiți din bugetul de stat. Sănătatea are doar
6,61%, pentru că spitalele își plătesc personalul mai ales din bugetul Fondului național unic de asigurări sociale de
sănătate, nu din bugetul de stat. La Asigurări și asistență socială (1,50%) cheltuielile sunt în mare parte
prestații sociale (Titlul IX), nu salarii, iar Cultura, recreerea și religia au cea mai mică pondere (0,35%).</p>
</body></html>
"""

(Path(__file__).resolve().parent / "referat_tc1.html").write_text(HTML, encoding="utf-8")
print("ok")
