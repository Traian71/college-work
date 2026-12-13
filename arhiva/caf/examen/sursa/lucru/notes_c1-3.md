# CAF – Calitate și Fiabilitate (prof. Ioan C. Bacivarov, ETTI-UPB) – Notițe Cursurile 1–3

> Notițe dense, în ordinea slide-urilor (nr. slide între paranteze: [S7] = slide 7). Sursa: „CAF - Curs 1.pdf” (43 slide-uri), „CAF - Curs 2.pdf” (57), „CAF curs 3 - 2026.pdf” (49). Toate slide-urile au fost văzute ca imagini, nu doar textul extras.
> „⚠ GRILĂ” = fapt care arată ca o țintă evidentă de întrebare cu variante.

---

## CURSUL 1 – Introducere: calitatea și laturile ei, standardizare, standarde de certificare a sistemelor de management

### Prezentare titular [S1–S6]
- [S1] Curs „CALITATE și FIABILITATE”, Prof. univ. dr. ing. **Ioan C. BACIVAROV**, Dep. **Tehnologie Electronică și Fiabilitate (TEF)**, Facultatea ETTI, UPB. Copyright © ICB 2026–2027.
- [S2] Bacivarov = **Directorul Laboratorului „EUROQUALROM”** (Laboratorul „Calitate, Fiabilitate și Tehnologii Informatice”); a dezvoltat programe universitare și postuniversitare în calitate și siguranță în funcționare (fiabilitate, mentenabilitate, securitate) în ETTI în ultimele **4 decenii**.
  - Directorul Masteratului **„Ingineria calității și siguranței în funcționare în electronică și telecomunicații” (ICSFET)** – www.euroqual.pub.ro; admitere anticipată – **mai 2027**.
- [S3] Președintele **Comitetului Român de Standardizare „Dependability – Siguranța în funcționare” (NTC144-IEC-ASRO)** – www.asro.ro.
  - ⚠ GRILĂ **ASRO/CT144** – domeniu: **standardizarea în domeniul dependabilității** (fiabilitate, mentenabilitate, disponibilitate, mentenanță, sprijin logistic de mentenanță). Standardele furnizează metode sistematice și instrumente pentru evaluarea dependabilității și managementul echipamentului, serviciilor, sistemelor **pe tot parcursul ciclului de viață** (programe de management al fiabilității, încercări și tehnici analitice, dependabilitatea software-ului și a sistemului, costurile ciclului de viață, analize tehnice de risc, managementul riscului).
  - Președintele **ARASEC = Asociația Română pentru Asigurarea Securității Informației** (www.arasec.ro) – „promovează și susține activitățile de securizare a informației în concordanță cu normele legale în vigoare”. Site-uri coordonate: Securitatea informațiilor, Securitatea cibernetică, Securitatea rețelelor, Criminalitatea informatică.
- [S4] Diseminare: **RAISA – Romanian Association for Information Security Assurance** (www.raisa.org); revista **IJISC – International Journal of Information Security and Cybercrime** (www.ijisc.com); conferința **CyberCon Romania** (cybercon.ro).
- [S5] ⚠ GRILĂ Scientific Chairman al **International Conference „Quality and Dependability” – CCF (din 1990)** (ccf-quality-conference.com; ex. ediția a 16-a, CCF 2018, Sinaia, IEEE).
- [S6] Editor-in-Chief / Editor la reviste internaționale: Quality Engineering, „Quality – Access to Success” (21 years), „Asigurarea Calității – Quality Assurance” (SRAC), IJISC.

### Organizare disciplină [S7]
- Participarea la **laborator** și la **lucrarea finală** sunt **OBLIGATORII**. Lucrarea finală: **15 decembrie 2026, ora 13, sala A01**.
- Cursuri: 6, 20 oct; 3, 10, 17, 24 nov 2026. Laboratoarele se finalizează prin colocviu/discuție individuală în **S12 și S13**.
- Curs: Prof. Univ. Emeritus dr. ing. Ioan Bacivarov; Laborator: As. Arghirescu Sebastian; forum Moodle / www.euroqual.pub.ro.
- **PUNCTAJ: 40% laborator; 40% lucrarea finală; 20% teme de casă (4 teme)**; bonusuri pentru răspunsuri la curs și laborator. Notele de lab/teme: conținutul referatelor (mai ales răspunsurile la întrebări), originalitate, predare la timp.

### Motivație – sisteme de mare răspundere [S8]
- Calitatea, fiabilitatea și securitatea sunt **ESENȚIALE** pentru **sistemele de mare răspundere funcțională** (nucleare, militare, chimice, aerospațiale etc.), ale căror defectări pot avea urmări importante economic, ambiental sau asupra vieților umane.
- ⚠ GRILĂ Catastrofe tehnice celebre (an!): **Cernobîl (1986)**; **Naveta spațială Challenger (1986)**; **Uzina chimică Bhopal – India (1984)** („Bhopal gas tragedy”); **Uzina nucleară Fukushima – Japonia (2011)**.

### Calitatea sistemelor/serviciilor livrate [S9–S10]
- [S9] Calitatea este **esențială pentru succesul unei întreprinderi/companii**, alături de: **performanțele tehnice; cererea pe piață; cost**.
- Beneficiarul apreciază performanțele tehnice și utilitatea sistemelor/serviciilor și sub aspectul **raportului calitate/preț**.
- [S9] Figură **„Cost of Quality”** (Quality-One, 2015) – ⚠ GRILĂ costurile calității:
  - **Cost of Good Quality** (costul calității bune) = **Prevention** (prevenire) + **Appraisal Costs** (evaluare/inspecție).
    - Prevention: APQP, FMEA, FTA, Process Capability, Variation Reduction, Lessons Learned, Education/Training → *Problem/Cause Preventive Action*.
    - Appraisal: Incoming Inspection, In-process Inspection, Final Inspection, Calibration, Auditing, Registration Costs → *Problem/Cause Detection*.
  - **Cost of Poor Quality** (costul non-calității) = **Internal Failure** (defectări interne) + **External Failure** (defectări externe).
    - Internal Failure: Process Delay, Rework, Scrap, Retest/Validation, 8D/RCA/CAPA, Downtime, Loss of Capacity → *Problem Solving/Corrective Action*.
    - External Failure: Customer Returns, Warranty, Loss of Customer Sales, Sort & Repair at Customer, Lower Quality Scores → *Problem Solving/Corrective Action* (buclă de feedback înapoi spre prevenire).
- [S10] ⚠ GRILĂ **Definiția CALITĂȚII**: „**CALITATEA reprezintă ansamblul caracteristicilor unui sistem / serviciu care-i conferă aptitudinea de a satisface necesitățile exprimate/implicite.**”
- „CALITATEA evidențiază **gradul în care un sistem își îndeplinește funcțiunea cerută**, în condițiile îndeplinirii unor **constrângeri** funcționale, tehnice, tehnologice, socio-economice, ambientale ș.a. legate de realizarea și utilizarea sistemului/serviciului respectiv.”

### Constrângeri, standarde, certificare [S11]
- **Constrângerile** sunt evidențiate prin **standarde / normative**, iar respectarea lor este verificată printr-un **proces de certificare**.
- ⚠ GRILĂ Normative ce guvernează **certificarea sistemului de management**:
  - **ISO 9001** – certificarea sistemului de management al **calității**;
  - **ISO 14001** – certificarea sistemului de management al **mediului (ambientală)**;
  - **ISO 45001** – certificarea sistemului de management al **sănătății și securității ocupaționale**;
  - **ISO 27001** – certificarea sistemului de management al **securității informaționale**.

### Ciclul de viață al produselor (CVP) [S12]
- Proiectarea/analiza unui sistem trebuie efectuată având în vedere **întreg ciclul de viață al produselor (CVP)**.
- ⚠ GRILĂ În standardul **SR ISO/TS 14048:2005** ciclul de viață este definit ca: „**etape consecutive și intercorelate ale unui sistem / produs, de la achiziția materiilor prime / componentelor până la casarea / eliminarea finală**”.
- Calitatea este o problemă **tehnică** (asigurare, control), dar și **managerială, tehnologică, de certificare** etc.
- Notă: la CAF se abordează doar **aspecte tehnice legate de controlul calității**; aspectele manageriale și de certificare – în detaliu la **Masteratul ICSFET**.
- Figuri: „Product Life Cycle Management” (ANECTO) cu 13 etape: 1 Design, 2 Reliability Prediction Analysis, 3 FMEA, 4 Prototypes, 5 Functional Test Development, 6 Environmental Stress Testing, 7 Compliance Testing, 8 Production/Ship, 9 Infancy Test Analysis, 10 Sample Testing for Reliability, 11 Extensive Field Failure Analysis, 12 Consult on on-going cost reduction, 13 Manage to End of Life.
  - „Asset and Configuration Management” (ciclu ~**3–4 ani** pentru echipamente IT): Purchase → Initial Install → Maintenance → Removal from Service → Final Disposal.

### Managementul calității – Ciclul PDCA / Roata lui Deming [S13]
- **Managementul calității** are în vedere **optimizarea relațiilor cauză–efect**.
- ⚠ GRILĂ Posibil prin **Ciclul P.D.C.A. = Roata lui Deming**:
  - **P – Plan** = planifică, analizează ce trebuie să faci (plan a change or test, aimed at improvement);
  - **D – Do** = execută, realizează (carry out the change/test, preferably at a small scale);
  - **C – Check** = verifică (study the results: what did we learn, what went wrong?);
  - **A – Act** = acționează; acțiunea înseamnă **îmbunătățire, creștere de calitate** (adopt the change, abandon it, or run through the cycle again).
- ⚠ GRILĂ Notă: **Ciclul Deming stă la baza implementării tuturor standardelor moderne privind certificarea sistemelor de management.**

### CALITATEA ȘI LATURILE EI [S14] (schemă-cheie)
- CALITATE (Quality / Qualité) se împarte în:
  - **la t = 0**: **CONFORMITATE** (Conformity / Conformité);
  - **în timp**: **FIABILITATE** (Reliability / Fiabilité), **MENTENABILITATE** (Maintainability / Maintenabilité), **SECURITATE** (Safety/Security / Sécurité).
- Fiabilitate + Mentenabilitate ⇒ **DISPONIBILITATE** (Availability / Disponibilité).
- Disponibilitate + Securitate (toate laturile dinamice) ⇒ **SIGURANȚĂ ÎN FUNCȚIONARE** (Dependability / Sûreté de fonctionnement).

### Latura statică a calității [S15]
- ⚠ GRILĂ **Conformitatea** (eng. conformity, fr. conformité) = **Calitatea la momentul t = 0** (când sistemul este livrat beneficiarului). Este **latura statică** a calității. (Ex.: „Product Conformity Certificate” – MCERTS.)

### Laturile dinamice ale calității [S16–S27]
- [S16] ⚠ GRILĂ **Fiabilitatea** (engl. *reliability*, fr. *fiabilité*) = „**probabilitatea** ca un sistem (considerat în sens larg: componentă, bloc funcțional/subsistem, echipament) să-și îndeplinească **funcțiunea** pentru care a fost proiectat și realizat, într-o **perioadă de timp prestabilită (durata misiunii)**, funcționând într-un **ansamblu de condiții de utilizare dinainte precizate**.”
- [S17] Orice **studiu de fiabilitate** trebuie să aibă în vedere:
  1. definirea riguroasă a **conceptului de bună funcționare** a sistemului (inclusiv a **criteriilor de defectare**);
  2. precizarea **condițiilor de funcționare** (laborator, aparatură mobilă, mediul naval etc.) – inclusiv **gama temperaturilor** de funcționare permise, de ex. **între −20 și +60 °C**;
  3. stabilirea **duratei de funcționare** estimate (în anumite condiții de funcționare și de mentenanță).
  - (Imagini: circuit integrat ars pe PCB, termografii ale capsulelor – hot spots.)
- [S18] ⚠ GRILĂ **Mentenabilitatea** (engl. *maintainability*, fr. *maintenabilité*) = „**aptitudinea** unui echipament/sistem ca în condiții date de utilizare să fie **menținut sau restabilit** în starea de a-și îndeplini funcția impusă (într-un interval de timp prestabilit), atunci când activitățile de mentenanță sunt efectuate în condiții date și utilizând proceduri și mijloace prescrise în **manualul de mentenanță**.”
  - Conceptul se referă la **cât de bine (de ușor) poate fi menținut și restabilit** echipamentul în perioada de utilizare.
  - ⚠ GRILĂ Normativ mentenabilitate: **SR CEI 60706:1998 – Ghid de mentenabilitate a echipamentelor**.
- [S19] În **Dicționarul Oxford**, *maintainability* = calitatea de a fi ușor menținut, capabilitatea de a fi menținut (într-o stare prestabilită); „menținut” = „păstrat în aceeași stare de funcționare”.
  - Diagramă **„Ways to improve maintainability”**: increase in automatic test equipment use; design of built-in test points; use of reduced-maintenance parts; improvement and number of detailed troubleshooting manuals; easier access for maintenance; increase in self-checking features; discard-at-failure maintenance.
- [S20] ⚠ GRILĂ **Mentenanța** = „ansamblul de **activități tehnico-organizatorice** care au ca scop menținerea sau restabilirea unui sistem într-o stare specifică pentru ca acesta să fie în măsură de a asigura funcțiunea cerută.”
  - Conform **EN 13306:2001**: mentenanța = „ansamblul tuturor **acțiunilor tehnice, administrative și de management**, în timpul ciclului de viață al unui echipament/sistem, destinate menținerii sau restabilirii acestuia într-o stare în care să-și poată îndeplini funcția cerută.”
  - (Atenție: **mentenabilitate = aptitudine/proprietate** a sistemului; **mentenanță = ansamblu de activități/acțiuni**.)
- [S21] ⚠ GRILĂ **Disponibilitatea** (engl. *availability*, fr. *disponibilité*) = „probabilitatea ca un sistem să-și îndeplinească funcțiunea pentru care a fost proiectat și realizat, funcționând într-un ansamblu de condiții de utilizare dinainte precizate, **la un moment de timp dat**.”
  - Precizări ⚠ GRILĂ:
    - **R(1000) = 0,99** ⇒ funcția de fiabilitate (probabilitate de funcționare corectă) este 0,99 **în intervalul [0, 1000] ore**;
    - **A(1000) = 0,99** ⇒ funcția de disponibilitate este 0,99 **la momentul de timp t = 1000 ore** (sistemul e disponibil la acel moment).
  - Diferența cheie: fiabilitatea = pe **interval**; disponibilitatea = la **un moment**.
- [S22] Disponibilitatea – cuantificată prin **A(t) – funcția de disponibilitate** și **A – coeficientul de disponibilitate**; **importantă pentru caracterizarea sistemelor/rețelelor de telecomunicații**.
  - ⚠ GRILĂ Tabel Reliability – Maintainability → Availability:
    - Reliability **constantă**, Maintainability **scade** → Availability **scade**;
    - Reliability **constantă**, Maintainability **crește** → Availability **crește**;
    - Reliability **crește**, Maintainability **constantă** → Availability **crește**;
    - Reliability **scade**, Maintainability **constantă** → Availability **scade**.
- [S23] ⚠ GRILĂ **Securitate = lipsa ieșirilor periculoase**:
  - **Safety** (nivel **hardware**);
  - **Security** (nivel **software**).
  - ⚠ GRILĂ **Securitate cibernetică** = „starea de normalitate rezultată în urma aplicării unui ansamblu de **măsuri proactive și reactive** prin care se asigură **confidențialitatea, integritatea, disponibilitatea, autenticitatea și nonrepudierea** informațiilor în format electronic, a resurselor și serviciilor publice sau private, din spațiul cibernetic.” (5 proprietăți: C-I-D-A-N.)
  - Măsurile proactive și reactive pot include: **politici, concepte, standarde și ghiduri de securitate, managementul riscului, activități de instruire și conștientizare, implementarea de soluții tehnice de protejare a infrastructurilor cibernetice, managementul identității, managementul consecințelor**.
- [S24] (repetă măsurile proactive/reactive) – imagine „Your data safety”: data virus, malicious software, virus, software failure, human error, hacking, spyware, cyber attacks, password cracking, fraud, theft, adware, trojan, cybercriminals, system penetration, cyberstalking.
- [S25] ⚠ GRILĂ **Survivabilitate** = „**capacitatea** unui sistem/echipament sau proces de a-și **continua îndeplinirea funcției cerute după evenimente catastrofice** naturale (cutremure, incendii, inundații, catastrofe nucleare, chimice) sau provocate de om (atacuri militare, terorism clasic sau cibernetic etc.)”.
  - Diagramă „Crew Survivability”: React to Hazards; Vulnerability Reduction; Identify & Control Hazards (protect survivability equipment from hazards should they occur, e.g. MMOD penetration; protect crew from hazards; vulnerability reduction).
- [S26] ⚠ GRILĂ **Reziliența / survivabilitatea infrastructurilor cibernetice** = „capacitatea componentelor infrastructurilor cibernetice de a **rezista unui incident sau atac cibernetic** și de a **reveni la starea de normalitate**.”
  - Diagramă „ceapa” survivabilității (vehicul militar): Don't be seen → Don't be targeted → Don't be hit → Don't be penetrated → Don't be killed (reducerea semnăturii vizuale/acustice/termice/radar, jammere optice/laser/radar, fum multispectral, momeli IR, blindaj reactiv/pasiv/activ, materiale, coatings, shaping).
- [S27] ⚠ GRILĂ **Siguranța în funcționare** (*dependability*, *sûreté de fonctionnement*) = „un **concept integrator** care are în vedere **componentele dinamice ale calității, în interacțiunea acestora**: disponibilitate, fiabilitate, mentenabilitate, survivabilitate ș.a.”
  - Diagramă Dependability = Security + Availability + Reliability + Safety + Resilience.
  - Cărți: „Dependabilitatea sistemelor informatice” (G. Petrică, S.-D. Axinte, I.C. Bacivarov); „Fiabilitatea și mentenabilitatea sistemelor electronice” (A. Bacivarov, I. Bacivarov, A. Mihalache).

### Standardizarea în domeniu [S28–S33]
- [S28] ⚠ GRILĂ Standarde gestionate **la nivel global** de:
  - **ISO – International Organization for Standardization** (www.iso.org);
  - **IEC – International Electrotechnical Commission** (www.iec.ch) (în română: CEI);
  - **la nivel național**: **ASRO – Asociația de Standardizare din România** (www.asro.ro).
  - Pentru curs: **Comitetul tehnic ASRO 144 – Dependability / Siguranță în funcționare** (Președinte: Prof. Ioan Bacivarov) – standarde pentru proiectarea și optimizarea sistemelor electronice și de telecomunicații.
- [S29] **Exemplu de standard**: ⚠ GRILĂ **SR EN 61078 / CEI 61078**, indice de clasificare **U 33** – „**Tehnici de analiză pentru siguranța în funcționare. Metoda diagramei de fiabilitate**” (Analysis techniques for dependability – Reliability block diagram method / Techniques d'analyse de la sûreté de fonctionnement – Méthode du diagramme de fiabilité).
  - Elaborat de **Comitetul Tehnic nr. 144 – Fiabilitate, Mentenabilitate, Mentenanță**: Președinte Ioan Bacivarov; Secretar Mihaela Călinescu (ASRO); membri: Rodica Balaban (IPA), Marius Bâzu (ICCE), Rodica Giurconiu (Băneasa SA), Iulia Profeta (ESSEX SA).
  - ⚠ GRILĂ În titlu: **SR = standard român; EN = normă europeană; CEI = elaborat de Comitetul Electrotehnic Internațional**.
- [S30] Standardele sunt necesare pentru **proceduri/linii directoare comune la nivel global**, inclusiv pentru problemele generate de **pandemia Covid-19**. Infografic **UNIDO 2020** (legat de ODD/SDG 2, 3, 8, 9, 12, 15, 17):
  - controlul calității și testarea produselor asigură că echipamentele medicale sunt adecvate scopului (SDG 3);
  - infrastructura de calitate asigură identificarea și utilizarea standardelor relevante, **măsurarea precisă (metrologie)** și oferă **atestarea (acreditarea)** rezultatelor fiabile ale testelor (SDG 9);
  - infrastructura de calitate contribuie la atenuarea efectelor crizei și asigură furnizarea serviciilor esențiale;
  - practicile de igienă și standardele de siguranță alimentară – esențiale pentru aprovizionarea cu alimente sănătoase (SDG 2);
  - standardele de management al riscului și de **continuitate a activității** – esențiale pentru producerea neîntreruptă a bunurilor esențiale (SDG 12);
  - standardele ajută la gestionarea deșeurilor periculoase (medicale, infectate) crescute (SDG 15);
  - comerțul are rol în disponibilitatea medicamentelor, produselor medicale și echipamentelor de protecție (SDG 8); cooperarea internațională e esențială (SDG 17).
- [S31] **Protecția consumatorilor** – foarte importantă la nivelul UE și mondial.
  - ⚠ GRILĂ Nou comitet proiect **ISO/PC 329** – **investigarea accidentelor suferite de consumatori** (vătămări fizice sau deces) în utilizarea produselor, serviciilor, facilităților; scop: investigarea tipurilor de accidente, **prevenirea reapariției** lor, contribuția la siguranța și protecția consumatorilor.
- [S32] ⚠ GRILĂ **Standardizarea poate fi de două tipuri**:
  - **voluntară** (pentru **majoritatea** standardelor);
  - **obligatorie** (pentru standarde vizând **sănătatea, securitatea, protecția vieții** ș.a.).
  - În activitatea oricărei organizații un loc aparte îl ocupă **cunoașterea și respectarea legilor, reglementărilor și standardelor**; respectarea **legilor și reglementărilor este obligatorie**, permițând funcționarea pe piață.
- [S33] Aplicarea unui **standard național** poate deveni **obligatorie numai** conform prevederilor unei **reglementări tehnice adoptate**, când considerente de **ordin public, protecție a vieții, sănătății și securității persoanelor fizice, a mediului și de apărare a intereselor consumatorilor** o fac necesară (în contextul României ca țară semnatară a Tratatului de aderare la UE).
  - **Aplicarea voluntară** = asumarea **pe proprie răspundere** a aplicării standardelor → ridică responsabilitatea managementului, a concepției, proiectării, realizării și comercializării produsului.
  - ⚠ GRILĂ Conceptul de **globalizare** se bazează pe: **respectarea reglementărilor tehnice, aplicarea voluntară a standardelor și a procedurilor de evaluare a conformității identice sau compatibile**.

### Standarde internaționale ce permit CERTIFICAREA SISTEMELOR DE MANAGEMENT [S34–S43]
- [S34] ⚠ GRILĂ **Familia ISO 9000 – certificarea sistemelor de management al CALITĂȚII**:
  - **SR EN ISO 9000:2015** – SMC. **Principii fundamentale și vocabular**;
  - **SR EN ISO 9001:2015** – SMC. **Cerințe** (standardul după care se certifică);
  - **SR EN ISO 9004:2015** – SMC. **Linii directoare pentru îmbunătățirea performanțelor**.
- [S35] ⚠ GRILĂ **Evoluția standardelor de management al calității** (History of QMS Standards):
  - **1959** – US Department of Defense: standardul **MIL-Q-9858**;
  - **1969** – MIL-Q-9858 revizuit în seria NATO **AQAP**;
  - **1974** – BSI publică **BS 5179** (serie de standarde-ghid);
  - **1979** – BSI publică **BS 5750** și o propune la ISO;
  - **1987** – **ISO publică standardul ISO 9000**;
  - **1994** – prima revizie ISO 9000;
  - **2000** – a doua revizie; **ISO 9002 și ISO 9003 comasate în ISO 9001**;
  - **2008** – a treia revizie ISO 9001 (ISO 9001:2008);
  - **septembrie 2015** – versiunea curentă ISO 9001 (ISO 9001:2015).
- [S36] ⚠ GRILĂ **Familia ISO 14000 – certificarea sistemelor de management al MEDIULUI**: **SR EN ISO 14001:2015** – Sisteme de management al mediului. **Cerințe**.
  - „ISO 14001 Process/cycle” (START = Environmental Policy): Environmental Policy (natura și impacturile de mediu, angajament de îmbunătățire, aspecte legale) → Planning → Objectives & Targets (ținte măsurabile, termen, măsuri antipoluare, conformitate legislativă) → Resources → Awareness (competență, training) → Communication → Documentation & Control → Operational Control → Emergency Planning → Monitoring & Measurement (KPI, calibrare) → Non conformance (acțiuni corective/preventive) → Records → Auditing & Management Reviews → Plans for Continuous Improvement.
- [S37] ⚠ GRILĂ **SR ISO 45001:2018 – ex SR OHSAS 18001:2008** – Sisteme de management al **sănătății și securității ocupaționale**. Cerințe.
  - Ciclul OHSAS 18001: OH&S Policy → Planning → Implementing and Operation → Checking and Corrective action → Management Review → Continual Improvement. (Ex. certificat IQNet conform OHSAS 18001:1999.)
- [S38] ⚠ GRILĂ **SR EN ISO 22000:2015** – Sisteme de management al **siguranței/securității alimentare** („Food Safety System Certification 22000”):
  - specifică **cerințele** pentru un sistem de management al siguranței alimentelor, când o organizație din **lanțul alimentar** trebuie să demonstreze capabilitatea de a **controla pericolele pentru siguranța alimentului**, astfel încât alimentul să fie **sigur în momentul consumului uman**.
- [S39] ⚠ GRILĂ ISO 22000 **integrează principiile sistemului HACCP – Hazard Analysis and Critical Control Points** [Analiza Pericolelor și a Punctelor Critice de Control] și etapele de aplicare elaborate de **Comisia Codex Alimentarius**.
  - Pașii HACCP (figură): 1 Identificarea pericolelor, evaluarea riscurilor; 2 Identificarea CCP (punctelor critice de control); 3 Stabilirea limitelor critice; 4 Monitorizare continuă; 5 Măsuri corective; 6 Verificare/Validare; 7 Documentare/Ținerea evidențelor; + bune practici de igienă.
- [S40] ⚠ GRILĂ **ISO 26000 – Guidelines for social responsibility (SR)** = **responsabilitate socială** (ghid, „Responsabilité sociétale”);
  - **SA8000 Standard – Social Accountability Accreditation Services** (responsabilitate socială; listat pe slide-ul „standarde ce permit certificarea SM”).
  - ISO 26000 – **7 subiecte centrale („7 questions centrales”)**: Organizational governance (guvernanța organizației), Human rights (drepturile omului), Labour practices (relații și condiții de muncă), The environment (mediul), Fair operating practices (loialitatea practicilor), Consumer issues (aspecte privind consumatorii), Community involvement and development (implicarea comunității și dezvoltare locală).
- [S41] ⚠ GRILĂ ISO 26000 – **36 domenii de acțiune („36 domaines d'action”)** grupate pe cele 7 subiecte:
  - Drepturile omului: datoria de vigilență, situații cu risc pentru drepturile omului, prevenirea complicității, remedierea atingerilor, discriminare și grupuri vulnerabile, drepturi civile și politice, drepturi economice, sociale și culturale, principii și drepturi fundamentale la muncă;
  - Relații și condiții de muncă: angajare și relații angajator/angajat, condiții de muncă și protecție socială, dialog social, sănătate și securitate în muncă, dezvoltarea capitalului uman;
  - Mediu: prevenirea poluării, utilizarea durabilă a resurselor, atenuarea schimbărilor climatice și adaptare, protecția mediului, biodiversitate și reabilitarea habitatelor naturale;
  - Loialitatea practicilor: lupta împotriva corupției, angajament politic responsabil, concurență loială, promovarea responsabilității sociale în lanțul de valoare, respectarea drepturilor de proprietate;
  - Consumatori: practici loiale de comercializare/informare/contracte, protecția sănătății și securității consumatorilor, consum durabil, service post-vânzare și rezolvarea reclamațiilor, protecția datelor și vieții private, acces la servicii esențiale, educare și sensibilizare;
  - Comunități și dezvoltare locală: implicarea în comunități, educație și cultură, crearea de locuri de muncă și dezvoltarea competențelor, dezvoltarea tehnologiilor și accesul la tehnologie, crearea de bogăție și venituri, sănătate, investiții în societate.
- [S42] ⚠ GRILĂ **Familia SR ISO/CEI 27000:2015 – Tehnologia informației. Tehnici de securitate. Sisteme de management al SECURITĂȚII INFORMAȚIEI (SMSI)**:
  - **ISO/IEC 27000:2009** – ISMS – **Overview and vocabulary** [SR ISO/CEI 27000:2012 – Privire de ansamblu și vocabular];
  - **ISO/IEC 27001:2015** – ISMS – **Requirements** [SR ISO/CEI 27001:2006 – Cerințe];
  - **ISO/IEC 27002:2015** – **Code of practice** for information security management [SR ISO/CEI 27002:2008 – **Cod de bună practică** pentru managementul securității informației].
- [S43] Prin utilizarea întregii familii de standarde **SMSI**, organizațiile pot dezvolta și implementa un cadru pentru **gestionarea securității propriilor active informaționale** și se pot pregăti pentru o **evaluare independentă** a propriului SMSI aplicat la protecția informației (informația financiară, proprietatea intelectuală, detaliile despre angajați, informația încredințată de clienți sau terți).

#### Rezumat „standard → domeniu” (Curs 1) ⚠ GRILĂ
| Standard | Domeniu / rol |
|---|---|
| ISO 9000:2015 | SMC – principii fundamentale și vocabular |
| ISO 9001:2015 | SMC – cerințe (certificare calitate) |
| ISO 9004:2015 | SMC – linii directoare pentru îmbunătățirea performanțelor |
| ISO 14001:2015 | management de mediu – cerințe |
| ISO 45001:2018 (ex OHSAS 18001:2008) | sănătate și securitate ocupațională |
| ISO 22000:2015 | siguranța alimentară (integrează HACCP, Codex Alimentarius) |
| ISO 26000 | ghid de responsabilitate socială (7 subiecte, 36 domenii) |
| SA 8000 | Social Accountability (responsabilitate socială) |
| ISO/IEC 27000 / 27001 / 27002 | securitatea informației: vocabular / cerințe / cod de bună practică |
| SR ISO/TS 14048:2005 | definiția ciclului de viață |
| SR CEI 60706:1998 | ghid de mentenabilitate a echipamentelor |
| EN 13306:2001 | definiția mentenanței |
| SR EN 61078 (CEI 61078), indice U 33 | metoda diagramei de fiabilitate (RBD) |
| ISO/PC 329 | investigarea accidentelor consumatorilor |
| MIL-Q-9858 (1959), AQAP (1969), BS 5179 (1974), BS 5750 (1979) | precursorii ISO 9000 (1987) |

---

## CURSUL 2 – Evoluția calității, personalități, controlul calității, control statistic de recepție (MIL-STD-105E / ISO 2859), marcaj CE

### Aspectele calității și evoluția ei [S1–S2]
- [S1] Curs 2, prof. Ioan C. Bacivarov, 2026–2027.
- [S2] ⚠ GRILĂ **CALITATEA are în vedere următoarele aspecte: Control** (calitate sub aspectul **conformității**), **Asigurare, Management, Certificare**.
- ⚠ GRILĂ **Evoluția calității** (cuburi incluse unul în altul: **I ⊂ QC ⊂ QA ⊂ TQM**):
  1. **Inspecție (I)**: colectare; sortare, clasificare; acțiuni corective; identificarea surselor de neconformități.
  2. **Controlul Calității (QC)**: elaborarea manualului calității; performanța procesului; autoinspecție; testarea produselor; planificarea de bază a calității; utilizarea statisticii; controlul documentelor.
  3. **Asigurarea Calității (AQ / QA)**: dezvoltarea sistemului calității; planificarea avansată a calității; utilizarea costurilor calității; **FMEA**; **SPC**.
  4. **Managementul Calității Totale (TQM)**: implementarea politicii de calitate; implicarea furnizorilor și a clienților; implicare în toate activitățile; managementul proceselor; măsurarea performanței; lucrul în echipă; implicarea angajaților.

### Personalități / etape istorice [S3–S14]
- [S3] ⚠ GRILĂ **Dr. Walter SHEWHART (1891–1967) – creatorul calității moderne (1924)**; **Diagrame (fișe) Shewhart de control al calității pe fluxul de fabricație** (control charts: linie centrală, UCL – limita superioară de control, LCL – limita inferioară; ex. UCL = 10,860, CL = 10,058, LCL = 9,256; alt exemplu cu zone A/B/C și reguli WECO – „Run rejected: 2 out of 3 consecutive points in Zone A or beyond”, Rule 5).
- [S4] ⚠ GRILĂ **Anii '40 – Dodge și Romig: Planuri de control de recepție al calității** („Sampling Inspection Tables – Single and Double Sampling”; Dodge-Romig Sampling Plans – acceptance sampling).
- [S5] ⚠ GRILĂ **Anii '50 – MIL-STD-105** – standard al apărării SUA care furniza **proceduri și tabele pentru eșantionare prin atribute**, bazat pe teoriile și formulele de inspecție prin eșantionare ale **Walter A. Shewhart, Harry Romig și Harold Dodge** (tabel MIL-STD-105D: Table I – Sample size code letters; Table II-A – Single sampling plans for normal inspection; Ac = acceptance number, Re = rejection number; săgeți: folosește primul plan de sub/deasupra săgeții).
- [S6] ⚠ GRILĂ **Anii '50 – CONTROLUL TOTAL AL CALITĂȚII (TOTAL QUALITY CONTROL – TQC)** – **Dr. Armand FEIGENBAUM (n. 1922)** – cartea „Total Quality Control”.
- [S7] **W. Edwards DEMING (1900–1993)**: „The result of long-term relationships is better and better quality, and lower and lower costs.” / „We have learned to live in a world of mistakes and defective products as if they were necessary to life. It is time to adopt a new philosophy in America.”
  - Diagramă evoluție: **Quality Control** (Products) → **Quality Assurance** (Processes + Products; certificări, ex. **ISO 9000**) → **Total Quality Management** (Company + Processes + Products).
- [S8] ⚠ GRILĂ **Dr. Joseph M. JURAN (1904–2008)** – Joseph Moses Juran (24 dec. 1904 – 28 feb. 2008), **calitician american de origine română** – contribuții în **Managementul Calității**; **Premiul Român Juran** în domeniul calității.
  - ⚠ GRILĂ **Trilogia Juran („Three universal processes of the Juran Trilogy”)**: **Quality Planning (Design) → Quality Control (during operations) → Quality Improvement**; grafic: zona originală de control al calității, vârf sporadic (sporadic spike), **Cost of Poor Quality = Chronic Waste** (pierdere cronică), Improvement → noua zonă de control al calității; „Lessons learned” → feedback spre planificare.
- [S9] ⚠ GRILĂ **Premiul Român pentru Calitate J. M. JURAN** – bazat pe **MODELUL EFQM** (European Foundation for Quality Management):
  - **FACTORI DETERMINANȚI (50%)**: **Leadership (10%)**; Gestionarea personalului (9%); Politică și strategie (8%); Resurse (9%); **Procese (14%)**.
  - **REZULTATE (50%)**: Satisfacția personalului (9%); **Satisfacția clienților (20%)** (cea mai mare pondere); Integrarea în viața colectivității (6%); **Rezultatele operaționale (15%)**.
  - (Verificare: 10+9+8+9+14 = 50; 9+20+6+15 = 50.)
- [S10] ⚠ GRILĂ **Dr. Kaoru ISHIKAWA (1915–1989)** – **diagrama Ishikawa = „Fishbone” (os de pește) = diagrama cauză–efect**: cauze principale (main causes) pe „oase”, cauze de nivel 1, 2, 3, convergând spre **problema de rezolvat (efectul)** aflată în „capul peștelui”.
  - Exemplu IT (Figure 1-1): Computer System (CPU, memory, Disk I/O, expansion cards, OS/drivers), Computing Environment (network I/O, infrastructure services, database environment), Application (resource contention, lock contention, software dependencies), People & Procedures (usage patterns, scheduled jobs, human error, change control) → Problem Description.
- [S11] ⚠ GRILĂ **Dr. Phillip CROSBY (1926–2001)** – contribuții în managementul calității – **Conceptul „Zero defecte”**. Citat: „Quality is the result of a carefully constructed cultural environment. It has to be the fabric of the organization, not part of the fabric.”
- [S12] ⚠ GRILĂ **K. ISHIKAWA (1915–1989)** și **G. TAGUCHI (1924–2012)** (gurus japonezi ai calității).
- [S13] **Henry Ford (1863–1947)**: „There is one rule for the industrialist and that is: Make the best quality of goods possible at the lowest cost possible, paying the highest wages possible.”
- [S14] **Steve Jobs**: „Quality is more important than quantity. One home run is much better than two doubles.”

### Controlul calității – clasificare [S15–S18] ⚠ GRILĂ (4 criterii)
- [S15] **După mărimea părții de lot controlate**:
  - **Control 100%**;
  - **Control prin sondaj (eșantionare)**.
  - Notații: **N – volum lot; D – număr defecte lot; p_lot – proporție defecte lot (inițial necunoscută)**; **n – volum eșantion; d – număr defecte eșantion; p_eșant – proporție defecte eșantion**. Din lot se face **extragere aleatoare** a eșantionului; din p_eșant se face **estimarea** lui p_lot.
- [S16] **După modul înregistrării rezultatelor controlului**:
  - **Control prin atribute** (**decizie dihotomică: go / no go**);
  - **Control prin măsurare**.
  - ⚠ GRILĂ **Derivat din controlul prin măsurare – Metoda Six Sigma** – larg utilizată astăzi.
  - Buclă de control (feedback): Choose control subjects → Establish measurement → Establish standards of performance → Measure actual performance → Interpret actual vs. standard → Take action on difference.
  - ⚠ GRILĂ Distribuția normală: **μ ± 1σ = 68,27%; μ ± 2σ = 95,45%; μ ± 3σ = 99,73%**.
- [S17] **După momentul efectuării controlului**:
  - **Control de recepție** (**inițial**, respectiv **final**);
  - **Control pe fluxul de fabricație**.
  - „QC check flow chart”: raw material → incoming inspection → 1st product confirmation → inspection in production line → finishing production → outgoing inspection → safety performance testing.
- [S18] **După efectul controlului asupra produselor**:
  - **Control destructiv**;
  - **Control non-destructiv** (ex. termografie în infraroșu – sursă de căldură, cameră IR, detectarea defectului intern; inspecție cu raze X).

### Controlul statistic al calității (conformității) [S19–S24]
- [S19] Definiția calității trebuie să fie suficient de precisă pentru a permite **exprimarea cantitativă**, pe baza măsurărilor asupra performanțelor stabilite prin **specificațiile de fabricație**. Un produs e **calitativ bun** dacă performanțele măsurate se încadrează între **limite de toleranță specificate**.
  - Fie y1, y2, …, yp performanțele produsului; vectorul **y = (y1,…,yp)** ia valori într-un spațiu p-dimensional în care e delimitat un **domeniu de acceptare Δ** (conform toleranțelor). Produsul e bun dacă y ∈ Δ, necorespunzător altfel.
  - ⚠ GRILĂ **Conformitatea produsului** = capacitatea produsului de a-și încadra vectorul y al performanțelor **în interiorul domeniului de acceptare Δ**.
- [S20] ⚠ GRILĂ **„Notable approaches to quality control”** (terminologie – anul primei utilizări – descriere):
  | Abordare | An | Descriere |
  |---|---|---|
  | **Statistical Quality Control (SQC)** | **anii 1940** | aplicarea metodelor statistice (**fișe de control** și **eșantionare de acceptare**) la controlul calității |
  | **Total Quality Control (TQC)** | **1956** | popularizat de **Armand V. Feigenbaum** (articol în Harvard Business Review + carte); implică și alte departamente decât producția (contabilitate, proiectare, finanțe, HR, marketing, achiziții, vânzări) |
  | **Statistical Process Control (SPC)** | **anii 1960** | utilizarea **fișelor de control** pentru monitorizarea unui proces industrial individual și feedback către operatori; inspirat de sistemele de control (automat) |
  | **Company-Wide Quality Control (CWQC)** | **1968** | TQC „în stil japonez” |
  | **Total Quality Management (TQM)** | **1985** | mișcare a calității originară în **Departamentul Apărării al SUA (DoD)**; folosește (parțial) tehnici SQC pentru îmbunătățirea organizațională continuă |
  | **Six Sigma (6σ)** | **1986** | SQC aplicat strategiei de business; **originat de Motorola** |
- [S21] Flux control calitate (process plan, inspection plan, purchase raw material, receiving inspection PASS/FAIL, job package, first piece inspection, in-process inspection, SPC, final inspection, REJECTED, livrare la client).
- [S22] „Stringent and systematic quality control system” (exemplu de firmă): 1 inspecție de rutină și testare pe eșantioane a materiilor prime, semifabricatelor și produselor finite; 2 departament de control al calității cu testeri calificați; 3 centru de metrologie de stat (Wuxi) care verifică periodic echipamentele; 4 departamentul de vânzări face sondaje privind feedback-ul clienților. **Acreditat cu ISO/TS 16949:2009 Quality Management System** (standard SMC pentru industria **auto** – precizare care nu e pe slide; azi înlocuit de IATF 16949). Titlu slide: **TOTAL QUALITY CONTROL – TQC**.
- [S23] ⚠ GRILĂ **Formalizarea matematică a controlului statistic** = **teoria verificării ipotezelor statistice**:
  - asupra unui indicator de conformitate **θ** se formulează **ipoteza nulă H0** (θ aparține domeniului **D_A**) și **ipoteza alternativă H1** (θ ∈ **D_R**); nu e obligatoriu ca D_A ∪ D_R să acopere toată scara valorilor lui θ;
  - x = vectorul datelor experimentale (cele n măsurări); în spațiul datelor se definesc **domeniul de acceptare Δ_A** și **domeniul de respingere Δ_R**: dacă **x ∈ Δ_A → se acceptă H0**; dacă **x ∈ Δ_R → se respinge H0** (se adoptă H1);
  - dacă Δ_A ∪ Δ_R nu acoperă tot spațiul rezultatelor, **e posibil să nu se ia nicio decizie → eșantionul trebuie mărit**.
- [S24] ⚠ GRILĂ **Două tipuri de erori**:
  - **eroarea de ordinul I** = **respingerea ipotezei H0 când ea este adevărată**;
  - **eroarea de ordinul II** = **acceptarea ipotezei H0 când ea este falsă**.
  - Probabilitățile acestor erori = **riscuri** (8.6): **α = P(x ∈ Δ_R | θ ∈ D_A)**; **β = P(x ∈ Δ_A | θ ∈ D_R)**.
  - Impunând α și β se calculează **criteriul de decizie** și **volumul eșantionului**. Practic, D_A și D_R se reduc la câte o singură valoare: θ1, respectiv θ2.
- [S25] Buclă: Process → Product → Sample → Inspect → Data → Decide → Control (feedback spre proces).

### Planuri de control statistic de tip atributiv [S26–S27]
- [S26] **Volumul eșantionului** și **criteriul de acceptare** al lotului = elementele unui **plan de control de recepție**. În control atributiv rezultatele se sintetizează în **numărul de defective d** din eșantion; Δ_A și Δ_R sunt în spațiul unidimensional **0 ≤ d ≤ n**.
  - Cazul cel mai simplu (**plan simplu**): acceptare dacă **d ≤ A** (**număr de acceptare**); respingere dacă **d ≥ R**, cu **R = A + 1** (**număr de respingere**) – partiție în două domenii complementare.
  - ⚠ GRILĂ (8.7): **α = P(d ≥ R | p = p1); β = P(d ≤ A | p = p2)**.
- [S27] ⚠ GRILĂ **Riscul de ordinul I, α = riscul producătorului** = probabilitatea **respingerii unui lot acceptabil**; **riscul de ordinul II, β = riscul beneficiarului** = probabilitatea **acceptării unui lot necorespunzător**.
  - ⚠ GRILĂ **Valori tipice: α = 5% (producător), β = 10% (beneficiar)**.
  - Numărul de defective din eșantion = **variabilă aleatoare discretă** (analogie: bile negre extrase dintr-o urnă cu bile negre și albe).
  - ⚠ GRILĂ În cazul general – **distribuția hipergeometrică** (8.8): **P(d) = C(D,d)·C(N−D, n−d) / C(N,n)**.
  - Dacă extragerea e **de tip bernoullian** (cu **repunere** în lot a fiecărui element) – **distribuția binomială** (8.9): **P(d) = C(n,d)·p^d·(1−p)^(n−d)**.

### Planuri de control prin sondaj la recepție [S28–S30]
- [S28] ⚠ GRILĂ **Tipuri de sondaj: SIMPLU | DUBLU | MULTIPLU**.
  - **Sondaj simplu**: se extrage eșantionul de n produse; se găsesc d defecte; **d ≤ A → lotul se acceptă; d ≥ R → lotul se respinge**.
- [S29] **Sondaj dublu**: se extrage primul eșantion de n1 produse, se găsesc d1 defecte:
  - d1 ≤ A1 → se acceptă; d1 ≥ R1 → se respinge;
  - A1 < d1 < R1 → se extrage al 2-lea eșantion de n2 produse, se găsesc d2 defecte, se calculează **d = d1 + d2**: d ≤ A2 → se acceptă; d ≥ R2 → se respinge.
- [S30] ⚠ GRILĂ **Sondaj multiplu** = **plan dublu repetat până la cel mult 7 eșantioane extrase** (atenție la **sumarea defectelor cu cele din eșantioanele anterioare**!) – organigrama se desenează la laborator.
- [S31] Imagine: „It's about finding defects – Identify and fully correct every error before it becomes a disaster.”

### Caracteristicile planurilor de control prin sondaj [S32–S37]
- [S32] ⚠ GRILĂ **1. CARACTERISTICA OPERATIVĂ (CO)** – evidențiază **capacitatea de discriminare** a planurilor de control al calității. Grafic **Pacc = f(p [%])**:
  - **[0, p1] = zona de acceptare**; **[p2, 100] = zona de respingere**; între p1 și p2 – **„zona RISC”** (de indiferență);
  - **p0 = procentul de defecte unde Pa = 0,5**;
  - **LQ** (calitatea limită) = nivelul de la care **cumpărătorul nu mai acceptă lotul**;
  - **AQL** (nivel de calitate acceptabil) = proporția de defecte la care **Pa = 1 − α**;
  - **α = riscul de ordin 1 (al producătorului)**; **β = riscul de ordin 2 (al beneficiarului)**; la p1: Pa = 1−α; la p2: Pa = β.
  - ⚠ GRILĂ CO a planului simplu: **Pa(p) = Σ_{d=0}^{A} P(d | p)**.
- [S33] „An Operating Characteristic (OC) Curve Showing Risks”: **α = 0,05 = producer's risk for AQL**; **β = 0,10 = consumer's risk for LTPD** (Lot Tolerance Percent Defective); Good lots (sub AQL) – **Indifference zone** (între AQL și LTPD) – Bad lots (peste LTPD).
  - ⚠ GRILĂ **CO ideală = control 100%** (treaptă: Pa = 1 pentru p < p0 și 0 peste) vs. **CO reală** (curbă S descrescătoare, cu 1−α la p1, 0,5, β la p2).
- [S34] ⚠ GRILĂ **Corelația AQL – defecte** (AQL se alege în funcție de tipul defectelor):
  | Tipul de defecte | AQL |
  |---|---|
  | **Defecte critice**: pot duce la efecte grave asupra sistemului, sistemelor cu care interacționează, mediului sau factorilor umani | **0,1 (0,01) … 0,4%** |
  | **Defecte majore**: reduc semnificativ utilizarea sistemului | **0,4 … 1%** |
  | **Defecte minore tip A**: reduc puțin utilizarea sistemului | **1,5 … 4%** |
  | **Defecte minore tip B**: privesc aspectul estetic – nu funcționalitatea – produsului | **4 … 10%** |
- [S35] ⚠ GRILĂ **Defectele critice – în special cele legate de electro-securitate – NU sunt acceptate.**
  - ⚠ GRILĂ **Metoda demeritelor** – dezvoltată de organismul japonez de calitate **JUSE** – implică **cuantificarea fiecărei categorii de defecte printr-un număr** și luarea deciziei de acceptare/respingere a produselor/loturilor în funcție de încadrarea între anumite limite („Demerit goods”).
- [S36] IMPORTANT – în urma controlului calității se face și **investigarea și înregistrarea defectărilor**, ca **feed-back pentru îmbunătățirea fabricațiilor viitoare**.
  - Exemplu: **IPC/NPL PCB Assembly Process Failures Survey 2011** (Bob Willis): **Paste Printing 25,48%** (cea mai mare), **Reflow Soldering 22,60%**, Wave Soldering 13,94%, Component Placement 11,54%, Through Hole Assembly 10,58%, Selective Soldering 9,13%, Cleaning 6,73%. (Imagini: CI ars pe PCB, telefoane cu baterii arse.)
- [S37] ⚠ GRILĂ **2. CALITATEA MEDIE LA IEȘIRE – AOQ (Average Output Quality)**: scopul ultim al controlului de recepție este ca numărul de produse defecte care trec de punctul de control (ajung la beneficiar) să fie cât mai mic. În cazul controlului unei succesiuni de loturi, **proporția medie de defective a unui lot recepționat** = caracteristică a planului numită **calitate medie la ieșire, AOQ**. Calitatea se îmbunătățește prin control datorită discriminării între loturile bune (favorizate) și cele necorespunzătoare (împiedicate să ajungă la beneficiar).
  - ⚠ GRILĂ Formula: **AOQ = p · Pa(p)**.
  - ⚠ GRILĂ **Proiectarea unui plan de control prin sondaj la recepție, de tip atributiv**, are în vedere: **tipul sondajului; N – mărimea lotului; riscurile α și β; nivelul de calitate acceptabil AQL și calitatea limită LQ**.

### Standarde în domeniul controlului statistic al calității [S38–S40] (www.sqconline.com) ⚠ GRILĂ
| Standard | Utilizare |
|---|---|
| **MIL-STD-105E** (ANSI/ASQ Z1.4), **ISO 2859** (BS 6001-1) | control statistic **prin atribute** / Sampling plans for attribute data |
| **MIL-STD-414**, **ISO 3951**, BS 6002 | control statistic **prin măsurare** / Sampling plans for measurement data |
| **MIL-STD-1235C** | control statistic **de tip secvențial** / Sampling plans for **continuous production** |
- [S39] ⚠ GRILĂ **Plan de control statistic de tip secvențial – ecuațiile dreptelor**:
  - acceptare: **d ≤ −h1 + s·n**; respingere: **d ≥ h2 + s·n**; între drepte – **zona de indecizie** (se continuă extragerea);
  - **−h1 = lg[β/(1−α)] / {lg(p2/p1) + lg[(1−p1)/(1−p2)]}**;
  - **h2 = lg[(1−β)/α] / {lg(p2/p1) + lg[(1−p1)/(1−p2)]}**;
  - **s = lg[(1−p1)/(1−p2)] / {lg(p2/p1) + lg[(1−p1)/(1−p2)]}** (panta comună a celor două drepte).
  - ⚠ GRILĂ Notă: **la controlul secvențial mărimea eșantionului NU este stabilită apriori**; decizia se ia după încadrarea **binomului (d, n)** între cele două drepte de control (grafic d în funcție de n: zona de respingere sus, zona de indecizie între drepte, zona de acceptare jos; trunchiere).
- [S40] **CONTROLUL STATISTIC AL CALITĂȚII PRIN ATRIBUTE bazat pe MIL STD 105E (ISO 2859)** (carte „An easy approach to acceptance sampling – How to use MIL-STD-105E”, Richard T. Weber; „Military Standard – Sampling procedures and tables for inspection by attributes”, 1989, înlocuiește MIL-STD-105D din 1963).

### Proiectarea planurilor de control statistic (MIL-STD-105E) [S41–S49]
- [S41] ⚠ GRILĂ Pentru un plan de control statistic de recepție prin atribute trebuie specificate (**intrări**):
  - **N** – volumul lotului;
  - **Nc** – **nivelul de control** (gradul de severitate al controlului) care definește în funcție de N o **literă de cod**;
  - **AQL (LCA)** – **nivel de calitate acceptabil**.
  - Se obțin din standard (**ieșiri**): **n** – volumul eșantionului (nr. produse extrase din lot); **A** – număr(ele) de acceptare; **R** – număr(ele) de respingere.
- [S42] ⚠ GRILĂ **Nivelul de control Nc** este stabilit **de comun acord de producător și beneficiar**. În general se utilizează **Nc = II (nivelul uzual)**; standardul are **3 niveluri de control generale (I, II, III)** și **4 niveluri speciale (S1, S2, S3, S4)** → **„Tabelul celor 7 niveluri de control”** conform MIL-STD-105E, ISO 2859.
  - Tabel litere de cod (Volum lot: S-1 S-2 S-3 S-4 | I II III):
    - 2–8: A A A A | A A B
    - 9–15: A A A A | A B C
    - 16–25: A A B B | B C D
    - 26–50: A B B C | C D E
    - 51–90: B B C C | C E F
    - 91–150: B B C D | D F G
    - 151–280: B C D E | E G H
    - 281–500: B C D E | F H J
    - 501–1200: C C E F | G J K
    - 1201–3200: C D E G | H K L
    - 3201–10000: C D F G | J L M
    - 10001–35000: C D F H | K M N
    - 35001–150000: D E G J | L N P
    - 150001–500000: D E G J | M P Q
    - peste 500001: D E H K | N Q R
  - AQL se alege în funcție de tipurile de defecte (tabelul de la S34).
- [S43] MIL STD 105 E: Table A – Sample Size Code Letters; Table B – Single Sampling Plan for General Inspection (Ac – Acceptance number, Re – Rejection number; săgeată în sus/jos = folosește primul plan de deasupra/dedesubtul săgeții).
- [S44] ⚠ GRILĂ **Utilizarea MIL STD 105E – exemplu**: litera de cod → mărimea eșantionului: A=2, B=3, C=5, D=8, E=13, F=20, G=32, H=50, J=80, K=125, L=200, M=315, **N=500**, P=800, Q=1250 (R=2000). Exemplul marcat: **litera N → n = 500**, la intersecția cu coloana AQL aleasă → **Ac = 10, Re = 11** (antetul coloanei nu se vede pe slide; în tabelul standard aceasta este coloana **AQL = 1,0%**).
- [S45] ⚠ GRILĂ **Severitatea controlului: normal / sever (tightened) / redus (reduced)** – diagramă de comutare:
  - Start → **Normal**;
  - Normal → **Tightened**: **2 din 5 loturi consecutive respinse**;
  - Tightened → Normal: **5 loturi consecutive acceptate**;
  - **10 loturi consecutive rămase pe control sever** → săgeată spre ieșirea din schemă (pe slide nu scrie ce urmează; în MIL-STD-105E înseamnă întreruperea inspecției de recepție);
  - Normal → **Reduced** (condiții „AND”): producție constantă (steady), **10 loturi consecutive acceptate**, aprobat de autoritatea responsabilă;
  - Reduced → Normal (condiții „OR”): **un lot respins**; producție neregulată; un lot nu îndeplinește nici criteriul de acceptare, nici pe cel de respingere; alte condiții justifică revenirea.
- [S46] „Table 10-M-1 – Tabulated values for operating characteristic curves for single sampling plans” (curbe CO pentru AQL 0,040 … 10; Pa în funcție de % neconforme sau neconformități la 100 de unități).
- [S47] ⚠ GRILĂ **Severitatea controlului** (text):
  - În ipoteza **absenței unor temeri** asupra calității → **controlul normal**.
  - Dacă există **motive serioase de a suspecta** calitatea → **controlul sever**, care diferă de cel normal prin **micșorarea lui A și R**.
  - a) **Trecerea normal → sever**: când **două loturi din 5 loturi succesive** controlate au fost **respinse la prima prezentare** la control.
  - b) **Reîntoarcerea sever → normal**: când controlul sever efectuat asupra a **5 loturi consecutive** s-a soldat cu **acceptarea tuturor** loturilor.
- [S48] ⚠ GRILĂ Când există **garanții anterioare** asupra calității → se poate trece **de la normal la controlul redus**. Condiții: **nu au fost respinse 10 loturi** din ultimele loturi supuse controlului normal (i.e. ultimele 10 loturi acceptate); **numărul total de produse defecte** găsite în eșantioanele din cele 10 loturi **nu depășește valorile obținute cu ajutorul standardului**.
- [S49] Notă: pentru versiunile **de până în anul 2000** ale MIL-STD-105, inspectorii aveau **„rigle de calcul”** („AQL Inspector's Rule”, conform ANSI/ASQ Z1.4-2003 (R2013) și MIL-STD-105E; planuri single sampling normal/tightened/reduced) pentru calculul rapid al caracteristicilor planului. **La ora actuală se preferă abordările asistate de calculator.**

### Eficacitatea controlului, sistemul de asigurare a calității [S50–S53]
- [S50] **Eficacitatea controlului – „When to inspect”**: depinde de istoricul cu furnizorul, complexitatea produsului, așteptările clientului, cât de ușor poate fabrica reface (re-work).
  - **Early Inspection** (~5% din producție): detectează problemele devreme, dar produsele verificate nu reprezintă livrarea finală – **flexibilitate mare**;
  - **DUPRO (During Production) Inspection** (~50%): detectează problemele la jumătatea producției; produsele verificate ≈ jumătate din cantitate – flexibilitate medie;
  - **Final Inspection** (~100%): detectează problemele după producție; produsele reprezintă cantitatea reală livrată – **flexibilitate mică**, reprezentativitate mare.
  - Pentru proiecte noi se recomandă inspecție early sau DUPRO urmată de una finală.
- [S51] **QAS – Quality Assurance System**: **DQA** (pe slide fără explicitare; uzual Design Quality Assurance), **CE – Component Engineer**, **QE – Quality Engineer**, **IQC – Incoming Quality Control**, **IPQC – In-Process Quality Control**, **OQA – Out-going Quality Assurance**, **CS – Customer Service**, **RMA – Returned Merchandise Authorization**.
- [S52] ⚠ GRILĂ **Controlul calității = parte componentă a unui SISTEM GLOBAL DE ASIGURARE A CALITĂȚII**.
  - Diagramă: 1 QMS Framework – Systems/Processes & Procedures (**ISO 9001:2008, Six Sigma, BMPs**; senior management oversight, assignment of responsibilities, methods of surveillance, quantifiable metrics, continual feedback) → 2 Management responsibilities and functions → 3 Measurement, analysis & clearly defined metrics → 4 (effective gov-contractor communication, trained certified employees, subcontract management system, integrated QMS) → 5 Services delivery (on-time performance, qualified persons, continuous communication, enhanced efficiency, monitor/measure/improve) → „leads to better value solutions”; bucle: implementarea acțiunilor corective și a schimbărilor de proces / feedback, supraveghere, identificarea deficiențelor → **Continuous Process Improvement**.
- [S53] Simboluri utilizate – **cu precădere în țări anglo-saxone** – pentru a evidenția că diferite sub-sisteme au trecut sau nu **controlul de recepție**: „Quality Control PASS”, „Quality Control Approved”, „Rejected”.

### Marcajul CE [S54] ⚠ GRILĂ
- **Marcajul CE este o marcare OBLIGATORIE a unor produse, din cadrul Spațiului Economic European (SEE).**
- Un produs CE este în conformitate cu specificațiile **U.E.** privind **securitatea, siguranța și sănătatea consumatorului, dar și a mediului**.
- **CE = acronimul pentru „conformité européenne” („conformitate europeană”).**
- Marcând produsul cu acest semn, **producătorul declară** că produsul său satisface aceste cerințe.
- **ATENȚIE – asemănător cu „CHINA EXPORT”!** (sigla „China Export” are literele mai apropiate). Anumite produse din China satisfac cerințele europene, dar **afișează marcajul incorect**; altele au **ilegal** marcajul de conformitate imprimat, deși nu sunt conforme sau nu necesită această marcare.
- [S55–S57] Caricaturi „Controlul calității” („Quality contorl”; „The quality controller has tested our latest product – he'll be out of the hospital in a few weeks…”; „Take the afternoon off… I have a production quota to meet.”) – fără conținut nou.

---

## CURSUL 3 – Istoria fiabilității, fiabilitatea și tipurile ei, indicatori de fiabilitate, cada de baie, estimare neparametrică

### Recapitulare + istoria fiabilității în lume [S1–S13]
- [S1] Curs 3 (Copyright © ICB 2025–26).
- [S2] Schema laturilor calității: **la t = 0: CONFORMITATE**; **în timp: FIABILITATE, MENTENABILITATE, SECURITATE (safety/security)** → **SIGURANȚA ÎN FUNCȚIONARE (DEPENDABILITY)**.
- [S3] ⚠ GRILĂ **1816 – poetul Samuel T. COLERIDGE introduce termenul „Reliability”**; „To be reliable” = **a fi de încredere**.
- [S4] ⚠ GRILĂ **Primele cercetări sistematice de fiabilitate – în timpul celui de-al II-lea Război Mondial (1939–1945)**; **apariția fiabilității ca disciplină – în anii '50**.
- [S5] ⚠ GRILĂ Perioada **Războiului Rece din Coreea**: probleme privind fiabilitatea/mentenabilitatea echipamentelor militare.
  - **1952 – AGREE = Advisory Group on Reliability of Electronic Equipment**;
  - **1957 – AGREE Report „Reliability Factors for Ground Electronic Equipment”** – considerat **data de naștere a „Ingineriei fiabilității”**;
  - punct de plecare pentru o serie de **MILITARY Handbooks** în domeniul fiabilității/mentenabilității.
- [S6] ⚠ GRILĂ **Military Standard 781 – Reliability Testing** (încercări de fiabilitate); **Military Handbook 217 – Reliability Prediction** (MIL-HDBK-217 – predicția fiabilității echipamentelor electronice); **1955 – Rome Air Development Center (RADC)** – cercetări de fiabilitate în domeniul militar („RADC Reliability Engineer's Toolkit”).
- [S7–S8] ⚠ GRILĂ Cronologie pe domenii:
  - **< 1960** – cercetări de fiabilitate în domeniul **militar**;
  - **> 1960** – în domeniul **profesional**;
  - **> 1965** – în domeniul **grand public**;
  - cercetări în **mentenabilitate – după 1965**;
  - cercetări în **securitate (safety/security) – după 1970**.
- [S9–S11] ⚠ GRILĂ **Domenii de cercetare în fiabilitate**:
  - **Fiabilitate hardware** (ex. „3 Year Laptop Malfunction Rates by Manufacturer”: Asus 15,6% (cea mai bună), Toshiba 15,7%, Sony 16,8%, Apple 17,4%, Dell 18,3%, Lenovo 21,5%, Acer 23,3%, Gateway 23,5%, **HP 25,6%** (cea mai slabă) – proiecție la 3 ani);
  - **Fiabilitate software – după 1970** (Software Architecture, Software Reliability Models, Root Cause Analysis, Software Quality Metrics → Software Quality Improvement);
  - **Sisteme tolerante la defectări – după 1971** („Fault-Tolerant Computing”; diagramă **Resilience** = Challenge Tolerance (Survivability, Disruption Tolerance, Fault Tolerance, Traffic Tolerance) + Trustworthiness (**Dependability**: reliability, maintainability, safety, availability, integrity; **Security**: confidentiality, nonrepudiability, AAA – auditability, authorisability, authenticity; **Performability**: QoS measures); Robustness/Complexity);
  - **Fiabilitatea sistemelor de mare răspundere funcțională (AMDEC / FMEA / FMECA, Fault-tree) – după 1975** (ex. „Fault Tree Handbook” – U.S. Nuclear Regulatory Commission);
  - **Fiabilitate umană – după 1980**.
  - (AMDEC = denumirea franceză a FMECA.)
- [S12] Dezvoltarea fiabilității s-a sprijinit pe **organisme de cercetare / organizații / asociații profesionale**: **IEEE**, **IEEE Reliability Society**, revista **IEEE Transactions on Reliability**, simpozionul **RAMS – Annual Reliability and Maintainability Symposium** (ex. ianuarie 2010, San Jose – „our 56th year”).
- [S13] **Standardizare în domeniu**: ⚠ GRILĂ **IEC TC 56** (comitetul tehnic IEC pentru **Dependability**) – structura standardelor: **Dependability Management** → **Core standards: Vocabulary**; **Process standards: General Dependability**; standarde pe: Reliability/Availability, Maintainability, Maintenance and Maintenance Support, Risk Analysis, System Aspects of Dependability; + **Support standards** pe aceleași teme.
  - **Publicații semnificative**: „The New Weibull Handbook” (Abernethy), „Reliability theory and practice” (Igor Bazovsky), „Practical Reliability Engineering” (O'Connor, Kleyner – Wiley).

### Evoluția fiabilității în România [S14–S16]
- [S14] ⚠ GRILĂ **Sfârșitul anilor '60** – primele **articole românești** în fiabilitate (având ca model **literatura tehnică rusă**):
  - **Prof. Vasile CĂTUNEANU** – fiabilitatea **echipamentelor electronice**;
  - **Prof. Vasile NIȚU** – fiabilitatea **echipamentelor energetice**.
- ⚠ GRILĂ **Avântul fiabilității după 1970** bazat pe pilonii: **mediul universitar; cercetare/industrie; organisme în domeniu/inițiative legislative; standarde și lucrări (reviste și cărți); simpozioane/conferințe** → **crearea unei „culturi a fiabilității”**.
- [S15] ⚠ GRILĂ **1971 – înființarea Catedrei „Tehnologie electronică și fiabilitate”** din **Institutul Politehnic București** (șef catedră: **Prof. dr. ing. Vasile Cătuneanu**), în principal cu tineri absolvenți valoroși ai Facultății de Electronică și Telecomunicații (șefi de promoție, buni cunoscători ai limbilor engleză, franceză), care și-au făcut doctoratul și activitatea didactică/științifică în fiabilitate. Aceștia au impus **noi domenii de cercetare**:
  - **Ioan Bacivarov**: fiabilitatea **sistemelor de mare răspundere funcțională**, fiabilitatea **sistemelor de telecomunicații**, fiabilitatea **software-ului**, **securitate/risc**;
  - **Angelica Bacivarov (Dogaru)**: **sisteme tolerante la defectări**, **testare automată și diagnoză tehnică**, **fiabilitate umană**;
  - **Adrian Mihalache**: **teoria incertitudinii**.
  - → premiza creării unei **„Școli românești de fiabilitate” în electronică și telecomunicații**.
- [S16] Cărți în domeniu: „Calitate și fiabilitate” (Ed. Tehnică); **„Bazele matematice ale teoriei fiabilității”** (Gheorghe Mihoc, Aneta Muja, Eugeniu Diatcu – Ed. Dacia); **„Structuri electronice de înaltă fiabilitate – Toleranța la defectări”** (Vasile M. Cătuneanu, Angelica Bacivarov); „Cercetări în tehnologie electronică și fiabilitate” (TEF, Ed. Didactică și Pedagogică); **„Fiabilitatea sistemelor de telecomunicații”** (Vasile M. Cătuneanu, Ioan C. Bacivarov).

### Fiabilitatea – definiție, studiu, defectare, tipuri [S17–S20]
- [S17] ⚠ GRILĂ **Fiabilitatea** (engl. *reliability*, fr. *fiabilité*) = **probabilitatea** ca un sistem (în sens larg: componentă, bloc funcțional/subsistem, echipament) să-și îndeplinească funcțiunea pentru care a fost proiectat și realizat, **într-o perioadă de timp prestabilită (durata misiunii)**, funcționând într-un **ansamblu de condiții de utilizare dinainte precizate**.
- [S18] **Studiul de fiabilitate** trebuie să aibă în vedere: (1) definirea riguroasă a **conceptului de bună funcționare** (inclusiv **criteriile de defectare**); (2) precizarea **condițiilor de funcționare** (laborator, aparatură mobilă, mediu naval etc.; gama temperaturilor, ex. **−20 … +60 °C**); (3) stabilirea **duratei de funcționare** estimate (în anumite condiții de funcționare și mentenanță).
- [S19] ⚠ GRILĂ **Defectarea** (engl. *failure*) = **încetarea capacității unui sistem de a-și îndeplini funcția specificată**.
  - **Fizica defectelor** – investigarea defectelor – **esențială pentru componentele electronice** (imagine: hartă termică a unei plăci).
- [S20] ⚠ GRILĂ **Fiabilitatea poate fi** (4 tipuri):
  - **Previzională** – se determină **încă din faza de proiectare** a sistemului;
  - **Experimentală (de laborator)** – se determină **în laborator, pe prototip, seria zero**, prin **încercări de fiabilitate**, în condiții de solicitare (termice, electrice, temperatură, mecanice etc.) **similare cu condițiile reale de exploatare** – se verifică **corectitudinea calculelor** de la fiabilitatea previzională;
  - **Operațională (efectivă)** – se determină **în timpul utilizării**, în **condițiile reale de folosire/exploatare**, pe o anumită perioadă, pe sisteme utilizate efectiv de beneficiar;
  - **Nominală** – fiabilitatea (indicatorul) **stabilită prin tema de proiectare**, **prescrisă în specificații** (standarde, documente de firmă, norme interne, **contracte, caiete de sarcini** etc.).

### Indicatori de fiabilitate – generalități [S21–S24]
- [S21] ⚠ GRILĂ **Indicatorii de fiabilitate** = mărimi ce caracterizează **cantitativ** fiabilitatea sistemelor:
  - **Generali** – valabili pentru **toate categoriile** de componente și sisteme (electrice, mecanice);
  - **Specifici** – diferitelor categorii de sisteme.
- [S22] Sisteme de calcul (hardware, software) – cărți: „Computer System Reliability – Safety and Usability” (B.S. Dhillon), „Telecommunications System Reliability Engineering, Theory, and Practice” (M. Ayers, Wiley).
  - **Fiabilitate software** – lanț de modele: Software Metric (M) și primitivele ei (Pr) → **Metric-Defect Model (M-D)** → Software Defects (D) → **Defect-Reliability Model (D-R)** → Reliability (R_sw); Operational Profile (OP).
  - Tabel „Software Life Cycle Process – Reliability Engineering Activities”: **requirements process**: determinarea profilului funcțional; definirea și clasificarea categoriilor de condiții de defectare; determinarea cerințelor de fiabilitate ale utilizatorului; analiza de echilibru (balance research); determinarea valorii-țintă a fiabilității; **design and coding process**: alocarea fiabilității pe componente; managementul produsului pentru atingerea țintelor de fiabilitate; alocarea resurselor pe baza profilului funcțional; gestionarea introducerii și propagării defectelor; măsurarea fiabilității software-ului reutilizabil.
- [S23] ⚠ GRILĂ **Rețelele de telecomunicații** pot fi evaluate din punct de vedere al fiabilității utilizând: **grafurile de fluență** și **modelele Markov** („Reliability of Networks”; availability modeling – Markov model, Monte Carlo simulation).
- [S24] ⚠ GRILĂ Indicatorii de fiabilitate **din teoria rețelelor electrice** pot fi utilizați/adaptați și pentru rețelele de telecomunicații:
  - **IEEE 1366-2003 – IEEE Guide for Electric Power Distribution Reliability Indices**;
  - **SAIDI = System Average Interruption Duration Index** – folosit uzual ca indicator de fiabilitate de companiile de electricitate:
    **SAIDI = (suma tuturor duratelor de întrerupere ale clienților) / (numărul total de clienți deserviți)**.
  - ⚠ GRILĂ Proiectarea reală trebuie să aibă în vedere **PROIECTAREA ÎN CAZUL CEL MAI NEFAVORABIL – WORST CASE DESIGN** pentru sistemele electronice & telecomunicații: **zonare de mediu: climatică, seismică, hidrografică** etc.

### Zonare de mediu și temperatură [S25–S31]
- [S25] **Zonarea climatică** – hărți climatice ale lumii/Europei (**clasificarea climatică Köppen–Geiger**, Univ. Melbourne).
- [S26] ⚠ GRILĂ **IEC 60654 – Industrial-process measurement and control equipment – Operating conditions**:
  - **IEC 60654-1** – Part 1: **Climatic conditions** (condiții climatice);
  - **IEC 60654-3** – Part 3: **Mechanical influences** (influențe mecanice);
  - **IEC 60654-4** – **Corrosive and erosive influences** (influențe corozive și erozive).
- [S27] **Harta hidrografică a României**; **Hurricane map America** (283 de furtuni între 1851 și 2008 cu landfall în SUA).
- [S28] **Zonarea seismică**: harta seismică a României (grade de intensitate VI … IX½; epicentru **Vrancea/Focșani – IX½**; București IX) și harta seismică a Europei.
  - ⚠ GRILĂ „În ultimii 300 de ani au fost **6 mari cutremure**, la diferite distanțe în timp”: **1701** (de mare adâncime), **1738** (mai la suprafață, după 37 de ani), **1802** (de mare adâncime, după 64 de ani), **1838** (mai la suprafață, după 36 de ani), **1940** (de mare adâncime, după 102 ani), **1977** (mai la suprafață, după 37 de ani).
- [S29] ⚠ GRILĂ **Temperatura – influență majoră asupra fiabilității** componentelor/sistemelor electronice și de telecomunicații.
  - ⚠ GRILĂ **Cauzele defectărilor în sistemele electronice** („Causes of failure in electronic systems”, sursa US Air Force): **Temperatura 55%**, **Vibrațiile 20%**, **Umiditatea 19%**, **Praful 6%**.
  - „Junction Life Statistics”: rata de defectare crește puternic (exponențial) cu **temperatura joncțiunii**.
- [S30] **Harta termică** – sistem electronic (24–42 °C; hot spot pe procesor); **Computer room thermal map**.
- [S31] **Cooling problems and hot spots in a Data Center**; **Thermal characterization of real processors**.

### Indicatori complecși – Car Reliability Index [S32–S33]
- [S32] ⚠ GRILĂ **EU – Indicatori complecși ai siguranței în funcționare, luând în considerare fiabilitatea și mentenabilitatea (utili pentru beneficiari)** – exemplu **Car Reliability Index**:
  - **cu cât scorul e mai MARE, cu atât mașina e mai PROASTĂ** (scor mic = mai bine);
  - se calculează ca o combinație de: **numărul de defectări (de câte ori se strică mașina); costul reparației; timpul mediu petrecut în afara drumului din cauza reparațiilor; vârsta și kilometrajul mediu** al vehiculelor.
- [S33] Top 10 cele mai bune: **1. Honda Jazz 7,00**; 2. Mitsubishi Lancer 7,00; 3. Vauxhall Agila 9,00; 4. Toyota Yaris 13,00; 5. Suzuki Alto 15,00; 6. Chevrolet Kalos 16,00; 7. Mercedes-Benz CLC 17,00; 8. Hyundai Getz 17,00; 9. Suzuki Liana 17,00; 10. Citroen Saxo 18,00.
  - Bottom 10 cele mai slabe: **1. AUDI RS6 1137,00**; 2. BMW M5 795,00; 3. Nissan GT-R 694,00; 4. Bentley Continental GT 598,00; 5. Mercedes-Benz CL 580,00; 6. Porsche 911 (996) 573,00; 7. Mercedes-Benz V-Class 564,00; 8. Citroen C6 509,00; 9. Mercedes-Benz SL 502,00; 10. Mercedes-Benz GL 501,00.
  - Tabel „The Results” (rank, rating, index, cost mediu reparație: ex. Honda Jazz £202,53; Vauxhall Agila £74,43).

### INDICATORI GENERALI DE FIABILITATE ȘI RELAȚIILE DINTRE EI [S34–S42] (capitol-cheie)
- [S34] ⚠ GRILĂ **Lista indicatorilor + unități**:
  | Simbol | Denumire | Unitate |
  |---|---|---|
  | **F(t)** | funcția de repartiție a timpului de funcționare / **funcția de non-fiabilitate** / **probabilitatea de defectare** | **adimensional** |
  | **R(t)** | **funcția de fiabilitate** / **probabilitatea de bună funcționare** | **adimensional** |
  | **f(t)** | **densitatea de probabilitate** a timpului de funcționare / **frecvența defectărilor** | **h⁻¹** |
  | **z(t)** | **rata (intensitatea) defectărilor** | **h⁻¹** |
  | **m** | **media timpului de (bună) funcționare** | **h** |
  | **D** | **dispersia** timpului de funcționare | **h²** |
  | **σ** | **abaterea medie pătratică** a timpului de funcționare | **h** |
  | **t_α** | **cuantila de ordinul α** a timpului de funcționare | **h** |
- [S35] ⚠ GRILĂ În fiabilitate, **variabila aleatoare este timpul t – variabilă aleatoare continuă**. **T = durata misiunii** sistemului (în formule, T = timpul de funcționare până la defectare).
  - **Funcția de repartiție F(t)** = probabilitatea ca variabila aleatoare T să ia valori mai mici decât t = **probabilitatea de defectare a produsului în intervalul (0, t)**: **F(t) = P(T < t)** (9.1).
  - În teoria fiabilității se preferă caracterizarea prin **probabilitatea de bună funcționare în interval** (în locul probabilității de defectare) → **funcția de fiabilitate R(t)** = probabilitatea de bună funcționare a produsului într-un anumit interval de timp, **condiționată de buna funcționare la momentul inițial** al intervalului.
- [S36] ⚠ GRILĂ Formule:
  - **R(t) = P(T ≥ t) = 1 − F(t)**; **R(t, t+x) = 1 − F(t, t+x) = R(t+x) / R(t)** (9.4) (fiabilitatea condiționată pe o misiune de durată x începută la t);
  - Fig. 9.1: R(t) descrește de la 1 la 0, F(t) crește de la 0 la 1 (se intersectează la 0,5).
  - **Densitatea de probabilitate**: **f(t) = lim_{Δt→0} [F(t+Δt) − F(t)] / Δt = dF(t)/dt** (9.5) – limita raportului dintre probabilitatea totală de defectare în (t, t+Δt) și Δt; probabilitate totală de defectare în jurul lui t, **indiferent de comportarea anterioară**.
  - **Rata de defectare z(t)** = probabilitatea de defectare în jurul unui moment dat, **condiționată de buna funcționare a produsului până la acel moment** (descrie **pericolul de defectare instantanee** a unui produs aflat în stare bună – comportarea **locală**): **z(t) = lim_{Δt→0} [F(t+Δt) − F(t)] / [R(t)·Δt] = f(t)/R(t)** (9.6).
- [S37] ⚠ GRILĂ Din (9.5) și (9.6): **z(t) = −(1/R(t))·dR(t)/dt** (9.7).
  - Integrând cu condiția inițială **R(0) = 1**: **R(t) = exp(−∫₀ᵗ z(u) du)** (9.8).
  - Introducând în (9.4): **R(t, t+x) = exp(−∫ₜ^{t+x} z(u) du)** (9.9).
  - ⚠ GRILĂ **TABELUL 9.1 – Relații între indicatorii de fiabilitate**:
    - **F(t)** = ∫₀ᵗ f(u) du = 1 − R(t) = 1 − exp[−∫₀ᵗ z(u) du];
    - **f(t)** = dF(t)/dt = −dR(t)/dt = z(t)·exp[−∫₀ᵗ z(u) du];
    - **R(t)** = 1 − F(t) = ∫ₜ^∞ f(u) du = exp[−∫₀ᵗ z(u) du];
    - **z(t)** = [1/(1 − F(t))]·dF(t)/dt = f(t) / ∫ₜ^∞ f(u) du = −[1/R(t)]·dR(t)/dt;
    - **m** = ∫₀^∞ [1 − F(t)] dt = ∫₀^∞ t·f(t) dt = ∫₀^∞ R(t) dt = ∫₀^∞ exp[−∫₀ᵗ z(u) du] dt.
- [S38] ⚠ GRILĂ **Modelarea ratei defectărilor – caracteristica în formă de „CADĂ DE BAIE” (bathtub curve)** – 3 perioade:
  | Etapa vieții | Rata defectărilor | Cauze |
  |---|---|---|
  | **Start-up / Commissioning** (perioada de **mortalitate infantilă / defecte de tinerețe**; „defecte în intervalul de **stabilizare**”, 0 – T1) | **descrescătoare** | **„Infant mortality”** (defecte de fabricație) |
  | **Normal Operation** („**durata normală de serviciu**”, **viață utilă**, T1 – T2) | **cvasi-constantă, z(t) = λ** | **Random failures** („defecte **întâmplătoare**”) |
  | **End of Life** (după T2 – „defecte de **uzură** și întâmplătoare **după expirarea duratei normale de serviciu**”) | **crescătoare** | **Wear-out (uzură)** |
  - (Figură Fraunhofer – „When and Why Failures Occur in Solar Modules”; curba totală = suma celor trei componente.)
- [S39] ⚠ GRILĂ **Note**:
  - **Pentru perioada de viață utilă rata defectărilor este constantă: z(t) = λ = ct.**
  - **λ este dată de catalog** pentru componentele electronice.
  - ⚠ GRILĂ **Clasificarea componentelor electronice în funcție de λ** (niveluri de fiabilitate):
    - **„grand public”: λ > 10⁻⁶ h⁻¹**;
    - **„industrial”: λ ∈ (10⁻⁶, 10⁻⁹] h⁻¹** (adică 10⁻⁹ ≤ λ < 10⁻⁶);
    - **„profesional”: λ ∈ (10⁻⁹, 10⁻¹²] h⁻¹** (adică 10⁻¹² ≤ λ < 10⁻⁹);
    - **„spațial”: λ < 10⁻¹² h⁻¹** (cel mai fiabil).
  - (Consecință dedusă din (9.8)/(9.11), nu scrisă explicit pe slide: pentru z = λ constant → **R(t) = e^(−λt)**, **F(t) = 1 − e^(−λt)**, **f(t) = λe^(−λt)**, **m = 1/λ**.)
  - Grafic „Overall Failure Rates after 12 Months” (smartphone-uri; Malfunction rate + Accident rate): iPhone 3GS 2,3% + 9,4%; Blackberry 6,3% + 6,7%; Motorola 2,3% + 12,2%; HTC 3,7% + 12,2%; iPhone 4 2,1% + 13,8%; Other smart phones 6,7% + 10,2%.
- [S40] ⚠ GRILĂ **Media timpului de funcționare**: **m = ∫₀^∞ t·f(t) dt** (9.10); integrând prin părți: **m = ∫₀^∞ R(t) dt** (9.11) (= aria de sub curba R(t), Fig. 9.2).
  - ⚠ GRILĂ **Media timpului de funcționare exprimă durata scursă de la punerea în funcțiune a produsului, după care este de așteptat defectarea acestuia.**
  - Fig. 9.3: densitatea f(t) și rata z(t); aria de sub f(t) la stânga lui t = F(t), la dreapta = R(t).
- [S41] ⚠ GRILĂ Abrevieri pentru **media timpului de (bună) funcționare**:
  - **MTTF – Mean Time To Failure** (timp mediu până la defectare);
  - **MTFF – Mean Time to First Failure** (timp mediu până la prima defectare);
  - **MTBF – Mean Time Between Failures** (timp mediu între defectări).
  - Diagramă pe axa timpului: Correct behavior (**MTTF**) → **First Failure** → Diagnose (**MTTD**) → **Begin Repair** → Repair (**MTTR – Mean Time To Repair**) → **End Repair** → Correct behavior (**MTTF**) → **Second Failure**. ⚠ GRILĂ **MTBF** = intervalul dintre prima și a doua defectare = **MTTD + MTTR + MTTF**.
  - „MTBF vs MTTR vs MTTF” (Mean Time Between Failure / Mean Time To Repair / Mean Time To Failure).
- [S42] ⚠ GRILĂ **Dispersia**: **D = ∫₀^∞ (t − m)² f(t) dt = ∫₀^∞ t² f(t) dt − m²**; **σ = √D** (9.13).
  - **D și σ indică gradul de uniformitate al unei colectivități** din punct de vedere al fiabilității; dacă **procesul tehnologic e bine controlat**, valorile lor **vor fi mici**.
  - ⚠ GRILĂ **Cuantila t_α de ordinul α** = rădăcina ecuației **F(t_α) = α** (9.14) → interpretare ca **timp de garanție**: timpul în care **proporția de elemente defectate** dintr-o colectivitate **nu depășește o valoare prestabilită α**.

### Costuri ascunse [S43]
- ⚠ GRILĂ **Managementul sistemelor: costuri ascunse** (mentenanță, operare, garanție, ambientale ș.a.) – „aisbergul costurilor” (Poor Cost Management): **deasupra apei – doar costul de achiziție a echipamentului**; **sub apă (ascunse)**: costul mentenanței, pierderi de producție, probleme de mediu, costul de operare, costul stocurilor (inventory), costul de dezafectare sau reciclare, costul garanției și al serviciilor de suport.

### Estimarea indicatorilor de fiabilitate pe baza datelor de defectare [S44–S49]
- [S44] ⚠ GRILĂ **2 abordări posibile**:
  - **Estimare parametrică** – se determină **în prima etapă legea de distribuție a timpului de funcționare** ce guvernează procesul de defectare, și pe această bază se estimează apoi indicatorii;
  - **Estimare neparametrică** – **nu este necesară determinarea apriorică a legii de distribuție**; **procedură mai simplă**; ⚠ **Dezavantaj: nu este posibilă extrapolarea indicatorilor pentru durate de timp diferite de durata încercării**.
- [S45] **ESTIMAREA NEPARAMETRICĂ**: dacă în evaluarea indicatorilor se face **abstracție de legea lor de variație în timp**, urmărindu-se doar valorile numerice, estimarea se numește **neparametrică**.
  - Eșantion de n elemente urmărit pe un interval T, în care apar r defectări; dacă F(T) = probabilitatea de defectare în (0, T) a unui element, probabilitatea celor r defectări e dată de **legea binomială**: **P_n(r) = C(n,r)·F^r·(1 − F)^(n−r)** (9.15).
  - Experimentul de fiabilitate e **matematic similar cu controlul conformității unui eșantion** (Curs 2); diferența: în fiabilitate e necesar **un interval de timp suficient de mare** pentru apariția defectărilor. Estimarea punctuală a F(t) (analogă proporției de defective p) se face prin **metoda verosimilității maxime** → **F̂(T) = r/n** (9.16).
  - Dacă se continuă încercarea până la defectarea tuturor elementelor (momente t1 < t2 < … < tn): **F̂(t) = 0 pentru t < t1; i/n pentru t_i ≤ t < t_{i+1}; 1 pentru t ≥ t_n** (9.17) (funcție în trepte).
- [S46] Fie (t, t+Δt) și **n(t)** = numărul de elemente în bună stare la momentul t (**n(0) = n**):
  - **f̂(t) = [n(t) − n(t+Δt)] / (n·Δt)** (9.18) – estimația punctuală a **densității de probabilitate** (raportare la **volumul inițial n**);
  - **ẑ(t) = [n(t) − n(t+Δt)] / (n(t)·Δt)** (9.19) – estimația punctuală a **ratei de defectare** (raportare la **numărul de produse în bună stare la începutul intervalului, n(t)**);
  - **m̂ = (Σ_{i=1}^{n} t_i) / n**; **σ̂ = √[Σ_{i=1}^{n} (t_i − m̂)² / n]** (9.20).
- [S47] ⚠ GRILĂ **Cuantila de ordinul α a timpului de funcționare – t_α = timpul până la care apar n·α defectări = PERIOADA DE GARANȚIE.**
  - ⚠ GRILĂ Începând cu **01.01.2007** (data **aderării României la UE**) a intrat în vigoare **Legea nr. 449/2003** privind **vânzarea produselor și garanțiile asociate acestora**.
  - **Termenul de garanție comercial** = cel specificat în **certificatul de garanție**. ⚠ **Durata medie de utilizare a produselor este de 3–5 ani.** În perioada de garanție, furnizorul are obligația de a **repara sau înlocui** produsele defecte; în cazul reparației, **garanția se prelungește cu perioada în care produsul s-a aflat în service**.
- [S48] ⚠ GRILĂ **Calculul indicatorilor prin metode neparametrice** – notații: **n** – volum eșantion; **r** – număr de defectări (cumulat) la momentul t; **n(t)** – numărul produselor în stare de funcționare la t (= n − r); **Δr(Δt)** – număr de defectări pe intervalul Δt.
  - **F̂(t) = r/n**; **R̂(t) = (n − r)/n**;
  - **f̂(t, t+Δt) = [n(t) − n(t+Δt)]/(n·Δt) = Δr(Δt)/(n·Δt)**;
  - **ẑ(t, t+Δt) = [n(t) − n(t+Δt)]/(n(t)·Δt) = Δr(Δt)/(n(t)·Δt) = f̂(t, t+Δt)/R̂(t)**;
  - **m̂ = Σt_i/n**; **D̂ = Σ(t_i − m̂)²/n**; **σ̂ = √D̂**;
  - **t_α = timpul până la care apar n·α defectări**.
- [S49] ⚠ GRILĂ **PROBLEMĂ – calcul indicatori de fiabilitate prin metode neparametrice**: încercare de fiabilitate pe un eșantion de **n = 100 circuite integrate**; defectări cumulate:
  | t (h) | 100 | 200 | 300 | 400 | 500 | 600 |
  |---|---|---|---|---|---|---|
  | r cumulat | 3 | 6 | 9 | 10 | 15 | 20 |
  - Se cer (cu denumiri și unități): **R̂(300); R̂(2500); F̂(500); f̂(200,500); ẑ(200,500); m̂; σ̂; t̂0,1; t̂0,2; t̂0,5**.
  - *Rezolvare (calculul meu, nu e pe slide – verificați la laborator):*
    - **R̂(300)** (funcția de fiabilitate, adimensional) = (100 − 9)/100 = **0,91**;
    - **R̂(2500)** – **nu se poate calcula**: încercarea s-a oprit la 600 h, iar metoda neparametrică **nu permite extrapolarea** dincolo de durata încercării;
    - **F̂(500)** (funcția de non-fiabilitate, adimensional) = 15/100 = **0,15**;
    - **f̂(200,500)** (densitatea de probabilitate, h⁻¹): Δr = 15 − 6 = 9, Δt = 300 h → 9/(100·300) = **3·10⁻⁴ h⁻¹**;
    - **ẑ(200,500)** (rata defectărilor, h⁻¹): n(200) = 100 − 6 = 94 → 9/(94·300) ≈ **3,19·10⁻⁴ h⁻¹** (= f̂/R̂(200) = 3·10⁻⁴/0,94);
    - **m̂, σ̂** (h) – necesită momentele de defectare ale **tuturor** celor n elemente; până la 600 h s-au defectat doar 20 din 100 → **nu se pot estima** neparametric din aceste date (încercare trunchiată);
    - **t̂0,1** (cuantila, h): n·α = 10 defectări → **400 h**; **t̂0,2**: 20 defectări → **600 h**; **t̂0,5**: 50 defectări – nu au fost atinse în 600 h → **nu se poate determina** (fără extrapolare).

---

## Rezumat rapid „capcane de grilă” (toate cursurile)
- Conformitate = calitatea la **t = 0** (latura **statică**); fiabilitate, mentenabilitate, securitate = laturi **dinamice** („în timp”).
- Fiabilitate = probabilitate pe un **interval** [0, t]; disponibilitate = probabilitate **la un moment** t. Disponibilitate = f(fiabilitate, mentenabilitate).
- Mentenabilitate = **aptitudine**; mentenanță = **ansamblu de activități** (EN 13306:2001).
- Securitate = lipsa ieșirilor periculoase; **safety = hardware**, **security = software**.
- Dependability (siguranța în funcționare) = **concept integrator** al laturilor dinamice.
- PDCA = Roata lui **Deming**; stă la baza tuturor standardelor de certificare a SM.
- ISO 9001 calitate · ISO 14001 mediu · ISO 45001 (ex OHSAS 18001) SSO · ISO 27001 securitatea informației · ISO 22000 siguranța alimentară (HACCP, Codex Alimentarius) · ISO 26000 responsabilitate socială (ghid) · SA 8000 Social Accountability.
- ISO 9000 = vocabular; 9001 = cerințe; 9004 = îmbunătățirea performanțelor; 27000 = vocabular; 27001 = cerințe; 27002 = cod de bună practică.
- Standardizare: voluntară (majoritatea) vs. obligatorie (sănătate, securitate, viață).
- CE = **conformité européenne**, marcaj **obligatoriu** în SEE; producătorul declară conformitatea; atenție la „China Export”.
- Shewhart – creatorul calității moderne (1924), fișe de control; Dodge & Romig – anii '40, planuri de recepție; MIL-STD-105 – anii '50; Feigenbaum – TQC (1956); Juran – trilogia, origine română; Crosby – „Zero defecte”; Ishikawa – diagrama cauză-efect (fishbone); Taguchi; Deming – PDCA; JUSE – metoda demeritelor; Six Sigma – Motorola (1986); TQM – US DoD (1985); CWQC – 1968, Japonia.
- α = risc **producător** (ordin I, respingere lot bun, tipic 5%); β = risc **beneficiar** (ordin II, acceptare lot rău, tipic 10%).
- AQL ↔ Pa = 1 − α; LQ ↔ cumpărătorul nu mai acceptă; p0 ↔ Pa = 0,5; AOQ = p·Pa(p).
- Hipergeometrică (fără repunere) vs. binomială (cu repunere – bernoullian).
- MIL-STD-105E = ISO 2859 = ANSI/ASQ Z1.4 (atribute); MIL-STD-414 = ISO 3951 (măsurare); MIL-STD-1235C (secvențial / producție continuă).
- 7 niveluri de control: 3 generale (I, II, III) + 4 speciale (S1–S4); uzual **II**.
- Normal → sever: 2 din 5 loturi respinse; sever → normal: 5 loturi consecutive acceptate; normal → redus: 10 loturi acceptate (+ condiții).
- Sondaj multiplu: max **7** eșantioane; secvențial: n **nu** e fixat apriori.
- Reliability: Coleridge 1816; WW II; anii '50; AGREE 1952; raport AGREE 1957 = nașterea ingineriei fiabilității; RADC 1955; MIL-STD-781 testare; MIL-HDBK-217 predicție.
- 1971 – catedra TEF (Cătuneanu); software după 1970; toleranță la defectări după 1971; FMEA/arbori după 1975; fiabilitate umană după 1980.
- Fiabilitate previzională (proiectare) / experimentală (laborator, prototip, seria zero) / operațională (exploatare reală) / nominală (tema de proiectare, specificații).
- Unități: F, R adimensionale; f, z în h⁻¹; m, σ, t_α în h; D în h².
- R = exp(−∫z); z = f/R; f = dF/dt; m = ∫R dt; viață utilă z = λ = ct.
- λ: grand public > 10⁻⁶; industrial 10⁻⁶…10⁻⁹; profesional 10⁻⁹…10⁻¹²; spațial < 10⁻¹² (h⁻¹).
- Cauze defectări electronice: temperatura 55%, vibrații 20%, umiditate 19%, praf 6%.
- t_α = timpul până la n·α defectări = perioada de garanție; Legea 449/2003 (din 01.01.2007).
- Estimare neparametrică: simplă, dar **fără extrapolare** în afara duratei încercării.
