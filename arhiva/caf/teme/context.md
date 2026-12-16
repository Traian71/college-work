# CAF – Teme 1, 2, 3 (rezolvări de mână)

## Ce s-a cerut
Note comune din enunțuri: „Rezolvările se scriu de mână și se trimit (foto / scan CamScanner) prin platforma Moodle până
la data limită specificată. Nu se vor da doar rezultatele, ci vor fi incluse și calculele care au condus la acestea.”

- **Tema 1** (varianta grupele 441A, 442A; Moodle assignid 7259; termen 17 Dec 2026 08:59, la fel ca „Referate laborator”):
  1. „Se cunoaște: f(t) = a1λ1exp(−λ1t) + a2λ2exp(−λ2t). Să se determine expresiile următorilor indicatori de
     fiabilitate: R(t), F(t), z(t) și m.”
  2. „Se face o încercare de fiabilitate asupra unui eșantion de 100 circuite integrate. Defectările apar după cum
     urmează: t(h) 100 200 300 400 500 600; rCUMULAT 2 5 9 11 13 20. Să se calculeze, precizând numele indicatorilor de
     fiabilitate și unitățile de măsură: R̂(200); R̂(800); F̂(400); f̄̂(200,300); z̄̂(300,400); m̂; t̂0,2”
- **Tema 2** (assignid 8572; termen inițial 13 Dec, acum 17 Dec 2026 08:59): 1. „Se consideră diagrama de fiabilitate a unui sistem de
  telecomunicații prezentată mai jos. Să se exprime: RSIST = φ(RA...RU)” 2. „Să se calculeze RSIST pentru o structură
  fiabilistică paralel formată din n elemente Ri (i=1, ..., n).”
- **Tema 3** (assignid 8573; termen inițial 13 Dec, acum 17 Dec 2026 08:59): „a. Să se exprime RSIST = φ(RA...RZ) utilizând formula lui Bayes
  (a probabilității totale). Să se sugereze și o altă metodă de soluționare a problemei (ex: teoremele de transfigurare
  etc.). b. Să se definească și să se enumere 8 legături minimale și 8 tăieturi minimale pentru această diagramă de
  fiabilitate.”

## Livrabile
`caf/teme/CAF_Tema{1,2,3}_de_copiat.pdf` = foi de copiat de mână (2 pagini fiecare). Traian le scrie de mână, le scanează
și le încarcă. Surse: `sursa/CAF_Tema{1,2,3}.html` (Chrome headless → PDF).
Materiale: `materiale/` (enunțurile), `materiale/curs/` (Curs 1–5 de pe Moodle, cursul 5322).

## Cum s-au rezolvat (după curs 3 și 5, lab 2)
- T1.1: a1 + a2 = 1 din normare; R = a1e^(−λ1t) + a2e^(−λ2t), F = 1 − R, z = f/R, m = a1/λ1 + a2/λ2.
- T1.2 (formulele din curs 3 / lab 2): R̂(200) = 0,95; F̂(400) = 0,11; f̄̂(200,300) = 4/(100·100) = 4·10⁻⁴ h⁻¹;
  z̄̂(300,400) = 2/(91·100) = 2,2·10⁻⁴ h⁻¹; t̂0,2 = 600 h (r = n·α = 20).
  - **R̂(800): nu se poate calcula** – încercarea se oprește la 600 h și cursul spune că estimările neparametrice nu se
    extrapolează; s-a scris doar R̂(800) ≤ R̂(600) = 0,80.
  - **m̂: nu se poate estima neparametric** (corectat pe 12 dec 2026; înainte era 350 h = media celor 20 CI defectate).
    Motiv: cursul 3 dă m̂ = Σti/n pe toate cele n produse, iar în grila finală din 2021 (Drive, `arhiva/caf/examen/materiale/drive/caf.pdf`,
    întrebarea 1) feedback-ul profesorului la o încercare trunchiată este: „pentru F(t) și R(t) se poate face o estimare neparametrică,
    iar pentru m și D nu se poate face o astfel de estimare”. Pe foaie rămâne doar marginea inferioară m > 550 h ca observație.
- T2: citire desen: 3 blocuri în serie: (A∥B∥C∥D∥E) · [F–G ∥ ((H–I ∥ J–K)–L) ∥ ((M ∥ N–O)–(P ∥ R))] · (S ∥ T–V ∥ U).
  Etichetele „J”, „K” sunt scrise sub rândul de jos al ramurii a 2-a, „M” sub elementul de sus al ramurii a 3-a.
  În desen nu există Q, iar V există (enunțul zice RA...RU). Partea 2: R = 1 − ∏(1 − Ri), cu de Morgan.
- T3: citire desen: A în serie; N1→N2: (B–C)∥D; N1→N3: E–F; punte G–H între N2 și N3; N2→N4: (I–J)∥(K–L);
  N3→N5: M∥(N–O); punte P între N4 și N5; N4→N6: Q∥R; N5→N6: S–T; ieșire (U–V)∥W∥X∥(Y–Z).
  Bayes de două ori: întâi pe P, apoi pe G–H în fiecare caz (4 cazuri serie-paralel). Altă metodă: transfigurări
  triunghi → stea (N1–N2–N3, apoi O–N4–N5). 8 legături și 8 tăieturi minimale în PDF (graful are 144 legături minimale).

## Verificare
`sursa/verificare_diagrame.py` (+ `sursa/enumerare.c`, compilat temporar): enumerare a tuturor 2^21 (T2) și 2^26 (T3)
stări pe graful transcris, comparată cu formula pentru 4 seturi de fiabilități (3 aleatoare + toate 0,9): diferențe
≤ 2·10⁻¹², deci formulele sunt corecte pentru citirea de mai sus. Fiecare legătură/tăietură listată e verificată că e
legătură/tăietură și că e minimală. `sursa/tema1_calcule.py`: calculele T1 + verificare numerică a lui F și m la T1.1.

## Status
Rezolvări gata de copiat de mână; nu sunt încărcate.

## Verificare și notație (12 dec 2026, chat PC)
- Traian nu înțelegea notația din foile vechi (ex. `[−e^(−λt)]₀^∞`, integrale „inline”). Toate 4 temele au fost re-verificate:
  calculele sunt corecte și coincid cu ale colegilor din Drive (folderul „Tema”, Bolbeș 441A = aceeași variantă,
  Cioroiu 443A = altă variantă; la m̂ Bolbeș scrie „nu se poate estima”, Cioroiu calculează ≈551 h cu mijloacele
  intervalelor; foaia noastră le are pe amândouă). T2: aceeași citire a desenului ca la colegi. T3: colegii aleg întâi
  blocul G–H, noi întâi P; e echivalent. Notația P(S/P), R_NED e cea din Curs 5.
- T1–T3 refăcute cu formule reale (KaTeX): integrale cu limitele sus/jos, `g(t)|₀^∞` explicat, f̄̂ / z̄̂ cu bara sub
  căciulă ca în enunț, unități drepte (h), bare separate pe fiecare literă la tăieturi. Casetele gri = indicații, nu se
  copiază. T4 neschimbată (nu are formule). Obs. de la m̂ reformulată: 550 h e o valoare subestimată (nu „m > 550 h” strict).
- Build: `node instrumente/katex_pdf.js sursa/CAF_TemaN.html caf/teme/CAF_TemaN_de_copiat.pdf` (NODE_PATH către un `node_modules` cu `katex`,
  PDF prin Edge/Chrome headless). Formulele lungi sunt rupte pe mai multe rânduri ca pagina să nu fie micșorată (titlul trebuie să iasă 16 pt).

## Tema 4 (adăugată 3 dec 2026)
- Moodle assignid 8586, termen 17 dec 2026 08:59, scris de mână → PDF scanat. Enunț (`materiale/CAF - Tema 4.pdf`): pentru AMDEC
  (FMEA/FMECA) sau arbori de defectare, să se găsească online și să se comenteze un exemplu, altul decât cele de la curs; etapele
  metodei și avantajele ei. Curs 6 (`materiale/curs/CAF - Curs 6.pdf`) are ca exemple: servomotor, protecție la incendiu, „no light in
  the room”, audit failure (toate arbori).
- Ales: FMEA pentru un bancomat (funcția „eliberează suma cerută”, exemplul de pe pagina ASQ despre FMEA); notele S/O/D sunt estimate de
  mine și spuse ca atare. Etape (7), tabel cu 6 rânduri, RPN 200/192/160/126/84/84, acțiuni corective cu RPN recalculat, avantaje + o
  limită (nu tratează combinații → arbori de defectare).
- Foaie de copiat: `caf/teme/CAF_Tema4_de_copiat.pdf` (2 pagini), sursa `sursa/CAF_Tema4.html`, copiată și în `~/Desktop/CAF teme de copiat/`.

## Varianta scurtă (12 dec 2026, cererea lui Traian)
- „Exact ce a cerut profesorul, fără explicații și formule goale.” Tema 1 a rămas neschimbată (o scria deja). T2: doar R1…R9 cu
  blocul în paranteză, R_SIST și expresia finală; partea 2 în 3 rânduri (fără de Morgan/exemplu/schemă echivalentă). T3: tabelul de
  blocuri + schema redusă (definesc N1…N6), cazurile Bayes, rezultatul, „altă metodă” într-o frază, definițiile și cele 8+8.
  T4: aceleași etape/tabel/RPN, comentariul și avantajele scurtate. Fără casete gri.
- La T1 ex. 2, Traian scrie doar: notația, numele indicatorului + unitatea (cerute de enunț) și calculul pe un rând.

## Termene și Tema 2 cu desen (12 dec 2026, verificat pe Moodle)
- Pe Moodle (curs 5322, pagina de activități) **toate patru temele și „Referate laborator” au termen joi 17 dec 2026, 08:59**
  (Tema 2 și 3 nu mai sunt pe 13 dec). Nimic încărcat.
- Enunțul Temei 2 din `materiale/` e identic (SHA-256) cu atașamentul de pe Moodle (assign view id=71921) și cu „CAF - Tema 2.pdf”
  din Drive-ul colegilor.
- T2 refăcută ca la colegi (Traian nu înțelegea etichetele „(5–6)” = serie, citea minus): desenul din enunț (imaginea extrasă din PDF,
  `sursa/T2_diagrama.png`) cu blocurile 1, 2, 3, 5, 6, 9 încercuite, apoi schema cu 4 = 3–L și 7 = 5–6, schema cu 8 = 2∥4∥7, seria 1–8–9
  și expresia finală; la partea 2 schema paralel cu R1…Rn. Fără etichete în paranteze.
- T3 refăcută în același stil (12 dec): enunțul din `materiale/` e identic (SHA-256) cu atașamentul de pe Moodle (assign view id=71922).
  Desenul randat din PDF-ul enunțului (`sursa/T3_diagrama.png`, e vectorial) cu blocurile încercuite. **Numerotare nouă**: P nu mai e
  „blocul 6”; 1 = (B–C)∥D, 2 = E–F, 3 = G–H, 4 = (I–J)∥(K–L), 5 = M∥(N–O), 6 = Q∥R, 7 = S–T, 8 = blocul de ieșire;
  R_SIST = R_A·R_NED·R8. Schema redusă cu N1…N6 și câte o schemă mică pentru fiecare din cele 4 cazuri Bayes (P bun/defect × 3 bun/defect).
  Formula verificată prin enumerarea stărilor blocurilor (`sursa/verificare_t3_numerotare.py`), diferențe ~1e-16.

## Încărcat (16 dec 2026)
- Temele 1–4 sunt pe Moodle, „Submitted for grading” (detalii în `arhiva/caf/referate/context.md`, secțiunea „Încărcat pe Moodle”).
