import base64, sys, pymupdf
S = sys.argv[1]; f = "caf/CAF ghid colocviu.html"; t = open(f, encoding="utf-8").read()
p = pymupdf.open("caf/Lucrarea 4/desfasurarea lucrarii 4.pdf")[0]
def fig(x0, y0, x1, y1, alt, lat="100%"):  # px la 80 dpi
    pm = p.get_pixmap(dpi=170, clip=pymupdf.Rect(*(v*.9 for v in (x0, y0, x1, y1))), colorspace=pymupdf.csGRAY)
    return f'<p class="fig"><img alt="{alt}" style="max-width:{lat}" src="data:image/png;base64,{base64.b64encode(pm.tobytes("png")).decode()}"></p>'
def cutie(x, y, e, w=44): return f'<rect x="{x-w/2}" y="{y-13}" width="{w}" height="26" rx="4"/><text x="{x}" y="{y+5}">{e}</text>'
def fir(*pts): return '<path d="M' + ' L'.join(f"{a} {b}" for a, b in pts) + '"/>'
def svg(w, h, corp, alt): return f'<svg class="sch" viewBox="0 0 {w} {h}" role="img" aria-label="{alt}">{corp}</svg>'
def paralel(x0, x1, y0, y1, sus, jos, ym):
    return fir((x0-14, ym), (x0, ym)) + fir((x0, y0), (x0, y1)) + fir((x1, y0), (x1, y1)) + fir((x1, ym), (x1+14, ym)) + fir((x0, y0), (x1, y0)) + fir((x0, y1), (x1, y1)) + sus + jos
ex1 = svg(330, 46, fir((6, 23), (324, 23)) + cutie(50, 23, "1") + cutie(115, 23, "2") + cutie(180, 23, "3") + '<rect class="gol" x="212" y="12" width="36" height="22"/><text x="230" y="27">…</text>' + cutie(282, 23, "1000", 52), "1000 de piese in serie")
ex2p = svg(190, 100, paralel(34, 156, 26, 74, cutie(95, 26, "1"), cutie(95, 74, "2"), 50), "doua piese in paralel")
ex2s = svg(190, 100, fir((14, 50), (176, 50)) + cutie(62, 50, "1") + cutie(128, 50, "2"), "doua piese in serie")
ebun = svg(260, 100, paralel(26, 112, 26, 74, cutie(69, 26, "A"), cutie(69, 74, "C"), 50) + fir((120, 50), (136, 50)) + paralel(146, 232, 26, 74, cutie(189, 26, "B"), cutie(189, 74, "D"), 50), "E merge: A paralel cu C, in serie cu B paralel cu D")
edef = svg(260, 100, paralel(30, 230, 26, 74, cutie(90, 26, "A") + cutie(170, 26, "B"), cutie(90, 74, "C") + cutie(170, 74, "D"), 50), "E defect: A cu B in serie, in paralel cu C cu D")
def doua(a, ta, b, tb): return f'<div class="doua"><figure>{a}<figcaption>{ta}</figcaption></figure><figure>{b}<figcaption>{tb}</figcaption></figure></div>'
a = t.index('<div class="cap"><h2>L4. Modele structurale'); b = t.index('<label class="gata">', a)
nou = f"""<div class="cap"><h2>L4. Modele structurale</h2><span class="min">8 min · p. 22–24</span></div>
<div class="poveste"><small>Povestea</small>Desenez sistemul ca pe un circuit. Dacă există un drum întreg de la intrare la ieșire, sistemul merge. Din desen calculez R.</div>
<p>Sunt 5 exerciții <b>separate</b>, fiecare cu piesele lui. În PDF ai doar calculele, aici ai și desenele din fișă.</p>

<h3>Ex. 1: 1000 de piese în serie <a class="p" data-p="23">p. 23</a></h3>
{ex1}
<p>Dacă pică una, pică tot. O piesă singură ține în medie 100 000 h, toate împreună doar <b>100 h</b>.</p>

<h3>Ex. 2: alte două piese, paralel sau serie <a class="p" data-p="23">p. 23</a></h3>
<p>N-au legătură cu cele 1000. Piesa 1 ține în medie 33 333 h, piesa 2 ține 20 000 h. Aceleași două piese, legate în două feluri:</p>
{doua(ex2p, "<b>Paralel: 40 833 h.</b> Merge cât e bună măcar una.", ex2s, "<b>Serie: 12 500 h.</b> Se oprește la prima stricată.")}

<h3>Ex. 3: amestecat <a class="p" data-p="23">p. 23</a></h3>
{fig(222, 251.5, 478, 328, "Schema de la exercitiul 3", "400px")}
<p>Fiecare piesă merge cu 98%. Sus: A, apoi B–C sau D–E. Jos: F–G–H. Ajunge să meargă una din ramuri, de asta iese <b>0,9987</b>, mai bine decât o piesă singură.</p>

<h3>Ex. 4: puntea <a class="p" data-p="23">p. 23</a></h3>
{fig(205, 388, 492, 526, "Puntea de la exercitiul 4", "400px")}
<p>Din cauza lui E nu e nici serie, nici paralel. Așa că iau două cazuri, ușor de calculat:</p>
{doua(ebun, "<b>E merge</b> (e ca un fir): A sau C, apoi B sau D.", edef, "<b>E e defect</b> (lipsește): A cu B, sau C cu D.")}
<p>R = R<sub>E</sub> · (primul caz) + (1 − R<sub>E</sub>) · (al doilea). Asta e formula probabilității totale.</p>

<h3>Ex. 5: inel sau mesh <a class="p" data-p="24">p. 24</a></h3>
{fig(130, 628, 560, 815.5, "Reteaua inel si reteaua mesh")}
<p>Piesele sunt legăturile dintre 5 noduri, fiecare merge cu 70%. Vrei să ajungi <b>de la 1 la 5</b>. La inel ai 2 drumuri: direct prin E sau ocolit prin A-B-C-D. La mesh ai 16, deci pică de vreo <b>12 ori mai rar</b> (0,0186 față de 0,228).</p>

<details><summary>Ce e o legătură minimală? Dar o tăietură?</summary><p>Uită-te la punte. <b>Legătură</b> = un drum întreg de la In la Out, fără piese în plus: AB, CD, AED, CEB. <b>Tăietură</b> = piesele pe care, dacă le strici, nu mai rămâne niciun drum: AC, BD, AED, CEB.</p></details>
<details><summary>Dacă spune că la alții a ieșit 0,9994 la mesh?</summary><p>Ei au tratat cele 16 drumuri ca independente, dar drumurile au piese comune. Am separat pe cazuri și iese 0,9814.</p></details>
<details><summary>Ce e k din n?</summary><p>Sistemul merge dacă merg cel puțin k din n piese. k = n e serie, k = 1 e paralel.</p></details>
"""
t = t[:a] + nou + t[b:]
def rep(x, y):
    global t
    assert t.count(x) == 1, (t.count(x), x[:60]); t = t.replace(x, y)
rep("<summary>Dacă insistă: cum ai calculat z în tabel?</summary><p>f / R de pe același rând,", '<summary>Dacă insistă: cum ai calculat z în tabelul mare, de la p. 14?</summary><p>f / R de pe același rând,')
rep("sub, sup { line-height:0; }", """sub, sup { line-height:0; }
h3 { font-size:16px; margin:22px 0 6px; }
.fig { margin:8px 0; } .fig img { display:block; width:100%; background:#fff; border-radius:6px; padding:8px; }
.sch { display:block; width:100%; max-width:330px; } .sch path { fill:none; stroke:var(--stins); stroke-width:1.5; }
.sch rect { fill:var(--foaie); stroke:var(--pix); stroke-width:1.5; } .sch rect.gol { stroke:none; }
.sch text { fill:var(--text); text-anchor:middle; font-size:14px; font-weight:600; }
.doua { display:grid; grid-template-columns:1fr 1fr; gap:14px; margin:10px 0; } .doua figure { margin:0; padding:8px 10px; border:1px solid var(--linie); border-radius:8px; }
.doua figcaption { font-size:14.5px; line-height:1.4; } .doua .sch { max-width:260px; margin:0 auto 4px; }""")
open(f, "w", encoding="utf-8", newline="\n").write(t); print(len(t)//1024, "KB")
