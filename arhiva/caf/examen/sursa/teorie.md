## 1. Calitatea și laturile ei

### Calitatea

- **Calitatea** = „ansamblul caracteristicilor unui sistem / serviciu care-i conferă aptitudinea de a satisface necesitățile exprimate/implicite.”
- Altă formulare: calitatea evidențiază „**gradul în care un sistem își îndeplinește funcțiunea cerută**”, cu respectarea unor **constrângeri** funcționale, tehnice, tehnologice, socio-economice, ambientale ș.a.
- Constrângerile sunt evidențiate prin **standarde / normative**; respectarea lor este verificată printr-un **proces de certificare**.
- Calitatea contează pentru succesul companiei alături de **performanțele tehnice, cererea pe piață și cost**; beneficiarul judecă **raportul calitate/preț**. Este o problemă **tehnică** (asigurare, control), dar și **managerială, tehnologică, de certificare**.
- Analiza se face pe **întreg ciclul de viață al produsului (CVP)**. **SR ISO/TS 14048:2005** îl definește ca „etape consecutive și intercorelate ale unui sistem / produs, de la achiziția materiilor prime / componentelor până la casarea / eliminarea finală”.

### Laturile calității (schema-cheie)

| Momentul | Latura | Engleză / franceză |
|---|---|---|
| la t = 0 | **Conformitate** (latura **statică**) | conformity / conformité |
| în timp | **Fiabilitate** | reliability / fiabilité |
| în timp | **Mentenabilitate** | maintainability / maintenabilité |
| în timp | **Securitate** | safety, security / sécurité |

- **Fiabilitate + mentenabilitate ⇒ Disponibilitate** (availability).
- Laturile dinamice, în interacțiune ⇒ **Siguranța în funcționare** (dependability / sûreté de fonctionnement).

### Definiții de reținut cuvânt cu cuvânt

- **Conformitatea** = calitatea la momentul **t = 0**, când sistemul este livrat beneficiarului. Este **latura statică** a calității.
- **Fiabilitatea** = „**probabilitatea** ca un sistem (considerat în sens larg: componentă, bloc funcțional/subsistem, echipament) să-și îndeplinească **funcțiunea** pentru care a fost proiectat și realizat, într-o **perioadă de timp prestabilită (durata misiunii)**, funcționând într-un **ansamblu de condiții de utilizare dinainte precizate**.”
- **Mentenabilitatea** = „**aptitudinea** unui echipament/sistem ca în condiții date de utilizare să fie **menținut sau restabilit** în starea de a-și îndeplini funcția impusă (într-un interval de timp prestabilit), atunci când activitățile de mentenanță sunt efectuate în condiții date și utilizând proceduri și mijloace prescrise în **manualul de mentenanță**.”
  - Normativ: **SR CEI 60706:1998 – Ghid de mentenabilitate a echipamentelor**.
- **Mentenanța** = „ansamblul de **activități tehnico-organizatorice** care au ca scop menținerea sau restabilirea unui sistem într-o stare specifică pentru ca acesta să fie în măsură de a asigura funcțiunea cerută.”
  - **EN 13306:2001**: „ansamblul tuturor **acțiunilor tehnice, administrative și de management**, în timpul ciclului de viață al unui echipament/sistem, destinate menținerii sau restabilirii acestuia într-o stare în care să-și poată îndeplini funcția cerută.”
- **Disponibilitatea** = „probabilitatea ca un sistem să-și îndeplinească funcțiunea pentru care a fost proiectat și realizat, funcționând într-un ansamblu de condiții de utilizare dinainte precizate, **la un moment de timp dat**.”
  - Se cuantifică prin **A(t) – funcția de disponibilitate** și **A – coeficientul de disponibilitate**. Este importantă pentru **sistemele/rețelele de telecomunicații**.
  - **R(1000) = 0,99**: funcționare corectă cu probabilitatea 0,99 **în intervalul [0, 1000] h**. **A(1000) = 0,99**: sistem disponibil cu probabilitatea 0,99 **la momentul t = 1000 h**.
- **Securitatea** = **lipsa ieșirilor periculoase**: **safety** – nivel **hardware**; **security** – nivel **software**.
  - **Securitatea cibernetică** = „starea de normalitate rezultată în urma aplicării unui ansamblu de **măsuri proactive și reactive** prin care se asigură **confidențialitatea, integritatea, disponibilitatea, autenticitatea și nonrepudierea** informațiilor în format electronic, a resurselor și serviciilor publice sau private, din spațiul cibernetic.”
- **Survivabilitatea** = „**capacitatea** unui sistem/echipament sau proces de a-și **continua îndeplinirea funcției cerute după evenimente catastrofice** naturale (cutremure, incendii, inundații, catastrofe nucleare, chimice) sau provocate de om (atacuri militare, terorism clasic sau cibernetic etc.).”
- **Reziliența / survivabilitatea infrastructurilor cibernetice** = „capacitatea componentelor infrastructurilor cibernetice de a **rezista unui incident sau atac cibernetic** și de a **reveni la starea de normalitate**.”
- **Siguranța în funcționare** (dependability) = „un **concept integrator** care are în vedere **componentele dinamice ale calității, în interacțiunea acestora**: disponibilitate, fiabilitate, mentenabilitate, survivabilitate ș.a.”
  - Diagrama din curs: Dependability = Security + Availability + Reliability + Safety + Resilience.
  - Alte atribute (laborator): confidențialitate, integritate, autenticitate, responsabilitate (accountability), non-repudiere, robustețe, performabilitate, utilizabilitate.

### Fiabilitate, mentenabilitate și disponibilitate

| Fiabilitate | Mentenabilitate | Disponibilitate |
|---|---|---|
| constantă | scade | scade |
| constantă | crește | crește |
| crește | constantă | crește |
| scade | constantă | scade |

> ⚠ Conformitatea este **latura statică a calității**. Nu e latura dinamică, iar calitatea nu e „latura statică a conformității”; cele două **nu** sunt concepte identice.

> ⚠ Securitatea și siguranța în funcționare **sunt concepte diferite**: **securitatea este o componentă dinamică a siguranței în funcționare**, nu invers.

> ⚠ Fiabilitatea este o probabilitate pe un **interval** [0, t], disponibilitatea **la un moment** t. Mentenabilitatea este o **aptitudine**, mentenanța un **ansamblu de activități**.

## 2. Standardizare, standarde și certificare

### Organisme de standardizare

- Nivel **global**: **ISO** – International Organization for Standardization; **IEC** – International Electrotechnical Commission (în română **CEI**). Nivel **național**: **ASRO** – Asociația de Standardizare din România.
- **ASRO/CT 144 „Dependability – Siguranța în funcționare”** (președinte prof. Ioan Bacivarov) = **standardizarea în domeniul dependabilității** (fiabilitate, mentenabilitate, disponibilitate, mentenanță, sprijin logistic de mentenanță), **pe tot ciclul de viață**.
- **IEC TC 56** = comitetul tehnic IEC pentru **Dependability** (standarde de vocabular, de proces și de sprijin).
- Exemplu: **SR EN 61078 (CEI 61078)**, indice **U 33** – „Tehnici de analiză pentru siguranța în funcționare. **Metoda diagramei de fiabilitate**”, elaborat de CT 144.
  - În titlu: **SR = standard român**; **EN = normă europeană**; **CEI = elaborat de Comitetul Electrotehnic Internațional**.

### Standardizare voluntară și obligatorie

- Standardizarea poate fi **voluntară** (**majoritatea** standardelor) sau **obligatorie** (standarde vizând **sănătatea, securitatea, protecția vieții** ș.a.).
- Respectarea **legilor și reglementărilor este obligatorie** și permite funcționarea pe piață.
- Un **standard național** devine obligatoriu **numai** prin prevederile unei **reglementări tehnice adoptate**. Asta se întâmplă când o cer ordinea publică, protecția vieții, sănătății și securității persoanelor, a mediului sau a consumatorilor.
- **Aplicarea voluntară** = asumarea **pe proprie răspundere** a aplicării standardelor.
- **Globalizarea** se bazează pe: respectarea reglementărilor tehnice, aplicarea voluntară a standardelor și proceduri de evaluare a conformității identice sau compatibile.
- **ISO/PC 329** = comitet de proiect pentru **investigarea accidentelor suferite de consumatori**, în scopul prevenirii reapariției lor.

### Standarde care permit certificarea sistemelor de management

| Standard | Domeniu |
|---|---|
| **SR EN ISO 9000:2015** | SMC – **principii fundamentale și vocabular** |
| **SR EN ISO 9001:2015** | SMC – **cerințe** (după el se **certifică** SMC) |
| **SR EN ISO 9004:2015** | SMC – **linii directoare pentru îmbunătățirea performanțelor** |
| **SR EN ISO 14001:2015** | management de **mediu** – cerințe (ciclul începe cu politica de mediu) |
| **SR ISO 45001:2018** (ex **SR OHSAS 18001:2008**) | **sănătate și securitate ocupațională** – cerințe |
| **SR EN ISO 22000:2015** | **siguranța alimentară** |
| **ISO 26000** | **ghid** de **responsabilitate socială** |
| **SA 8000** | Social Accountability |
| **ISO/IEC 27000** | SMSI – **privire de ansamblu și vocabular** |
| **ISO/IEC 27001** | SMSI – **cerințe** (certificarea SM al securității informației) |
| **ISO/IEC 27002** | **cod de bună practică** pentru managementul securității informației |

- Patru normative de certificare a SM: **ISO 9001** – calitate; **ISO 14001** – mediu; **ISO 45001** – sănătate și securitate ocupațională; **ISO 27001** – securitatea informației.
- **Istoria standardelor SMC**: **1959 – MIL-Q-9858** (DoD SUA) → **1969 – seria NATO AQAP** → **1974 – BS 5179** → **1979 – BS 5750**, propus la ISO → **1987 – ISO 9000** → **1994** – prima revizie → **2000** – **ISO 9002 și 9003 comasate în ISO 9001** → **2008** – ISO 9001:2008 → **septembrie 2015** – ISO 9001:2015.
- **ISO 22000** cere unei organizații din **lanțul alimentar** să demonstreze că **controlează pericolele**, astfel încât alimentul să fie **sigur în momentul consumului uman**.
  - Integrează **HACCP** (Hazard Analysis and Critical Control Points – Analiza Pericolelor și a Punctelor Critice de Control) și etapele **Comisiei Codex Alimentarius**.
- **ISO 26000**: **7 subiecte centrale** (guvernanța organizației, drepturile omului, relațiile de muncă, mediul, loialitatea practicilor, consumatorii, implicarea comunității) și **36 de domenii de acțiune**.
- **Familia ISO/IEC 27000 (SMSI)** permite organizației să construiască un cadru pentru **gestionarea securității activelor informaționale** proprii și să se pregătească pentru o **evaluare independentă**.

### Marcajul CE

- **Marcaj OBLIGATORIU** pentru anumite produse din **Spațiul Economic European (SEE)**.
- Arată conformitatea cu specificațiile **UE** privind **securitatea, siguranța și sănătatea consumatorului și a mediului**.
- **CE = „conformité européenne”** (conformitate europeană). Marcând produsul, **producătorul declară** conformitatea.
- A nu se confunda cu sigla **„China Export”** (litere mai apropiate), aplicată uneori incorect sau ilegal.

### Ciclul PDCA (Roata lui Deming)

- **Managementul calității** urmărește **optimizarea relațiilor cauză–efect**, prin ciclul **P.D.C.A.**:
  - **Plan** – planifică, analizează ce trebuie făcut;
  - **Do** – execută (la scară mică);
  - **Check** – verifică;
  - **Act** – acționează: **îmbunătățire, creștere de calitate**.
- **Ciclul Deming stă la baza implementării tuturor standardelor moderne privind certificarea sistemelor de management.**

### Costurile calității

- **Costul calității bune** = **prevenire** (FMEA, FTA, APQP, instruire, reducerea variației) + **evaluare** (inspecție la intrare, pe flux, finală; calibrare; audit).
- **Costul non-calității** = **defectări interne** (rebut, refacere, retestare, opriri) + **defectări externe** (returnări, garanție, pierderea clienților, reparații la client).
- **Costuri ascunse** („aisbergul”): se vede doar **costul de achiziție**; ascunse sunt mentenanța, operarea, pierderile de producție, mediul, stocurile, dezafectarea, garanția.

> ⚠ **ISO 9001** = **certificarea sistemului de management al calității** unei companii, NU certificarea calității produselor. **ISO 9000** = principii și **vocabular** SMC; la grila „ISO 9000 este utilizat pentru” răspunsul dedus a fost „niciunul dintre celelalte răspunsuri”.

> ⚠ **ISO 27000** = **specificarea terminologiei** pentru SM al securității informației (IT); **ISO 27001** = **certificarea** SM al securității IT; **ISO 27002** = cod de bună practică.

> ⚠ Marcajul CE este **obligatoriu** și îl declară **producătorul**. PDCA stă la baza **tuturor** standardelor de certificare a SM.

## 3. Evoluția calității și personalități

### Aspectele și treptele calității

- Calitatea are în vedere aspectele: **Control** (calitatea sub aspectul **conformității**), **Asigurare**, **Management**, **Certificare**.
- Evoluția calității: **Inspecție (I) ⊂ Controlul calității (QC) ⊂ Asigurarea calității (QA) ⊂ Managementul calității totale (TQM)**.
  - **I**: colectare; sortare, clasificare; acțiuni corective; identificarea surselor de neconformități.
  - **QC**: manualul calității; performanța procesului; autoinspecție; testarea produselor; planificarea de bază a calității; statistică; controlul documentelor.
  - **QA**: sistemul calității; planificarea avansată a calității; costurile calității; **FMEA**; **SPC**.
  - **TQM**: politica de calitate; implicarea furnizorilor, clienților și angajaților; managementul proceselor; măsurarea performanței; lucrul în echipă.
- Altă schemă: **QC** (produse) → **QA** (procese + produse; ex. ISO 9000) → **TQM** (companie + procese + produse).

### Personalități

| Cine | Ani | Ce se reține |
|---|---|---|
| **Walter Shewhart** | 1891–1967 | **creatorul calității moderne (1924)**; **fișele (diagramele) Shewhart** de control pe fluxul de fabricație (linie centrală, UCL, LCL) |
| **Dodge și Romig** | anii '40 | **planuri de control de recepție** (sondaj simplu și dublu) |
| **MIL-STD-105** | anii '50 | standard al apărării SUA: tabele de **eșantionare prin atribute** (pe baza lui Shewhart, Dodge, Romig) |
| **Armand Feigenbaum** | n. 1922 | **Controlul Total al Calității (TQC)**, anii '50 |
| **W. Edwards Deming** | 1900–1993 | **ciclul PDCA (Roata lui Deming)** |
| **Joseph M. Juran** | 1904–2008 | **calitician american de origine română**; **trilogia Juran**; Premiul Român pentru Calitate J. M. Juran |
| **Kaoru Ishikawa** | 1915–1989 | **diagrama Ishikawa = „fishbone” (os de pește) = diagrama cauză–efect** (cauzele → efectul, în „capul peștelui”) |
| **Philip Crosby** | 1926–2001 | conceptul **„Zero defecte”** |
| **Genichi Taguchi** | 1924–2012 | guru japonez al calității |
| **JUSE** (Japonia) | – | **metoda demeritelor** |

- **Trilogia Juran**: **planificarea calității → controlul calității (în timpul operațiilor) → îmbunătățirea calității**. Costul non-calității apare ca **pierdere cronică**.
- **Premiul Juran** se bazează pe **modelul EFQM** (European Foundation for Quality Management):
  - **factori determinanți (50%)**: leadership 10%, personal 9%, politică și strategie 8%, resurse 9%, **procese 14%**;
  - **rezultate (50%)**: satisfacția personalului 9%, **satisfacția clienților 20%** (ponderea maximă), integrarea în colectivitate 6%, rezultate operaționale 15%.

### Abordări notabile ale controlului calității

| Abordare | Anul | Descriere |
|---|---|---|
| **SQC** – Statistical Quality Control | **anii 1940** | metode statistice: **fișe de control** și **eșantionare de acceptare** |
| **TQC** – Total Quality Control | **1956** | **Feigenbaum**; implică și alte departamente decât producția |
| **SPC** – Statistical Process Control | **anii 1960** | **fișe de control** pentru monitorizarea unui proces, cu feedback la operatori |
| **CWQC** – Company-Wide Quality Control | **1968** | TQC „în stil japonez” |
| **TQM** – Total Quality Management | **1985** | originar în **Departamentul Apărării al SUA (DoD)** |
| **Six Sigma (6σ)** | **1986** | SQC aplicat strategiei de business; **Motorola** |

- **Six Sigma** derivă din **controlul prin măsurare**. La distribuția normală: **μ ± 1σ = 68,27%**; **μ ± 2σ = 95,45%**; **μ ± 3σ = 99,73%**.

> ⚠ **Shewhart** = fișe de control (1924); **Dodge și Romig** = planuri de recepție (anii '40); **Deming** = PDCA; **Feigenbaum** = TQC (1956); **TQM** = DoD (1985); **Six Sigma** = Motorola (1986); **CWQC** = 1968; **Crosby** = Zero defecte; **Juran** = trilogia, origine română.

> ⚠ Diagrama **Ishikawa** (fishbone) nu este același lucru cu **diagrama cauză-efect** din analiza securității (capitolul 11), care combină arborii de evenimente cu arborii de defectare.

## 4. Controlul calității și controlul statistic de recepție

### Clasificarea controlului calității

| Criteriu | Tipuri |
|---|---|
| mărimea părții de lot controlate | **control 100%** / **control prin sondaj (eșantionare)** |
| modul înregistrării rezultatelor | **prin atribute** (decizie dihotomică **go / no go**) / **prin măsurare** |
| momentul efectuării | **de recepție** (inițial, respectiv final) / **pe fluxul de fabricație** |
| efectul asupra produselor | **distructiv** / **nedistructiv** (termografie IR, raze X) |
| gradul de severitate (laborator) | **normal / sever / redus** |

- Notații: **N** – volumul lotului; **D** – defectele din lot; **p_lot** – proporția de defecte din lot (necunoscută); **n** – volumul eșantionului; **d** – defectele din eșantion. Eșantionul se extrage **aleator**, iar din p_eșant se **estimează** p_lot.
- **Controlul prin atribute** se folosește când caracteristicile **nu sunt măsurabile** sau când e suficientă încadrarea în **limitele de toleranță**.
- **Conformitatea produsului** = capacitatea produsului de a-și încadra **vectorul performanțelor y** în interiorul **domeniului de acceptare Δ** (stabilit din toleranțe).
- **Controlul calității este parte componentă a unui sistem global de asigurare a calității** (IQC – Incoming, IPQC – In-Process Quality Control, OQA – Out-going Quality Assurance). După control se face **investigarea și înregistrarea defectărilor**, ca **feedback** pentru fabricațiile viitoare.

### Ipoteze, erori, riscuri

- Controlul statistic se formalizează prin **teoria verificării ipotezelor statistice**.
  - Pentru indicatorul de conformitate θ se formulează **ipoteza nulă H0** (θ ∈ D_A) și **ipoteza alternativă H1** (θ ∈ D_R).
  - Dacă datele **x ∈ Δ_A, se acceptă H0**; dacă **x ∈ Δ_R, se respinge H0**.
  - Dacă Δ_A ∪ Δ_R nu acoperă tot spațiul, **e posibil să nu se ia nicio decizie, iar eșantionul trebuie mărit**.
- **Eroarea de ordinul I** = **respingerea ipotezei H0 când ea este adevărată**. **Eroarea de ordinul II** = **acceptarea ipotezei H0 când ea este falsă**.
- Probabilitățile lor sunt **riscurile** α și β. Din α și β impuse se calculează **criteriul de decizie** și **volumul eșantionului**.
- **α = riscul producătorului** = probabilitatea **respingerii unui lot bun**. **β = riscul beneficiarului** = probabilitatea **acceptării unui lot necorespunzător**. Valori tipice: **α = 5%, β = 10%**.

### Planul de control atributiv

- Un **plan de control de recepție** are două elemente: **volumul eșantionului n** și **criteriul de acceptare**. Rezultatul este **numărul de defective d** (0 ≤ d ≤ n).
- **Plan simplu**:
  - acceptare dacă **d ≤ A** (numărul de acceptare = maximul de defecte pentru care lotul se acceptă);
  - respingere dacă **d ≥ R** (numărul de respingere = minimul de defecte la care lotul se respinge);
  - **R = A + 1**;
  - **α = P(d ≥ R | p = p1)**; **β = P(d ≤ A | p = p2)**.
- d este o **variabilă aleatoare discretă** (analogia urnei cu bile negre și albe):
  - fără repunere (cazul general): **distribuția hipergeometrică**, P(d) = C(D,d)·C(N−D, n−d)/C(N,n);
  - cu repunere (extragere **bernoulliană**): **distribuția binomială**, P(d) = C(n,d)·p^d·(1 − p)^(n−d).

### Caracteristica operativă (CO) și AOQ

- **CO** = curba **Pa = f(p)**: variația **probabilității de acceptare** a lotului în funcție de **proporția de defecte** din lot. Evidențiază **capacitatea de discriminare** a planului.
- Pentru planul simplu: **Pa(p) = Σ de la d = 0 la A din P(d | p)**.
- Zonele și punctele curbei:
  - **[0, p1] = zona de acceptare**; **[p2, 100%] = zona de respingere**; între ele – **zona de risc (de indiferență)**;
  - **p1 = AQL** (nivel de calitate acceptabil, „fracțiune defectivă acceptată”): **Pa = 1 − α**;
  - **p2 = LQ** (calitate limită, „fracțiune defectivă tolerată”, LTPD): nivelul de la care **cumpărătorul nu mai acceptă lotul**; **Pa = β**;
  - **p0** („fracțiune defectivă probabilă”): **Pa = 0,5**.
- **CO ideală = control 100%**: o treaptă (Pa = 1 sub p0, 0 peste). CO reală este o curbă în S descrescătoare.
- CO este **cu atât mai abruptă cu cât controlul este mai sever**.
- **AOQ – calitatea medie la ieșire** = **proporția medie de defective a loturilor recepționate**, la controlul unei succesiuni de loturi: **AOQ = p · Pa(p)**.
- **Proiectarea unui plan de control prin sondaj la recepție, atributiv**, are în vedere: **tipul sondajului; N – mărimea lotului; riscurile α și β; AQL și LQ**.

### AQL în funcție de tipul defectelor

| Tip de defect | Descriere | AQL |
|---|---|---|
| **critic** | efecte grave asupra sistemului, sistemelor cu care interacționează, mediului sau factorilor umani | **0,1 (0,01) … 0,4%** |
| **major** | reduce **semnificativ** utilizarea | **0,4 … 1%** |
| **minor tip A** | reduce **puțin** utilizarea | **1,5 … 4%** |
| **minor tip B** | privește **aspectul estetic**, nu funcționalitatea | **4 … 10%** |

- **Defectele critice – mai ales cele de electro-securitate – NU sunt acceptate.**
- **Metoda demeritelor** (organismul japonez **JUSE**): fiecare categorie de defecte primește **un număr**, iar decizia se ia după încadrarea între anumite limite.

### Tipuri de sondaj

- **Simplu**: un eșantion de n produse, cu d defecte. **d ≤ A** → lotul se acceptă; **d ≥ R** → lotul se respinge.
- **Dublu**:
  - primul eșantion n1, cu d1 defecte: d1 ≤ A1 → acceptare; d1 ≥ R1 → respingere;
  - dacă **A1 < d1 < R1**, se extrage al doilea eșantion n2 și se calculează **d = d1 + d2**: d ≤ A2 → acceptare; d ≥ R2 → respingere;
  - la ultima etapă **R2 = A2 + 1**, pentru că decizia este obligatorie.
- **Multiplu**: plan dublu repetat până la **cel mult 7 eșantioane**. Defectele **se cumulează** cu cele din eșantioanele anterioare.
- **Secvențial**: **mărimea eșantionului NU este stabilită apriori**. Decizia se ia după poziția punctului **(n, d)** față de două drepte paralele.
  - Acceptare: **d ≤ −h1 + s·n**. Respingere: **d ≥ h2 + s·n**. Între drepte este **zona de indecizie**, unde se continuă extragerea.
  - Cu G = lg(p2/p1) + lg[(1 − p1)/(1 − p2)]: **−h1 = lg[β/(1 − α)]/G**; **h2 = lg[(1 − β)/α]/G**; **s = lg[(1 − p1)/(1 − p2)]/G**.

### Standarde de control statistic

| Standard | Utilizare |
|---|---|
| **MIL-STD-105E** = ANSI/ASQ Z1.4 = **ISO 2859** = BS 6001 (în România **STAS 3160-84**, azi SR ISO 2859) | control statistic **la recepție prin atribute** |
| **MIL-STD-414** = **ISO 3951** = BS 6002 | control statistic **prin măsurare** |
| **MIL-STD-1235C** | control statistic **secvențial** (producție continuă) |

- **MIL-STD-105E (1989)** a înlocuit MIL-STD-105D (1963). Până în 2000 se foloseau **rigle de calcul**; azi, calculatorul.

### Proiectarea planului cu MIL-STD-105E / ISO 2859

- **Intrări**:
  - **N** – volumul lotului;
  - **Nc** – **nivelul de control** (gradul de severitate), care definește, în funcție de N, o **literă de cod**;
  - **AQL**;
  - în plus, **tipul sondajului** și **severitatea** (normal / sever / redus).
- **Ieșiri**: **n** (volumul eșantionului), **A** (numerele de acceptare), **R** (numerele de respingere).
- **Nivelul de control** se stabilește **de comun acord de producător și beneficiar**; uzual **Nc = II**. Există **7 niveluri de control: 3 generale (I, II, III) și 4 speciale (S1–S4)**.

| N | S-1 | S-2 | S-3 | S-4 | I | II | III |
|---|---|---|---|---|---|---|---|
| 2–8 | A | A | A | A | A | A | B |
| 9–15 | A | A | A | A | A | B | C |
| 16–25 | A | A | B | B | B | C | D |
| 26–50 | A | B | B | C | C | D | E |
| 51–90 | B | B | C | C | C | E | F |
| 91–150 | B | B | C | D | D | F | G |
| 151–280 | B | C | D | E | E | G | H |
| 281–500 | B | C | D | E | F | H | J |
| 501–1200 | C | C | E | F | G | J | K |
| 1201–3200 | C | D | E | G | H | K | L |
| 3201–10000 | C | D | F | G | J | L | M |
| 10001–35000 | C | D | F | H | K | M | N |
| 35001–150000 | D | E | G | J | L | N | P |
| 150001–500000 | D | E | G | J | M | P | Q |
| peste 500001 | D | E | H | K | N | Q | R |

- Volumul eșantionului după litera de cod (plan simplu): A = 2, B = 3, C = 5, D = 8, E = 13, F = 20, G = 32, H = 50, J = 80, K = 125, L = 200, M = 315, N = 500, P = 800, Q = 1250, R = 2000.
- Exemplul din curs: litera **N → n = 500**; la AQL = 1,0% rezultă **A = 10, R = 11**. Dacă în tabel apare o săgeată, se folosește primul plan de sub (deasupra) săgeții.

### Severitatea controlului și regulile de trecere

- **Normal**: când **nu există temeri** asupra calității.
- **Sever**: când există **motive serioase de suspiciune**; diferă de cel normal prin **micșorarea lui A și R**.
- **Redus**: când există **garanții anterioare** asupra calității.

| Trecere | Condiție |
|---|---|
| normal → sever | **2 loturi din 5** loturi succesive **respinse la prima prezentare** |
| sever → normal | **5 loturi consecutive acceptate** |
| 10 loturi consecutive pe sever | se întrerupe inspecția de recepție (MIL-STD-105E) |
| normal → redus | **ultimele 10 loturi acceptate**, iar totalul defectelor din eșantioanele lor nu depășește valoarea din standard (plus producție constantă și aprobarea autorității) |
| redus → normal | **un lot respins**, producție neregulată sau un lot nici acceptat, nici respins |

### Lucrarea 1 – Controlul statistic de recepție (MIL-STD-105E)

Controlul de recepție prin atribute după MIL-STD-105E / STAS 3160-84. Pentru un lot N s-a aflat litera de cod (Nc = II), apoi planurile simplu, dublu și multiplu pentru AQL = 0,15; 0,65; 2,5; 10% (cele 4 tipuri de defecte), la severitate normală. Exemplu: N = 5000 → litera L; plan simplu n = 200, A = 3, R = 4 la AQL 0,65%. S-au comparat controlul normal și cel sever (la sever, A și R scad) și s-au trasat curbele CO. Controlul prin atribute e mai ieftin, dar dă mai puțină informație decât cel prin măsurare.

> ⚠ Controlul prin atribute presupune **doar o decizie binară** („corespunzător” / „necorespunzător”). Nu implică nici control 100%, nici eșantionare.

> ⚠ MIL-STD-105 / ISO 2859 = **control statistic al calității la recepție prin atribute** (nu prin măsurare, nu pe flux), cu **7 niveluri de control: 3 generale + 4 speciale**. Date de intrare: **N, Nc, AQL, tipul sondajului (și severitatea)**; n, A, R rezultă din tabele (nu se dau n, α sau β).

> ⚠ La grile, **implozia tubului cinescop = defect critic, AQL 0,1…0,4%**. La **„lipsa imaginii”**, cheia Moodle validată de mai multe ori a fost tot **„defect critic, AQL 0,1…0,4%”**, deși după tabel ar fi defect major (0,4…1%; în variante apare „0,4…1,5%”).

> ⚠ CO = probabilitatea de **acceptare** (nu de respingere) în funcție de proporția de defecte; este **mai abruptă la control mai sever**. AQL ↔ Pa = 1 − α; LQ ↔ Pa = β.

## 5. Fiabilitatea: istoric, tipuri, defectare, studiu de fiabilitate, factori de mediu

### Istoric în lume

- **1816** – poetul **Samuel T. Coleridge** introduce termenul **„reliability”** („to be reliable” = a fi de încredere).
- **Al Doilea Război Mondial (1939–1945)** – primele **cercetări sistematice** de fiabilitate. **Anii '50** – fiabilitatea devine **disciplină**.
- **Războiul din Coreea** a scos la iveală probleme de fiabilitate și mentenabilitate ale echipamentelor militare:
  - **1952 – AGREE** (Advisory Group on Reliability of Electronic Equipment);
  - **1957 – raportul AGREE** „Reliability Factors for Ground Electronic Equipment” = **data de naștere a ingineriei fiabilității**, punctul de plecare al seriei Military Handbooks.
- **1955 – RADC** (Rome Air Development Center) – cercetări militare de fiabilitate.
- **MIL-STD-781 – Reliability Testing** (încercări de fiabilitate); **MIL-HDBK-217 – Reliability Prediction** (predicția fiabilității).
- Extinderea cercetărilor: **înainte de 1960 – militar**; **după 1960 – profesional**; **după 1965 – grand public**; **mentenabilitate – după 1965**; **securitate – după 1970**.
- Domenii de cercetare:
  - **fiabilitate hardware**;
  - **fiabilitate software – după 1970**;
  - **sisteme tolerante la defectări – după 1971**;
  - **sisteme de mare răspundere funcțională** (FMEA, arbori de defectare) – **după 1975**;
  - **fiabilitate umană – după 1980**.
- Organizații: **IEEE Reliability Society**, revista **IEEE Transactions on Reliability**, simpozionul **RAMS** (Reliability and Maintainability Symposium). Standardizare: **IEC TC 56**.

### Fiabilitatea în România

- **Sfârșitul anilor '60**: primele articole, după modelul literaturii **ruse**.
  - **Prof. Vasile Cătuneanu** – fiabilitatea **echipamentelor electronice**;
  - **prof. Vasile Nițu** – fiabilitatea **echipamentelor energetice**.
- **Avântul de după 1970** (universități, cercetare și industrie, legislație, standarde, publicații, conferințe) a creat o **„cultură a fiabilității”**.
- **1971** – se înființează **Catedra „Tehnologie electronică și fiabilitate”** a Institutului Politehnic București (șef **Vasile Cătuneanu**). Noile domenii au fost:
  - **Ioan Bacivarov** – sisteme de mare răspundere funcțională, telecomunicații, software, securitate/risc;
  - **Angelica Bacivarov** – toleranța la defectări, testare și diagnoză, fiabilitate umană;
  - **Adrian Mihalache** – teoria incertitudinii.
  - Rezultatul este **„Școala românească de fiabilitate”**.
- Prof. Ioan C. Bacivarov: laboratorul **EUROQUALROM**, masteratul **ICSFET**, președinte **ASRO/CT 144** și **ARASEC**, conferința **„Quality and Dependability” – CCF (din 1990)**.

### Defectarea și studiul de fiabilitate

- **Defectarea** (failure) = **încetarea capacității unui sistem de a-și îndeplini funcția specificată**. **Fizica defectelor** este esențială pentru componentele electronice.
- Orice **studiu de fiabilitate** trebuie să aibă în vedere:
  - (1) definirea riguroasă a **conceptului de bună funcționare**, inclusiv a **criteriilor de defectare**;
  - (2) precizarea **condițiilor de funcționare** (laborator, aparatură mobilă, mediu naval…), inclusiv gama de temperaturi, ex. **−20 … +60 °C**;
  - (3) stabilirea **duratei de funcționare** estimate, în anumite condiții de funcționare și mentenanță.

### Tipurile fiabilității

| Tip | Cum / când se determină |
|---|---|
| **Previzională** | **încă din faza de proiectare** |
| **Experimentală (de laborator)** | în laborator, **pe prototip, seria zero**, prin **încercări de fiabilitate** în condiții similare cu cele reale; verifică calculele previzionale |
| **Operațională (efectivă)** | **în timpul utilizării**, în **condiții reale de exploatare** |
| **Nominală** | **stabilită prin tema de proiectare**, prescrisă în specificații (standarde, norme, **contracte, caiete de sarcini**) |

### Indicatori generali și specifici

- **Indicatorii de fiabilitate** caracterizează **cantitativ** fiabilitatea. Pot fi **generali** (pentru **toate** categoriile de componente și sisteme) sau **specifici** (unor categorii de sisteme).
- **Rețelele de telecomunicații** se evaluează cu **grafuri de fluență** și **modele Markov**. Se pot adapta indicatori din rețelele electrice (**IEEE 1366-2003**), de exemplu **SAIDI** = (suma duratelor de întrerupere ale clienților) / (numărul total de clienți deserviți).
- **Car Reliability Index** (UE), indicator complex (fiabilitate + mentenabilitate): **scor mai mare = mașină mai proastă** (defectări, cost reparații, timp în service, vârstă, kilometraj).

### Factori de mediu

- Proiectarea reală se face **în cazul cel mai nefavorabil – worst case design**, cu **zonare de mediu: climatică, seismică, hidrografică**.
- **IEC 60654** (condiții de funcționare): **60654-1 – condiții climatice**; **60654-3 – influențe mecanice**; **60654-4 – influențe corozive și erozive**.
- Zonare seismică: epicentrul **Vrancea** (IX½). În ultimii 300 de ani au fost **6 mari cutremure: 1701, 1738, 1802, 1838, 1940, 1977**.
- **Temperatura are influența majoră** asupra fiabilității electronice. **Cauzele defectărilor în sistemele electronice** (US Air Force): **temperatura 55%, vibrațiile 20%, umiditatea 19%, praful 6%**. Rata de defectare crește puternic cu temperatura joncțiunii (punctele fierbinți, „hot spots”).

> ⚠ 1816 – Coleridge; 1952 – AGREE; **1957 – raportul AGREE = nașterea ingineriei fiabilității**; 1955 – RADC. **MIL-STD-781** = încercări; **MIL-HDBK-217** = predicție.

> ⚠ Fiabilitatea **previzională** = proiectare; **experimentală** = laborator, prototip, seria zero; **operațională** = exploatare reală; **nominală** = tema de proiectare, specificații.

> ⚠ Cauzele defectărilor: temperatura 55% > vibrațiile 20% > umiditatea 19% > praful 6%.

## 6. Indicatorii de fiabilitate și relațiile dintre ei

### Indicatorii generali

| Simbol | Denumire | Unitate |
|---|---|---|
| **F(t)** | funcția de repartiție a timpului de funcționare = **funcția de nonfiabilitate** = probabilitatea de defectare | adimensional |
| **R(t)** | **funcția de fiabilitate** = probabilitatea de bună funcționare | adimensional |
| **f(t)** | **densitatea de probabilitate** a timpului de funcționare = **frecvența defectărilor** | h⁻¹ |
| **z(t)** | **rata (intensitatea) defectărilor** | h⁻¹ |
| **m** | **media timpului de (bună) funcționare** | h |
| **D** | **dispersia** timpului de funcționare | h² |
| **σ** | **abaterea medie pătratică** a timpului de funcționare | h |
| **t_α** | **cuantila de ordinul α** a timpului de funcționare | h |

### Definiții

- Variabila aleatoare a fiabilității este **timpul T de funcționare până la defectare**, o **variabilă aleatoare continuă**.
- **F(t) = P(T < t)** = probabilitatea de defectare în intervalul (0, t).
- **R(t) = P(T ≥ t) = 1 − F(t)** = probabilitatea de bună funcționare într-un interval, **condiționată de buna funcționare la momentul inițial**. R scade de la 1 la 0, iar F crește de la 0 la 1.
- **R(t, t+x) = R(t+x)/R(t) = exp(−∫ₜ^(t+x) z(u) du)** = fiabilitatea pentru o misiune de durată x începută la t.
- **f(t) = dF(t)/dt** = probabilitatea totală de defectare în jurul lui t, **indiferent de comportarea anterioară**.
- **z(t) = f(t)/R(t)** = probabilitatea de defectare în jurul unui moment, **condiționată de buna funcționare până la acel moment**. Descrie **pericolul de defectare instantanee** (comportarea **locală**).
  - z(t) = −(1/R)·dR/dt; cu R(0) = 1 rezultă **R(t) = exp(−∫₀ᵗ z(u) du)**.
- **m = ∫₀^∞ t·f(t) dt = ∫₀^∞ R(t) dt** (aria de sub R). **Media exprimă durata scursă de la punerea în funcțiune a produsului, după care este de așteptat defectarea acestuia.**
- **D = ∫₀^∞ (t − m)²·f(t) dt = ∫₀^∞ t²·f(t) dt − m²**; **σ = √D**.
  - D și σ indică **gradul de uniformitate al unei colectivități**. La un proces tehnologic **bine controlat** valorile lor sunt **mici**.
- **t_α** este rădăcina ecuației **F(t_α) = α**, deci R(t_α) = 1 − α. Se interpretează ca **timp de garanție**: timpul în care **proporția de elemente defectate nu depășește α**.

### Tabelul 9.1 – relații între indicatori

| Indicator | în funcție de f | în funcție de F sau R | în funcție de z |
|---|---|---|---|
| **F(t)** | ∫₀ᵗ f(u) du | 1 − R(t) | 1 − exp[−∫₀ᵗ z(u) du] |
| **f(t)** | – | dF/dt = −dR/dt | z(t)·exp[−∫₀ᵗ z(u) du] |
| **R(t)** | ∫ₜ^∞ f(u) du | 1 − F(t) | exp[−∫₀ᵗ z(u) du] |
| **z(t)** | f(t) / ∫ₜ^∞ f(u) du | [1/(1 − F)]·dF/dt = −(1/R)·dR/dt | – |
| **m** | ∫₀^∞ t·f(t) dt | ∫₀^∞ [1 − F(t)] dt = ∫₀^∞ R(t) dt | ∫₀^∞ exp[−∫₀ᵗ z(u) du] dt |

### Curba „cadă de baie”

| Perioada | z(t) | Cauze | Legi de modelare |
|---|---|---|---|
| **defectări infantile** (de tinerețe, burn-in, stabilizare) | **descrescătoare** | defecte de fabricație („infant mortality”) | normală, log-normală, **Weibull β < 1** |
| **viață utilă** (durata normală de serviciu) | **constantă, z = λ** | defectări **întâmplătoare (aleatoare)** | **exponențială**, Weibull β = 1 |
| **uzură** (după durata normală de serviciu) | **crescătoare** | **uzură** (wear-out) | normală, log-normală, **Weibull β > 1** |

- **În viața utilă z(t) = λ = constant**, iar λ = 1/MTBF. **λ este dată de catalog** pentru componentele electronice.

### Clasificarea componentelor după λ

| Nivel | λ |
|---|---|
| **grand public** | **λ > 10⁻⁶ h⁻¹** |
| **industrial** | 10⁻⁹ ≤ λ < 10⁻⁶ h⁻¹ |
| **profesional** | 10⁻¹² ≤ λ < 10⁻⁹ h⁻¹ |
| **spațial** | **λ < 10⁻¹² h⁻¹** |

### MTTF, MTFF, MTBF, MTTD, MTTR

- **MTTF** = Mean Time To Failure; **MTFF** = Mean Time to First Failure; **MTBF** = Mean Time Between Failures (toate trei: media timpului de bună funcționare).
- **MTTD** = timpul mediu de diagnoză; **MTTR** = Mean Time To Repair.
- Succesiunea: funcționare (MTTF) → prima defectare → diagnoză (MTTD) → reparare (MTTR) → funcționare (MTTF) → a doua defectare. Deci **MTBF = MTTD + MTTR + MTTF**.

### Garanția și Legea 449/2003

- **t_α = timpul până la care apar n·α defectări = PERIOADA DE GARANȚIE.**
- De la **01.01.2007** (aderarea României la UE) se aplică **Legea nr. 449/2003** privind **vânzarea produselor și garanțiile asociate**.
  - Termenul de garanție comercial este cel din **certificatul de garanție**.
  - **Durata medie de utilizare a produselor este de 3–5 ani.**
  - În garanție, furnizorul trebuie să **repare sau să înlocuiască** produsul. După o reparație, **garanția se prelungește cu perioada petrecută în service**.

### Legea exponențială și calcule tip

- Pentru z = λ constant (legea uzuală la componentele electronice):
  - R = e^(−λt); F = 1 − e^(−λt); f = λe^(−λt);
  - **m = MTBF = 1/λ**; **D = 1/λ²**; **σ = 1/λ = m**;
  - **t_α = (1/λ)·ln[1/(1 − α)]**;
  - R(t, t+x) = e^(−λx), indiferent de vârsta t.
- Exemple de grilă:
  - m = 10³ h ⇒ σ = 10³ h (și invers);
  - λ = 10⁻² h⁻¹ ⇒ t₀,₂ = 10²·ln(1/0,8) ≈ 22,3 h.
- **t₀,₂ = 2000 h** înseamnă R(2000) = 0,8: „**sistemul poate fi garantat că funcționează 2000 h cu probabilitatea de 80%**”.
- **m din R(t)**: m = ∫₀^∞ R dt, cu ∫₀^∞ e^(−kλt) dt = 1/(kλ). Exemple:
  - R = 3e^(−λt) − 3e^(−2λt) + e^(−3λt) (3 elemente identice în paralel) ⇒ **m = 3/λ − 3/(2λ) + 1/(3λ) = 11/(6λ)**;
  - R = 3e^(−λt) − 2e^(−2λt) + 2e^(−3λt) ⇒ m = 8/(3λ);
  - R = 2e^(−λt) − e^(−2λt) ⇒ m = 3/(2λ).
- **Din f(t)**: f = c1λ1e^(−λ1t) + c2λ2e^(−λ2t) ⇒ **R(t) = c1e^(−λ1t) + c2e^(−λ2t)** (cu c1 + c2 = 1), F = 1 − R, z = f/R și **m = c1/λ1 + c2/λ2**.
- Unitățile ajută la eliminarea variantelor: D se măsoară în h², deci „D = 16/(6λ)” (unitate h) este greșit.

> ⚠ Indicatorul **dat de catalog** pentru componentele electronice este **rata de defectare λ**.

> ⚠ Indicatorul cu semnificația **perioadei de garanție**, specificat **obligatoriu beneficiarului** la cumpărare, este **cuantila timpului de funcționare**.

> ⚠ **Grand public: λ > 10⁻⁶ h⁻¹** (unitatea este h⁻¹, nu h). **f** = frecvența defectărilor (raportată la toate produsele), **z** = rata (condiționată de supraviețuire).

> ⚠ La legea exponențială **σ = m = 1/λ**; la t₀,₂ apare **ln(1/0,8)**, nu ln(1/0,2).

## 7. Legi de repartiție

### Alegerea legii de repartiție

- Legea timpului de funcționare se poate stabili pe **două direcții**:
  - (1) din **mecanismele fizico-chimice ale defectării**, legea se deduce **teoretic**; așa s-au obținut **legea Birnbaum-Saunders**, **legea valorii extreme (Gumbel)** și **legea alfa**;
  - (2) din **concordanța cu rezultatele experimentale**, se alege o lege din **statistica matematică**: **normală, lognormală, exponențială, Rayleigh** etc.
- **În practică cele două direcții se combină.** Se pornește de la **un grup de legi**, se **elimină cele care nu concordă** cu experimentul, iar **alegerea finală se face din considerente fizice**.
- Legile folosite pentru timpul de bună funcționare sunt **exponențială, Weibull, normală, log-normală**. Binomiala și hipergeometrica țin de controlul prin eșantionare.

### Legea exponențială (parametru λ)

- f = λe^(−λt); F = 1 − e^(−λt); **R = e^(−λt)**; **z(t) = λ = constant**.
- **m = 1/λ**; **D = 1/λ²**; **t_F = (1/λ)·ln[1/(1 − F)]** (t_F = timpul până la care se defectează fracțiunea F).
- Pe grafic, f pornește de la λ și scade, iar **z este o dreaptă orizontală**. Modelează **viața utilă**.

### Legea Weibull

- Parametrii: **β = parametrul de formă**; **η = viața caracteristică**; **γ = parametrul de poziție**; **α = η^β = parametrul de scară**.
- f(t) = [β(t − γ)^(β−1)/η^β]·exp[−((t − γ)/η)^β]
- F(t) = 1 − exp[−((t − γ)/η)^β]; **R(t) = exp[−((t − γ)/η)^β]**
- **z(t) = β(t − γ)^(β−1)/η^β**
- **m = γ + η·Γ(1/β + 1)**; **D = η²·[Γ(2/β + 1) − Γ²(1/β + 1)]**; **t_F = γ + η·[ln(1/(1 − F))]^(1/β)**
- **Weibull redusă** (γ = 0): **R(t) = exp(−t^β/α)**; z(t) = (β/α)·t^(β−1); m = η·Γ(1 + 1/β).
- **η = ᵝ√α** (radical de ordinul β din α) se numește **viață caracteristică**; la t − γ = η, F = 1 − e⁻¹ ≈ **63,2%**.
- **Γ(z) = ∫₀^∞ t^(z−1)·e^(−t) dt** = **funcția Euler de speța 1** (Gamma).
- Weibull este **larg utilizată în fiabilitate**, pentru că, prin β, acoperă toată curba cadă de baie:

| β | z(t) | Perioada |
|---|---|---|
| **β < 1** | descrescătoare | **defectări infantile** |
| **β = 1** | constantă – devine **exponențială** (λ = 1/η) | **viață utilă** |
| **β > 1** | crescătoare (β = 2: liniar, **legea Rayleigh**; β ≈ 3,5: f aproape normală) | **uzură** |

### Legea normală (m0 – media, σ0 – abaterea medie pătratică)

- f(t) = [1/(σ0√(2π))]·exp[−½·((t − m0)/σ0)²]
- F(t) = Φ((t − m0)/σ0); **R(t) = Φ((m0 − t)/σ0)**; z = f/R
- **m = m0**; **D = σ0²**; t_F = m0 + Φ⁻¹(F)·σ0
- **Φ(x) = ∫ de la −∞ la x din (1/√(2π))·e^(−u²/2) du** = **funcția Laplace**.
- Pe grafic, f este un clopot simetric, toate curbele R trec prin 0,5 la t = m0, iar **z este crescătoare** (uzură).

### Legea log-normală (ln t urmează o lege normală cu m0, σ0)

- f(t) = [1/(t·σ0√(2π))]·exp[−½·((ln t − m0)/σ0)²]
- F(t) = Φ((ln t − m0)/σ0); R(t) = Φ((m0 − ln t)/σ0)
- **m = exp(m0 + σ0²/2)**; D = exp(2m0 + σ0²)·(exp σ0² − 1); t_F = exp[m0 + Φ⁻¹(F)·σ0]
- Pe grafic, f este asimetrică, iar **z crește, atinge un maxim, apoi scade**.

> ⚠ **β < 1 → defectări infantile; β = 1 → exponențială (viață utilă); β > 1 → uzură.** Exponențiala este Weibull cu β = 1, γ = 0, η = 1/λ.

> ⚠ La Weibull: **α = scară, β = formă, γ = poziție, η = viață caracteristică (63,2%)**. **Γ** = funcția **Euler de speța 1**; **Φ** = funcția **Laplace**.

> ⚠ Fiabilitatea se modelează cu legile **exponențială, normală, log-normală, Weibull**, nu cu legile binomială, hipergeometrică sau „liniară”.

## 8. Estimarea indicatorilor: neparametrică și parametrică

### Două abordări

| | Neparametrică | Parametrică |
|---|---|---|
| Legea de distribuție | **nu trebuie determinată apriori** (contează doar valorile numerice) | se determină **în prima etapă**, apoi se estimează indicatorii |
| Avantaj | **procedură mai simplă**; se aplică și când legea nu poate fi identificată | permite **extrapolarea** și o **mai bună valorificare** a rezultatelor; indicatorii se calculează la orice moment |
| Dezavantaj | **nu permite extrapolarea indicatorilor pentru durate diferite de durata încercării** | cere un test de concordanță pentru lege |

- Din date se obțin **estimații** (valori orientative), pentru că se cunoaște doar un eșantion:
  - **estimația punctuală** = o singură valoare;
  - **estimația cu interval de încredere** = un interval care conține valoarea adevărată cu probabilitatea **1 − α (nivelul de încredere)**.

### Estimarea neparametrică

- Încercarea de fiabilitate seamănă matematic cu controlul unui eșantion, dar cere **un interval de timp suficient de mare**.
  - Numărul de defectări r din n urmează **legea binomială**: P_n(r) = C(n,r)·F^r·(1 − F)^(n−r).
  - Prin **metoda verosimilității maxime** rezultă **F̂ = r/n**.
  - Dacă se defectează toate elementele, F̂ este o funcție în trepte, cu valoarea **i/n** între t_i și t_(i+1).
- Notații: **n** – volumul eșantionului; **r** – defectările **cumulate** până la t; **n(t) = n − r** – produsele în funcțiune la t; **Δr(Δt)** – defectările din intervalul (t, t + Δt).

| Indicator | Estimația neparametrică | Unitate |
|---|---|---|
| funcția de repartiție | **F̂(t) = r/n** | – |
| funcția de fiabilitate | **R̂(t) = (n − r)/n** | – |
| densitatea de probabilitate | **f̂(t, t+Δt) = [n(t) − n(t+Δt)]/(n·Δt) = Δr/(n·Δt)** | h⁻¹ |
| rata defectărilor | **ẑ(t, t+Δt) = Δr/(n(t)·Δt) = f̂/R̂(t)** | h⁻¹ |
| fiabilitatea pe interval | **R̂(t1, t2) = R̂(t2)/R̂(t1)** | – |
| media | **m̂ = Σt_i/n** | h |
| dispersia; abaterea | **D̂ = Σ(t_i − m̂)²/n**; **σ̂ = √D̂** | h²; h |
| cuantila | **t̂_α = timpul până la care apar n·α defectări** | h |

- La f̂ se împarte la **n inițial**; la ẑ la **n(t) de la ÎNCEPUTUL intervalului**; Δt este lungimea intervalului.
- f și z **nu se pot estima ca valori instantanee**, ci doar ca **medii pe un interval**.
- Dacă ultima defectare coincide cu t: R̂ = (n − r + 1)/(n + 1).
- **Încercare trunchiată** (oprită înainte de defectarea tuturor):
  - F̂, R̂, f̂, ẑ se estimează **numai până la durata încercării**;
  - **m̂, D̂, σ̂ NU se pot estima**, pentru că cer momentele de defectare ale **tuturor** celor n elemente;
  - t̂_α nu se poate determina dacă nu s-au atins n·α defectări.

Exemplul din curs (n = 100 circuite integrate):

| t (h) | 100 | 200 | 300 | 400 | 500 | 600 |
|---|---|---|---|---|---|---|
| r cumulat | 3 | 6 | 9 | 10 | 15 | 20 |

- Se pot calcula:
  - **R̂(300) = 0,91**; **F̂(500) = 0,15**;
  - **f̂(200,500) = 9/(100·300) = 3·10⁻⁴ h⁻¹**; **ẑ(200,500) = 9/(94·300) ≈ 3,19·10⁻⁴ h⁻¹**;
  - **t̂₀,₁ = 400 h**; **t̂₀,₂ = 600 h**.
- Nu se pot calcula: **R̂(2500)** (extrapolare), **t̂₀,₅** (50 de defectări neatinse), **m̂, σ̂** (încercare trunchiată).

### Estimarea parametrică și testarea legii

- Etapele: **(a) identificarea legii** (verificarea ipotezelor statistice); **(b) estimarea parametrilor**; **(c) calculul indicatorilor** pentru orice moment.
- Se formulează **H0** privind natura legii (ex. „legea este Weibull”) și **H1**, care exclude legea propusă. Se compară **funcția de repartiție teoretică** cu **cea estimată punctual**.
- **Eroarea de speța I** = respingerea lui H0 când este adevărată; **eroarea de speța a II-a** = acceptarea lui H0 când este falsă. Probabilitățile lor nu trebuie să depășească valori impuse inițial.

### Testul Kolmogorov–Smirnov

- Servește la **testarea legii de distribuție a momentelor de defectare, estimată pe baza datelor experimentale**. Este **cel mai utilizat (cel mai popular)** test de concordanță în fiabilitate.
- Presupune **cunoașterea momentelor de defectare ale TUTUROR produselor din eșantion**, ordonate crescător.
- **Teorema K–S**: ecartul maxim **D = sup |F(t) − F̂(t)|** este o variabilă aleatoare a cărei lege **depinde numai de volumul eșantionului n, NU și de legea verificată**. Repartiția K–S este **tabelată**.
- Decizia: **ipoteza se acceptă dacă ecartul maxim nu depășește cuantila de ordinul 1 − α**; altfel se respinge.
  - Valori critice la α = 0,05: n = 5 → 0,563; n = 10 → 0,409; n = 20 → 0,294; n = 50 → 0,188; pentru n mare ≈ 1,36/√n.
  - Exemplul din curs: n = 10, D_max = 0,218 < 0,409 ⇒ potrivire bună.
- Dacă H0 e adevărată, probabilitatea de a o respinge este cel mult **α**. **Riscul β rămâne însă necunoscut**, pentru că puterea testului e greu de evaluat.
- **Dezavantajele testului K–S**:
  - cere o **încercare EXHAUSTIVĂ**, până la defectarea tuturor produselor (adaptarea la încercările trunchiate se face prin **limite speciale**);
  - **nu precizează riscul de ordinul II (β)**.
- **Alte teste**: **χ² (hi-pătrat)**, **testul binomial**, **testul duratelor cumulate**.
- Pentru că β e necunoscut, **respingerea unei ipoteze este mai semnificativă decât acceptarea**. De aceea:
  - se verifică **mai multe ipoteze** și se adoptă legea **nerespinsă**;
  - dacă rămân mai multe legi acceptate, **alegerea finală se face din considerente fizice**.

### Hârtii (rețele) probabilistice

- O rețea de probabilitate este un sistem de axe în care **funcția de repartiție teoretică apare LINIARĂ**.
  - Se trec punctele [t_i, F̂(t_i)], cu **F̂(t_i) = i/(n + 1)** (laborator) sau rangurile mediane (i − 0,3)/(n + 0,4).
  - Se trasează dreapta prin **metoda celor mai mici pătrate**.
  - Se compară ecartul maxim cu valoarea K–S și **se citesc grafic parametrii** legii.
- **Hârtia Weibull**: **−ln ln[1/(1 − F)] = −β·ln t + ln α**. Ordonata e ∝ ln ln[1/(1 − F)], iar abscisa ∝ ln t.
  - **Panta dreptei = β**.
  - **η = timpul la care dreapta atinge F = 63,2%** (toate dreptele trec prin 63,2% la t = η).
- **Hârtia normală / log-normală**: **μ = t₅₀%**; **σ = (t₈₄% − t₁₆%)/2**.
- **Hârtia exponențială** (R în scară logaritmică): **1/λ = MTBF = timpul la care R = 1/e ≈ 36,8%**.

### Lucrarea 2 – Estimarea neparametrică

Încercare pe **1000 de tranzistoare**, măsurate din 100 în 100 h până la 3000 h (575 defecte). Tabel cu F̂, R̂, f̂ = Δr/(n·Δt), ẑ = Δr/(n(t)·Δt) (n(t) la începutul intervalului) și graficele lor. Cuantile (prin interpolare): t̂₀,₁ ≈ 231 h, t̂₀,₅ ≈ 2780 h; t̂₀,₉ nu se poate determina. R̂(500, 1500) = R̂(1500)/R̂(500) ≈ 0,82. m̂, D̂, σ̂ **nu se pot estima** (încercare trunchiată). Feedback-ul profesorului: „Pentru F(t) și R(t) se poate face o estimare neparametrică, iar pentru m și D nu se poate face o astfel de estimare.”

### Lucrarea 3 – Estimarea parametrică

**Încercare exhaustivă pe 24 de fotodiode**; punctele i/(n + 1) pe hârtiile **exponențială, Weibull și normală**, test K–S la mai multe niveluri de risc. Exponențiala a fost respinsă la nivelurile uzuale de risc; s-a adoptat **legea Weibull**, cu **β ≈ 2,97 (> 1, uzură)** și **η ≈ 614 h**. Datele grupate pe intervale se prelucrează neparametric (F̂, R̂, f̂, ẑ). Testul de concordanță e necesar pentru că legea este doar o ipoteză de confruntat cu datele.

> ⚠ Metodele **parametrice** permit **extrapolarea** și o **mai bună valorificare** a rezultatelor; metodele **neparametrice NU permit extrapolarea**.

> ⚠ La o încercare trunchiată, F̂(t) și R̂(t) se estimează neparametric, dar **m̂ și D̂ nu**. La grila cu un astfel de tabel, cheia a inclus și „nu se poate face o estimare parametrică a F(t), R(t)”.

> ⚠ Exemplu: n = 100, r(200) = 10, r(300) = 15 ⇒ f̂(200,300) = 5/(100·100) = 5·10⁻⁴ h⁻¹, iar ẑ(200,300) = 5/(90·100) ≈ 5,56·10⁻⁴ h⁻¹. Pe intervalul (200, 400), Δt = 200 h.

> ⚠ Testul K–S servește la **testarea legii de distribuție**. Nu proiectează planuri de recepție, nu face calcul previzional și nu rezolvă diagrame nedecompozabile.

## 9. Fiabilitatea sistemelor: modele, structuri serie, paralel, mixte și nedecompozabile

### Abordări, ipoteze, etape

- **Abordarea globală** se folosește la **prelucrarea datelor din încercările de fiabilitate** (sistemul e o cutie neagră, Y = φ(X)).
- **Abordarea structurală** este **cea mai des utilizată** și permite și **optimizarea** fiabilității.
- **Analiza fiabilității sistemelor** pornește de la **(1) fiabilitățile elementelor, (2) structura fiabilistică și (3) solicitările** (electrice, mecanice, termice).
- **Ipoteze uzuale**:
  - **2 stări** (bună funcționare / defectare); mai realist, mai multe stări: **scurtcircuit, întrerupere, derivă de parametru**;
  - **independența defectărilor**; mai realist, defectări interdependente.
- **Etapele analizei**: **SISTEM →(modelare funcțională)→ MODEL FUNCȚIONAL →(modelare fiabilistică)→ MODEL DE FIABILITATE →(evaluare)→ PARAMETRII DE FIABILITATE AI SISTEMULUI**.
- **Datele de fiabilitate** provin din **normative, baze de date, cataloage și încercări de fiabilitate**.

### Clasificarea modelelor de fiabilitate

| Bazate pe SUCCES (bună funcționare) | Bazate pe DEFECTARE (insucces) |
|---|---|
| **diagrame de fiabilitate** (modele logice / structurale **MLF / MSF**, RBD) | **AMDEC / FMEA – FMECA** |
| **grafuri de fiabilitate** | **arbori de defectare** |
| **modele Markov / semi-Markov** | **diagrame cauză-efect** |
| **rețele Petri** | |
| **arbori de evenimente** | |

### Modele bazate pe succes

- **Diagramele de fiabilitate (MLF/MSF)** sunt de **4 tipuri: serie, paralel, mixt, nedecompozabil la serie/paralel** (standard SR EN 61078).
- **Grafurile de fiabilitate**: arcele sunt elementele. Sistemul funcționează dacă există **cel puțin o cale** de la intrare la ieșire.
- **Modelele Markov** descriu stările sistemului și tranzițiile dintre ele, deci modelează și **repararea** (disponibilitatea).
  - Modelul cu **două stări**: OK → Defect cu probabilitatea **λΔt**; Defect → OK cu **μΔt** (μ = rata de reparare).
  - Disponibilitatea staționară este A = μ/(λ + μ). Exemple: logica 2 din 3 (2oo3); două motoare (SAE ARP 4761).
- **Rețeaua Petri** = **graf orientat bipartit**, cu noduri **locuri** sau **tranziții**. **Fiecare arc leagă un loc de o tranziție.**
- **Arborele de evenimente**: **eveniment inițiator** → **evenimente-pivot** (ramificații DA/NU) → **consecințe**. Probabilitatea unei secvențe = produsul probabilităților de pe ramură (ex. 0,1·0,6·0,7·0,8·0,9 = 0,03024).

### Structura serie

- Sistemul funcționează doar dacă funcționează **toate** elementele: **S = E1 ∩ E2 ∩ … ∩ En**.
- Cu defectări independente: **R_S = ∏ Ri**.
- Cu defectări dependente apar probabilități condiționate, R_S = P(E1)·P(E2/E1)·…; ele sunt greu de evaluat, de aceea **uzual se folosește independența**.
- **R_S ≤ min Ri** și scade când n crește; pentru elemente identice R_S = Rⁿ (nomogramă).
- Cu rate constante: **λ_S = Σλi**, **m_S = 1/Σλi**.
- Un **circuit electronic** (etaj cu tranzistor, rezistoare, condensatoare) are **model serie**: **rata de defectare = suma ratelor** componentelor. Tot serie este **RAID-0**.

### Structura paralel

- Sistemul funcționează dacă funcționează **cel puțin un** element: **S = E1 ∪ … ∪ En**.
- Cu **relațiile lui De Morgan**, **S̄ = Ē1 ∩ … ∩ Ēn**, deci e **mai avantajos să se lucreze cu probabilitățile de defectare**.
- Cu defectări independente: **F_P = ∏ Fi** și **R_P = 1 − ∏(1 − Ri)**. Pentru două elemente, R = R1 + R2 − R1R2.
- **R_P ≥ max Ri**: redundanța crește fiabilitatea.
- Cu rate constante, două elemente: **m = 1/λ1 + 1/λ2 − 1/(λ1 + λ2)**.
- Modelul paralel presupune **rezerve „calde”**, care preiau instantaneu funcția. Rezervele **„reci”** cer comutare.

### Structuri mixte, redondante, k din n

- **Structurile mixte** se reduc **din aproape în aproape** la serie și paralel.
- **Serie-paralel** = blocuri paralele legate în serie: R = ∏ᵢ[1 − ∏ⱼ q_ij]. Exemplu: **RAID-1** (perechi oglindite, puse în serie).
- **Paralel-serie** = ramuri serie legate în paralel: R = 1 − ∏ᵢ[1 − ∏ⱼ p_ij].
- **Redondanța totală de ordinul k** = **k + 1 ramuri** în paralel: R = 1 − (1 − R_ramură)^(k+1).
- **k din n**: sistemul funcționează dacă funcționează **cel puțin k** din n elemente.
  - **k = n → serie**; **k = 1 → paralel**.
  - La elemente identice: R = Σ de la i = k la n din C(n,i)·Rⁱ·(1 − R)^(n−i).
  - Exemple: consolele unei fregate (5 din 8); poarta de vot 2/3.
- **Exemplu de grilă**: A – (B ∥ C–D) – E, cu toate Ri = 0,8: R_S = 0,8·[1 − 0,2·(1 − 0,64)]·0,8 = **0,594**, deci **F_S = 0,406**.

### Structuri nedecompozabile

- O structură **nedecompozabilă** nu se reduce la serie-paralel; conține combinații stea, triunghi, poligon.
- Exemplul tipic este **puntea**: A, C de la intrare la nodurile 3 și 4; B, D de la nodurile 3 și 4 la ieșire; **E între nodurile 3 și 4**. A, B, C, D sunt **căi directe** (o singură direcție), iar E este **cale de interconexiune** (bidirecțională).

**1. Formula probabilității totale (Bayes)**

- **P(S) = Σ P(Ei)·P(S/Ei)**. Se alege un **element „cheie” j**: **R(S) = Rj·R(S/j) + (1 − Rj)·R(S/j̄)**.
- Pentru punte, cu **E element cheie**: R = R_E·P(S/E) + (1 − R_E)·P(S/Ē).
  - Dacă E funcționează: (A ∥ C) serie (B ∥ D), deci P(S/E) = (R_A + R_C − R_A·R_C)(R_B + R_D − R_B·R_D).
  - Dacă E e defect: (A–B) ∥ (C–D), deci P(S/Ē) = R_A·R_B + R_C·R_D − R_A·R_B·R_C·R_D.
  - Cu toate Ri = 0,8 rezultă R = 0,91136.
- La structuri mai complexe formula se aplică **de mai multe ori, consecutiv**.

**2. Enumerarea exhaustivă a stărilor**

- Se enumeră **toate cele 2ⁿ stări** și se păstrează stările de bună funcționare. Puntea are 2⁵ = **32 de stări**, dintre care **16 bune**.

**3. Legături minimale**

- **Legătura** = mulțimea elementelor a căror bună funcționare asigură buna funcționare a sistemului, indiferent de celelalte.
- **Legătura minimală** = legătura în care **nu există o submulțime de elemente a căror funcționare singură să ducă la buna funcționare a sistemului**. Pe graf, **fiecare nod este parcurs o singură dată**.
- Funcția de fiabilitate: **R(S) = P(L1 ∪ L2 ∪ … ∪ Lm)**.
- Într-un graf poligonal complet cu n noduri există **m = (n − 2)!·Σ de la i = 0 la n − 2 din 1/i!** legături minimale: n = 3 → **2**; 4 → **5**; 5 → **16**; 6 → **65**; 7 → **326**; 8 → **1957**.
- Puntea are 4 legături minimale: **AB, CD, AED, CEB**.
- Evaluarea pornind de la legăturile minimale se face prin **5 metode**: dezvoltarea **canonică directă**; **calculul probabilităților**; **diagramele Karnaugh**; **extracția algebrică a termenilor exclusivi**; **descompunerea grafului de fluență**.

**4. Matricea de conexiune**

- **[C]** este **corespondentul analitic al grafului de fiabilitate**: o matrice **n × n**, unde n = **numărul nodurilor**. **c_ij = 0** dacă nu există cale directă de la i la j; altfel **c_ij = X** (evenimentul de bună funcționare al căii).
- **Ridicarea la putere**:
  - elementul c_ij al lui **[C]^r** dă căile minime de la i la j **de mărime r**;
  - se calculează până la [C]^(n−1), iar legăturile minimale sunt termenii **c_1k** (intrare → ieșire);
  - metoda e indicată doar la **sisteme de mică complexitate**.
- **Reducerea succesivă**: se elimină ultima linie și coloană după regula **C_ij nou = C_ij vechi + C_in·C_nj**, până la o matrice **2 × 2**.

**5. Tăieturi minimale**

- **Tăietura** = mulțime de elemente a căror **defectare conduce la defectarea sistemului**, indiferent de celelalte.
- **Tăietura minimală** = tăietura în care **nu există o submulțime de elemente a căror defectare singură să ducă la defectarea sistemului**.
- Cu tăieturi se calculează comod **nonfiabilitatea**: **F_S = P(T1 ∪ … ∪ Tl)**.
- Puntea are tăieturile minimale **AC, BD, AED, CEB**. Un element în serie cu tot sistemul este singur o tăietură minimală. O tăietură minimală **întrerupe toate drumurile** fără elemente de prisos; o legătură minimală trece printr-o **singură ramură** a fiecărui grup paralel.

**6. Metode aproximative (înaltă fiabilitate, Fi << 1)**

- La sistemele de telecomunicații complexe se folosesc **metode aproximative, dar eficiente și rapide**, prin **analogie cu rețelele electrice**:
  - **teorema superpoziției**: problema cu n elemente se reduce la **două probleme cu câte n − 1 elemente**;
  - **transfigurările triunghi ⇔ stea**: transformă rapid structurile nedecompozabile în structuri serie-paralel.
- Relațiile se obțin din **condiția echivalenței din punct de vedere al fiabilității**:
  - **triunghi → stea**: **F1 ≅ F12·F31; F2 ≅ F23·F12; F3 ≅ F31·F23**;
  - **stea → triunghi**: **F12 ≅ √(F1F2/F3); F23 ≅ √(F2F3/F1); F31 ≅ √(F3F1/F2)**.
- Erorile sunt neglijabile dacă **Fi < 10⁻²**. Aproximări: la serie **F_S ≅ ΣFi** (nu ∏Fi, cum apare greșit în curs); la paralel F_P = ∏Fi.

### Lucrarea 4 – Modele structurale de fiabilitate

**Serie**: 1000 de componente cu λ = 10⁻⁵ h⁻¹ dau λ_S = 10⁻² h⁻¹, R(50 h) = e^(−0,5) ≈ 0,607 și m = 1/λ_S = 100 h. **Paralel**: λ1 = 3·10⁻⁵ și λ2 = 5·10⁻⁵ h⁻¹ dau R(1000 h) = e^(−0,03) + e^(−0,05) − e^(−0,08) ≈ 0,9986 și m = 1/λ1 + 1/λ2 − 1/(λ1 + λ2) ≈ 40 833 h, față de 12 500 h în serie. Sistemul **mixt** (Ri = 0,98) s-a redus pas cu pas. **Puntea** s-a rezolvat cu Bayes (E element cheie), apoi s-au enumerat legăturile minimale (AB, CD, AED, CEB) și tăieturile minimale (AC, BD, AED, CEB). La rețele, **mesh-ul** (total interconectat, mai multe căi) iese mai fiabil decât **inelul**.

> ⚠ Pe **succes** se bazează diagramele și **grafurile** de fiabilitate, Markov, Petri și **arborii de evenimente**. Pe **insucces** se bazează **AMDEC/FMEA**, **arborii de defectare** și **diagramele cauză-efect**.

> ⚠ Puntea este **diagrama de fiabilitate a unui subsistem nedecompozabil**. Se rezolvă cu **teorema probabilității totale (Bayes)** ȘI cu **transfigurările triunghi–stea** (se bifează ambele), nu cu legea lui Ohm sau Kolmogorov–Smirnov.

> ⚠ La serie, R_S = ∏Ri și **λ_S = Σλi** (suma, nu produsul). La paralel, **F_P = ∏Fi**. Redondanța de ordinul k are **k + 1** ramuri.

> ⚠ Matricea de conexiune are dimensiunea **numărului de noduri**, iar [C]^r dă căile de **mărime r**.

## 10. Fiabilitatea previzională și influența solicitărilor

### Calculul previzional

- **Fiabilitatea previzională** se determină **din faza de proiectare**. Calculul previzional = **determinarea indicatorilor pornind de la modelul funcțional și de la modelul de fiabilitate al sistemului**, cu λ din normative, baze de date și cataloage.
- Ideea de bază: **defectarea sistemului reflectă defectarea părților**. Părțile formează un **model serie**: **λ_sistem = Σλ_componente**, R = e^(−λ_S·t), MTBF = 1/λ_S.

### Legea lui Arrhenius

- Rata defectărilor depinde de solicitările **electrice, mecanice, termice** și se modelează cu **legea lui Arrhenius**.
- **Relația generală**: **λ = λr + (ΣAi)·exp(−B/T)**, unde:
  - **λr** = rata **nesensibilă** la temperatură și la alte solicitări;
  - **Ai** = coeficienți **de tip Arrhenius** (suprapun efectul temperaturii și al altor solicitări);
  - **B = Qa/k**, cu **Qa = energia de activare** a mecanismului de defectare și **k = 1,38·10⁻²³ J/K** (constanta Boltzmann); T = temperatura absolută.
- Pentru elemente sensibile la temperatură și la solicitări electrice: **λ = λr + (λ0 + λ1·K + λ2·Kⁿ)·exp(−B/T)**.
  - **λ0** = sensibilă doar la temperatură; **λ1, λ2** = contribuția solicitărilor electrice.
  - **K = solicitarea electrică de lucru / solicitarea electrică maximă prescrisă** (la rezistoare, K = Pd/Pmax).
- **Aproximarea log-liniară**: λ **se dublează** la fiecare creștere a temperaturii ambiante cu o valoare caracteristică componentei (θR la rezistoare, θC la condensatoare).
  - Rezistoare cu peliculă de carbon: θR = 27,5 °C; **λR = [0,2 + 4,8·K²·2^((θ − 30)/27,5)]·10⁻⁹ h⁻¹**.
  - Limita condițiilor maxime: 165 °C la Pd = 0 și 70 °C la Pd = Pmax.
- Familiile de curbe λ(θ, K) din cataloage și normative se folosesc în calculele de fiabilitate previzională.

### MIL-HDBK-217 și factorii π

- **MIL-HDBK-217 – Reliability Prediction of Electronic Equipment** (US DoD; varianta 217F) conține **modele de predicție a ratelor de defectare ale componentelor**, obținute din colectarea pe scară largă a datelor și din fizica defectării. Dă **metode consistente și uniforme** de estimare și ajută la creșterea fiabilității echipamentelor proiectate.
- Forma generală: **λp = λb · (produsul factorilor π)**, în **defectări/10⁶ h**.

| Componentă | Model |
|---|---|
| rezistor | **λp = λb·πT·πP·πS·πQ·πE** |
| condensator | **λp = λb·πT·πC·πV·πSR·πQ·πE** |
| tranzistor bipolar (< 200 MHz) | **λp = λb·πT·πA·πR·πS·πQ·πE** |

- Semnificațiile factorilor:
  - **λp** = rata de defectare **previzională**; **λb** = rata **de bază** (din standard);
  - **πT** = **temperatură**: πT = exp[(−Ea/8,617·10⁻⁵)·(1/(T + 273) − 1/298)], cu Ea = energia de activare (eV) și 298 K = 25 °C ca referință;
  - **πE** = **mediu** (alte influențe decât temperatura: vibrații, umiditate);
  - **πQ** = **calitate** (gradul de control al fabricației și al testării înainte de livrare);
  - **πP** = putere; **πS** = stres (încărcare); **πV** = solicitare în tensiune; **πSR** = rezistența serie; **πA** = domeniul de aplicare al tranzistorului; **πR** = puterea nominală.
- Mediile folosite: **GB – Ground, Benign** (laborator); **AIF – Airborne, Inhabited, Fighter** (aerian); **NS – Naval, Sheltered** (naval).
- Coeficientul de corecție **Km** după condițiile de utilizare:

| Condiții | Km |
|---|---|
| încăperi amenajate, laboratoare | 1 |
| instalații staționare la sol | 16 |
| nave, compartimente protejate | 28 |
| platforme de cale ferată | 50 |
| aparatură alpină | 90 |
| aparatură de bord pe avioane | 120 |
| aparatură de bord pe rachete | 500 |

- Cu λp calculat: **R(t) = e^(−λp·t)** și **MTBF = 1/λp**.

### Derating și alte standarde

- **Derating** = folosirea componentelor **sub valorile nominale** (putere, tensiune; K mic), ceea ce scade λ.
  - λ scade și la **temperatură mai mică** (πT) sau la **calitate mai bună** (πQ).
  - Mediul (πE) are de obicei efectul cel mai mare.
- Alte standarde de predicție:
  - **Telcordia SR-332** (SUA);
  - **Siemens SN 29500** (Germania);
  - **RDF 2000 = UTE-C-80-810** (Franța, Recueil de données de fiabilité);
  - **IEC-TR-62380**;
  - **FIDES** (UTE-C 80-811).
- **RDF 2000** este un model universal pentru componente, plăci (PCB) și echipamente. Rata de defectare însumează contribuția **cipului** (cu **profilul de misiune**), a **capsulei** (cicluri termice) și a **supratensiunilor (λEOS)**. Rezultatul se dă în **FIT** (1 FIT = 10⁻⁹ h⁻¹).

### Lucrarea 5 – Influența solicitărilor și a mediului

Sistem cu **4 rezistoare cu peliculă de carbon, 3 condensatoare ceramice și un tranzistor** ⇒ **model serie**, λ_S = 4λR + 3λC + λT. Ratele λp (MIL-HDBK-217F, sqconline.com) s-au calculat cu K = 0,5 în trei medii: **laborator GB (20 °C)**, **aerian AIF (40 °C)**, **naval NS (60 °C)**; apoi s-a trasat R(t) = e^(−λp·t) pe 0–1000 h. λp a fost de zeci de ori mai mare în mediile aerian și naval decât în laborator. A scăzut la temperatură mai mică, la calitate mai bună (S față de R: de ~3,3 ori) și prin derating. Bonus RDF 2000 (FIT, caz favorabil / nefavorabil): dioda 1N4148 ≈ 2,6 / 19,3; LM741 ≈ 11,8 / 213.

> ⚠ Variația ratei defectărilor în funcție de solicitări se modelează cu **legea lui Arrhenius** (nu binomială, nu Kolmogorov–Smirnov, nu „lineară”).

> ⚠ Calculul **previzional** = indicatori determinați **pornind de la modelele funcțional și de fiabilitate** ale sistemului. Metodele parametrice/neparametrice prelucrează date experimentale.

> ⚠ În predicție, componentele formează un **model serie**: λ_sistem = Σλi. λp se exprimă în defectări/10⁶ h; **πE** = mediu, **πT** = temperatură, **πQ** = calitate.

## 11. Sisteme de mare răspundere funcțională: AMDEC/FMEA, arbori de defectare, diagrame cauză-efect, risc

### Context și abordări

- Calitatea, fiabilitatea și securitatea sunt **esențiale** pentru **sistemele de mare răspundere funcțională** (nucleare, militare, chimice, aerospațiale). Exemple de catastrofe: **Bhopal, India (1984)** – uzină chimică; **Cernobîl (1986)**; **naveta Challenger (1986)**; **Fukushima (2011)**.
- Abordările se clasifică în **apriori / aposteriori** și **directe / inverse**.
- **Apriori**: pornind de la **evenimentele critice**, analistul caută **procesele care conduc la ele**. Este utilă în **proiectare**.
- **Aposteriori**: apare **ca urmare a unui eveniment critic**, în **încercările seriei zero** sau **în exploatare**. Trebuie să devină mijloc de **detecție precoce**.
- **Directă**: **de la cauze la efecte**.
  - Se pornește de la o **listă exhaustivă a defectărilor**, se caută efectele lor și se clasifică după criticitate.
  - Corecțiile vizează întâi defectările cele mai critice.
  - Metoda tipică: **AMDEC/FMEA**.
- **Inversă**: **de la efecte la cauze**.
  - De la evenimentul critic se identifică progresiv **evenimentele primare**.
  - Metoda tipică: **arborii de defectare**, care țin cont și de factorii exteriori (**umani, de mediu**).
- Formatul de analiză recomandat este **tabelar**; poate fi și grafic (arbori de evenimente, arbori de decizie).

### AMDEC / FMEA / FMECA

- **AMDEC** = Analyse des Modes de Défaillance, de leurs Effets et de leur Criticité; **FMEA** = Failure Mode and Effects Analysis; **FMECA** = Failure Mode, Effects and **Criticality** Analysis (**FMEA + analiza criticității**).
- Metoda presupune **enumerarea exhaustivă a modurilor posibile de defectare ale tuturor componentelor** și a **consecințelor** lor **la nivel de componentă, subsistem, sistem**.
- Este utilă în studiile de **securitate și fiabilitate**, dar și de **mentenabilitate și testabilitate**. Se completează cu o **analiză cantitativă a criticității** (estimarea riscurilor).
- **Etapele AMDEC (6)**:
  - (1) **cerințele sistemului și condițiile limită**;
  - (2) **enumerarea subsistemelor și a componentelor**;
  - (3) **modurile de defectare** ale fiecărei componente, **simptomele** și **metodele de detecție**;
  - (4) **efectele** asupra componentei, componentelor vecine, subsistemului, sistemului;
  - (5) **probabilitățile** modurilor și **estimarea riscurilor**;
  - (6) **analiza detaliată a modurilor critice** și soluții de eliminare (minimizare) a efectelor lor.
- **Formularul AMDEC** are coloanele: element; mod de defectare; cauza; simptome; metode de detecție; efecte locale (inclusiv defectările de mod comun) și asupra sistemului; probabilitate; **grad de criticitate**; măsuri de reducere; observații.
- **Istoria FMEA**: **1963 – NASA**; 1965 – aeronautică; **1975 – nuclear**; **1977 – industria auto (Ford)**; **1980 – standardizare în Germania**; 1990 – alte industrii; **1996 – FMEA de sistem**.
- **RPN = S × O × D**:
  - **S** = Severity (gravitatea, „How bad?”);
  - **O** = Occurrence (frecvența, „How often?”);
  - **D** = Detection („How good is the method at detecting?”);
  - fiecare factor se notează **de la 1 la 10**; la detecție **nota mare = detecție slabă** (control „None” ⇒ D = 10).
  - Ciclul: detectarea modului → S → O → D → RPN → acțiuni → RPN revizuit.
  - Exemplu: S = 5, O = 7, D = 9 ⇒ RPN = 315.
- **Criticitatea** se exprimă practic prin **S × O**; un RPN mic poate ascunde o severitate mare.
- **Matricea de criticitate** combină probabilitatea (A – Frequent … E – Extremely unlikely) cu clasa de severitate (**I – Catastrophic, II – Critical, III – Marginal, IV – Minor**).
- **Formularul FMEA de proiect**: funcție → mod de defectare → efect → Sev → cauze → Occ → controale curente → Det → RPN → acțiuni → responsabil și termen (există și în variantă **PDCA**).
- **Cei 10 pași ai FMEA**: (1) facilitator și echipă; (2) programare și domeniu; (3) documentare; (4) analiză până la acțiunile recomandate; (5) intrări pentru DVP&R / Process Control Plan; (6) analiza cu managementul; (7) actualizarea urmăririi; (8) executarea acțiunilor și reevaluarea riscului; (9) aprobarea FMEA critice ale furnizorilor; (10) risc acceptabil, arhivare.

### Arbori de defectare

- **Definiție**: un **arbore de defectare** este o **diagramă logică** care stabilește **relația dintre defectarea critică a sistemului (evenimentul critic)** și **mulțimea evenimentelor (defectărilor) primare**. Evidențiază **efectul cumulativ** al defectărilor, propagat prin **porți logice** (ȘI, SAU) până la evenimentul critic.
- **Etapele (4)**:
  - (1) **definirea sistemului**: analiză **AMDEC**, **condițiile limită** și **evenimentul critic**;
  - (2) **construcția arborelui**, de la defectare spre contributorii de nivel 1, 2… până la evenimentele de bază;
  - (3) **evaluarea calitativă și cantitativă**;
  - (4) **măsuri corective**.
- Arborele permite **evaluarea cauzelor** unui eveniment critic și **evaluarea cantitativă a probabilității** lui de apariție.

| Simbol eveniment | Semnificație |
|---|---|
| **cerc** | **defectare primară (eveniment de bază)**, cu modurile de defectare și frecvența cunoscute |
| **dreptunghi** | eveniment rezultat din **combinarea evenimentelor primare prin porți logice** |
| **pentagon („casă”)** | eveniment **care este de așteptat în mod normal să apară** |
| **romb** | eveniment **nedezvoltat** până la cauze (lipsă de informații sau fără interes) |
| **elipsă** | **eveniment condițional**: condiție aplicată unei porți |
| **romb dublu** | eveniment nedezvoltat care **necesită dezvoltări ulterioare** |
| **triunghi** | **transfer** spre / de la altă parte a arborelui |

| Poartă | Ieșirea apare dacă… |
|---|---|
| **ȘI** | apar **toate** intrările |
| **SAU** | apare **cel puțin o** intrare |
| **de inhibare (hexagon)** | cauza produce efectul doar **dacă e satisfăcută condiția de inhibare** (din elipsă) |
| **ȘI cu prioritate** | intrările apar **într-o ordine prestabilită** |
| **SAU exclusiv** | apare **una și numai una** dintre intrări |
| **specială (pătrat)** | orice altă combinație, notată în poartă |
| **de întârziere** | ieșirea apare **după un timp dat** |
| **de vot k/n** | apar cel puțin k din n intrări |

- **Evaluarea cantitativă** (evenimente independente):
  - **ȘI: P = P(1)·P(2)**;
  - **SAU: P = P(1) + P(2) − P(1)·P(2) ≅ P(1) + P(2)**, pentru probabilități mici.
  - Exemplu din curs: SAU(5·10⁻⁵; 10⁻⁴) ≈ 15·10⁻⁵; ȘI cu 5·10⁻⁴ → 75·10⁻⁹; SAU cu 10⁻⁶ ⇒ **P ≈ 1,075·10⁻⁶**.
- **Probabilitățile estimative ale evenimentelor primare**:

| Apreciere | P |
|---|---|
| extrem de improbabilă | 10⁻⁷ |
| foarte improbabilă | 10⁻⁶ |
| improbabilă | 10⁻⁵ |
| puțin probabilă | 10⁻⁴ |
| relativ probabilă | 10⁻³ |
| probabilă | 10⁻² |

- **Tăieturile minimale ale arborelui**: o poartă SAU dă tăieturi separate pentru fiecare intrare; o poartă ȘI combină câte o tăietură din fiecare intrare.
- **Studiul de caz din curs** (sursă, întrerupător, siguranță, servomotor, rezistor):
  - **arborele primar** „supraîncălzirea servomotorului” = SAU(defectarea servomotorului; ȘI(curent excesiv, siguranța nu se întrerupe));
  - **arborele secundar** „servomotorul nu funcționează” folosește o **poartă de inhibare** și un **romb**.

### Diagrame cauză-efect

- Format **grafic** pentru analiza **modului de apariție a evenimentelor critice** și a **consecințelor** lor.
- Este o **combinație între arborii de evenimente și arborii de defectare** (într-o formulare din curs, arbori de defectare și arbori de decizie):
  - **diagrama CAUZĂ** = un **arbore de defectare** cu toate cauzele evenimentului critic;
  - **diagrama EFECT** = secvențele posibile de evenimente după evenimentul critic, asemănătoare **arborilor de decizie**.
- Simboluri:
  - **dreptunghi** = eveniment critic;
  - **dreptunghi cu NU / DA** = **evenimente mutual exclusive**;
  - **porți ȘI, SAU**;
  - **hexagon alungit** = **efectul secvenței** de evenimente;
  - **săgeată** = **direcția propagării**;
  - **triunghi** = **continuarea diagramei**.
- **Redondanța de comutație** (K comutator; A în funcțiune, B rezervă), fără reparare: P(T) = P_a + P_b + P_c, unde:
  - **P_a = P_ō·F_A(T)**: operatorul nu acționează;
  - **P_b = (1 − P_ō)·∫₀ᵀ f_A(t1)·Q_B(t1) dt1**: B nu pornește;
  - **P_c = (1 − P_ō)·∫₀ᵀ f_A(t1)·[1 − Q_B(t1)]·F_B(T − t1) dt1**: B pornește, dar se defectează până la T.

### Analize de risc

- Lanțul analizei: **cauză → activ → reacție → consecință** (financiară, siguranță, mediu, reputație, reglementare).
- Procesul: identificarea pericolelor (**HAZOP**, HAZID, what-if) → evaluarea riscului → **FMECA** pentru sistemele critice → reducerea riscului până la **ALARP**.
- **Matricea de risc 5 × 5**: **probabilitate (1–5) × consecințe (1–5)**; scorul este **produsul** (1…25).
  - **Low** (verde) → **monitorizare**;
  - **Medium** (galben) → **gestionare agresivă**, alternative;
  - **High** (roșu) → **procese noi sau schimbarea planului de bază**.
- **Scara consecințelor**: **1 Insignificant** (fără răniri); **2 Minor** (prim ajutor); **3 Moderate** (tratament medical); **4 Major** (răniri extinse); **5 Catastrophic** (deces).
- Software: **RAM Commander** (MIL-217, FIDES, RBD, Markov, FMEA, FTA); **FavoWeb – FRACAS** (Failure Reporting, Analysis and Corrective Actions System).

> ⚠ Abordarea **directă** (cauze → efecte) are ca metodă tipică **AMDEC/FMEA**; abordarea **inversă** (efecte → cauze) are **arborii de defectare**.

> ⚠ **RPN = S · O · D**, fiecare între 1 și 10; un D mare înseamnă detecție slabă. **FMECA = FMEA + criticitate.**

> ⚠ **Diagrama cauză-efect = combinația dintre arborii de evenimente și arborii de defectare** (răspunsul validat la grile).

> ⚠ În tabelul românesc: **elipsa = eveniment condițional**, **pentagonul = eveniment normal așteptat**, **rombul = eveniment nedezvoltat**, **cercul = defectare primară**. În unele tabele englezești elipsa marchează „Top Event”.
