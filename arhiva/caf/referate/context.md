# CAF – Referate laborator L1–L5 (de scris de mână)

- **Cerința (Moodle, săptămâna 14–20 dec):** „Referate laborator” = 5 fișiere PDF, câte unul pe lucrare; referatul conține partea
  teoretică (preferabil scrisă de mână), partea aplicativă (grafice, tabele, calcule, rezolvări probleme) și răspunsurile la întrebări;
  scris de mână pe foi (+ poză / scan) sau pe tabletă. Nu se tipăresc, sunt deschise din Moodle la colocviu (discuție individuală pe baza
  referatelor). Termen: 17 dec 2026 08:59 (ca Tema 1 și 4).
- **Cererea lui Traian (12 dec 2026):** totul de copiat de mână, prioritar față de pregătirea pentru examen; colegii vorbeau de puncte pe
  „foaie milimetrică” – sunt graficele (L1 curbe OC, L2 F/R și f/z, L5 R(t)) și hârtiile probabilistice de la L3.
- **Livrabile:** `caf/Lucrarea N/CAF LN referat de copiat.pdf` (N = 1…5). Casetele gri = indicații pentru el (nu se copiază), cu scări
  pentru milimetric și grafic model la scară. Surse: `sursa/calcule.py` (toate valorile), `sursa/grafice.py` (PNG în `sursa/grafice/`),
  `sursa/genereaza_referate.py` (HTML → PDF cu Chrome headless).
- **Decizii:**
  - L1 nu era rezolvată: N = 5000 (litera L), nivel II, normal; produs „monitor”; planuri din tabelele MIL-STD-105E (II-A, II-B, III-A,
    IV-A); la AQL 0,15 săgeată în jos (planul M), la AQL 10 săgeată în sus (planul K). OC cu Poisson, ca Tabelul X-L (verificat: n = 200,
    Ac = 3, Pa = 95% → 0,683%). Pct. 4: N = 20000 → M, normal 315/7/8, sever 315/5/6. sqconline: N = 5000, II, AQL 1% (valori din tabele,
    site-ul nu e accesibil din cloud).
  - L2: date din `desfasurarea lucrarii 2.docx` (problema 5, 7, 3, 2, 3, 4; cere z̄(100,600), z̄(200,600)); PDF-ul fișei are altă variantă
    (5, 7, 5, 2, 1, 2 și R̂(200,600)). f̂ și ẑ pe rândul ti sunt pe (ti, ti+100), cu rând t = 0. Cuantile prin interpolare liniară.
    m̂, D̂, σ̂ (și la problemă m̂, σ̂): „nu se pot estima neparametric” (încercare trunchiată), ca în feedback-ul profesorului din grila 2021,
    plus valori orientative.
  - L3: rezultatele din aplicația EMI (rulată de Traian pe 5 nov). Hârtii: `caf/Lucrarea 3/paper_*.pdf`, Weibull pagina 4 (un ciclu,
    100–1000 h); alternativă pe milimetric cu coordonate transformate.
  - L4 nu era rezolvată: toate 5 exercițiile; la 5b (mesh) toate 10 elementele cu R = 0,7, calcul cu probabilitatea totală pe E și pe
    triunghiul B-C-G, verificat prin enumerarea celor 2^10 stări (R = 0,9814).
  - L5: valorile sqconline din `arhiva/caf/Lucrarea 5/context.md`; bonusul RDF 2000 marcat opțional.
- **Status:** gata de copiat (12 dec 2026). Nimic încărcat.

## Verificare și notație (12 dec 2026, chat PC)
- Re-verificate toate 5 (valori recalculate, comparate cu referatele colegilor Bolbeș 441A și Cioroiu 443A din Drive-ul anului,
  `CAF/Laborator 1…5`): nicio greșeală de calcul. La L2 colegul are cuantile fără interpolare (200 h e greșit, r(200) = 90 < 100)
  și ẑ împărțit la n de la capătul intervalului; noi am rămas pe varianta noastră (relația (8) din fișă).
- Corecturi: L3 σ = 205,08 h marcat „valoarea corectată dată de aplicație; √41143,13 ≈ 202,8 h” (înainte părea o greșeală);
  L4 tăieturile cu bară separată pe fiecare literă (Ā C̄, nu o bară peste „AC”); L4 5b: notă gri că 0,9814 e corect, iar 0,9994 al
  colegilor tratează legăturile ca independente; L2 „m > …” reformulat ca valoare subestimată.
- Formulele trecute pe TeX + KaTeX (ca la teme): `genereaza_referate.py` scrie `$...$` / `$$...$$` (helperii M, D, H, BH, neg, tn),
  PDF prin `instrumente/katex_pdf.js` (Python ≥ 3.12 și NODE_PATH către un node_modules cu katex). Căciula centrată, f̄̂ / z̄̂ cu
  bara sub căciulă, integrale/Σ/∏ cu limite sus-jos, exp(…) în loc de exponent pe mai multe niveluri.
- Atenție la build: o formulă mai lată decât foaia face ca Edge să micșoreze toată pagina (verificare: titlul trebuie să iasă la
  15,5 pt; `KATEX_RAPORT=1` pune în titlul PDF-ului formulele prea late, care se rup apoi pe două rânduri).

## Varianta scurtă (12 dec 2026, cererea lui Traian)
- „Exact ce a cerut profesorul.” Moodle cere teorie + parte aplicativă + răspunsuri la întrebări, deci au rămas toate trei, dar:
  fără „Scopul lucrării”, teorie redusă la definițiile/formulele folosite, fără comentarii și exemple de calcul în plus, răspunsuri
  de 1–3 rânduri. L2: m̂/D̂/σ̂ doar „nu se pot estima” (fără valorile orientative). L3: tabelul copiat are doar i, t, F̂, R̂;
  coordonatele transformate sunt în caseta gri (doar dacă nu printează hârtiile). L5: **bonusul RDF 2000 (6, 7) a fost scos**
  (e în istoricul git, commit 9273f0b, dacă îl vrea). Casete gri doar pentru scările graficelor și explicația 0,9814 de la L4.

## Doar partea de mână + Excel (12 dec 2026, seara)
- Traian: ce s-a lucrat la laborator rămâne în Excel (i-a spus profesorul); referatul final = scanul a ce scrie de mână + paginile din
  Excel, într-un PDF (îl asamblez eu când îmi trimite scanurile). Cerința Moodle (secțiunea „Colocviu laborator”): partea teoretică
  „preferabil scrisă de mână”, partea practică (grafice, tabele, calcule), răspunsuri la întrebări.
- `CAF LN referat de copiat.pdf` conține acum **doar ce se scrie de mână** (ce nu e în Excel): L1 teoria, defectele, explicația literei
  de cod, algoritmii d = 0, 1, 2, comparația normal/sever, întrebările (2 pag.); L2 doar teoria (1 pag.); L3 teoria + cele 3 grafice pe
  **milimetric** (coordonate liniarizate −ln R̂, ln(−ln R̂), z; scări, tabel de coordonate și modele la scară în casete gri), cu câte un
  rând de observație (3 pag., cu ajutoarele); L4 teoria, concluzia de la 2, Ex4, legăturile de la 5, formula mesh, concluzia (2 pag.);
  L5 teoria + concluziile de la 4 și 5 (1 pag.). Graficele L1, L2, L5 sunt în Excel.
- Excel-uri noi: `caf/Lucrarea 1/CAF L1 rezolvare.xlsx` (șablonul profesorului completat) și `caf/Lucrarea 4/CAF L4 rezolvare.xlsx`
  (vezi `arhiva/caf/Lucrarea 1|4/context.md`). Cerința lui Traian: Excel foarte simplu, tabele cu titluri, calcule simple, grafice din
  Excel, fără enunțuri, text sau formule „hieroglifice”.
- **Neschimbat, de discutat:** `CAF L2 rezolvare.xlsx` (2 nov) are formule lungi (IF/INDEX/MATCH, SUMPRODUCT) și rânduri de observații,
  cuantilele fără interpolare (t0,1 = 200 h, t0,5 = 2700 h; cu interpolare 231 h și 2780 h) și calculează m̂, D̂, σ̂ (feedback-ul
  profesorului din grila 2021: la încercare trunchiată nu se pot estima neparametric).
- **Clarificare (12 dec, seara):** formulele Excel (IF/INDEX/MATCH, SUMPRODUCT etc.) sunt OK, le-a arătat profesorul, rămân. Ce nu are ce
  căuta în Excel = expresii matematice / teorie scrise ca text în celule. Șterse prin Excel (graficele și formulele păstrate):
  L2 Aplicatie J7, J12, J21–J22 și J15 scurtat la „^R(500, 1500) =”; L2 Problema I14:I21 (coloana cu formulele scrise ca text) și G28;
  L3 Aplicatie C20 (formula Weibull); L4 antetul „F = 1 − R” → „F sistem”. Cuantilele și m̂ din L2 au rămas ca înainte.
- **L2 corectat (12 dec, seara, „Da, corectează”):** în `CAF L2 rezolvare.xlsx` cuantilele cu interpolare, după definiția din fișă
  („momentul la care apar n·α defecte”): t0,1 = 231 h (`=A8+(K9-B8)/(B9-B8)*$B$4`), t0,5 = 2780 h, t0,9 nu se poate determina; la
  problemă t0,05 = 171 h (era 100), t0,1 = 800 h, t0,2 nu se poate determina. m̂, D̂, σ̂ (și m̂, σ̂ la problemă) = „nu se poate estima”
  (încercări trunchiate). Fișa de mână L2 are acum și două observații (interpolarea și motivul pentru m̂, D̂, σ̂).

## L3: grafice model pe foaia lui Traian (16 dec 2026)
- Cererea: „refă doar desenele, graficele 1, 2 și 3 de la L3”, ca scara să se potrivească perfect pe foile lui (milimetric Herlitz A4,
  poza în `materiale/`); câte o foaie pe grafic, el pune numerele pe axe și punctele de mână.
- Foaia măsurată din poză: caroiaj 18 × 28 cm, margini 2 / 1 cm (stânga/dreapta), 0,8 / 0,9 cm (jos/sus). Portret, originea la 2 cm
  de marginea stângă și de jos a caroiajului.
- Scări: G1 t 1,5 cm = 100 h, y 3 cm = 0,5 (0…3,5); G2 x = ln t 3 cm = 0,5 (4,5…7,0), y 2 cm = 0,5 (−3,5…1,5); G3 t 1,5 cm = 100 h,
  z 2,5 cm = 0,5 (−2…2). Caseta gri din fiecare model are coordonatele punctelor în mm față de origine.
- Fișiere: `caf/Lucrarea 3/CAF L3 graficul N model.pdf` (N = 1…3), generate de `sursa/grafice_foaie_l3.py`. Scările din caseta gri a
  referatului (1 cm = 100 h etc.) sunt cele vechi; pentru desen contează modelele noi.

## Scanurile de mână și PDF-ul master (16 dec 2026)
- Traian a scris totul de mână: `caf/teme/teme_lucrari.pdf` (17 pagini: Temele 1–4 + referatele L1–L5) și
  `caf/Lucrarea 3/foaie-milimetrica.pdf` (cele 3 grafice L3, cu punctele puse, fără drepte).
- De făcut (cont nou de Claude): PDF master = scanul tăiat orizontal unde lipsesc tabele / unde e un tabel mâzgălit (acela scos),
  cu tabelele din `CAF LN rezolvare.xlsx` inserate, plus dreptele trase pe cele 3 foi L3. Promptul complet:
  `arhiva/caf/referate/PROMPT-master-pdf.md`. Nimic încărcat încă; termen 17 dec 08:59.

## PDF-ul master (16 dec 2026, chat PC)
- **Livrabil:** `caf/CAF teme si referate.pdf` (27 pagini, 6,3 MB, cu cuprins): Temele 1–4 (p. 1–8), L1 (9–12), L2 (13–16), L3 (17–21),
  L4 (22–24), L5 (25–27); copie pe Desktop. Neîncărcat: Traian verifică întâi.
- **Cum e făcut:** `sursa/master_pdf.py` (PyMuPDF + Pillow + scipy; `--separate <folder>` scoate și câte un PDF pe temă / lucrare) și
  `sursa/exporta_excel.ps1` (tabelele și graficele exportate direct din Excel în `sursa/excel_export/`, virgulă zecimală; xlsx-urile nu se
  modifică). Tăieturile merg printre rânduri; hârtia e albită, dungile de pe marginea scanului șterse, scrisul nemodificat.
- Pagina 12 din scan e continuarea L1 (pusă înaintea L2); foile milimetrice erau I, III, II (puse I, II, III). Tabelul mâzgălit era unul
  singur (L1, pct. 2). Restul tabelelor intră la punctul lor: L1 2)–5), L2 1–6 + problema, L3 după foi, L4 1), 2), 3), 5), L5 1–5. Numerele
  tipărite „5)”, „1.” etc. apar doar unde nu există numărul scris de mână. Bonusul L5 (Ex6, Ex7) nu e inclus.
- **Dreptele L3** = regresie (cele mai mici pătrate) pe cele 24 de puncte: I prin origine, y = 0,001956·t (Excel λ = 0,001821);
  II panta 2,35 (Excel β = 2,974, verosimilitate maximă; primele două puncte trag dreapta); III z = 0,004389·t − 2,409, adică μ = 549 h, σ ≈ 228 h.
- **Lipsuri / scăpări în scan, spuse lui Traian:** L3: pe graficul I lipsesc punctele 23 și 24 (942 h; 2,526) și (1000 h; 3,219); lipsesc
  rândurile de text pentru graficele 2 și 3. T3: R2 = R_E·R_I în loc de R_E·R_F. L4 4a: (1 − R_3) în loc de (1 − R_E). L1 titlu: „static” în loc de
  „statistic”.

## Încărcat pe Moodle (16 dec 2026, 22:43–22:46)
- La cererea lui Traian („lasă-le așa”, fără corectarea scăpărilor din scan), prin browserul din aplicație, toate „Submitted for grading”:
  Tema 1 (assign view id=64577), Tema 2 (71921), Tema 3 (71922), Tema 4 (71948), câte un PDF; „Referate laborator” (58855), 5 PDF-uri.
- Fișierele, împărțite din master: `caf/teme/CAF Tema N - File-Mitita Traian 441A.pdf` (N = 1…4) și
  `caf/Lucrarea N/CAF Lucrarea N - File-Mitita Traian 441A.pdf` (N = 1…5). Verificate după încărcare: SHA-256 identic cu cele de pe Moodle.
- Urmează colocviul de laborator, 17 dec 2026 (discuție pe baza referatelor și a temelor).
