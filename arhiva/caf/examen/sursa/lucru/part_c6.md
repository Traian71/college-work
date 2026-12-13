---

# CURS 6 — Securitatea și fiabilitatea sistemelor de mare răspundere funcțională: AMDEC/FMEA/FMECA, arbori de defectare, diagrame cauză-efect, analize de risc (43 slide-uri)

## S1 — Titlu
- CALITATE și FIABILITATE, Prof. univ. dr. ing. Ioan C. BACIVAROV; Copyright © ICB – 2026-27; CURS 6.

## S2 — Studiul securității și fiabilității sistemelor de MARE RĂSPUNDERE FUNCȚIONALĂ — particularități
- Abordările posibile în analiza fiabilității/securității sistemelor complexe se clasifică în: ⚠ GRILĂ
  - abordări **apriori** și **aposteriori**;
  - abordări **directe** și **inverse**.
- **Analiza apriori**: analistul, **pornind de la evenimentele critice** pentru sistemul analizat, caută să identifice **procesele care conduc la aceste evenimente**. Este utilă în **etapa de proiectare**; trebuie să aibă în vedere **experiența dobândită** în analiza altor situații (evenimente critice identice sau asemănătoare). ⚠ GRILĂ
- **Analiza aposteriori**: apare, de obicei, **ca urmare a unui eveniment critic** — în **faza de încercări a seriei zero** sau **în exploatare** — permițând concluzii pentru îmbunătățirea proiectărilor viitoare și pentru viitoarele analize apriorice. ⚠ GRILĂ
- Pentru a fi eficace, analizele aposteriori trebuie conduse astfel încât să devină mijloace eficiente de **detecție precoce a evenimentelor critice**.

## S3 — Abordările DIRECTĂ și INVERSĂ ⚠ GRILĂ (foarte probabil)
- Scop: evidențierea mecanismului și logicii succesiunii evenimentelor procesului de defectare.
- **Directă** = se pleacă **de la CAUZE spre a deduce EFECTELE**; **inversă** = se pornește **de la EFECTE pentru a căuta CAUZELE**.
- În **abordarea directă**: se începe cu stabilirea unei **liste cât mai exhaustive a defectărilor**, apoi pe baza ei se caută efectele; în final efectele sunt **clasificate în funcție de gradul lor de influență asupra securității** (necritice, critice etc.); acțiunile corective se îndreaptă **în primul rând spre defectările cu gradul de criticitate cel mai ridicat**.

## S4 — Format de analiză; metode tipice
- Formatul de analiză recomandabil este **tabelar**, dar poate fi și **grafic**, sub forma **arborilor de evenimente** sau a **arborilor de decizie**.
- **Caracteristică abordării DIRECTE**: metodologia **analizei modurilor de defectare și a consecințelor acestora (AMDEC/FMEA)**. ⚠ GRILĂ
- **Abordarea INVERSĂ**: pornind de la evenimentul (evenimentele) critic(e), **specificate aprioric**, analistul identifică **progresiv evenimentele primare** care pot conduce la apariția evenimentelor critice.
- **Tipică abordării INVERSE**: metoda **arborilor de defectare**, care permite atât evidențierea **mecanismelor intrinseci** ale proceselor de defectare, cât și luarea în considerare a acțiunii unor **factori exteriori** sistemului (**umani, de mediu** etc.). ⚠ GRILĂ
- Rezumat: FMEA/AMDEC = directă (cauză → efect, „bottom-up”); arbore de defectare = inversă (efect → cauză, „top-down”).

## S5 — Metoda analizei modurilor de defectare și a consecințelor acestora (AMDEC/FMEA)
- Presupune **enumerarea exhaustivă a modurilor posibile de defectare ale tuturor componentelor** sistemului precum și evidențierea **consecințelor** acestor defectări **la nivel de componentă, subsistem, sistem**. ⚠ GRILĂ
- Corect condusă, este deosebit de eficientă nu numai în studiile de **securitate și fiabilitate**, ci și în cele de **mentenabilitate și testabilitate**. ⚠ GRILĂ
- Se recomandă un **format tabular** (formatul propus a fost modificat față de cele uzuale, pentru a furniza informații utile atât analizelor de fiabilitate și securitate, cât și procesului de **detecție și localizare a defectărilor**).
- Interes deosebit: completarea cu o **analiză cantitativă a nivelului de criticitate** a defectelor → **estimare cantitativă a riscurilor** aferente diferitelor moduri de defectare (→ FMECA).

## S6 — Succesiunea etapelor metodei AMDEC (Fig. 5.4) ⚠ GRILĂ (6 etape, ordinea)
1. Evidențierea **cerințelor sistemului și condițiilor limită**.
2. **Enumerarea subsistemelor** din sistem și a **componentelor** fiecărui subsistem.
3. Evidențierea **modurilor de defectare** posibile ale fiecărei componente, a **simptomelor de manifestare** a defectărilor și a **metodelor de detecție** a defectărilor ce pot fi utilizate.
4. Evidențierea **efectelor** fiecărui mod de defectare asupra: **componentei în cauză, componentelor vecine, subsistemului, sistemului**.
5. Determinarea **probabilităților** corespunzătoare fiecărui mod de defectare și **estimarea riscurilor** aferente.
6. **Analiza detaliată a fiecărui mod de defectare „critic”** și propunerea de soluții pentru **eliminarea (minimizarea)** efectului modurilor de defectare critice.

## S7 — Tabelul 5.2: Formular pentru analiza modurilor de defectare și a consecințelor acestora
- Antet: SISTEM…, SUBSISTEM…, ECHIPAMENT…, ANALIST…, DATA….
- Coloane (în ordine) ⚠ GRILĂ: **Element | Mod de defectare | Cauza defectării | Simptome de manifestare | Metode de detecție a defectării | Efectele defectării: Locale (incluzând defectările de mod comun) și Asupra sistemului | Probabilitatea corespunzătoare modului de defectare analizat | Gradul de criticitate al defectării | Măsuri pentru reducerea sau contracararea efectelor defectării | Observații**.

## S8 — The History of the FMEA ⚠ GRILĂ (ani)
- **1963 – NASA**; **1965** – aeronautică și zboruri spațiale (aeronautics and space travel); **1975** – inginerie nucleară; **1977** – prezentarea FMEA în industria auto (**Ford**); **1980** – **standardizare în Germania**; **1986** – utilizare în industria auto (în primul rând la furnizori); **1990** – utilizare în diferite ramuri ale industriei; **1996** – dezvoltare ulterioară către **FMEA de sistem**; **1998** – utilizare crescută în industria auto (din '94 la AOAG). Logo-uri: FMEA, **QS 9000**.

## S9 — AMDEC / FMEA – FMECA: definiții + ciclul RPN ⚠ GRILĂ (sigle)
- **AMDEC** – Analyse des Modes de Défaillance, de leurs Effets et de leur Criticité (franceză);
- **FMEA** – Failure Mode and Effects Analysis;
- **FMECA** – Failure Mode Effects and **Criticality** Analysis (FMEA + analiza criticității).
- Ciclul FMEA (4 pași): **Step 1: Detect a failure mode** → **Step 2: Severity number (SEV)** → **Step 3: Probability number (OCCUR)** → **Step 4: Detection number (DETEC)** → **Risk Priority Number (RPN) = SEV × OCCUR × DETEC** → Actions + Check (și se reia).
- ⚠ GRILĂ: **RPN = S · O · D** (Severity · Occurrence · Detection), fiecare notat de obicei **1–10** ⇒ RPN ∈ [1, 1000]. Detecția: notă **mare = detecție slabă** (greu de detectat) — ex. „None” la controale → D = 10.

## S10 — Formular FMEA de proiect (design FMEA) cu întrebările-ghid
- Antet: Subsystem, Design Responsibility, Other Areas Involved, Outside Suppliers Affected (Yes/No), Scheduled Product Release, Team Members, FMEA Dates (Orig., Rev.).
- Coloane: **Function of part | Potential Failure Mode | Potential Effect of Failure Mode | Sev | Potential Cause(s) of Failure Mode | Occ | Current Design Controls | Det | RPN | Corrective/Preventive Actions | Responsible Party & Date**.
- Întrebările asociate coloanelor: What are the part's basic functions? → What can go wrong re: the basic functions? → What are the effects of that? → **How bad** are the effects? (**Sev**) → What are the causes? → **How often** does it happen? (**Occ**) → How can it be prevented or detected? → **How good** are these methods at preventing or detecting it? (**Det**) → What are the specific actions that can be done about it?

## S11 — Formular FMEA tip PDCA (PLAN – DO – CHECK – ACT) (identic cu C4 S36)
- **PLAN**: Potential Failure Mode and Effects Analysis; Type & Item; Leader, Facilitator, Timekeeper, Scribe; Core Team; FMEA Number, Prepared By, FMEA Date (Orig./Rev.).
- **DO**: Design Function or Process Step Outcome → Potential Failure Mode („What can go wrong? No Function, Degraded Function over time, Intermittent Function”) → Potential Effect(s) („What is the Consequence?”) → **Severity** („How Bad?”) → Classification → Potential Cause(s) („What is the Cause?”) → **Occurrence** („How often does it happen?”) → Current Prevention Controls / Current Detection Controls („How can this be Prevented & Detected?”) → **Detection** („How good is this method at Detecting?”) → RPN → Recommended Action („What can be done? Design changes, Process changes, Special controls, Changes to standards and procedures”) → Projected New Severity/Occurrence/Detection/RPN („How will these Recommended changes affect S, O, D and hence RPN? Who is responsible?”) → Responsibility & Target Completion Date.
- **CHECK**: Action Results — Actual Actions Taken & Effective Date („What was Actually done?”), new S, O, D, RPN („What impact did these Actual changes have on S, O, D and hence RPN?”).
- **ACT**: „Is the new RPN sufficient or is further activity required?” / „Based on the impact the Actual changes had on S, O, D, what is the next step?”.

## S12 — Software AutoDCP (statistica modurilor de defectare)
- Captură „Failure Modes Summary”: coloane Sev, Occ, Det (Min/Max/Avg), **SEV × OCC**, **RPN**, **Revised RPN**; exemple de moduri: Assembled Incorrectly, Burn, Damaged Part, Defect not Detected etc. (Ilustrează că se urmăresc și **S×O (criticitate)** și **RPN revizuit** după acțiuni.)

## S13 — FMEA: 10 pași de analiză (Analysis Step) ⚠ GRILĂ (ordinea)
1. Assign FMEA facilitator and team (desemnarea facilitatorului și a echipei).
2. Establish FMEA timing and scope (programare în timp și domeniu).
3. Gather relevant documentation (generic FMEAs if available, past FMEAs from archive, and all other needed pre-work).
4. Perform FMEA analysis (according to FMEA standard) up through Recommended Actions.
5. Provide input to **DVP&R** or **Process Control Plan**.
6. Review risk and recommended actions with management (per FMEA Strategic Planning).
7. Update FMEA project tracking (per FMEA Strategic Planning).
8. Execute recommended actions, and do new risk assessment.
9. Review and approve all critical Supplier FMEAs (per FMEA Quality Objectives).
10. Ensure risk reduced to acceptable level and FMEA is completed „by the book”; then forward to archive.

## S14 — Arborele de defectare: definiție (Fig. 5.5) ⚠ GRILĂ
- Un **arbore de defectare** constituie o **diagramă logică** care stabilește **relația între defectarea critică a sistemului (evenimentul critic)** și **mulțimea evenimentelor (defectărilor) primare**.
- Permite evidențierea **efectului cumulativ** al defectărilor dintr-un sistem: efectul unei mulțimi de evenimente (defectări) primare este „programat” **prin intermediul unor porți logice**, până conduce la **evenimentul nedorit – critic**.
- Fig. 5.5 (reprezentare conceptuală simplificată): **EVENIMENT CRITIC AL SISTEMULUI** (sus) ← **logică booleană complexă realizată prin relații logice de tip ȘI, SAU** ← **EVENIMENTE PRIMARE** 1, 2, …, i, …, n (jos, în cercuri).

## S15 — Metoda arborilor de defectare (Fault-Trees) — exemple grafice
- „Subsystem A” = poartă SAU cu 3 intrări: SAU(1,2); ȘI(3,4,5); SAU(6, ȘI(7,8)). Tăieturi minimale (calculate de mine): {1}, {2}, {3,4,5}, {6}, {7,8}.
- „System Fail” = SAU(A, B, C, D, **poartă 2/3 (vot, „voting gate”)** (E, F, G), ȘI(SAU(H, I, J, K, L), SAU(M, N, O, ȘI(P, Q)))). Poarta **2/3** = ieșirea apare dacă cel puțin 2 din cele 3 intrări apar (structură „k din n”).
- + capturi software (arbore pe motor de avion).

## S16 — Etapele metodei analizei arborilor de defectare ⚠ GRILĂ (4 etape)
1. **Definirea (caracterizarea) sistemului**:
   - analiza de tip **AMDEC** pentru stabilirea tuturor modurilor de defectare;
   - stabilirea **condițiilor limită** ale sistemului;
   - stabilirea **evenimentului critic**.
2. **Construcția arborelui de defectare**.
3. **Evaluarea calitativă și cantitativă** a arborelui de defectare.
4. **Propunere / adoptare măsuri corective** pe baza evaluării.
- (Observație: FTA folosește AMDEC ca etapă premergătoare.)

## S17 — Tabelul 5.3: SIMBOLURI ALE EVENIMENTELOR pentru arborii de defectare ⚠ GRILĂ (foarte probabil)
1. **CERC** — evenimentul **defectare primară (de bază)**; include defectările componentelor ale căror **moduri de defectare și frecvență sunt cunoscute sau pot fi determinate**.
2. **DREPTUNGHI** — eveniment defectare care **rezultă din combinarea (propagarea) evenimentelor primare prin intermediul porților logice** (eveniment intermediar / de ieșire al unei porți; și evenimentul de vârf).
3. **PENTAGON** („casă”) — eveniment defectare care **este de așteptat în mod normal să apară**.
4. **ROMB** — eveniment defectare **care nu este dezvoltat până la cauzele sale** (fie din **lipsa informațiilor necesare**, fie pentru că o astfel de dezvoltare **nu prezintă interes** pentru sistemul analizat).
5. **ELIPSĂ** — **eveniment condițional**; indică orice **condiție sau restricție aplicată unei porți logice**.
6. **ROMB DUBLU** — eveniment defectare care nu a fost dezvoltat până la cauzele sale și care **necesită dezvoltări ulterioare** pentru definitivarea arborelui.
7. **TRIUNGHI** — **transfer**: a – (linie în vârf) transfer **spre** arborele de defectare; b – (linie laterală) transfer **de la** arborele de defectare.

## S18 — Tabelul 5.4: SIMBOLURILE PORȚILOR LOGICE ⚠ GRILĂ (foarte probabil)
1. **Poartă „ȘI”** (semicerc, bază dreaptă) — pentru existența evenimentului de ieșire este necesară **existența tuturor evenimentelor de intrare**.
2. **Poartă „SAU”** (formă de ogivă cu bază curbată) — este necesară existența **a cel puțin unui** eveniment de intrare.
3. **Poartă de INHIBARE (HEXAGON)** — simbolizează **relația cauzală între două evenimente defectare**: defectarea de intrare (**cauză**) va produce direct defectarea de ieșire (**efect**) **dacă este satisfăcută condiția cerută** (numită **condiție de inhibare**, figurată într-o elipsă — „intrare condițională”).
4. **Poartă „ȘI CU PRIORITATE”** — echivalentă porții ȘI, cu excepția faptului că **evenimentele de intrare trebuie să aibă loc într-o anumită ordine prestabilită**.
5. **Poartă „SAU EXCLUSIV”** — pentru apariția evenimentului de ieșire este necesară existența **unuia și numai unuia** dintre evenimentele de intrare.
6. **Poartă de tip special (PĂTRAT)** — pentru evidențierea **oricărei alte combinații** a evenimentelor de intrare; relația intrări–ieșire **se notează în interiorul porții**.
7. **Poartă de ÎNTÂRZIERE** — evenimentul de ieșire apare **doar după un anume timp dat** (dreptunghi „timp de întârziere” deasupra unei elipse).

## S19 — Simboluri FTA în engleză (identic cu C4 S46)
- **Fault Tree Analysis Shapes** (paletă software): AND gate, OR gate, **Inhibit gate (hexagon)**, Priority AND gate, Exclusive OR gate, **Voting gate**, Event (dreptunghi), **Basic event (cerc)**, **Undeveloped event (romb)**, **House event (pentagon)**, **Conditional event (elipsă)**, **Transfer symbol (triunghi)**, Line curve connector, Dynamic connector.
- Tabelul Symbol – Name/Use:
  - ELIPSĂ (cu linie dedesubt) — **Top Event**: designates the unwanted condition under analysis ⚠ (în acest tabel elipsa = top event; în tabelul românesc 5.3 elipsa = eveniment condițional!)
  - DREPTUNGHI — **Fault Event**: designates a lower level fault leading to the top event.
  - CERC — **Basic Event**: an event at the lowest level of interest leading to the top event.
  - ROMB — **Undeveloped Event**: an event leading to the top event which will not be developed further.
  - TRIUNGHI (cu n) — **Transfer Function**: shows the tree is continued on another page; symbol is numbered to show the correct connection.
  - AND Gate — all lower events must happen for the next higher event to happen.
  - OR Gate — any of the lower events will cause the next higher event to happen.
  - **Inhibit Gate** (hexagon + „Condition”) — condition listed must be present for lower event to cause the next higher event; used to show **external conditions (e.g., weather) outside the user's control**.
  - **Ordered AND Gate** — lower events must occur in a specific order to cause the next higher event.
  - **Exclusive OR Gate** — next higher event happens when one, and only one, of the lower events happen.
  - (Other) — any arbitrary symbol may be used to designate other relationships of interest not covered above.

## S20 — Metoda arborilor de defectare — STUDIU DE CAZ (Fig. 5.8, 5.9)
- **Fig. 5.8** — sistemul analizat: circuit serie cu **sursă de alimentare, întrerupător, siguranță fuzibilă, servomotor, rezistor**.
- **Fig. 5.9 — arborele de defectare PRIMAR**: eveniment critic **„Supraîncălzirea servomotorului”** = **SAU**( [cerc] *defectare primară a servomotorului (supraîncălzire)*; [dreptunghi] **„Curent excesiv în servomotor”** = **ȘI**( [dreptunghi] „Curent excesiv în circuit” = **SAU**([cerc] defectare primară a rezistorului (**scurtcircuit**); [cerc] defectare primară a sursei (**supratensiune**)); [dreptunghi] „Defectarea siguranței” ← [cerc] defectare primară a siguranței (nu se întrerupe) ) ).
- Tăieturi minimale (calculate de mine): {servomotor}, {rezistor scurtcircuit, siguranță}, {sursă supratensiune, siguranță}.

## S21 — Fig. 5.10 — arborele de defectare SECUNDAR (același sistem)
- Eveniment critic **„Servomotorul nu funcționează”** = **SAU**(
  - [cerc] defectare primară a servomotorului;
  - [dreptunghi] **„Nu există curent în servomotor”** = **SAU**(
    - „Întrerupător deschis” = SAU([cerc] defectare primară a întrerupătorului; **[ROMB] întrerupător deschis** — eveniment nedezvoltat);
    - [cerc] defectare primară a rezistorului (**întrerupere**);
    - „Circuitul se întrerupe” = SAU( „Întreruperea siguranței” ← **poartă de INHIBARE (hexagon)** cu condiția [elipsă] „**Întreruperea siguranței pentru I > I_adm**” ← „Supracurent în circuit” = SAU([cerc] defectare primară a rezistorului (scurtcircuit); [cerc] defectare primară a sursei (supratensiune)); [cerc] defectare primară a siguranței (întrerupere pentru I < I_adm) );
    - [cerc] defectare primară a sursei ) ).
- ⚠ GRILĂ: exemplu de utilizare a **porții de inhibare** (hexagon) + **elipsă** (condiție) și a **rombului** (eveniment nedezvoltat).

## S22 — Evaluarea CANTITATIVĂ a arborilor de defectare (calcule bazate pe probabilitățile de defectare) ⚠ GRILĂ
- Poartă **ȘI** cu 2 intrări (Fig. 5.11a): **P(1 ∩ 2) = P(1)·P(2)** (5.3) (evenimente independente).
- Poartă **SAU** cu 2 intrări (Fig. 5.11b): **P(1 ∪ 2) = P(1) + P(2) − P(1)·P(2)** (5.5).
- Pentru probabilități de defectare **suficient de mici**: **P(1 ∪ 2) ≅ P(1) + P(2)** (5.6) (aproximația evenimentelor rare).
- Generalizare (n intrări): ȘI → ∏Pi; SAU → 1 − ∏(1 − Pi) ≈ ΣPi.

## S23 — Fig. 5.12 (analiza cantitativă a arborelui din Fig. 5.9) + Tabelul 5.5
- Date: **P(E1) = 5·10⁻⁵**, **P(E2) = 10⁻⁴** → **SAU** → **15·10⁻⁵**; **P(E3) = 5·10⁻⁴** → **ȘI** → 15·10⁻⁵ × 5·10⁻⁴ = **75·10⁻⁹**; **P(E4) = 10⁻⁶** → **SAU** → **P(E_cr) = 10⁻⁶ + 75·10⁻⁹ = 1075·10⁻⁹ ≈ 1,075·10⁻⁶**.
- Recalculat (Python): SAU(E1,E2) exact = 1,49995·10⁻⁴ (aprox. 1,5·10⁻⁴ ✔); ȘI = 7,49975·10⁻⁸; P(E_cr) exact = 1,0749974·10⁻⁶ ✔ (consistent cu slide-ul; exponentul de pe slide este greu lizibil — valoarea corectă este 1075·10⁻⁹).
- **Tabelul 5.5 — Estimații ale probabilităților de apariție a evenimentelor primare** ⚠ GRILĂ:
  - **extrem de improbabilă — 10⁻⁷**
  - **foarte improbabilă — 10⁻⁶**
  - **improbabilă — 10⁻⁵**
  - **puțin probabilă — 10⁻⁴**
  - **relativ probabilă — 10⁻³**
  - **probabilă — 10⁻²**

## S24 — Exemplu: „Audit Failure” (identic cu C4 S45)
- Audit Failure = **OR**(Audit Objective Failure = OR(Objective Unattainable, Objective Incorrect = OR(Objective Ambiguous, Objective Obsolete), Objective Unidentified); Audit Process Failure = OR(**Type I Error** = AND(System Compliance/Suitability Error Doesn't Exist, Error Is Detected), Failure of Audit Process Elements, **Type II Error** = AND(System Compliance/Suitability Error Exists, Error Is Undetected)); Audit Resource Failure = OR(Auditor Failure = OR(Auditor Incompetent, Auditor Unqualified), Failure of Other Resources)).
- Reține: Eroare de tip I = „alarmă falsă” (eroare detectată deși nu există); Eroare de tip II = eroare existentă nedetectată.

## S25 — Fault tree: top-level, input/fault și porți
- „**Or** indicates top-level failure when **one or more** inputs fails”; „**And** indicates input/fault 2 happens only when **all three** next level input faults happen”.
- Exemplu „NO light in room on demand X” = **AND**( NO natural light G1 = **OR**(night time no light B1, heavy cloud cover B2); NO artificial light G2 = **OR**(NO power supply B3, fault in electric circuit B5, light bulb failure B4) ).
- Tăieturi minimale (calculate): {B1,B3}, {B1,B4}, {B1,B5}, {B2,B3}, {B2,B4}, {B2,B5} — 6 tăieturi de ordin 2 (nicio defectare singulară nu produce evenimentul de vârf).

## S26 — „Arbori de defectare” — construcția clasică + exemplu de calcul
- **Pașii de construcție (Figure 1. Fault Tree Analysis)**: 1. Identify fault or failure; 2. Identify potential first-level contributors; 3. Link first-level contributors to fault by logic gates; 4. Identify potential second-level contributors; 5. Link potential second-level contributors to first-level by logic gates; 6. Repeat/levels/continue. Evenimentele de bază = „**Leaf**” (frunze).
- Legenda: AND gate; OR gate; **Fault Event = dreptunghi**; **Basic Event = cerc**; **Undeveloped Event = romb**; **Normal Event = pentagon („casă”)**. ⚠ GRILĂ
- „The Classic Fault Tree Example Calculation Analysis”: **Plant burns down** = **AND**( Combustibles **P(A) = 0,9**; Ignition = **OR**(Smoking **P(B1) = 0,02**; Sparks **P(B2) = 0,06**; Short **P(B3) = 0,03**); Fire out of control **P(C) = 0,2** ).
- Rezultat (nu e pe slide; calculat cu Python): P(Ignition) exact = 1 − 0,98·0,94·0,97 = **0,106436** (aprox. sumă 0,11); **P(top) = 0,9 × 0,106436 × 0,2 = 0,01916** (aprox. 0,9 × 0,11 × 0,2 = 0,0198).

## S27 — Alte exemple
- „Failure of ship propulsion system (Top event)” = OR(Main engine failure GATE1; Transmission equipment failure GATE2 = OR(over wear of gear end face, gear cracking and breaking; sealing oil leakage, fatigue aging failure of rubber sealing; over wear, cracking and breaking of rolling bearing and shafting); Marine shafting failure GATE3; Propeller failure GATE4 ← propeller fracture, corrosion).
- „Root Cause Analysis Showing Symptoms & Problem” (imagine-arbore: simptome = coroana, problemă = trunchi, cauze rădăcină = rădăcinile).

## S28 — „Arbori de defectare – Fault Trees” (2 exemple)
- **Failure of fire protection system** = **OR**( Fire detection system fails = **AND**(Failure of smoke detector sensor ← Smoke Fail; Failure of heat detector sensor ← Heat Fail); Fire suppression system fails = **OR**(No water to sprinkler system ← Pump Fail; Sprinkler nozzles blocked ← Nozzle Fail) ). Tăieturi minimale: {Smoke, Heat}, {Pump}, {Nozzle}.
- **TOP EVENT: No light in the room** = **OR**( All bulbs burnt = **AND**(Lamp 1 burned, Lamp 2 burned); Switch failed; No Voltage at input = **OR**(No V in network, Fuse burned) ). Tăieturi minimale: {Lamp1, Lamp2}, {Switch}, {No V}, {Fuse}.

## S29 — „Bulb Fails” + software Relex (identic cu C4 S48)
- Bulb Fails = OR(No electricity = OR(Power Plant Fails, Power Line Fails = OR(Wind Breaks Line, Tree Breaks Line), Connector Corroded); Glass Broken; Filament Broken = **AND**(Impurities, Vibrations); Vacuum Leak).

## S30 — Fault Tree Analysis — Information Systems Failure (identic cu C4 S49)
- Top „Information Systems failure”, **Q mean = 0,0022** = **OR**( Database failure (Q = 2E-6) = OR(DB engine files absent 1E-6; BD engine registry record is bad 1E-6); Software failure (Q = 0,002) = OR(Software registry records bad 0,001; Required ActiveX not registered 0,001; Installation files bad 3E-5 [romb]); Insufficient Permissions (Q afișat ≈ 0,0425) = **AND**( Plug — Hardware plug system failure = OR(Plug absent 0,03; Plug driver failure 0,008 [romb]; Port failure – printer port or USB port failure 0,0005); License – License file absent 0,004 ) ).
- **Sensitivity Value** (importanța evenimentelor): Software registry records bad și Required ActiveX not registered = **8,69** (cele mai critice, marcate roșu); Plug absent 1,57; License 1,74; Plug driver 1,15; Installation files 1,14; Port 1,01; DB 1 și 1.
- Recalculare (Python): DB = 2·10⁻⁶ ✔; Software = 0,00203 ≈ 0,002 ✔; Plug = 0,0382 (sumă 0,0385); Insufficient Permissions cu poarta ȘI = 0,0385 × 0,004 ≈ **1,5·10⁻⁴**; Top = 2·10⁻⁶ + 0,00203 + 0,00015 ≈ **0,00218 ≈ 0,0022 ✔**.
- ⚠ DISCREPANȚĂ: eticheta „0,0425” de la Insufficient Permissions = 0,0385 + 0,004 (adică calcul de tip SAU), incompatibilă cu poarta ȘI desenată; valoarea de vârf 0,0022 este însă consistentă cu poarta ȘI (cu SAU ar rezulta ≈ 0,044).

## S31 — Fault-Tree Software
- Tutorial Texas Instruments: „FAULT TREE ANALYSIS” (ti.com/lit/an/slva555); captură „FREE Fault Tree Analysis Software”.

## S32 — Computer-aided Fault-Tree Analysis (captură software).

## S33 — ALD Software Suite (Fault-Tree Software)
- **RAM Commander**: reliability prediction (**MIL217, FIDES**, …), reliability & availability analysis, **Reliability Block Diagram**, mission profile, **Markov chains**, spare parts optimization, derating module, stress analysis, maintainability / RCM / MSG3 / ILS, process & design **FMEA**, **FMECA** and testability analysis, **Fault Tree Analysis, Event Tree Analysis**, safety assessment (**SAE ARP 4761**).
- **FavoWeb**: event data management, safety management, **FRACAS** (Failure Reporting, Analysis and Corrective Actions System), multilingual, integration with ERP/PDM, ITAR-compatible user permissions, web-based SOA, PDA / voice failure reporting, alerts, workflow, corrective/preventive actions module, dashboard, text mining / supervised learning.
- **D-LCC**: Life Cycle Cost analysis (LCC), total cost of ownership, cost breakdown structure, product breakdown structure, sensitivity analysis, cost profile analysis.
- **FavoScope**: quality management system (inspections, surveys, cost, training, action items).
- **SPC**: Statistical Process Control — real-time analysis of manufacturing line failures and decision support.

## S34 — METODA DIAGRAMELOR CAUZĂ-EFECT ⚠ GRILĂ
- **Diagrama cauză-efect** = format **grafic** utilizat pentru evidențierea și analiza **modului de apariție a evenimentelor critice** în timpul funcționării unui sistem dat, **ca și a consecințelor acestora**.
- Metoda poate fi considerată o **combinație** a două metode de analiză a securității și fiabilității sistemelor de mare răspundere funcțională: **metoda arborilor de defectare** și **metoda arborilor de decizie**.
  - ⚠ Atenție: în C4 (S50) formularea este „combinație între **arborii de evenimente** și arborii de defectare” — ambele variante apar în curs.
- **Diagrama CAUZĂ** = de fapt un **arbore de defectare** utilizat pentru descrierea **tuturor cauzelor** unui eveniment nedorit (critic).
- **Diagrama EFECT** = reprezentare grafică a **secvențelor posibile de evenimente** în cazul apariției unui eveniment nedorit (critic) în sistem; **asemănătoare ca structură arborilor de decizie**.
- Prin combinarea lor → diagramele cauză-efect, care reliefează **conexiunile logice între cauzele evenimentelor nedorite (critice) și efectele acestora**.

## S35 — Studiu de caz: sistem cu REDONDANȚĂ DE COMUTAȚIE (Fig. 5.15) + Tabelul 5.8
- Fig. 5.15: element **K** (comutator) în serie cu **A** și **B** în paralel, B fiind conectat prin comutare (redondanță „rece”/de comutație: la defectarea lui A, se comută pe B).
- **Tabelul 5.8 — principalele simboluri pentru diagramele cauză-efect** ⚠ GRILĂ:
  - **dreptunghi** — definirea unui **eveniment critic**;
  - **dreptunghi cu căsuțele NU / DA** — evidențierea **evenimentelor mutual exclusive** (ramificație de decizie);
  - **poartă logică ȘI**;
  - **poartă logică SAU**;
  - **hexagon alungit** — descrierea **efectului secvenței de evenimente** generate de evenimentul critic (stări finale: „Defectarea sistemului” / „Buna funcționare a sistemului”);
  - **săgeată** — **direcția propagării** evenimentelor;
  - **triunghi** — **continuarea diagramei**.

## S36 — Fig. 5.16: diagrama cauză-efect a sistemului din Fig. 5.14/5.15 **fără repararea** subsistemelor defecte în timpul misiunii
- Secvență: **Defectarea lui A la momentul t1** → **Acțiunea operatorului** (Nu: probabilitate **P_ō**; Da: **1 − P_ō**) → Nu ⇒ ramura P⁽ᵃ⁾; Da → **Începerea funcționării lui B** (Nu: **Q_B(t1)**; Da: **1 − Q_B(t1)**) → Nu ⇒ P⁽ᵇ⁾; Da → **Funcționarea lui B până la momentul T** (Nu: **F_B(T − t1)**) → Nu ⇒ P⁽ᶜ⁾; Da ⇒ **Buna funcționare a sistemului**.
- P⁽ᵃ⁾, P⁽ᵇ⁾, P⁽ᶜ⁾ se combină prin porți **SAU** ⇒ **P(T)** ⇒ **Defectarea sistemului**.

## S37 — Relații de calcul pentru diagrama cauză-efect ⚠ GRILĂ (structura formulei)
- Ținând seama de structura diagramei: **P(T) = P⁽ᵃ⁾(T) + P⁽ᵇ⁾(T) + P⁽ᶜ⁾(T)**, unde:
  - **P⁽ᵃ⁾(T) = P_ō · F_A(T)** — A se defectează până la T și operatorul NU acționează;
  - **P⁽ᵇ⁾(T) = (1 − P_ō) ∫₀ᵀ f_A(t1) · Q_B(t1) dt1** — operatorul acționează, dar B nu pornește;
  - **P⁽ᶜ⁾(T) = (1 − P_ō) ∫₀ᵀ f_A(t1) · (1 − Q_B(t1)) · F_B(T − t1) dt1** — B pornește, dar se defectează înainte de T.
- Semnificații: P_ō = probabilitatea ca operatorul să NU acționeze (pe slide scris P₀/P_ō); F_A(T) = funcția de repartiție (nonfiabilitatea) lui A; f_A(t1) = densitatea de probabilitate a timpului de defectare a lui A; Q_B(t1) = probabilitatea ca B să nu pornească (să nu înceapă funcționarea) la t1; F_B(T − t1) = probabilitatea ca B să se defecteze în intervalul rămas (T − t1).
- Exemplu numeric (al meu, pentru verificarea formulelor; λ_A = λ_B = 10⁻³ h⁻¹, T = 100 h, P_ō = 0,01, Q_B = 0,02): P⁽ᵃ⁾ = 9,52·10⁻⁴; P⁽ᵇ⁾ = 1,88·10⁻³; P⁽ᶜ⁾ = 4,54·10⁻³; **P(T) = 7,38·10⁻³**; simulare Monte Carlo (4·10⁵ încercări) = 7,45·10⁻³ ✔.

## S38 — Diagrama cauză-efect **cu reparare** (extinderea Fig. 5.16)
- Continuă ramura „Funcționarea lui B până la T – Nu” cu: **„A a fost reparat când B se defectează la t2”** (Da: R_A(t1, t2 − t1); Nu: 1 − R_A(t1, t2 − t1)) → **Acțiunea operatorului** (P_ō / 1 − P_ō) → **Începerea funcționării lui A** (Q_A(t2 − t1) / 1 − Q_A(t2 − t1)) → **Funcționarea lui A până la T** → **„B a fost reparat când A se defectează la t3”** → … (ciclul se repetă).
- Ramurile de defectare P⁽ᵃ⁾…P⁽ᶠ⁾ se combină prin porți SAU ⇒ P(T) ⇒ Defectarea sistemului; ramurile „Da” finale ⇒ Buna funcționare a sistemului (prin poartă SAU). Axa de timp: A se defectează (t1), B se defectează (t2), A se defectează (t3).

## S39 — Risk-Analysis (lanțul Cause → Asset → Reaction → Consequence)
- **Cause**: Deliberate damage (terrorism, vandalism, activism); Accidents (excavation works, car crashes); **Acts of God** (storm, ice rain, earthquake, volcano, flooding); Systemic faults (common cause, coincidence, normal accidents); Asset flaws (wear and tear, ageing, material flaws, construction flaws); Operational errors (switching errors, design errors, parameter setting errors); Changes in physical environment; Changes in institutional environment (norms, requirements, standards, regulation); Changes in requirements (new users, demand growth, flow reversal – distributed generation).
- **Asset**: Transmission (cables, lines, pipes, poles, towers); Transformation (power transformer, pressure regulator); Primary control (switchgear, splitter, grounder, valve); Secondary control (current/voltage transformer, protection relays, SCADA, pressure gauge); Facilities (sites, buildings, fences); Rights (access rights, safety zone, routes, noise contour).
- **Reaction**: Structural (vibration, crack, leakage, get stuck, open failure, closed failure); Loss of control (spontaneous switching, not switching, slow/delayed switching, erroneous signal); Failure during operation (electrocution, explode, burn, choke); Procedural failure (misdemeanor: operating outside permit, norms, guidelines, rules of thumb, practices).
- **Consequence**: Financial; Quality of supply (outage, voltage dip, flicker, asymmetry, harmonics); Safety (casualties, injuries, near misses); Environment (emissions, toxic waste, greenhouse effect, EM radiation, noise); Reputation; Regulation (fines, processes, directives).
- Schema procesului (text mic): Plan & Prepare → **Identify hazards** (hazard identification: PRA – Preliminary Risk Assessment, What-if/checklist, HAZID/ENVID, Bow-tie, **HAZOP**) → risk reduction measures, demonstrate **ALARP** → **Quantify and assess risk** (risk assessment studies: impact, human risk, fire & explosion, gas dispersion etc.) → **SCE analysis** (Safety Critical Systems Analysis: **FMECA**, SIL/LOPA, escape & evacuation, emergency preparedness) → additional risk reduction measures → demonstrate ALARP.

## S40 — Analize de risc: MATRICEA DE RISC ⚠ GRILĂ
- Matrice **5 × 5**: **Likelihood (probabilitate) 1–5 × Consequences (severitate) 1–5**; scorul de risc = **produsul** (1…25): ex. 3 × 4 = 12, 5 × 5 = 25. Zone: **Low Risk** (verde, scoruri mici), **Medium Risk** (galben), **High Risk** (roșu, scoruri mari).
- A doua matrice (Probability × Consequences (Severity)), **legenda**:
  - **High** — implement new process(es) or change baseline plan(s) (implementați procese noi / schimbați planul de bază);
  - **Med** — aggressively manage; consider alternative process (gestionați agresiv, considerați procese alternative);
  - **Low** — **monitor** (monitorizare).

## S41 — Risk Consequences / Impacts — Measures of Consequence(s) (scara de severitate 1–5) ⚠ GRILĂ
- **1 – Insignificant** — no injuries (efecte reversibile minore, cel mult prim ajutor);
- **2 – Minor** — first aid treatment (tratament medical, fără timp pierdut);
- **3 – Moderate** — medical treatment required (efecte severe, reversibile, timp pierdut);
- **4 – Major** — extensive injuries (un deces sau boli ireversibile/invalidante);
- **5 – Catastrophic** — death (decese multiple sau efecte ireversibile semnificative).

## S42–S43 — Master ICSFET (informativ)
- Masterat de cercetare **ICSFET – Ingineria Calității și Siguranței în Funcționare în Electronică și Telecomunicații**: domeniu interdisciplinar — **siguranța în funcționare** (fiabilitate, mentenabilitate, securitate, survivabilitate ș.a.); proiectare pentru calitate și fiabilitate, analize de fiabilitate/securitate, risc și diagnoză, fizica defectelor.
- Site: euroqual.pub.ro; Admitere 2027: înscrieri din aprilie 2027; colocviu de admitere online în mai 2027.
