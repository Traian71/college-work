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
