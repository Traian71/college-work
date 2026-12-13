# CURS 4 — Estimarea indicatorilor de fiabilitate; legi de repartiție; hârtii probabilistice; fiabilitatea sistemelor; modele de fiabilitate (50 slide-uri)

## S1 — Titlu
- CALITATE și FIABILITATE, Prof. univ. dr. ing. Ioan C. BACIVAROV, Departamentul de Tehnologie Electronică și Fiabilitate, ETTI, UPB; Copyright © ICB – 2025-26; CURS 4.

## S2 — Estimarea indicatorilor de fiabilitate pe baza datelor referitoare la defectări: 2 abordări ⚠ GRILĂ
- **Estimare PARAMETRICĂ** — se determină, **în prima etapă**, **legea de distribuție a timpului de funcționare** ce guvernează procesul de defectare și, pe această bază, se estimează apoi indicatorii de fiabilitate.
- **Estimare NEPARAMETRICĂ** — **nu este necesară determinarea apriorică a legii de distribuție** a timpului de funcționare.
  - Avantaj: **procedură mai simplă**.
  - **Dezavantaj: nu este posibilă extrapolarea indicatorilor de fiabilitate pentru durate de timp diferite de durata încercării**. ⚠ GRILĂ

## S3 — Estimarea parametrică a indicatorilor de fiabilitate: alegerea legii de repartiție
- Există **două direcții** de abordare a stabilirii legii de repartiție a timpului de funcționare până la defectare:
  1. **Prima direcție** — se bazează pe **cunoașterea mecanismelor fizico-chimice ale defectării**, pentru deducerea **pe cale teoretică** a legii de repartiție. Pornind de la ipoteze simplificatoare, au fost deduse astfel legi specifice teoriei fiabilității: **legea Birnbaum-Saunders, legea valorii extreme (Gumbel), legea alfa** etc. ⚠ GRILĂ
  2. **A doua direcție** — alegerea, **pe baza concordanței cu rezultatele experimentale**, a celei mai adecvate legi dintre cele studiate în **statistica matematică**: **normală, lognormală, exponențială, Rayleigh** etc. ⚠ GRILĂ
- **În practică**: o **combinare** a celor două direcții — raționamentele de ordin fizic sunt coroborate cu rezultatele experimentale (încercări de fiabilitate sau exploatare). Pe baza experienței anterioare se adoptă inițial **un grup de legi** de repartiție, din care **se elimină cele ce nu concordă** cu rezultatele experimentale; **alegerea finală** între legile rămase se face **din considerente de ordin fizic**. ⚠ GRILĂ

## S4 — TABELUL 9.2: Expresiile indicatorilor de fiabilitate pentru principalele legi de repartiție a timpului de funcționare fără defectare ⚠ GRILĂ (formule)
Notații: f(t) = densitatea de probabilitate (frecvența defectărilor); F(t) = funcția de repartiție = probabilitatea de defectare (nonfiabilitatea); R(t) = 1 − F(t) = funcția de fiabilitate; z(t) = f(t)/R(t) = **rata (intensitatea) defectărilor**; m = media (MTTF / timpul mediu de bună funcționare); D = σ² = dispersia; t_F = cuantila (timpul până la care se defectează fracțiunea F).

### Legea NORMALĂ (parametri m0 = media, σ0 = abaterea medie pătratică)
- f(t) = [1/(σ0√(2π))] · exp[−½((t − m0)/σ0)²]
- F(t) = Φ((t − m0)/σ0); R(t) = Φ((m0 − t)/σ0)
- z(t) = {[1/(σ0√(2π))]·exp[−½((t − m0)/σ0)²]} / Φ((m0 − t)/σ0)
- m = m0; D = σ0²; t_F = m0 + Φ⁻¹(F)·σ0

### Legea LOG-NORMALĂ (ln t este normal distribuit cu m0, σ0)
- f(t) = [1/(t·σ0√(2π))] · exp[−½((ln t − m0)/σ0)²]
- F(t) = Φ((ln t − m0)/σ0); R(t) = Φ((m0 − ln t)/σ0)
- z(t) = f(t) / Φ((m0 − ln t)/σ0)
- **m = exp(m0 + σ0²/2)** (pe scan exponentul pătrat e greu lizibil; aceasta este forma corectă); **D = exp(2m0 + σ0²)·(exp σ0² − 1)**; t_F = exp[m0 + Φ⁻¹(F)·σ0]

### Legea EXPONENȚIALĂ (parametru λ = rata defectărilor, constantă)
- f(t) = λ·exp(−λt); F(t) = 1 − exp(−λt); **R(t) = exp(−λt)**
- **z(t) = λ = constant** ⚠ GRILĂ
- **m = 1/λ** (MTBF); **D = 1/λ²** (σ = 1/λ = m); **t_F = (1/λ)·ln[1/(1 − F)]**

### Legea WEIBULL (β = parametrul de formă, η = viața caracteristică, γ = parametrul de poziție)
- f(t) = [β(t − γ)^(β−1)/η^β] · exp[−((t − γ)/η)^β]
- F(t) = 1 − exp[−((t − γ)/η)^β]; **R(t) = exp[−((t − γ)/η)^β]**
- **z(t) = β(t − γ)^(β−1)/η^β**
- **m = γ + η·Γ(1/β + 1)**; **D = η²[Γ(2/β + 1) − Γ²(1/β + 1)]**; **t_F = γ + η·[ln(1/(1 − F))]^(1/β)**

### Note de subsol
- * **Φ(x) = ∫_{−∞}^{x} (1/√(2π))·exp(−u²/2) du** — **funcția Laplace**.
- ** **Γ(z) = ∫₀^∞ t^(z−1)·exp(−t) dt** — **funcția Euler de speța 1** (Gamma). ⚠ GRILĂ (pe slide: „speța 1”)
- **α = η^β**, β, γ — parametrii legii Weibull: **α – parametrul de scară; β – parametrul de formă; γ – parametrul de poziție**. ⚠ GRILĂ
- În practică, datorită unor facilități de prelucrare statistică, se utilizează parametrul **η = ᵝ√α (radical de ordinul β din α)**, denumit **viață caracteristică**. ⚠ GRILĂ
- Observații (verificate): exponențiala = Weibull cu β = 1, γ = 0, η = 1/λ; pentru t − γ = η ⇒ F(η) = 1 − e⁻¹ ≈ **63,2 %** (definiția vieții caracteristice). Legea **gamma** NU apare în acest tabel/curs.

## S5 — Variația indicatorilor R(t), f(t) și z(t) pentru principalele legi de repartiție (grafice)
- **Normală** (m0 = 1; σ0 = 0,5; 1; 2): R(t) descrescătoare în formă de S, toate curbele trec prin R = 0,5 la t = m0; f(t) = clopot simetric (mai înalt și îngust pentru σ0 mic; vârf ≈ 0,8 pentru σ0 = 0,5); **z(t) crescătoare** (tipic uzurii) — mai abruptă pentru σ0 mic.
- **Log-normală** (a: σ0 = 1, m0 = 0; b: σ0 = 0,5, m0 = 0; c: σ0 = 0,1, m0 = 0; d: σ0 = 0,5, m0 = 1): f(t) asimetrică (coadă la dreapta); **z(t) crește, atinge un maxim, apoi scade** (ex. a, b, d); pentru σ0 mic (c) crește foarte abrupt.
- **Exponențială**: R(t) = e^(−λt) pornește de la 1; f(t) pornește de la **λ** și scade exponențial; **z(t) = λ = constantă (dreaptă orizontală)**. ⚠ GRILĂ
- **Weibull** (a: α = 0,5, β = 0,5; b: α = 1, β = 0,5; c: α = 1, β = 1; d: α = 1, β = 2): pentru **β < 1 (a, b) z(t) descrescătoare**; **β = 1 (c) z(t) constantă** (= exponențială); **β = 2 (d) z(t) crescătoare liniar** (Rayleigh). ⚠ GRILĂ

## S6 — Distribuția Weibull — larg utilizată în fiabilitate ⚠ GRILĂ
- Fotografia lui **Waloddi Weibull**; grafic „Weibull pdf with 0 < β < 1, β = 1, and β > 1” (curbe pentru β = 0,5; β = 1; β = 3).
- **Distribuția Weibull redusă** (γ = 0): **R(t) = exp(−t^β / α)**.
- Parametrii legii Weibull: **α – parametrul de scară; β – parametrul de formă; γ – parametrul de poziție; η – viața caracteristică** (η = α^(1/β)).
- Forma pdf: β < 1 → f descrescătoare de la ∞; β = 1 → exponențială; β = 3 → clopot (aproape simetric, ~normal pentru β ≈ 3,5).

## S7 — Modelarea ratei defectărilor (curba „cadă de baie” — „Bathtub curve”) ⚠ GRILĂ (foarte probabil)
- Grafic: failure rate λ(t) vs. Time; trei zone: **Burn-in period** (0 … t_burn-in = t_b), **Useful life period** (t_b … t_wear-out = t_w) și **Wear-out period** (după t_w; apare și t_mean life = t_m). În perioada utilă: **λ_useful life = 1/MTBF** (constantă).
- **Perioada 1: defectări infantile** (rată descrescătoare) — modelare prin **legea normală, log-normală, Weibull (β < 1)**.
- **Perioada 2: viață utilă** (rată constantă, defectări aleatoare) — modelare prin **legea exponențială, Weibull (β = 1)**.
- **Perioada 3: defectări de uzură** (rată crescătoare) — modelare prin **legea normală, log-normală, Weibull (β > 1)**.
- Regula de reținut: **β < 1 → infantile; β = 1 → viață utilă (exponențială); β > 1 → uzură**.

## S8 — Testarea legii de distribuție a timpului de funcționare (teoria verificării ipotezelor statistice)
- Modelarea fenomenelor de defectare = **selectarea unei legi de repartiție** și **verificarea adecvării** ei la un anumit produs prin **confruntare cu rezultatele experimentale**.
- Procedeul de verificare se bazează pe **teoria generală a verificării ipotezelor statistice**: se formulează **ipoteza nulă H0** privind natura legii de repartiție a timpului de funcționare, cu **ipoteza alternativă H1** care exclude valabilitatea tipului de lege propus. ⚠ GRILĂ
- Decizia între ipoteze se ia pe baza **concordanței cu rezultatele experimentale**, confruntând **funcția de repartiție teoretică** cu **funcția de repartiție estimată punctual** din datele experimentale.
- Decizia poate fi afectată de **două tipuri de erori**: ⚠ GRILĂ
  - **eroarea de speța I** = **respingerea ipotezei nule când aceasta este adevărată**;
  - **eroarea de speța a II-a** = **acceptarea ipotezei nule când este falsă**.
- Criteriul de decizie se construiește astfel încât **probabilitățile acestor erori să nu depășească anumite valori impuse inițial** (nivel de semnificație).

## S9 — Testarea legii de distribuție: CRITERIUL KOLMOGOROV-SMIRNOV ⚠ GRILĂ
- Criteriul Kolmogorov-Smirnov — presupune **cunoașterea momentelor de defectare ale TUTUROR produselor din eșantion** — este **cel mai utilizat**.
- Momentele {t_i; i = 1, 2, …, n} **ordonate crescător** → se estimează funcția de repartiție (relațiile 9.17). F(t) = funcția de repartiție teoretică a produsului; F̂(t) = estimația ei punctuală.
- **Teorema Kolmogorov-Smirnov**: ecartul maxim **D = sup_t |F(t) − F̂(t)|** dintre funcția de repartiție teoretică și estimația ei este o variabilă aleatoare a cărei lege de repartiție **depinde numai de volumul eșantionului (n), NU și de natura legii de repartiție care se verifică**. ⚠ GRILĂ
- Funcția de repartiție Kolmogorov-Smirnov este **tabelată** → criteriu de decizie dat de **cuantila de ordinul 1 − α** a repartiției K-S: **ipoteza se acceptă dacă ecartul maxim nu depășește valoarea cuantilei**.
- Dacă ipoteza asupra legii de repartiție este adevărată, probabilitatea respingerii ei nu este mai mare decât **riscul de ordinul I (α)**. Modul de formulare a ipotezelor face **deosebit de dificilă evaluarea puterii testului**, respectiv a **riscului de ordinul II (β)** → în aplicațiile curente **valoarea riscului β rămâne necunoscută**. ⚠ GRILĂ

## S10 — Example: Kolmogorov-Smirnov Test
- Se calculează **D_n = max |F_obs(t_i) − F_theory(t_i)|** (n = sample size); **dacă D_n > D_n^crit → fit is poor** (potrivire slabă, se respinge legea).
- Tabel D_crit(n): **n = 5 → 0,5633; n = 10 → 0,4092; n = 20 → 0,2941; n = 50 → 0,1884** (scade cu n, ≈ 1,36/√n pentru n mare).
- Date (n = 10): t_i = **3, 20, 40, 52, 53, 54, 85, 318, 429, 553**; F_i estimat cu rangurile mediane **F_i = (i − 0,3)/(n + 0,4)** (formula Bernard). Recalculat: F_i = 0,0673; 0,1635; 0,2596; 0,3558; 0,4519; 0,5481; 0,6442; 0,7404; 0,8365; 0,9327.
- Rezultat: **Max D_n = 0,218 < D_10,crit = 0,4092 ⇒ „A good fit”** (legea se acceptă). Cod MATLAB: [h,p] = kstest(x,'CDF',test_cdf,'Alpha',0,01).
- Observații (verificare proprie): valorile D_crit din tabel corespund nivelului **α = 0,05** (valorile clasice 0,563 / 0,409 / 0,294 / 0,188), deși comanda MATLAB folosește Alpha = 0,01; graficul e etichetat „n = 20”, dar datele au n = 10; legea teoretică nu e precizată (cu o exponențială cu media 160,7 obțin D ≈ 0,26 < 0,409 — tot „good fit”).

## S11 — Rețele (hârtii) de probabilitate + metodologia grafo-analitică pentru legea Weibull
- Pentru aplicarea comodă a testului K-S se folosesc **rețelele de probabilitate** = sistem de coordonate în care **reprezentarea funcției de repartiție teoretice este LINIARĂ**. ⚠ GRILĂ
- Se reprezintă valorile estimate F̂(t_i) și se trasează, **prin metoda celor mai mici pătrate**, dreapta cea mai apropiată de punctele [t_i, F̂(t_i)] → dreapta = funcția de repartiție teoretică; ecartul maxim se citește ușor din grafic și se compară cu cuantila K-S → decizia de acceptare/respingere. **Tot grafic se pot estima parametrii** funcției de repartiție teoretice (legea devine complet specificată).
- **Metodologia grafo-analitică de verificare a legii Weibull**: funcția de repartiție Weibull se pune, prin transformări simple, sub forma:
  **−ln ln[1/(1 − F)] = −β·ln t + ln α** (9.21) (verificat: din F = 1 − exp(−t^β/α) ✔).
- **Rețeaua de probabilitate Weibull** (Fig. 9.5): unitățile de pe **ordonată** proporționale cu **y = −ln ln 1/(1 − F)**, iar cele de pe **abscisă** proporționale cu **ln t** → funcția de repartiție teoretică apare **liniară**. Exemplu: eșantion de **40 de elemente** (estimație neparametrică a funcției de repartiție); dreapta care aproximează cel mai bine datele = legea de repartiție teoretică.

## S12 — Hârtie probabilistică Weibull
- Grafic „Probability – Weibull” (ordonata: Unreliability F(t) în %, de la 1,00 la 99,00; abscisa: Time t în scară logaritmică 1 … 100; dreapta datelor + construcție grafică pentru estimarea lui β cu scara din partea de sus).
- „**Effect of Weibull Shape Parameter on Probability Plot**”: drepte pentru **β = 0,5; β = 1; β = 3** — **panta dreptei = β** (cu cât β mai mare, cu atât dreapta mai abruptă); toate dreptele se intersectează la **F ≈ 63,2 %** (t = η, viața caracteristică). ⚠ GRILĂ

## S13 — Hârtie probabilistică Weibull (exemplu de citire)
- Ordonata: F(t) = „porcentaje acumulado de fallos” (procent cumulat de defectări), 0,1 … 99,9 %; abscisa: timpul de defectare (t − t0), scară logaritmică; linie orizontală marcată la **63,2 %**.
- Citirea parametrilor: **η = abscisa punctului în care dreapta datelor intersectează nivelul 63,2 %** (aici **η = 2000**); **β = panta**, citită pe scara auxiliară ducând o paralelă la dreapta datelor prin „polul” graficului (aici **β = 1,5**). ⚠ GRILĂ (β > 1 → defectări de uzură)

## S14 — Fig. 9.5 — Rețea de probabilitate Weibull (exemplul din manual)
- Punctele estimate (eșantionul de 40 de elemente), dreapta trasată prin ele și **ecartul maxim E_max = 10 %** marcat pe grafic (se compară cu cuantila K-S); abscisa 100 … 100 000, ordonata 0,1 … 99,9 %; scările auxiliare pentru β/ln.

## S15 — Hârtii (rețele) probabilistice: exponențială, lognormală, normală ⚠ GRILĂ
- **Hârtie probabilistică normală și log-normală**:
  - **Media μ = t_50%** (timpul la care F = 50 %);
  - **Abaterea medie pătratică σ = (t_84% − t_16%) / 2** (t_84% − t_50% = t_50% − t_16% = σ).
- **Exponential Probability Plot**: ordonata **R(t) în scară logaritmică**, abscisa t liniară → dreaptă; **1/λ (MTBF) = timpul la care R = 1/e ≈ 36,8 %** — în exemplu **1/λ = 33**.
- **Lognormal Probability Plot**: ordonata F(t) (Unreliability, scară normală), abscisa **t logaritmic** (100 … 10 000); **Normal Probability Plot**: ordonata F(t), abscisa t liniară (0 … 150); pe ambele sunt marcate μ (la 50 %) și ±σ.

## S16 — Testarea legii: dezavantajele testului K-S; alte teste ⚠ GRILĂ
- **Dezavantaj important al testului Kolmogorov-Smirnov**: presupune o **încercare de fiabilitate EXHAUSTIVĂ**, prelungită **până la defectarea tuturor produselor din eșantion**. Adaptarea la încercări care se încheie înainte de defectarea tuturor elementelor este însă simplă (utilizarea unor **limite speciale**).
- Aceste perfecționări + comoditatea aplicării fac din testul K-S **cel mai popular test de verificare a legii de repartiție în fiabilitate**.
- **Alte metode** analitice și grafice des utilizate: **testul χ² (hi-pătrat), testul binomial, testul duratelor cumulate** etc. ⚠ GRILĂ
- Indiferent de metodă, deoarece **riscul de ordinul II rămâne neprecizat**, **respingerea unei ipoteze este mai semnificativă decât acceptarea** (la respingere, riscul erorii este limitat la valoarea prestabilită α). ⚠ GRILĂ
- De aceea, pentru același eșantion se verifică **mai multe ipoteze**, adoptându-se în final legea care **nu este respinsă** de test.
- Pentru ca o ipoteză falsă să fie respinsă e necesar ca **puterea testului să fie mare** → **volum mare de rezultate experimentale**, greu de realizat practic în fiabilitate. În condiții uzuale se acceptă mai multe ipoteze, iar **alegerea finală se face prin considerente fizice** sau de altă natură, diferite de cele statistice.

## S17–S20 — Fiabilitatea sistemelor (aceleași slide-uri ca C5 S2–S5; vezi detaliile la Cursul 5)
- **S17**: Abordarea **globală** (prelucrarea datelor din încercări de fiabilitate; Y = φ(X)) vs abordarea **structurală** (cea mai des utilizată; permite **optimizarea** sistemelor din punct de vedere al fiabilității; X →U→ Y). ⚠ GRILĂ
- **S18**: Analiza fiabilității sistemelor = fiabilitățile elementelor + structura fiabilistică + solicitările (electrice, mecanice, termice); ipoteze uzuale: **2 stări** și **independența defectărilor** (variante mai realiste: mai multe stări — scurt-circuit, întrerupere, derivă de parametru; defectări interdependente).
- **S19**: Etapele analizei: SISTEM →(modelare funcțională)→ MODEL FUNCȚIONAL →(modelare fiabilistică)→ MODEL DE FIABILITATE →(evaluare, cu date de fiabilitate: normative, baze de date, cataloage, încercări de fiabilitate)→ PARAMETRII DE FIABILITATE AI SISTEMULUI.
- **S20**: **Modele de fiabilitate** ⚠ GRILĂ — bazate pe **succes**: diagrame de fiabilitate (modele structurale/logice), grafuri de fiabilitate, modele Markov/semi-Markov, rețele Petri, arbori de evenimente; bazate pe **defectare (insucces)**: AMDEC/FMEA–FMECA, arbori de defectare, diagrame cauză-efect.

## S21 — 1. MODELE BAZATE PE SUCCES (BUNĂ FUNCȚIONARE) — 1.1 DIAGRAME DE FIABILITATE (RELIABILITY BLOCK DIAGRAM, RBD)
- Exemplul 1: Subsystem A (λ1) — [3 × Subsystem B (λ2) în paralel] — Subsystem C (λ3) — Subsystem D (λ4) → serie cu un bloc redundant paralel (triplu).
- Exemplul 2: (1 ∥ 2) — (3 ∥ 4 ∥ 5) — (6 ∥ 7 ∥ 8 ∥ 9) → structură **serie-paralel** (grupuri paralele legate în serie).
- RBD = model logic: blocurile în **serie** → toate trebuie să funcționeze; blocurile în **paralel** → e suficient unul.

## S22 — RBD real: „Kitchener May Class Frigates — Battle Console Group”
- Grupuri: **Console Group – redundanță 5/8** (5 din 8 console trebuie să funcționeze → structură **k din n**); **Large Display Equipment Group – 1/2** (RGB Video Switch + Large Screen, două ramuri, 1 din 2); Network Hub (Switching Hub); Tactical Computers (PS VME Chassis + Ethernet Mod. redundante + Dual Power PC); I/O PC config #1…#5 (2 Ethernet Mod. în paralel + Single Power PC); File Server Group; DTS Group; I/O Switch Group.
- Fiecare bloc are **FR (failure rate)** și **MTBF = 1/FR**: ex. Ethernet Mod. FR = 2,8·10⁻⁶/h, MTBF ≈ 360 000 h (1/2,8·10⁻⁶ = 357 143 ✔); Dual Power PC FR = 183·10⁻⁶, MTBF 5 451 h ✔; Large Screen FR = 240·10⁻⁶, MTBF 4 166 h ✔; Switching Hub FR = 218·10⁻⁶, MTBF ≈ 4 582 h ✔; Single Power PC FR = 328·10⁻⁶, MTBF 3 040 h ✔.
- „**Effective Group MTBFs, impacted by Redundancy and Repair**”: Console Group MTBF ≈ 46 987 000 h; Large Display Equipment Group MTBF ≈ 7 402 000 h (FR ≈ 135·10⁻⁹); Tactical Computer Group MTBF ≈ 110 452 000 000 h (cifre greu lizibile) → **redundanța + repararea cresc MTBF-ul grupului cu ordine de mărime** față de MTBF-ul blocurilor individuale. ⚠ GRILĂ (ideea)
- Notă pe slide: MTBF-ul consolei se bazează pe date de teren într-un mediu „ground benign”, ajustate la mediul „Naval Sheltered”.

## S23 — Exemplu RBD: DELL PowerVault cu RAID-0 ⚠ GRILĂ
- Sistem DELL PowerVault cu **RAID (Redundant Array of Independent Disks)** cu hard-diskuri (HDD).
- **RAID-0** cu **6 HDD**: din punctul de vedere al RBD, HDD-urile sunt considerate **în SERIE** (striping, fără redundanță):
  **R_RAIDSET = ∏_{i=1}^{6} R_HDDi**; pentru n HDD: **R_RAIDSET = ∏_{i=1}^{n} R_HDDi**.
- Exemplu numeric (al meu): R_HDD = 0,95 ⇒ RAID-0 cu 6 discuri: R = 0,95⁶ ≈ **0,735**.

## S24 — RAID-1: Disk mirroring and duplexing ⚠ GRILĂ
- Discuri în **perechi oglindite** (1∥2), (3∥4), (5∥6) — fiecare pereche = bloc **paralel**; perechile (RAID sets) sunt în **serie** → structură **paralel-serie** (serie de grupuri paralele):
  **R_array = ∏_{i=1}^{# of RAID sets} [1 − (1 − R_HDD1)(1 − R_HDD2)]**.
- Exemplu numeric (al meu): R_HDD = 0,95, 3 seturi ⇒ R = (1 − 0,05²)³ = 0,9975³ ≈ **0,9925** (vs 0,735 la RAID-0 cu aceleași 6 discuri).

## S25 — GRAFURI DE FIABILITATE
- Referință: IEEE Transactions on Reliability, vol. 40, no. 5 — „Estimation of Network Reliability Using Graph Evolution Models”; cap. 3 „Graph destruction and creation processes”: se introduce un timp artificial t și F(t) = mulțimea muchiilor existente la momentul t; procese de evoluție a grafului **G(t) = (V, F(t)), F(t) ⊆ E, t ≥ 0** (V = noduri/vârfuri, E = muchii).
- Imagine: „The Network Continuously Monitors Paths for Degradation & Repairs Itself” — rețea (graf) cu noduri A…V și căi alternative.
- Idee: graful de fiabilitate = noduri + arce (arcele = elementele); sistemul funcționează dacă există cel puțin o cale intrare → ieșire.

## S26 — Exemple de rețele (grafuri)
- Rețea de telecomunicații (OFFICE – SIP – dsmtelecom – TRUNK – CLOUD; noduri Home, International, Main Office, Branch Office, Airport, Hotel).
- „**Z-Wave self-healing mesh network** automatically reroutes a signal around obstacles” (rețea mesh autoreparabilă — redundanța căilor).

## S27 — MODELE MARKOV / SEMI-MARKOV
- Carte „Markov Models and Reliability” (Kevin Brown): diagramă cu State 0…State 3, rate de defectare λ1, λ2, λ3 și rate de reparare μ1 = 1/100, μ2 = 2/1000, μ3 = 20.
- **Modelul cu două stări (Success and failure)** ⚠ GRILĂ: starea **OK (0)** → starea **Fail (1)** cu probabilitatea **λΔt** (λ = rata de defectare); Fail (1) → OK (0) cu probabilitatea **μΔt** (μ = rata de reparare).
- Modelele Markov permit modelarea **reparării** (sisteme reparabile, disponibilitate) — stările sistemului + tranzițiile între ele.
- (Rezultat clasic, nu pe slide: disponibilitatea staționară A = μ/(λ + μ).)

## S28 — Modele Markov — exemple
- Graf cu stări s1…s10 și probabilități de tranziție (p_ij) → suprafață 3D a fiabilității în funcție de p12 și R1.
- „**Markov Model for 2oo3 transmitter logic identifies four states**” (pe slide scris „2003” = **2oo3, 2 din 3**): **P0 – System OK**; **P1 – 1 Fail (Detected)**; **P2 – 1 Fail (Undetected)**; **P3 – System Fail-Danger (Detected)**; **P4 – System Fail-Danger (Undetected)**. Tranziții: P0 → P1 cu **3λ_DD**; P0 → P2 cu **3λ_DU**; P1 → P3 cu 2λ_DD; P1 → P4 cu 2λ_DU; P2 → P3 cu 2λ_DD; P2 → P4 cu 2λ_DU; reparări: P1 → P0 și P3 → P0 cu **μ**; P2 → P0 și P4 → P0 cu **μ_T** (reparare după test periodic — defectele nedetectate se descoperă doar la testare).
- λ_DD = rata defectărilor periculoase detectate; λ_DU = rata defectărilor periculoase nedetectate. „3λ” pentru că oricare din cele 3 traductoare se poate defecta; „2λ” pentru cele 2 rămase.

## S29 — Markov (semi-Markov) — exemple software
- **RAM Commander** — „Markov Diagram Two_engines_two_controllers” (exemplul din **SAE ARP 4761**, p. 131 — Markov Analysis, Markov Chain for the Two Engine Example): sistem cu două motoare (stâng, drept), fiecare cu **2 controlere**; stări notate (nr. controlere bune stânga, dreapta): **1 – (2,2)** toate OK (verde) → 2 – (2,1), 3 – (1,2) → 4 – (1,1), 5 – (2,0), 6 – (0,2) → 7 – (1,0), 8 – (0,1) → **9 – (0,0)** toate controlerele defecte (roșu); fiecare tranziție are rata **0,0001**.
- Sistemul **se defectează** când se pierde funcționalitatea tuturor celor 4 controlere (starea 9); este **degradat funcțional** când unul sau mai multe controlere sunt defecte; poate fi în stare de „**non-dispatch**” (conform reglementărilor) când ambele controlere ale unui motor sunt pierdute (stările galbene și roșie).
- Carte: „Semi-Markov Risk Models for Finance, Insurance and Reliability” (Janssen, Manca, Springer).

## S30 — REȚELE PETRI ⚠ GRILĂ (definiție)
- **O rețea Petri este un graf orientat BIPARTIT, ale cărui noduri sunt LOCURI sau TRANZIȚII. Fiecare arc al acestui graf leagă un LOC și o TRANZIȚIE** (niciodată loc–loc sau tranziție–tranziție).
- Carte: „Petri Nets for Reliability Modeling (in the Fields of Engineering Safety and Dependability)” — Winfrid G. Schneeweiss.

## S31 — Rețele Petri — exemple
- Rețea Petri pentru un sistem hidraulic de turbină eoliană (oil tank, pump, accumulator, main circuit; loose brake, lock, shutdown; „pitch angle reaches 88° / irreversible pitch”; locuri = cercuri, tranziții = bare).
- „Figure 22: Global E-MFG” — rețea cu condiții de tipul (R1=G) AND (R2=B) AND (R4=F) etc.

## S32 — ARBORI DE EVENIMENTE — EVENT TREES (Event Tree Analysis, © Clifton et al.) ⚠ GRILĂ
- Structură: **Initiating Event** (eveniment inițiator) → **Pivotal Events** (evenimente-pivot, cu ramificații YES/NO și probabilități) → **Outcomes** (consecințe) + **Prob** (probabilitatea fiecărei secvențe = produsul probabilităților de pe ramură).
- Exemplu: eveniment inițiator **Dead Battery (P = 0,1)**; pivoți: **Jumper Cables Available** (YES 0,6 / NO 0,4) → **Donor Battery Available** (YES 0,7 / NO 0,3) → **Cables Connected Properly** (YES 0,8 / NO 0,2) → **Donor Battery Starts Car** (YES 0,9 / NO 0,1).
- Rezultate de pe slide: Car is jump started, mission success **0,03024**; Car not started, mission failure **0,0048**; Car not started, possible damage, mission failure **0,0084**; Car not started, mission failure **0,018**; Car not started, mission failure **0,04**.
- Recalculare (Python): 0,1·0,6·0,7·0,8·0,9 = **0,03024 ✔**; 0,1·0,6·0,7·0,2 = **0,0084 ✔**; 0,1·0,6·0,3 = **0,018 ✔**; 0,1·0,4 = **0,04 ✔**; dar 0,1·0,6·0,7·0,8·0,1 = **0,00336**, NU 0,0048 ⚠ DISCREPANȚĂ pe slide (0,0048 ar corespunde omiterii factorului 0,7; cu valoarea corectă suma celor 5 ramuri = 0,1 = P(eveniment inițiator) ✔, cu 0,0048 suma ar fi 0,10144).
- Arborele de evenimente pornește de la **un eveniment inițiator** și urmărește **consecințele** (inductiv, „înainte”), spre deosebire de arborele de defectare (deductiv, de la efect la cauze).

## S33 — MODELE BAZATE PE DEFECTARE: AMDEC / FMEA – FMECA ⚠ GRILĂ (sigle)
- **AMDEC** – Analyse des modes de défaillance, de leurs effets et de leur criticité; **FMEA** – Failure Mode and Effects Analysis; **FMECA** – Failure Mode Effects and Criticality Analysis.
- Ciclul FMEA: **Step 1: Detect a failure mode → Step 2: Severity number (SEV) → Step 3: Probability number (OCCUR) → Step 4: Detection number (DETEC)** → **Risk Priority Number (RPN) = SEV × OCCUR × DETEC** → **Actions + Check** (ciclul se reia). ⚠ GRILĂ: **RPN = S × O × D**.

## S34 — Procesul FMEA la nivel de organizație (11 elemente, 4 etape) ⚠ GRILĂ
- **Planning Stage**: (1) Develop and Execute **FMEA Strategic Plan**; (2) Develop and Execute **FMEA Resource Plan**.
- **Performing FMEAs Stage**: (3) Develop **Generic FMEAs (Optional)** (Xfmea), alimentate din (10) **Test and Field Failures** (bază de date cu defectările din teste și din teren); (4) Develop **Program-Specific FMEAs** (Program A, Program B).
- **Review Stage**: (5) **Management Review**; (6) **FMEA Quality Audits**; (7) **Supplier FMEAs**.
- **Implementation Stage**: (8) **Execute Actions to Reduce/Eliminate Risk**; (9) **Linkage to Other Processes**.
- (11) **Integrated Software Support** — suport software integrat pentru toate etapele.

## S35 — Formular FMEA de proiect cu întrebările-ghid (identic cu C6 S10)
- Coloane: Function of part | Potential Failure Mode | Potential Effect of Failure Mode | **Sev** | Potential Cause(s) of Failure Mode | **Occ** | Current Design Controls | **Det** | **RPN** | Corrective/Preventive Actions | Responsible Party & Date.
- Întrebări: What are the part's basic functions? → What can go wrong re: the basic functions? → What are the effects of that? → **How bad are the effects? (Sev)** → What are the causes? → **How often does it happen? (Occ)** → How can it be prevented or detected? → **How good are these methods at preventing or detecting it? (Det)** → What are the specific actions that can be done about it?

## S36 — Formular FMEA tip PDCA (PLAN – DO – CHECK – ACT) (identic cu C6 S11; detalii acolo)
- PLAN (antet: Potential Failure Mode and Effects Analysis; Leader, Facilitator, Timekeeper, Scribe; Core Team; FMEA Number, Prepared By, FMEA Date Orig./Rev.); DO (funcție → mod de defectare (No Function, Degraded Function over time, Intermittent Function) → efect → **Severity „How bad?”** → cauză → **Occurrence „How often?”** → controale de prevenire/detecție → **Detection „How good is this method at detecting?”** → RPN → acțiuni recomandate → S/O/D/RPN proiectate); CHECK (acțiuni efectiv realizate și noul RPN); ACT („Is the new RPN sufficient, or is further activity required?”).

## S37 — Exemplu FMEA de proces (SigmaXL): „Stock Inventory” ⚠ GRILĂ (calcul RPN)
- Coloane: Row Number | Process Steps or Product Functions | Potential Failure Mode | Potential Effects of Failure | **Severity (1–10)** | Potential Cause(s) of Failure | **Occurrence (1–10)** | Current Controls | **Detection (1–10)** | **Risk Priority Number (RPN)**. ⚠ scalele S, O, D: **1–10**.
- Rânduri (recalculate, toate corecte ✔):
  1. Stock in wrong location → Unable to locate stock; **S = 5**; cauza: correct location is full; **O = 7**; control: stock checked twice a year; **D = 9** → **RPN = 5·7·9 = 315** ✔
  2. Damaged → Insufficient; **S = 7**; cauza: Supplier Defect; **O = 3**; control: Incoming; **D = 8** → **RPN = 168** ✔
  3. Damaged → Insufficient product; **S = 7**; cauza: Handling Error; **O = 5**; control: Standard Operating; **D = 9** → **RPN = 315** ✔

## S38 — FMEA Forms Editor AIAG (4th edition): „Signal cable (complete)” (CC 2042 – system)
- Coloane: Function | Failure Modes | Effects | **S** | **C** (clasificare) | Causes | Preventive Action | **O** | Detection Action | **D** | **RPN** | Recommended Actions.
- Funcție: transport signals from receiver to control unit without loss.
  - Mod „**no signal**” → efect: drive cannot be controlled, **S = 3**: cauze (a) does not protect the conductor from mechanical and chemical influences — O = 7, D = 10 → **RPN = 210** ✔; (b) no or no safe electrical connection between cable and plug — O = 5, D = 10 → **150** ✔; (c) loss of signal level through the interface between cable and plug (preventive: simulation under known application conditions) — O = 5, D = 10 → **150** ✔.
  - Mod „**signal does not represent the input values correctly**” → efect: drive control is out of specification, **S = 9**: cauze: modulation of signal changes during transmission — O = 7, D = 10 → **RPN = 630** ✔; does not isolate conductor electrically against environment — O = 7, D = 10 → **630** ✔; acțiune recomandată: „D: simulation of transmission (favored conditions under current known application conditions)”.
- Observație: **Detection Action = NONE ⇒ D = 10** (cea mai slabă detecție = nota maximă). ⚠ GRILĂ. Colorare: verde = valori mici, galben = medii, roșu = mari.

## S39 — FMEA software: „Financial Account Portal – Account Holder” (Date 10/1/2010; Current Release 4.1, Next 4.2)
- Coloane: # | Process Function (Step) | Potential Failure Modes (Defects) | Potential Failure Effects | **SEV** | **Class** | Potential Causes of Failure | **OCC** | Current Process Controls | **DET** | **RPN** | Recommend Actions | Responsible Person & Target Date | Taken Actions.
- Rânduri (recalculate ✔):
  1. Application Login — login fails when correct credentials are entered → user cannot access account; SEV 8; Class **C**; cauza logic error/database error; OCC 4; control: posts general error msg; DET 1 → **RPN = 32** ✔ (acțiune: send urgent notice to DBA & system administrator; In Process).
  2. idem; Class **N**; cauza external network failure; OCC 5; DET 1 → **RPN = 40** ✔ (Talk to ISP about failover contract; Pending).
  3. Customer logs into another user's account → user can access another's financial information; SEV 10; Class C; cauza logic error (different users can have same PW); OCC 1; control None; DET 10 → **RPN = 100** ✔ (Include scenarios in test plan; In QA).
- **Note – Class** ⚠ GRILĂ: **Controllable (C)** – factor căruia i se poate atribui o setare/valoare specifică (ex. reguli de validare); **Procedures (P)** – set standardizat de activități care duc la pregătirea unui pas (ex. Login); **Noise (N)** – factor căruia NU i se poate atribui o setare/valoare (ex. „Internet goes down”).
- Lecție: un RPN mic (32) poate ascunde o severitate mare (8) → la FMECA se analizează și **criticitatea (S × O)**, nu doar RPN.

## S40 — FMECA (software AutoDCP – Failure Mode Statistics)
- Tabel „Failure Modes Summary” cu Min/Max/Avg pentru **Sev, Occ, Det, SEV × OCC, RPN, Revised RPN** pentru moduri ca Assembled Incorrectly (Sev max 8, SEV×OCC max 35, RPN max 245, Revised RPN max 168), Burn, Damaged Part, Defect not Detected etc.
- ⚠ GRILĂ: **FMECA = FMEA + analiza criticității**; criticitatea se exprimă (în practică) prin **produsul Severitate × Ocurență (S × O)**; RPN = S × O × D; după acțiuni se calculează **RPN revizuit**.

## S41 — FMEA Criticality Matrix (software Relex; baza MIL-HDBK-217 FN2)
- **Matricea de criticitate** = histogramă 3D: pe o axă **probabilitatea de apariție (Occurrence)** în 5 niveluri: **A – Frequent; B – Reasonably Probable; C – Occasional; D – Remote; E – Extremely Unlikely**; pe cealaltă **clasa de severitate (Severity Class)**: **I – Catastrophic; II – Critical; III – Marginal; IV – Minor**; înălțimea = numărul de moduri de defectare din fiecare celulă. ⚠ GRILĂ (clasificarea MIL-STD-1629: 4 clase de severitate I…IV, 5 niveluri de probabilitate A…E)

## S42 — AutoDCP Risk Dashboard
- Grafice: **Risk By Customer** (Honda, Ford, Toyota, John Deere, Caterpillar, GM, Cummins Engine, All plants, ACME), **Detection Controls For Honda** (pie), **Failure Modes For Honda** (Out of specification, Defective Material, Wrong Material, Wrong Count, Incorrect Label, Molding Defect, Damaged Part …), **Causes For Honda** — clasament (Pareto) după riscul total/mediu → prioritizarea acțiunilor.

## S43 — FMEA: 10 pași de analiză (identic cu C6 S13) ⚠ GRILĂ
1. Assign FMEA facilitator and team. 2. Establish FMEA timing and scope. 3. Gather relevant documentation (generic FMEAs, past FMEAs from archive, pre-work). 4. Perform FMEA analysis (according to FMEA standard) up through Recommended Actions. 5. Provide input to DVP&R or Process Control Plan. 6. Review risk and recommended actions with management (per FMEA Strategic Planning). 7. Update FMEA project tracking. 8. Execute recommended actions, and do new risk assessment. 9. Review and approve all critical Supplier FMEAs (per FMEA Quality Objectives). 10. Ensure risk reduced to acceptable level and FMEA is completed „by the book”; then forward to archive.

## S44 — ARBORI DE DEFECTARE – FAULT TREES (exemple; identic cu C6 S15)
- „Subsystem A” = **OR**( OR(1, 2); **AND**(3, 4, 5); OR(6, AND(7, 8)) ) → tăieturi minimale (calculate): {1}, {2}, {6}, {3,4,5}, {7,8}.
- „System Fail” = **OR**( A, B, C, D, **poartă 2/3** (E, F, G), **AND**( OR(H, I, J, K, L), OR(M, N, O, AND(P, Q)) ) ) → poarta **2/3 = „voting gate” (k din n)**: ieșirea apare dacă cel puțin 2 din 3 intrări apar; tăieturi minimale: {A}, {B}, {C}, {D}, {E,F}, {E,G}, {F,G}, și perechi {H…L}×{M, N, O} + triplete {H…L}×{P,Q} (calculat de mine: 4 + 3 + 15 + 5 = 27 tăieturi minimale).
- Capturi software (arbore de defectare pentru un motor de avion).
