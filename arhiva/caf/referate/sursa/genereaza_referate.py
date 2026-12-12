"""Genereaza foile de copiat de mana pentru referatele CAF L1-L5 (HTML -> PDF cu Chrome headless).

Ruleaza: python3 genereaza_referate.py  (din folderul sursa). Scrie PDF-urile in caf/Lucrarea N/.
Casetele gri din PDF sunt indicatii pentru Traian (nu se copiaza).
"""
import math
import os
import subprocess

import calcule as C

AICI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AICI, "..", "..", "..", ".."))
GRAF = os.path.join(AICI, "grafice")
CHROME = os.environ.get("CHROME", "google-chrome")

CSS = """
@page { size: A4; margin: 14mm 16mm; }
body { font-family: "Times New Roman", "Liberation Serif", serif; font-size: 12pt; line-height: 1.42; color: #000; }
h1 { font-size: 15.5pt; text-align: center; margin: 0 0 2px; }
.sub { text-align: center; margin-bottom: 10px; }
h2 { font-size: 13.2pt; margin: 13px 0 5px; }
h3 { font-size: 12.2pt; margin: 9px 0 4px; }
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
math { font-family: "Times New Roman", "Liberation Serif", serif; font-size: 1em; }
.k { font-weight: bold; }
"""


# ------------------------------------------------------------------ mici ajutoare
def H(s):
    return f'<math><mover accent="true"><mi mathvariant="normal">{s}</mi><mo>^</mo></mover></math>'


def BH(s):
    return (f'<math><mover accent="true"><mover accent="true"><mi mathvariant="normal">{s}</mi><mo>¯</mo></mover>'
            f'<mo>^</mo></mover></math>')


def fr(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'


def nr(x, nd=3):
    return f"{x:.{nd}f}".replace(".", ",")


def sci(x, nd=2, exp=None):
    if exp is None:
        exp = math.floor(math.log10(abs(x)))
    m = x / 10 ** exp
    return f"{nr(m, nd)}·10<sup>{str(exp).replace('-', '−')}</sup>"


def mii(x):
    return f"{int(round(x)):,}".replace(",", " ")


def neg(s):
    return f'<span style="text-decoration: overline">{s}</span>'


def nota(html):
    return f'<div class="nota"><b class="t">Pentru tine (nu se copiază):</b> {html}</div>'


def img(nume, cap, latime="100%"):
    cale = "file://" + os.path.join(GRAF, nume)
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
    corp = f"""
{nota('''Se copiază tot ce e cu negru, pe foi A4 (scris de mână), apoi graficul de la punctul 5 pe <b>hârtie milimetrică</b>.
La punctul 1 am ales produsul „monitor”, iar la punctele 2, 3 și 5 lotul N = 5000 (litera de cod L). Dacă la laborator ai ales alt N,
spune-mi și refac tabelele. Valorile vin din tabelele MIL-STD-105E (I, II-A, II-B, III-A, IV-A, X-L), aceleași pe care le folosește aplicația și sqconline.''')}

<h2>1. Scopul lucrării</h2>
<p>Studiul controlului statistic de recepție prin atribute al componentelor electronice, după standardul MIL-STD-105E
„Sampling procedures and tables for inspection by attributes” (în România STAS 3160-84).</p>

<h2>2. Noțiuni teoretice</h2>
<p><b>Controlul de recepție</b> stabilește, pe baza unor reguli obiective (raționamente probabilistice și procedee statistice),
dacă un lot de produse se <b>acceptă</b> sau se <b>respinge</b> față de specificații. Se face prin <b>sondaj</b>: se verifică un eșantion
aleator de n produse din lotul de N produse și decizia se ia pe baza lui.</p>
<p>Controlul prin eșantionare este un test de ipoteze statistice. Fie p = fracțiunea defectivă a lotului și p<sub>0</sub> un nivel critic:</p>
<p class="eq">H<sub>1</sub>: p ≤ p<sub>0</sub> → lotul se acceptă; &nbsp;&nbsp; H<sub>2</sub>: p &gt; p<sub>0</sub> → lotul se respinge.</p>
<p><b>Caracteristica operativă</b> (OC) a planului: P<sub>acc</sub> = f(p) = probabilitatea de acceptare a lotului în funcție de proporția de defecte.</p>
<ul>
<li>[0, p<sub>1</sub>] = zona de acceptare; (p<sub>1</sub>, p<sub>2</sub>) = zona de indiferență (risc); [p<sub>2</sub>, 100%] = zona de respingere;</li>
<li>p<sub>1</sub> = <b>AQL</b> (nivel de calitate acceptabil): P<sub>acc</sub>(AQL) = 1 − α;</li>
<li>p<sub>2</sub> = <b>LQ</b> (fracțiunea defectivă tolerată), de la care beneficiarul nu mai acceptă lotul: P<sub>acc</sub>(LQ) = β;</li>
<li>p<sub>0</sub> = fracțiunea defectivă probabilă: P<sub>acc</sub>(p<sub>0</sub>) = 0,5;</li>
<li>α = riscul de ordinul I (al <b>producătorului</b>): un lot bun este respins; β = riscul de ordinul II (al <b>beneficiarului</b>): un lot slab este acceptat.</li>
<li>La controlul 100% caracteristica este ideală, o treaptă în p<sub>0</sub> (P<sub>acc</sub> = 1 pentru p ≤ p<sub>0</sub>, 0 în rest).</li>
</ul>
{nota('Aici desenează o curbă OC generală (în formă de S întors, de la 1 la 0) și marchează pe ea 1−α, 0,5, β pe axa P<sub>acc</sub> și p<sub>1</sub>, p<sub>0</sub>, p<sub>2</sub> pe axa p, plus cele 3 zone. Alături, caracteristica ideală (treaptă în p<sub>0</sub>). Ca în figura din fișa lucrării, pag. 2–3.')}
<p><b>Elementele unui plan de control prin atribute:</b> N = volumul lotului; N<sub>c</sub> = nivelul de control (3 niveluri generale I, II, III,
uzual II, și 4 speciale S-1…S-4), care împreună cu N dă <b>litera de cod</b> (tabelul I); AQL; n = volumul eșantionului;
A = numărul de acceptare; R = numărul de respingere.</p>
<p><b>AQL după tipul defectelor:</b> critice (pot duce la efecte grave) 0,1…0,4%; majore (reduc utilizarea produsului) 0,4…1%;
minore tip A (reduc puțin utilizarea) 1,5…4%; minore tip B (aspect estetic) 4…10%.</p>
<p><b>Tipuri de planuri:</b></p>
<ul>
<li><b>sondaj simplu</b>: se extrage eșantionul de n produse și se găsesc d defecte; d ≤ A → lotul se acceptă; d ≥ R → lotul se respinge;</li>
<li><b>sondaj dublu</b>: primul eșantion n<sub>1</sub>, d<sub>1</sub> defecte: d<sub>1</sub> ≤ A<sub>1</sub> → acceptare; d<sub>1</sub> ≥ R<sub>1</sub> → respingere;
A<sub>1</sub> &lt; d<sub>1</sub> &lt; R<sub>1</sub> → se extrage al doilea eșantion n<sub>2</sub>, d = d<sub>1</sub> + d<sub>2</sub>: d ≤ A<sub>2</sub> → acceptare, d ≥ R<sub>2</sub> → respingere;</li>
<li><b>sondaj multiplu</b>: la fel ca dublul, dar cu cel mult 7 eșantioane; după fiecare se compară numărul cumulat de defecte cu A<sub>i</sub>, R<sub>i</sub>
(# = acceptarea nu este permisă la acel pas).</li>
</ul>
<p><b>Severitatea controlului:</b> <b>normal</b> – când nu există temeri asupra calității; <b>sever</b> – A și R mai mici; se trece la el când
2 din 5 loturi consecutive au fost respinse la prima prezentare și se revine la normal după 5 loturi consecutive acceptate;
<b>redus</b> – când nu s-au respins loturi și numărul total de defecte din ultimele 10 loturi nu depășește limita din tabelul VIII (T2).</p>
<p>Controlul prin atribute se folosește când caracteristicile de calitate nu sunt măsurabile sau când e suficient să știm dacă sunt în toleranță.</p>

<h2>3. Desfășurarea lucrării</h2>
<h3>1) Exemple de defecte – produs ales: monitor</h3>
<ul>
<li><b>critice</b> (AQL 0,15%): carcasa sau conectorul ajung sub tensiune (izolație defectă la sursa internă) – pericol de electrocutare;
supraîncălzire cu fum / miros de ars; cablu de alimentare cu izolația deteriorată;</li>
<li><b>majore</b> (AQL 0,65%): monitorul nu pornește sau nu afișează imagine; linii / coloane de pixeli moarte; o intrare video (HDMI, DisplayPort)
nu funcționează; imaginea pâlpâie;</li>
<li><b>minore tip A</b> (AQL 2,5%): 1–2 pixeli morți; iluminare neuniformă a ecranului (pete la margini); butoanele de meniu se apasă greu;
piciorul nu se fixează bine;</li>
<li><b>minore tip B</b> (AQL 10%): zgârieturi pe carcasă; logo imprimat strâmb; diferențe de nuanță la plastic; ambalaj deteriorat.</li>
</ul>

<h3>2) Planurile de control: N = 5000, N<sub>c</sub> = II, control normal → litera de cod L</h3>
<table class="f9">
<tr><th rowspan="2">Defecte</th><th rowspan="2">AQL<br>%</th><th colspan="3">Sondaj simplu</th><th colspan="5">Sondaj dublu</th><th colspan="15">Sondaj multiplu</th></tr>
<tr><th>n</th><th>A</th><th>R</th><th>n</th><th>A1</th><th>R1</th><th>A2</th><th>R2</th><th>n</th>
<th>A1</th><th>R1</th><th>A2</th><th>R2</th><th>A3</th><th>R3</th><th>A4</th><th>R4</th><th>A5</th><th>R5</th><th>A6</th><th>R6</th><th>A7</th><th>R7</th></tr>
<tr><td>critice</td><td>0,15</td><td>315</td><td>1</td><td>2</td><td>200</td><td>0</td><td>2</td><td>1</td><td>2</td><td>80</td>
<td>#</td><td>2</td><td>#</td><td>2</td><td>0</td><td>2</td><td>0</td><td>3</td><td>1</td><td>3</td><td>1</td><td>3</td><td>2</td><td>3</td></tr>
<tr><td>majore</td><td>0,65</td><td>200</td><td>3</td><td>4</td><td>125</td><td>1</td><td>4</td><td>4</td><td>5</td><td>50</td>
<td>#</td><td>3</td><td>0</td><td>3</td><td>1</td><td>4</td><td>2</td><td>5</td><td>3</td><td>6</td><td>4</td><td>6</td><td>6</td><td>7</td></tr>
<tr><td>minore A</td><td>2,5</td><td>200</td><td>10</td><td>11</td><td>125</td><td>5</td><td>9</td><td>12</td><td>13</td><td>50</td>
<td>0</td><td>5</td><td>3</td><td>8</td><td>6</td><td>10</td><td>8</td><td>13</td><td>11</td><td>15</td><td>14</td><td>17</td><td>18</td><td>19</td></tr>
<tr><td>minore B</td><td>10</td><td>125</td><td>21</td><td>22</td><td>80</td><td>11</td><td>16</td><td>26</td><td>27</td><td>32</td>
<td>2</td><td>9</td><td>7</td><td>14</td><td>13</td><td>19</td><td>19</td><td>25</td><td>25</td><td>29</td><td>31</td><td>33</td><td>37</td><td>38</td></tr>
</table>
<p>Obs.: la AQL = 0,15% litera L are săgeată în jos → se folosește planul literei M (n = 315 / 200 / 80); la AQL = 10% săgeată în sus →
planul literei K (n = 125 / 80 / 32). La dublu și multiplu n este volumul fiecărui eșantion; # = acceptarea nu e permisă la acel pas.</p>

<h3>3) N = 5000 (litera L), AQL = 0,65%</h3>
<table class="f9">
<tr><th rowspan="2">N</th><th rowspan="2">AQL %</th><th colspan="3">Sondaj simplu</th><th colspan="5">Sondaj dublu</th><th colspan="15">Sondaj multiplu</th></tr>
<tr><th>n</th><th>A</th><th>R</th><th>n</th><th>A1</th><th>R1</th><th>A2</th><th>R2</th><th>n</th>
<th>A1</th><th>R1</th><th>A2</th><th>R2</th><th>A3</th><th>R3</th><th>A4</th><th>R4</th><th>A5</th><th>R5</th><th>A6</th><th>R6</th><th>A7</th><th>R7</th></tr>
<tr><td>5000</td><td>0,65</td><td>200</td><td>3</td><td>4</td><td>125</td><td>1</td><td>4</td><td>4</td><td>5</td><td>50</td>
<td>#</td><td>3</td><td>0</td><td>3</td><td>1</td><td>4</td><td>2</td><td>5</td><td>3</td><td>6</td><td>4</td><td>6</td><td>6</td><td>7</td></tr>
</table>
<p>Mărimea eșantionului: simplu n = 200; dublu n<sub>1</sub> = n<sub>2</sub> = 125 (cel mult 250); multiplu 7 eșantioane de câte 50 (cel mult 350).</p>
<p><b>Algoritmii pentru d = 0, 1, 2 defecte găsite:</b></p>
<ul>
<li><b>Simplu:</b> se extrag 200 de produse; d = 0, 1 sau 2 ≤ A = 3 ⇒ <b>lotul se acceptă</b> din primul pas în toate cele 3 cazuri
(s-ar respinge abia la d ≥ R = 4).</li>
<li><b>Dublu:</b> se extrag 125 de produse (d<sub>1</sub> = d).
d = 0 sau 1 ≤ A<sub>1</sub> = 1 ⇒ lotul se acceptă după primul eșantion.
d = 2: A<sub>1</sub> = 1 &lt; 2 &lt; R<sub>1</sub> = 4 ⇒ se extrage al doilea eșantion de 125 și se adună defectele: d<sub>1</sub> + d<sub>2</sub> ≤ A<sub>2</sub> = 4
(adică d<sub>2</sub> ≤ 2) ⇒ acceptare; d<sub>1</sub> + d<sub>2</sub> ≥ R<sub>2</sub> = 5 (d<sub>2</sub> ≥ 3) ⇒ respingere.</li>
<li><b>Multiplu</b> (eșantioane de 50, se compară numărul <b>cumulat</b> de defecte): pas 1: A<sub>1</sub> = # (nu se poate accepta), R<sub>1</sub> = 3 ⇒
pentru d = 0, 1, 2 se continuă; pas 2 (100 produse): A<sub>2</sub> = 0 ⇒ d = 0 se <b>acceptă la pasul 2</b>; d = 1, 2 continuă (&lt; R<sub>2</sub> = 3);
pas 3 (150): A<sub>3</sub> = 1 ⇒ d = 1 se acceptă la pasul 3; pas 4 (200): A<sub>4</sub> = 2 ⇒ d = 2 se acceptă la pasul 4
(dacă în eșantioanele următoare nu mai apar defecte).</li>
</ul>
<p>Numărul minim de pași la sondajul multiplu în acest caz: <span class="rez">2 pași</span> (la primul eșantion acceptarea nu e permisă – „#”).</p>

<h3>4) Control normal vs. sever: N = 20000, AQL = 1% → litera de cod M</h3>
<table>
<tr><th rowspan="2">N</th><th rowspan="2">AQL %</th><th colspan="3">normal</th><th colspan="3">sever</th></tr>
<tr><th>n</th><th>A</th><th>R</th><th>n</th><th>A</th><th>R</th></tr>
<tr><td>20000</td><td>1</td><td>315</td><td>7</td><td>8</td><td>315</td><td>5</td><td>6</td></tr>
</table>
<p>La controlul sever eșantionul rămâne același (n = 315), dar A și R scad cu 2 (7/8 → 5/6): lotul se respinge mai ușor, caracteristica
operativă se deplasează spre stânga și devine mai abruptă ⇒ beneficiarul este mai bine protejat (β mai mic), iar riscul furnizorului crește.</p>

<h3>5) Caracteristicile operative: N = 5000, litera de cod L</h3>
<table class="mic">
<tr><th rowspan="2">Defecte</th><th>P<sub>acc</sub></th>{''.join(f'<th>P{i}</th>' for i in range(1, 10))}</tr>
<tr><th>AQL %</th>{''.join(f'<th>{nr(v, 2)}</th>' for v in C.PACC)}</tr>
{rand_oc}
</table>
<p>(valorile lui p sunt în %, din tabelul X-L al standardului; planurile: AQL 0,15 → n = 315, A = 1; 0,65 → n = 200, A = 3;
2,5 → n = 200, A = 10; 10 → n = 125, A = 21)</p>
<p>Graficul P<sub>acc</sub>(p) pentru cele 4 valori AQL este pe foaia milimetrică anexată.</p>
{nota('''<b>Graficul pe hârtie milimetrică</b> (o singură foaie, toate 4 curbele): axa orizontală p [%] de la 0 la 28, scara <b>1 cm = 2%</b>
(14 cm); axa verticală P<sub>acc</sub> de la 0 la 1, scara <b>1 cm = 0,1</b> (10 cm). Pentru fiecare AQL pui cele 9 puncte (p; P<sub>acc</sub>) din
tabelul de mai sus și le unești cu o curbă netedă. Notezi lângă fiecare curbă AQL-ul. Curbele 0,15 și 0,65 sunt înghesuite lângă 0,
e normal: acolo planurile sunt cele mai severe. Modelul de mai jos e desenat exact la scara asta.''')}
{img('L1_OC.png', 'Model: așa trebuie să arate graficul (nu se copiază, se desenează de mână pe milimetric)', '92%')}

<h2>4. Răspunsuri la întrebări</h2>
<p><b>1) Planuri pe bază de atribute vs. pe bază de măsurare.</b> La atribute fiecare produs este doar clasificat bun / defect (decizie binară):
controlul este simplu, rapid și ieftin pe produs, fără aparatură de precizie și cu personal mai puțin calificat, dar dă puțină informație,
așa că pentru aceeași protecție (aceleași riscuri α, β) cere eșantioane mai mari. La măsurare se măsoară valoarea caracteristicii și se
calculează media și abaterea: se obține mai multă informație (cât de aproape sunt produsele de limitele de toleranță, tendințe ale procesului),
iar eșantioanele sunt mai mici pentru aceeași protecție; în schimb fiecare verificare costă mai mult (aparate, timp), trebuie cunoscută
legea de distribuție a caracteristicii (de obicei normală) și e nevoie de câte un plan pentru fiecare caracteristică.</p>
<p><b>2) Corelația nivel de control – risc – efectivul eșantionului.</b> Pentru același N, nivelul de control dă litera de cod, deci n.
Nivel mai ridicat (III față de II, I sau S-1…S-4) ⇒ literă de cod mai mare ⇒ n mai mare ⇒ caracteristica operativă mai abruptă ⇒ riscurile
α și β mai mici (loturile bune și cele slabe sunt mai bine separate), dar costul controlului crește. Nivelurile mici și cele speciale
(n mic, riscuri mari) se folosesc când controlul este scump sau distructiv.</p>
<p><b>3) Când se aplică planurile simple, duble, multiple.</b> Cele trei tipuri au practic aceeași caracteristică operativă; diferă numărul
mediu de produse controlate. Când lotul este <b>foarte bun</b> (p mult sub AQL) sau <b>foarte slab</b> (p mult peste LQ), planurile duble și mai ales
multiple decid din primele eșantioane, deci controlează în medie mai puține produse (avantajos la încercări scumpe sau distructive).
Când calitatea lotului este <b>intermediară</b> (în zona de risc, în jurul lui AQL) sau necunoscută, se ajunge des la eșantioanele următoare
și planul simplu este mai avantajos; el este și cel mai ușor de organizat și de aplicat. Planul dublu este un compromis
(și dă „o a doua șansă” lotului).</p>
<p><b>4) sqconline.com – Military Standard 105E Tables.</b> Parametri introduși: N = 5000, nivel general de inspecție II, AQL = 1%.
Rezultate: litera de cod L; control normal: sondaj simplu n = 200, Ac = 5, Re = 6; sondaj dublu n<sub>1</sub> = n<sub>2</sub> = 125,
Ac/Re = 2/5 și 6/7; sondaj multiplu 7 × 50: #/4, 1/5, 2/6, 3/7, 5/8, 7/9, 9/10; control sever: n = 200, Ac = 3, Re = 4; control redus: n = 80,
Ac = 2, Re = 5. Graficul afișat este caracteristica operativă a planului simplu normal: P<sub>acc</sub> ≈ 0,95 la p ≈ 1,3%, P<sub>acc</sub> = 0,5
la p ≈ 2,8% și P<sub>acc</sub> ≈ 0,10 la p ≈ 4,6%.</p>
{nota('Valorile de la întrebarea 4 sunt cele din tabelele standardului (site-ul le calculează la fel). Dacă ai timp, intră pe site cu acești parametri și verifică; dacă afișează altfel, scrie ce vezi acolo.')}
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
{nota('''Se copiază tot ce e cu negru. Tabelul mare (31 de rânduri) se scrie integral, e „tabelul de forma…” cerut. Graficele (2 pentru partea 1 și 2 pentru problemă)
se fac pe <b>hârtie milimetrică</b>, cu scările din casetele gri. Problema e rezolvată cu datele din <i>desfasurarea lucrarii 2.docx</i> de pe Moodle
(5, 7, 3, 2, 3, 4 defectări), varianta pe care ai lucrat-o și în Excel.''')}
<h2>1. Scopul lucrării</h2>
<p>Calculul indicatorilor de fiabilitate ai componentelor electronice pe baza rezultatelor experimentale, prin metoda neparametrică.</p>

<h2>2. Noțiuni teoretice</h2>
<p><b>Date inițiale.</b> Se face o încercare în laborator pe un eșantion de n componente prelevat aleator din lotul omogen care trebuie
caracterizat. Rezultatul îl formează momentele t<sub>i</sub> (i = 1…r) la care se defectează componente, după un criteriu de defectare
precis definit. Componentele defecte se pot înlocui cu altele noi (rar în practică), de unde r ≤ n. Dacă nu există un utilaj care să
înregistreze automat defectările, toate componentele se măsoară la momentele t<sub>j</sub> și se numără defectele cumulate (cazul lucrării:
măsurători din 100 în 100 de ore). Identitatea fiecărei componente se păstrează pentru analiza defectelor.</p>
<p><b>Estimații.</b> Valorile adevărate ale indicatorilor nu se pot calcula, pentru că se cunoaște doar un eșantion; se calculează
<b>estimații</b>: punctuale (o singură valoare) sau cu <b>interval de încredere</b> (limite θ<sub>inf</sub>, θ<sub>sup</sub> care conțin valoarea adevărată cu
probabilitatea 1 − α = nivel de încredere). Bilateral simetric: P(θ &lt; θ<sub>inf</sub>) = P(θ &gt; θ<sub>sup</sub>) = α/2; unilateral: P(θ &gt; θ<sub>inf</sub>) = 1 − α.</p>
<p><b>Estimarea neparametrică</b> se aplică atunci când nu se poate identifica legea de distribuție a timpului de funcționare.
Valorile obținute <b>nu pot fi extrapolate</b> pentru intervale de timp diferite de durata încercării.</p>
<p>Notații: n = numărul inițial de produse; r = numărul cumulat de defecte la momentul t; n(t) = n − r = produse în funcționare la t;
Δr(Δt) = defectări în intervalul (t, t+Δt).</p>
<p class="eq">{H('F')}(t) = {fr('r', 'n')} &nbsp;&nbsp; {H('R')}(t) = 1 − {H('F')}(t) = {fr('n − r', 'n')} &nbsp;&nbsp;
(dacă ultima defectare coincide cu t: {H('R')} = {fr('n − r + 1', 'n + 1')})</p>
<p class="eq">{H('f')}(t, t+Δt) = {fr('n(t) − n(t+Δt)', 'n·Δt')} = {fr('Δr(Δt)', 'n·Δt')} [h<sup>−1</sup>] &nbsp;&nbsp;
{H('z')}(t, t+Δt) = {fr('n(t) − n(t+Δt)', 'n(t)·Δt')} = {fr(H('f') + '(t, t+Δt)', H('R') + '(t)')} [h<sup>−1</sup>]</p>
<p>f(t) și z(t) nu se pot estima ca valori instantanee, ci doar ca valori medii, considerate constante pe un interval suficient de mic (t, t+Δt).</p>
<p class="eq">{H('t')}<sub>α</sub>: {H('F')}({H('t')}<sub>α</sub>) = α (momentul la care apar n·α defectări) &nbsp;&nbsp;
{H('R')}(t<sub>1</sub>, t<sub>2</sub>) = {fr(H('R') + '(t<sub>2</sub>)', H('R') + '(t<sub>1</sub>)')}</p>
<p class="eq">{H('m')} = {fr('Σ t<sub>i</sub>', 'n')} &nbsp;&nbsp; {H('D')} = {fr('Σ (t<sub>i</sub> − ' + H('m') + ')<sup>2</sup>', 'n')} &nbsp;&nbsp;
{H('σ')} = √{H('D')} &nbsp;&nbsp; (sumele se fac pe <b>toate</b> cele n produse ⇒ e nevoie de o încercare completă)</p>

<h2>3. Desfășurarea lucrării</h2>
<h3>(1) Încercare pe n = 1000 de tranzistoare, măsurate din 100 în 100 de ore (Δt = 100 h)</h3>
<p>1. Indicatorii estimați ({H('f')} și {H('z')} sunt pe intervalul (t<sub>i</sub>, t<sub>i</sub> + 100 h), în 10<sup>−4</sup> h<sup>−1</sup>):</p>
<table class="mic">
<tr><th>t<sub>i</sub> (h)</th><th>r</th><th>Δr(Δt<sub>i</sub>)</th><th>n(t<sub>i</sub>)</th><th>{H('F')}(t<sub>i</sub>)</th><th>{H('R')}(t<sub>i</sub>)</th>
<th>{H('f')}(t<sub>i</sub>, t<sub>i</sub>+Δt)<br>[10<sup>−4</sup> h<sup>−1</sup>]</th><th>{H('z')}(t<sub>i</sub>, t<sub>i</sub>+Δt)<br>[10<sup>−4</sup> h<sup>−1</sup>]</th></tr>
{rows}
</table>
<p>Exemplu de calcul (t = 500 h): {H('F')}(500) = 167/1000 = 0,167; {H('R')}(500) = 833/1000 = 0,833;
{H('f')}(500, 600) = (833 − 816)/(1000·100) = 1,7·10<sup>−4</sup> h<sup>−1</sup>; {H('z')}(500, 600) = 17/(833·100) = 2,04·10<sup>−4</sup> h<sup>−1</sup>.</p>
<p>2., 3. Graficele F(t), R(t) și f(t), z(t) sunt pe foile milimetrice anexate. Rata defectărilor are forma de „cadă de baie”: scade la
început (defectări timpurii, până la ≈ 500 h), este aproximativ constantă ≈ 2·10<sup>−4</sup> h<sup>−1</sup> între 500 și 2400 h (defectări
aleatoare, perioada de viață utilă) și crește după 2500 h (defectări de uzură).</p>
<p>4. Cuantilele ({H('t')}<sub>α</sub> = momentul la care s-au defectat n·α tranzistoare):</p>
<ul>
<li>α = 0,1: n·α = 100; r(200) = 90 &lt; 100 &lt; r(300) = 122 ⇒ {H('t')}<sub>0,1</sub> ∈ (200, 300) h; prin interpolare liniară
{H('t')}<sub>0,1</sub> ≈ 200 + {fr('100 − 90', '122 − 90')}·100 = <span class="rez">{nr(q1[4], 0)} h</span></li>
<li>α = 0,5: n·α = 500; r(2700) = 480 &lt; 500 &lt; r(2800) = 505 ⇒ {H('t')}<sub>0,5</sub> ≈ 2700 + {fr('500 − 480', '505 − 480')}·100 = <span class="rez">{nr(q5[4], 0)} h</span></li>
<li>α = 0,9: n·α = 900, dar până la 3000 h s-au defectat doar 575 ⇒ <span class="rez">{H('t')}<sub>0,9</sub> nu se poate determina</span> (nu se extrapolează).</li>
</ul>
<p>5. {H('R')}(500, 1500) = {fr(H('R') + '(1500)', H('R') + '(500)')} = {fr('0,685', '0,833')} = <span class="rez">{nr(C.L2_R500_1500, 3)}</span>
(probabilitatea ca un tranzistor care funcționa la 500 h să funcționeze și la 1500 h).</p>
<p>6. {H('m')}, {H('D')}, {H('σ')}: încercarea s-a oprit la 3000 h, când doar r = 575 din cele 1000 de tranzistoare se defectaseră;
momentele de defectare ale celorlalte 425 nu se cunosc ⇒ <span class="rez">{H('m')}, {H('D')}, {H('σ')} nu se pot estima neparametric</span>
(formulele cer toate cele n momente). Orientativ, luând defectările la mijlocul intervalelor (50, 150, …, 2950 h):
Σ Δr·t<sub>mijloc</sub> = {mii(C.L2_SUM_TMID)} h; media celor 575 defectate = {mii(C.L2_SUM_TMID)}/575 ≈ {nr(C.L2_M_DEFECTATE, 0)} h, iar pentru
tot lotul m &gt; ({mii(C.L2_SUM_TMID)} + 425·3000)/1000 ≈ {nr(C.L2_M_MIN, 0)} h.</p>
{nota('''La punctul 6 răspunsul corect pentru profesor este „nu se poate estima neparametric (încercare trunchiată)”: exact asta scrie el în feedback-ul
de la grila finală din 2021 (din Drive). Rândul „Orientativ…” arată că știi și ce ar da calculul.''')}
<h3>(2) Problemă: n = 200 tranzistoare, încercare trunchiată fără înlocuire, 1000 h</h3>
<table class="mic">
<tr><th>Interval (h)</th><th>Δt</th><th>Δr</th><th>n(t)</th><th>n(t+Δt)</th><th>r cumulat</th><th>{H('R')}(t+Δt)</th><th>{BH('z')}(t, t+Δt) [h<sup>−1</sup>]</th></tr>
{prow}
</table>
<p class="eq">{H('F')}(200) = {fr('r(200)', 'n')} = {fr('12', '200')} = <span class="rez">0,06</span> (funcția de repartiție, adimensional)</p>
<p class="eq">{H('R')}(600) = {fr('n − r(600)', 'n')} = {fr('200 − 17', '200')} = <span class="rez">0,915</span> (funcția de fiabilitate, adimensional)</p>
<p class="eq">{H('F')}(1500): încercarea s-a oprit la 1000 h ⇒ <span class="rez">nu se poate estima</span> (nu se extrapolează)</p>
<p class="eq">{BH('f')}(200, 400) = {fr('Δr', 'n·Δt')} = {fr('3', '200·200')} = <span class="rez">7,5·10<sup>−5</sup> h<sup>−1</sup></span> (densitatea de probabilitate medie)</p>
<p class="eq">{BH('z')}(100, 600) = {fr('n(100) − n(600)', 'n(100)·Δt')} = {fr('195 − 183', '195·500')} = <span class="rez">1,23·10<sup>−4</sup> h<sup>−1</sup></span> (rata medie a defectărilor)</p>
<p class="eq">{BH('z')}(200, 600) = {fr('n(200) − n(600)', 'n(200)·Δt')} = {fr('188 − 183', '188·400')} = <span class="rez">6,65·10<sup>−5</sup> h<sup>−1</sup></span></p>
<p class="eq">{H('m')}, {H('σ')}: la 1000 h funcționau încă 176 din 200 de tranzistoare ⇒ <span class="rez">nu se pot estima neparametric</span></p>
<p class="eq">{H('t')}<sub>0,05</sub>: n·α = 10 defectări; r(100) = 5 &lt; 10 &lt; r(200) = 12 ⇒ {H('t')}<sub>0,05</sub> ∈ (100, 200) h,
prin interpolare ≈ 100 + {fr('10 − 5', '12 − 5')}·100 ≈ <span class="rez">171 h</span></p>
<p class="eq">{H('t')}<sub>0,1</sub>: n·α = 20 defectări; r(800) = 20 ⇒ <span class="rez">{H('t')}<sub>0,1</sub> = 800 h</span></p>
<p class="eq">{H('t')}<sub>0,2</sub>: n·α = 40 defectări, dar până la 1000 h s-au defectat doar 24 ⇒ <span class="rez">nu se poate determina</span></p>
<p>(2) Graficele {H('R')}(t) și {H('z')}(t) sunt pe foaia milimetrică anexată: R scade repede în primele 200 h, apoi încet; z este mare în
primele 200 h (defectări timpurii) și apoi mică, aproximativ constantă.</p>

<h2 class="pb">Grafice (pe hârtie milimetrică)</h2>
{nota('''<b>Grafic 1 – F(t) și R(t) pe același grafic:</b> axa t de la 0 la 3000 h, scara <b>1 cm = 200 h</b> (15 cm); axa verticală de la 0 la 1,
<b>1 cm = 0,1</b> (10 cm). Pui punctele (t<sub>i</sub>, F̂) și (t<sub>i</sub>, R̂) din tabel (31 + 31 de puncte) și le unești; cele două curbe sunt simetrice față de 0,5.''')}
{img('L2_F_R.png', 'Model grafic 1 (la scară)', '78%')}
{nota('''<b>Grafic 2 – f(t) și z(t) pe același grafic:</b> axa t ca la graficul 1; axa verticală de la 0 la 9·10<sup>−4</sup> h<sup>−1</sup>,
<b>1 cm = 1·10<sup>−4</sup> h<sup>−1</sup></b> (9 cm). Fiecare valoare e media pe un interval, așa că punctul se pune la <b>mijlocul intervalului</b>
(50, 150, 250, … 2950 h) și punctele se unesc. Se vede „cada de baie” la z(t).''')}
{img('L2_f_z.png', 'Model grafic 2 (la scară)', '78%')}
{nota('''<b>Grafic 3 – problema, R(t):</b> axa t 0…1000 h, <b>1 cm = 100 h</b>; axa R de la 0,86 la 1 (nu de la 0, altfel nu se vede nimic),
<b>1 cm = 0,02</b> (7 cm). Puncte: (0; 1), (100; 0,975), (200; 0,94), (400; 0,925), (600; 0,915), (800; 0,90), (1000; 0,88).
<b>Grafic 4 – problema, z(t):</b> axa t la fel; axa z de la 0 la 4·10<sup>−4</sup> h<sup>−1</sup>, <b>1 cm = 0,5·10<sup>−4</sup></b> (8 cm).
Intervalele au lungimi diferite, deci z se desenează ca <b>trepte</b> (segment orizontal pe fiecare interval) cu valorile din tabelul problemei.''')}
{img('L2P_R.png', 'Model grafic 3', '52%')}
{img('L2P_z.png', 'Model grafic 4', '52%')}
"""
    return pagina("CAF – Lucrarea 2: Calculul indicatorilor de fiabilitate prin metoda neparametrică", corp)


# ------------------------------------------------------------------ L3
def l3():
    rows = ""
    for i, t, F, lnt, mlnR, yw, z in C.L3_COORD:
        rows += (f"<tr><td>{i}</td><td>{t}</td><td>{nr(100 * F, 0)}</td><td>{nr(100 * (1 - F), 0)}</td>"
                 f"<td>{nr(mlnR, 3)}</td><td>{nr(lnt, 3)}</td><td>{nr(yw, 3)}</td><td>{nr(z, 3)}</td></tr>")
    d = C.L3_DMAX
    corp = f"""
{nota('''<b>Aici e partea cu „puncte pe foaie și trasat dreapta”.</b> Cele 24 de puncte se pun pe <b>hârtii probabilistice</b>
(exponențială, Weibull, normală), nu pe milimetric simplu. Hârtiile sunt în repo, în <i>caf/Lucrarea 3/</i>:
<i>paper_exponential.pdf</i>, <i>paper_weibull.pdf</i> (ia <b>pagina 4</b>, cea cu un singur ciclu, axa t de la 100 la 1000 h)
și <i>paper_normal.pdf</i>. Le printezi, pui punctele din tabel și tragi cu rigla dreapta care trece cel mai aproape de puncte.
Dacă nu ai imprimantă: pe milimetric simplu, cu coordonatele transformate din ultimele coloane ale tabelului (explicat la pagina cu grafice).
Tabelul de risc și parametrii sunt cei din aplicația EMI, pe care ai rulat-o tu pe 5 noiembrie.''')}
<h2>1. Scopul lucrării</h2>
<p>Calculul indicatorilor de fiabilitate ai componentelor electronice pe baza rezultatelor experimentale, prin metoda parametrică.</p>

<h2>2. Noțiuni teoretice</h2>
<p>Pentru a putea <b>extrapola</b> în timp indicatorii de fiabilitate trebuie identificată legea de distribuție a timpului de bună funcționare;
metodele care fac această identificare se numesc <b>parametrice</b>. Estimarea parametrică are 3 etape: a) identificarea legii de distribuție;
b) estimarea parametrilor legii; c) calculul indicatorilor de fiabilitate.</p>
<p><b>a) Identificarea legii</b> se face prin verificarea ipotezelor statistice: ipoteza H<sub>0</sub> (de ex. „distribuția este Weibull”) se verifică
contra ipotezei alternative H<sub>1</sub> („este de alt tip”). Sunt posibile două erori: de ordinul I – se respinge H<sub>0</sub> deși este adevărată
(probabilitatea α = riscul de ordinul I); de ordinul II – se acceptă H<sub>0</sub> deși este falsă (β).</p>
<p>Pentru testul <b>Kolmogorov–Smirnov</b> rezultatele se reprezintă pe <b>hârtia probabilistică</b> a legii testate. Scările ei sunt alese astfel
încât, dacă legea este cea presupusă, punctele să se așeze aproximativ pe o dreaptă. Pentru Weibull:</p>
<p class="eq">F(t) = 1 − exp[−({fr('t − γ', 'η')})<sup>β</sup>], t ≥ γ; γ = parametru de poziție, β &gt; 0 = parametru de formă, η &gt; 0 = parametru de scară;</p>
<p class="eq">cu γ = 0 și α = η<sup>β</sup>, notând y = −ln(ln {fr('1', '1 − F')}): &nbsp; y = −β·ln t + ln α &nbsp; (1) &nbsp; – dreaptă în coordonatele (ln t, y)</p>
<p>Punctele sunt estimațiile neparametrice ale lui F: {H('F')}(t<sub>i</sub>) = {fr('i', 'n + 1')} dacă se cunosc momentele de defectare,
respectiv {H('F')}(t<sub>j</sub>) = {fr('n − n(t<sub>j</sub>)', 'n')} la măsurători periodice. Se trasează dreapta care aproximează cel mai bine punctele
(de ex. metoda celor mai mici pătrate).</p>
<p><b>Teorema Kolmogorov–Smirnov:</b> dacă ipoteza e adevărată, ecartul maxim e<sub>max</sub> dintre punctele înscrise și dreaptă este o variabilă
aleatoare cu aceeași distribuție, oricare ar fi legea verificată. Se alege valoarea limită e<sub>0</sub> (din tabel, în funcție de numărul de defectări
și de riscul α) astfel încât P(e<sub>max</sub> &gt; e<sub>0</sub>) = α: dacă e<sub>max</sub> ≤ e<sub>0</sub> ipoteza se acceptă, altfel se respinge.
Dezavantaj: metoda nu precizează riscul β de a accepta o ipoteză falsă. Se încearcă mai multe legi (mai multe hârtii) și se elimină cele
respinse; dacă se acceptă mai multe, decizia finală se ia din alte considerente decât cele statistice.</p>
<p><b>b) Parametrii</b> rezultă din (1) ca panta, respectiv ordonata la origine ale dreptei: prin punctul de coordonate (1, 0) se trasează
o paralelă la dreapta trasată inițial, care intersectează verticala ln t = 0 în punctul {H('β')}; dreapta inițială intersectează verticala
ln t = 0 în punctul ln {H('α')}<sub>1</sub>; dacă scara ln t a fost multiplicată cu 10<sup>k</sup>: {H('α')} = {H('α')}<sub>1</sub>·10<sup>k{H('β')}</sup>.
Pe hârtiile Weibull uzuale η se citește la F = 63,2%, iar β pe scara de pante.</p>
<p><b>c) Indicatorii</b> (Weibull, γ = 0): &nbsp; R(t) = e<sup>−t<sup>β</sup>/α</sup>; &nbsp; z(t) = {fr('β', 'α')}·t<sup>β−1</sup>; &nbsp;
m = ∫<sub>0</sub><sup>∞</sup> R(t)dt = {fr('η', 'β')}·Γ({fr('1', 'β')})</p>

<h2>3. Desfășurarea lucrării</h2>
<p>Încercare exhaustivă (toate se defectează) pe n = 24 de fotodiode. {H('F')}(t<sub>i</sub>) = i/(n+1) = i/25:</p>
<table class="mic">
<tr><th>i</th><th>t<sub>i</sub> (h)</th><th>{H('F')} (%)</th><th>{H('R')} = 1 − {H('F')} (%)</th>
<th>−ln {H('R')}</th><th>ln t<sub>i</sub></th><th>ln(−ln {H('R')})</th><th>z = Φ<sup>−1</sup>({H('F')})</th></tr>
{rows}
</table>
<p>(coloanele 3–4 se folosesc pe hârtiile probabilistice, coloanele 5–8 pentru trasarea pe hârtie milimetrică obișnuită)</p>

<h3>I. Identificarea legii de distribuție</h3>
<p>Punctele (t<sub>i</sub>, {H('F')}) au fost trecute pe cele 3 hârtii probabilistice (anexate). Pe hârtia <b>exponențială</b> punctele
formează o curbă, nu o dreaptă; pe hârtia <b>Weibull</b> se așază cel mai bine pe o dreaptă; pe hârtia <b>normală</b> sunt aproape de o dreaptă,
cu abateri mai mari la capete. Testul Kolmogorov–Smirnov (aplicația EMI, ecart maxim |i/n − F(t<sub>i</sub>)|):</p>
<table>
<tr><th>Risc</th><th>Lege exponențială</th><th>Lege Weibull</th><th>Lege normală</th></tr>
<tr><td>0,01</td><td>respinsă</td><td>acceptată</td><td>respinsă</td></tr>
<tr><td>0,2</td><td>respinsă</td><td>acceptată</td><td>acceptată</td></tr>
<tr><td>0,5</td><td>respinsă</td><td>acceptată</td><td>acceptată</td></tr>
<tr><td>0,995</td><td>acceptată</td><td>acceptată</td><td>acceptată</td></tr>
</table>
<p>Ecartul maxim: exponențială e<sub>max</sub> = {nr(d['exp'], 3)}; Weibull e<sub>max</sub> = {nr(d['weibull'], 3)}; normală e<sub>max</sub> = {nr(d['normal'], 3)}
(√n·e<sub>max</sub> = {nr(d['exp'] * math.sqrt(24), 2)}; {nr(d['weibull'] * math.sqrt(24), 2)}; {nr(d['normal'] * math.sqrt(24), 2)}).</p>
<p><b>Concluzie:</b> legea exponențială se respinge (se încadrează doar la 0,995), legea normală se respinge la 0,01 și se acceptă la rest,
iar legea <b>Weibull este acceptată la toate riscurile</b> și are cel mai mic ecart ⇒ <span class="rez">se adoptă legea Weibull</span>.
Cu β ≈ 3 &gt; 1 rata defectărilor crește în timp (defectări de uzură); pentru β ≈ 3,5 forma Weibull seamănă cu cea normală, de aceea
și legea normală trece testul la majoritatea riscurilor.</p>

<h3>II. Parametrii legilor (aplicația EMI)</h3>
<ul>
<li>exponențială: λ = 0,001821 h<sup>−1</sup> (m = 1/λ ≈ 549 h);</li>
<li><b>Weibull</b>: <span class="rez">β = 2,974</span>, <span class="rez">α = 1,953·10<sup>8</sup></span> (în F(t) = 1 − e<sup>−t<sup>β</sup>/α</sup>),
deci η = α<sup>1/β</sup> ≈ <b>613 h</b>;</li>
<li>normală: μ = 549 h, σ<sup>2</sup> = 41143,13 h<sup>2</sup>, σ = 205,08 h.</li>
</ul>
<p>Pe hârtia Weibull se citesc aproximativ aceleași valori: dreapta taie F = 63,2% la t ≈ 610 h (η), iar panta ei este β ≈ 3.</p>

<h2>4. Răspunsuri la întrebări</h2>
<p><b>1) Metodele de evaluare a indicatorilor de fiabilitate pe baza datelor experimentale:</b> metoda <b>neparametrică</b> – indicatorii
(F, R, f, z, cuantile) se estimează direct din numărul de defectări, fără a presupune o lege de distribuție (lucrarea 2); metoda
<b>parametrică</b> – se identifică legea de distribuție a timpului de funcționare, se estimează parametrii ei și apoi indicatorii se
calculează din expresiile legii (lucrarea 3).</p>
<p><b>2) Avantaje și dezavantaje.</b> Neparametrică: + simplă, rapidă, nu cere nicio ipoteză despre lege; − valorile se obțin doar în
momentele de măsură și numai pe durata încercării (nu se pot extrapola), m și D nu se pot estima la încercări trunchiate, iar precizia
depinde mult de volumul eșantionului. Parametrică: + indicatorii se pot calcula la orice moment, inclusiv după încheierea încercării
(extrapolare), au expresii analitice și se folosesc mai departe în calculele de fiabilitate; − calcule mai complicate, cere identificarea
legii (test de concordanță) și, dacă legea aleasă e greșită, toate rezultatele sunt greșite.</p>
<p><b>3) Valori pe intervale de lungime Δt (număr de defecte în fiecare interval):</b> se folosește metoda <b>neparametrică</b> (pe intervale,
ca în lucrarea 2). Se pot obține <b>4 indicatori</b>: funcția de repartiție F(t) și funcția de fiabilitate R(t) la capetele intervalelor,
densitatea de probabilitate f(t) și rata defectărilor z(t) ca valori medii pe fiecare interval (plus cuantilele t<sub>α</sub>, dacă se ating).</p>
<p><b>4) De ce e necesar un test de concordanță și în ce constă:</b> legea de distribuție presupusă este doar o ipoteză; testul verifică dacă
ea se potrivește cu datele experimentale, astfel încât parametrii și extrapolările să nu fie calculate pe o lege greșită. Testul
Kolmogorov–Smirnov: se estimează funcția de repartiție din date ({H('F')}(t<sub>i</sub>) = i/(n+1)), se calculează funcția de repartiție a legii
presupuse cu parametrii estimați, se ia ecartul maxim dintre ele și se compară cu valoarea limită e<sub>0</sub>, care depinde de numărul de
defectări și de riscul de ordinul I ales: e<sub>max</sub> ≤ e<sub>0</sub> ⇒ ipoteza se acceptă, altfel se respinge.</p>

<h2 class="pb">Grafice: cele 3 hârtii probabilistice</h2>
{nota('''<b>Cum le completezi:</b><br>
<b>• Exponențială</b> (<i>paper_exponential.pdf</i>): axa verticală e R(t) în %, logaritmică (100 sus); pe axa de jos (liniară) scrii 0, 100, 200,
… 1000 h pe liniile principale. Pui punctele (t<sub>i</sub>, R̂ %) din coloana 4: (115; 96), (232; 92), … (1000; 4). Dreapta R = e<sup>−λt</sup> pleacă
din (0; 100%) și trece prin (549 h; 36,8%) – linia „1/λ” de pe hârtie. Se vede că punctele fac o curbă ⇒ nu e exponențială.<br>
<b>• Weibull</b> (<i>paper_weibull.pdf</i>, pagina 4, un ciclu): pe axa de jos scrii 100 la stânga și 1000 la dreapta, apoi 200, 300, … 900 pe
liniile intermediare. Pui punctele (t<sub>i</sub>, F̂ %) din coloana 3: (115; 4), (232; 8), … (1000; 96). Tragi dreapta (trece pe la (613 h; 63,2%));
η se citește unde dreapta taie linia de 63,2% (linia η), iar β ducând paralela la dreaptă din punctul marcat pe linia η până la scara β de sus (≈ 3).<br>
<b>• Normală</b> (<i>paper_normal.pdf</i>): axa de jos liniară, 0 … 1000 h; aceleași puncte (t<sub>i</sub>, F̂ %). Dreapta trece prin (549 h; 50%) și
(754 h; 84%) (μ și μ + σ).<br>
<b>Fără imprimantă:</b> pe milimetric simplu: exponențial: x = t, y = −ln R̂ (col. 5, dreapta y = λt trece prin origine);
Weibull: x = ln t (col. 6), y = ln(−ln R̂) (col. 7), panta dreptei = β; normal: x = t, y = z (col. 8). Pe fiecare se notează titlul și axele.''')}
{img('L3_weibull.png', 'Model hârtia Weibull', '62%')}
{img('L3_exp.png', 'Model hârtia exponențială', '62%')}
{img('L3_normal.png', 'Model hârtia normală', '62%')}
"""
    return pagina("CAF – Lucrarea 3: Calculul indicatorilor de fiabilitate prin metode parametrice", corp)


# ------------------------------------------------------------------ L4
def l4():
    e2, e3, e5 = C.L4_EX2, C.L4_EX3, C.L4_EX5
    Fa, Fb = 1 - e5["Ra"], 1 - e5["Rb"]
    corp = f"""
{nota('''Se copiază tot ce e cu negru. Schemele (fig. 3, 4, 5a, 5b) le desenezi de mână după <i>desfasurarea lucrarii 4.pdf</i>,
iar la teorie desenezi cele 3 scheme simple (serie, paralel, k din N). Lucrarea 4 nu are grafice pe milimetric.''')}
<h2>1. Scopul lucrării</h2>
<p>Studiul modelelor structurale de calcul previzional al fiabilității componentelor electronice.</p>

<h2>2. Noțiuni teoretice</h2>
<p><b>Modelul de fiabilitate</b> este o reprezentare în limbaj matematic cu care se evaluează probabilitatea ca sistemul să-și realizeze funcția
programată. Modelarea are două părți: modelul de componentă (dependența de timp, observabilitatea, mentenanța preventivă, dependențele
dintre componente, defectele în cascadă sau de mod comun, coerența) și modelul de sistem (tipul de structură, gradul de redundanță,
dependențele de defectare, cauzele defectărilor, concepția de mentenanță).</p>
<p><b>Clasificare:</b> după dependența dintre componente (independente / dependente); după formalismul logic (ansambluri minimale / procese
stochastice – spațiul stărilor); după comportamentul componentelor (exponențial / neexponențial); după structură (sisteme coerente /
necoerente); după producerea defectărilor (defectări simultane / numai defecte simple înseriate); componente total aleatoare / pseudo-aleatoare.</p>
<p><b>Modelul structural de fiabilitate</b> este un graf al stărilor de succes: nodurile (dreptunghiuri) sunt stările de bună funcționare ale
componentelor, arcele sunt legăturile logice; sistemul funcționează dacă există cel puțin o cale între intrare și ieșire. Modelele sunt
<b>simple</b> (se descompun numai în serie și paralel: serie, paralel, k din N, serie-paralel, paralel-serie) sau <b>complexe / nedecompozabile</b>
(stea, triunghi, punte, poligon – cer tehnici speciale).</p>
<ul>
<li><b>Serie:</b> sistemul funcționează numai dacă funcționează toate componentele: S = 1 ∩ 2 ∩ … ∩ N ⇒ R<sub>s</sub>(t) = ∏ R<sub>i</sub>(t);
cu λ<sub>i</sub> constante: R<sub>s</sub> = e<sup>−Σλ<sub>i</sub>·t</sup>, λ<sub>s</sub> = Σλ<sub>i</sub>, m<sub>s</sub> = 1/λ<sub>s</sub>.</li>
<li><b>Paralel</b> (rezervă caldă): sistemul se defectează doar dacă se defectează toate componentele: S = 1 ∪ 2 ∪ … ∪ N ⇒
R<sub>s</sub>(t) = 1 − ∏ (1 − R<sub>i</sub>(t)). Rezerva rece (cu comutare) cere în plus modelarea sesizării defectului și a comutării.</li>
<li><b>k din N:</b> funcționează dacă cel puțin k din N componente funcționează (k = N → serie, k = 1 → paralel); cu componente identice
R<sub>s</sub> = Σ<sub>j=k</sub><sup>N</sup> C<sub>N</sub><sup>j</sup> R<sup>j</sup>(1 − R)<sup>N−j</sup>.</li>
<li><b>Serie-paralel</b> (submodule paralel legate în serie): P<sub>S</sub> = ∏<sub>i=1</sub><sup>t</sup> (1 − ∏<sub>j</sub> q<sub>ij</sub>);
<b>paralel-serie</b> (ramuri serie legate în paralel): P<sub>S</sub> = 1 − ∏<sub>i=1</sub><sup>d</sup> (1 − ∏<sub>j</sub> p<sub>ij</sub>).
Structurile mixte reductibile se calculează din aproape în aproape.</li>
<li><b>Nedecompozabil:</b> are arce directe și arce de interconexiune (parcurse în ambele sensuri). Se rezolvă cu formula probabilității
totale (Bayes) pe un element „cheie”: R<sub>s</sub> = R<sub>X</sub>·P(S | X funcționează) + (1 − R<sub>X</sub>)·P(S | X defect), cu transfigurări
triunghi–stea, sau cu legăturile minimale: S = L<sub>1</sub> ∪ L<sub>2</sub> ∪ … ∪ L<sub>m</sub>, R(S) = P(L<sub>1</sub> ∪ … ∪ L<sub>m</sub>).</li>
<li><b>Legătura (calea)</b> = mulțime de elemente a căror bună funcționare asigură buna funcționare a sistemului, oricare ar fi starea celorlalte;
<b>minimală</b> = nu conține o submulțime cu aceeași proprietate. <b>Tăietura</b> = mulțime de elemente a căror defectare duce la defectarea
sistemului; <b>minimală</b> = nu conține o submulțime cu aceeași proprietate.</li>
</ul>
{nota('La teorie desenează cele 3 scheme simple: serie (I – 1 – 2 – … – N – E), paralel (N ramuri între I și E) și k din N.')}

<h2>3. Desfășurarea lucrării</h2>
<h3>1. Sistem serie cu 1000 de componente, λ<sub>i</sub> = 10<sup>−5</sup> h<sup>−1</sup></h3>
<p class="eq">λ<sub>s</sub> = Σλ<sub>i</sub> = 1000·10<sup>−5</sup> = 10<sup>−2</sup> h<sup>−1</sup>; &nbsp;
R<sub>s</sub>(50) = e<sup>−λ<sub>s</sub>·t</sup> = e<sup>−10<sup>−2</sup>·50</sup> = e<sup>−0,5</sup> = <span class="rez">{nr(C.L4_EX1_R, 4)}</span></p>
<p class="eq">m<sub>s</sub> = ∫<sub>0</sub><sup>∞</sup> R<sub>s</sub>(t)dt = {fr('1', 'λ<sub>s</sub>')} = <span class="rez">100 h</span>
(o singură componentă ar avea m = 10<sup>5</sup> h: seria de 1000 de componente reduce media de 1000 de ori)</p>

<h3>2. Două componente, λ<sub>1</sub> = 3·10<sup>−5</sup> h<sup>−1</sup>, λ<sub>2</sub> = 5·10<sup>−5</sup> h<sup>−1</sup></h3>
<p class="eq">R<sub>1</sub>(1000) = e<sup>−0,03</sup> = {nr(e2['R1'], 4)}; &nbsp; R<sub>2</sub>(1000) = e<sup>−0,05</sup> = {nr(e2['R2'], 4)}</p>
<p class="eq">Paralel: R<sub>p</sub>(1000) = 1 − (1 − R<sub>1</sub>)(1 − R<sub>2</sub>) = 1 − {nr(1 - e2['R1'], 4)}·{nr(1 - e2['R2'], 4)} =
<span class="rez">{nr(e2['Rp'], 4)}</span></p>
<p class="eq">R<sub>p</sub>(t) = e<sup>−λ<sub>1</sub>t</sup> + e<sup>−λ<sub>2</sub>t</sup> − e<sup>−(λ<sub>1</sub>+λ<sub>2</sub>)t</sup> ⇒
m<sub>p</sub> = {fr('1', 'λ<sub>1</sub>')} + {fr('1', 'λ<sub>2</sub>')} − {fr('1', 'λ<sub>1</sub> + λ<sub>2</sub>')} = 33333 + 20000 − 12500 =
<span class="rez">40833 h</span></p>
<p class="eq">Serie: R<sub>s</sub>(t) = e<sup>−(λ<sub>1</sub>+λ<sub>2</sub>)t</sup>, m<sub>s</sub> = {fr('1', 'λ<sub>1</sub> + λ<sub>2</sub>')} = {fr('1', '8·10<sup>−5</sup>')} =
<span class="rez">12500 h</span> (R<sub>s</sub>(1000) = e<sup>−0,08</sup> = {nr(e2['Rs'], 4)})</p>
<p>{fr('m<sub>p</sub>', 'm<sub>s</sub>')} = {fr('40833', '12500')} ≈ 3,27 ⇒ structura paralel (redundantă) are media timpului de funcționare de peste 3 ori mai mare
decât aceleași componente legate în serie.</p>

<h3>3. Sistem mixt, R<sub>A</sub> = … = R<sub>H</sub> = R = 0,98</h3>
<p>Din figură: A în serie cu [(B–C) ∥ (D–E)], totul în paralel cu ramura F–G–H.</p>
<p class="eq">R<sub>BC</sub> = R<sub>B</sub>R<sub>C</sub> = 0,98<sup>2</sup> = 0,9604 = R<sub>DE</sub></p>
<p class="eq">R<sub>BC∥DE</sub> = 1 − (1 − 0,9604)<sup>2</sup> = 1 − 0,0396<sup>2</sup> = {nr(e3['Rpar'], 6)}</p>
<p class="eq">R<sub>sus</sub> = R<sub>A</sub>·R<sub>BC∥DE</sub> = 0,98·{nr(e3['Rpar'], 6)} = {nr(e3['Rsus'], 6)}; &nbsp;
R<sub>jos</sub> = R<sub>F</sub>R<sub>G</sub>R<sub>H</sub> = 0,98<sup>3</sup> = {nr(e3['Rjos'], 6)}</p>
<p class="eq">R<sub>sis</sub> = 1 − (1 − R<sub>sus</sub>)(1 − R<sub>jos</sub>) = 1 − {nr(1 - e3['Rsus'], 6)}·{nr(1 - e3['Rjos'], 6)} =
<span class="rez">{nr(e3['R'], 4)}</span></p>
<p class="eq">Expresia: R<sub>sis</sub> = 1 − {{1 − R<sub>A</sub>[1 − (1 − R<sub>B</sub>R<sub>C</sub>)(1 − R<sub>D</sub>R<sub>E</sub>)]}}·(1 − R<sub>F</sub>R<sub>G</sub>R<sub>H</sub>)</p>

<h3>4. Modelul nedecompozabil (puntea): A, B sus; C, D jos; E între nodurile din mijloc</h3>
<p><b>a)</b> Formula probabilității totale cu E element cheie: R<sub>s</sub> = R<sub>E</sub>·P(S/E) + (1 − R<sub>E</sub>)·P(S/{neg('E')})</p>
<ul>
<li>E funcționează ⇒ nodurile din mijloc se unesc: (A ∥ C) în serie cu (B ∥ D):
P(S/E) = (R<sub>A</sub> + R<sub>C</sub> − R<sub>A</sub>R<sub>C</sub>)(R<sub>B</sub> + R<sub>D</sub> − R<sub>B</sub>R<sub>D</sub>)</li>
<li>E defect ⇒ rămân două ramuri serie în paralel: (A–B) ∥ (C–D):
P(S/{neg('E')}) = R<sub>A</sub>R<sub>B</sub> + R<sub>C</sub>R<sub>D</sub> − R<sub>A</sub>R<sub>B</sub>R<sub>C</sub>R<sub>D</sub></li>
</ul>
<p class="eq"><span class="rez">R<sub>s</sub> = R<sub>E</sub>(R<sub>A</sub> + R<sub>C</sub> − R<sub>A</sub>R<sub>C</sub>)(R<sub>B</sub> + R<sub>D</sub> − R<sub>B</sub>R<sub>D</sub>) +
(1 − R<sub>E</sub>)(R<sub>A</sub>R<sub>B</sub> + R<sub>C</sub>R<sub>D</sub> − R<sub>A</sub>R<sub>B</sub>R<sub>C</sub>R<sub>D</sub>)</span></p>
<p><b>b)</b> Legături minimale: <b>AB, CD, AED, CEB</b>. &nbsp; Tăieturi minimale: <b>{neg('A')}{neg('C')}, {neg('B')}{neg('D')}, {neg('A')}{neg('E')}{neg('D')}, {neg('C')}{neg('E')}{neg('B')}</b>.</p>

<h3>5. Rețele cu 5 noduri, nod de intrare 1, nod de ieșire 5, R<sub>i</sub> = p = 0,7 (q = 0,3)</h3>
<p><b>(a) Rețea inel</b> (A: 1–2, B: 2–3, C: 3–4, D: 4–5, E: 5–1).</p>
<p>a) Legături minimale: <b>E</b> (1–5 direct) și <b>ABCD</b> (1–2–3–4–5).</p>
<p>b) R<sub>a</sub> = 1 − (1 − R<sub>E</sub>)(1 − R<sub>A</sub>R<sub>B</sub>R<sub>C</sub>R<sub>D</sub>) = 1 − 0,3·(1 − 0,7<sup>4</sup>) = 1 − 0,3·0,7599 =
<span class="rez">{nr(e5['Ra'], 4)}</span></p>
<p><b>(b) Rețea mesh</b> (în plus diagonalele F: 1–3, G: 2–4, H: 2–5, I: 1–4, J: 3–5; toate cele 10 elemente cu R = 0,7).</p>
<p>a) Legături minimale (16): <b>E</b>; <b>AH, FJ, ID</b>; <b>ABJ, AGD, FBH, FCD, IGH, ICJ</b>;
<b>ABCD, AGCJ, FBGD, FCGH, IGBJ, ICBH</b>.</p>
<p>b) Probabilitatea totală pe E: R<sub>b</sub> = R<sub>E</sub> + (1 − R<sub>E</sub>)·R', unde R' = probabilitatea ca 1 și 5 să fie legate prin nodurile 2, 3, 4.
Nodul 1 se leagă de 2, 3, 4 prin A, F, I; nodul 5 prin H, J, D; între 2, 3, 4 este triunghiul B, C, G. Aplic din nou probabilitatea totală, după starea triunghiului:</p>
<ul>
<li>cel puțin 2 laturi din 3 bune (p<sup>3</sup> + 3p<sup>2</sup>q = {nr(e5['P3'], 3)}): 2, 3, 4 formează un singur nod ⇒ (1 − q<sup>3</sup>)<sup>2</sup> = 0,973<sup>2</sup> = {nr(e5['c3'], 4)};</li>
<li>o singură latură bună (3pq<sup>2</sup> = {nr(e5['P1'], 3)}): o pereche de noduri unite + un nod singur ⇒
1 − [1 − (1 − q<sup>2</sup>)<sup>2</sup>](1 − p<sup>2</sup>) = 1 − 0,1719·0,51 = {nr(e5['c1'], 4)};</li>
<li>nicio latură bună (q<sup>3</sup> = {nr(e5['P0'], 3)}): trei drumuri 1–x–5 ⇒ 1 − (1 − p<sup>2</sup>)<sup>3</sup> = 1 − 0,51<sup>3</sup> = {nr(e5['c0'], 4)}.</li>
</ul>
<p class="eq">R' = {nr(e5['P3'], 3)}·{nr(e5['c3'], 4)} + {nr(e5['P1'], 3)}·{nr(e5['c1'], 4)} + {nr(e5['P0'], 3)}·{nr(e5['c0'], 4)} = {nr(e5['Rp'], 4)}</p>
<p class="eq">R<sub>b</sub> = 0,7 + 0,3·{nr(e5['Rp'], 4)} = <span class="rez">{nr(e5['Rb'], 4)}</span></p>
<p><b>Comparația funcțiilor de repartiție:</b> F<sub>a</sub> = 1 − R<sub>a</sub> = {nr(Fa, 4)}; F<sub>b</sub> = 1 − R<sub>b</sub> = {nr(Fb, 4)}.
F<sub>a</sub>/F<sub>b</sub> ≈ {nr(Fa / Fb, 1)} ⇒ rețeaua mesh (total interconectată) are probabilitatea de defectare de peste 12 ori mai mică decât rețeaua inel,
pentru că între intrare și ieșire are 16 legături minimale în loc de 2 (cu prețul a 10 elemente în loc de 5).</p>
{nota('Am considerat și diagonalele F…J cu R = 0,7 (enunțul dă 0,7 pentru A…E, iar la mesh nu dă altă valoare). Rezultatul 0,9814 l-am verificat și prin enumerarea tuturor celor 2<sup>10</sup> stări.')}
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
{nota('''Se copiază tot ce e cu negru; graficele de la punctul 3 (unul pentru rezistor, unul pentru condensator) pe <b>hârtie milimetrică</b>.
Valorile λ<sub>p</sub> sunt cele luate de pe sqconline.com pe 3 decembrie (specificațiile din enunț). Bonusul (6, 7) e la sfârșit, marcat; scrie-l doar dacă ai timp.''')}
<h2>1. Scopul lucrării</h2>
<p>Studiul influenței solicitărilor și a mediului ambiant asupra ratei defectărilor componentelor electronice.</p>

<h2>2. Noțiuni teoretice</h2>
<p>Rata defectărilor depinde de solicitările <b>electrice</b>, <b>mecanice</b> și <b>termice</b> și se modelează cu legea lui <b>Arrhenius</b>:</p>
<p class="eq">λ = λ<sub>r</sub> + (Σ A<sub>i</sub>)·exp(−B/T), &nbsp; cu Σ A<sub>i</sub> = λ<sub>0</sub> + λ<sub>1</sub>K + λ<sub>2</sub>K<sup>n</sup> ⇒
λ = λ<sub>r</sub> + (λ<sub>0</sub> + λ<sub>1</sub>K + λ<sub>2</sub>K<sup>n</sup>)·exp(−B/T), &nbsp; B = Q<sub>a</sub>/k</p>
<p>λ<sub>r</sub> = rata nesensibilă la temperatură și solicitări; λ<sub>0</sub> = sensibilă la temperatură, dar nu și la alte solicitări; λ<sub>1</sub>, λ<sub>2</sub> =
contribuția solicitărilor electrice; K = solicitarea electrică de lucru / solicitarea maximă prescrisă (factor de încărcare); n ≥ 1;
Q<sub>a</sub> = energia de activare a mecanismului de defectare; k = 1,38·10<sup>−23</sup> J/K (constanta Boltzmann).</p>
<p><b>Rezistoare:</b> se folosește o aproximare log-liniară a legii Arrhenius: rata se <b>dublează</b> la fiecare creștere a temperaturii ambiante cu
Δθ<sub>R</sub> (pentru peliculă de carbon Δθ<sub>R</sub> = 27,5 °C, λ<sub>r</sub> = 0,2·10<sup>−9</sup> h<sup>−1</sup>, λ<sub>2</sub> = 4,8·10<sup>−9</sup> h<sup>−1</sup>, n = 2):</p>
<p class="eq">λ<sub>R</sub> = (0,2 + 4,8·K<sup>2</sup>·2<sup>(θ−30)/27,5</sup>)·10<sup>−9</sup> h<sup>−1</sup>, &nbsp; K = P<sub>d</sub>/P<sub>max</sub></p>
<p>Familia de curbe λ<sub>R</sub>(θ) pentru diferite P<sub>d</sub>/P<sub>max</sub> este limitată de condițiile maxime de funcționare: la P<sub>d</sub> = P<sub>max</sub>
temperatura de lucru trebuie redusă la 70 °C, iar la solicitare nulă se poate merge până la 165 °C.</p>
<p><b>MIL-HDBK-217</b> (predicția fiabilității componentelor electronice) dă modele obținute din colectarea pe scară largă a datelor de defectare:</p>
<ul>
<li>rezistoare: λ<sub>p</sub> = λ<sub>b</sub>·π<sub>T</sub>·π<sub>P</sub>·π<sub>S</sub>·π<sub>Q</sub>·π<sub>E</sub> [defectări/10<sup>6</sup> h];</li>
<li>condensatoare: λ<sub>p</sub> = λ<sub>b</sub>·π<sub>T</sub>·π<sub>C</sub>·π<sub>V</sub>·π<sub>SR</sub>·π<sub>Q</sub>·π<sub>E</sub> [defectări/10<sup>6</sup> h];</li>
<li>tranzistoare bipolare (f &lt; 200 MHz): λ<sub>p</sub> = λ<sub>b</sub>·π<sub>T</sub>·π<sub>A</sub>·π<sub>R</sub>·π<sub>S</sub>·π<sub>Q</sub>·π<sub>E</sub> [defectări/10<sup>6</sup> h];</li>
</ul>
<p>λ<sub>b</sub> = rata de bază; π<sub>T</sub> = factorul de temperatură, π<sub>T</sub> = exp[−{fr('E<sub>a</sub>', '8,617·10<sup>−5</sup>')}({fr('1', 'T + 273')} − {fr('1', '298')})];
π<sub>P</sub> = factorul de putere; π<sub>S</sub> = factorul de stres (solicitare electrică); π<sub>V</sub> = factorul de solicitare în tensiune; π<sub>C</sub> = factorul de capacitate;
π<sub>SR</sub> = rezistența serie (= 1); π<sub>A</sub> = aplicația tranzistorului; π<sub>R</sub> = puterea nominală; π<sub>Q</sub> = factorul de calitate (gradul de control al
fabricației); π<sub>E</sub> = factorul de mediu (vibrații, umiditate etc., altele decât temperatura). Și la condensatoare rata se dublează la fiecare creștere
cu Δθ<sub>C</sub> a temperaturii.</p>
<p>Coeficientul de corecție K<sub>m</sub> după condițiile de utilizare: laborator 1; instalații la sol 16; nave (compartimente protejate) 28; cale ferată 50;
aparatură alpină 90; avioane 120; rachete 500.</p>
<p class="eq">R(t) = e<sup>−λ<sub>p</sub>·t</sup>; &nbsp;&nbsp; MTBF = {fr('1', 'λ<sub>p</sub>')}</p>

<h2>3. Desfășurarea lucrării</h2>
<p>Sistemul: 4 rezistoare cu peliculă de carbon (R<sub>1</sub>…R<sub>4</sub>), 3 condensatoare ceramice (C<sub>1</sub>…C<sub>3</sub>), un tranzistor cu siliciu (T);
3 medii: laborator 20 °C, aerian 40 °C, naval 60 °C; K = 0,5; legături unidirecționale.</p>
<h3>1. Modelul structural și graful</h3>
<p>Sistemul se defectează la defectarea oricărei componente ⇒ <b>model serie</b>: R<sub>s</sub>(t) = ∏ R<sub>i</sub>(t) = e<sup>−λ<sub>s</sub>t</sup>, cu
λ<sub>s</sub> = Σλ<sub>i</sub> = 4λ<sub>R</sub> + 3λ<sub>C</sub> + λ<sub>T</sub>.</p>
<p class="eq">Graful: &nbsp; I → [R<sub>1</sub>] → [R<sub>2</sub>] → [R<sub>3</sub>] → [R<sub>4</sub>] → [C<sub>1</sub>] → [C<sub>2</sub>] → [C<sub>3</sub>] → [T] → E</p>
<h3>2. Rata de defectare previzională λ<sub>p</sub> (sqconline.com, MIL-HDBK-217)</h3>
<p>Rezistor: fixed, film, calitate R, P<sub>d</sub> = 0,5 W, P<sub>nominal</sub> = 1 W. Condensator: fixed, ceramic, 1 µF, calitate R, tensiune nominală 1 V,
aplicată 5 V, rezistență serie 100 Ω. Medii: GB (Ground, Benign) / AIF (Airborne, Inhabited, Fighter) / NS (Naval, Sheltered).</p>
<table>
<tr><th rowspan="2">Mediul de funcționare</th><th rowspan="2">Temperatura (°C)</th><th colspan="2">λ<sub>p</sub> [defectări/10<sup>6</sup> h]</th></tr>
<tr><th>Rezistor</th><th>Condensator</th></tr>
<tr><td>Laborator</td><td>20</td><td>{nr(lam['R']['Laborator'], 6)}</td><td>{nr(lam['C']['Laborator'], 6)}</td></tr>
<tr><td>Aerian</td><td>40</td><td>{nr(lam['R']['Aerian'], 6)}</td><td>{nr(lam['C']['Aerian'], 6)}</td></tr>
<tr><td>Naval</td><td>60</td><td>{nr(lam['R']['Naval'], 6)}</td><td>{nr(lam['C']['Naval'], 6)}</td></tr>
</table>
<p>Mediul are efectul cel mai mare: la condensator λ<sub>p</sub> crește de ≈ 36 de ori din laborator în mediul aerian.</p>
<h3>3. Funcția de fiabilitate R(t) = e<sup>−λ<sub>p</sub>t</sup>, 0…1000 h (λ<sub>p</sub> în 10<sup>−6</sup> h<sup>−1</sup>)</h3>
<p>Exemplu: condensator, aerian, t = 1000 h: R = e<sup>−1,654289·10<sup>−6</sup>·1000</sup> = e<sup>−0,001654</sup> = 0,998347.</p>
<table class="mic">
<tr><th rowspan="2">t (h)</th><th colspan="3">Rezistor</th><th colspan="3">Condensator</th></tr>
<tr><th>Laborator</th><th>Aerian</th><th>Naval</th><th>Laborator</th><th>Aerian</th><th>Naval</th></tr>
{rows}
</table>
<p>Graficele (unul pentru rezistor, unul pentru condensator) sunt pe foile milimetrice anexate. Fiabilitatea scade cel mai repede în mediul aerian
la rezistor și în mediul naval / aerian la condensator; în laborator rămâne practic 1.</p>
<h3>4. Influența modificării unor parametri (λ<sub>p</sub> în 10<sup>−6</sup> h<sup>−1</sup>)</h3>
<table>
<tr><th>Modificare</th><th>Rezistor</th><th>Condensator</th></tr>
<tr><td>Aerian 40 °C → 30 °C</td><td>0,009279 → 0,008413</td><td>1,654289 → 1,077985</td></tr>
<tr><td>Naval 60 °C → 30 °C</td><td>0,005785 → 0,004390</td><td>1,683068 → 0,503060</td></tr>
<tr><td>Aerian, calitate R → S (established reliability)</td><td>0,009279 → 0,002784</td><td>1,654289 → 0,496287</td></tr>
</table>
<p>Scăderea temperaturii micșorează λ (prin π<sub>T</sub>, legea Arrhenius), mai ales la condensator (naval: de 3,3 ori); creșterea nivelului de calitate
(π<sub>Q</sub> mai mic) reduce λ de ≈ 3,3 ori la ambele componente.</p>
<h3>5. Micșorarea solicitărilor electrice (λ<sub>p</sub> în 10<sup>−6</sup> h<sup>−1</sup>)</h3>
<table>
<tr><th rowspan="2">Mediul</th><th colspan="2">Rezistor (P<sub>d</sub>)</th><th colspan="2">Condensator (tensiunea aplicată)</th></tr>
<tr><th>0,5 W</th><th>0,25 W</th><th>5 V</th><th>0,5 V</th></tr>
<tr><td>Laborator</td><td>0,000329</td><td>0,000191</td><td>0,045481</td><td>0,000124</td></tr>
<tr><td>Aerian</td><td>0,009279</td><td>0,005378</td><td>1,654289</td><td>0,004505</td></tr>
<tr><td>Naval</td><td>0,005785</td><td>0,003353</td><td>1,683068</td><td>0,004583</td></tr>
</table>
<p>Înjumătățirea puterii disipate scade λ la rezistor cu ≈ 42%. La condensator, 5 V aplicați pe un condensator de 1 V înseamnă o
suprasolicitare de 5 ori (π<sub>V</sub> ≈ 580); coborând tensiunea la 0,5 V (sub cea nominală) λ scade de ≈ 370 de ori. Concluzie: fiabilitatea
crește mult dacă componentele lucrează sub valorile nominale (derating).</p>

<h3>Bonus (opțional) – RDF 2000 (UTE C 80-810)</h3>
<p>Modelul general pentru componente active: λ = (λ<sub>die</sub> + λ<sub>package</sub> + λ<sub>overstress</sub>)·10<sup>−9</sup> h<sup>−1</sup> (FIT), unde λ<sub>die</sub>
depinde de temperatura joncțiunii (π<sub>t</sub>), λ<sub>package</sub> de ciclurile termice (numărul de cicluri n și amplitudinea ΔT) și λ<sub>overstress</sub>
(λ<sub>EOS</sub>) de expunerea la supratensiuni. Profil favorabil: 30 °C, funcționare permanentă, 365 cicluri/an cu ΔT = 8 °C; nefavorabil: 70 °C,
putere mai mare, pornit/oprit de 2 ori pe zi (730 cicluri/an), interfață pe cale ferată (λ<sub>EOS</sub> = 100 FIT pentru CI).</p>
<table>
<tr><th>Componentă</th><th>favorabil (FIT)</th><th>nefavorabil (FIT)</th></tr>
<tr><td>Diodă 1N4148 (DO-35)</td><td>2,56</td><td>19,29</td></tr>
<tr><td>CI LM741 (bipolar liniar, PDIL 8)</td><td>11,81</td><td>212,96</td></tr>
</table>
<p>Componentă complexă – circuit hibrid (amplificator: substrat de alumină pe FR4, CI-ul și 2 diode de mai sus, 6 rezistoare în strat gros):
λ = A + B = 48,03 + 0,31 = 48,34 FIT (A = componentele adăugate + capsula, B = substratul și conexiunile).</p>

<h2 class="pb">Grafice (pe hârtie milimetrică)</h2>
{nota('''Valorile lui R sunt foarte apropiate de 1, așa că axa verticală <b>nu pornește de la 0</b>.<br>
<b>Rezistor:</b> axa t 0…1000 h, <b>1 cm = 100 h</b> (10 cm); axa R de la 0,999990 la 1,000000, <b>1 cm = 0,000001</b> (10 cm). Cele 3 drepte
(laborator, aerian, naval) pleacă toate din (0; 1).<br>
<b>Condensator:</b> axa t la fel; axa R de la 0,9982 la 1,0000, <b>1 cm = 0,0002</b> (9 cm). Fiecare mediu: 11 puncte din tabel, unite (ies
practic drepte, pentru că e<sup>−λt</sup> ≈ 1 − λt). Laboratorul e aproape orizontal, aerianul și navalul aproape suprapuse.''')}
{img('L5_R_rezistor.png', 'Model grafic rezistor (la scară)', '62%')}
{img('L5_R_condensator.png', 'Model grafic condensator (la scară)', '62%')}
"""
    return pagina("CAF – Lucrarea 5: Influența solicitărilor și a mediului ambiant asupra ratei defectărilor", corp)


def construieste(nume_html, html, pdf):
    cale_html = os.path.join(AICI, nume_html)
    with open(cale_html, "w", encoding="utf-8") as f:
        f.write(html)
    subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    "--allow-file-access-from-files", f"--print-to-pdf={pdf}", "file://" + cale_html],
                   check=True, capture_output=True)
    print("scris", pdf)


if __name__ == "__main__":
    for k, fn in ((1, l1), (2, l2), (3, l3), (4, l4), (5, l5)):
        pdf = os.path.join(REPO, "caf", f"Lucrarea {k}", f"CAF L{k} referat de copiat.pdf")
        construieste(f"referat_L{k}.html", fn(), pdf)
