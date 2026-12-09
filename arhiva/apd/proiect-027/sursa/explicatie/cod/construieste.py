"""Face pagina „Program.cs pe bucăți” (index.html) din codul real al temei 027.

Utilizare: python3 construieste.py <Program.cs> <index.html>
"""
import html
import re
import sys

cod = open(sys.argv[1], encoding="utf-8").read().split("\n")
if cod and cod[-1] == "":
    cod.pop()

CUVINTE = ("using namespace struct class public static void int double bool return if else for foreach while in new "
           "var string true false").split()
TOKEN = re.compile(r'("(?:[^"\\]|\\.)*")|\b(' + "|".join(CUVINTE) + r')\b|\b(\d+)\b')


def coloreaza(linie):
    parte, comentariu = linie, ""
    if "//" in linie:
        i = linie.index("//")
        parte, comentariu = linie[:i], linie[i:]
    out, poz = [], 0
    for m in TOKEN.finditer(parte):
        out.append(html.escape(parte[poz:m.start()]))
        if m.group(1):
            out.append(f'<span class="s">{html.escape(m.group(1))}</span>')
        elif m.group(2):
            out.append(f'<span class="k">{m.group(2)}</span>')
        else:
            out.append(f'<span class="n">{m.group(3)}</span>')
        poz = m.end()
    out.append(html.escape(parte[poz:]))
    if comentariu:
        out.append(f'<span class="c">{html.escape(comentariu)}</span>')
    return "".join(out)


# (titlu, de la, până la, rânduri importante, ce face, exemplu, întrebări)
BUCATI = [
    ("Uneltele și bonul", 1, 14, [9],
     "<p>Primele rânduri aduc uneltele: <code>System.Collections.Concurrent</code> pentru BlockingCollection, <code>System.Threading</code> pentru Thread și <code>System.Diagnostics</code> pentru Stopwatch, cronometrul.</p>"
     "<p><code>struct Pereche</code> e <b>bonul</b>: trei numere, <code>st</code>, <code>mij</code>, <code>dr</code>. Bucata din stânga e de la st la mij, cea din dreapta de la mij la dr.</p>",
     "Pereche(0, 512, 1024) înseamnă: lipește numerele de pe pozițiile 0–511 cu cele de pe 512–1023.",
     [("De ce struct și nu class?", "E mică, doar 3 numere. Se copiază direct în coadă, fără să facă obiecte separate în memorie."),
      ("Ce înseamnă [st, mij)?", "De la st inclusiv până la mij exclusiv. Așa două bucăți vecine nu se suprapun: una se oprește exact unde începe cealaltă.")]),
    ("Setările și datele comune", 15, 22, [17, 18, 19, 21, 22],
     "<p>B = 512 e mărimea blocului, K = 4 sunt consumatorii, iar P = 5 sunt threadurile numărate la eficiență și cost (1 producător + 4 consumatori).</p>"
     "<p><code>sursa</code>, <code>dest</code> și <code>coada</code> sunt <b>static</b>: sunt comune și le văd toate threadurile.</p>",
     None,
     [("De ce sunt static?", "<code>new Thread(Producator)</code> pornește o metodă fără parametri, deci datele trebuie să fie într-un loc pe care îl văd toți: câmpurile statice ale clasei."),
      ("Nu e periculos că toți văd același vector?", "Nu. Din sursa doar citesc, iar în dest fiecare scrie în altă bucată, deci nu se calcă.")]),
    ("Merge Sort-ul din video", 24, 33, [27, 29, 30, 31, 32],
     "<p>Exact ce ai văzut în video, scris recursiv. Dacă bucata are mai puțin de 2 numere, e deja sortată și funcția se oprește. Altfel ia mijlocul, sortează stânga, sortează dreapta, le interclasează în <code>aux</code> și copiază rezultatul înapoi în <code>a</code>.</p>",
     "MergeSort(a, aux, 0, 512) se împarte în 0–256 și 256–512, apoi tot așa până la bucăți de câte un număr, iar la întoarcere le lipește.",
     [("Unde se folosește?", "Doar la sortarea fiecărui bloc de 512, la început."),
      ("De ce e nevoie de aux?", "Interclasarea nu se poate face pe loc: ai scrie peste numere pe care încă nu le-ai citit. Scrii în aux, apoi copiezi înapoi.")]),
    ("Interclasarea", 35, 46, [39, 41, 42, 44, 45],
     "<p>Ca trei degete: <code>i</code> pe bucata din stânga, <code>j</code> pe cea din dreapta, <code>k</code> pe locul unde scrii. Cât timp ambele bucăți mai au numere, îl iei pe cel mai mic și muți degetul lui. Când una se termină, copiezi ce a rămas din cealaltă.</p>",
     "[27 38] + [3 43]: 3 (din dreapta), 27, 38, apoi rămâne 43, deci [3 27 38 43].",
     [("De ce <= și nu <?", "La egalitate ia din stânga, deci numerele egale își păstrează ordinea (sortare stabilă). Sortarea iese corectă și cu multe duplicate."),
      ("Cine o folosește?", "Toți: MergeSort pentru blocuri, referința secvențială și consumatorii. E singura funcție care chiar mută numerele.")]),
    ("Sortarea blocurilor", 48, 53, [51, 52],
     "<p>Merge din 512 în 512 și sortează fiecare bloc cu MergeSort. <code>Math.Min(st + B, a.Length)</code> e pentru ultimul bloc, care poate fi mai scurt.</p>",
     "La 1.000.000 sunt 1.953 de blocuri pline și unul de doar 64 de numere (1.000.000 − 1.953 × 512 = 64).",
     [("Cine o rulează în varianta paralelă?", "Threadul principal, singur, înainte de niveluri. De asta accelerarea e mică, iar asta e prima optimizare: și blocurile ar putea fi puse pe bonuri.")]),
    ("Referința secvențială (Ts)", 55, 70, [61, 63, 64, 66, 67],
     "<p>Același algoritm, fără threaduri. Sortează blocurile, apoi trece prin niveluri: w = 512, 1.024, 2.048 … cât timp w &lt; n. Pe fiecare nivel, <code>for</code>-ul lipește perechile de bucăți de lățime w.</p>"
     "<p><code>st + w &lt; n</code> înseamnă „există și bucată dreaptă”. Dacă rămâne o bucată fără pereche (<code>st &lt; n</code> după buclă), o copiază. La final inversează a și d.</p>",
     None,
     [("De ce nu Array.Sort ca referință?", "Tema cere ca Ts să fie același Merge Sort cu interclasare pe perechi, ca să compari algoritmul cu el însuși. Array.Sort îl folosesc doar la verificare."),
      ("Ce face rândul cu t = a; a = d; d = t?", "Schimbă vectorii între ei: ce a fost destinație devine sursă pentru nivelul următor. Se schimbă doar „etichetele”, nu se copiază nimic.")]),
    ("Producătorul", 72, 80, [73, 77, 78, 79],
     "<p><code>nCurent</code> și <code>wCurent</code> spun cât e vectorul și cât de lată e o bucată pe nivelul curent (static, ca să le vadă producătorul).</p>"
     "<p>Bucla face exact aceleași perechi ca referința, dar în loc să le lipească, le pune în coadă cu <code>Add</code>. Dacă coada e plină, Add așteaptă. La final, <code>CompleteAdding</code> anunță că nu mai vin bonuri.</p>",
     "Nivelul 1 la un milion: Pereche(0, 512, 1024), Pereche(1024, 1536, 2048) … în total 977 de bonuri.",
     [("Ce se întâmplă dacă uiți CompleteAdding?", "Consumatorii ar aștepta la nesfârșit bonuri care nu mai vin, iar Join-ul din șef s-ar bloca: programul nu s-ar mai termina.")]),
    ("Consumatorul", 82, 87, [85, 86],
     "<p>O singură buclă face tot: <code>foreach (Pereche p in coada.GetConsumingEnumerable())</code> ia câte un bon din coadă. Dacă nu e niciunul, așteaptă. Lipește bucățile din sursa în dest, apoi ia următorul bon. Bucla se termină singură când coada e închisă și goală.</p>",
     None,
     [("Pot doi consumatori să ia același bon?", "Nu. Un bon iese din coadă o singură dată, iar BlockingCollection are grijă de asta (e sigură pentru mai multe threaduri)."),
      ("Cum își împart bonurile?", "Nu își împart nimic dinainte: cine e liber ia următorul bon. Cine e mai rapid face mai multe.")]),
    ("Inima: un nivel paralel", 89, 122, [93, 94, 100, 102, 104, 107, 108, 110, 112, 115, 116, 118, 119],
     "<p>Pregătire: <code>sursa</code> e vectorul primit, <code>dest</code> un vector nou (alocarea intră în timp), apoi blocurile se sortează (de un singur thread).</p>"
     "<p>Pe fiecare nivel: coadă nouă cu capacitatea dată; un producător și K consumatori creați și porniți cu <code>Start</code>; apoi <code>Join</code> pe producător și pe fiecare consumator, adică șeful așteaptă să termine toți.</p>"
     "<p>Bucata fără pereche: <code>fara</code> e începutul ultimului grup. Dacă de acolo nu mai încape o bucată plus încă ceva în dreapta (<code>fara + w &gt;= n</code>) și grupul nu e gol (<code>fara &lt; n</code>), bucata e singură și se copiază. Apoi sursa și dest își schimbă rolurile, iar coada se închide cu <code>Dispose</code>.</p>",
     "n = 1.000.000, w = 2.048: 2w = 4.096, n / 4.096 = 244 (împărțire de întregi), deci fara = 999.424. fara + w = 1.001.472 ≥ n, deci bucata 999.424–999.999 (576 de numere) n-are pereche și se copiază. La w = 512, fara + w = 999.936 &lt; n, deci are pereche (în dreapta 64 de numere) și nu se copiază.",
     [("De ce o coadă nouă la fiecare nivel?", "După CompleteAdding, o coadă nu mai acceptă Add. Fiecare nivel are lista lui de bonuri."),
      ("De ce Join înainte de copiere și inversare?", "Altfel ai schimba vectorii cât timp consumatorii încă scriu în ei, iar nivelul următor ar citi bucăți neterminate."),
      ("Câte threaduri se creează?", "5 pe nivel: 11 niveluri × 5 = 55 la un milion, 13 × 5 = 65 la patru milioane. Refolosirea lor e una dintre optimizări.")]),
    ("Verificarea și datele de test", 124, 138, [128, 134, 136],
     "<p><code>Egale</code> compară doi vectori element cu element. <code>Genereaza</code> face numere aleatoare cu un <code>seed</code> fix, deci la fiecare rulare ies aceleași date.</p>",
     "Cu maxVal = 100 ies foarte multe duplicate: un milion de numere din doar 100 de valori posibile.",
     [("De ce seed fix?", "Ca rezultatele să se poată repeta: secvențialul și paralelul sortează exact aceleași numere.")]),
    ("Cronometrarea", 140, 158, [145, 151, 152, 153, 155, 157],
     "<p>Face 6 copii ale vectorului <b>înainte</b> de cronometru, deci copierea nu intră în timp. Apoi sortează de 6 ori: prima rulare e încălzirea și nu se numără, iar din celelalte 5 face media.</p>"
     "<p><code>capacitate == 0</code> e un truc: înseamnă varianta secvențială, ca să folosească aceeași funcție de măsurare pentru ambele.</p>",
     None,
     [("De ce încălzire?", "La prima rulare .NET compilează codul și încarcă memoria; ar ieși mai lent și ar strica media."),
      ("De ce copii separate?", "Sortarea modifică vectorul. Fiecare rulare trebuie să primească aceleași numere nesortate.")]),
    ("Main: ce se rulează", 160, 196, [168, 173, 175, 176, 178, 184, 188, 191, 192, 193],
     "<p>Întâi afișează setările. Apoi verifică: pentru 1 milion și 4 milioane, cu valori mari și cu valori 0–99, compară referința cu Array.Sort, apoi varianta paralelă cu fiecare capacitate față de referință, și scrie „corect”.</p>"
     "<p>La final face tabelul: pentru fiecare n măsoară Ts o dată, apoi Tp pentru capacitățile 1, 8 și 64 și calculează S = Ts / Tp, E = S / P și C = P × Tp.</p>",
     "Rândul din tabel pentru un milion și capacitatea 64: Ts 75,2 ms, Tp 51,8 ms, S 1,45, E 0,29, C 259,1 ms.",
     [("Unde e verificarea cu duplicate?", "În bucla cu maxVal = 100, sus în Main."),
      ("Ce înseamnă C = P × Tp?", "Costul: cât timp de thread s-a consumat în total (5 threaduri × 52 ms ≈ 260 ms), față de 75 ms secvențial.")]),
]

CULORI = ["#2f6bff", "#f08a00", "#12a37a", "#d9467a"]
total = len(cod)

harta = "".join(
    f'<a href="#p{i + 1}" style="flex:{b[2] - b[1] + 1};background:{CULORI[i % 4]}" title="{html.escape(b[0])}">{i + 1}</a>'
    for i, b in enumerate(BUCATI))
cuprins = "".join(
    f'<li><a href="#p{i + 1}"><span class="nr" style="background:{CULORI[i % 4]}">{i + 1}</span>{html.escape(b[0])}<small>r. {b[1]}–{b[2]}</small></a></li>'
    for i, b in enumerate(BUCATI))

sectiuni = []
for i, (titlu, a, z, cheie, ce, ex, intrebari) in enumerate(BUCATI):
    # indentarea comună a bucății se scoate; restul devine padding, ca rândurile rupte să rămână aliniate
    bucata = [cod[nr - 1] for nr in range(a, min(z, total) + 1)]
    baza = min(len(x) - len(x.lstrip(" ")) for x in bucata if x.strip())
    linii = "".join(
        f'<div class="l{" cheie" if nr in cheie else ""}"><span class="nr-l">{nr}</span>'
        f'<span class="t" style="padding-left:{max(0, len(x) - len(x.lstrip(" ")) - baza)}ch">{coloreaza(x.strip()) or " "}</span></div>'
        for nr, x in zip(range(a, min(z, total) + 1), bucata))
    qa = "".join(f"<details><summary>{q}</summary><p>{r}</p></details>" for q, r in intrebari)
    sectiuni.append(f'''
<section class="band bucata" id="p{i + 1}"><div class="wrap">
  <h2><span class="nr" style="background:{CULORI[i % 4]}">{i + 1}</span>{html.escape(titlu)} <small>rândurile {a}–{z}</small></h2>
  <div class="grila">
    <div class="cod"><pre>{linii}</pre></div>
    <div class="note">
      {ce}
      {f'<div class="ex"><b>Pe un exemplu</b>{ex}</div>' if ex else ""}
      <div class="qa"><b>Dacă te întreabă</b>{qa}</div>
    </div>
  </div>
</div></section>''')

pagina = f'''<title>Program.cs pe bucăți</title>
<meta name="claude:search" content="Codul C# al temei 027 (Merge Sort paralel cu producător, BlockingCollection și consumatori), afișat bucată cu bucată, cu explicații simple în dreptul fiecărei bucăți, exemple și întrebări de examen. Arată ca un manual cu codul pe stânga și notițe pe margine.">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;800&family=JetBrains+Mono:wght@400;600&display=swap">
<style>
/* VOICE everyday: o lecție de citit codul înainte de prezentare
   IDEA un manual adnotat: codul pe stânga, notițele pe margine
   PICTURE harta fișierului (198 de rânduri colorate pe bucăți), apoi fiecare bucată de cod cu rândurile importante marcate
   COLOUR alb / aproape negru, editor închis la culoare, roșul bonurilor pentru rândurile importante, culorile bucătarilor pentru bucăți
   TYPE Figtree 800 + Figtree, JetBrains Mono pentru cod
   LAYOUT laptop: cod 60% stânga, note 40% dreapta; telefon: codul sus, notele dedesubt */
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#101216);--ink:light-dark(#16181d,#eceef2);--soft:light-dark(#5d626d,#a3a8b3);--line:light-dark(#e3e5ea,#2a2e36);--panel:light-dark(#f5f6f8,#181b21);--bon:light-dark(#ff4d2e,#ff6a4d);--ed:#14161b;--edtxt:#e4e6eb}}
:root[data-theme=light]{{color-scheme:light}}
:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Figtree,system-ui,-apple-system,"Segoe UI",sans-serif;overflow-x:clip}}
.band{{padding-block:clamp(22px,3.5vw,48px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}}
.wrap{{max-width:1180px;margin:0 auto}}
h1{{font-weight:800;font-size:clamp(32px,5vw,48px);line-height:1.05;letter-spacing:-.02em;margin:0 0 10px}}
h2{{font-weight:800;font-size:clamp(21px,2.8vw,26px);line-height:1.2;margin:0 0 14px;display:flex;align-items:center;gap:10px;flex-wrap:wrap}}
h2 small{{font-size:14px;font-weight:600;color:var(--soft)}}
p{{margin:0 0 10px}}
.lead{{font-size:18px;color:var(--soft);max-width:62ch}}
a{{color:inherit}}
.nr{{display:inline-grid;place-items:center;min-width:28px;height:28px;border-radius:8px;color:#fff;font-weight:800;font-size:14px;flex:none}}
.harta{{display:flex;height:44px;border-radius:10px;overflow:hidden;gap:2px;margin-top:20px}}
.harta a{{display:grid;place-items:center;color:#fff;font-weight:800;font-size:13px;text-decoration:none;min-width:14px}}
.harta-txt{{display:flex;justify-content:space-between;font-size:13px;color:var(--soft);margin-top:6px}}
.cuprins{{list-style:none;margin:16px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(16em,1fr));gap:6px 18px}}
.cuprins a{{display:flex;align-items:center;gap:10px;text-decoration:none;padding:6px 0;border-bottom:1px solid var(--line)}}
.cuprins small{{margin-left:auto;color:var(--soft);font-size:13px;white-space:nowrap}}
.bucata{{border-top:1px solid var(--line);scroll-margin-top:8px}}
.grila{{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(0,1fr);gap:clamp(16px,3vw,32px);align-items:start}}
.cod{{background:var(--ed);color:var(--edtxt);border-radius:12px;overflow-x:auto;position:sticky;top:12px}}
pre{{margin:0;padding:12px 0;font:13.5px/1.55 "JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,monospace;font-variant-ligatures:none}}
.l{{display:grid;grid-template-columns:3.2em minmax(0,1fr);padding-right:12px;border-left:3px solid transparent}}
.l.cheie{{background:rgba(255,77,46,.16);border-left-color:var(--bon)}}
.nr-l{{color:#6c7280;text-align:right;padding-right:12px;user-select:none}}
.t{{white-space:pre-wrap;overflow-wrap:anywhere}}
.k{{color:#82a7ff}}.s{{color:#f2b36b}}.c{{color:#7d8594;font-style:italic}}.n{{color:#a8dc84}}
.note p{{font-size:16px}}
.note code,.qa code{{font:14px "JetBrains Mono",ui-monospace,Menlo,monospace;font-variant-ligatures:none;background:var(--panel);padding:1px 5px;border-radius:4px;overflow-wrap:anywhere}}
.ex{{background:var(--panel);border-radius:10px;padding:12px 14px;margin:12px 0;font-size:15px}}
.ex b,.qa>b{{display:block;font-size:14px;margin-bottom:4px}}
.qa{{margin-top:14px}}
details{{border-top:1px solid var(--line);padding:8px 0}}
details:last-child{{border-bottom:1px solid var(--line)}}
summary{{cursor:pointer;font-weight:600;font-size:15px}}
summary::marker{{color:var(--bon)}}
details p{{margin:6px 0 0;font-size:15px;color:var(--soft)}}
.legenda{{display:flex;gap:16px;flex-wrap:wrap;font-size:14px;color:var(--soft);margin-top:12px}}
.legenda span::before{{content:"";display:inline-block;width:14px;height:14px;border-radius:3px;margin-right:6px;vertical-align:-2px;background:rgba(255,77,46,.35);border-left:3px solid var(--bon)}}
@media(max-width:860px){{.grila{{grid-template-columns:minmax(0,1fr)}}.cod{{position:static}}}}
@media(max-width:600px){{pre{{font-size:12.5px}}.l{{grid-template-columns:2.6em minmax(0,1fr)}}}}
</style>

<section class="band"><div class="wrap">
  <h1>Program.cs, bucată cu bucată</h1>
  <p class="lead">Tot codul temei 027, citit de sus în jos: codul în stânga, ce face și ce te pot întreba în dreapta. Programul pornește din Main (ultima bucată), dar se înțelege mai ușor în ordinea asta. Ideea pe scurt, cu bucătarii, e în pagina <a href="https://claude.ai/artifact/Qi5Xd7bB53DKEKV4eB8uNQ">Merge Sort pe niveluri</a>.</p>
  <div class="harta" aria-label="Harta fișierului: {total} de rânduri, împărțite în {len(BUCATI)} bucăți">{harta}</div>
  <div class="harta-txt"><span>rândul 1</span><span>{total} de rânduri</span></div>
  <ul class="cuprins">{cuprins}</ul>
  <div class="legenda"><span>rândurile importante, de arătat la prezentare</span></div>
</div></section>
{"".join(sectiuni)}
'''
open(sys.argv[2], "w", encoding="utf-8").write(pagina)
print("ok", len(BUCATI), "bucăți,", total, "rânduri")
