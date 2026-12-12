"""Genereaza foile de copiat de mana pentru referatele CAF L1-L5 (HTML cu formule TeX -> KaTeX -> PDF).

Ruleaza: python genereaza_referate.py  (din folderul sursa; Python >= 3.12, NODE_PATH catre un node_modules cu katex).
Scrie PDF-urile in caf/Lucrarea N/. Casetele gri din PDF sunt indicatii pentru Traian (nu se copiaza).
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
    oc = C.L1_OC_P
    rand_oc = "".join(
        f"<tr><td>{d}</td><td>{nr(aql, 2) if aql < 1 else nr(aql, 1)}</td>"
        + "".join(f"<td>{nr(v, 3) if v < 10 else nr(v, 2)}</td>" for v in oc[aql]) + "</tr>"
        for d, (aql, _, _) in zip(["critice", "majore", "minore A", "minore B"], C.L1_OC))
    cap_plan = """<tr><th rowspan="2">{0}</th><th rowspan="2">AQL<br>%</th><th colspan="3">Sondaj simplu</th><th colspan="5">Sondaj dublu</th><th colspan="15">Sondaj multiplu</th></tr>
<tr><th>n</th><th>A</th><th>R</th><th>n</th><th>A1</th><th>R1</th><th>A2</th><th>R2</th><th>n</th>
<th>A1</th><th>R1</th><th>A2</th><th>R2</th><th>A3</th><th>R3</th><th>A4</th><th>R4</th><th>A5</th><th>R5</th><th>A6</th><th>R6</th><th>A7</th><th>R7</th></tr>"""
    corp = f"""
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

<h3>2) N = 5000, N<sub>c</sub> = II, control normal → litera de cod L</h3>
<table class="f9">
{cap_plan.format('Defecte')}
<tr><td>critice</td><td>0,15</td><td>315</td><td>1</td><td>2</td><td>200</td><td>0</td><td>2</td><td>1</td><td>2</td><td>80</td>
<td>#</td><td>2</td><td>#</td><td>2</td><td>0</td><td>2</td><td>0</td><td>3</td><td>1</td><td>3</td><td>1</td><td>3</td><td>2</td><td>3</td></tr>
<tr><td>majore</td><td>0,65</td><td>200</td><td>3</td><td>4</td><td>125</td><td>1</td><td>4</td><td>4</td><td>5</td><td>50</td>
<td>#</td><td>3</td><td>0</td><td>3</td><td>1</td><td>4</td><td>2</td><td>5</td><td>3</td><td>6</td><td>4</td><td>6</td><td>6</td><td>7</td></tr>
<tr><td>minore A</td><td>2,5</td><td>200</td><td>10</td><td>11</td><td>125</td><td>5</td><td>9</td><td>12</td><td>13</td><td>50</td>
<td>0</td><td>5</td><td>3</td><td>8</td><td>6</td><td>10</td><td>8</td><td>13</td><td>11</td><td>15</td><td>14</td><td>17</td><td>18</td><td>19</td></tr>
<tr><td>minore B</td><td>10</td><td>125</td><td>21</td><td>22</td><td>80</td><td>11</td><td>16</td><td>26</td><td>27</td><td>32</td>
<td>2</td><td>9</td><td>7</td><td>14</td><td>13</td><td>19</td><td>19</td><td>25</td><td>25</td><td>29</td><td>31</td><td>33</td><td>37</td><td>38</td></tr>
</table>
<p>(la AQL 0,15% litera L are săgeată în jos → planul literei M; la AQL 10% săgeată în sus → planul literei K)</p>

<h3>3) N = 5000 (litera L), AQL = 0,65%</h3>
<table class="f9">
{cap_plan.format('N')}
<tr><td>5000</td><td>0,65</td><td>200</td><td>3</td><td>4</td><td>125</td><td>1</td><td>4</td><td>4</td><td>5</td><td>50</td>
<td>#</td><td>3</td><td>0</td><td>3</td><td>1</td><td>4</td><td>2</td><td>5</td><td>3</td><td>6</td><td>4</td><td>6</td><td>6</td><td>7</td></tr>
</table>
<p>Mărimea eșantionului: simplu n = 200; dublu {M("n_1=n_2=125")}; multiplu 7 × 50.</p>
<ul>
<li><b>Simplu</b> (200 produse): d = 0, 1, 2 ≤ A = 3 ⇒ lotul se acceptă.</li>
<li><b>Dublu</b> (125 produse): d = 0, 1 ≤ {M("A_1=1")} ⇒ acceptare. d = 2: {M("A_1<2<R_1=4")} ⇒ al doilea eșantion de 125:
{M(r"d_1+d_2\le A_2=4")} ⇒ acceptare; {M(r"d_1+d_2\ge R_2=5")} ⇒ respingere.</li>
<li><b>Multiplu</b> (câte 50, defecte cumulate): pas 1: {M("A_1")} = # ⇒ se continuă; pas 2: {M("A_2=0")} ⇒ d = 0 se acceptă;
pas 3: {M("A_3=1")} ⇒ d = 1 se acceptă; pas 4: {M("A_4=2")} ⇒ d = 2 se acceptă (dacă nu mai apar defecte).</li>
</ul>
<p>Numărul minim de pași la sondajul multiplu: <span class="rez">2 pași</span>.</p>

<h3>4) N = 20000, AQL = 1% → litera de cod M</h3>
<table>
<tr><th rowspan="2">N</th><th rowspan="2">AQL %</th><th colspan="3">normal</th><th colspan="3">sever</th></tr>
<tr><th>n</th><th>A</th><th>R</th><th>n</th><th>A</th><th>R</th></tr>
<tr><td>20000</td><td>1</td><td>315</td><td>7</td><td>8</td><td>315</td><td>5</td><td>6</td></tr>
</table>
<p>La controlul sever n rămâne 315, iar A și R scad cu 2 (7/8 → 5/6): lotul se respinge mai ușor.</p>

<h3>5) Caracteristicile operative, N = 5000 (litera L)</h3>
<table class="mic">
<tr><th rowspan="2">Defecte</th><th>{M("P_{acc}")}</th>{''.join(f'<th>P{i}</th>' for i in range(1, 10))}</tr>
<tr><th>AQL %</th>{''.join(f'<th>{nr(v, 2)}</th>' for v in C.PACC)}</tr>
{rand_oc}
</table>
<p>(valorile lui p sunt în %; graficul {M("P_{acc}(p)")} pentru cele 4 AQL este pe hârtia milimetrică)</p>
{nota('''<b>Graficul pe milimetric</b> (toate 4 curbele pe aceeași foaie): axa p [%] 0…28, <b>1 cm = 2%</b>; axa P<sub>acc</sub> 0…1,
<b>1 cm = 0,1</b>. Pentru fiecare AQL pui cele 9 puncte din tabel și le unești; notezi AQL-ul lângă curbă. Modelul de mai jos e la scara asta.''')}
{img('L1_OC.png', 'Model (nu se copiază, se desenează pe milimetric)', '80%')}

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
    rows = ""
    for i, t in enumerate(C.L2_T):
        dr = "–" if C.L2_DR[i] is None else C.L2_DR[i]
        f = "–" if C.L2_f[i] is None else nr(C.L2_f[i] * 1e4, 2)
        z = "–" if C.L2_z[i] is None else nr(C.L2_z[i] * 1e4, 2)
        rows += (f"<tr><td>{t}</td><td>{C.L2_R[i]}</td><td>{dr}</td><td>{C.L2_NT[i]}</td><td>{nr(C.L2_F[i], 3)}</td>"
                 f"<td>{nr(C.L2_Rel[i], 3)}</td><td>{f}</td><td>{z}</td></tr>")
    q1 = C.l2_quantila(0.1)
    q5 = C.l2_quantila(0.5)
    prow = ""
    for k, (a, b, d) in enumerate(C.P_INT):
        prow += (f"<tr><td>{a} – {b}</td><td>{b - a}</td><td>{d}</td><td>{C.P_NT[k]}</td><td>{C.P_NT[k + 1]}</td>"
                 f"<td>{C.P_R[k + 1]}</td><td>{nr(C.P_Rel[k + 1], 3)}</td><td>{sci(C.P_Z[k], 2)}</td></tr>")
    corp = f"""
<h2>1. Noțiuni teoretice</h2>
<p>Estimarea <b>neparametrică</b> se folosește când nu se cunoaște legea de distribuție a timpului de funcționare; valorile obținute nu se
pot extrapola în afara duratei încercării. n = numărul inițial de produse, r = numărul cumulat de defecte la momentul t,
n(t) = n − r, Δr(Δt) = defectările din intervalul (t, t+Δt).</p>
{D(r"\hat F(t)=\frac{r}{n};\qquad \hat R(t)=\frac{n-r}{n};\qquad \hat R(t_1,t_2)=\frac{\hat R(t_2)}{\hat R(t_1)}")}
{D(r"\hat{\bar f}(t,t+\Delta t)=\frac{\Delta r(\Delta t)}{n\cdot\Delta t};\qquad \hat{\bar z}(t,t+\Delta t)=\frac{\Delta r(\Delta t)}{n(t)\cdot\Delta t}\qquad[\mathrm{h}^{-1}]")}
{D(r"\hat t_\alpha:\ \hat F(\hat t_\alpha)=\alpha;\qquad \hat m=\frac{1}{n}\sum_{i=1}^{n}t_i;\qquad \hat D=\frac{1}{n}\sum_{i=1}^{n}(t_i-\hat m)^2;\qquad \hat\sigma=\sqrt{\hat D}")}

<h2>2. Desfășurarea lucrării</h2>
<h3>(1) n = 1000 de tranzistoare, Δt = 100 h</h3>
<p>1. ({BH('f')} și {BH('z')} pe intervalul (t<sub>i</sub>, t<sub>i</sub> + 100 h), în 10<sup>−4</sup> h<sup>−1</sup>)</p>
<table class="mic" style="page-break-inside: auto">
<thead><tr><th>{M("t_i")} (h)</th><th>{M("r")}</th><th>{M(r"\Delta r(\Delta t_i)")}</th><th>{M("n(t_i)")}</th><th>{M(r"\hat F(t_i)")}</th><th>{M(r"\hat R(t_i)")}</th>
<th>{M(r"\hat{\bar f}(t_i,t_i+\Delta t)")}<br>{M(r"[10^{-4}\,\mathrm{h}^{-1}]")}</th><th>{M(r"\hat{\bar z}(t_i,t_i+\Delta t)")}<br>{M(r"[10^{-4}\,\mathrm{h}^{-1}]")}</th></tr></thead>
{rows}
</table>
<p>2., 3. Graficele sunt pe hârtia milimetrică.</p>
<p>4. Cuantile:</p>
<p class="eq">{M(r"\hat t_{0{,}1}")}: r(200) = 90 &lt; 100 &lt; r(300) = 122 ⇒</p>
{D(r"\hat t_{0{,}1}\approx 200+\frac{100-90}{122-90}\cdot100=\boxed{" + nr(q1[4], 0) + r"\ \mathrm{h}}")}
<p class="eq">{M(r"\hat t_{0{,}5}")}: r(2700) = 480 &lt; 500 &lt; r(2800) = 505 ⇒</p>
{D(r"\hat t_{0{,}5}\approx 2700+\frac{500-480}{505-480}\cdot100=\boxed{" + nr(q5[4], 0) + r"\ \mathrm{h}}")}
<p class="eq">{M(r"\hat t_{0{,}9}")}: la 3000 h s-au defectat doar 575 &lt; 900 ⇒ <span class="rez">nu se poate determina</span></p>
<p>5.</p>
{D(r"\hat R(500,\,1500)=\frac{\hat R(1500)}{\hat R(500)}=\frac{0{,}685}{0{,}833}=\boxed{" + tn(C.L2_R500_1500, 3) + "}")}
<p>6. {H('m')}, {H('D')}, {H('σ')}: <span class="rez">nu se pot estima neparametric</span> (încercare trunchiată: la 3000 h mai funcționau 425 de tranzistoare).</p>

<h3>(2) Problemă: n = 200 tranzistoare, încercare trunchiată fără înlocuire, 1000 h</h3>
<table class="mic">
<tr><th>Interval (h)</th><th>{M(r"\Delta t")}</th><th>{M(r"\Delta r")}</th><th>{M("n(t)")}</th><th>{M(r"n(t+\Delta t)")}</th><th>r cumulat</th><th>{M(r"\hat R(t+\Delta t)")}</th><th>{M(r"\hat{\bar z}(t,t+\Delta t)\ [\mathrm{h}^{-1}]")}</th></tr>
{prow}
</table>
{D(r"\hat F(200)=\frac{12}{200}=\boxed{0{,}06};\qquad \hat R(600)=\frac{200-17}{200}=\boxed{0{,}915}")}
<p class="eq">{H('F')}(1500): <span class="rez">nu se poate estima</span> (încercarea s-a oprit la 1000 h)</p>
{D(r"\hat{\bar f}(200,\,400)=\frac{3}{200\cdot200}=\boxed{7{,}5\cdot10^{-5}\,\mathrm{h}^{-1}}")}
{D(r"\hat{\bar z}(100,\,600)=\frac{195-183}{195\cdot500}=\boxed{1{,}23\cdot10^{-4}\,\mathrm{h}^{-1}}")}
{D(r"\hat{\bar z}(200,\,600)=\frac{188-183}{188\cdot400}=\boxed{6{,}65\cdot10^{-5}\,\mathrm{h}^{-1}}")}
<p class="eq">{H('m')}, {H('σ')}: <span class="rez">nu se pot estima neparametric</span> (la 1000 h mai funcționau 176 de tranzistoare)</p>
<p class="eq">{M(r"\hat t_{0{,}05}")}: r(100) = 5 &lt; 10 &lt; r(200) = 12 ⇒</p>
{D(r"\hat t_{0{,}05}\approx100+\frac{10-5}{12-5}\cdot100\approx\boxed{171\ \mathrm{h}}")}
<p class="eq">{M(r"\hat t_{0{,}1}")}: r(800) = 20 = n·α ⇒ {M(r"\boxed{\hat t_{0{,}1}=800\ \mathrm{h}}")}; &nbsp;
{M(r"\hat t_{0{,}2}")}: la 1000 h s-au defectat doar 24 &lt; 40 ⇒ <span class="rez">nu se poate determina</span></p>
<p>(2) Graficele {H('R')}(t) și {BH('z')}(t) sunt pe hârtia milimetrică.</p>

<h2 class="pb">Grafice (pe hârtie milimetrică)</h2>
{nota('''<b>Grafic 1 – F(t) și R(t):</b> axa t 0…3000 h, <b>1 cm = 200 h</b>; axa verticală 0…1, <b>1 cm = 0,1</b>. Puncte (t<sub>i</sub>, F̂) și (t<sub>i</sub>, R̂) din tabel.''')}
{img('L2_F_R.png', 'Model grafic 1 (la scară)', '70%')}
{nota('''<b>Grafic 2 – f(t) și z(t):</b> axa t ca la graficul 1; axa verticală 0…9·10<sup>−4</sup> h<sup>−1</sup>, <b>1 cm = 1·10<sup>−4</sup> h<sup>−1</sup></b>.
Punctul se pune la <b>mijlocul intervalului</b> (50, 150, …, 2950 h).''')}
{img('L2_f_z.png', 'Model grafic 2 (la scară)', '70%')}
{nota('''<b>Grafic 3 – problema, R(t):</b> axa t 0…1000 h, <b>1 cm = 100 h</b>; axa R 0,86…1, <b>1 cm = 0,02</b>.
<b>Grafic 4 – problema, z(t):</b> axa t la fel; axa z 0…4·10<sup>−4</sup> h<sup>−1</sup>, <b>1 cm = 0,5·10<sup>−4</sup></b>; z se desenează în <b>trepte</b> (câte un segment orizontal pe fiecare interval).''')}
{img('L2P_R.png', 'Model grafic 3', '48%')}
{img('L2P_z.png', 'Model grafic 4', '48%')}
"""
    return pagina("CAF – Lucrarea 2: Calculul indicatorilor de fiabilitate prin metoda neparametrică", corp)


# ------------------------------------------------------------------ L3
def l3():
    rows = ""
    for i, t, F, lnt, mlnR, yw, z in C.L3_COORD:
        rows += f"<tr><td>{i}</td><td>{t}</td><td>{nr(100 * F, 0)}</td><td>{nr(100 * (1 - F), 0)}</td></tr>"
    alt = ""
    for i, t, F, lnt, mlnR, yw, z in C.L3_COORD:
        alt += f"<tr><td>{i}</td><td>{nr(mlnR, 3)}</td><td>{nr(lnt, 3)}</td><td>{nr(yw, 3)}</td><td>{nr(z, 3)}</td></tr>"
    d = C.L3_DMAX
    corp = f"""
<h2>1. Noțiuni teoretice</h2>
<p>Metoda <b>parametrică</b>: a) se identifică legea de distribuție a timpului de funcționare; b) se estimează parametrii legii;
c) se calculează indicatorii de fiabilitate (care se pot extrapola în timp).</p>
<p><b>Identificarea legii</b>: punctele {M(r"(t_i,\ \hat F(t_i))")}, cu {M(r"\hat F(t_i)=\dfrac{i}{n+1}")}, se pun pe <b>hârtia probabilistică</b>
a legii testate; dacă legea e cea presupusă, punctele se așază pe o dreaptă. Testul <b>Kolmogorov–Smirnov</b>: dacă ecartul maxim
{M("e_{max}")} dintre puncte și dreaptă este ≤ {M("e_0")} (din tabel, după numărul de defectări și riscul α), legea se acceptă.</p>
<p><b>Weibull</b> (γ = 0, {M(r"\alpha=\eta^\beta")}):</p>
{D(r"F(t)=1-\exp\left(-\frac{t^{\beta}}{\alpha}\right);\qquad y=-\ln\left[\ln\frac{1}{1-F}\right]=-\beta\ln t+\ln\alpha")}
{D(r"R(t)=\exp\left(-\frac{t^{\beta}}{\alpha}\right);\qquad z(t)=\frac{\beta}{\alpha}\,t^{\beta-1};\qquad m=\frac{\eta}{\beta}\,\Gamma\!\left(\frac{1}{\beta}\right)")}

<h2>2. Desfășurarea lucrării</h2>
<p>n = 24 fotodiode, încercare exhaustivă, {M(r"\hat F(t_i)=\dfrac{i}{25}")}:</p>
<table class="mic">
<tr><th>{M("i")}</th><th>{M("t_i")} (h)</th><th>{M(r"\hat F")} (%)</th><th>{M(r"\hat R")} (%)</th></tr>
{rows}
</table>
<h3>I. Identificarea legii de distribuție</h3>
<p>Pe hârtia exponențială punctele fac o curbă; pe hârtia Weibull se așază cel mai bine pe o dreaptă; pe hârtia normală sunt aproape
de o dreaptă, cu abateri la capete (hârtiile sunt anexate). Testul Kolmogorov–Smirnov:</p>
<table>
<tr><th>Risc</th><th>Lege exponențială</th><th>Lege Weibull</th><th>Lege normală</th></tr>
<tr><td>0,01</td><td>respinsă</td><td>acceptată</td><td>respinsă</td></tr>
<tr><td>0,2</td><td>respinsă</td><td>acceptată</td><td>acceptată</td></tr>
<tr><td>0,5</td><td>respinsă</td><td>acceptată</td><td>acceptată</td></tr>
<tr><td>0,995</td><td>acceptată</td><td>acceptată</td><td>acceptată</td></tr>
</table>
<p>{M("e_{max}")}: exponențială {nr(d['exp'], 3)}; Weibull {nr(d['weibull'], 3)}; normală {nr(d['normal'], 3)} ⇒
<span class="rez">se adoptă legea Weibull</span> (acceptată la toate riscurile, cel mai mic ecart).</p>
<h3>II. Parametrii legilor</h3>
<ul>
<li>exponențială: λ = 0,001821 h<sup>−1</sup>;</li>
<li><b>Weibull</b>: <span class="rez">β = 2,974</span>, <span class="rez">α = 1,953·10<sup>8</sup></span>, {M(r"\eta=\alpha^{1/\beta}\approx613\ \mathrm{h}")};</li>
<li>normală: μ = 549 h, σ<sup>2</sup> = 41143,13 h<sup>2</sup>, σ = 205,08 h (valoarea corectată dată de aplicație).</li>
</ul>

<h2>3. Răspunsuri la întrebări</h2>
<p><b>1)</b> Metoda neparametrică (indicatorii direct din numărul de defectări, fără o lege presupusă) și metoda parametrică (se identifică
legea, se estimează parametrii, apoi se calculează indicatorii).</p>
<p><b>2)</b> Neparametrică: + simplă, fără ipoteze despre lege; − nu se poate extrapola, iar m și D nu se pot estima la încercări trunchiate.
Parametrică: + indicatorii se pot calcula la orice moment (extrapolare); − calcule mai complicate, iar o lege greșită dă rezultate greșite.</p>
<p><b>3)</b> Metoda neparametrică; se obțin 4 indicatori: F(t), R(t), f(t) și z(t) (f și z ca valori medii pe intervale).</p>
<p><b>4)</b> Legea presupusă e doar o ipoteză, iar testul verifică dacă se potrivește cu datele. Kolmogorov–Smirnov: se compară ecartul maxim
dintre {M(r"\hat F(t_i)")} și F(t) a legii presupuse cu valoarea limită {M("e_0")}: {M(r"e_{max}\le e_0")} ⇒ ipoteza se acceptă.</p>

<h2 class="pb">Grafice: cele 3 hârtii probabilistice</h2>
{nota('''Hârtiile sunt în <i>caf/Lucrarea 3/</i>: <i>paper_exponential.pdf</i>, <i>paper_weibull.pdf</i> (<b>pagina 4</b>, un ciclu, 100–1000 h),
<i>paper_normal.pdf</i>. Le printezi și pui punctele din tabel:<br>
• exponențială: (t<sub>i</sub>, R̂ %), axa de jos 0…1000 h; dreapta pleacă din (0; 100%) și trece prin (549 h; 36,8%);<br>
• Weibull: (t<sub>i</sub>, F̂ %); dreapta trece pe la (613 h; 63,2%), panta β ≈ 3;<br>
• normală: (t<sub>i</sub>, F̂ %), axa de jos 0…1000 h; dreapta trece prin (549 h; 50%) și (754 h; 84%).''')}
{img('L3_weibull.png', 'Model hârtia Weibull', '55%')}
{img('L3_exp.png', 'Model hârtia exponențială', '55%')}
{img('L3_normal.png', 'Model hârtia normală', '55%')}
{nota('''<b>Doar dacă nu poți printa hârtiile:</b> pe milimetric simplu, cu coordonatele de mai jos: exponențial x = t, y = −ln R̂;
Weibull x = ln t, y = ln(−ln R̂) (panta = β); normal x = t, y = z.<br>
<table class="mic"><tr><th>i</th><th>−ln R̂</th><th>ln t</th><th>ln(−ln R̂)</th><th>z = Φ<sup>−1</sup>(F̂)</th></tr>''' + alt + '</table>')}
"""
    return pagina("CAF – Lucrarea 3: Calculul indicatorilor de fiabilitate prin metode parametrice", corp)


# ------------------------------------------------------------------ L4
def l4():
    e2, e3, e5 = C.L4_EX2, C.L4_EX3, C.L4_EX5
    Fa, Fb = 1 - e5["Ra"], 1 - e5["Rb"]
    corp = f"""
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
<h3>1. Serie, 1000 de componente, λ<sub>i</sub> = 10<sup>−5</sup> h<sup>−1</sup></h3>
{D(r"\lambda_s=1000\cdot10^{-5}=10^{-2}\,\mathrm{h}^{-1};\qquad R_s(50)=e^{-0{,}01\cdot50}=e^{-0{,}5}=\boxed{" + tn(C.L4_EX1_R, 4) + r"}")}
{D(r"m_s=\frac{1}{\lambda_s}=\boxed{100\ \mathrm{h}}")}

<h3>2. Două componente, λ<sub>1</sub> = 3·10<sup>−5</sup> h<sup>−1</sup>, λ<sub>2</sub> = 5·10<sup>−5</sup> h<sup>−1</sup></h3>
{D(r"R_1(1000)=e^{-0{,}03}=" + tn(e2['R1'], 4) + r";\qquad R_2(1000)=e^{-0{,}05}=" + tn(e2['R2'], 4))}
{D(r"\text{Paralel: } R_p(1000)=1-(1-R_1)(1-R_2)=1-" + tn(1 - e2['R1'], 4) + r"\cdot" + tn(1 - e2['R2'], 4) + r"=\boxed{" + tn(e2['Rp'], 4) + "}")}
{D(r"m_p=\frac{1}{\lambda_1}+\frac{1}{\lambda_2}-\frac{1}{\lambda_1+\lambda_2}=33333+20000-12500=\boxed{40833\ \mathrm{h}}")}
{D(r"\text{Serie: } m_s=\frac{1}{\lambda_1+\lambda_2}=\frac{1}{8\cdot10^{-5}}=\boxed{12500\ \mathrm{h}};\qquad \frac{m_p}{m_s}\approx3{,}27")}
<p class="eq">⇒ media timpului de funcționare la paralel este de ≈ 3,3 ori mai mare decât la serie.</p>

<h3>3. Sistem mixt, R<sub>A</sub> = … = R<sub>H</sub> = 0,98</h3>
<p>A în serie cu [(B–C) ∥ (D–E)], totul în paralel cu F–G–H:</p>
{D(r"R_{BC}=R_{DE}=0{,}98^2=0{,}9604;\qquad R_{BC\parallel DE}=1-0{,}0396^2=" + tn(e3['Rpar'], 6))}
{D(r"R_{sus}=0{,}98\cdot" + tn(e3['Rpar'], 6) + "=" + tn(e3['Rsus'], 6) + r";\qquad R_{jos}=0{,}98^3=" + tn(e3['Rjos'], 6))}
{D(r"R_{sis}=1-(1-R_{sus})(1-R_{jos})=1-" + tn(1 - e3['Rsus'], 6) + r"\cdot" + tn(1 - e3['Rjos'], 6) + r"=\boxed{" + tn(e3['R'], 4) + "}")}

<h3>4. Puntea: A, B sus; C, D jos; E între nodurile din mijloc</h3>
<p><b>a)</b> E element cheie:</p>
{D(r"R_s=R_E\cdot P(S/E)+(1-R_E)\cdot P(S/\overline{E})")}
{D(r"P(S/E)=(R_A+R_C-R_AR_C)(R_B+R_D-R_BR_D)")}
{D(r"P(S/\overline{E})=R_AR_B+R_CR_D-R_AR_BR_CR_D")}
{D(r"\boxed{\begin{aligned}R_s=\;&R_E(R_A+R_C-R_AR_C)(R_B+R_D-R_BR_D)\;+\\ +\;&(1-R_E)(R_AR_B+R_CR_D-R_AR_BR_CR_D)\end{aligned}}")}
<p><b>b)</b> Legături minimale: <b>AB, CD, AED, CEB</b>. &nbsp; Tăieturi minimale: {neg('A', 'C')}, &nbsp;{neg('B', 'D')}, &nbsp;{neg('A', 'E', 'D')}, &nbsp;{neg('C', 'E', 'B')}.</p>

<h3>5. Rețele cu 5 noduri (1 = intrare, 5 = ieșire), R<sub>i</sub> = p = 0,7, q = 0,3</h3>
<p><b>(a) Inel:</b> a) legături minimale: <b>E</b>, <b>ABCD</b>.</p>
{D(r"\text{b) } R_a=1-(1-R_E)(1-R_AR_BR_CR_D)=1-0{,}3\cdot(1-0{,}7^4)=\boxed{" + tn(e5['Ra'], 4) + "}")}
<p><b>(b) Mesh:</b> a) legături minimale (16): <b>E</b>; <b>AH, FJ, ID</b>; <b>ABJ, AGD, FBH, FCD, IGH, ICJ</b>;
<b>ABCD, AGCJ, FBGD, FCGH, IGBJ, ICBH</b>.</p>
<p>b) Probabilitatea totală pe E, apoi după starea triunghiului B, C, G (dintre nodurile 2, 3, 4):</p>
{D(r"R_b=R_E+(1-R_E)\cdot R'")}
{D(r"R'=(p^3+3p^2q)(1-q^3)^2+3pq^2\Big\{1-\big[1-(1-q^2)^2\big](1-p^2)\Big\}+q^3\big[1-(1-p^2)^3\big]")}
{D(r"R'=" + tn(e5['P3'], 3) + r"\cdot" + tn(e5['c3'], 4) + "+" + tn(e5['P1'], 3) + r"\cdot" + tn(e5['c1'], 4) + "+" + tn(e5['P0'], 3) + r"\cdot" + tn(e5['c0'], 4) + "=" + tn(e5['Rp'], 4))}
{D(r"R_b=0{,}7+0{,}3\cdot" + tn(e5['Rp'], 4) + r"=\boxed{" + tn(e5['Rb'], 4) + "}")}
{D(r"F_a=1-R_a=" + tn(Fa, 4) + r";\qquad F_b=1-R_b=" + tn(Fb, 4) + r";\qquad \frac{F_a}{F_b}\approx" + tn(Fa / Fb, 1))}
<p class="eq">⇒ rețeaua mesh are probabilitatea de defectare de ≈ 12 ori mai mică decât rețeaua inel.</p>
{nota('''Diagonalele F…J sunt luate tot cu R = 0,7. 0,9814 e verificat prin enumerarea celor 2<sup>10</sup> stări. Colegii au 0,9994 pentru că au tratat
cele 16 legături ca independente (dar au elemente comune) – dacă te întreabă profesorul, asta e explicația.''')}
"""
    return pagina("CAF – Lucrarea 4: Modele structurale de fiabilitate", corp)


# ------------------------------------------------------------------ L5
def l5():
    lam = C.L5_LAMBDA
    rel = C.L5_REL
    rows = ""
    for k, t in enumerate(C.L5_T):
        rows += (f"<tr><td>{t}</td>" + "".join(f"<td>{nr(rel['R'][m][k], 8)}</td>" for m in ("Laborator", "Aerian", "Naval"))
                 + "".join(f"<td>{nr(rel['C'][m][k], 6)}</td>" for m in ("Laborator", "Aerian", "Naval")) + "</tr>")
    corp = f"""
<h2>1. Noțiuni teoretice</h2>
<p>Rata defectărilor depinde de solicitările electrice, mecanice și termice; dependența de temperatură e dată de legea lui <b>Arrhenius</b>:</p>
{D(r"\lambda=\lambda_r+(\lambda_0+\lambda_1K+\lambda_2K^n)\cdot\exp\left(-\frac{B}{T}\right),\qquad B=\frac{Q_a}{k}")}
<p>K = factorul de încărcare (solicitarea de lucru / solicitarea maximă), {M("Q_a")} = energia de activare, k = constanta lui Boltzmann.
Pentru rezistoare cu peliculă de carbon (rata se dublează la fiecare 27,5 °C):</p>
{D(r"\lambda_R=\left(0{,}2+4{,}8\cdot K^2\cdot 2^{(\theta-30)/27{,}5}\right)\cdot10^{-9}\ \mathrm{h}^{-1}")}
<p><b>MIL-HDBK-217</b> [defectări/10<sup>6</sup> h], pentru rezistoare și condensatoare (λ<sub>b</sub> = rata de bază, π = factori de
temperatură, putere, solicitare, capacitate, tensiune, rezistență serie, calitate, mediu):</p>
{D(r"\lambda_p=\lambda_b\pi_T\pi_P\pi_S\pi_Q\pi_E;\qquad \lambda_p=\lambda_b\pi_T\pi_C\pi_V\pi_{SR}\pi_Q\pi_E")}
{D(r"R(t)=e^{-\lambda_p t}")}

<h2>2. Desfășurarea lucrării</h2>
<h3>1. Modelul structural</h3>
<p>Sistemul (4 rezistoare, 3 condensatoare, 1 tranzistor) se defectează la defectarea oricărei componente ⇒ <b>model serie</b>:</p>
{D(r"R_s(t)=\prod_{i=1}^{8}R_i(t)=e^{-\lambda_s t},\qquad \lambda_s=4\lambda_R+3\lambda_C+\lambda_T")}
<p class="eq">Graful: &nbsp; I → [R<sub>1</sub>] → [R<sub>2</sub>] → [R<sub>3</sub>] → [R<sub>4</sub>] → [C<sub>1</sub>] → [C<sub>2</sub>] → [C<sub>3</sub>] → [T] → E</p>
<h3>2. Rata de defectare previzională λ<sub>p</sub> (sqconline.com, MIL-HDBK-217)</h3>
<p>Rezistor: fixed, film, calitate R, 0,5 W / 1 W. Condensator: fixed, ceramic, 1 µF, calitate R, 1 V nominal, 5 V aplicat, 100 Ω.</p>
<table>
<tr><th rowspan="2">Mediul de funcționare</th><th rowspan="2">Temperatura (°C)</th><th colspan="2">λ<sub>p</sub> [defectări/10<sup>6</sup> h]</th></tr>
<tr><th>Rezistor</th><th>Condensator</th></tr>
<tr><td>Laborator (GB)</td><td>20</td><td>{nr(lam['R']['Laborator'], 6)}</td><td>{nr(lam['C']['Laborator'], 6)}</td></tr>
<tr><td>Aerian (AIF)</td><td>40</td><td>{nr(lam['R']['Aerian'], 6)}</td><td>{nr(lam['C']['Aerian'], 6)}</td></tr>
<tr><td>Naval (NS)</td><td>60</td><td>{nr(lam['R']['Naval'], 6)}</td><td>{nr(lam['C']['Naval'], 6)}</td></tr>
</table>
<h3>3. Funcția de fiabilitate, 0…1000 h</h3>
<table class="mic">
<tr><th rowspan="2">t (h)</th><th colspan="3">Rezistor</th><th colspan="3">Condensator</th></tr>
<tr><th>Laborator</th><th>Aerian</th><th>Naval</th><th>Laborator</th><th>Aerian</th><th>Naval</th></tr>
{rows}
</table>
<p>Graficele (rezistor și condensator) sunt pe hârtia milimetrică.</p>
<h3>4. Modificarea unor parametri (λ<sub>p</sub> în 10<sup>−6</sup> h<sup>−1</sup>)</h3>
<table>
<tr><th>Modificare</th><th>Rezistor</th><th>Condensator</th></tr>
<tr><td>Aerian 40 °C → 30 °C</td><td>0,009279 → 0,008413</td><td>1,654289 → 1,077985</td></tr>
<tr><td>Naval 60 °C → 30 °C</td><td>0,005785 → 0,004390</td><td>1,683068 → 0,503060</td></tr>
<tr><td>Aerian, calitate R → S</td><td>0,009279 → 0,002784</td><td>1,654289 → 0,496287</td></tr>
</table>
<p>Temperatura mai mică și calitatea mai bună scad rata defectărilor.</p>
<h3>5. Micșorarea solicitărilor electrice (λ<sub>p</sub> în 10<sup>−6</sup> h<sup>−1</sup>)</h3>
<table>
<tr><th rowspan="2">Mediul</th><th colspan="2">Rezistor (P<sub>d</sub>)</th><th colspan="2">Condensator (tensiunea aplicată)</th></tr>
<tr><th>0,5 W</th><th>0,25 W</th><th>5 V</th><th>0,5 V</th></tr>
<tr><td>Laborator</td><td>0,000329</td><td>0,000191</td><td>0,045481</td><td>0,000124</td></tr>
<tr><td>Aerian</td><td>0,009279</td><td>0,005378</td><td>1,654289</td><td>0,004505</td></tr>
<tr><td>Naval</td><td>0,005785</td><td>0,003353</td><td>1,683068</td><td>0,004583</td></tr>
</table>
<p>Rezistor: λ scade cu ≈ 42% la jumătate din putere. Condensator: la 0,5 V în loc de 5 V, λ scade de ≈ 370 de ori.</p>

<h2 class="pb">Grafice (pe hârtie milimetrică)</h2>
{nota('''Axa verticală <b>nu pornește de la 0</b>. <b>Rezistor:</b> t 0…1000 h, <b>1 cm = 100 h</b>; R de la 0,999990 la 1, <b>1 cm = 0,000001</b>.
<b>Condensator:</b> t la fel; R de la 0,9982 la 1, <b>1 cm = 0,0002</b>. Câte 11 puncte pentru fiecare mediu, din tabel.''')}
{img('L5_R_rezistor.png', 'Model grafic rezistor (la scară)', '58%')}
{img('L5_R_condensator.png', 'Model grafic condensator (la scară)', '58%')}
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
