"""Genereaza partea scrisa de mana a referatelor CAF L1-L5 (HTML cu formule TeX -> KaTeX -> PDF).

Ruleaza: python genereaza_referate.py  (din folderul sursa; Python >= 3.12, NODE_PATH catre un node_modules cu katex).
Scrie PDF-urile in caf/Lucrarea N/. Restul referatului (tabele, calcule, grafice) e in Excel-ul lucrarii. Casetele gri = indicatii (nu se copiaza).
"""
import math
import os
import pathlib
import subprocess

import calcule as C

AICI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AICI, "..", "..", "..", ".."))
GRAF = os.path.join(AICI, "grafice")

CSS = """
@page { size: A4; margin: 14mm 16mm; }
body { font-family: "Times New Roman", "Liberation Serif", serif; font-size: 12pt; line-height: 1.42; color: #000; }
h1 { font-size: 15.5pt; text-align: center; margin: 0 0 2px; }
.sub { text-align: center; margin-bottom: 10px; }
h2 { font-size: 13.2pt; margin: 13px 0 5px; }
h3 { font-size: 12.2pt; margin: 9px 0 4px; break-after: avoid; }
h2 { break-after: avoid; }
p { margin: 3px 0; }
ul, ol { margin: 3px 0 3px 0; padding-left: 24px; }
li { margin: 1px 0; }
.eq { margin: 4px 0 4px 26px; }
.fr { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; margin: 0 2px; }
.fr > span:first-child { border-bottom: 1px solid #000; padding: 0 3px; }
.fr > span { line-height: 1.2; }
table { border-collapse: collapse; margin: 5px 0 5px 10px; page-break-inside: avoid; }
td, th { border: 1px solid #000; padding: 1px 6px; text-align: center; }
th { font-weight: bold; }
table.mic td, table.mic th { font-size: 10.5pt; padding: 0 4px; }
table.f9 td, table.f9 th { font-size: 9.6pt; padding: 0 3px; }
.rez { border: 1px solid #000; padding: 1px 5px; white-space: nowrap; display: inline-block; vertical-align: middle; }
.nota { background: #ececec; border-left: 4px solid #888; padding: 5px 9px; margin: 7px 0; font-family: Arial, "Liberation Sans", sans-serif;
        font-size: 9.6pt; line-height: 1.35; color: #333; }
.nota b.t { color: #000; }
.pb { page-break-before: always; }
.model { text-align: center; margin: 4px 0; }
.model img { max-width: 100%; }
.model .cap { font-family: Arial, sans-serif; font-size: 9pt; color: #555; }
.k { font-weight: bold; }
.katex { font-size: 1.03em; }
.katex-display { margin: 4px 0 4px 26px; text-align: left; }
.katex-display > .katex { text-align: left; }
.nota .katex { font-size: 1em; }
td .katex, th .katex { font-size: 1em; }
"""


# ------------------------------------------------------------------ mici ajutoare
# Formulele se scriu în TeX: $...$ în text, $$...$$ pe rând separat; le randează KaTeX (instrumente/katex_pdf.js).
GREC = {"σ": r"\sigma", "β": r"\beta", "α": r"\alpha"}


def H(s):
    return f"$\\hat{{{GREC.get(s, s)}}}$"


def BH(s):
    return f"$\\hat{{\\bar{{{GREC.get(s, s)}}}}}$"


def M(tex):
    """formulă în text (TeX)"""
    return f"${tex}$"


def D(tex):
    """formulă pe rând separat (TeX), aliniată la stânga"""
    return f"$${tex}$$"


def nr(x, nd=3):
    return f"{x:.{nd}f}".replace(".", ",")


def tn(x, nd=3):
    """număr cu virgulă zecimală, pentru TeX"""
    return nr(x, nd).replace(",", "{,}")


def sci(x, nd=2, exp=None):
    if exp is None:
        exp = math.floor(math.log10(abs(x)))
    m = x / 10 ** exp
    return f"{nr(m, nd)}·10<sup>{str(exp).replace('-', '−')}</sup>"


def mii(x):
    return f"{int(round(x)):,}".replace(",", " ")


def neg(*litere):
    """tăietură: bară separată peste fiecare literă (elementul e defect)"""
    return M(r"\;".join(rf"\overline{{{x}}}" for x in litere))


def nota(html):
    return f'<div class="nota"><b class="t">Pentru tine (nu se copiază):</b> {html}</div>'


def img(nume, cap, latime="100%"):
    cale = pathlib.Path(GRAF, nume).as_uri()
    return f'<div class="model"><img src="{cale}" style="width:{latime}"><div class="cap">{cap}</div></div>'


def pagina(titlu, corp):
    return f"""<!doctype html><html lang="ro"><head><meta charset="utf-8"><title>{titlu}</title>
<style>{CSS}</style></head><body>
<h1>{titlu}</h1><div class="sub">File-Mitita Traian, grupa 441A</div>
{corp}
</body></html>"""




# ------------------------------------------------------------------ L1
def l1():
    corp = f"""
{nota('Scrii de mână doar ce e mai jos. Tabelele de la punctele 2)–5) și graficul OC sunt în <i>CAF L1 rezolvare.xlsx</i>.')}
<h2>1. Noțiuni teoretice</h2>
<p><b>Controlul de recepție prin atribute</b> (MIL-STD-105E): din lotul de N produse se extrage un eșantion de n produse și se numără
defectele d. Dacă d ≤ A lotul se acceptă, dacă d ≥ R lotul se respinge (A = număr de acceptare, R = număr de respingere).</p>
<p><b>Caracteristica operativă</b> (OC) a planului: {M(r"P_{acc}=f(p)")} = probabilitatea de acceptare a lotului în funcție de fracțiunea defectivă p.
{M(r"P_{acc}(AQL)=1-\alpha")} (α = riscul furnizorului: un lot bun este respins); {M(r"P_{acc}(LQ)=\beta")} (β = riscul beneficiarului: un lot slab este acceptat).</p>
<p><b>Litera de cod</b> rezultă din N și nivelul de control (generale I, II, III; speciale S-1…S-4); din litera de cod și AQL se citesc n, A, R.</p>
<p><b>Tipuri de sondaj:</b> simplu – un singur eșantion; dublu – dacă {M("A_1<d_1<R_1")} se extrage al doilea eșantion și se compară
{M("d_1+d_2")} cu {M("A_2")}, {M("R_2")}; multiplu – cel mult 7 eșantioane, cu numărul cumulat de defecte comparat după fiecare pas (# = acceptarea nu e permisă).</p>
<p><b>Severitatea controlului:</b> normal, sever (A și R mai mici) și redus.</p>

<h2>2. Desfășurarea lucrării</h2>
<h3>1) Exemple de defecte – produs: monitor</h3>
<ul>
<li><b>critice:</b> carcasa ajunge sub tensiune; supraîncălzire cu fum;</li>
<li><b>majore:</b> monitorul nu afișează imagine; linii de pixeli moarte;</li>
<li><b>minore tip A:</b> 1–2 pixeli morți; butoanele de meniu se apasă greu;</li>
<li><b>minore tip B:</b> zgârieturi pe carcasă; ambalaj deteriorat.</li>
</ul>
<p><b>2)</b> N = 5000, N<sub>c</sub> = II, control normal ⇒ litera de cod L. La AQL = 0,15% litera L are săgeată în jos ⇒ planul literei M;
la AQL = 10% săgeată în sus ⇒ planul literei K.</p>
<p><b>3)</b> N = 5000, AQL = 0,65%, algoritmii pentru d = 0, 1 sau 2 defecte:</p>
<ul>
<li><b>Simplu</b> (200 produse): d = 0, 1, 2 ≤ A = 3 ⇒ lotul se acceptă.</li>
<li><b>Dublu</b> (125 produse): d = 0, 1 ≤ {M("A_1=1")} ⇒ acceptare. d = 2: {M("A_1<2<R_1=4")} ⇒ al doilea eșantion de 125:
{M(r"d_1+d_2\le A_2=4")} ⇒ acceptare; {M(r"d_1+d_2\ge R_2=5")} ⇒ respingere.</li>
<li><b>Multiplu</b> (câte 50, defecte cumulate): pas 1: {M("A_1")} = # ⇒ se continuă; pas 2: {M("A_2=0")} ⇒ d = 0 se acceptă;
pas 3: {M("A_3=1")} ⇒ d = 1 se acceptă; pas 4: {M("A_4=2")} ⇒ d = 2 se acceptă (dacă nu mai apar defecte).</li>
</ul>
<p>Numărul minim de pași la sondajul multiplu: <span class="rez">2 pași</span>.</p>
<p><b>4)</b> N = 20000 ⇒ litera de cod M. La controlul sever n rămâne 315, iar A și R scad cu 2 (7/8 → 5/6): lotul se respinge mai ușor.</p>

<h2>3. Răspunsuri la întrebări</h2>
<p><b>1)</b> La atribute produsul e doar bun / defect: control ieftin și rapid, dar cu puțină informație, deci eșantioane mai mari.
La măsurare se măsoară caracteristica: mai multă informație și eșantioane mai mici, dar fiecare verificare costă mai mult și trebuie
cunoscută legea de distribuție a caracteristicii.</p>
<p><b>2)</b> Nivel de control mai ridicat ⇒ literă de cod mai mare ⇒ n mai mare ⇒ riscurile α și β mai mici, dar cost mai mare.</p>
<p><b>3)</b> Lot foarte bun sau foarte slab ⇒ planuri duble / multiple (decid din primele eșantioane, mai puține produse controlate).
Calitate intermediară (în jurul AQL) sau necunoscută ⇒ plan simplu.</p>
<p><b>4)</b> sqconline.com, MIL-STD-105E: N = 5000, nivel II, AQL = 1% ⇒ litera L; normal simplu n = 200, Ac = 5, Re = 6;
dublu {M("n_1=n_2=125")}, Ac/Re = 2/5 și 6/7; multiplu 7 × 50: #/4, 1/5, 2/6, 3/7, 5/8, 7/9, 9/10; sever n = 200, Ac = 3, Re = 4;
redus n = 80, Ac = 2, Re = 5. Graficul OC al planului simplu: {M(r"P_{acc}\approx0{,}95")} la p ≈ 1,3%, 0,5 la p ≈ 2,8%, 0,10 la p ≈ 4,6%.</p>
"""
    return pagina("CAF – Lucrarea 1: Controlul statistic de recepție al componentelor electronice", corp)


# ------------------------------------------------------------------ L2
def l2():
    corp = f"""
{nota('Scrii de mână doar partea teoretică și cele două observații de la final. Tabelele, calculele și graficele (punctele 1–6 și problema) sunt în <i>CAF L2 rezolvare.xlsx</i>.')}
<h2>Noțiuni teoretice</h2>
<p>Estimarea <b>neparametrică</b> se folosește când nu se cunoaște legea de distribuție a timpului de funcționare; valorile obținute nu se
pot extrapola în afara duratei încercării. n = numărul inițial de produse, r = numărul cumulat de defecte la momentul t,
n(t) = n − r, Δr(Δt) = defectările din intervalul (t, t+Δt).</p>
{D(r"\hat F(t)=\frac{r}{n};\qquad \hat R(t)=\frac{n-r}{n};\qquad \hat R(t_1,t_2)=\frac{\hat R(t_2)}{\hat R(t_1)}")}
{D(r"\hat{\bar f}(t,t+\Delta t)=\frac{\Delta r(\Delta t)}{n\cdot\Delta t};\qquad \hat{\bar z}(t,t+\Delta t)=\frac{\Delta r(\Delta t)}{n(t)\cdot\Delta t}\qquad[\mathrm{h}^{-1}]")}
{D(r"\hat t_\alpha:\ \hat F(\hat t_\alpha)=\alpha;\qquad \hat m=\frac{1}{n}\sum_{i=1}^{n}t_i;\qquad \hat D=\frac{1}{n}\sum_{i=1}^{n}(t_i-\hat m)^2;\qquad \hat\sigma=\sqrt{\hat D}")}

<h2>Observații</h2>
<p>• Cuantila {M(r"\hat t_\alpha")} = momentul la care apar n·α defecte; între două măsurători se interpolează liniar
(ex. {M(r"\hat t_{0{,}1}")}: 100 de defecte apar între 200 h, cu 90, și 300 h, cu 122 ⇒ ≈ 231 h).</p>
<p>• {H('m')}, {H('D')}, {H('σ')} nu se pot estima neparametric: încercările sunt trunchiate (la 3000 h mai funcționau 425 de tranzistoare,
la problemă 176 la 1000 h), deci nu se cunosc toate momentele de defectare.</p>
"""
    return pagina("CAF – Lucrarea 2: Calculul indicatorilor de fiabilitate prin metoda neparametrică", corp)


# ------------------------------------------------------------------ L3
def l3():
    alt = "".join(
        f"<tr><td>{i}</td><td>{t}</td><td>{nr(100 * F, 0)}</td><td>{nr(mlnR, 3)}</td><td>{nr(lnt, 3)}</td><td>{nr(yw, 3)}</td><td>{nr(z, 3)}</td></tr>"
        for i, t, F, lnt, mlnR, yw, z in C.L3_COORD)
    corp = f"""
{nota('''Scrii de mână doar partea teoretică și cele 3 grafice pe milimetric (cu câte un rând sub fiecare). Tabelul cu riscurile,
parametrii, concluzia și răspunsurile la întrebări sunt în <i>CAF L3 rezolvare.xlsx</i>.''')}
<h2>1. Noțiuni teoretice</h2>
<p>Metoda <b>parametrică</b>: a) se identifică legea de distribuție a timpului de funcționare; b) se estimează parametrii legii;
c) se calculează indicatorii de fiabilitate (care se pot extrapola în timp).</p>
<p><b>Identificarea legii</b>: cu {M(r"\hat F(t_i)=\dfrac{i}{n+1}")} se pun punctele în coordonatele în care legea presupusă devine o dreaptă
(hârtia probabilistică); dacă punctele se așază pe o dreaptă, legea se potrivește:</p>
{D(r"\text{exponențială: } R=e^{-\lambda t}\ \Rightarrow\ -\ln R=\lambda t")}
{D(r"\text{Weibull: } R=\exp\left(-\frac{t^{\beta}}{\alpha}\right)\ \Rightarrow\ \ln(-\ln R)=\beta\ln t-\ln\alpha")}
{D(r"\text{normală: } F=\Phi\left(\frac{t-\mu}{\sigma}\right)\ \Rightarrow\ z=\Phi^{-1}(F)=\frac{t-\mu}{\sigma}")}
<p>Testul <b>Kolmogorov–Smirnov</b>: dacă ecartul maxim {M("e_{max}")} dintre {M(r"\hat F(t_i)")} și F(t) a legii presupuse este
≤ {M("e_0")} (din tabel, după numărul de defectări și riscul α), legea se acceptă.</p>

<h2>2. Identificarea legii pe hârtie milimetrică</h2>
<p>n = 24 fotodiode, {M(r"\hat F(t_i)=\dfrac{i}{25}")}.</p>
<p><b>Graficul 1 – legea exponențială:</b> x = t [h], {M(r"y=-\ln\hat R(t)")}.<br>
Punctele nu se așază pe o dreaptă prin origine ⇒ legea exponențială nu se potrivește.</p>
<p><b>Graficul 2 – legea Weibull:</b> x = ln t, {M(r"y=\ln\big(-\ln\hat R(t)\big)")}.<br>
Punctele se așază pe o dreaptă cu panta β ≈ 3 ⇒ legea Weibull se potrivește.</p>
<p><b>Graficul 3 – legea normală:</b> x = t [h], {M(r"z=\Phi^{-1}\big(\hat F(t)\big)")}.<br>
Punctele sunt aproape de o dreaptă, dar se abat la capete.</p>

{nota(f'''<b>Cum faci graficele</b> (câte unul pe foaie, sau două pe o foaie dacă încap). Scrii titlul graficului și rândul de sub el de mai sus.<br>
• <b>Graficul 1:</b> axa t 0…1000 h, <b>1 cm = 100 h</b>; axa y 0…3,5, <b>1 cm = 0,25</b>. Puncte (t, −ln R̂). Dreapta y = λt trece prin (0; 0) și (1000; 1,82).<br>
• <b>Graficul 2:</b> axa x = ln t de la 4,6 la 7,0, <b>1 cm = 0,2</b>; axa y de la −3,5 la 1,5, <b>1 cm = 0,5</b>. Puncte (ln t, ln(−ln R̂)).
Dreapta trece prin (5,24; −3,5) și (6,92; 1,5).<br>
• <b>Graficul 3:</b> axa t 0…1000 h, <b>1 cm = 100 h</b>; axa z de la −2,5 la 2,5, <b>1 cm = 0,5</b>. Puncte (t, z).
Dreapta trece prin (139; −2) și (549; 0).<br>
<table class="mic"><tr><th>i</th><th>t (h)</th><th>F̂ (%)</th><th>−ln R̂</th><th>ln t</th><th>ln(−ln R̂)</th><th>z</th></tr>{alt}</table>''')}
{img('L3_mm_exp.png', 'Model graficul 1 (la scară)', '52%')}
{img('L3_mm_weibull.png', 'Model graficul 2 (la scară)', '60%')}
{img('L3_mm_normal.png', 'Model graficul 3 (la scară)', '52%')}
"""
    return pagina("CAF – Lucrarea 3: Calculul indicatorilor de fiabilitate prin metode parametrice", corp)


# ------------------------------------------------------------------ L4
def l4():
    corp = f"""
{nota('Scrii de mână doar ce e mai jos. Calculele de la exercițiile 1, 2, 3 și 5 sunt în <i>CAF L4 rezolvare.xlsx</i>.')}
<h2>1. Noțiuni teoretice</h2>
<p><b>Modelul structural de fiabilitate</b> este un graf al stărilor de succes: sistemul funcționează dacă există cel puțin o cale între
intrare și ieșire. Modele simple (serie, paralel, k din N, mixte) și nedecompozabile (punte, stea, triunghi).</p>
<p><b>Serie</b> (funcționează numai dacă funcționează toate componentele) și <b>paralel</b> (se defectează numai dacă se defectează toate):</p>
{D(r"R_s(t)=\prod_{i=1}^{N}R_i(t),\quad \lambda_s=\sum_{i=1}^{N}\lambda_i,\quad m_s=\frac{1}{\lambda_s};\qquad R_p(t)=1-\prod_{i=1}^{N}\big(1-R_i(t)\big)")}
<p><b>k din N</b> (cel puțin k componente identice funcționează) și <b>nedecompozabil</b> (formula probabilității totale cu un element „cheie” X):</p>
{D(r"R_s=\sum_{j=k}^{N}C_N^{\,j}R^{j}(1-R)^{N-j};\qquad R_s=R_X\cdot P(S/X)+(1-R_X)\cdot P(S/\overline{X})")}
<p><b>Legătura minimală</b> = mulțime de elemente a căror bună funcționare asigură funcționarea sistemului și care nu conține o submulțime
cu aceeași proprietate. <b>Tăietura minimală</b> = mulțime de elemente a căror defectare duce la defectarea sistemului și care nu conține
o submulțime cu aceeași proprietate.</p>

<h2>2. Desfășurarea lucrării</h2>
<p><b>2.</b> {M(r"m_p/m_s\approx3{,}3")} ⇒ media timpului de funcționare la paralel este de ≈ 3,3 ori mai mare decât la serie.</p>
<h3>4. a) E element cheie:</h3>
{D(r"R_s=R_E\cdot P(S/E)+(1-R_E)\cdot P(S/\overline{E})")}
{D(r"P(S/E)=(R_A+R_C-R_AR_C)(R_B+R_D-R_BR_D)")}
{D(r"P(S/\overline{E})=R_AR_B+R_CR_D-R_AR_BR_CR_D")}
{D(r"\boxed{\begin{aligned}R_s=\;&R_E(R_A+R_C-R_AR_C)(R_B+R_D-R_BR_D)\;+\\ +\;&(1-R_E)(R_AR_B+R_CR_D-R_AR_BR_CR_D)\end{aligned}}")}
<p><b>b)</b> Legături minimale: <b>AB, CD, AED, CEB</b>. &nbsp; Tăieturi minimale: {neg('A', 'C')}, &nbsp;{neg('B', 'D')}, &nbsp;{neg('A', 'E', 'D')}, &nbsp;{neg('C', 'E', 'B')}.</p>
<h3>5. a) Legături minimale</h3>
<p>(a) inel: <b>E</b>, <b>ABCD</b>.</p>
<p>(b) mesh (16): <b>E</b>; <b>AH, FJ, ID</b>; <b>ABJ, AGD, FBH, FCD, IGH, ICJ</b>; <b>ABCD, AGCJ, FBGD, FCGH, IGBJ, ICBH</b>.</p>
<h3>b) Funcția de fiabilitate (p = 0,7, q = 0,3)</h3>
{D(r"R_a=1-(1-R_E)(1-R_AR_BR_CR_D)")}
<p>Mesh: probabilitatea totală pe E, apoi după starea triunghiului B, C, G:</p>
{D(r"R_b=R_E+(1-R_E)\cdot R'")}
{D(r"R'=(p^3+3p^2q)(1-q^3)^2+3pq^2\Big\{1-\big[1-(1-q^2)^2\big](1-p^2)\Big\}+q^3\big[1-(1-p^2)^3\big]")}
<p>{M(r"F_a/F_b\approx12")} ⇒ rețeaua mesh are probabilitatea de defectare de ≈ 12 ori mai mică decât rețeaua inel.</p>
{nota('''Diagonalele F…J sunt luate tot cu R = 0,7. 0,9814 e verificat prin enumerarea celor 2<sup>10</sup> stări. Colegii au 0,9994 pentru că au tratat
cele 16 legături ca independente (dar au elemente comune) – dacă te întreabă profesorul, asta e explicația.''')}
"""
    return pagina("CAF – Lucrarea 4: Modele structurale de fiabilitate", corp)


# ------------------------------------------------------------------ L5
def l5():
    corp = f"""
{nota('Scrii de mână doar partea teoretică și cele două concluzii. Modelul, tabelele și graficele sunt în <i>CAF L5 rezolvare.xlsx</i>.')}
<h2>1. Noțiuni teoretice</h2>
<p>Rata defectărilor depinde de solicitările electrice, mecanice și termice; dependența de temperatură e dată de legea lui <b>Arrhenius</b>:</p>
{D(r"\lambda=\lambda_r+(\lambda_0+\lambda_1K+\lambda_2K^n)\cdot\exp\left(-\frac{B}{T}\right),\qquad B=\frac{Q_a}{k}")}
<p>K = factorul de încărcare (solicitarea de lucru / solicitarea maximă), {M("Q_a")} = energia de activare, k = constanta lui Boltzmann.
Pentru rezistoare cu peliculă de carbon (rata se dublează la fiecare 27,5 °C):</p>
{D(r"\lambda_R=\left(0{,}2+4{,}8\cdot K^2\cdot 2^{(\theta-30)/27{,}5}\right)\cdot10^{-9}\ \mathrm{h}^{-1}")}
<p><b>MIL-HDBK-217</b> [defectări/10<sup>6</sup> h], pentru rezistoare și condensatoare (λ<sub>b</sub> = rata de bază, π = factori de
temperatură, putere, solicitare, capacitate, tensiune, rezistență serie, calitate, mediu):</p>
{D(r"\lambda_p=\lambda_b\pi_T\pi_P\pi_S\pi_Q\pi_E;\qquad \lambda_p=\lambda_b\pi_T\pi_C\pi_V\pi_{SR}\pi_Q\pi_E")}
<p>Model serie (sistemul se defectează la defectarea oricărei componente):</p>
{D(r"R_s(t)=\prod_{i=1}^{8}R_i(t)=e^{-\lambda_s t},\qquad \lambda_s=4\lambda_R+3\lambda_C+\lambda_T;\qquad R(t)=e^{-\lambda_p t}")}

<h2>2. Concluzii</h2>
<p><b>4.</b> Temperatura mai mică și calitatea mai bună (S în loc de R) scad rata defectărilor, mai ales la condensator.</p>
<p><b>5.</b> Rezistor: la jumătate din putere (0,25 W) λ scade cu ≈ 42%. Condensator: la 0,5 V în loc de 5 V, λ scade de ≈ 370 de ori.</p>
"""
    return pagina("CAF – Lucrarea 5: Influența solicitărilor și a mediului ambiant asupra ratei defectărilor", corp)


def construieste(nume_html, html, pdf):
    cale_html = os.path.join(AICI, nume_html)
    with open(cale_html, "w", encoding="utf-8") as f:
        f.write(html)
    # KaTeX + PDF: node instrumente/katex_pdf.js (cere NODE_PATH către un node_modules cu katex)
    subprocess.run(["node", os.path.join(REPO, "instrumente", "katex_pdf.js"), cale_html, pdf], check=True)


if __name__ == "__main__":
    for k, fn in ((1, l1), (2, l2), (3, l3), (4, l4), (5, l5)):
        pdf = os.path.join(REPO, "caf", f"Lucrarea {k}", f"CAF L{k} referat de copiat.pdf")
        construieste(f"referat_L{k}.html", fn(), pdf)
