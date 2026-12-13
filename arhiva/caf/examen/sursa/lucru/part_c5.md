---

# CURS 5 — Fiabilitatea sistemelor: modele structurale (MLF/MSF), structuri serie / paralel / mixte / nedecompozabile, legături și tăieturi minimale, metode aproximative (32 slide-uri)

## S1 — Titlu
- „CAF”, Prof. univ. **emerit** dr. ing. Ioan C. BACIVAROV, Dep. de Tehnologie Electronică și Fiabilitate, ETTI, UPB; Copyright © ICB – 2025-26; CURS 5.

## S2 — Fiabilitatea sistemelor: două abordări (identic cu C4 S21)
- **Abordarea globală** — ⚠ GRILĂ: „utilizată în cazul prelucrării datelor în urma **încercărilor de fiabilitate**”. Sistemul = cutie neagră cu intrări x1…xn și ieșiri y1…ym: **Y = φ(X)**.
- **Abordarea structurală** — ⚠ GRILĂ: „**cea mai des utilizată** – permite și **optimizarea** sistemelor din punct de vedere al fiabilității”. Sistemul descompus în blocuri cu variabile interne u1…uk: X →(U)→ Y.

## S3 — Analiza fiabilității sistemelor
- Definiție: presupune determinarea fiabilității sistemului având în vedere **(1) fiabilitățile elementelor componente, (2) structura (fiabilistică) a sistemului și (3) solicitările** (electrice, mecanice, termice etc.) la care sistemul/componentele sunt supuse în cursul funcționării. ⚠ GRILĂ (3 factori)
- **Ipoteze uzuale de lucru** ⚠ GRILĂ:
  1. Sisteme/componente cu **2 stări** (bună funcționare și defectare). Notă: abordări mai sofisticate, dar mai realiste → sisteme/componente cu **mai multe stări** (ex. componentă: o stare de bună funcționare + mai multe stări de defectare corespunzând modurilor de defectare: **scurt-circuit, întrerupere, derivă de parametru** etc.).
  2. **Independența defectărilor** componentelor. Notă: mai realist → considerarea **interdependentă** a defectărilor.

## S4 — Etapele analizei fiabilității unui sistem electronic (schemă bloc) ⚠ GRILĂ (ordinea)
- **SISTEM** →(*modelare funcțională*)→ **MODEL FUNCȚIONAL** →(*modelare fiabilistică*)→ **MODEL DE FIABILITATE** →(*evaluare de fiabilitate*, folosind DATE DE FIABILITATE)→ **PARAMETRII DE FIABILITATE AI SISTEMULUI**.
- **Surse de date de fiabilitate** (4): **normative, baze de date, cataloage, încercări de fiabilitate**.

## S5 — Modele de fiabilitate (clasificare) ⚠ GRILĂ (foarte probabil)
- **Bazate pe SUCCES (bună funcționare)** — 5: (1) **diagrame de fiabilitate** (modele structurale / logice de fiabilitate); (2) **grafuri de fiabilitate**; (3) **modele Markov / semi-Markov**; (4) **rețele Petri**; (5) **arbori de evenimente**.
- **Bazate pe DEFECTARE (INSUCCES)** — 3: (1) **AMDEC / FMEA – FMECA**; (2) **arbori de defectare**; (3) **diagrame cauză-efect**.
- Capcană tipică: „arborii de evenimente” = model bazat pe SUCCES; „arborii de defectare” = model bazat pe INSUCCES.

## S6 — Analiza fiabilității bazată pe diagramele de fiabilitate (MLF / MSF)
- **MLF / MSF = Modele Logice / Structurale de Fiabilitate**. ⚠ GRILĂ (sigle)
- Tipuri de diagrame de fiabilitate (4): **SERIE, PARALEL, MIXT, NEDECOMPOZABIL la serie/paralel**.

## S7 — Structura SERIE (Fig. 3.3: a – model logic de fiabilitate; b – graf de fiabilitate)
- Model logic: blocuri 1, 2, …, i, …, n legate în lanț între intrarea I și ieșirea O; graf: arce 1…n succesive între nodurile I și O.
- Relația evenimentului bună funcționare a sistemului S cu evenimentele bună funcționare ale elementelor Ei (i = 1…n): **S = E1 ∩ E2 ∩ … ∩ En** (3.4) — sistemul funcționează doar dacă funcționează TOATE elementele.
- **Relația generală**: **R_S(n) = P(S) = P(E1 ∩ E2 ∩ … ∩ En)** (3.5); R_S(n) = funcția de fiabilitate a sistemului cu structură fiabilistică serie format din n elemente.

## S8 — Structuri serie: defectări independente vs dependente
- **Defectări independente**: **R_S(n) = ∏ P(Ei) = ∏ Ri** (i=1…n) (3.6); Ri = P(Ei) = funcția de fiabilitate a elementului i. ⚠ GRILĂ
- **Defectări dependente**: **R_S(n)d = P(E1)·P(E2/E1)·P(E3/E1E2)·…·P(En/E1E2…En−1)** — intervin **probabilități condiționate**; ex. P(E3/E1E2) = probabilitatea de bună funcționare a elementului 3 evaluată în condițiile influenței funcționării elementelor 1 și 2.
- Evaluarea numerică a acestor probabilități este **dificilă** în practică → de aceea, în mod uzual, se utilizează relația bazată pe **independența defectărilor**. ⚠ GRILĂ
- Consecințe (deduse): la serie R_S ≤ min(Ri) — fiabilitatea sistemului serie este mai mică decât a celui mai slab element; scade cu creșterea lui n. Pentru exponențial: λ_S = Σλi, MTBF_S = 1/Σλi.

## S9 — Nomograme pentru sisteme SERIE (Fig. 3.4)
- „Evaluarea pe cale grafică a fiabilității sistemelor cu structură fiabilistică serie: a – model logic de fiabilitate de tip serie; b – **nomogramă** utilizată pentru evaluarea sistemelor cu această structură”.
- Nomograma are 3 scări: **R(%)** (fiabilitatea unui element; gama A: 50…99,9 %, gama B: 99,9…99,9999 %), **R_S(%)** (fiabilitatea sistemului) și **n** (numărul de elemente, 10⁰…10⁴). **Cheie**: dreapta trasă de pe scara R la scara n intersectează scara R_S (valabil pentru n elemente identice: R_S = Rⁿ).
- Exemplu de verificare (calculat de mine): R = 99,9 %, n = 100 → R_S = 0,999¹⁰⁰ ≈ 90,5 %.

## S10 — „All Our Machines are Made of Parts in Series” (exemplu motor electric – rulmentul de capăt)
- „**Reliability of Assembly = The chance of each Part's success**”: R_Assembly = R_Part4 × R_Part6 × R_Part8 × R_Part1 × R_Part14 × R_Part2 × R_Part14 × R_Part3 × R_Part5 × … × R_PartN (4 shaft journal, 6 shaft seal, 8 lock nut, 1 inner race, 14 lube, 2 roller bearing, 14 lube, 3 outer race, 5 housing bore).
- „This is a **reliability block diagram**. Think of the string of parts as the machine's DNA. If a ‘gene’ is faulty in the DNA then cancer starts and grows to kill the whole body.”
- NOTE: Rn = component reliability = chance of success the part will work right; to maximize Rn specify the conditions that deliver maximum ‘chance of success’ — give every part a risk-free service life.
- Concluzii: (1) pentru ca **motorul** să fie foarte fiabil, fiecare **rulment** trebuie să fie și mai fiabil; (2) pentru ca rulmentul să fie foarte fiabil, fiecare **piesă** a sa trebuie să fie și mai fiabilă; (3) pentru ca fiecare piesă să fie fiabilă, proiectarea și starea ei de funcționare trebuie să fie practic fără risc. ⚠ GRILĂ (ideea: la serie, componentele trebuie să fie mai fiabile decât ansamblul)

## S11 — Structura PARALEL (Fig. 3.5: a – model logic; b – graf de fiabilitate)
- Model logic: blocuri 1, 2, …, i, …, n în paralel între I și O; graf: n arce paralele între I și O.
- Funcția de structură: **S = E1 ∪ E2 ∪ … ∪ Ei ∪ … ∪ En** (sistemul funcționează dacă funcționează CEL PUȚIN un element).
- Analiza cantitativă **nu este la fel de simplă** ca la serie; utilizând **relațiile lui De Morgan** ⚠ GRILĂ se ajunge la o funcție de structură similară cu cea a sistemului serie, dar pentru **evenimentele defectare**: **S̄ = Ē1 ∩ Ē2 ∩ … ∩ Ēn** (3.11).
- ⇒ la paralel este **mai avantajos să se opereze cu probabilitățile de defectare** (nonfiabilitate). ⚠ GRILĂ

## S12 — Relații pentru structura PARALEL
- Relația generală: **F_P(n) = P(S̄) = P(Ē1 ∩ Ē2 ∩ … ∩ Ēn)** (3.12); F_P(n) = **funcția de nonfiabilitate** (probabilitatea de defectare) a sistemului paralel din n elemente.
- **Defectări independente**: **F_P(n) = ∏ P(Ēi) = ∏ Fi** (3.13); Fi = P(Ēi) = funcția de nonfiabilitate a elementului i.
- **R_P(n) = 1 − F_P(n) = 1 − ∏(1 − Ri)** (3.14). ⚠ GRILĂ
- **Defectări dependente**: F_P(n)d = P(Ē1)·P(Ē2/Ē1)·P(Ē3/Ē1Ē2)·…·P(Ēn/Ē1Ē2…Ēn−1).
- Consecință: R_P ≥ max(Ri) — redundanța paralel crește fiabilitatea.

## S13 — Structuri MIXTE (Fig. 3.6 + Tabelul 3.1)
- Fig. 3.6: model logic al unui sistem cu structură mixtă, descompus în subsisteme imbricate (I…VIII): I = B–C serie; II = I ∥ D; III = A serie II; IV = E–F serie; V = G ∥ H; VI = IV serie V; VII = III ∥ VI; VIII = K–L serie; sistem = VII serie VIII.
- **Tabelul 3.1 „Posibilitățile de funcționare ale sistemului”** (combinațiile de elemente care trebuie să fie în bună stare pentru buna funcționare a sistemului = legăturile minimale): **1: A, B, C, K, L; 2: A, D, K, L; 3: E, F, G, K, L; 4: E, F, H, K, L**. ⚠ GRILĂ (4 combinații; K și L apar în toate → sunt în serie)
- Relație (dedusă de mine): R_S = {1 − [1 − R_A(1 − (1 − R_B R_C)(1 − R_D))]·[1 − R_E R_F(1 − (1 − R_G)(1 − R_H))]}·R_K·R_L.

## S14 — Nomograme pentru sisteme mixte / redondante (Fig. 3.7)
- „Evaluarea pe cale grafică a fiabilității sistemelor cu structură redondantă: a – modelul logic al unui sistem cu **redondanță totală de ordinul k**; b – nomogramă utilizată pentru evaluarea fiabilității acestui sistem”.
- Model: **k + 1** ramuri identice în paralel, fiecare = serie de n elemente (1, 2, …, n; 1⁽¹⁾…n⁽¹⁾; …; 1⁽ᵏ⁾…n⁽ᵏ⁾). ⚠ GRILĂ: redondanță de ordinul k ⇒ k+1 ramuri.
- Scări: R_S(%) (fiabilitatea unei ramuri serie), k (1…10), R*_ps(%) (fiabilitatea sistemului redondant). Relație (dedusă): **R*_ps = 1 − (1 − R_S)^(k+1)**, cu R_S = ∏ Ri.

## S15 — Relații de calcul (slide scris de mână) ⚠ GRILĂ
- Notații simplificate: **R(t) → R; F(t) → F**; **F = 1 − R**.
- **Serie** (A, B): **R_{A∩B} = R_A · R_B**.
- **Paralel** (C, D): **F_{C∪D} = F_C · F_D** ⇔ 1 − R_{C∪D} = (1 − R_C)(1 − R_D) ⇔ **R_{C∪D} = R_C + R_D − R_C·R_D**.

## S16 — Structură fiabilistică mixtă — studiu de caz (scris de mână)
- Schemă: IN – **A** – [ ramura de sus: bloc **1** = (B ∥ (C–D serie)) urmat de **L**; ramura de jos: bloc **2** = ((H–I serie) ∥ (J–K serie)) urmat de bloc **3** = ((E–F serie) ∥ G) ] – bloc **4** = (M ∥ N ∥ O ∥ P) – OUT.
- Schema echivalentă: A — [ (1 — L) ∥ (2 — 3) ] — 4.
- Relațiile de pe slide:
  - **R1 = R_B + R_C R_D − R_B R_C R_D**
  - **R2 = R_H R_I + R_J R_K − R_H R_I R_J R_K** (pe slide J e scris „y”)
  - **R3 = R_E R_F + R_G − R_E R_F R_G**
  - **R4a = R_M + R_N − R_M R_N; R4b = R_O + R_P − R_O R_P; R4 = R4a + R4b − R4a·R4b**
- Relația finală (nu e scrisă pe slide; dedusă): **R_S = R_A · [R1R_L + R2R3 − R1R_L·R2R3] · R4**.

## S17 — Structuri fiabilistice NEDECOMPOZABILE (Fig. 3.8)
- Analiza fiabilității sistemelor complexe cu structură **nedecompozabilă la serie-paralel**.
- Fig. 3.8: modelul logic de fiabilitate de tip nedecompozabil al unei **rețele de telecomunicații** (+ graful de fiabilitate): noduri 1 (intrare I), 2 (ieșire O), 3, 4; A: 1→3, B: 3→2, C: 1→4, D: 4→2, **E** între 3 și 4 (bidirecțional) = **cale de interconexiune**; A, C = **căi directe** („structură în punte”).

## S18 — Metodă bazată pe FORMULA PROBABILITĂȚII TOTALE ⚠ GRILĂ
- Dacă E1, …, En formează un **sistem complet de evenimente** cu probabilitățile P(E1)…P(En), probabilitatea unui eveniment S din câmpul de evenimente este: **P(S) = Σ P(Ei)·P(S/Ei)** (3.19).
- Pentru sisteme cu două stări, sistemul complet se reduce la două evenimente: buna funcționare, respectiv defectarea unui element **j**, ales astfel încât să aibă o **poziție „cheie”** în sistem:
  **R(S) = Rj·R(S/j) + (1 − Rj)·R(S/j̄)**,
  Rj = fiabilitatea elementului j; R(S/j) = fiabilitatea sistemului **condiționată de buna funcționare** a lui j; R(S/j̄) = fiabilitatea sistemului **condiționată de defectarea** lui j.

## S19 — Studiu de caz (puntea din Fig. 3.8)
- Datorită poziției sale, se alege **elementul (blocul) E drept „element cheie”**: ⚠ GRILĂ
  **R_NED = R(S) = R_E·P(S/E) + (1 − R_E)·P(S/Ē)**
- E funcționează (E = scurtcircuit, nodurile 3 și 4 se unesc) ⇒ (A∥C) serie (B∥D):
  **P(S/E) = (R_A + R_C − R_A R_C)(R_B + R_D − R_B R_D)**
- E defect (E = întrerupt) ⇒ (A–B) ∥ (C–D):
  **P(S/Ē) = R_A R_B + R_C R_D − R_A R_B R_C R_D**
- La structuri nedecompozabile mai complexe se aplică **de mai multe ori, consecutiv**, formula probabilității totale, până se ajunge la structuri simple serie-paralel. ⚠ GRILĂ
- Verificare numerică (Python, valori alese: R_A=0,9; R_B=0,8; R_C=0,85; R_D=0,95; R_E=0,7): prob. totală = 0,966435 = enumerare exhaustivă = 0,966435 ✔.

## S20 — Metodă bazată pe ENUMERAREA EXHAUSTIVĂ a stărilor sistemului
- Pași: (1) **enumerarea tuturor stărilor posibile** — pentru n elemente cu câte 2 stări (bună funcționare / defectare) rezultă **2ⁿ stări posibile** ⚠ GRILĂ; (2) **selectarea stărilor de bună funcționare** a sistemului și scrierea, pe această bază, a funcției de fiabilitate.
- Pentru Fig. 3.8, **n = 5 ⇒ 2⁵ = 32 stări posibile** (Tabelul 3.2 „Stările sistemului din figura 3.8”, coloane A, B, C, D, E, starea sistemului S; 0/1).
- R_S = sumă de **16 termeni** (stările de bună funcționare): F_AF_BR_CR_DF_E + F_AF_BR_CR_DR_E + F_AR_BR_CF_DR_E + F_AR_BR_CR_DR_E + F_AR_BR_CR_DF_E + R_AR_BF_CF_DF_E + R_AR_BF_CF_DR_E + R_AR_BF_CR_DR_E + R_AR_BF_CR_DF_E + R_AR_BR_CR_DF_E + R_AR_BR_CR_DR_E + R_AR_BR_CF_DR_E + R_AR_BR_CF_DF_E + R_AF_BR_CR_DR_E + R_AF_BR_CR_DF_E + R_AF_BF_CR_DR_E.
- Verificat (Python): exact 16 din 32 stări sunt de bună funcționare, toți cei 16 termeni sunt distincți și corecți ✔.
- Dezavantaj (implicit): numărul de stări crește exponențial (2ⁿ) → laborios pentru n mare.

## S21 — Metode bazate pe mulțimile LEGĂTURILOR MINIMALE (+ Tabelul 3.3)
- Termeni francezi: „**Chemins de succès ou liens minimaux**” (legături minimale) / „**Coupes minimales**” (tăieturi minimale).
- **Legătura (calea) minimală** = legătura în care **nu există o submulțime de elemente a căror funcționare singură să ducă la buna funcționare a sistemului**. ⚠ GRILĂ
- Prin prisma **grafului de fiabilitate**: o legătură este minimală dacă **fiecare nod este parcurs doar o singură dată**. ⚠ GRILĂ
- Graf de formă **poligonală cu n noduri**, cu toate arcele **bidirecționale** (graf complet): numărul m de legături minimale:
  **m = (n − 2)! · Σ_{i=0}^{n−2} 1/i!**
- **Tabelul 3.3**: n = 3 → m = **2** (triunghi); n = 4 → **5** (pătrat cu diagonale); n = 5 → **16**; n = 6 → **65**; n = 7 → **326**; n = 8 → **1957**. ⚠ GRILĂ — verificat cu Python: 2, 5, 16, 65, 326, 1957 ✔.
- Funcția de fiabilitate: **R(S) = P(L1 ∪ L2 ∪ … ∪ Li ∪ … ∪ Lm)** (Li = legăturile minimale).

## S22 — Identificarea legăturilor minimale: ridicarea la putere a MATRICELOR DE CONEXIUNE
- **Matricea de conexiune [C]** = **corespondentul analitic al grafului de fiabilitate**; dimensiune **(n × n)**, n = numărul nodurilor grafului. ⚠ GRILĂ
- Elemente: **c_ij = 0** dacă nu există nicio cale directă de la nodul i la nodul j; **c_ij = X** dacă există o cale directă între i și j (X = evenimentul bună funcționare al căii respective).
- Se demonstrează: **pentru [C]^r, elementul c_ij dă toate căile minime de la i la j de mărime r**. ⚠ GRILĂ
- Într-un graf cu n noduri, cea mai mare cale are mărimea **(n − 1)** ⇒ trebuie calculate [C], [C]², …, [C]^(n−1).
- **Etape**: (a) stabilirea matricei [C] corespunzătoare grafului; (b) calculul [C]², …, [C]^(n−1); (c) determinarea legăturilor minimale = termenii **c_1k** (1 = nodul de intrare, k = nodul de ieșire) ai matricelor [C], [C]², …, [C]^(n−1).

## S23 — Exemplu: matricea de conexiune pentru Fig. 3.8 (noduri 1, 2, 3, 4)
- [C] = [[0, 0, A, C], [0, 0, 0, 0], [0, B, 0, E], [0, D, E, 0]] (rândul 1: A spre 3, C spre 4; rândul 3: B spre 2, E spre 4; rândul 4: D spre 2, E spre 3).
- n = 4 noduri ⇒ se calculează [C]² și [C]³:
  - C² = [[0, **AB + CD**, CE, AE], [0, 0, 0, 0], [0, ED, 0, 0], [0, EB, 0, 0]]
  - C³ = [[0, **CEB + AED**, 0, 0], [0,0,0,0], [0,0,0,0], [0,0,0,0]]
- Nodul 1 = intrare, nodul 2 = ieșire ⇒ termenii c12 ⇒ legături minimale: **AB, CD, CEB, AED** ⚠ GRILĂ (4 legături minimale ale punții). Verificat manual produsul matricelor ✔.
- **Dezavantaj** ⚠ GRILĂ: metoda necesită calculul puterilor unor matrice ⇒ indicată doar pentru **sistemele de mică complexitate** (graf cu puține noduri); devine **laborioasă** pentru sisteme complexe.

## S24 — Metodă bazată pe REDUCEREA SUCCESIVĂ a mărimii matricei de conexiune
- Etape: (a) stabilirea matricei [C] (ca la metoda precedentă); (b) reducerea succesivă a mărimii lui [C] prin **îndepărtarea ultimei linii și a ultimei coloane**, după ce au fost modificați termenii rămași conform relației:
  **C_ij nou = C_ij vechi + C_in · C_nj**
- Procedeul se repetă până se ajunge la o matrice mai simplă (**de obicei 2 × 2**), din care rezultă imediat legăturile minimale. ⚠ GRILĂ

## S25 — Exemplu (reducere succesivă, Fig. 3.8)
- Îndepărtând succesiv nodurile **4**, respectiv **3**:
  - [C]₄ = [[0, CD(4), A + CE(4)], [0, 0, 0], [0, B + ED(4), 0]]
  - [C]₄₃ = [[0, CD(4) + AB(3) + CEB(4,3) + AED(4,3)], [0, 0]]
- Termenul c12 al lui [C]₄₃ evidențiază legăturile minimale: **AB, CD, CEB, AED** (aceleași ca la metoda puterilor).

## S26 — Metode de evaluare a fiabilității pornind de la mulțimea legăturilor minimale (5) ⚠ GRILĂ
1. Metodă bazată pe **dezvoltarea canonică directă**;
2. Metodă bazată pe **utilizarea calculului probabilităților**;
3. Metodă bazată pe utilizarea **diagramelor de tip Karnaugh**;
4. Metodă bazată pe **extracția algebrică a termenilor exclusivi**;
5. Metodă bazată pe **descompunerea grafului de fluență**.

## S27 — Metode bazate pe mulțimile TĂIETURILOR MINIMALE
- **Tăietura** = mulțime de elemente a căror **defectare conduce la defectarea sistemului**, indiferent de starea celorlalte elemente ale acestuia. ⚠ GRILĂ
- **Tăietura minimală** = tăietura în care **nu există o submulțime de elemente a căror defectare singură să ducă la defectarea sistemului**. ⚠ GRILĂ
- În acest caz este mai comodă evaluarea **funcției de nonfiabilitate**: **F_S = P(T1 ∪ T2 ∪ … ∪ Ti ∪ … ∪ Tl)**, T1…Tl = tăieturile minimale.
- Dualitate: legături minimale → R_S (reuniune de legături); tăieturi minimale → F_S (reuniune de tăieturi).
- Pentru puntea din Fig. 3.8 (calculat de mine): tăieturi minimale **{A,C}, {B,D}, {A,D,E}, {B,C,E}**.

## S28 — Legături / tăieturi minimale — studiu de caz (scris de mână)
- Schemă: IN – **A** – nod → sus: (**B–C** serie ∥ **D**) → nod X; jos: **I** → nod Y; **P** între X și Y; din X: (**E–F** ∥ **G–H**) → nod Z; din Y: **J–K** → Z; din Z: (**L** ∥ **M–N** ∥ **O**) → OUT.
- **Legături minimale** scrise pe slide (exemple): **ABCEFL, ADGHMN, AIJKL, AIJKO**.
- **Tăieturi minimale** scrise pe slide: **Ā; B̄D̄Ī; C̄D̄Ī; ĒḠJ̄; F̄H̄K̄; L̄M̄Ō; L̄N̄Ō** (bara = defectare).
- ⚠ Observație (verificat cu Python, enumerare completă): listele de pe slide sunt **doar exemplificative, NU complete**. Toate elementele de pe slide sunt corecte, dar sistemul are **27 legături minimale** (ex. și ADEFL, ADEFO, ABCGHO, ADJKLP, AEFILP …, cea mai lungă ABCJKMNP) și **21 tăieturi minimale**: A; BDI; CDI; {E sau F}×{G sau H}×{J sau K} = 8 tăieturi (EGJ, EGK, EHJ, EHK, FGJ, FGK, FHJ, FHK); LMO; LNO; și 8 tăieturi de ordin 4 care includ P (BDJP, BDKP, CDJP, CDKP, EGIP, EHIP, FGIP, FHIP).
- Singura tăietură de ordin 1 = **A** (element serie = „punct unic de defectare”).

## S29 — RBD: Computer-aided Analysis
- Capturi de ecran: software de analiză a diagramelor bloc de fiabilitate (RBD) — analiza asistată de calculator.

## S30 — METODE APROXIMATIVE pentru analiza fiabilității sistemelor de ÎNALTĂ FIABILITATE
- Analiza cu metode **exacte** devine **foarte laborioasă** la sisteme de mare complexitate.
- La sisteme de **telecomunicații complexe**, formate din elemente de **înaltă fiabilitate (Fi << 1)**, este indicată utilizarea unor **metode aproximative**, dar **eficiente și rapide**, care reduc sensibil volumul de calcule. ⚠ GRILĂ
- **Analogia** dintre modelele structurale de fiabilitate și reprezentările schematice din **teoria rețelelor electrice** → utilizarea a două teoreme: ⚠ GRILĂ
  1. **teorema superpoziției**;
  2. **teoremele de transformare (transfigurare) triunghi ⇔ stea**,
  în scopul deducerii rapide a expresiilor funcțiilor de fiabilitate pentru sisteme complexe cu structură **nedecompozabilă**.
- **Teorema superpoziției** reduce evaluarea fiabilității unui sistem din **n elemente** la **două probleme mai simple**: evaluarea unor sisteme formate din câte **(n − 1) elemente**; procedeul se aplică **iterativ**, oprindu-se când se ajunge la structuri cunoscute (rezultate scrise direct).
- **Transfigurarea triunghi ⇔ stea** permite **transformarea rapidă a structurilor nedecompozabile în structuri serie-paralel**.
- Relațiile aproximative de transfigurare se obțin **punând condiția echivalenței din punct de vedere al fiabilității** între cele două tipuri de conexiuni, când elementele sunt de **înaltă fiabilitate (Fi << 1)**.

## S31 — Transfigurări triunghi – stea (Fig. 3.12) ⚠ GRILĂ (formule)
- Triunghi (laturi 12, 23, 31 între nodurile 1, 2, 3) → **stea** (brațe 1, 2, 3):
  **F1 ≅ F12·F31; F2 ≅ F23·F12; F3 ≅ F31·F23** (brațul spre nodul i = produsul celor două laturi ale triunghiului adiacente nodului i).
- Transfigurarea inversă, **stea → triunghi**:
  **F12 ≅ √(F1F2/F3); F23 ≅ √(F2F3/F1); F31 ≅ √(F3F1/F2)**.
- Verificare (Python): formulele sunt exact inverse una alteia ✔ (F1F2/F3 = F12²).
- Pentru sisteme nedecompozabile cu elemente de înaltă fiabilitate (**în practică este suficient ca Fi < 10⁻²**) ⚠ GRILĂ, erorile datorate relațiilor aproximative de transfigurare, față de metodele exacte, sunt **în general neglijabile**.

## S32 — Exemplu: rețea de telecomunicații tip „scară” (Fig. 3.13 a…g)
- Deoarece Fi << 1, pentru evaluarea fiabilității sistemelor al căror model … se folosește **relația aproximativă pentru MODEL SERIE**: pe slide **F_S = 1 − ∏(1 − Fi) ≅ ∏ Fi**.
  - ⚠ DISCREPANȚĂ: pentru Fi << 1, corect este **F_S ≅ Σ Fi** (suma, nu produsul! ∏Fi este aproximația pentru PARALEL). Verificat: F = 0,01; 0,02; 0,005 → exact 0,03465; ΣF = 0,035; ∏F = 10⁻⁶. Probabil greșeală de tipar pe slide; la grilă: serie → F_S ≈ ΣFi; paralel → F_P = ∏Fi.
- Fig. 3.13: rețea cu laturi F1 (intrare/ieșire), F2 (traverse/„rung”) și F3 (segmente longitudinale); se aplică **transfigurări repetate triunghi ⇄ stea** (a → b → … → g), până la o structură serie: F1², F3² + 2F1F2F3, (F3² + 2F3²F2) repetat, …, F1² + 2F1F2F3.
- Rezultat final (g): **F_NED ≅ 2F1² + nF3² + 4F1F2F3 + 2(n − 1)F3²F2**.
- Verificare (Python, enumerare exactă a rețelei scară cu n segmente F3 pe fiecare linie, F1 = 0,01; F2 = 0,02; F3 = 0,015): n = 1 → exact 4,3672·10⁻⁴ vs aprox. 4,370·10⁻⁴; n = 2 → 6,7050·10⁻⁴ vs 6,710·10⁻⁴; n = 3 → 9,0425·10⁻⁴ vs 9,050·10⁻⁴ ⇒ eroare < 0,1 % ✔ (n = numărul de segmente F3 pe o linie). Interpretare: 2F1² = tăieturile de la intrare/ieșire; nF3² = perechile de segmente F3 paralele; 4F1F2F3 și 2(n−1)F3²F2 = tăieturi de ordin 3.
