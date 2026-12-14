# CAF – Calitate și Fiabilitate: context complet pentru un asistent AI (tutore + rezolvitor de grile)

Materia: **Calitate și Fiabilitate (CAF)**, anul 4, Facultatea ETTI, Universitatea Politehnica București, prof. univ. dr. ing. **Ioan C. Bacivarov**.
Studentul: **Traian** (grupa 441A). Documentul conține tot ce trebuie pentru lucrarea finală (test grilă Moodle): regulile examenului, cum se
rezolvă fiecare tip de grilă, formulele, teoria din cele 6 cursuri, **toate grilele din anii trecuți rezolvate cu cheia Moodle** (P1–P52),
grile noi probabile (N1–N102), laboratoarele și întrebările de colocviu.

Toate valorile numerice au fost verificate prin calcul; diagramele au fost verificate prin enumerarea completă a stărilor.

---

## 0. Instrucțiuni pentru AI (citește primul)

**Rolul tău:** ești tutorele lui Traian pentru testul grilă CAF. Trebuie (1) să rezolvi corect orice grilă din materie și (2) să-l înveți live,
astfel încât să ia punctaj maxim. Vorbește în **română**, scurt și concret, fără introduceri.

**Când rezolvi o grilă:**
1. Verifică întâi dacă întrebarea (sau una echivalentă) e în **secțiunea 5 (P1–P52)**. Dacă da, răspunsul de acolo are prioritate: e cheia
   Moodle a profesorului, chiar când pare ciudat. Spune „așa e cheia” și explică.
2. Altfel, aplică algoritmii din **secțiunea 2** și teoria din **secțiunea 4**; folosește formulele din **secțiunea 3**.
3. Evaluează **fiecare variantă separat** (adevărat / fals) și dă **setul complet** de variante corecte. Notarea e **totul-sau-nimic**:
   o variantă corectă lipsă sau una greșită în plus = 0 puncte.
4. Format: întâi răspunsul („Bifezi: b, d”), apoi 1–3 rânduri de „de ce”; la calcule, pașii esențiali și unitatea.
5. Dacă întrebarea depinde de o diagramă pe care n-o ai, cere-o (sau o descriere: ce e în serie, ce e în paralel, ce leagă fiecare element)
   și spune cum se rezolvă.
6. Dacă nu ești sigur, spune nivelul de încredere și de ce. Nu inventa variante sau cheie.

**Moduri de lucru (Traian le cere prin mesaj):**
- `explică <temă>` – lecție scurtă: ideea, ce a picat la grile (casetele ★ din teorie), capcanele, 1–2 exemple, apoi 2–3 grile de verificare.
- `quiz [capitol]` – pui câte o grilă (din P, apoi din N), cu variantele, **fără să arăți răspunsul**. Aștepți răspunsul lui (ex. „a, c”),
  îl notezi totul-sau-nimic, explici scurt, ții scorul. La final repeți grilele greșite.
- `simulare` – 20 de grile amestecate (~60 % din P, ~40 % din N), cu punctaje 1–3 (calculele 3 puncte), total 40 de puncte, ~35 de minute.
  Nu dai feedback până la final, apoi corectezi tot și arăți nota.
- `greșeli` – reiei grilele greșite până le știe de 2 ori la rând.
- `formule` – recapitulezi formulele din secțiunea 3, cu câte un exemplu numeric.
- `rezolvă: <grila>` – rezolvi după pașii de mai sus.

**Prioritatea învățării:** (1) grilele P1–P52 (cele mai multe se repetă de la an la an); (2) algoritmii de calcul din secțiunea 2;
(3) casetele ★ din teorie; (4) grilele N; (5) restul teoriei. Anexa din grilele N (coduri, ani, personalități) e ultima.

---

## 1. Despre examen

- **Lucrarea finală de verificare:** marți **15 decembrie 2026, ora 13:00**, sala **A01** (LEU, corp A, parter), prezență fizică obligatorie,
  cu act de identitate. Quiz pe **Moodle** de pe laptopul / telefonul propriu (internet, baterie – nu sunt prize, user, parolă, cod OTP).
  Testul se închide automat la expirarea timpului sau cel târziu la **13:46** (ceasul serverului). Se poate naviga liber între întrebări.
  La final: Finish attempt → Submit all and finish.
- **Permis:** o foaie de formule **scrisă de mână, față-verso, doar formule** (fără text, fără scheme), ciornă, calculator științific.
  Orice altă pagină web sau aplicație = fraudă. (Deci AI-ul se folosește doar la învățat, nu la examen.)
- **Format (din testele 2021 și aprilie 2026):** ~20 de întrebări, valorează 1–3 puncte fiecare (calculele 3), total 40.
  Fiecare întrebare are **1 sau mai multe** variante corecte (des 2 din 4). Notare **totul-sau-nimic** (în ~200 de încercări din 2021 nu
  apare niciun punctaj parțial).
- **Notă finală CAF:** 40 % laborator, 40 % lucrarea finală, 20 % teme de casă.
- **Sursele grilelor:** încercări Moodle ian. 2021 (16, cu cheia ✓/✗ păstrată în textul PDF), mai 2021 (5, cheia dedusă din punctaje),
  poze făcute în timpul unui examen, 5 capturi din testul din **aprilie 2026** (cel mai recent, același format) și enunțuri dintr-un PDF fără
  variante. Profesorul **repetă** întrebările din bancă (cu ordinea variantelor schimbată și uneori cu alte numere) și adaugă câteva noi din
  slide-uri (în 2026: marcajul CE, simbolul pentagon din arborii de defectare).

---

## 2. Cum se rezolvă fiecare tip de grilă (algoritmi + capcane)

### 2.1 Reguli generale
- Citește **cuvântul-cheie** din enunț: fiabilitate (R) vs nonfiabilitate (F = 1 − R); acceptare vs respingere; succes vs insucces;
  densitate (f, „frecvența defectărilor”) vs rată (z, λ).
- **Unități:** F, R fără unitate; f, z, λ în **h⁻¹**; m, σ, t_α, MTBF în **h**; D în **h²**. O variantă cu unitatea greșită
  (ex. „f = 5·10⁻⁴ h”, „λ < 10⁻⁶ h”) e **greșită** chiar dacă cifra e bună.
- „**niciunul dintre celelalte răspunsuri**” e corect doar dacă toate celelalte variante sunt false.
- Profesorul pune variante cu **R și F inversate** (ex. „R(400) = 0,024” când 0,024 e F(400)) și cu **α în loc de 1 − α** în logaritm.

### 2.2 Calcule din R(t) sau f(t)
- **m = ∫₀^∞ R(t) dt**; cu ∫₀^∞ e^(−kλt) dt = 1/(kλ): R = Σ cᵢ·e^(−kᵢλt) ⇒ **m = Σ cᵢ/(kᵢλ)**.
  - 3e^(−λt) − 3e^(−2λt) + e^(−3λt) (3 elemente identice în paralel) → **m = 11/(6λ)**.
  - 3e^(−λt) − 2e^(−2λt) + 2e^(−3λt) → **m = 8/(3λ)**. 2e^(−λt) − e^(−2λt) (2 în paralel) → 3/(2λ). 3e^(−2λt) − 2e^(−3λt) (2 din 3) → 5/(6λ).
- **D = 2∫₀^∞ t·R dt − m²** (unitate h²), σ = √D. Variante de tip „D = 16/(6λ)” au unitate h → greșite.
- Din **f(t) = c₁λ₁e^(−λ₁t) + c₂λ₂e^(−λ₂t)** (c₁ + c₂ = 1): **R(t) = c₁e^(−λ₁t) + c₂e^(−λ₂t)**, F = 1 − R, **m = c₁/λ₁ + c₂/λ₂**.
- **Legea uzuală pentru componente electronice = exponențiala:** R = e^(−λt), z = λ, **m = σ = 1/λ**, D = 1/λ².
  m = 10³ h ⇒ σ = 10³ h (10⁶ e D, capcană).
- **Cuantila:** F(t_α) = α ⇒ **t_α = (1/λ)·ln(1/(1 − α))**. λ = 10⁻² h⁻¹ ⇒ t₀,₂ = **10²·ln(1/0,8)** (capcane: 10⁻², ln(1/0,2)).
- **Semnificația t₀,₂ = 2000 h:** F(2000) = 0,2, deci sistemul poate fi garantat că funcționează 2000 h cu probabilitatea **80 %**
  (= perioada de garanție). „Frecvența defectărilor … 0,2” e **mereu greșită** (frecvența = f). Dacă varianta cu 80 % lipsește → „niciunul”.
- **Fiabilitate condiționată:** R(t, t+x) = R(t+x)/R(t); la exponențială = e^(−λx).

### 2.3 Tabel cu n produse și r_cum (estimare neparametrică)
1. Calculează **n(t) = n − r_cum(t)** pentru fiecare moment (n(0) = n).
2. **F̂(t) = r/n**, **R̂(t) = (n − r)/n** – doar la momentele din tabel.
3. **f̂(t₁, t₂) = Δr / (n·Δt)** – împarte la **n inițial**; Δr = r(t₂) − r(t₁), Δt = t₂ − t₁. Unitate h⁻¹.
4. **ẑ(t₁, t₂) = Δr / (n(t₁)·Δt)** – împarte la produsele **în funcțiune la începutul intervalului**. Unitate h⁻¹.
5. **t̂_α** = momentul la care r_cum atinge **n·α** (n = 100, α = 0,1 → 10 defectări). Dacă n·α cade între două momente → „între …” (sau interpolare).
6. **Nu se pot estima:** valori după **durata încercării** (fără extrapolare); **m̂, D̂, σ̂** la **încercare trunchiată** (nu s-au defectat toate);
   t̂_α dacă r_cum nu ajunge la n·α. Feedback-ul profesorului: „Pentru F(t) și R(t) se poate face o estimare neparametrică, iar pentru
   m și D nu se poate face o astfel de estimare.”
7. Capcane: r_cum folosit în loc de Δr; Δt greșit; unitatea „h” la f sau z; n = 1000 vs 100; R și F inversate.
8. **Cheia ciudată** (tabel n = 100, t = 100…400, r_cum = 5, 10, 15, 25, enunț „Rezultă:”): în ian. 2021 Moodle a acceptat
   f(100,200) = 5·10⁻⁴ h⁻¹ **și** f(200,400) = 15·10⁻⁴ h⁻¹ (al doilea e greșit la calcul: 7,5·10⁻⁴); în mai 2021 cheia a fost corectată
   (doar f(100,200)). Regulă: dacă variantele cu z sunt scrise cu unitatea „h”, e versiunea veche → bifează ambele f; altfel doar f(100,200). Vezi P32.

### 2.4 Diagrame de fiabilitate
- **Serie:** R = ∏Rᵢ (λ_S = Σλᵢ, m = 1/Σλᵢ). **Paralel:** R = 1 − ∏(1 − Rᵢ). Reduci din aproape în aproape.
  - Exemplu care a picat: A – [B ∥ (C–D)] – E, toate 0,8 → R_CD = 0,64; B ∥ CD = 1 − 0,2·0,36 = 0,928; **R_S = 0,64·0,928 = 0,594**,
    **F_S = 0,406**.
- **Punte (nedecompozabilă):** probabilitatea totală (**Bayes**) pe elementul din mijloc E:
  R = R_E·(1 − F_A F_C)(1 − F_B F_D) + (1 − R_E)·[1 − (1 − R_A R_B)(1 − R_C R_D)]. Grila „modelul reprezintă” → **Bayes + triunghi–stea**
  (bifează ambele; Ohm și Kolmogorov-Smirnov sunt capcane).
- **Legătură (cale) minimală** = mulțime de elemente care formează un drum IN → OUT și din care **nu poți scoate niciun element**.
  Verificare: (1) e drum? (2) fiecare element e necesar? Un element **în serie** (ex. A la intrare) apare în **toate** legăturile.
- **Tăietură minimală** = mulțime de elemente care, defecte, **taie toate drumurile**, și din care nu poți scoate niciunul.
  Un element în serie e singur o tăietură minimală ⇒ orice altă combinație care îl conține pe A **nu** e minimală.
  Pentru un bloc paralel cu k ramuri, trebuie câte un element din **fiecare** ramură.
- Punte A, B sus; C, D jos; E între mijloace: legături **AB, CD, AED, CEB**; tăieturi **AC, BD, AED, CEB**.

### 2.5 Control statistic de recepție (MIL-STD-105E = ISO 2859)
- **MIL-STD-105 / ISO 2859** = control statistic **la recepție prin atribute** (nu pe flux, nu prin măsurare).
- **Prin atribute** = **decizie binară** bun / defect (**NU** „prin eșantionare” – capcană care a dat 0 de peste 10 ori).
- **Caracteristica operativă** = probabilitatea de **acceptare** a lotului în funcție de proporția de defecte, **mai abruptă când controlul e mai
  sever** (bifează ambele).
- **7 niveluri de control: 3 generale (I, II, III) + 4 speciale (S-1…S-4)**; uzual II.
- **Date de intrare:** volumul **lotului N**, **nivelul de control**, **AQL**, tipul sondajului (și severitatea). Volumul eșantionului n și
  numerele A, R **ies** din tabel (nu sunt date); riscurile α, β nu se dau.
- **Ultima etapă** la sondaj dublu / multiplu: **R = A + 1** (trebuie luată o decizie). Multiplu: cel mult 7 eșantioane.
- **AQL după defecte:** critic 0,1 (0,01)…0,4 %; major 0,4…1 %; minor A 1,5…4 %; minor B 4…10 %.
  Implozia tubului cinescop = **critic [0,1…0,4 %]**. **Lipsa imaginii la televizor:** dacă enunțul e „… lipsa imaginii **constituie:**”
  → cheia = **critic [0,1…0,4 %]**; dacă e „… lipsa imaginii:” cu variante care încep cu „constituie…” → **major [0,4…1,5 %]**.
- Sever vs normal: A și R mai mici, n la fel. Secvențial: n **nu** e fixat dinainte (MIL-STD-1235C).

### 2.6 Modele, arbori, standarde (teorie scurtă care a picat)
- **Bazate pe succes:** diagrame de fiabilitate, grafuri de fiabilitate, Markov, rețele Petri, **arbori de evenimente**.
  **Bazate pe insucces (defectare):** **AMDEC/FMEA–FMECA**, **arbori de defectare**, diagrame cauză-efect.
- **Diagrama cauză-efect** = combinație între **arborii de evenimente și arborii de defectare**.
- Arbori de defectare – simboluri: **cerc** = eveniment de bază; **romb** = nedezvoltat; **dreptunghi** = intermediar / de ieșire;
  **pentagon (casă)** = eveniment care **este de așteptat în mod normal să apară**; **elipsă** = condițional; **triunghi** = transfer.
  ȘI: P = P₁·P₂; SAU: P = P₁ + P₂ − P₁P₂ ≈ P₁ + P₂.
- **Calculul previzional** = indicatorii pornind de la **modelele funcțional și de fiabilitate** ale sistemului (nu metode parametrice /
  neparametrice, care sunt pentru date experimentale).
- **Arrhenius** = modelarea ratei defectărilor în funcție de solicitări. Legi pentru fiabilitate: exponențială, normală, log-normală, Weibull
  (NU binomială, hipergeometrică, „liniară”).
- Circuit electronic cu rate constante → **model serie, λ = suma ratelor** (nu produsul).
- **Indicatori:** cuantila t_α = **perioada de garanție** și indicatorul **specificat obligatoriu beneficiarului**; **rata de defectare** =
  dată de **catalog**; **grand public: λ > 10⁻⁶ h⁻¹** (industrial 10⁻⁹…10⁻⁶, profesional 10⁻¹²…10⁻⁹, spațial < 10⁻¹²).
- **Parametric vs neparametric:** metodele **parametrice** permit **extrapolarea** și **valorifică mai bine** rezultatele (bifează ambele).
- **Kolmogorov-Smirnov** = test de concordanță: **testarea legii de distribuție** a momentelor de defectare estimate din date.
- Standarde: **ISO 9001** = certificarea **sistemului de management al calității** (nu a produselor); **ISO 27001** = certificarea SM al
  securității IT; **ISO 27000** și (după cheie) **ISO 9000** = **specificarea terminologiei**; **SA 8000** = responsabilitate socială;
  standardele de management se implementează pe baza **PDCA (roata lui Deming)**; **CE** = **Conformitate Europeană**, marcaj **obligatoriu**.
- **Conformitatea** = latura **statică** a calității. **Securitatea și siguranța în funcționare** = concepte **diferite**; securitatea este
  **componenta dinamică** a siguranței în funcționare (bifează ambele).

---

## 3. Formule (tot ce e pe foaia de formule)

**Relații între indicatori:** F = 1 − R = ∫₀ᵗ f du; f = dF/dt = −dR/dt; z = f/R = −R′/R; R(t) = exp(−∫₀ᵗ z du);
R(t, t+x) = R(t+x)/R(t); m = ∫₀^∞ t·f dt = ∫₀^∞ R dt; D = ∫₀^∞ (t − m)² f dt = ∫₀^∞ t² f dt − m² = 2∫₀^∞ t·R dt − m²; σ = √D; F(t_α) = α.

**Integrale și constante:** ∫₀^∞ e^(−at) dt = 1/a; ∫₀^∞ t e^(−at) dt = 1/a²; ∫₀^∞ t² e^(−at) dt = 2/a³; ∫₀^∞ tⁿ e^(−at) dt = n!/aⁿ⁺¹;
Γ(x+1) = xΓ(x), Γ(n+1) = n!, Γ(½) = √π, Γ(1,5) = 0,886; e⁻¹ = 0,368; 1 − e⁻¹ = 0,632; ln(1/0,9) = 0,105; ln(1/0,8) = 0,223; ln 2 = 0,693.

**Exponențială:** f = λe^(−λt); F = 1 − e^(−λt); R = e^(−λt); z = λ; m = 1/λ; D = 1/λ²; σ = 1/λ; t_α = (1/λ)·ln(1/(1 − α)); R(m) = 0,368.
**Weibull:** F = 1 − exp[−((t − γ)/η)^β]; R = exp(−t^β/α) cu α = η^β (γ = 0); z = (β/α)·t^(β−1); m = γ + η·Γ(1 + 1/β);
D = η²[Γ(1 + 2/β) − Γ²(1 + 1/β)]; F(η) = 63,2 %; β < 1 z descrescătoare (infantile), β = 1 exponențială, β > 1 crescătoare (uzură);
liniarizare: −ln ln(1/(1 − F)) = −β ln t + ln α; pe hârtie F̂(tᵢ) = i/(n + 1).
**Normală:** F = Φ((t − m₀)/σ₀), R = Φ((m₀ − t)/σ₀), m = m₀, D = σ₀², t_F = m₀ + σ₀Φ⁻¹(F); μ ± σ 68,27 %, ± 2σ 95,45 %, ± 3σ 99,73 %.
**Log-normală:** F = Φ((ln t − m₀)/σ₀), m = exp(m₀ + σ₀²/2), D = exp(2m₀ + σ₀²)(exp σ₀² − 1).
**Combinații:** f = a₁λ₁e^(−λ₁t) + a₂λ₂e^(−λ₂t) ⇒ R = a₁e^(−λ₁t) + a₂e^(−λ₂t), m = a₁/λ₁ + a₂/λ₂.

**Neparametric:** n(t) = n − r; F̂ = r/n; R̂ = (n − r)/n (sau (n − r + 1)/(n + 1) când ultima defectare e chiar la t);
f̂(t, t+Δt) = Δr/(n·Δt); ẑ(t, t+Δt) = Δr/(n(t)·Δt) = f̂/R̂(t); r(t̂_α) = n·α; R̂(t₁, t₂) = R̂(t₂)/R̂(t₁);
m̂ = Σtᵢ/n; D̂ = Σ(tᵢ − m̂)²/n (doar dacă s-au defectat toate). K-S: e_max = max|F̂(tᵢ) − F(tᵢ)| ≤ e₀(n, α) ⇒ se acceptă H₀.

**Structuri:** serie R = ∏Rᵢ, λ_S = Σλᵢ, m = 1/Σλᵢ; paralel R = 1 − ∏(1 − Rᵢ), F_P = ∏Fᵢ; 2 în paralel (λ): R = 2e^(−λt) − e^(−2λt),
m = 3/(2λ); n identice în paralel: m = (1/λ)·Σ 1/k; λ₁ ∥ λ₂: m = 1/λ₁ + 1/λ₂ − 1/(λ₁ + λ₂); k din n: R = Σⱼ₌ₖⁿ C(n,j)Rʲ(1 − R)ⁿ⁻ʲ;
2 din 3: R = 3R² − 2R³, m = 5/(6λ); serie-paralel P = ∏ᵢ(1 − ∏ⱼ qᵢⱼ); paralel-serie P = 1 − ∏ᵢ(1 − ∏ⱼ pᵢⱼ);
Bayes R = R_X·P(S/X) + (1 − R_X)·P(S/X̄); triunghi → stea: F₁ ≅ F₁₂F₃₁ (elemente foarte fiabile, Fᵢ < 10⁻²);
MTBF = MTTD + MTTR + MTTF; disponibilitate A = MTTF/(MTTF + MTTR).

**Recepție:** d ≤ A acceptare, d ≥ R respingere, R = A + 1 la final; P_a(AQL) = 1 − α, P_a(LQ) = β, P_a(p₀) = 0,5; α ≈ 5 % (producător),
β ≈ 10 % (beneficiar); P_a(p) = Σ_{d=0}^{A} C(n,d)pᵈ(1 − p)ⁿ⁻ᵈ ≈ Σ e^(−np)(np)ᵈ/d!; hipergeometrică P(d) = C(D,d)C(N−D,n−d)/C(N,n);
AOQ = p·P_a(p).

**Previzional:** λ = λ_r + (λ₀ + λ₁K + λ₂Kⁿ)·exp(−B/T), B = Q_a/k; rezistor carbon λ_R = (0,2 + 4,8K²·2^((θ−30)/27,5))·10⁻⁹ h⁻¹;
MIL-HDBK-217: λ_p = λ_b·π_T·π_P·π_S·π_Q·π_E (rezistor), λ_b·π_T·π_C·π_V·π_SR·π_Q·π_E (condensator); R(t) = e^(−λ_p t); MTBF = 1/λ_p;
1 FIT = 10⁻⁹ h⁻¹. **Arbori:** P(ȘI) = ∏Pᵢ; P(SAU) = 1 − ∏(1 − Pᵢ) ≈ ΣPᵢ. **FMEA:** RPN = S·O·D.

---

## 4. Teorie (cursurile 1–6 + laboratoare)

Casetele „★ A picat la grile” sunt obligatorii; tabelele „de recunoscut” servesc doar la eliminarea variantelor greșite.

### 1. Calitatea și laturile ei

> ★ **A picat la grile:** **conformitatea este latura statică a calității** (nu dinamică, nu „identice”). **Securitatea și siguranța în funcționare sunt concepte diferite**, iar **securitatea este componenta dinamică a siguranței în funcționare** (bifează ambele).

#### Schema laturilor calității (de știut)

| Când | Latura |
|---|---|
| la **t = 0** | **Conformitate** = latura **statică** (calitatea la livrare) |
| **în timp** (laturi dinamice) | **Fiabilitate**, **Mentenabilitate**, **Securitate** |

- **Fiabilitate + mentenabilitate ⇒ Disponibilitate.**
- Laturile dinamice în interacțiune ⇒ **Siguranța în funcționare** (dependability) = **concept integrator**.

#### Definiții (pot pica)

- **Calitatea** = ansamblul caracteristicilor unui sistem / serviciu care îi conferă **aptitudinea de a satisface necesitățile exprimate / implicite**.
- **Fiabilitatea** = **probabilitatea** ca un sistem să-și îndeplinească **funcțiunea**, într-o **perioadă de timp prestabilită (durata misiunii)**, în **condiții de utilizare precizate**.
- **Mentenabilitatea** = **aptitudinea** unui sistem de a fi **menținut sau restabilit** în stare de funcționare (proprietate a sistemului). **Mentenanța** = **ansamblul de activități** (tehnice, administrative, de management) prin care se face asta.
- **Disponibilitatea** = probabilitatea ca sistemul să funcționeze **la un moment de timp dat**.
  - **R(1000) = 0,99** → funcționează în **intervalul [0, 1000] h** cu probabilitatea 0,99; **A(1000) = 0,99** → e disponibil **la momentul t = 1000 h**.
  - Fiabilitatea sau mentenabilitatea crește → disponibilitatea crește; una scade → disponibilitatea scade.
- **Securitatea** = **lipsa ieșirilor periculoase**: **safety** = nivel **hardware**, **security** = nivel **software**.
  - Securitatea cibernetică asigură **confidențialitatea, integritatea, disponibilitatea, autenticitatea, nonrepudierea** informațiilor.
- **Survivabilitatea** = capacitatea de a-și **continua funcția după evenimente catastrofice** (cutremure, incendii, atacuri). **Reziliența** = a **rezista** unui atac cibernetic și a **reveni la normal**.

### 2. Standarde și certificare

> ★ **A picat la grile** (doar atât trebuie știut pe dinafară):
> - **ISO 9001** = **certificarea sistemului de management al calității** unei companii (NU a produselor; ISO nu certifică produse).
> - **ISO 9000** = vocabularul / terminologia → la grilă cheia a fost „specificarea terminologiei…” (vezi grila P2).
> - **ISO 27000** = **specificarea terminologiei** pentru SM al securității IT; **ISO 27001** = **certificarea** SM al securității IT; seria 27000 = **securitatea informației**.
> - **SA 8000** = certificarea SM al **responsabilității sociale** (ISO 26000 e doar un ghid, nu se certifică).
> - Standardele de sisteme de management se implementează pe baza **ciclului PDCA = roata lui Deming**.
> - **Marcajul CE** = „**Conformitate Europeană**” (conformité européenne), marcaj **obligatoriu**; NU „Calitate Europeană”, NU „Comisia Europeană”.

#### De recunoscut (doar ca să elimini variante, fără ani și coduri)

| Standard | Pentru ce |
|---|---|
| ISO 9000 / **9001** / 9004 | calitate: vocabular / **certificare** / îmbunătățirea performanțelor |
| ISO 14001 | mediu |
| ISO 45001 | sănătate și securitate în muncă |
| ISO 22000 | siguranță alimentară |
| ISO 27000 / **27001** / 27002 | securitatea informației: vocabular / **certificare** / cod de bună practică |
| ISO 26000 / **SA 8000** | responsabilitate socială: ghid / **certificare** |
| **MIL-STD-105E = ISO 2859** | control statistic **la recepție prin atribute** (vezi cap. 4) |
| MIL-STD-414 = ISO 3951 | control prin **măsurare** |
| MIL-STD-1235C | control **secvențial** |
| **MIL-HDBK-217** | **predicția** fiabilității (λ previzional) |
| MIL-STD-781 | **încercări** de fiabilitate |

- **PDCA**: **P**lan (planifică) → **D**o (execută) → **C**heck (verifică) → **A**ct (acționează = îmbunătățire).
- Standardizarea e **voluntară** (majoritatea standardelor) sau **obligatorie** (sănătate, securitate, protecția vieții).
- Costul calității bune = **prevenire + evaluare**; costul non-calității = **defectări interne + externe**.

### 3. Personalități (doar recunoaștere)

> Nimic din capitolul acesta n-a picat în grilele din 2021–2026. Ajunge să recunoști perechile de mai jos.

| Cine / ce | Asociere |
|---|---|
| **Shewhart** | creatorul calității moderne; **fișele de control** |
| **Dodge și Romig** | **planuri de control de recepție** |
| **Deming** | **ciclul PDCA** |
| **Juran** | **trilogia** (planificare → control → îmbunătățire); de origine română |
| **Feigenbaum** | **TQC** – controlul total al calității |
| **Crosby** | **„zero defecte”** |
| **Ishikawa** | diagrama **„os de pește”** (fishbone) |
| **Motorola** | **Six Sigma** |
| **JUSE** (Japonia) | **metoda demeritelor** |

- Evoluția calității: **Inspecție ⊂ Controlul calității (QC) ⊂ Asigurarea calității (QA) ⊂ TQM**.
- Distribuția normală: μ ± σ = 68,27 %; μ ± 2σ = 95,45 %; μ ± 3σ = 99,73 %.

### 4. Controlul calității și controlul statistic de recepție

#### Clasificarea controlului calității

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

#### Ipoteze, erori, riscuri

- Controlul statistic se formalizează prin **teoria verificării ipotezelor statistice**.
  - Pentru indicatorul de conformitate θ se formulează **ipoteza nulă H0** (θ ∈ D_A) și **ipoteza alternativă H1** (θ ∈ D_R).
  - Dacă datele **x ∈ Δ_A, se acceptă H0**; dacă **x ∈ Δ_R, se respinge H0**.
  - Dacă Δ_A ∪ Δ_R nu acoperă tot spațiul, **e posibil să nu se ia nicio decizie, iar eșantionul trebuie mărit**.
- **Eroarea de ordinul I** = **respingerea ipotezei H0 când ea este adevărată**. **Eroarea de ordinul II** = **acceptarea ipotezei H0 când ea este falsă**.
- Probabilitățile lor sunt **riscurile** α și β. Din α și β impuse se calculează **criteriul de decizie** și **volumul eșantionului**.
- **α = riscul producătorului** = probabilitatea **respingerii unui lot bun**. **β = riscul beneficiarului** = probabilitatea **acceptării unui lot necorespunzător**. Valori tipice: **α = 5%, β = 10%**.

#### Planul de control atributiv

- Un **plan de control de recepție** are două elemente: **volumul eșantionului n** și **criteriul de acceptare**. Rezultatul este **numărul de defective d** (0 ≤ d ≤ n).
- **Plan simplu**:
  - acceptare dacă **d ≤ A** (numărul de acceptare = maximul de defecte pentru care lotul se acceptă);
  - respingere dacă **d ≥ R** (numărul de respingere = minimul de defecte la care lotul se respinge);
  - **R = A + 1**;
  - **α = P(d ≥ R | p = p1)**; **β = P(d ≤ A | p = p2)**.
- d este o **variabilă aleatoare discretă** (analogia urnei cu bile negre și albe):
  - fără repunere (cazul general): **distribuția hipergeometrică**, P(d) = C(D,d)·C(N−D, n−d)/C(N,n);
  - cu repunere (extragere **bernoulliană**): **distribuția binomială**, P(d) = C(n,d)·p^d·(1 − p)^(n−d).

#### Caracteristica operativă (CO) și AOQ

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

#### AQL în funcție de tipul defectelor

| Tip de defect | Descriere | AQL |
|---|---|---|
| **critic** | efecte grave asupra sistemului, sistemelor cu care interacționează, mediului sau factorilor umani | **0,1 (0,01) … 0,4%** |
| **major** | reduce **semnificativ** utilizarea | **0,4 … 1%** |
| **minor tip A** | reduce **puțin** utilizarea | **1,5 … 4%** |
| **minor tip B** | privește **aspectul estetic**, nu funcționalitatea | **4 … 10%** |

- **Defectele critice – mai ales cele de electro-securitate – NU sunt acceptate.**
- **Metoda demeritelor** (organismul japonez **JUSE**): fiecare categorie de defecte primește **un număr**, iar decizia se ia după încadrarea între anumite limite.

#### Tipuri de sondaj

- **Simplu**: un eșantion de n produse, cu d defecte. **d ≤ A** → lotul se acceptă; **d ≥ R** → lotul se respinge.
- **Dublu**:
  - primul eșantion n1, cu d1 defecte: d1 ≤ A1 → acceptare; d1 ≥ R1 → respingere;
  - dacă **A1 < d1 < R1**, se extrage al doilea eșantion n2 și se calculează **d = d1 + d2**: d ≤ A2 → acceptare; d ≥ R2 → respingere;
  - la ultima etapă **R2 = A2 + 1**, pentru că decizia este obligatorie.
- **Multiplu**: plan dublu repetat până la **cel mult 7 eșantioane**. Defectele **se cumulează** cu cele din eșantioanele anterioare.
- **Secvențial**: **mărimea eșantionului NU este stabilită apriori**. Decizia se ia după poziția punctului **(n, d)** față de două drepte paralele.
  - Acceptare: **d ≤ −h1 + s·n**. Respingere: **d ≥ h2 + s·n**. Între drepte este **zona de indecizie**, unde se continuă extragerea.
  - Cu G = lg(p2/p1) + lg[(1 − p1)/(1 − p2)]: **−h1 = lg[β/(1 − α)]/G**; **h2 = lg[(1 − β)/α]/G**; **s = lg[(1 − p1)/(1 − p2)]/G**.

#### Standarde de control statistic

| Standard | Utilizare |
|---|---|
| **MIL-STD-105E** = ANSI/ASQ Z1.4 = **ISO 2859** = BS 6001 (în România **STAS 3160-84**, azi SR ISO 2859) | control statistic **la recepție prin atribute** |
| **MIL-STD-414** = **ISO 3951** = BS 6002 | control statistic **prin măsurare** |
| **MIL-STD-1235C** | control statistic **secvențial** (producție continuă) |

- **MIL-STD-105E (1989)** a înlocuit MIL-STD-105D (1963). Până în 2000 se foloseau **rigle de calcul**; azi, calculatorul.

#### Proiectarea planului cu MIL-STD-105E / ISO 2859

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

#### Severitatea controlului și regulile de trecere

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

#### Lucrarea 1 – Controlul statistic de recepție (MIL-STD-105E)

Controlul de recepție prin atribute după MIL-STD-105E / STAS 3160-84. Pentru un lot N s-a aflat litera de cod (Nc = II), apoi planurile simplu, dublu și multiplu pentru AQL = 0,15; 0,65; 2,5; 10% (cele 4 tipuri de defecte), la severitate normală. Exemplu: N = 5000 → litera L; plan simplu n = 200, A = 3, R = 4 la AQL 0,65%. S-au comparat controlul normal și cel sever (la sever, A și R scad) și s-au trasat curbele CO. Controlul prin atribute e mai ieftin, dar dă mai puțină informație decât cel prin măsurare.

> ⚠ Controlul prin atribute presupune **doar o decizie binară** („corespunzător” / „necorespunzător”). Nu implică nici control 100%, nici eșantionare.

> ⚠ MIL-STD-105 / ISO 2859 = **control statistic al calității la recepție prin atribute** (nu prin măsurare, nu pe flux), cu **7 niveluri de control: 3 generale + 4 speciale**. Date de intrare: **N, Nc, AQL, tipul sondajului (și severitatea)**; n, A, R rezultă din tabele (nu se dau n, α sau β).

> ⚠ La grile, **implozia tubului cinescop = defect critic, AQL 0,1…0,4%**. La **„lipsa imaginii”**, cheia Moodle validată de mai multe ori a fost tot **„defect critic, AQL 0,1…0,4%”**, deși după tabel ar fi defect major (0,4…1%; în variante apare „0,4…1,5%”).

> ⚠ CO = probabilitatea de **acceptare** (nu de respingere) în funcție de proporția de defecte; este **mai abruptă la control mai sever**. AQL ↔ Pa = 1 − α; LQ ↔ Pa = β.

### 5. Fiabilitatea: tipuri, defectare, mediu

> Istoricul (Coleridge 1816, AGREE, RADC, catedra din 1971) n-a picat niciodată; l-am scos. Rămâne ce poate pica.

- **Defectarea** = **încetarea capacității** unui sistem de a-și îndeplini funcția specificată.
- Un **studiu de fiabilitate** cere: definirea **bunei funcționări** (și a criteriilor de defectare), a **condițiilor de funcționare** (inclusiv gama de temperaturi) și a **duratei de funcționare**.

| Tipul fiabilității | Când / cum se determină |
|---|---|
| **Previzională** | **în faza de proiectare** (calcul cu λ din cataloage / MIL-HDBK-217) |
| **Experimentală** (de laborator) | prin **încercări de fiabilitate** pe **prototip / seria zero**; verifică calculele previzionale |
| **Operațională** (efectivă) | **în exploatare reală**, la beneficiar |
| **Nominală** | **prescrisă** prin tema de proiectare, contracte, caiete de sarcini |

- **Temperatura** are influența majoră: cauzele defectărilor electronice sunt **temperatura 55 %**, vibrațiile 20 %, umiditatea 19 %, praful 6 %.
- Proiectarea se face **în cazul cel mai nefavorabil (worst case design)**, cu zonare de mediu: climatică, seismică, hidrografică.
- Indicatorii de fiabilitate pot fi **generali** (pentru orice componentă sau sistem) sau **specifici** (unei categorii de sisteme).

### 6. Indicatorii de fiabilitate și relațiile dintre ei

#### Indicatorii generali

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

#### Definiții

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

#### Tabelul 9.1 – relații între indicatori

| Indicator | în funcție de f | în funcție de F sau R | în funcție de z |
|---|---|---|---|
| **F(t)** | ∫₀ᵗ f(u) du | 1 − R(t) | 1 − exp[−∫₀ᵗ z(u) du] |
| **f(t)** | – | dF/dt = −dR/dt | z(t)·exp[−∫₀ᵗ z(u) du] |
| **R(t)** | ∫ₜ^∞ f(u) du | 1 − F(t) | exp[−∫₀ᵗ z(u) du] |
| **z(t)** | f(t) / ∫ₜ^∞ f(u) du | [1/(1 − F)]·dF/dt = −(1/R)·dR/dt | – |
| **m** | ∫₀^∞ t·f(t) dt | ∫₀^∞ [1 − F(t)] dt = ∫₀^∞ R(t) dt | ∫₀^∞ exp[−∫₀ᵗ z(u) du] dt |

#### Curba „cadă de baie”

| Perioada | z(t) | Cauze | Legi de modelare |
|---|---|---|---|
| **defectări infantile** (de tinerețe, burn-in, stabilizare) | **descrescătoare** | defecte de fabricație („infant mortality”) | normală, log-normală, **Weibull β < 1** |
| **viață utilă** (durata normală de serviciu) | **constantă, z = λ** | defectări **întâmplătoare (aleatoare)** | **exponențială**, Weibull β = 1 |
| **uzură** (după durata normală de serviciu) | **crescătoare** | **uzură** (wear-out) | normală, log-normală, **Weibull β > 1** |

- **În viața utilă z(t) = λ = constant**, iar λ = 1/MTBF. **λ este dată de catalog** pentru componentele electronice.

#### Clasificarea componentelor după λ

| Nivel | λ |
|---|---|
| **grand public** | **λ > 10⁻⁶ h⁻¹** |
| **industrial** | 10⁻⁹ ≤ λ < 10⁻⁶ h⁻¹ |
| **profesional** | 10⁻¹² ≤ λ < 10⁻⁹ h⁻¹ |
| **spațial** | **λ < 10⁻¹² h⁻¹** |

#### MTTF, MTFF, MTBF, MTTD, MTTR

- **MTTF** = Mean Time To Failure; **MTFF** = Mean Time to First Failure; **MTBF** = Mean Time Between Failures (toate trei: media timpului de bună funcționare).
- **MTTD** = timpul mediu de diagnoză; **MTTR** = Mean Time To Repair.
- Succesiunea: funcționare (MTTF) → prima defectare → diagnoză (MTTD) → reparare (MTTR) → funcționare (MTTF) → a doua defectare. Deci **MTBF = MTTD + MTTR + MTTF**.

#### Garanția și Legea 449/2003

- **t_α = timpul până la care apar n·α defectări = PERIOADA DE GARANȚIE.**
- De la **01.01.2007** (aderarea României la UE) se aplică **Legea nr. 449/2003** privind **vânzarea produselor și garanțiile asociate**.
  - Termenul de garanție comercial este cel din **certificatul de garanție**.
  - **Durata medie de utilizare a produselor este de 3–5 ani.**
  - În garanție, furnizorul trebuie să **repare sau să înlocuiască** produsul. După o reparație, **garanția se prelungește cu perioada petrecută în service**.

#### Legea exponențială și calcule tip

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

### 7. Legi de repartiție

#### Alegerea legii de repartiție

- Legea timpului de funcționare se poate stabili pe **două direcții**:
  - (1) din **mecanismele fizico-chimice ale defectării**, legea se deduce **teoretic**; așa s-au obținut **legea Birnbaum-Saunders**, **legea valorii extreme (Gumbel)** și **legea alfa**;
  - (2) din **concordanța cu rezultatele experimentale**, se alege o lege din **statistica matematică**: **normală, lognormală, exponențială, Rayleigh** etc.
- **În practică cele două direcții se combină.** Se pornește de la **un grup de legi**, se **elimină cele care nu concordă** cu experimentul, iar **alegerea finală se face din considerente fizice**.
- Legile folosite pentru timpul de bună funcționare sunt **exponențială, Weibull, normală, log-normală**. Binomiala și hipergeometrica țin de controlul prin eșantionare.

#### Legea exponențială (parametru λ)

- f = λe^(−λt); F = 1 − e^(−λt); **R = e^(−λt)**; **z(t) = λ = constant**.
- **m = 1/λ**; **D = 1/λ²**; **t_F = (1/λ)·ln[1/(1 − F)]** (t_F = timpul până la care se defectează fracțiunea F).
- Pe grafic, f pornește de la λ și scade, iar **z este o dreaptă orizontală**. Modelează **viața utilă**.

#### Legea Weibull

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

#### Legea normală (m0 – media, σ0 – abaterea medie pătratică)

- f(t) = [1/(σ0√(2π))]·exp[−½·((t − m0)/σ0)²]
- F(t) = Φ((t − m0)/σ0); **R(t) = Φ((m0 − t)/σ0)**; z = f/R
- **m = m0**; **D = σ0²**; t_F = m0 + Φ⁻¹(F)·σ0
- **Φ(x) = ∫ de la −∞ la x din (1/√(2π))·e^(−u²/2) du** = **funcția Laplace**.
- Pe grafic, f este un clopot simetric, toate curbele R trec prin 0,5 la t = m0, iar **z este crescătoare** (uzură).

#### Legea log-normală (ln t urmează o lege normală cu m0, σ0)

- f(t) = [1/(t·σ0√(2π))]·exp[−½·((ln t − m0)/σ0)²]
- F(t) = Φ((ln t − m0)/σ0); R(t) = Φ((m0 − ln t)/σ0)
- **m = exp(m0 + σ0²/2)**; D = exp(2m0 + σ0²)·(exp σ0² − 1); t_F = exp[m0 + Φ⁻¹(F)·σ0]
- Pe grafic, f este asimetrică, iar **z crește, atinge un maxim, apoi scade**.

> ⚠ **β < 1 → defectări infantile; β = 1 → exponențială (viață utilă); β > 1 → uzură.** Exponențiala este Weibull cu β = 1, γ = 0, η = 1/λ.

> ⚠ La Weibull: **α = scară, β = formă, γ = poziție, η = viață caracteristică (63,2%)**. **Γ** = funcția **Euler de speța 1**; **Φ** = funcția **Laplace**.

> ⚠ Fiabilitatea se modelează cu legile **exponențială, normală, log-normală, Weibull**, nu cu legile binomială, hipergeometrică sau „liniară”.

### 8. Estimarea indicatorilor: neparametrică și parametrică

#### Două abordări

| | Neparametrică | Parametrică |
|---|---|---|
| Legea de distribuție | **nu trebuie determinată apriori** (contează doar valorile numerice) | se determină **în prima etapă**, apoi se estimează indicatorii |
| Avantaj | **procedură mai simplă**; se aplică și când legea nu poate fi identificată | permite **extrapolarea** și o **mai bună valorificare** a rezultatelor; indicatorii se calculează la orice moment |
| Dezavantaj | **nu permite extrapolarea indicatorilor pentru durate diferite de durata încercării** | cere un test de concordanță pentru lege |

- Din date se obțin **estimații** (valori orientative), pentru că se cunoaște doar un eșantion:
  - **estimația punctuală** = o singură valoare;
  - **estimația cu interval de încredere** = un interval care conține valoarea adevărată cu probabilitatea **1 − α (nivelul de încredere)**.

#### Estimarea neparametrică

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

#### Estimarea parametrică și testarea legii

- Etapele: **(a) identificarea legii** (verificarea ipotezelor statistice); **(b) estimarea parametrilor**; **(c) calculul indicatorilor** pentru orice moment.
- Se formulează **H0** privind natura legii (ex. „legea este Weibull”) și **H1**, care exclude legea propusă. Se compară **funcția de repartiție teoretică** cu **cea estimată punctual**.
- **Eroarea de speța I** = respingerea lui H0 când este adevărată; **eroarea de speța a II-a** = acceptarea lui H0 când este falsă. Probabilitățile lor nu trebuie să depășească valori impuse inițial.

#### Testul Kolmogorov–Smirnov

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

#### Hârtii (rețele) probabilistice

- O rețea de probabilitate este un sistem de axe în care **funcția de repartiție teoretică apare LINIARĂ**.
  - Se trec punctele [t_i, F̂(t_i)], cu **F̂(t_i) = i/(n + 1)** (laborator) sau rangurile mediane (i − 0,3)/(n + 0,4).
  - Se trasează dreapta prin **metoda celor mai mici pătrate**.
  - Se compară ecartul maxim cu valoarea K–S și **se citesc grafic parametrii** legii.
- **Hârtia Weibull**: **−ln ln[1/(1 − F)] = −β·ln t + ln α**. Ordonata e ∝ ln ln[1/(1 − F)], iar abscisa ∝ ln t.
  - **Panta dreptei = β**.
  - **η = timpul la care dreapta atinge F = 63,2%** (toate dreptele trec prin 63,2% la t = η).
- **Hârtia normală / log-normală**: **μ = t₅₀%**; **σ = (t₈₄% − t₁₆%)/2**.
- **Hârtia exponențială** (R în scară logaritmică): **1/λ = MTBF = timpul la care R = 1/e ≈ 36,8%**.

#### Lucrarea 2 – Estimarea neparametrică

Încercare pe **1000 de tranzistoare**, măsurate din 100 în 100 h până la 3000 h (575 defecte). Tabel cu F̂, R̂, f̂ = Δr/(n·Δt), ẑ = Δr/(n(t)·Δt) (n(t) la începutul intervalului) și graficele lor. Cuantile (prin interpolare): t̂₀,₁ ≈ 231 h, t̂₀,₅ ≈ 2780 h; t̂₀,₉ nu se poate determina. R̂(500, 1500) = R̂(1500)/R̂(500) ≈ 0,82. m̂, D̂, σ̂ **nu se pot estima** (încercare trunchiată). Feedback-ul profesorului: „Pentru F(t) și R(t) se poate face o estimare neparametrică, iar pentru m și D nu se poate face o astfel de estimare.”

#### Lucrarea 3 – Estimarea parametrică

**Încercare exhaustivă pe 24 de fotodiode**; punctele i/(n + 1) pe hârtiile **exponențială, Weibull și normală**, test K–S la mai multe niveluri de risc. Exponențiala a fost respinsă la nivelurile uzuale de risc; s-a adoptat **legea Weibull**, cu **β ≈ 2,97 (> 1, uzură)** și **η ≈ 614 h**. Datele grupate pe intervale se prelucrează neparametric (F̂, R̂, f̂, ẑ). Testul de concordanță e necesar pentru că legea este doar o ipoteză de confruntat cu datele.

> ⚠ Metodele **parametrice** permit **extrapolarea** și o **mai bună valorificare** a rezultatelor; metodele **neparametrice NU permit extrapolarea**.

> ⚠ La o încercare trunchiată, F̂(t) și R̂(t) se estimează neparametric, dar **m̂ și D̂ nu**. La grila cu un astfel de tabel, cheia a inclus și „nu se poate face o estimare parametrică a F(t), R(t)”.

> ⚠ Exemplu: n = 100, r(200) = 10, r(300) = 15 ⇒ f̂(200,300) = 5/(100·100) = 5·10⁻⁴ h⁻¹, iar ẑ(200,300) = 5/(90·100) ≈ 5,56·10⁻⁴ h⁻¹. Pe intervalul (200, 400), Δt = 200 h.

> ⚠ Testul K–S servește la **testarea legii de distribuție**. Nu proiectează planuri de recepție, nu face calcul previzional și nu rezolvă diagrame nedecompozabile.

### 9. Fiabilitatea sistemelor: modele, structuri serie, paralel, mixte și nedecompozabile

#### Abordări, ipoteze, etape

- **Abordarea globală** se folosește la **prelucrarea datelor din încercările de fiabilitate** (sistemul e o cutie neagră, Y = φ(X)).
- **Abordarea structurală** este **cea mai des utilizată** și permite și **optimizarea** fiabilității.
- **Analiza fiabilității sistemelor** pornește de la **(1) fiabilitățile elementelor, (2) structura fiabilistică și (3) solicitările** (electrice, mecanice, termice).
- **Ipoteze uzuale**:
  - **2 stări** (bună funcționare / defectare); mai realist, mai multe stări: **scurtcircuit, întrerupere, derivă de parametru**;
  - **independența defectărilor**; mai realist, defectări interdependente.
- **Etapele analizei**: **SISTEM →(modelare funcțională)→ MODEL FUNCȚIONAL →(modelare fiabilistică)→ MODEL DE FIABILITATE →(evaluare)→ PARAMETRII DE FIABILITATE AI SISTEMULUI**.
- **Datele de fiabilitate** provin din **normative, baze de date, cataloage și încercări de fiabilitate**.

#### Clasificarea modelelor de fiabilitate

| Bazate pe SUCCES (bună funcționare) | Bazate pe DEFECTARE (insucces) |
|---|---|
| **diagrame de fiabilitate** (modele logice / structurale **MLF / MSF**, RBD) | **AMDEC / FMEA – FMECA** |
| **grafuri de fiabilitate** | **arbori de defectare** |
| **modele Markov / semi-Markov** | **diagrame cauză-efect** |
| **rețele Petri** | |
| **arbori de evenimente** | |

#### Modele bazate pe succes

- **Diagramele de fiabilitate (MLF/MSF)** sunt de **4 tipuri: serie, paralel, mixt, nedecompozabil la serie/paralel** (standard SR EN 61078).
- **Grafurile de fiabilitate**: arcele sunt elementele. Sistemul funcționează dacă există **cel puțin o cale** de la intrare la ieșire.
- **Modelele Markov** descriu stările sistemului și tranzițiile dintre ele, deci modelează și **repararea** (disponibilitatea).
  - Modelul cu **două stări**: OK → Defect cu probabilitatea **λΔt**; Defect → OK cu **μΔt** (μ = rata de reparare).
  - Disponibilitatea staționară este A = μ/(λ + μ). Exemple: logica 2 din 3 (2oo3); două motoare (SAE ARP 4761).
- **Rețeaua Petri** = **graf orientat bipartit**, cu noduri **locuri** sau **tranziții**. **Fiecare arc leagă un loc de o tranziție.**
- **Arborele de evenimente**: **eveniment inițiator** → **evenimente-pivot** (ramificații DA/NU) → **consecințe**. Probabilitatea unei secvențe = produsul probabilităților de pe ramură (ex. 0,1·0,6·0,7·0,8·0,9 = 0,03024).

#### Structura serie

- Sistemul funcționează doar dacă funcționează **toate** elementele: **S = E1 ∩ E2 ∩ … ∩ En**.
- Cu defectări independente: **R_S = ∏ Ri**.
- Cu defectări dependente apar probabilități condiționate, R_S = P(E1)·P(E2/E1)·…; ele sunt greu de evaluat, de aceea **uzual se folosește independența**.
- **R_S ≤ min Ri** și scade când n crește; pentru elemente identice R_S = Rⁿ (nomogramă).
- Cu rate constante: **λ_S = Σλi**, **m_S = 1/Σλi**.
- Un **circuit electronic** (etaj cu tranzistor, rezistoare, condensatoare) are **model serie**: **rata de defectare = suma ratelor** componentelor. Tot serie este **RAID-0**.

#### Structura paralel

- Sistemul funcționează dacă funcționează **cel puțin un** element: **S = E1 ∪ … ∪ En**.
- Cu **relațiile lui De Morgan**, **S̄ = Ē1 ∩ … ∩ Ēn**, deci e **mai avantajos să se lucreze cu probabilitățile de defectare**.
- Cu defectări independente: **F_P = ∏ Fi** și **R_P = 1 − ∏(1 − Ri)**. Pentru două elemente, R = R1 + R2 − R1R2.
- **R_P ≥ max Ri**: redundanța crește fiabilitatea.
- Cu rate constante, două elemente: **m = 1/λ1 + 1/λ2 − 1/(λ1 + λ2)**.
- Modelul paralel presupune **rezerve „calde”**, care preiau instantaneu funcția. Rezervele **„reci”** cer comutare.

#### Structuri mixte, redondante, k din n

- **Structurile mixte** se reduc **din aproape în aproape** la serie și paralel.
- **Serie-paralel** = blocuri paralele legate în serie: R = ∏ᵢ[1 − ∏ⱼ q_ij]. Exemplu: **RAID-1** (perechi oglindite, puse în serie).
- **Paralel-serie** = ramuri serie legate în paralel: R = 1 − ∏ᵢ[1 − ∏ⱼ p_ij].
- **Redondanța totală de ordinul k** = **k + 1 ramuri** în paralel: R = 1 − (1 − R_ramură)^(k+1).
- **k din n**: sistemul funcționează dacă funcționează **cel puțin k** din n elemente.
  - **k = n → serie**; **k = 1 → paralel**.
  - La elemente identice: R = Σ de la i = k la n din C(n,i)·Rⁱ·(1 − R)^(n−i).
  - Exemple: consolele unei fregate (5 din 8); poarta de vot 2/3.
- **Exemplu de grilă**: A – (B ∥ C–D) – E, cu toate Ri = 0,8: R_S = 0,8·[1 − 0,2·(1 − 0,64)]·0,8 = **0,594**, deci **F_S = 0,406**.

#### Structuri nedecompozabile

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

#### Lucrarea 4 – Modele structurale de fiabilitate

**Serie**: 1000 de componente cu λ = 10⁻⁵ h⁻¹ dau λ_S = 10⁻² h⁻¹, R(50 h) = e^(−0,5) ≈ 0,607 și m = 1/λ_S = 100 h. **Paralel**: λ1 = 3·10⁻⁵ și λ2 = 5·10⁻⁵ h⁻¹ dau R(1000 h) = e^(−0,03) + e^(−0,05) − e^(−0,08) ≈ 0,9986 și m = 1/λ1 + 1/λ2 − 1/(λ1 + λ2) ≈ 40 833 h, față de 12 500 h în serie. Sistemul **mixt** (Ri = 0,98) s-a redus pas cu pas. **Puntea** s-a rezolvat cu Bayes (E element cheie), apoi s-au enumerat legăturile minimale (AB, CD, AED, CEB) și tăieturile minimale (AC, BD, AED, CEB). La rețele, **mesh-ul** (total interconectat, mai multe căi) iese mai fiabil decât **inelul**.

> ⚠ Pe **succes** se bazează diagramele și **grafurile** de fiabilitate, Markov, Petri și **arborii de evenimente**. Pe **insucces** se bazează **AMDEC/FMEA**, **arborii de defectare** și **diagramele cauză-efect**.

> ⚠ Puntea este **diagrama de fiabilitate a unui subsistem nedecompozabil**. Se rezolvă cu **teorema probabilității totale (Bayes)** ȘI cu **transfigurările triunghi–stea** (se bifează ambele), nu cu legea lui Ohm sau Kolmogorov–Smirnov.

> ⚠ La serie, R_S = ∏Ri și **λ_S = Σλi** (suma, nu produsul). La paralel, **F_P = ∏Fi**. Redondanța de ordinul k are **k + 1** ramuri.

> ⚠ Matricea de conexiune are dimensiunea **numărului de noduri**, iar [C]^r dă căile de **mărime r**.

### 10. Fiabilitatea previzională și influența solicitărilor

#### Calculul previzional

- **Fiabilitatea previzională** se determină **din faza de proiectare**. Calculul previzional = **determinarea indicatorilor pornind de la modelul funcțional și de la modelul de fiabilitate al sistemului**, cu λ din normative, baze de date și cataloage.
- Ideea de bază: **defectarea sistemului reflectă defectarea părților**. Părțile formează un **model serie**: **λ_sistem = Σλ_componente**, R = e^(−λ_S·t), MTBF = 1/λ_S.

#### Legea lui Arrhenius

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

#### MIL-HDBK-217 și factorii π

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

#### Derating și alte standarde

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

#### Lucrarea 5 – Influența solicitărilor și a mediului

Sistem cu **4 rezistoare cu peliculă de carbon, 3 condensatoare ceramice și un tranzistor** ⇒ **model serie**, λ_S = 4λR + 3λC + λT. Ratele λp (MIL-HDBK-217F, sqconline.com) s-au calculat cu K = 0,5 în trei medii: **laborator GB (20 °C)**, **aerian AIF (40 °C)**, **naval NS (60 °C)**; apoi s-a trasat R(t) = e^(−λp·t) pe 0–1000 h. λp a fost de zeci de ori mai mare în mediile aerian și naval decât în laborator. A scăzut la temperatură mai mică, la calitate mai bună (S față de R: de ~3,3 ori) și prin derating. Bonus RDF 2000 (FIT, caz favorabil / nefavorabil): dioda 1N4148 ≈ 2,6 / 19,3; LM741 ≈ 11,8 / 213.

> ⚠ Variația ratei defectărilor în funcție de solicitări se modelează cu **legea lui Arrhenius** (nu binomială, nu Kolmogorov–Smirnov, nu „lineară”).

> ⚠ Calculul **previzional** = indicatori determinați **pornind de la modelele funcțional și de fiabilitate** ale sistemului. Metodele parametrice/neparametrice prelucrează date experimentale.

> ⚠ În predicție, componentele formează un **model serie**: λ_sistem = Σλi. λp se exprimă în defectări/10⁶ h; **πE** = mediu, **πT** = temperatură, **πQ** = calitate.

### 11. Sisteme de mare răspundere funcțională: AMDEC/FMEA, arbori de defectare, diagrame cauză-efect, risc

#### Context și abordări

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

#### AMDEC / FMEA / FMECA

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

#### Arbori de defectare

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

#### Diagrame cauză-efect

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

#### Analize de risc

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

---

## 5. Grilele din anii trecuți – rezolvate (P1–P52)

Format: `- [x]` = variantă corectă (de bifat), `- [ ]` = greșită; „De ce” = justificarea; „Sursă” = de unde știm cheia; „Încredere” = cât de sigur e răspunsul. Variantele marcate „(doar în varianta …)” apar numai într-o versiune a întrebării.

Bancă unificată pentru lucrarea finală CAF (15 dec. 2026), din: ian 2021 (16 încercări Moodle cu cheie ✓/✗), mai 2021 (5 încercări, cheie dedusă din punctaj), poze făcute în timpul unui examen (fără cheie), apr 2026 (5 întrebări rezolvate) și enunțuri din caf-copy. Notarea este totul-sau-nimic: bifează exact variantele [x], nici una în plus; o opțiune marcată „(doar în varianta …)” apare numai în acea versiune a întrebării. Total 52 de întrebări: cap. 1 – 9, cap. 2 – 1, cap. 3 – 9, cap. 4 – 5, cap. 5 – 4, cap. 6 – 8, cap. 7 – 7, cap. 8 – 4, cap. 9 – 5.

### 1. Calitate, standarde, marcaj CE, management

#### P1. Calitatea și conformitatea:
- [ ] sunt concepte identice
- [x] conformitatea este latura statică a calității
- [ ] conformitatea este latura dinamică a calității
- [ ] calitatea este latura statică a conformității
> **De ce:** Conformitatea = calitatea la t = 0 (la livrare), adică latura statică a calității. Laturile dinamice (în timp) sunt fiabilitatea, mentenabilitatea și securitatea (curs 1).
> **Sursă:** ian 2021 (9×, cheie Moodle ✓) · poze examen · caf-copy (enunț) · **Încredere:** mare

#### P2. Standardul ISO 9000 este utilizat pentru:
- [ ] niciunul dintre celelalte răspunsuri
- [ ] certificarea sistemului de management al calității unei companii
- [x] specificarea terminologiei pentru certificarea sistemului de management al securității IT al unei companii
- [ ] certificarea calității produselor unei companii
> **De ce:** Prin eliminare din cheie: „certificarea SMC” a primit ✗ de 5 ori în ian 2021 (aceea e ISO 9001), iar în mai 2021 „niciunul” bifat singur și „certificarea produselor” bifată singură au luat 0. Rămâne „specificarea terminologiei…”: ISO 9000 chiar este „principii fundamentale și vocabular” (terminologie), iar „securității IT” pare copiat de la întrebarea despre ISO 27000. Atenție: băncile vechi recomandau „niciunul”, dar mai 2021 arată că e greșit.
> **Sursă:** ian 2021 (7×, nicio încercare corectă, ✗ Moodle) · mai 2021 (2×, 0 puncte) · **Încredere:** medie

#### P3. Standardul ISO 9001 este utilizat pentru:
- [ ] niciunul dintre celelalte răspunsuri
- [ ] certificarea calității produselor unei companii
- [ ] atât pentru certificarea calității produselor unei companii, cât și pentru certificarea sistemului de management al calității unei companii
- [x] certificarea sistemului de management al calității unei companii
> **De ce:** ISO 9001 = SMC – Cerințe, standardul după care se certifică sistemul de management al calității (curs 1). ISO nu certifică produse, deci varianta „atât … cât și …” e greșită.
> **Sursă:** ian 2021 (9×, cheie Moodle ✓) · mai 2021 (2×, 2/2) · caf-copy (enunț) · **Încredere:** mare

#### P4. Standardul ISO 27000 este utilizat pentru:
- [ ] certificarea calității și securității produselor unei companii
- [x] specificarea terminologiei pentru certificarea sistemului de management al securității IT al unei companii
- [ ] certificarea sistemului de management al securității IT al unei companii
- [ ] niciunul dintre răspunsuri
> **De ce:** ISO/IEC 27000 = „privire de ansamblu și vocabular” pentru SMSI; certificarea se face după ISO 27001, de aceea „certificarea SMSI” a primit ✗. Nu confunda 27000 (vocabular) cu 27001 (certificare).
> **Sursă:** ian 2021 (9×, ✗ Moodle pe „certificarea SMSI” și pe „niciunul”) · mai 2021 (2×, 1/1 cu această variantă) · **Încredere:** mare

#### P5. Standardele ISO 27001 sunt utilizate pentru:
- [x] certificarea sistemului de management al securității IT al unei companii
- [ ] atât pentru certificarea calității și securității produselor unei companii, cât și pentru certificarea sistemului de management al securității IT al unei companii
- [ ] niciunul dintre celelalte răspunsuri
- [ ] certificarea calității și securității produselor unei companii
> **De ce:** ISO/IEC 27001 = SMSI – Cerințe; după el se certifică sistemul de management al securității informației. ISO nu certifică produse, deci variantele cu „produselor” sunt greșite.
> **Sursă:** ian 2021 (7×, cheie Moodle ✓) · mai 2021 (2×, 2/2) · **Încredere:** mare

#### P6. Normativele din seria ISO 27000 (restul enunțului nu se vede în sursă):
- variantele nu se văd în surse
> **De ce:** Variantele nu se văd în sursă; răspuns din curs: seria ISO/IEC 27000 = familia de standarde pentru sistemele de management al securității informației (SMSI, securitate IT): 27000 – privire de ansamblu și vocabular, 27001 – cerințe (după el se certifică), 27002 – cod de bună practică. Bifează variantele care leagă seria de securitatea informației; nu pe cele cu calitatea, mediul sau produsele.
> **Sursă:** caf-copy (doar enunțul) · **Încredere:** medie

#### P7. Simbolul „CE” care apare pe produsele europene:
- [ ] înseamnă „Calitate Europeană”
- [x] este o marcare obligatorie pentru produsele de folosință îndelungată comercializate în UE
- [ ] înseamnă „Comisia Europeană”
- [x] înseamnă „Conformitate Europeană”
> **De ce:** Curs 2, slide 54: „Marcajul CE este o marcare OBLIGATORIE a unor produse, din cadrul SEE”; CE = „conformité européenne” = conformitate europeană (producătorul declară că produsul respectă cerințele UE de securitate, sănătate și mediu). Profesorul scrie „OBLIGATORIE” cu majuscule, deci afirmația despre marcarea obligatorie e aproape sigur în cheie; „Calitate” și „Comisia” sunt capcane. Riscul: „de folosință îndelungată … în UE” nu e formularea exactă din curs („a unor produse … SEE”).
> **Sursă:** apr 2026 · **Încredere:** medie

#### P8. Certificarea sistemului de management al responsabilității sociale ale unei companii se realizează utilizând normativul:
- variantele nu se văd în surse
> **De ce:** Variantele nu se văd în sursă; răspuns din curs: SA 8000 (Social Accountability), standardul certificabil pentru responsabilitate socială. Capcane probabile: ISO 26000 este doar un ghid (guidelines), nu se certifică; ISO 9001 = calitate, ISO 14001 = mediu, ISO 45001 = sănătate și securitate ocupațională, ISO 27001 = securitatea informației.
> **Sursă:** caf-copy (doar enunțul) · **Încredere:** medie

#### P9. Standardele în domeniul sistemelor de management sunt implementate pe baza:
- variantele nu se văd în surse
> **De ce:** Variantele nu se văd în sursă; răspuns din curs (curs 1, slide 13): „Ciclul Deming stă la baza implementării tuturor standardelor moderne privind certificarea sistemelor de management” – ciclul PDCA (Plan–Do–Check–Act) = roata lui Deming. Dacă apar ca variante separate „ciclul PDCA” și „roata lui Deming”, bifează-le pe amândouă: sunt același lucru.
> **Sursă:** caf-copy (doar enunțul) · **Încredere:** medie

### 2. Securitate, siguranța în funcționare, mentenabilitate, disponibilitate

#### P10. Securitatea și siguranța în funcționare:
- [x] securitatea este componenta dinamică a siguranței în funcționare
- [ ] siguranța în funcționare este componenta dinamică a securității
- [ ] sunt concepte identice
- [x] sunt concepte diferite
> **De ce:** Cheia are 2 variante: „sunt concepte diferite” a primit ✓, dar bifată singură a dat 0 (de 2 ori); varianta inversă („siguranța … componenta dinamică a securității”) a primit ✗, iar „identice” contrazice „diferite”. Curs 1: siguranța în funcționare (dependability) e conceptul integrator al componentelor dinamice ale calității (fiabilitate, mentenabilitate, disponibilitate, securitate), deci securitatea e o componentă dinamică a ei.
> **Sursă:** ian 2021 (7×, ✓/✗ Moodle; o încercare corectă, dar fără bife vizibile) · caf-copy (enunț) · **Încredere:** medie

### 3. Control statistic de recepție (MIL-STD-105E / ISO 2859, caracteristica operativă, AQL, sondaje)

#### P11. Controlul calității prin atribute presupune că:
- [ ] se face un control 100% asupra calității produselor
- [ ] calitatea produselor se controlează prin eșantionare
- [ ] produsele se controlează prin eșantionare (doar în varianta 27 mai 2021)
- [x] se ia o decizie binară (corespunzător / necorespunzător) asupra calității produselor
- [ ] niciunul dintre răspunsuri
> **De ce:** „Prin atribute” = fiecare produs e clasat bun/defect (decizie dihotomică go/no go, curs 2). Se poate face și 100%, și prin sondaj, deci eșantionarea NU e o presupunere a lui. Capcana clasică: cine a bifat și „eșantionare” a luat 0 (de peste 10 ori).
> **Sursă:** ian 2021 (16×, cheie Moodle ✓/✗) · mai 2021 (5×, 2× 1/1 doar cu decizia binară) · poze examen · **Încredere:** mare

#### P12. Caracteristica operativă a planului de control de recepție atributiv prin sondaj:
- [ ] reprezintă variația probabilității de respingere a lotului în funcție de proporția de defecte din lot
- [x] reprezintă variația probabilității de acceptare a lotului în funcție de proporția de defecte din lot
- [ ] este cu atât mai abruptă cu cât controlul este mai puțin sever
- [x] este cu atât mai abruptă cu cât controlul este mai sever
> **De ce:** CO = Pa(p), probabilitatea de acceptare a lotului în funcție de proporția de defecte. Cu cât controlul e mai sever, curba e mai abruptă și se apropie de CO ideală (control 100%, treaptă). Cine a bifat doar „acceptare” a luat 0.
> **Sursă:** ian 2021 (16×, cheie Moodle ✓) · mai 2021 (5×, 2× 2/2) · poze examen · **Încredere:** mare

#### P13. Normativul MIL-STD-105 / ISO 2859 se referă la:
- [ ] controlul progresiv al calității prin măsurare
- [ ] controlul pe flux al calității prin atribute
- [ ] controlul statistic pe flux al calității prin atribute (doar în varianta 27 mai 2021)
- [x] controlul statistic al calității la recepție prin atribute
- [ ] controlul statistic al calității la recepție prin măsurare
> **De ce:** MIL-STD-105E = ISO 2859: planuri de eșantionare pentru recepție prin atribute. Prin măsurare = MIL-STD-414 / ISO 3951; secvențial (producție continuă) = MIL-STD-1235C. Varianta „pe flux” a primit ✗.
> **Sursă:** ian 2021 (7×, cheie Moodle ✓/✗) · mai 2021 (3×, 2/2) · poze examen · **Încredere:** mare

#### P14. Conform normativului MIL-STD-105E / ISO 2859 se definesc un număr de:
- [ ] 4 niveluri de control (2 generale, 2 speciale)
- [ ] 5 niveluri de control (2 generale, 3 speciale)
- [x] 7 niveluri de control (3 generale, 4 speciale)
- [ ] 9 niveluri de control (4 generale, 5 speciale)
> **De ce:** 3 niveluri generale (I, II, III; uzual II) + 4 speciale (S-1…S-4) = „tabelul celor 7 niveluri de control” (curs 2).
> **Sursă:** ian 2021 (7×, cheie Moodle ✓) · mai 2021 (2×, 2/2) · poze examen · caf-copy (enunț) · **Încredere:** mare

#### P15. Pentru proiectarea unui plan de control statistic prin atribute cu ajutorul lui MIL-STD-105 trebuie cunoscute:
- [ ] N – volum lot, tα – cuantila timpului de funcționare, N_C – nivel de control, AQL, β – risc cumpărător (doar în varianta „trebuie cunoscute”)
- [ ] N_C – nivel de control, n – volum eșantion, AQL, β – risc cumpărător (doar în varianta „trebuie cunoscute”)
- [x] N – volum lot, AQL, N_C – nivel de control, tip sondaj, severitate control (doar în varianta „trebuie cunoscute”)
- [ ] niciunul dintre răspunsuri (doar în varianta „trebuie cunoscute”)
- [ ] volumul eșantionului, riscul cumpărătorului, nivelul de control, AQL (doar în varianta „trebuie date”)
- [ ] volumul eșantionului, nivelul de control, riscul producătorului, riscul cumpărătorului (doar în varianta „trebuie date”)
- [x] volumul lotului, nivelul de control, AQL, tipul sondajului (doar în varianta „trebuie date”)
- [ ] volumul lotului, tipul sondajului, riscul producătorului, riscul cumpărătorului (doar în varianta „trebuie date”)
> **De ce:** Intrări la MIL-STD-105E: N (volumul lotului) + nivelul de control N_C dau litera de cod; apoi AQL, tipul sondajului (simplu/dublu/multiplu) și severitatea (normal/sever/redus). Din tabel ies n, A, R, deci volumul eșantionului NU e dată de intrare; riscurile α, β nu se dau la MIL-STD-105 (apar la proiectarea clasică a planului).
> **Varianta 2:** enunțul „Pentru proiectarea unui plan de control prin atribute folosind normativul MIL-STD-105 / ISO 2859 trebuie date:” (poze examen, fără cheie) → volumul lotului, nivelul de control, AQL, tipul sondajului (singura variantă fără volumul eșantionului și fără riscuri)
> **Sursă:** mai 2021 (1×, 2/2, „trebuie cunoscute”) · poze examen („trebuie date”) · caf-copy (enunț) · **Încredere:** mare

#### P16. Într-un plan de control cu sondaj dublu, care este relația dintre numărul de acceptare (A) și numărul de respingere (R) pentru ultima etapă a planului?
- [ ] R ≥ A+1
- [ ] R = 2·A
- [x] R = A+1
- [ ] niciunul din răspunsurile enunțate
> **De ce:** La ultima etapă trebuie luată obligatoriu o decizie (acceptare sau respingere), deci nu mai rămâne zonă de indecizie: R = A + 1, ca la sondajul simplu.
> **Varianta 2:** „sondaj multiplu” în loc de „sondaj dublu” (caf-copy) → tot R = A + 1 la ultima etapă (sondajul multiplu are cel mult 7 eșantioane)
> **Sursă:** mai 2021 (1×, 2/2) · caf-copy (enunț „multiplu/dublu”) · **Încredere:** mare

#### P17. Controlul statistic de recepție al calității de tip secvențial (progresiv):
- variantele nu se văd în surse
> **De ce:** Variantele nu se văd în sursă; răspuns din curs (curs 2, slide 38–39): la controlul secvențial volumul eșantionului NU este stabilit apriori; decizia se ia după poziția punctului (n, d) față de două drepte paralele (acceptare dacă d ≤ −h₁ + s·n, respingere dacă d ≥ h₂ + s·n, între ele zonă de indecizie, se continuă extragerea). Standardul este MIL-STD-1235C (producție continuă), nu MIL-STD-105 (atribute, n fix) și nici MIL-STD-414 (măsurare).
> **Sursă:** caf-copy (doar enunțul) · **Încredere:** medie

#### P18. Pentru un televizor cu tub cinescop, implozia tubului cinescop constituie:
- [ ] un defect major pentru care AQL se alege în gama [0,1…0,4 %]
- [ ] un defect major pentru care AQL se alege în gama [1,5…4 %]
- [x] un defect critic pentru care AQL se alege în gama [0,1…0,4 %]
- [ ] un defect critic pentru care AQL se alege în gama [1,5…4 %]
> **De ce:** Implozia pune în pericol utilizatorul, deci e defect critic; defectele critice au cel mai mic AQL, 0,1 (0,01)…0,4 %. Tabel curs 2: major 0,4…1 %, minor A 1,5…4 %, minor B 4…10 %.
> **Sursă:** ian 2021 (9×, cheie Moodle ✓) · mai 2021 (2×, 2/2) · poze examen · **Încredere:** mare

#### P19. Pentru un televizor, lipsa imaginii constituie:
- [x] un defect critic pentru care AQL se alege în gama [0,1…0,4 %] (doar în varianta „… lipsa imaginii constituie:”)
- [ ] un defect major, pentru care AQL se alege în gama [0,4…1,5 %] (doar în varianta „… lipsa imaginii constituie:”)
- [ ] un defect major pentru care AQL se alege în gama [1,5…4 %] (doar în varianta „… lipsa imaginii constituie:”)
- [ ] un defect minor tip A pentru care AQL se alege în gama [1,5…4 %] (doar în varianta „… lipsa imaginii constituie:”)
- [ ] constituie un defect critic pentru care AQL se alege în gama [0,1…0,4 %] (doar în varianta „… lipsa imaginii:”)
- [x] constituie un defect major, pentru care AQL se alege în gama [0,4…1,5 %] (doar în varianta „… lipsa imaginii:”)
- [ ] constituie un defect major pentru care AQL se alege în gama [1,5…4 %] (doar în varianta „… lipsa imaginii:”)
- [ ] constituie un defect minor tip A pentru care AQL se alege în gama [1,5…4 %] (doar în varianta „… lipsa imaginii:”)
> **De ce:** Există două chei, după formulare. Dacă enunțul se termină cu „lipsa imaginii constituie:”, cheia Moodle este „critic [0,1…0,4 %]”, confirmată de 8 ori cu punctaj maxim (ian 2021 și 11 mai 2021), iar „major [0,4…1,5 %]” a primit ✗ – contraintuitiv, dar așa e cheia. Dacă enunțul este „lipsa imaginii:” și variantele încep cu „constituie …” (bancă revizuită, 27 mai 2021), „critic” bifat singur a luat 0/2, deci cheia a fost schimbată: bifează „major [0,4…1,5 %]”, cum spune cursul (defect major = reduce semnificativ utilizarea).
> **Varianta 2:** enunțul „Pentru un televizor, lipsa imaginii:” (27 mai 2021) → constituie un defect major, pentru care AQL se alege în gama [0,4…1,5 %] (critic → 0; răspuns din curs, nesigur)
> **Sursă:** ian 2021 (7×: 6 corecte cu critic ✓, 1× ✗ pe major [0,4…1,5 %]) · mai 2021 (11 mai 2×, 2/2 cu critic; 27 mai 1×, critic → 0) · **Încredere:** medie

### 4. Indicatori de fiabilitate – semnificație și clasificări

#### P20. Indicatorul de fiabilitate t₀,₂ = 2000 h are semnificația:
- [x] sistemul poate fi garantat că funcționează 2000 h cu probabilitatea de 80% (doar în variantele 2021)
- [x] niciunul dintre celelalte răspunsuri (doar în varianta apr 2026, unde lipsește „80%”)
- [ ] sistemul poate fi garantat că funcționează 2000 h cu probabilitatea de 20%
- [ ] frecvența defectărilor sistemului corespunzătoare unei durate a misiunii de 2000 h este de 0,2
- [ ] media timpului de bună funcționare a sistemului este inferioară valorii de 2000 h
- [ ] media timpului de bună funcționare a sistemului este 1000 h cu probabilitate de eroare 0,2 (doar în varianta t₀,₂ = 1000 h)
> **De ce:** t₀,₂ = cuantila de ordin 0,2: F(2000 h) = 0,2, deci R(2000 h) = 0,8 → garanție 2000 h cu probabilitatea 80%. „Frecvența defectărilor” = f(t), densitatea de probabilitate (h⁻¹), nu F(t) = probabilitatea de defectare: a primit ✗ de cel puțin 6 ori în 2021 și n-a fost niciodată în cheie; „media inferioară” e falsă (la exponențială m ≈ 8963 h). În apr 2026 „80%” a fost înlocuit cu „niciunul…”, deci acolo bifezi doar „niciunul”.
> **Varianta 2:** t₀,₂ = 1000 h (mai 2021) → sistemul poate fi garantat că funcționează 1000 h cu probabilitatea de 80% (2/2)
> **Varianta 3:** apr 2026, variante „niciunul / 20% / frecvența … 0,2 / media inferioară” → niciunul dintre celelalte răspunsuri (răspunsul corect, 80%, lipsește)
> **Sursă:** ian 2021 (16×, cheie Moodle ✓/✗) · mai 2021 (5×, 2/2) · poze examen · apr 2026 · caf-copy (enunț 1000 h) · **Încredere:** mare

#### P21. Care dintre următorii indicatori de fiabilitate are semnificația perioadei de garanție a sistemului?
- [ ] media timpului de bună funcționare
- [ ] abaterea medie pătratică a timpului de funcționare
- [x] cuantila timpului de funcționare
- [ ] frecvența defectărilor
> **De ce:** t_α = timpul până la care apar n·α defectări = perioada de garanție (curs 3).
> **Sursă:** ian 2021 (9×, cheie Moodle ✓) · mai 2021 (2×, 2/2) · **Încredere:** mare

#### P22. Indicatorul de fiabilitate care se specifică în mod obligatoriu beneficiarului la cumpărarea unui sistem electronic este:
- [ ] media timpului de bună funcționare
- [x] cuantila timpului de funcționare
- [ ] funcția de fiabilitate a sistemului
- [ ] dispersia timpului de funcționare
> **De ce:** Beneficiarului i se dă perioada de garanție, adică cuantila t_α. Media (MTBF) și funcția de fiabilitate au primit ✗ / 0 puncte – nu le bifa.
> **Sursă:** ian 2021 (7×, cheie Moodle ✓/✗) · mai 2021 (2×: cuantila 2/2, funcția de fiabilitate 0) · **Încredere:** mare

#### P23. Indicatorul de fiabilitate caracteristic componentelor electronice (dată de catalog) este:
- [ ] frecvența defectărilor
- [x] rata de defectare
- [ ] funcția de fiabilitate
- [ ] funcția de repartiție a timpului de funcționare
> **De ce:** În perioada de viață utilă z(t) = λ = constant, iar λ este dată de catalog pentru componentele electronice (curs 3). Nu confunda rata (z, λ) cu frecvența (f).
> **Sursă:** ian 2021 (9×, cheie Moodle ✓) · mai 2021 (2×: rata 1/1, F(t) → 0) · **Încredere:** mare

#### P24. O componentă de nivel de fiabilitate „grand-public” are:
- [ ] rata de defectare mai mică de 10⁻⁶ h⁻¹
- [ ] funcția de fiabilitate mai mică de 0,99
- [x] rata de defectare mai mare de 10⁻⁶ h⁻¹
- [ ] rata de defectare mai mică de 10⁻⁶ h
> **De ce:** Clase după λ: grand public > 10⁻⁶ h⁻¹; industrial 10⁻⁹…10⁻⁶; profesional 10⁻¹²…10⁻⁹; spațial < 10⁻¹² h⁻¹. Capcană de unitate: „10⁻⁶ h” (nu h⁻¹) e greșit oricum; R(t) depinde de t, deci nu definește clasa.
> **Sursă:** ian 2021 (16×, cheie Moodle ✓) · mai 2021 (4×, 2/2) · poze examen · **Încredere:** mare

### 5. Calcule din R(t) / f(t) (m, D, σ, R, F, z, t_α)

#### P25. Pentru o componentă electronică se cunoaște: R(t) = 3·exp(−λt) − 3·exp(−2λt) + exp(−3λt). Pe această bază se poate calcula:
- [ ] media timpului de bună funcționare: m = 9/(6λ)
- [ ] dispersia timpului de bună funcționare: D = 16/(6λ)
- [x] media timpului de bună funcționare: m = 11/(6λ)
- [ ] media timpului de bună funcționare: m = 15/(6λ)
- [ ] media timpului de bună funcționare: m = 5/(6λ) (doar în poze; poate fi 9/(6λ) citit greșit)
- [ ] media timpului de bună funcționare: m = 5/(3λ) (doar în varianta cu − 2·exp(−2λt) + 2·exp(−3λt))
- [x] media timpului de bună funcționare: m = 8/(3λ) (doar în varianta cu − 2·exp(−2λt) + 2·exp(−3λt))
- [ ] media timpului de bună funcționare: m = 11/(3λ) (doar în varianta cu − 2·exp(−2λt) + 2·exp(−3λt))
> **De ce:** m = ∫₀^∞ R(t) dt, iar ∫₀^∞ exp(−kλt) dt = 1/(kλ): m = 3/λ − 3/(2λ) + 1/(3λ) = (18 − 9 + 2)/(6λ) = 11/(6λ). D = 16/(6λ) e greșită și ca unitate (D se măsoară în h², ~1/λ²; valoarea reală e 49/(36λ²)). Atenție: 11/(6λ) ≠ 11/(3λ).
> **Varianta 2:** R(t) = 3·exp(−λt) − 2·exp(−2λt) + 2·exp(−3λt) (mai 2021) → m = 8/(3λ) (3/λ − 2/(2λ) + 2/(3λ) = 2/λ + 2/(3λ) = 8/(3λ); 3/3)
> **Sursă:** ian 2021 (16×, cheie Moodle ✓) · mai 2021 (5×, 3/3) · poze examen · **Încredere:** mare

#### P26. Pentru o componentă electronică se cunoaște: f(t) = c₁·λ₁·exp(−λ₁t) + c₂·λ₂·exp(−λ₂t). Pe această bază se poate calcula:
- [x] funcția de fiabilitate: R(t) = c₁·exp(−λ₁t) + c₂·exp(−λ₂t) (doar în varianta R/F)
- [ ] funcția de fiabilitate: R(t) = (c₁ + c₂)·exp(−λ₁t) + (c₁ + c₂)·exp(−λ₂t) (doar în varianta R/F)
- [ ] funcția de fiabilitate: R(t) = (c₂ − c₁)·exp(−λ₁t) + (c₁ − c₂)·exp(−λ₂t) (doar în varianta R/F din 27 mai 2021)
- [ ] funcția de repartiție a timpului de funcționare: F(t) = c₁·exp(−λ₁t) + c₂·exp(−λ₂t) (doar în varianta R/F)
- [ ] funcția de repartiție a timpului de funcționare: F(t) = c₁·exp(−λ₁t) − c₂·exp(−λ₂t) (doar în varianta R/F)
- [x] media timpului de bună funcționare: m = c₁/λ₁ + c₂/λ₂ (doar în varianta m/D)
- [ ] media timpului de bună funcționare: m = λ₁/c₁ + λ₂/c₂ (doar în varianta m/D)
- [ ] media timpului de bună funcționare: m = λ₁/(2c₁) + λ₂/(2c₂) (doar în varianta m/D)
- [ ] dispersia timpului de bună funcționare: D = c₁/λ₁ + c₂/λ₂ (doar în varianta m/D)
> **De ce:** R(t) = ∫ₜ^∞ f(u) du = c₁·exp(−λ₁t) + c₂·exp(−λ₂t) (cu c₁ + c₂ = 1, deci R(0) = 1); F = 1 − R, deci variantele cu F sunt false. m = ∫₀^∞ R dt = c₁/λ₁ + c₂/λ₂ (în h); variantele λ/c au unitatea h⁻¹, iar D real = 2(c₁/λ₁² + c₂/λ₂²) − m² (în h²). În fiecare variantă e corectă o singură opțiune.
> **Sursă:** ian 2021 (16×, cheie Moodle ✓) · mai 2021 (5×, 3/3) · poze examen · **Încredere:** mare

#### P27. Dacă pentru o componentă – având legea uzuală de distribuție pentru componente electronice – media timpului de bună funcționare este de 10³ ore, abaterea medie pătratică a timpului de funcționare este:
- [ ] 10⁶ ore
- [ ] 10 ore
- [x] 10³ ore
- [ ] 10⁻⁶ ore
- [ ] niciun răspuns corect (doar în varianta 27 mai 2021)
> **De ce:** Legea uzuală = exponențială, la care m = σ = 1/λ, deci σ = 10³ ore. Capcană: 10⁶ = D = σ² (în h², nu e abaterea).
> **Varianta 2:** enunț invers – abaterea medie pătratică este 10³ ore, atunci media timpului de bună funcționare este? (poze, variante nevăzute) → 10³ ore (m = σ la exponențială)
> **Sursă:** ian 2021 (7×, cheie Moodle ✓) · mai 2021 (3×, 2/2) · poze examen · **Încredere:** mare

#### P28. Dacă pentru o componentă – având legea uzuală de distribuție pentru componente electronice – rata defectărilor este de 10⁻² ore⁻¹, cuantila de ordinul 0,2 a timpului de funcționare este:
- [ ] 10⁻²·ln(1/0,2) ore
- [x] 10²·ln(1/0,8) ore
- [ ] 10⁻²·ln(1/0,8) ore
- [ ] 10²·ln(1/0,2) ore
> **De ce:** F(t_α) = 1 − exp(−λ·t_α) = α ⇒ t_α = (1/λ)·ln(1/(1 − α)) = 10²·ln(1/0,8) ≈ 22,3 h. Capcane: 10⁻² (ai înmulțit cu λ în loc să împarți) și ln(1/0,2) (ai pus α în loc de 1 − α).
> **Sursă:** ian 2021 (9×, cheie Moodle ✓) · mai 2021 (2×, 3/3) · poze examen · **Încredere:** mare

### 6. Estimare neparametrică și parametrică (tabele cu r_cum, încercări trunchiate, Kolmogorov–Smirnov)

#### P29. Comparând metodele neparametrice, respectiv parametrice de estimare a indicatorilor de fiabilitate, care dintre următoarele aserțiuni sunt valabile?
- [ ] metodele neparametrice permit extrapolarea indicatorilor de fiabilitate pentru durate de timp diferite de durata încercării
- [x] metodele parametrice permit extrapolarea indicatorilor de fiabilitate pentru durate de timp diferite de durata încercării
- [ ] metodele neparametrice permit o mai bună valorificare a rezultatelor încercării
- [x] metodele parametrice permit o mai bună valorificare a rezultatelor încercării
> **De ce:** Curs 3–4: estimarea neparametrică e mai simplă, dar „nu este posibilă extrapolarea indicatorilor pentru durate de timp diferite de durata încercării”. Parametrica (întâi legea de distribuție, apoi parametrii) dă indicatorii pentru orice t și valorifică mai bine datele. Bifează ambele „parametrice” – cine a bifat doar una a luat 0.
> **Sursă:** ian 2021 (16×, cheie Moodle ✓) · mai 2021 (5×, 2× 2/2) · poze examen · **Încredere:** mare

#### P30. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 100 de componente electronice se obțin datele de fiabilitate (r_cum este numărul cumulat de defectări): t(h) = 100, 200, 300, 400, 500; r_cum = 10, 15, 20, 24, 29. Cu aceste date:
- [x] nu se poate face o estimare parametrică a indicatorilor de fiabilitate F(t), R(t)
- [ ] se poate face o estimare parametrică a indicatorilor de fiabilitate F(t), R(t)
- [ ] se poate face o estimare neparametrică a indicatorilor de fiabilitate m, D
- [x] se poate face o estimare neparametrică a indicatorilor de fiabilitate F(t), R(t)
> **De ce:** Neparametric se pot da F̂(t) = r/n și R̂(t) = (n − r)/n la momentele din tabel (ex. F̂(500) = 0,29). m și D cer momentele de defectare ale tuturor celor n componente, dar s-au defectat doar 29 din 100 (încercare trunchiată); feedback-ul profesorului: „Pentru F(t) și R(t) se poate face o estimare neparametrică, iar pentru m și D nu se poate face o astfel de estimare.” Cheia consideră că nici estimarea parametrică nu se poate face cu aceste date.
> **Sursă:** mai 2021 (1×, 2/2, cu feedback de la profesor) · **Încredere:** mare

#### P31. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 1000 de componente electronice (r_cum este numărul cumulat de defectări): t(h) = 100, 200, 300, 400, 500, 600; r_cum = 10, 15, 20, 24, 29, 30. Care dintre valorile estimate sunt corecte?
- [x] F(300) = 0,02
- [ ] R(400) = 0,024
- [ ] t₀,₀₁₅ > 600 h
- [x] t₀,₀₁ = 100 h
> **De ce:** F̂(300) = 20/1000 = 0,02; R̂(400) = (1000 − 24)/1000 = 0,976 (0,024 e F̂(400)). t_α = momentul la care se ating n·α defectări: t₀,₀₁ → 10 defectări → 100 h; t₀,₀₁₅ → 15 defectări → 200 h, nu > 600 h. Atenție: aici n = 1000, nu 100.
> **Sursă:** mai 2021 (1×, 2/2) · **Încredere:** mare

#### P32. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 100 de componente electronice (r_cum este numărul cumulat de defectări): t(h) = 100, 200, 300, 400; r_cum = 5, 10, 15, 25. Rezultă:
- [x] f(100,200) = 5·10⁻⁴ h⁻¹
- [ ] f(200,400) = 15·10⁻⁴ h⁻¹
- [ ] z(100,200) = 5·10⁻⁴ h⁻¹ (în varianta ian 2021 scris cu unitatea „h”)
- [ ] z(200,400) = 15·10⁻⁴ h⁻¹ (în varianta ian 2021 scris cu unitatea „h”)
> **De ce:** f̂ = Δr/(n·Δt); ẑ = Δr/(n(t)·Δt), cu n(t) = componentele în funcțiune la începutul intervalului. f̂(100,200) = 5/(100·100) = 5·10⁻⁴ h⁻¹; f̂(200,400) = 15/(100·200) = 7,5·10⁻⁴ h⁻¹ (nu 15·10⁻⁴); ẑ(100,200) = 5/(95·100) = 5,26·10⁻⁴ h⁻¹; ẑ(200,400) = 15/(90·200) = 8,33·10⁻⁴ h⁻¹. Cheia s-a schimbat: în ian 2021 Moodle a acceptat f(100,200) + f(200,400) (3× 3/3 cu ✓ pe ambele), dar în mai 2021 exact această pereche a luat 0/3, iar doar f(100,200) a luat 3/3 – deci bifează doar f(100,200), cum dă și formula.
> **Varianta 2:** dacă variantele cu z apar cu unitatea „h” (nu h⁻¹), e versiunea veche din ian 2021 → cheia de atunci: f(100,200) = 5·10⁻⁴ h⁻¹ + f(200,400) = 15·10⁻⁴ h⁻¹ (al doilea e greșit la calcul, dar a fost acceptat de Moodle)
> **Sursă:** ian 2021 (9×, cheie Moodle ✓) · mai 2021 (2×: doar f(100,200) 3/3; f(100,200) + f(200,400) 0/3) · **Încredere:** medie

#### P33. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 100 de componente electronice (r_cum este numărul cumulat de defectări): t(h) = 100, 200, 300, 400; r_cum = 5, 10, 15, 25. Se pot calcula:
- [x] f(200,300) = 5·10⁻⁴ h⁻¹ (doar în varianta mai 2021)
- [ ] z(100,400) = 10⁻³ h⁻¹ (în varianta ian 2021 scris cu unitatea „h”)
- [ ] f(0,200) = 15·10⁻⁴ h⁻¹ (doar în varianta mai 2021)
- [ ] z(200,300) = 5·10⁻⁴ h⁻¹ (doar în varianta mai 2021)
- [ ] f(0,100) = 15·10⁻⁴ h (doar în varianta ian 2021)
- [ ] z(0,100) = 5·10⁻⁴ h (doar în varianta ian 2021)
- [x] f(100,400) = 15·10⁻⁴ h⁻¹ (doar în varianta ian 2021; ghicit)
> **De ce:** Calcul: f̂(200,300) = 5/(100·100) = 5·10⁻⁴ h⁻¹ (corect); f̂(0,200) = 10/(100·200) = 5·10⁻⁴, nu 15·10⁻⁴; ẑ(200,300) = 5/(90·100) = 5,56·10⁻⁴, nu 5·10⁻⁴; ẑ(100,400) = 20/(95·300) = 7,02·10⁻⁴, nu 10⁻³. În mai 2021 {f(200,300), f(0,200)} → 0 și {z(100,400)} → 0, coerent cu calculul, deci bifează doar f(200,300). Varianta veche (ian 2021, z cu unitatea „h”) n-a luat-o nimeni: ✗ pe z(0,100) (valoare bună, unitate greșită) și pe f(0,100); nicio opțiune nu iese la calcul (f̂(100,400) = 6,67·10⁻⁴), iar singura scrisă în h⁻¹ e f(100,400) = 15·10⁻⁴ h⁻¹ – ghicitoare.
> **Sursă:** ian 2021 (7×, 0 corecte, ✗ Moodle) · mai 2021 (2×, 0 puncte) · **Încredere:** medie

#### P34. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 100 de componente electronice (r_cum este numărul cumulat de defectări): t(h) = 100, 200, 300, 400; r_cum = 10, 15, 20, 25. Se pot calcula:
- [ ] F(300) = 0,8 (doar în setul cu t₀,₁)
- [x] t₀,₁ = 100 h (doar în setul cu t₀,₁)
- [ ] t₀,₁ = 10 (doar în setul cu t₀,₁)
- [ ] R(400) = 0,25 (doar în setul cu t₀,₁)
- [ ] t₀,₂ = 20 (doar în setul cu t₀,₂)
- [x] t₀,₂ = 300 h (doar în setul cu t₀,₂)
- [ ] R(200) = 0,15 (doar în setul cu t₀,₂)
- [x] F(400) = 0,25 (doar în setul cu t₀,₂)
> **De ce:** F̂ = r/n, R̂ = 1 − F̂, iar t_α = momentul la care r_cum atinge n·α. Setul cu t₀,₁: F̂(300) = 0,20 (nu 0,8), R̂(400) = 0,75 (nu 0,25), t₀,₁ → 10 defectări la 100 h → 100 h („= 10” e număr de defectări, fără unitate). Setul cu t₀,₂: t₀,₂ → 20 defectări la 300 h → 300 h; F̂(400) = 25/100 = 0,25; R̂(200) = 0,85 (0,15 e F̂).
> **Varianta 2:** opțiunile t₀,₂ = 20 / t₀,₂ = 300 h / R(200) = 0,15 / F(400) = 0,25 → t₀,₂ = 300 h + F(400) = 0,25 (calcul; R(200) bifat singur → 0 de 2 ori)
> **Sursă:** mai 2021 (4×: setul cu t₀,₁ – t₀,₁ = 100 h 2/2; setul cu t₀,₂ – fără punctaj maxim) · **Încredere:** mare

#### P35. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 100 de componente electronice rezultă următoarele defectări (r_cum este numărul cumulat de defectări): t(h) = 100, 200, 300, 400; r_cum = 5, 10, 15, 20. Se pot calcula următorii indicatori de fiabilitate:
- [x] ẑ(200,400) = 5,5·10⁻⁴ h⁻¹ (doar în varianta (200,400); în poză „5,5”, probabil 5,56)
- [x] f̂(200,400) = 5·10⁻⁴ h⁻¹ (doar în varianta (200,400))
- [ ] f̂(200,400) = 5·10⁻⁴ h (doar în varianta (200,400))
- [ ] ẑ(200,400) = 5·10⁻⁴ h⁻¹ (doar în varianta (200,400))
- [ ] f̂(300,400) = 15·10⁻⁴ h (doar în varianta (300,400))
- [x] ẑ(300,400) = 5,88·10⁻⁴ h⁻¹ (doar în varianta (300,400))
- [ ] ẑ(300,400) = 15·10⁻⁴ h⁻¹ (doar în varianta (300,400))
- [x] f̂(300,400) = 5·10⁻⁴ h⁻¹ (doar în varianta (300,400))
> **De ce:** (200,400): Δr = 20 − 10 = 10, Δt = 200 h → f̂ = 10/(100·200) = 5·10⁻⁴ h⁻¹, ẑ = 10/(90·200) = 5,56·10⁻⁴ h⁻¹ (90 în funcțiune la 200 h). (300,400): Δr = 5, Δt = 100 h → f̂ = 5/(100·100) = 5·10⁻⁴ h⁻¹, ẑ = 5/(85·100) = 5,88·10⁻⁴ h⁻¹. Capcane: unitatea „h” la f̂ (corect h⁻¹) și 15·10⁻⁴ (r_cum = 15 folosit în loc de Δr).
> **Sursă:** poze examen (fără cheie) · **Încredere:** medie

#### P36. Testul Kolmogorov-Smirnov se folosește pentru:
- [x] testarea legii de distribuție a momentelor de defectare, estimată pe baza datelor experimentale
- [ ] proiectarea unui plan de control statistic la recepție prin atribute
- [ ] calculul indicatorilor de fiabilitate în etapa de proiectare
- [ ] calculul estimatelor punctuale ale indicatorilor de fiabilitate pe baza datelor experimentale
> **De ce:** K-S este un test de concordanță: compară funcția de repartiție teoretică F(t) cu cea estimată F̂(t) (ecartul maxim D = sup|F − F̂|) și acceptă sau respinge legea de distribuție (curs 4). Cere momentele de defectare ale tuturor produselor (încercare exhaustivă).
> **Sursă:** mai 2021 (1×, 2/2) · caf-copy (enunț) · **Încredere:** mare

### 7. Modele structurale și diagrame de fiabilitate (serie, paralel, punte, Bayes, triunghi–stea, legături/tăieturi minimale)

#### P37. Se consideră diagrama de fiabilitate de mai jos, unde R_A = … = R_E = 0,8. Pentru sistemul considerat rezultă funcția de fiabilitate:
- [ ] R_S = 0,394
- [ ] R_S = 0,494
- [x] R_S = 0,594
- [ ] R_S = 0,694
> **Diagrama:** IN – A – [B ∥ (C – D)] – E – OUT: A și E în serie la capete; între ele, ramura de sus B și ramura de jos C – D în serie, cele două ramuri în paralel.
> **De ce:** R_CD = 0,8·0,8 = 0,64; R(B ∥ CD) = 1 − (1 − 0,8)(1 − 0,64) = 1 − 0,2·0,36 = 0,928; R_S = R_A·0,928·R_E = 0,64·0,928 = 0,59392 ≈ 0,594.
> **Sursă:** ian 2021 (9×, cheie Moodle ✓) · mai 2021 (2×, 3/3) · poze examen · **Încredere:** mare

#### P38. Se consideră diagrama de fiabilitate de mai jos, unde R_A = … = R_E = 0,8. Pentru sistemul considerat rezultă funcția de nonfiabilitate:
- [ ] F_S = 0,306
- [x] F_S = 0,406
- [ ] F_S = 0,506
- [ ] F_S = 0,606
- [ ] F_S = 0,3566 (doar în varianta 27 mai 2021)
- [x] F_S = 0,2576 (doar în varianta 27 mai 2021; ghicit)
- [ ] F_S = 0,4566 (doar în varianta 27 mai 2021)
- [ ] F_S = 0,5166 (doar în varianta 27 mai 2021)
> **Diagrama:** aceeași ca la întrebarea P37: IN – A – [B ∥ (C – D)] – E – OUT.
> **De ce:** F_S = 1 − R_S = 1 − 0,59392 = 0,40608 ≈ 0,406 (calculul de la întrebarea P37). Nonfiabilitate = F, nu R.
> **Varianta 2:** variantele 0,3566 / 0,2576 / 0,4566 / 0,5166 (27 mai 2021, nerăspunsă) → valoarea corectă 0,406 lipsește; singura cu derivare coerentă e 0,2576 = 1 − 0,8·0,928 (structura fără E) → bifeaz-o ca ghicitoare (un răspuns greșit dă 0, ca unul nebifat)
> **Sursă:** ian 2021 (7×, cheie Moodle ✓) · mai 2021 (3×: 0,406 3/3; 0,506 → 0; varianta 0,3566… nerăspunsă) · poze examen · **Încredere:** mare

#### P39. Modelul structural de fiabilitate alăturat reprezintă:
- [x] diagrama de fiabilitate a unui subsistem nedecompozabil – poate fi soluționată utilizând teorema probabilității totale (Bayes)
- [ ] schema unui circuit electric (Rᵢ = rezistențe) – poate fi soluționată pe baza legii lui Ohm
- [x] diagrama de fiabilitate a unui subsistem nedecompozabil – poate fi soluționată utilizând transfigurările triunghi – stea
- [ ] diagrama de fiabilitate a unui subsistem nedecompozabil – poate fi soluționată utilizând teorema Kolmogorov-Smirnov
> **Diagrama:** punte: de la In, sus R_A apoi R_B, jos R_C apoi R_D, până la nodul de ieșire Out; R_E vertical, între nodul dintre R_A–R_B și nodul dintre R_C–R_D.
> **De ce:** Puntea nu se descompune în serie–paralel. Exact: probabilitatea totală (Bayes) cu E element-cheie, R = R_E·(1 − F_A·F_C)(1 − F_B·F_D) + (1 − R_E)·[1 − (1 − R_A·R_B)(1 − R_C·R_D)]; aproximativ (elemente foarte fiabile): transfigurarea triunghi–stea (curs 5). Kolmogorov-Smirnov e test de concordanță; cine a bifat doar Bayes a luat 0 (de peste 10 ori) – bifează ambele.
> **Sursă:** ian 2021 (16×, cheie Moodle ✓) · mai 2021 (5×, 3× 1/1 cu ambele) · **Încredere:** mare

#### P40. Pentru diagrama de fiabilitate de mai jos: Sunt legături minimale următoarele combinații:
- [ ] ACFGM (doar în varianta 2021)
- [x] ABGO (doar în varianta 2021)
- [x] ADEJKL (doar în varianta 2021)
- [ ] ABGFHIL (doar în varianta 2021)
- [ ] ACFHIO (doar în varianta apr 2026)
- [ ] BGL (doar în varianta apr 2026)
- [x] ACJKPQ (doar în varianta apr 2026)
- [x] ADEFGL (doar în varianta apr 2026)
> **Diagrama:** IN – A – nodul N1. Din N1: sus B până la N2; jos C ∥ (D – E) până la N3. F vertical între N2 și N3. Din N2: G până la N4. Din N3: (H – I) ∥ (J – K) până la N4. Din N4, blocul final spre OUT: L ∥ (M – N) ∥ O ∥ (P – Q).
> **De ce:** Legătură minimală = drum IN → OUT din care nu poți scoate niciun element. ABGO, ADEJKL, ACJKPQ și ADEFGL (A–D–E, apoi F în sus, G, L) sunt drumuri minimale. ACFGM nu e drum (M e în serie cu N); ABGFHIL conține deja ABGL, iar ACFHIO conține ACHIO (F e în plus), deci nu sunt minimale; BGL nu are A, care e în serie cu tot.
> **Sursă:** ian 2021 (7×, cheie Moodle ✓) · mai 2021 (2×, 2/2) · apr 2026 · **Încredere:** mare

#### P41. Pentru diagrama de fiabilitate de mai jos: Sunt tăieturi minimale următoarele combinații:
- [x] L̄N̄ŌP̄ (doar în varianta 2021)
- [x] B̄C̄D̄ (doar în varianta 2021)
- [ ] ĀB̄C̄Ē (doar în varianta 2021)
- [ ] ĀL̄M̄ŌQ̄ (doar în varianta 2021)
- [x] L̄N̄ŌQ̄ (doar în varianta apr 2026)
- [ ] ĀḠH̄ĪK̄ (doar în varianta apr 2026)
- [x] B̄C̄Ē (doar în varianta apr 2026)
- [ ] B̄F̄ḠJ̄K̄L̄ (doar în varianta apr 2026)
> **Diagrama:** aceeași rețea A…Q ca la întrebarea P40 (bara deasupra = element defect).
> **De ce:** Tăietură minimală = elemente a căror defectare oprește sistemul și din care nu poți scoate niciunul. LNOP / LNOQ taie cele 4 ramuri ale blocului final (L, M–N prin N, O, P–Q prin P sau Q); BCD / BCE taie toate drumurile de după A (B sus; C și D–E jos). Variantele care conțin A nu sunt minimale, pentru că A singur e deja tăietură; BFGJKL nu e tăietură, rămâne drumul A–C–H–I–M–N.
> **Sursă:** ian 2021 (9×, câte 2 ✓ în încercări corecte, textul variantelor ilizibil) · mai 2021 (2×, 2/2) · apr 2026 · **Încredere:** mare

#### P42. Cu referire la diagrama de fiabilitate din figura de mai jos, reprezintă legături minimale următoarele combinații:
- [x] ABCIN, AEFLMOP
- [ ] ADJKOQ, AEFHOP
- [x] ABCGHJKQ, ADHJKRS
- [ ] ADLMRS, ABCGHJKN
> **Diagrama:** figura lipsește (rețea A…S, întrebare de 4 puncte); reconstruită din pozițiile etichetelor: IN – A, apoi trei ramuri: sus B – C, mijloc D, jos E – F; G vertical între nodul de după C și cel de după D; a doua treaptă: sus I, mijloc H – J – K, jos L – M; la ieșire N ∥ (O – P) ∥ Q ∥ (R – S) spre OUT. O variantă e corectă doar dacă AMBELE combinații din ea sunt drumuri IN → OUT fără elemente în plus – verifică pe figura reală.
> **De ce:** Pe structura reconstruită, ABCIN, AEFLMOP, ABCGHJKQ și ADHJKRS sunt drumuri minimale. ADJKOQ nu e drum (O fără P nu ajunge la OUT, iar O și Q sunt pe ramuri diferite); AEFHOP nu are legătură jos → mijloc; ADLMRS nu are legătură D → L. Dacă în figura reală H e vertical, e corectă doar prima variantă.
> **Sursă:** poze examen (fără cheie) · **Încredere:** mică

#### P43. Cu referire la diagrama de fiabilitate din figura de mai jos, reprezintă tăieturi minimale următoarele combinații:
- [x] A, NOQS
- [x] BDF, IJM
- [ ] ABEF, IJ?RS (o literă ilizibilă în poză, poate IJKRS)
- [ ] ?M, NOPQRS (începutul ilizibil în poză)
> **Diagrama:** aceeași rețea A…S ca la întrebarea P42 (reconstruită). O tăietură e minimală dacă taie toate drumurile și nu conține o tăietură mai mică.
> **De ce:** {A} e în serie cu tot → tăietură minimală; {N, O, Q, S} taie cele 4 ramuri de la ieșire; {B, D, F} taie cele 3 ramuri de după A; {I, J, M} taie cele 3 ramuri ale treptei a doua. ABEF îl conține pe A, iar NOPQRS conține NOQS, deci nu sunt minimale – aceste excluderi nu depind de forma exactă a figurii.
> **Sursă:** poze examen (fără cheie) · **Încredere:** medie

### 8. Fiabilitate previzională, solicitări, Arrhenius, MIL-HDBK-217, circuite

#### P44. Calculul previzional de fiabilitate implică:
- [ ] analiza modurilor și mecanismelor de defectare ale unui sistem
- [ ] controlul indicatorilor de fiabilitate pe fluxul fabricației unui sistem
- [ ] determinarea indicatorilor de fiabilitate prin metode parametrice și neparametrice
- [x] determinarea indicatorilor de fiabilitate pornind de la modelele funcțional și de fiabilitate ale sistemului
> **De ce:** Fiabilitatea previzională se determină încă din faza de proiectare: sistem → model funcțional → model de fiabilitate → evaluare cu date de fiabilitate (λ din cataloage, normative ca MIL-HDBK-217) (curs 3 și 5). Metodele parametrice/neparametrice prelucrează date din încercări (fiabilitate experimentală): bifate împreună cu varianta corectă au dat 0. Analiza modurilor de defectare înseamnă AMDEC/FMEA.
> **Sursă:** mai 2021 (1×, {parametrice + modele} → 0) · caf-copy (enunț) · **Încredere:** medie

#### P45. Modelarea variației ratei defectărilor în funcție de solicitări este realizată utilizând:
- [ ] legea binomială
- [x] legea lui Arrhenius
- [ ] legea lui Kolmogorov – Smirnov
- [ ] legea lineară
> **De ce:** Dependența lui λ de solicitări, mai ales de temperatură, se modelează cu legea Arrhenius, λ ∝ exp(−Ea/(k·T)); pe ea se bazează factorii de temperatură π_T din MIL-HDBK-217. Binomiala ține de controlul prin sondaj, iar K-S e un test de concordanță.
> **Sursă:** poze examen · caf-copy (enunț) · **Încredere:** medie

#### P46. Modelarea fiabilității componentelor și sistemelor poate fi realizată utilizând una sau ambele legi statistice menționate mai jos:
- [x] legea log-normală; legea Weibull
- [ ] legea binomială; legea hipergeometrică
- [ ] legea liniară; legea binomială
- [x] legea exponențială; legea normală
> **De ce:** Legile timpului de funcționare din curs (tabelul 9.2) sunt normală, log-normală, exponențială și Weibull (cada de baie: β < 1 infantile, β = 1 exponențială, β > 1 uzură). Binomiala și hipergeometrica sunt legi discrete pentru numărul de defecte din eșantion (control statistic), iar „legea liniară” nu e lege statistică.
> **Varianta 2:** enunțul din caf-copy „Modelarea fiabilității componentelor poate fi realizată utilizând una sau ambele legi statistice menționate mai jos:” (fără „și sistemelor”) → același răspuns
> **Sursă:** poze examen · caf-copy (enunț) · **Încredere:** medie

#### P47. Se dă circuitul cu componente cu ratele de defectare constante cu timpul:
- [x] modelul de fiabilitate este de tip serie, rata defectărilor este suma ratelor de defectare ale elementelor componente
- [ ] modelul de fiabilitate este de tip mixt, rata defectărilor este media armonică a ratelor de defectare ale elementelor componente
- [ ] modelul de fiabilitate este de tip serie, rata defectărilor este produsul ratelor de defectare ale elementelor componente
- [ ] modelul de fiabilitate este de tip mixt, rata defectărilor este suma ratelor de defectare ale elementelor componente
> **Diagrama:** etaj amplificator cu un tranzistor bipolar în conexiune emitor comun: condensator de cuplaj la intrare, divizor de bază din 2 rezistoare, rezistor de colector, condensator de cuplaj la ieșire, rezistor de emitor cu condensator de decuplare în paralel (1 tranzistor, 4 rezistoare, 3 condensatoare).
> **De ce:** Defectarea oricărei componente (întrerupere sau scurtcircuit) scoate etajul din funcțiune, deci modelul de fiabilitate e serie, chiar dacă electric unele piese sunt în paralel (R_E ∥ C_E). Serie cu λ constante: R_S = Π exp(−λᵢt) = exp(−(Σλᵢ)·t) ⇒ λ_S = Σλᵢ; varianta cu „produsul” a luat 0.
> **Sursă:** mai 2021 (1×, „serie + produs” → 0) · **Încredere:** medie

### 9. Modele bazate pe succes / insucces, AMDEC/FMEA, arbori de defectare, diagrama cauză–efect

#### P48. Sunt modele de fiabilitate bazate pe succes (bună funcționare):
- [ ] FMECA
- [x] diagramele de fiabilitate
- [x] grafurile de fiabilitate
- [ ] diagramele cauză-efect
> **De ce:** Curs 4–5: bazate pe succes = diagrame de fiabilitate, grafuri de fiabilitate, modele Markov, rețele Petri, arbori de evenimente; bazate pe insucces = AMDEC/FMEA–FMECA, arbori de defectare, diagrame cauză-efect.
> **Sursă:** ian 2021 (9×, cheie Moodle ✓) · mai 2021 (2×, 2/2) · **Încredere:** mare

#### P49. Sunt modele de fiabilitate bazate pe insucces (defectare):
- [x] arborii de defectare
- [x] AMDEC / FMEA
- [ ] arborii de evenimente
- [ ] rețelele Petri
- [ ] modelele structurale de fiabilitate (doar în varianta 27 mai 2021)
> **De ce:** Insucces = AMDEC/FMEA–FMECA, arbori de defectare, diagrame cauză-efect. Capcană: arborii de EVENIMENTE și rețelele Petri sunt modele bazate pe succes (✗ în cheie); cine a bifat doar una dintre cele două variante corecte a luat 0.
> **Sursă:** ian 2021 (7×, cheie Moodle ✓/✗) · mai 2021 (3×, 2× 1/1) · poze examen · **Încredere:** mare

#### P50. O diagramă cauză-efect este o combinație între:
- [ ] arborii de defectare și grafurile de fiabilitate
- [x] arborii de evenimente și arborii de defectare
- [ ] arborii de evenimente și rețelele Petri
- [ ] arborii de defectare și diagramele de fiabilitate
> **De ce:** Curs 4, slide 50: diagrama cauză-efect = „combinație între arborii de evenimente și arborii de defectare” (partea „cauză” = arbore de defectare, partea „efect” = arbore de evenimente/decizie). În poze varianta apare inversată, „arborii de defectare și arborii de evenimente” – e aceeași.
> **Sursă:** ian 2021 (9×, cheie Moodle ✓) · mai 2021 (2×, 1/1) · poze examen · caf-copy (enunț) · **Încredere:** mare

#### P51. Cu arborele de defectare se poate face:
- [ ] o evaluare calitativă a procesului de diagnoză pentru sistemul considerat
- [x] o evaluare cantitativă a probabilității de apariție a unui eveniment critic
- [x] o evaluare a cauzelor apariției unui eveniment critic din sistemul analizat
- [ ] o modelare a funcției de fiabilitate a sistemului analizat
> **De ce:** Curs 6: arborele de defectare leagă evenimentul critic de evenimentele (defectările) primare, adică de cauze, și se face „evaluarea calitativă și cantitativă” a lui (cantitativ: P(ȘI) = P₁·P₂, P(SAU) = P₁ + P₂ − P₁·P₂ → probabilitatea evenimentului critic). „Cauzele” bifat singur a dat 0, deci cheia mai are cel puțin o variantă; cea mai probabilă e evaluarea cantitativă.
> **Sursă:** mai 2021 (1×, doar „cauze” → 0) · **Încredere:** mică

#### P52. În cazul metodei arborilor de defectare, un eveniment defectare care este de așteptat în mod uzual să apară este simbolizat prin:
- [ ] un cerc
- [x] un pentagon
- [ ] un romb
- [ ] o elipsă
> **De ce:** Tabelul simbolurilor (curs 4, slide 47; curs 6): pentagon („casă”, House event) = eveniment care este de așteptat în mod normal să apară. Cerc = defectare primară (de bază); romb = eveniment nedezvoltat; elipsă = eveniment condițional; dreptunghi = eveniment intermediar/de ieșire; triunghi = transfer; hexagon = poartă de inhibare.
> **Sursă:** apr 2026 · **Încredere:** mare

### Capcane

- Totul-sau-nimic: bifează toate variantele din cheie și nimic în plus (atribute = doar decizia binară; caracteristica operativă = acceptare + mai abruptă; punte = Bayes + triunghi–stea; metode = ambele „parametrice”).
- Unități: f și z în h⁻¹; m, σ, t_α în h; D în h²; F și R fără unitate. O variantă cu unitatea greșită („10⁻⁶ h”, „f̂ = … h”) e greșită chiar dacă cifra e bună.
- „Frecvența defectărilor” = f(t), densitatea, nu F(t); la t₀,₂ nu e niciodată corectă.
- t₀,₂ = 2000 h înseamnă R(2000 h) = 0,8 (garanție cu 80%, nu 20%); dacă „80%” lipsește, bifează „niciunul”.
- t_α = (1/λ)·ln(1/(1 − α)): 10², nu 10⁻²; ln(1/0,8), nu ln(1/0,2).
- La legea exponențială σ = m = 1/λ; 10⁶ este D, nu σ.
- f̂ împarte la n (volumul inițial), ẑ la n(t) = cele în funcțiune la începutul intervalului; folosește Δr, nu r_cum, și Δt = lungimea intervalului.
- Estimarea neparametrică nu extrapolează și nu dă m, D dintr-o încercare trunchiată.
- Variante cu R și F inversate: R(400) = 0,024 sau R(200) = 0,15 sunt de fapt valori ale lui F.
- Cuantila (nu media) = perioada de garanție și indicatorul obligatoriu la cumpărare; rata de defectare = dată de catalog; grand public = λ > 10⁻⁶ h⁻¹.
- Arbori de evenimente = succes; arbori de defectare = insucces; cauză-efect = arbori de evenimente + arbori de defectare.
- ISO 9000 și 27000 = vocabular; ISO 9001 și 27001 = certificare; ISO nu certifică produse; SA 8000 = responsabilitate socială (ISO 26000 e doar ghid).
- Legături/tăieturi minimale: o combinație care îl conține pe A (element serie) alături de alte elemente nu e tăietură minimală; o legătură cu un element în plus (F la ACFHIO) nu e minimală.
- Nonfiabilitate = F = 1 − R (0,406), fiabilitate = R (0,594) – citește cuvântul din enunț.
- Lipsa imaginii depinde de formulare („constituie:” → critic; „lipsa imaginii:” → major [0,4…1,5 %]); implozia cinescopului e mereu critic [0,1…0,4 %].

### Nesigure

- P2 (ISO 9000) – medie: dedus prin eliminare, nicio încercare corectă; băncile vechi spuneau „niciunul”, care în mai 2021 a luat 0.
- P6 (seria ISO 27000) – medie: enunț incomplet, variantele nu se văd.
- P7 (marcaj CE) – medie: „obligatorie … de folosință îndelungată … în UE” nu e formularea exactă din curs; poate fi doar „Conformitate Europeană”.
- P8 (SA 8000), 9 (PDCA), 17 (control secvențial) – medie: variantele nu se văd, răspuns doar din curs.
- P10 (securitate și siguranță în funcționare) – medie: dedus din ✓/✗, fără o încercare corectă cu bife vizibile.
- P15 (doar varianta „trebuie date”) – medie: fără cheie, doar teorie.
- P19 (lipsa imaginii) – medie: cheia diferă după formulare; pentru „lipsa imaginii:” răspunsul „major” e din curs, nu din cheie.
- P32 („Rezultă”, tabel 5/10/15/25) – medie: cheia s-a schimbat între ian și mai 2021; recomandarea urmează cheia cea mai nouă (doar f(100,200)).
- P33 („Se pot calcula”, tabel 5/10/15/25) – medie pentru varianta mai 2021 (din calcul, fără punctaj maxim văzut); mică pentru varianta ian 2021 (ghicit).
- P35 (tabel 5/10/15/20) – medie: fără cheie, doar calcul.
- P38 (doar varianta 0,3566 / 0,2576 / 0,4566 / 0,5166) – mică: nicio variantă nu e corectă, 0,2576 e ghicit.
- P42 (legături minimale, rețea A…S) – mică: figura lipsește, structura e reconstruită.
- P43 (tăieturi minimale, rețea A…S) – medie: figură reconstruită, dar excluderile nu depind de ea.
- P44 (calcul previzional), 47 (circuit) – medie: singura dovadă e un 0 la altă combinație.
- P45 (Arrhenius), 46 (legi statistice) – medie: fără cheie.
- P51 (arborele de defectare) – mică: cheia necunoscută; știm doar că „cauze” singur dă 0.

---

## 6. Grile noi probabile, construite din cursuri (N1–N102)

Același format. Nu au cheie Moodle; răspunsurile sunt luate direct din curs și verificate prin calcul. Anexa de la final (coduri, ani, personalități) are prioritate minimă.

92 de grile probabile pe capitole + 10 în anexă (detalii puțin probabile).

### 1. Calitate, standarde, marcaj CE, management

#### N1. Conform cursului, CALITATEA reprezintă:
- [ ] probabilitatea ca un sistem să-și îndeplinească funcțiunea pentru care a fost proiectat și realizat, într-o perioadă de timp prestabilită, funcționând într-un ansamblu de condiții de utilizare dinainte precizate
- [x] ansamblul caracteristicilor unui sistem / serviciu care-i conferă aptitudinea de a satisface necesitățile exprimate / implicite
- [ ] capacitatea produsului de a-și încadra vectorul y al performanțelor în interiorul domeniului de acceptare Δ
- [ ] calitatea sistemului la momentul t = 0, când acesta este livrat beneficiarului
> **De ce:** Este definiția calității din curs. Prima variantă este definiția fiabilității, a treia este conformitatea produsului (C2), iar a patra este conformitatea (latura statică a calității).
> **Sursă:** curs 1 (definiția calității) · **Încredere:** mare

#### N2. Ciclul P.D.C.A. (Roata lui Deming):
- [ ] a fost introdus de Joseph M. Juran, sub denumirea de „trilogia calității”
- [x] stă la baza implementării tuturor standardelor moderne privind certificarea sistemelor de management
- [ ] are etapele Plan – Design – Control – Audit
- [x] are etapele Plan – Do – Check – Act, în care „Act” înseamnă îmbunătățire, creștere de calitate
> **De ce:** PDCA = Plan (planifică) – Do (execută) – Check (verifică) – Act (acționează, adică îmbunătățește). Cursul notează că stă la baza tuturor standardelor moderne de certificare a SM. Trilogia este a lui Juran și e altceva.
> **Sursă:** curs 1 (managementul calității, ciclul PDCA) · **Încredere:** mare

#### N3. Marcajul CE:
- [x] este o marcare obligatorie a unor produse, din cadrul Spațiului Economic European (SEE)
- [ ] se acordă de ISO, după certificarea sistemului de management al calității conform ISO 9001
- [x] este acronimul pentru „conformité européenne”; prin aplicarea lui, producătorul declară că produsul satisface cerințele UE privind securitatea, sănătatea consumatorului și protecția mediului
- [ ] este echivalent cu marcajul „China Export”, cele două sigle putând fi folosite interschimbabil
> **De ce:** Prin marcajul CE producătorul declară conformitatea; marcajul nu e acordat de ISO. Cursul atenționează că sigla „China Export” seamănă cu CE, dar nu este marcaj de conformitate.
> **Sursă:** curs 2 (marcajul CE) · **Încredere:** mare

#### N4. Standardizarea poate fi:
- [x] voluntară – pentru majoritatea standardelor
- [ ] obligatorie – pentru toate standardele ISO și IEC
- [x] obligatorie – pentru standardele vizând sănătatea, securitatea, protecția vieții
- [ ] voluntară – inclusiv în ce privește respectarea legilor și a reglementărilor tehnice
> **De ce:** Cursul spune: standardizare voluntară pentru majoritatea standardelor și obligatorie pentru sănătate, securitate și protecția vieții. Respectarea legilor și reglementărilor este obligatorie.
> **Sursă:** curs 1 (standardizarea) · **Încredere:** mare

### 2. Securitate, siguranța în funcționare, mentenabilitate, disponibilitate

#### N5. Sunt laturi dinamice ale calității („în timp”):
- [x] fiabilitatea
- [ ] conformitatea
- [x] mentenabilitatea
- [x] securitatea
> **De ce:** În schema laturilor calității, conformitatea este calitatea la t = 0 (latura statică). Fiabilitatea, mentenabilitatea și securitatea sunt laturile „în timp”.
> **Sursă:** curs 1 (calitatea și laturile ei) · **Încredere:** mare

#### N6. Mentenabilitatea și mentenanța:
- [x] mentenabilitatea este aptitudinea unui echipament / sistem de a fi menținut sau restabilit, în condiții date de utilizare, în starea de a-și îndeplini funcția impusă
- [ ] sunt concepte identice
- [x] mentenanța este ansamblul de activități tehnico-organizatorice care au ca scop menținerea sau restabilirea unui sistem într-o stare specifică, pentru a asigura funcțiunea cerută
- [ ] ghidul de mentenabilitate a echipamentelor este standardul EN 13306:2001
> **De ce:** Mentenabilitatea este o aptitudine (proprietate), iar mentenanța un ansamblu de activități. Ghidul de mentenabilitate este SR CEI 60706:1998; EN 13306:2001 dă definiția mentenanței.
> **Sursă:** curs 1 (mentenabilitate, mentenanță) · **Încredere:** mare

#### N7. Afirmația A(1000) = 0,99 are semnificația:
- [ ] probabilitatea de bună funcționare a sistemului în intervalul [0, 1000] ore este 0,99
- [ ] sistemul poate fi garantat că funcționează 1000 h cu probabilitatea de 99 %
- [x] funcția de disponibilitate este 0,99 la momentul de timp t = 1000 ore
- [ ] media timpului de bună funcționare a sistemului este de 1000 h, cu probabilitatea 0,99
> **De ce:** Disponibilitatea este probabilitatea de funcționare la un moment dat. R(1000) = 0,99 s-ar referi la intervalul [0, 1000] h.
> **Sursă:** curs 1 (disponibilitatea) · **Încredere:** mare

#### N8. Disponibilitatea unui sistem crește atunci când:
- [ ] fiabilitatea rămâne constantă, iar mentenabilitatea scade
- [x] fiabilitatea crește, iar mentenabilitatea rămâne constantă
- [ ] fiabilitatea scade, iar mentenabilitatea rămâne constantă
- [x] fiabilitatea rămâne constantă, iar mentenabilitatea crește
> **De ce:** Tabelul Reliability – Maintainability → Availability din curs: disponibilitatea crește dacă oricare dintre ele crește, cealaltă rămânând constantă.
> **Sursă:** curs 1 (disponibilitatea) · **Încredere:** mare

#### N9. Securitatea, definită ca lipsa ieșirilor periculoase, cuprinde:
- [x] safety – la nivel hardware
- [ ] safety – la nivel software
- [ ] security – la nivel hardware
- [x] security – la nivel software
> **De ce:** Cursul spune: „Securitate = lipsa ieșirilor periculoase: Safety (nivel hardware); Security (nivel software)”.
> **Sursă:** curs 1 (securitatea) · **Încredere:** mare

#### N10. Conform definiției din curs, securitatea cibernetică asigură, pentru informațiile în format electronic, resursele și serviciile din spațiul cibernetic:
- [ ] conformitatea, fiabilitatea, mentenabilitatea și disponibilitatea
- [x] confidențialitatea, integritatea, disponibilitatea, autenticitatea și nonrepudierea
- [ ] numai confidențialitatea și integritatea
- [ ] niciunul dintre celelalte răspunsuri
> **De ce:** Securitatea cibernetică este starea de normalitate obținută prin măsuri proactive și reactive care asigură cele 5 proprietăți: confidențialitate, integritate, disponibilitate, autenticitate, nonrepudiere.
> **Sursă:** curs 1 (securitate cibernetică) · **Încredere:** mare

#### N11. Survivabilitatea unui sistem reprezintă:
- [ ] probabilitatea ca sistemul să-și îndeplinească funcțiunea la un moment de timp dat
- [ ] aptitudinea sistemului de a fi restabilit conform procedurilor din manualul de mentenanță
- [ ] latura statică a siguranței în funcționare
- [x] capacitatea unui sistem / echipament sau proces de a-și continua îndeplinirea funcției cerute după evenimente catastrofice naturale sau provocate de om
> **De ce:** Este definiția survivabilității din curs (cutremure, incendii, inundații, atacuri, terorism clasic sau cibernetic). Prima variantă este disponibilitatea, a doua este mentenabilitatea.
> **Sursă:** curs 1 (survivabilitate) · **Încredere:** mare

### 3. Control statistic de recepție

#### N12. În controlul statistic al calității (teoria verificării ipotezelor statistice):
- [x] eroarea de ordinul I constă în respingerea ipotezei H₀ atunci când ea este adevărată
- [ ] eroarea de ordinul II constă în respingerea ipotezei H₀ atunci când ea este falsă
- [x] riscul de ordinul I, α, este riscul producătorului și are valoarea tipică de 5 %
- [ ] riscul de ordinul II, β, este riscul producătorului și are valoarea tipică de 10 %
> **De ce:** Eroarea de ordinul II înseamnă acceptarea lui H₀ când este falsă. β este riscul beneficiarului (tipic 10 %); α este riscul producătorului (tipic 5 %).
> **Sursă:** curs 2 (erori și riscuri) · **Încredere:** mare

#### N13. Numărul d de defective dintr-un eșantion de volum n, extras dintr-un lot de volum N care conține D defecte:
- [ ] este o variabilă aleatoare continuă, cu distribuție normală
- [x] urmează, în cazul general, distribuția hipergeometrică: P(d) = C(D,d)·C(N−D, n−d) / C(N,n)
- [x] urmează distribuția binomială P(d) = C(n,d)·pᵈ·(1−p)ⁿ⁻ᵈ dacă extragerea este de tip bernoullian (cu repunere în lot a fiecărui element)
- [ ] urmează distribuția binomială numai dacă extragerea se face fără repunere
> **De ce:** d este o variabilă aleatoare discretă (analogia cu urna cu bile). Distribuția este hipergeometrică în general și binomială la extragerea cu repunere.
> **Sursă:** curs 2 (planuri de tip atributiv) · **Încredere:** mare

#### N14. Pe caracteristica operativă (CO) a unui plan de control prin sondaj:
- [x] AQL este proporția de defecte la care probabilitatea de acceptare este Pa = 1 − α
- [ ] LQ este proporția de defecte la care Pa = 1 − β
- [x] caracteristica operativă ideală corespunde controlului 100 %
- [ ] p₀ este proporția de defecte la care Pa = β
> **De ce:** La p₁ (AQL) Pa = 1 − α; la p₂ (LQ) Pa = β; p₀ este proporția la care Pa = 0,5. CO ideală (o treaptă) corespunde controlului 100 %.
> **Sursă:** curs 2 (caracteristica operativă) · **Încredere:** mare

#### N15. Pentru un plan de control de recepție, la o proporție de defecte în lot p = 2 %, probabilitatea de acceptare a lotului este Pa = 0,9. Calitatea medie la ieșire (AOQ) este:
- [ ] AOQ = 2,22 %
- [ ] AOQ = 0,2 %
- [x] AOQ = 1,8 %
- [ ] AOQ = 90 %
> **De ce:** AOQ = p·Pa(p) = 0,02·0,9 = 0,018 = 1,8 %. Capcane: 2,22 % = p/Pa, 0,2 % = p·(1 − Pa).
> **Sursă:** curs 2 (calitatea medie la ieșire, AOQ) · **Încredere:** mare

#### N16. Un plan de control cu sondaj simplu are volumul eșantionului n = 10 și numărul de acceptare A = 1. Considerând distribuția binomială, pentru o proporție de defecte p = 5 % rezultă:
- [x] probabilitatea de acceptare Pa ≈ 0,914
- [ ] probabilitatea de acceptare Pa ≈ 0,599
- [x] calitatea medie la ieșire AOQ ≈ 4,57 %
- [ ] calitatea medie la ieșire AOQ ≈ 0,43 %
> **De ce:** Pa = Σ (d = 0…1) C(10,d)·0,05ᵈ·0,95¹⁰⁻ᵈ = 0,5987 + 0,3151 = 0,9139, iar AOQ = p·Pa = 0,05·0,9139 ≈ 0,0457. Capcane: 0,599 ia doar d = 0; 0,43 % = p·(1 − Pa).
> **Sursă:** curs 2 (CO, AOQ, distribuția binomială) · **Încredere:** mare

#### N17. Referitor la tipurile de sondaj la recepție:
- [x] sondajul multiplu este un plan dublu repetat până la cel mult 7 eșantioane extrase
- [ ] la sondajul multiplu, defectele din fiecare eșantion se judecă separat, fără a fi sumate cu cele din eșantioanele anterioare
- [ ] la controlul secvențial mărimea eșantionului se stabilește apriori, din tabelele MIL-STD-105E
- [ ] la sondajul dublu, dacă A₁ < d₁ < R₁, lotul se acceptă
> **De ce:** La sondajul multiplu defectele se sumează cu cele din eșantioanele anterioare. La controlul secvențial mărimea eșantionului NU este stabilită apriori. La sondajul dublu, dacă A₁ < d₁ < R₁, se extrage al doilea eșantion și se compară d = d₁ + d₂ cu A₂ și R₂.
> **Sursă:** curs 2 (sondaj simplu, dublu, multiplu, secvențial) · **Încredere:** mare

#### N18. Conform MIL-STD-105E / ISO 2859, referitor la severitatea controlului:
- [x] trecerea de la controlul normal la cel sever se face când două loturi din 5 loturi succesive au fost respinse la prima prezentare
- [ ] controlul sever diferă de cel normal prin mărirea numerelor de acceptare A și de respingere R
- [ ] revenirea de la controlul sever la cel normal se face când 10 loturi consecutive controlate sever au fost acceptate
- [ ] trecerea de la controlul normal la cel redus se face după 2 loturi consecutive acceptate
> **De ce:** Controlul sever micșorează A și R. Revenirea sever → normal cere 5 loturi consecutive acceptate, iar trecerea la controlul redus cere, printre altele, 10 loturi consecutive acceptate.
> **Sursă:** curs 2 (severitatea controlului, MIL-STD-105E) · **Încredere:** mare

#### N19. Nivelul de control Nc dintr-un plan de control conform MIL-STD-105E / ISO 2859:
- [ ] este, în mod uzual, nivelul special S-4
- [x] este stabilit de comun acord de producător și beneficiar
- [ ] este o mărime de ieșire, obținută din standard odată cu n, A și R
- [x] definește, în funcție de volumul lotului N, o literă de cod
> **De ce:** Nivelul uzual este II. Nc este o mărime de intrare (alături de N și AQL), iar n, A și R se obțin din standard.
> **Sursă:** curs 2 (proiectarea planurilor MIL-STD-105E) · **Încredere:** mare

#### N20. Planurile de control statistic de tip secvențial (pentru producție continuă) sunt reglementate de:
- [ ] MIL-STD-105E / ISO 2859
- [ ] MIL-STD-414 / ISO 3951
- [x] MIL-STD-1235C
- [ ] MIL-HDBK-217
> **De ce:** MIL-STD-105E / ISO 2859 = atribute; MIL-STD-414 / ISO 3951 = măsurare; MIL-STD-1235C = secvențial (continuous production); MIL-HDBK-217 = predicția fiabilității.
> **Sursă:** curs 2 (standarde de control statistic) · **Încredere:** mare

#### N21. Conform corelației AQL – tipul defectelor:
- [ ] defectele majore reduc puțin utilizarea sistemului, iar AQL se alege în gama 1,5…4 %
- [x] defectele minore de tip B privesc aspectul estetic – nu funcționalitatea – produsului, iar AQL se alege în gama 4…10 %
- [x] defectele critice, în special cele legate de electro-securitate, nu sunt acceptate
- [ ] cu cât defectul este mai grav, cu atât AQL ales este mai mare
> **De ce:** Defectele majore reduc semnificativ utilizarea (AQL 0,4…1 %). „Reduc puțin utilizarea” (1,5…4 %) descrie defectele minore de tip A. AQL scade odată cu gravitatea defectului.
> **Sursă:** curs 2 (corelația AQL – defecte) · **Încredere:** mare

#### N22. Metoda demeritelor:
- [x] a fost dezvoltată de organismul japonez de calitate JUSE
- [ ] a fost dezvoltată de Dodge și Romig în anii '40, odată cu planurile de control de recepție
- [ ] este o metodă derivată din controlul prin măsurare, cunoscută sub numele Six Sigma
- [ ] constă în controlul 100 % al produselor, fără eșantionare
> **De ce:** Cursul atribuie metoda demeritelor organismului JUSE: fiecare categorie de defecte se cuantifică printr-un număr, iar decizia se ia după încadrarea între anumite limite. Dodge și Romig au creat planurile de recepție din anii '40, iar Six Sigma derivă din controlul prin măsurare.
> **Sursă:** curs 2 (metoda demeritelor) · **Încredere:** mare

### 4. Indicatori de fiabilitate – semnificație și clasificări

#### N23. Care dintre următoarele asocieri indicator – unitate de măsură sunt corecte?
- [ ] z(t) – rata defectărilor – h
- [x] f(t) – densitatea de probabilitate a timpului de funcționare (frecvența defectărilor) – h⁻¹
- [ ] t_α – cuantila de ordinul α a timpului de funcționare – adimensional
- [x] D – dispersia timpului de funcționare – h²
> **De ce:** F și R sunt adimensionale; f și z se măsoară în h⁻¹; m, σ și t_α în h; D în h².
> **Sursă:** curs 3 (lista indicatorilor și unități) · **Încredere:** mare

#### N24. Rata (intensitatea) defectărilor z(t):
- [x] reprezintă probabilitatea de defectare în jurul unui moment dat, condiționată de buna funcționare a produsului până la acel moment
- [ ] reprezintă probabilitatea totală de defectare în jurul momentului t, indiferent de comportarea anterioară
- [x] se calculează cu relația z(t) = f(t)/R(t) = −(1/R(t))·dR(t)/dt
- [ ] se calculează cu relația z(t) = dF(t)/dt
> **De ce:** Definiția (9.6)–(9.7) din curs. Varianta „indiferent de comportarea anterioară” și relația dF/dt descriu densitatea de probabilitate f(t), nu rata z(t).
> **Sursă:** curs 3 (indicatori generali de fiabilitate) · **Încredere:** mare

#### N25. În perioada de viață utilă („durata normală de serviciu”) a caracteristicii „cadă de baie”:
- [ ] rata defectărilor este descrescătoare, din cauza defectelor de fabricație (mortalitate infantilă)
- [x] rata defectărilor este cvasi-constantă, z(t) = λ
- [ ] predomină defectările de uzură, modelate prin legea Weibull cu β > 1
- [ ] rata defectărilor este crescătoare, din cauza uzurii
> **De ce:** În viața utilă predomină defectările întâmplătoare (random failures). Prima perioadă are rată descrescătoare (defecte de tinerețe), a doua rată constantă (defectări aleatoare), a treia rată crescătoare (uzură).
> **Sursă:** curs 3 (curba „cadă de baie”) · **Încredere:** mare

#### N26. Pentru legea Weibull (cu parametrul de poziție γ = 0):
- [x] pentru β < 1 rata defectărilor este descrescătoare – modelează perioada defectărilor infantile
- [ ] pentru β > 1 rata defectărilor este constantă – modelează perioada de viață utilă
- [x] pentru β = 1 legea Weibull se reduce la legea exponențială
- [ ] β este parametrul de scară, iar α este parametrul de formă
> **De ce:** β < 1 → defectări infantile; β = 1 → viață utilă (exponențială); β > 1 → uzură. α este parametrul de scară, β cel de formă, γ cel de poziție.
> **Sursă:** curs 4 (legea Weibull, cada de baie) · **Încredere:** mare

#### N27. Fiabilitatea experimentală (de laborator):
- [x] se determină în laborator, pe prototip sau pe seria zero, prin încercări de fiabilitate în condiții de solicitare similare cu condițiile reale de exploatare
- [ ] se determină încă din faza de proiectare a sistemului
- [x] permite verificarea corectitudinii calculelor de fiabilitate previzională
- [ ] este stabilită prin tema de proiectare și prescrisă în specificații, contracte, caiete de sarcini
> **De ce:** Determinarea din faza de proiectare descrie fiabilitatea previzională. Fiabilitatea stabilită prin tema de proiectare este cea nominală.
> **Sursă:** curs 3 (tipuri de fiabilitate) · **Încredere:** mare

#### N28. Referitor la abrevierile utilizate pentru timpii medii (conform diagramei pe axa timpului din curs):
- [x] MTTF = Mean Time To Failure (timpul mediu până la defectare)
- [ ] MTTR = Mean Time To Reliability
- [x] MTBF (intervalul dintre prima și a doua defectare) = MTTD + MTTR + MTTF
- [ ] MTBF = MTTF − MTTR
> **De ce:** MTTR = Mean Time To Repair. Pe axa timpului, după prima defectare urmează diagnoza (MTTD), repararea (MTTR) și funcționarea corectă (MTTF) până la a doua defectare.
> **Sursă:** curs 3 (MTTF, MTFF, MTBF) · **Încredere:** mare

#### N29. Referitor la semnificația indicatorilor de fiabilitate:
- [x] media timpului de funcționare exprimă durata scursă de la punerea în funcțiune a produsului, după care este de așteptat defectarea acestuia
- [ ] media timpului de funcționare are semnificația perioadei de garanție
- [x] dispersia și abaterea medie pătratică indică gradul de uniformitate al unei colectivități din punct de vedere al fiabilității și au valori mici dacă procesul tehnologic este bine controlat
- [ ] abaterea medie pătratică a timpului de funcționare se măsoară în h²
> **De ce:** Perioada de garanție este cuantila t_α, nu media. σ se măsoară în h; D se măsoară în h².
> **Sursă:** curs 3 (media, dispersia, cuantila) · **Încredere:** mare

#### N30. O componentă electronică cu rata de defectare λ = 5·10⁻¹⁰ h⁻¹ are nivelul de fiabilitate:
- [ ] „grand public”
- [ ] „industrial”
- [x] „profesional”
- [ ] „spațial”
> **De ce:** Clasele sunt: grand public λ > 10⁻⁶; industrial 10⁻⁹ ≤ λ < 10⁻⁶; profesional 10⁻¹² ≤ λ < 10⁻⁹; spațial λ < 10⁻¹² h⁻¹. Valoarea 5·10⁻¹⁰ h⁻¹ cade în clasa profesional.
> **Sursă:** curs 3 (clasificarea componentelor după λ) · **Încredere:** mare

### 5. Calcule din R(t) / f(t)

#### N31. Pentru o componentă electronică se cunoaște: R(t) = 2·exp(−λt) − exp(−2λt). Pe această bază se poate calcula:
- [ ] media timpului de bună funcționare: m = 1/(2λ)
- [x] media timpului de bună funcționare: m = 3/(2λ)
- [ ] dispersia timpului de bună funcționare: D = 3/(2λ)
- [x] dispersia timpului de bună funcționare: D = 5/(4λ²)
> **De ce:** R = 1 − (1 − e^(−λt))² descrie 2 elemente identice în paralel. m = ∫₀^∞ R dt = 2/λ − 1/(2λ) = 3/(2λ). 2∫t·R dt = 7/(2λ²), deci D = 7/(2λ²) − 9/(4λ²) = 5/(4λ²). „D = 3/(2λ)” are unitatea h, nu h².
> **Sursă:** curs 3 (m = ∫R dt, D = ∫t²f dt − m²) · **Încredere:** mare

#### N32. Pentru o componentă se cunoaște: R(t) = 3·exp(−λt) − 3·exp(−2λt) + exp(−3λt), cu λ = 10⁻³ h⁻¹. Pe această bază rezultă:
- [x] media timpului de bună funcționare m = 11/(6λ) ≈ 1833 h
- [x] abaterea medie pătratică σ = 7/(6λ) ≈ 1167 h
- [ ] abaterea medie pătratică σ = m ≈ 1833 h, ca la legea exponențială
- [ ] dispersia D ≈ 1361 h
> **De ce:** Sunt 3 elemente identice în paralel. m = 3/λ − 3/(2λ) + 1/(3λ) = 11/(6λ). D = 2∫t·R dt − m² = 49/(36λ²) ≈ 1,36·10⁶ h², deci σ = 7/(6λ). Egalitatea σ = m este valabilă doar pentru legea exponențială.
> **Sursă:** curs 3 (media și dispersia timpului de funcționare) · **Încredere:** mare

#### N33. Pentru un sistem se cunoaște: R(t) = 3·exp(−2λt) − 2·exp(−3λt). Pe această bază:
- [x] media timpului de bună funcționare este m = 5/(6λ)
- [ ] media timpului de bună funcționare este m = 11/(6λ)
- [x] R(t) corespunde unei structuri „2 din 3” cu elemente identice, fiecare cu funcția de fiabilitate exp(−λt)
- [ ] R(t) corespunde unei structuri cu 3 elemente identice în paralel
> **De ce:** Cu p = e^(−λt): 3p² − 2p³ = 3p²(1 − p) + p³ este probabilitatea ca cel puțin 2 din 3 elemente să funcționeze. m = 3/(2λ) − 2/(3λ) = 5/(6λ). 11/(6λ) este media pentru 3 elemente în paralel.
> **Sursă:** curs 3 (m = ∫R dt) · **Încredere:** mare

#### N34. Pentru un sistem format din două componente diferite în paralel se cunoaște R(t) = exp(−λ₁t) + exp(−λ₂t) − exp(−(λ₁+λ₂)t). Pe această bază se poate calcula:
- [x] media timpului de bună funcționare: m = 1/λ₁ + 1/λ₂ − 1/(λ₁ + λ₂)
- [ ] media timpului de bună funcționare: m = 1/(λ₁ + λ₂)
- [x] densitatea de probabilitate: f(t) = λ₁·exp(−λ₁t) + λ₂·exp(−λ₂t) − (λ₁ + λ₂)·exp(−(λ₁+λ₂)t)
- [ ] rata defectărilor: z(t) = λ₁ + λ₂ (constantă)
> **De ce:** m = ∫₀^∞ R dt și f = −dR/dt. Valorile m = 1/(λ₁+λ₂) și z = λ₁+λ₂ constantă sunt ale structurii serie, nu ale celei paralel.
> **Sursă:** curs 3 (Tabelul 9.1 – relații între indicatori) · **Încredere:** mare

#### N35. Dacă pentru o componentă – având legea uzuală de distribuție pentru componente electronice – rata defectărilor este de 2·10⁻⁴ h⁻¹, cuantila de ordinul 0,1 a timpului de funcționare este:
- [ ] t₀,₁ = 5·10³·ln(1/0,1) h ≈ 11 513 h
- [x] t₀,₁ = 5·10³·ln(1/0,9) h ≈ 527 h
- [ ] t₀,₁ = 2·10⁻⁴·ln(1/0,9) h
- [ ] t₀,₁ = 5·10³·ln(1/0,9) h⁻¹
> **De ce:** t_α = (1/λ)·ln(1/(1 − α)) = 5000·ln(1/0,9) = 5000·0,10536 ≈ 526,8 h. Capcane: ln(1/α) în loc de ln(1/(1−α)), λ în loc de 1/λ, unitatea h⁻¹.
> **Sursă:** curs 4 (legea exponențială, t_F) · **Încredere:** mare

#### N36. Pentru o componentă cu lege exponențială de distribuție a timpului de funcționare se cunoaște cuantila t₀,₁ = 1000 h. Rezultă:
- [ ] rata defectărilor λ = 1000/ln(1/0,9) h⁻¹
- [ ] rata defectărilor λ = ln(1/0,1)/1000 ≈ 2,3·10⁻³ h⁻¹
- [x] media timpului de bună funcționare m = 1000/ln(1/0,9) ≈ 9491 h
- [ ] media timpului de bună funcționare m = 1000·ln(1/0,9) ≈ 105 h
> **De ce:** Din F(t₀,₁) = 0,1 rezultă e^(−λ·1000) = 0,9, deci λ = ln(1/0,9)/1000 = 1,054·10⁻⁴ h⁻¹ și m = 1/λ ≈ 9491 h.
> **Sursă:** curs 3–4 (cuantila, legea exponențială) · **Încredere:** mare

#### N37. O componentă cu rata defectărilor constantă λ = 10⁻⁴ h⁻¹ a funcționat corect 1000 h. Probabilitatea ca ea să funcționeze corect încă 500 h este:
- [x] R(1000, 1500) = R(1500)/R(1000) = exp(−0,05) ≈ 0,951
- [ ] R(1500) = exp(−0,15) ≈ 0,861
- [ ] R(1000)·R(1500) ≈ 0,779
- [x] egală cu R(500), deoarece pentru z(t) = λ constant R(t, t+x) = exp(−λx) nu depinde de t
> **De ce:** Relațiile (9.4) și (9.9): R(t, t+x) = R(t+x)/R(t) = exp(−∫ₜ^(t+x) z du) = e^(−10⁻⁴·500) = 0,9512.
> **Sursă:** curs 3 (fiabilitatea condiționată R(t, t+x)) · **Încredere:** mare

#### N38. Pentru un sistem s-au determinat R(100 h) = 0,9 și R(300 h) = 0,72. Probabilitatea ca sistemul, aflat în stare de bună funcționare la 100 h, să funcționeze corect până la 300 h este:
- [ ] 0,648
- [x] 0,8
- [ ] 0,18
- [ ] 0,72
> **De ce:** R(t, t+x) = R(t+x)/R(t) = 0,72/0,9 = 0,8. Capcane: 0,648 = produsul, 0,18 = diferența, 0,72 = probabilitatea necondiționată.
> **Sursă:** curs 3 (relația 9.4) · **Încredere:** mare

#### N39. Pentru o componentă electronică se cunoaște: f(t) = 0,5·λ₁·exp(−λ₁t) + 0,5·λ₂·exp(−λ₂t), cu λ₁ = 10⁻³ h⁻¹ și λ₂ = 2·10⁻³ h⁻¹. Rezultă:
- [x] media timpului de bună funcționare m = 750 h
- [ ] media timpului de bună funcționare m = 1500 h
- [x] R(500 h) = 0,5·e^(−0,5) + 0,5·e^(−1) ≈ 0,487
- [ ] R(500 h) = e^(−0,75) ≈ 0,472
> **De ce:** m = c₁/λ₁ + c₂/λ₂ = 500 + 250 = 750 h. R(t) = ∫ₜ^∞ f = c₁e^(−λ₁t) + c₂e^(−λ₂t) = 0,3033 + 0,1839 = 0,4872. Capcane: 1500 h = 1/λ₁ + 1/λ₂; e^(−0,75) mediază ratele.
> **Sursă:** curs 3 (relații între indicatori) · **Încredere:** mare

#### N40. Probabilitatea ca o componentă cu lege exponențială să funcționeze fără defectare un timp egal cu media timpului de bună funcționare (t = m = 1/λ) este:
- [ ] 0,5
- [x] e⁻¹ ≈ 0,368
- [ ] 1 − e⁻¹ ≈ 0,632
- [ ] 1
> **De ce:** R(m) = exp(−λ·1/λ) = e⁻¹ ≈ 36,8 %. Pe hârtia exponențială, 1/λ (MTBF) se citește la R = 36,8 %. Media nu coincide cu mediana (R = 0,5).
> **Sursă:** curs 4 (legea exponențială, hârtia exponențială) · **Încredere:** mare

### 6. Estimare neparametrică și parametrică

#### N41. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 100 de componente electronice (r_cum este numărul cumulat de defectări): t (h) = 100, 200, 300, 400, 500; r_cum = 4, 8, 10, 15, 20. Rezultă:
- [x] f̂(100,300) = 3·10⁻⁴ h⁻¹
- [ ] f̂(100,300) = 3·10⁻⁴ h
- [ ] ẑ(100,300) = 6·10⁻⁴ h⁻¹
- [x] ẑ(100,300) ≈ 3,13·10⁻⁴ h⁻¹
> **De ce:** Δr = 10 − 4 = 6 și Δt = 200 h. f̂ = Δr/(n·Δt) = 6/(100·200) = 3·10⁻⁴ h⁻¹. ẑ = Δr/(n(100)·Δt) = 6/(96·200) = 3,125·10⁻⁴ h⁻¹. Valoarea 6·10⁻⁴ provine din împărțirea la 100 h în loc de 200 h.
> **Sursă:** curs 3 (estimare neparametrică) · **Încredere:** mare

#### N42. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 100 de componente electronice (r_cum este numărul cumulat de defectări): t (h) = 100, 200, 300, 400, 500; r_cum = 4, 8, 10, 15, 20. Care dintre valorile estimate sunt corecte?
- [ ] R̂(400) = 0,15
- [x] F̂(300) = 0,10
- [x] t̂₀,₁₅ = 400 h
- [ ] t̂₀,₂ = 400 h
> **De ce:** F̂(300) = r/n = 10/100. R̂(400) = (100 − 15)/100 = 0,85 (0,15 este F̂). t̂₀,₁₅: n·α = 15 defectări, atinse la 400 h. t̂₀,₂: 20 de defectări, atinse la 500 h.
> **Sursă:** curs 3 (estimare neparametrică, t_α) · **Încredere:** mare

#### N43. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 100 de componente electronice (r_cum este numărul cumulat de defectări): t (h) = 100, 200, 300, 400, 500; r_cum = 4, 8, 10, 15, 20. NU se pot estima (prin metode neparametrice), pe baza acestor date:
- [x] R̂(1000 h)
- [ ] F̂(200 h)
- [x] media m̂ și dispersia D̂ ale timpului de funcționare
- [ ] ẑ(300,500)
> **De ce:** Încercarea s-a oprit la 500 h, iar metoda neparametrică nu permite extrapolarea. m̂ și D̂ cer momentele de defectare ale tuturor celor 100 de elemente, dar s-au defectat doar 20. Se pot calcula F̂(200) = 0,08 și ẑ(300,500) = 10/(90·200) ≈ 5,56·10⁻⁴ h⁻¹.
> **Sursă:** curs 3 (estimare neparametrică – dezavantaje) · **Încredere:** mare

#### N44. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 1000 de componente electronice (r_cum este numărul cumulat de defectări): t (h) = 100, 200, 300, 400, 500; r_cum = 5, 12, 20, 30, 50. Care dintre valorile estimate sunt corecte?
- [x] R̂(500) = 0,95
- [ ] f̂(200,400) = 9·10⁻⁴ h⁻¹
- [x] t̂₀,₀₂ = 300 h
- [ ] t̂₀,₀₅ = 400 h
> **De ce:** R̂(500) = (1000 − 50)/1000 = 0,95. f̂(200,400) = 18/(1000·200) = 9·10⁻⁵ h⁻¹ (capcană de exponent). t̂₀,₀₂: n·α = 20 de defectări, atinse la 300 h. t̂₀,₀₅: 50 de defectări, atinse la 500 h.
> **Sursă:** curs 3 (estimare neparametrică) · **Încredere:** mare

#### N45. În estimarea neparametrică, estimația punctuală a ratei de defectare ẑ(t, t+Δt):
- [ ] se obține raportând numărul de defectări din interval la volumul inițial n al eșantionului și la Δt
- [x] se obține raportând numărul de defectări din interval la numărul n(t) al produselor în bună stare la începutul intervalului și la Δt
- [x] este egală cu f̂(t, t+Δt)/R̂(t)
- [ ] este egală cu f̂(t, t+Δt)·R̂(t)
> **De ce:** ẑ = Δr/(n(t)·Δt) = f̂/R̂(t). Raportarea la volumul inițial n dă f̂, nu ẑ.
> **Sursă:** curs 3 (relațiile 9.18–9.19) · **Încredere:** mare

#### N46. Teorema Kolmogorov–Smirnov afirmă că ecartul maxim D = sup|F(t) − F̂(t)| dintre funcția de repartiție teoretică și estimația ei punctuală:
- [ ] are o lege de repartiție care depinde de natura legii de repartiție care se verifică
- [x] este o variabilă aleatoare a cărei lege de repartiție depinde numai de volumul eșantionului
- [ ] trebuie să depășească cuantila de ordinul 1 − α a repartiției Kolmogorov–Smirnov pentru ca ipoteza să fie acceptată
- [ ] permite calculul exact al riscului de ordinul II (β)
> **De ce:** Ipoteza se acceptă dacă ecartul maxim NU depășește cuantila. Riscul β rămâne de regulă necunoscut.
> **Sursă:** curs 4 (criteriul Kolmogorov–Smirnov) · **Încredere:** mare

#### N47. Referitor la testarea legii de repartiție a timpului de funcționare:
- [x] un dezavantaj important al testului Kolmogorov–Smirnov este că presupune o încercare de fiabilitate exhaustivă, prelungită până la defectarea tuturor produselor din eșantion
- [ ] testul χ² este singura alternativă la testul Kolmogorov–Smirnov
- [ ] acceptarea unei ipoteze este mai semnificativă decât respingerea ei, deoarece riscul β este cunoscut
- [x] deoarece riscul de ordinul II rămâne neprecizat, respingerea unei ipoteze este mai semnificativă decât acceptarea ei
> **De ce:** Alte teste folosite sunt χ², testul binomial și testul duratelor cumulate. La respingere riscul erorii este limitat la α.
> **Sursă:** curs 4 (testarea legii de distribuție) · **Încredere:** mare

#### N48. Pe hârtia probabilistică Weibull, dreapta trasată prin punctele estimate [tᵢ, F̂(tᵢ)] intersectează nivelul F = 63,2 % la t = 2000 h, iar panta ei (citită pe scara auxiliară) este 1,5. Rezultă:
- [x] viața caracteristică η = 2000 h
- [ ] viața caracteristică η = 1,5 h
- [x] β = 1,5 > 1, deci rata defectărilor este crescătoare (defectări de uzură)
- [ ] β = 1,5, deci produsele se află în perioada defectărilor infantile
> **De ce:** η este abscisa la care dreapta atinge 63,2 % (F(η) = 1 − e⁻¹), iar panta dreptei este β. β > 1 înseamnă defectări de uzură; β < 1 ar însemna defectări infantile.
> **Sursă:** curs 4 (hârtia probabilistică Weibull) · **Încredere:** mare

#### N49. Pe hârtia probabilistică normală (sau log-normală):
- [x] media se citește ca μ = t₅₀% (timpul la care F = 50 %)
- [ ] media se citește ca μ = t₆₃,₂%
- [x] abaterea medie pătratică se obține ca σ = (t₈₄% − t₁₆%)/2
- [ ] abaterea medie pătratică se obține ca σ = t₈₄% − t₁₆%
> **De ce:** t₈₄% − t₅₀% = t₅₀% − t₁₆% = σ. Nivelul de 63,2 % ține de hârtia Weibull (viața caracteristică).
> **Sursă:** curs 4 (hârtii probabilistice) · **Încredere:** mare

#### N50. La estimarea parametrică, stabilirea legii de repartiție a timpului de funcționare până la defectare se poate face:
- [x] pe cale teoretică, pornind de la cunoașterea mecanismelor fizico-chimice ale defectării (ex. legea Birnbaum–Saunders, legea valorii extreme – Gumbel)
- [ ] exclusiv prin metode neparametrice, fără nicio ipoteză asupra legii
- [x] alegând, pe baza concordanței cu rezultatele experimentale, legea cea mai adecvată dintre cele studiate în statistica matematică (normală, lognormală, exponențială, Rayleigh)
- [ ] numai prin adoptarea legii normale, valabilă pentru toate componentele electronice
> **De ce:** Cursul descrie aceste două direcții. În practică ele se combină: se elimină legile care nu concordă cu experimentul, iar alegerea finală se face din considerente fizice.
> **Sursă:** curs 4 (alegerea legii de repartiție) · **Încredere:** mare

#### N51. În Tabelul 9.2 (expresiile indicatorilor de fiabilitate pentru principalele legi de repartiție):
- [x] pentru legea exponențială z(t) = λ = constant, m = 1/λ, iar D = 1/λ²
- [ ] Φ(x) este funcția Euler de speța 1
- [x] parametrii legii Weibull sunt: α – parametrul de scară, β – parametrul de formă, γ – parametrul de poziție
- [ ] Γ(z) este funcția Laplace
> **De ce:** În notele tabelului, Φ este funcția Laplace, iar Γ este funcția Euler de speța 1 (funcția Gamma).
> **Sursă:** curs 4 (Tabelul 9.2) · **Încredere:** mare

### 7. Modele structurale și diagrame de fiabilitate

#### N52. Se consideră diagrama de fiabilitate de mai jos, unde R_A = … = R_D = 0,9. Pentru sistemul considerat rezultă:
- [ ] R_S ≈ 0,729
- [x] R_S ≈ 0,802
- [ ] R_S ≈ 0,891
- [ ] R_S ≈ 0,656
> **Diagrama:** IN – A – (B ∥ C) – D – OUT: A și D în serie, iar între ele B în paralel cu C.
> **De ce:** R_S = R_A·[1 − (1 − R_B)(1 − R_C)]·R_D = 0,9·0,99·0,9 = 0,8019. Capcane: 0,891 uită elementul D, 0,729 = 0,9³ (blocul B ∥ C luat ca un singur element), 0,656 = 0,9⁴ (toate în serie).
> **Sursă:** curs 5 (structuri serie, paralel, mixte) · **Încredere:** mare

#### N53. Se compară două structuri cu 4 elemente identice, fiecare cu R = 0,8: S1 (redundanță la nivel de sistem) și S2 (redundanță la nivel de element). Rezultă:
- [x] R_S1 ≈ 0,870
- [x] R_S2 ≈ 0,922
- [ ] R_S1 > R_S2
- [ ] R_S1 = R_S2 = 0,64
> **Diagrama:** S1: IN – [(A – B) ∥ (C – D)] – OUT, adică două ramuri serie legate în paralel; S2: IN – (A ∥ C) – (B ∥ D) – OUT, adică două grupuri paralel legate în serie.
> **De ce:** R_S1 = 1 − (1 − 0,8²)² = 1 − 0,36² = 0,8704. R_S2 = [1 − (1 − 0,8)²]² = 0,96² = 0,9216. Rezultă R_S2 > R_S1.
> **Sursă:** curs 5 (structuri mixte) · **Încredere:** mare

#### N54. Se consideră structura în punte de mai jos, în care toate elementele au R = 0,9. Alegând E drept element cheie (formula probabilității totale), rezultă:
- [x] P(S/E) = (R_A + R_C − R_A·R_C)·(R_B + R_D − R_B·R_D) = 0,9801
- [ ] R_S ≈ 0,882
- [x] R_S ≈ 0,978
- [ ] R_S ≈ 0,964
> **Diagrama:** punte: A leagă intrarea de nodul 3, B leagă nodul 3 de ieșire, C leagă intrarea de nodul 4, D leagă nodul 4 de ieșire, iar E este conectat între nodurile 3 și 4.
> **De ce:** P(S/Ē) = R_A·R_B + R_C·R_D − R_A·R_B·R_C·R_D = 0,9639. R_S = R_E·P(S/E) + (1 − R_E)·P(S/Ē) = 0,9·0,9801 + 0,1·0,9639 = 0,97848. Capcane: 0,882 este doar primul termen, 0,964 este P(S/Ē).
> **Sursă:** curs 5 (formula probabilității totale, punte) · **Încredere:** mare

#### N55. Pentru structura în punte de mai jos: Sunt legături minimale următoarele combinații:
- [x] AB
- [ ] AC
- [x] CEB
- [ ] ABE
> **Diagrama:** punte: A leagă intrarea de nodul 3, B leagă nodul 3 de ieșire, C leagă intrarea de nodul 4, D leagă nodul 4 de ieșire, iar E este conectat între nodurile 3 și 4.
> **De ce:** Legăturile minimale ale punții sunt AB, CD, CEB și AED (obținute și prin metoda matricei de conexiune). AC nu leagă intrarea de ieșire (este o tăietură). ABE conține AB, deci nu e minimală.
> **Sursă:** curs 5 (legături minimale, matrice de conexiune) · **Încredere:** mare

#### N56. Pentru structura în punte de mai jos: Sunt tăieturi minimale următoarele combinații (bara = element defect):
- [ ] ĀB̄
- [x] ĀC̄
- [x] ĀD̄Ē
- [ ] ĀC̄Ē
> **Diagrama:** punte: A leagă intrarea de nodul 3, B leagă nodul 3 de ieșire, C leagă intrarea de nodul 4, D leagă nodul 4 de ieșire, iar E este conectat între nodurile 3 și 4.
> **De ce:** Tăieturile minimale sunt AC, BD, ADE și BCE. AB nu e tăietură, pentru că rămâne calea CD. ACE îl conține pe AC, deci nu e minimală.
> **Sursă:** curs 5 (tăieturi minimale) · **Încredere:** mare

#### N57. Pentru diagrama de fiabilitate de mai jos: Sunt legături minimale următoarele combinații:
- [x] ABCKL
- [ ] EFGHKL
- [x] ADKL
- [ ] ADK
> **Diagrama:** IN – {[A – ((B – C) ∥ D)] ∥ [E – F – (G ∥ H)]} – K – L – OUT. Ramura de sus: A în serie cu blocul (B – C serie) ∥ D. Ramura de jos: E – F în serie cu blocul G ∥ H. Cele două ramuri sunt în paralel, apoi K și L sunt în serie.
> **De ce:** Tabelul 3.1 dă combinațiile ABCKL, ADKL, EFGKL și EFHKL. EFGHKL îl conține pe EFGKL, deci nu e minimală. ADK nu este legătură, pentru că lipsește L, care e în serie.
> **Sursă:** curs 5 (structuri mixte, Tabelul 3.1) · **Încredere:** mare

#### N58. Pentru diagrama de fiabilitate de mai jos: Sunt tăieturi minimale următoarele combinații (bara = element defect):
- [x] K̄
- [ ] K̄L̄
- [x] C̄D̄F̄
- [ ] B̄Ē
> **Diagrama:** IN – {[A – ((B – C) ∥ D)] ∥ [E – F – (G ∥ H)]} – K – L – OUT. Ramura de sus: A în serie cu blocul (B – C serie) ∥ D. Ramura de jos: E – F în serie cu blocul G ∥ H. Cele două ramuri sunt în paralel, apoi K și L sunt în serie.
> **De ce:** K este în serie, deci e tăietură de ordinul 1. KL îl conține pe K, deci nu e minimală. CDF taie ramura de sus (prin C și D) și pe cea de jos (prin F), fără ca vreo submulțime să fie tăietură. BE nu e tăietură, pentru că rămâne calea ADKL. Verificat prin enumerare completă.
> **Sursă:** curs 5 (tăieturi minimale) · **Încredere:** mare

#### N59. Pentru un sistem format din n = 6 elemente, fiecare cu două stări (bună funcționare / defectare), metoda enumerării exhaustive a stărilor presupune analiza a:
- [ ] 12 stări
- [x] 64 de stări
- [ ] 36 de stări
- [ ] 720 de stări
> **De ce:** Pentru n elemente cu 2 stări există 2ⁿ stări, deci 2⁶ = 64. (Pentru puntea cu 5 elemente: 2⁵ = 32 de stări, dintre care 16 de bună funcționare.)
> **Sursă:** curs 5 (enumerarea exhaustivă a stărilor) · **Încredere:** mare

#### N60. Pentru un graf de fiabilitate de formă poligonală, cu n = 5 noduri și toate arcele bidirecționale, numărul legăturilor minimale (între nodul de intrare și cel de ieșire) este:
- [x] 16
- [ ] 5
- [ ] 65
- [ ] 10
> **De ce:** m = (n − 2)!·Σ (i = 0…n−2) 1/i! = 3!·(1 + 1 + 1/2 + 1/6) = 16 (Tabelul 3.3: n = 3 → 2; 4 → 5; 5 → 16; 6 → 65).
> **Sursă:** curs 5 (legături minimale, Tabelul 3.3) · **Încredere:** mare

#### N61. Metoda identificării legăturilor minimale prin ridicarea la putere a matricei de conexiune [C]:
- [x] se bazează pe faptul că elementul c_ij al matricei [C]^r dă toate căile minime de la nodul i la nodul j de mărime r
- [ ] folosește o matrice [C] de dimensiune m × m, m fiind numărul elementelor (arcelor) sistemului
- [x] este indicată doar pentru sistemele de mică complexitate, devenind laborioasă pentru sistemele complexe
- [ ] cere, pentru un graf cu n noduri, calculul puterilor [C], [C]², …, [C]ⁿ⁺¹
> **De ce:** [C] are dimensiunea n × n, n fiind numărul nodurilor. Cea mai lungă cale are mărimea n − 1, deci se calculează puterile până la [C]ⁿ⁻¹. Legăturile minimale sunt termenii c_1k.
> **Sursă:** curs 5 (matricea de conexiune) · **Încredere:** mare

#### N62. Transfigurările aproximative triunghi ⇔ stea:
- [ ] se aplică numai structurilor serie–paralel, nu și celor nedecompozabile
- [ ] dau, la transfigurarea triunghi → stea, F₁ ≅ F₁₂ + F₃₁
- [x] dau, la transfigurarea triunghi → stea, F₁ ≅ F₁₂·F₃₁
- [ ] produc erori mari față de metodele exacte, chiar dacă Fᵢ < 10⁻²
> **De ce:** Brațul stelei spre nodul i este produsul celor două laturi ale triunghiului adiacente nodului i. Transfigurările transformă rapid structurile nedecompozabile în structuri serie–paralel, iar pentru Fᵢ < 10⁻² erorile sunt în general neglijabile.
> **Sursă:** curs 5 (metode aproximative, triunghi – stea) · **Încredere:** mare

#### N63. Pentru structura de fiabilitate paralel cu n elemente (defectări independente):
- [x] utilizând relațiile lui De Morgan, funcția de structură devine S̄ = Ē₁ ∩ Ē₂ ∩ … ∩ Ēₙ
- [ ] R_P = ∏ Rᵢ
- [x] este mai avantajos să se opereze cu probabilitățile de defectare: F_P = ∏ Fᵢ
- [ ] fiabilitatea sistemului este mai mică decât fiabilitatea celui mai slab element
> **De ce:** La structura paralel, R_P = 1 − ∏(1 − Rᵢ) ≥ max Rᵢ. Relația R = ∏Rᵢ și proprietatea „mai mică decât cel mai slab element” sunt ale structurii serie.
> **Sursă:** curs 5 (structura paralel) · **Încredere:** mare

#### N64. Un sistem de stocare utilizează 6 hard-diskuri identice, fiecare cu R_HDD = 0,9. Rezultă:
- [x] în configurația RAID-0 (striping, fără redundanță), HDD-urile sunt considerate în serie, iar R ≈ 0,531
- [ ] în configurația RAID-0, HDD-urile sunt considerate în paralel, iar R ≈ 0,999999
- [x] în configurația RAID-1 (3 perechi oglindite), R = [1 − (1 − 0,9)²]³ ≈ 0,970
- [ ] în configurația RAID-1, perechile oglindite sunt în paralel între ele, iar discurile din fiecare pereche sunt în serie
> **De ce:** RAID-0: R = ∏R_HDD = 0,9⁶ = 0,5314. RAID-1: fiecare pereche oglindită este un bloc paralel, iar perechile sunt în serie: 0,99³ = 0,9703.
> **Sursă:** curs 4 (exemple RBD: RAID-0, RAID-1) · **Încredere:** mare

### 8. Fiabilitate previzională, solicitări, Arrhenius, MIL-HDBK-217

#### N65. Fiabilitatea previzională:
- [x] se determină încă din faza de proiectare a sistemului
- [ ] se determină în timpul utilizării, în condițiile reale de exploatare, pe sistemele utilizate efectiv de beneficiar
- [x] are calculele verificate ulterior prin fiabilitatea experimentală (încercări de fiabilitate pe prototip / seria zero)
- [ ] este fiabilitatea prescrisă prin tema de proiectare, în contracte și caiete de sarcini
> **De ce:** Determinarea în exploatare reală descrie fiabilitatea operațională, iar fiabilitatea prescrisă prin tema de proiectare este cea nominală. La fiabilitatea experimentală, cursul spune că „se verifică corectitudinea calculelor de la fiabilitatea previzională”.
> **Sursă:** curs 3 (tipuri de fiabilitate) · **Încredere:** mare

#### N66. Military Handbook 217 (MIL-HDBK-217) se referă la:
- [ ] încercările de fiabilitate (Reliability Testing)
- [x] predicția fiabilității echipamentelor electronice (Reliability Prediction)
- [ ] controlul statistic al calității la recepție prin atribute
- [ ] controlul statistic de tip secvențial pentru producția continuă
> **De ce:** Cursul prezintă MIL-HDBK-217 pentru Reliability Prediction și MIL-STD-781 pentru Reliability Testing. Recepția prin atribute este MIL-STD-105E, iar controlul secvențial este MIL-STD-1235C.
> **Sursă:** curs 3 (istoria fiabilității, Military Handbooks) · **Încredere:** mare

#### N67. Referitor la influența solicitărilor asupra fiabilității sistemelor electronice:
- [x] temperatura are influența majoră; conform datelor US Air Force, ea este cauza a 55 % din defectările sistemelor electronice
- [ ] vibrațiile sunt cauza principală a defectărilor (55 %), urmate de temperatură (20 %)
- [x] rata de defectare crește puternic cu temperatura joncțiunii („Junction Life Statistics”)
- [ ] praful este cauza a 19 % din defectările sistemelor electronice
> **De ce:** Cauzele defectărilor: temperatura 55 %, vibrațiile 20 %, umiditatea 19 %, praful 6 %.
> **Sursă:** curs 3 (temperatura și fiabilitatea) · **Încredere:** mare

#### N68. Analiza fiabilității unui sistem presupune determinarea fiabilității acestuia având în vedere:
- [x] fiabilitățile elementelor componente
- [x] structura (fiabilistică) a sistemului
- [ ] volumul lotului și nivelul de control Nc
- [x] solicitările (electrice, mecanice, termice etc.) la care sistemul / componentele sunt supuse în cursul funcționării
> **De ce:** Cursul enumeră trei factori: fiabilitățile elementelor, structura fiabilistică și solicitările. Volumul lotului și Nc țin de controlul statistic de recepție.
> **Sursă:** curs 5 (analiza fiabilității sistemelor) · **Încredere:** mare

#### N69. Referitor la etapele analizei fiabilității unui sistem electronic:
- [x] ordinea este: sistem → (modelare funcțională) → model funcțional → (modelare fiabilistică) → model de fiabilitate → (evaluare) → parametrii de fiabilitate ai sistemului
- [ ] modelul funcțional se obține din modelul de fiabilitate, prin evaluare de fiabilitate
- [x] datele de fiabilitate necesare evaluării provin din normative, baze de date, cataloage și încercări de fiabilitate
- [ ] datele de fiabilitate provin exclusiv din exploatarea operațională a sistemului
> **De ce:** Schema-bloc din curs merge de la sistem la modelul funcțional, apoi la modelul de fiabilitate și la parametrii de fiabilitate. Cursul enumeră 4 surse de date de fiabilitate.
> **Sursă:** curs 5 (etapele analizei fiabilității) · **Încredere:** mare

#### N70. Ipotezele uzuale de lucru în analiza fiabilității sistemelor sunt:
- [x] sisteme / componente cu două stări (bună funcționare și defectare)
- [ ] componente cu mai multe stări de defectare (scurt-circuit, întrerupere, derivă de parametru)
- [x] independența defectărilor componentelor
- [ ] defectări interdependente, evaluate prin probabilități condiționate
> **De ce:** Stările multiple și defectările interdependente sunt abordări mai realiste, dar mai sofisticate. Evaluarea probabilităților condiționate e dificilă, de aceea uzual se presupune independența.
> **Sursă:** curs 5 (ipoteze uzuale de lucru) · **Încredere:** mare

#### N71. Proiectarea reală a sistemelor electronice și de telecomunicații trebuie să aibă în vedere:
- [ ] proiectarea în cazul cel mai favorabil (best case design)
- [x] proiectarea în cazul cel mai nefavorabil (worst case design)
- [x] zonarea de mediu: climatică, seismică, hidrografică etc.
- [ ] standardul IEC 60654-1, care reglementează influențele corozive și erozive
> **De ce:** Cursul cere „worst case design” și zonare de mediu. IEC 60654-1 se referă la condițiile climatice; influențele corozive și erozive sunt în IEC 60654-4.
> **Sursă:** curs 3 (worst case design, zonare de mediu) · **Încredere:** mare

#### N72. Un etaj electronic are model de fiabilitate de tip serie și conține: 1 tranzistor cu λ = 2·10⁻⁷ h⁻¹, 4 rezistoare cu λ = 5·10⁻⁸ h⁻¹ fiecare și 3 condensatoare cu λ = 10⁻⁷ h⁻¹ fiecare (rate constante). Rezultă:
- [ ] λ_S = 3,5·10⁻⁷ h⁻¹
- [x] λ_S = 7·10⁻⁷ h⁻¹
- [x] MTBF = 1/λ_S ≈ 1,43·10⁶ h
- [ ] MTBF ≈ 1,43·10⁶ h⁻¹
> **De ce:** La serie, R_S = ∏e^(−λᵢt) = e^(−Σλᵢ·t), deci λ_S = 2·10⁻⁷ + 4·5·10⁻⁸ + 3·10⁻⁷ = 7·10⁻⁷ h⁻¹ și MTBF = 1/λ_S ≈ 1 428 571 h. Valoarea 3,5·10⁻⁷ adună fiecare tip de componentă o singură dată.
> **Sursă:** curs 5 (structura serie) + curs 3 (λ din catalog) · **Încredere:** mare

#### N73. Un echipament este format din 3 subansambluri în serie, cu ratele constante λ₁ = 10⁻⁵ h⁻¹, λ₂ = 2·10⁻⁵ h⁻¹ și λ₃ = 7·10⁻⁵ h⁻¹. Pentru o misiune de 1000 h rezultă:
- [x] R_S(1000 h) = exp(−0,1) ≈ 0,905
- [ ] R_S(1000 h) ≈ 0,968 (media fiabilităților subansamblurilor)
- [x] MTBF_S = 10⁴ h
- [ ] MTBF_S = 1/λ₁ + 1/λ₂ + 1/λ₃ ≈ 1,64·10⁵ h
> **De ce:** λ_S = Σλᵢ = 10⁻⁴ h⁻¹. R_S(1000) = e^(−10⁻⁴·1000) = e^(−0,1) = 0,9048, iar MTBF_S = 1/λ_S = 10⁴ h. MTBF-urile subansamblurilor nu se adună.
> **Sursă:** curs 5 (structura serie) · **Încredere:** mare

#### N74. Modelarea variației ratei defectărilor unei componente în funcție de temperatură și de solicitarea electrică se face cu relația λ = λ_r + (λ₀ + λ₁K + λ₂Kⁿ)·exp(−B/T). În această relație:
- [x] K este raportul dintre solicitarea electrică de lucru și solicitarea electrică maximă prescrisă
- [ ] K este constanta lui Boltzmann
- [x] B = Q_a/k, unde Q_a este energia de activare a mecanismului de defectare
- [ ] λ_r este rata de defectare cea mai sensibilă la temperatură
> **De ce:** Legea lui Arrhenius (fișa lucrării 5): λ_r = partea nesensibilă la temperatură și solicitări, λ₀ = sensibilă doar la temperatură, λ₁, λ₂ = contribuția solicitărilor electrice, K = factorul de încărcare (P_d/P_max la rezistor), B = Q_a/k, k = 1,38·10⁻²³ J/K.
> **Sursă:** lucrarea 5 (legea Arrhenius) · **Încredere:** mare

#### N75. Pentru rezistoarele cu peliculă de carbon, aproximarea log-liniară a legii Arrhenius arată că rata defectărilor:
- [x] se dublează la fiecare creștere a temperaturii mediului ambiant cu aproximativ 27,5 °C
- [ ] se înjumătățește la fiecare creștere a temperaturii cu 27,5 °C
- [ ] nu depinde de puterea disipată
- [x] crește cu pătratul factorului de încărcare K = P_d/P_max
> **De ce:** λ_R = (0,2 + 4,8·K²·2^((θ − 30)/27,5))·10⁻⁹ h⁻¹: termenul 2^((θ−30)/27,5) se dublează la +27,5 °C, iar K apare la pătrat (n = 2).
> **Sursă:** lucrarea 5 (rata defectărilor pentru rezistoare) · **Încredere:** mare

#### N76. În modelul de predicție MIL-HDBK-217 pentru rezistoare, λ_p = λ_b·π_T·π_P·π_S·π_Q·π_E [defectări/10⁶ h]:
- [x] π_E ține cont de influența mediului, alta decât temperatura (vibrații, umiditate etc.)
- [ ] π_E este factorul de temperatură
- [x] π_Q ține cont de gradul de control al fabricației și testării componentei (nivelul de calitate)
- [ ] π_S este factorul de calitate
> **De ce:** π_T = temperatură, π_P = putere, π_S = stres (solicitare electrică), π_Q = calitate, π_E = mediu. La condensatoare apar și π_C (capacitate), π_V (solicitare în tensiune), π_SR (rezistența serie); la tranzistoare π_A (aplicație) și π_R (puterea nominală).
> **Sursă:** lucrarea 5 (MIL-HDBK-217) · **Încredere:** mare

#### N77. Pentru o componentă electronică cu rata de defectare previzională λ_p = 2·10⁻⁶ h⁻¹ rezultă:
- [x] R(t) = exp(−2·10⁻⁶·t) și MTBF = 5·10⁵ h
- [ ] R(t) = 1 − exp(−2·10⁻⁶·t) și MTBF = 5·10⁵ h
- [ ] MTBF = 2·10⁻⁶ h
- [x] componenta are nivel de fiabilitate „grand public” (λ > 10⁻⁶ h⁻¹)
> **De ce:** R(t) = e^(−λ_p·t), MTBF = 1/λ_p = 1/(2·10⁻⁶) = 500 000 h; 1 − e^(−λt) este F(t). λ = 2·10⁻⁶ > 10⁻⁶ h⁻¹ → grand public.
> **Sursă:** lucrarea 5 (relațiile 10–11) + curs 3 (clase de fiabilitate) · **Încredere:** mare

#### N78. Coeficientul de corecție K_m (condițiile de utilizare a componentelor) are valoarea cea mai mare pentru:
- [ ] încăperi amenajate și laboratoare
- [ ] aparatura montată pe nave în compartimente protejate
- [ ] aparatura de bord montată pe avioane
- [x] aparatura de bord montată pe rachete moderne puternice
> **De ce:** K_m: laborator 1; instalații staționare la sol 16; nave 28; cale ferată 50; aparatură alpină 90; avioane 120; rachete 500.
> **Sursă:** lucrarea 5 (tabelul K_m) · **Încredere:** mare

#### N79. Micșorarea solicitărilor electrice ale componentelor (derating – funcționarea sub valorile nominale):
- [x] micșorează rata defectărilor și crește fiabilitatea
- [ ] crește rata defectărilor, deoarece componenta lucrează în afara punctului nominal
- [x] se face, de exemplu, prin reducerea puterii disipate a rezistorului sau a tensiunii aplicate condensatorului
- [ ] nu are efect asupra ratei de defectare prevăzute de MIL-HDBK-217
> **De ce:** π_P, π_S, π_V scad când solicitarea scade (lab 5: rezistor 0,5 → 0,25 W, λ scade cu ≈ 42 %; condensator 5 V → 0,5 V, λ scade de ≈ 370 de ori).
> **Sursă:** lucrarea 5 (punctul 5) · **Încredere:** mare

### 9. Modele bazate pe succes / insucces, AMDEC/FMEA, arbori de defectare, diagrama cauză–efect

#### N80. Referitor la modelele de fiabilitate bazate pe succes:
- [x] modelele Markov / semi-Markov și rețelele Petri sunt modele bazate pe succes (bună funcționare)
- [ ] arborii de evenimente sunt modele bazate pe insucces (defectare)
- [x] o rețea Petri este un graf orientat bipartit, ale cărui noduri sunt locuri sau tranziții, fiecare arc legând un loc și o tranziție
- [ ] într-o rețea Petri un arc poate lega direct două locuri sau două tranziții
> **De ce:** Modelele bazate pe succes sunt diagramele și grafurile de fiabilitate, modelele Markov / semi-Markov, rețelele Petri și arborii de evenimente. Cele bazate pe insucces sunt AMDEC/FMEA, arborii de defectare și diagramele cauză–efect.
> **Sursă:** curs 4–5 (clasificarea modelelor, rețele Petri) · **Încredere:** mare

#### N81. Un arbore de evenimente (event tree):
- [x] pornește de la un eveniment inițiator și urmărește consecințele acestuia, prin evenimente-pivot cu ramificații DA / NU
- [ ] pornește de la evenimentul critic (de vârf) și caută, deductiv, evenimentele primare care îl produc
- [x] atribuie fiecărei secvențe (ramuri) o probabilitate egală cu produsul probabilităților de pe ramură
- [ ] combină evenimentele primare prin porți logice ȘI / SAU
> **De ce:** Căutarea deductivă a cauzelor pornind de la evenimentul de vârf și combinarea prin porți ȘI / SAU caracterizează arborele de defectare. Exemplul din curs (baterie descărcată, P = 0,1) dă pentru succes 0,1·0,6·0,7·0,8·0,9 = 0,03024.
> **Sursă:** curs 4 (arbori de evenimente) · **Încredere:** mare

#### N82. Abordarea inversă în analiza securității și fiabilității sistemelor de mare răspundere funcțională:
- [ ] pleacă de la cauze pentru a deduce efectele
- [x] pornește de la efecte (evenimentele critice specificate apriori) pentru a căuta cauzele
- [ ] are ca metodă tipică analiza modurilor de defectare și a consecințelor acestora (AMDEC / FMEA)
- [x] are ca metodă tipică metoda arborilor de defectare
> **De ce:** Abordarea directă merge de la cauze la efecte și are ca metodă tipică AMDEC/FMEA. Abordarea inversă merge de la efecte la cauze și are ca metodă tipică arborii de defectare.
> **Sursă:** curs 6 (abordări directe și inverse) · **Încredere:** mare

#### N83. Analiza aposteriori a fiabilității / securității unui sistem:
- [x] apare, de obicei, ca urmare a unui eveniment critic, în faza de încercări a seriei zero sau în exploatare
- [ ] pornește de la evenimentele critice pentru a identifica procesele care conduc la ele și este utilă în etapa de proiectare
- [x] permite concluzii pentru îmbunătățirea proiectărilor viitoare și pentru viitoarele analize apriorice
- [ ] este identică cu abordarea directă (de la cauze la efecte)
> **De ce:** A doua variantă descrie analiza apriori. Clasificarea apriori / aposteriori este distinctă de clasificarea directă / inversă.
> **Sursă:** curs 6 (analize apriori și aposteriori) · **Încredere:** mare

#### N84. Metoda AMDEC (succesiunea etapelor din Fig. 5.4) presupune:
- [x] ca primă etapă, evidențierea cerințelor sistemului și a condițiilor limită
- [ ] ca primă etapă, construcția arborelui de defectare pornind de la evenimentul critic
- [ ] evidențierea efectelor fiecărui mod de defectare numai asupra sistemului, nu și asupra componentelor vecine
- [ ] ca ultimă etapă, enumerarea subsistemelor și a componentelor fiecărui subsistem
> **De ce:** Etapele sunt: 1 cerințe și condiții limită; 2 enumerarea subsistemelor și componentelor; 3 modurile de defectare, simptomele și metodele de detecție; 4 efectele asupra componentei, componentelor vecine, subsistemului și sistemului; 5 probabilitățile și riscurile; 6 analiza modurilor critice.
> **Sursă:** curs 6 (etapele metodei AMDEC) · **Încredere:** mare

#### N85. Conform istoricului FMEA prezentat la curs:
- [x] FMEA a fost utilizată din 1963 de NASA
- [ ] FMEA a fost standardizată în 1980 în Japonia
- [x] în 1977 FMEA a fost prezentată în industria auto (Ford)
- [ ] FMEA a început să fie utilizată în ingineria nucleară abia în 1996
> **De ce:** Istoricul din curs: 1963 NASA; 1965 aeronautică; 1975 inginerie nucleară; 1977 Ford; 1980 standardizare în Germania; 1996 dezvoltare spre FMEA de sistem.
> **Sursă:** curs 6 (The History of the FMEA) · **Încredere:** mare

#### N86. Referitor la AMDEC / FMEA – FMECA:
- [x] AMDEC este denumirea franceză: Analyse des Modes de Défaillance, de leurs Effets et de leur Criticité
- [x] FMECA (Failure Mode Effects and Criticality Analysis) = FMEA completată cu analiza criticității
- [ ] notele S, O și D se acordă fiecare pe o scară 1–10, deci RPN ∈ [1, 100]
- [ ] o notă de detecție D = 10 corespunde celei mai bune detecții a modului de defectare
> **De ce:** RPN = S·O·D ∈ [1, 1000]. D = 10 înseamnă cea mai slabă detecție (ex. „None” la controalele de detecție).
> **Sursă:** curs 6 (AMDEC / FMEA – FMECA) · **Încredere:** mare

#### N87. Pentru un mod de defectare analizat prin FMEA s-au acordat notele: severitate S = 7, ocurență O = 4, detecție D = 6 (scale 1–10). Rezultă:
- [ ] RPN = 17
- [x] RPN = 168
- [x] criticitatea, exprimată prin produsul S × O, este 28
- [ ] RPN = 42
> **De ce:** RPN = S·O·D = 7·4·6 = 168 și S × O = 28. Capcane: 17 este suma notelor, 42 este S·D.
> **Sursă:** curs 6 (RPN), curs 4 (FMECA, S × O) · **Încredere:** mare

#### N88. Simbolurile evenimentelor din arborii de defectare (Tabelul 5.3):
- [x] cercul reprezintă evenimentul defectare primară (de bază)
- [ ] pentagonul („casa”) reprezintă un eveniment condițional, aplicat unei porți logice
- [x] rombul reprezintă un eveniment care nu este dezvoltat până la cauzele sale (din lipsa informațiilor sau pentru că nu prezintă interes)
- [ ] dreptunghiul reprezintă transferul spre / de la alt arbore de defectare
> **De ce:** Pentagonul este evenimentul care e de așteptat în mod normal să apară. Evenimentul condițional este elipsa. Dreptunghiul este evenimentul rezultat din combinarea prin porți logice, iar transferul este triunghiul.
> **Sursă:** curs 6 (simboluri ale evenimentelor) · **Încredere:** mare

#### N89. Porțile logice utilizate în arborii de defectare (Tabelul 5.4):
- [x] poarta de inhibare (hexagon) produce evenimentul de ieșire (efect) din evenimentul de intrare (cauză) numai dacă este satisfăcută condiția de inhibare, figurată într-o elipsă
- [ ] poarta „ȘI cu prioritate” produce evenimentul de ieșire dacă unul și numai unul dintre evenimentele de intrare are loc
- [ ] poarta „SAU exclusiv” produce evenimentul de ieșire numai dacă au loc toate evenimentele de intrare
- [ ] poarta „SAU” cere existența tuturor evenimentelor de intrare
> **De ce:** „ȘI cu prioritate” cere ca evenimentele de intrare să aibă loc într-o ordine prestabilită. „SAU exclusiv” cere unul și numai unul dintre evenimentele de intrare. „SAU” cere cel puțin un eveniment de intrare; toate intrările sunt necesare la poarta „ȘI”.
> **Sursă:** curs 6 (simbolurile porților logice) · **Încredere:** mare

#### N90. Se consideră arborele de defectare de mai jos, cu evenimente primare independente: P(A) = 2·10⁻⁶, P(B) = 10⁻⁴, P(C) = 3·10⁻⁴, P(D) = 10⁻³. Utilizând pentru porțile SAU aproximația P(1 ∪ 2) ≅ P(1) + P(2), rezultă:
- [x] probabilitatea la ieșirea porții SAU(B, C) ≈ 4·10⁻⁴
- [ ] probabilitatea evenimentului de vârf ≈ 4·10⁻⁷
- [x] probabilitatea evenimentului de vârf ≈ 2,4·10⁻⁶
- [ ] probabilitatea evenimentului de vârf ≈ 1,4·10⁻³
> **Diagrama:** Evenimentul de vârf (TOP) este ieșirea unei porți SAU cu două intrări: evenimentul primar A (cerc) și ieșirea unei porți ȘI. Poarta ȘI are două intrări: evenimentul primar D (cerc) și ieșirea unei porți SAU cu intrările B și C (cercuri). Adică TOP = SAU(A, ȘI(SAU(B, C), D)).
> **De ce:** SAU(B, C) ≅ 10⁻⁴ + 3·10⁻⁴ = 4·10⁻⁴ (exact 3,9997·10⁻⁴). ȘI = 4·10⁻⁴·10⁻³ = 4·10⁻⁷. TOP ≅ 2·10⁻⁶ + 4·10⁻⁷ = 2,4·10⁻⁶. Capcane: 4·10⁻⁷ uită de A; 1,4·10⁻³ tratează poarta ȘI ca SAU.
> **Sursă:** curs 6 (evaluarea cantitativă a arborilor de defectare) · **Încredere:** mare

#### N91. Metoda diagramelor cauză–efect (conform Cursului 6):
- [x] diagrama CAUZĂ este, de fapt, un arbore de defectare utilizat pentru descrierea tuturor cauzelor unui eveniment nedorit (critic)
- [x] diagrama EFECT reprezintă grafic secvențele posibile de evenimente după apariția evenimentului critic și este asemănătoare ca structură arborilor de decizie
- [ ] în simbolistica diagramelor cauză–efect, hexagonul alungit definește evenimentul critic
- [ ] este un model de fiabilitate bazat pe succes (bună funcționare)
> **De ce:** În Tabelul 5.8, evenimentul critic se definește printr-un dreptunghi, iar hexagonul alungit descrie efectul secvenței de evenimente. Diagramele cauză–efect sunt modele bazate pe insucces.
> **Sursă:** curs 6 (metoda diagramelor cauză–efect) · **Încredere:** mare

#### N92. Analizele de risc – matricea de risc 5 × 5 prezentată la curs:
- [x] scorul de risc este produsul Likelihood (probabilitate, 1–5) × Consequences (severitate, 1–5), cu valori între 1 și 25
- [ ] pentru zona „Low risk” se recomandă implementarea de procese noi sau schimbarea planului de bază
- [x] pentru zona „Low risk” se recomandă monitorizarea
- [ ] nivelul 5 de severitate („Catastrophic”) corespunde situației fără răniți („no injuries”)
> **De ce:** Recomandările pe zone: High = procese noi / schimbarea planului; Med = gestionare agresivă; Low = monitorizare. Nivelul 5 Catastrophic înseamnă deces; „no injuries” este nivelul 1 Insignificant.
> **Sursă:** curs 6 (analize de risc) · **Încredere:** mare

### Anexă – detalii de curs puțin probabile (coduri de standarde, ani, personalități; sari dacă n-ai timp)

#### N93. Standardul SR ISO 45001:2018 (ex SR OHSAS 18001:2008) se referă la:
- [ ] sisteme de management al mediului – cerințe
- [ ] sisteme de management al siguranței alimentare
- [x] sisteme de management al sănătății și securității ocupaționale – cerințe
- [ ] sisteme de management al securității informației
> **De ce:** ISO 45001 (ex OHSAS 18001) = sănătate și securitate ocupațională. Mediul = ISO 14001, siguranța alimentară = ISO 22000, securitatea informației = ISO/IEC 27001.
> **Sursă:** curs 1 (standarde de certificare a SM) · **Încredere:** mare

#### N94. Standardul SR EN ISO 22000:2015:
- [x] specifică cerințele pentru un sistem de management al siguranței alimentelor, pentru organizațiile din lanțul alimentar
- [ ] este un ghid de responsabilitate socială, structurat pe 7 subiecte centrale
- [x] integrează principiile sistemului HACCP și etapele de aplicare elaborate de Comisia Codex Alimentarius
- [ ] este standardul după care se certifică sistemul de management al mediului
> **De ce:** ISO 22000 = siguranța alimentară și integrează HACCP (Hazard Analysis and Critical Control Points) și Codex Alimentarius. Ghidul de responsabilitate socială este ISO 26000; mediul este ISO 14001.
> **Sursă:** curs 1 (ISO 22000, HACCP) · **Încredere:** mare

#### N95. Standardul ISO 26000:
- [ ] este standardul după care se certifică sistemul de management al calității unei companii
- [ ] specifică cerințele pentru un sistem de management al siguranței alimentelor
- [ ] cuprinde 7 domenii de acțiune grupate pe 36 de subiecte centrale
- [x] este un ghid de responsabilitate socială, cu 36 de domenii de acțiune grupate pe 7 subiecte centrale
> **De ce:** ISO 26000 = „Guidelines for social responsibility”, cu 7 subiecte centrale și 36 de domenii de acțiune. Certificarea SMC se face după ISO 9001, siguranța alimentară este ISO 22000, iar varianta „7 domenii / 36 subiecte” inversează cifrele.
> **Sursă:** curs 1 (ISO 26000) · **Încredere:** mare

#### N96. Standardul SR EN ISO 9004:2015 este utilizat pentru:
- [ ] certificarea sistemului de management al calității unei companii
- [ ] specificarea principiilor fundamentale și a vocabularului sistemelor de management al calității
- [ ] certificarea calității produselor unei companii
- [x] niciunul dintre celelalte răspunsuri
> **De ce:** ISO 9004:2015 = „SMC – linii directoare pentru îmbunătățirea performanțelor”, care nu e printre variante. Certificarea SMC se face după ISO 9001, principiile și vocabularul sunt ISO 9000, iar ISO nu certifică produse.
> **Sursă:** curs 1 (familia ISO 9000) · **Încredere:** mare

#### N97. Standardul ISO/IEC 27002 (SR ISO/CEI 27002) este:
- [ ] o privire de ansamblu și un vocabular pentru sistemele de management al securității informației
- [x] un cod de bună practică pentru managementul securității informației
- [ ] standardul de cerințe după care se certifică sistemul de management al securității informației
- [ ] niciunul dintre celelalte răspunsuri
> **De ce:** În familia SMSI: 27000 = privire de ansamblu și vocabular; 27001 = cerințe (certificare); 27002 = cod de bună practică.
> **Sursă:** curs 1 (familia ISO/IEC 27000) · **Încredere:** mare

#### N98. Care dintre următoarele asocieri personalitate – contribuție sunt corecte (conform cursului)?
- [x] Walter Shewhart – creatorul calității moderne (1924); fișe de control al calității pe fluxul de fabricație
- [ ] Philip Crosby – controlul total al calității (Total Quality Control – TQC)
- [x] Joseph M. Juran – calitician american de origine română; trilogia: planificarea – controlul – îmbunătățirea calității
- [ ] Armand Feigenbaum – diagrama cauză–efect („os de pește”)
> **De ce:** Crosby = conceptul „Zero defecte”; TQC = Feigenbaum; diagrama „fishbone” = Ishikawa.
> **Sursă:** curs 2 (personalități ale calității) · **Încredere:** mare

#### N99. Conform tabelului „Notable approaches to quality control” prezentat la curs:
- [x] Six Sigma (1986) a fost originat de Motorola
- [ ] Total Quality Management (TQM, 1985) a fost originat de Motorola
- [x] Total Quality Control (TQC, 1956) a fost popularizat de Armand V. Feigenbaum
- [ ] Statistical Quality Control (SQC) a apărut în anii 1980, ca TQC „în stil japonez”
> **De ce:** TQM (1985) provine din Departamentul Apărării al SUA (DoD). SQC datează din anii 1940, iar TQC „în stil japonez” este CWQC (1968).
> **Sursă:** curs 2 (abordări ale controlului calității) · **Încredere:** mare

#### N100. Conform modelului „Cost of Quality” prezentat la curs, costul calității bune (Cost of Good Quality) cuprinde:
- [ ] costurile defectărilor externe (retururi, garanție, pierderea clienților)
- [x] costurile de prevenire (ex. FMEA, FTA, instruire)
- [x] costurile de evaluare (inspecție la intrare, pe flux și finală, calibrare, audit)
- [ ] costurile defectărilor interne (rebuturi, reprelucrare, retestare)
> **De ce:** Cost of Good Quality = Prevention + Appraisal. Defectările interne și externe formează Cost of Poor Quality (costul non-calității).
> **Sursă:** curs 1 (costurile calității) · **Încredere:** mare

#### N101. Referitor la istoria fiabilității:
- [x] termenul „reliability” a fost introdus în 1816 de poetul Samuel T. Coleridge
- [ ] primele cercetări sistematice de fiabilitate au avut loc în timpul Primului Război Mondial
- [x] raportul AGREE din 1957 („Reliability Factors for Ground Electronic Equipment”) este considerat data de naștere a „Ingineriei fiabilității”
- [ ] cercetările de fiabilitate din domeniul grand public le-au precedat pe cele din domeniul militar
> **De ce:** Primele cercetări sistematice au avut loc în al II-lea Război Mondial. Cronologia pe domenii: militar înainte de 1960, profesional după 1960, grand public după 1965.
> **Sursă:** curs 3 (istoria fiabilității) · **Încredere:** mare

#### N102. Car Reliability Index (indicator complex al siguranței în funcționare, util beneficiarilor):
- [ ] cu cât scorul este mai mare, cu atât mașina este mai fiabilă
- [x] cu cât scorul este mai mare, cu atât mașina este mai proastă
- [ ] se calculează exclusiv pe baza numărului de defectări din primul an
- [ ] ia în considerare numai costul de achiziție al vehiculului
> **De ce:** Indexul combină numărul de defectări, costul reparației, timpul mediu în afara drumului, vârsta și kilometrajul mediu. La acest index, un scor mic înseamnă o mașină bună (ex. Honda Jazz 7), iar un scor mare una slabă (ex. Audi RS6 1137). Este un indicator complex, care ține cont de fiabilitate și de mentenabilitate.
> **Sursă:** curs 3 (indicatori complecși – Car Reliability Index) · **Încredere:** mare

---

## 7. Laboratoarele (ce a făcut Traian) și colocviul de laborator

Colocviul = discuție individuală pe baza referatelor (scris de mână + Excel). Valorile de mai jos sunt cele din referatele lui.

- **L1 – Control statistic de recepție (MIL-STD-105E):** N = 5000 → litera de cod **L** (nivel II, normal). Planuri: AQL 0,15 % → săgeată în jos,
  planul M: simplu 315/1/2, dublu 200 (0/2; 1/2), multiplu 80; AQL 0,65 % → simplu 200/3/4, dublu 125 (1/4; 4/5), multiplu 7×50
  (#3, 0/3, 1/4, 2/5, 3/6, 4/6, 6/7); AQL 2,5 % → 200/10/11; AQL 10 % → săgeată în sus, planul K: 125/21/22. Multiplu la d = 0: acceptare la
  pasul 2 (minimul de pași, la pasul 1 „#”). N = 20000 (M), AQL 1 %: normal 315/7/8, sever 315/5/6. Curbe OC calculate cu Poisson
  (ex. n = 200, A = 3: P_a = 0,95 la p = 0,683 %). Produs pentru defecte: monitor.
- **L2 – Estimare neparametrică:** n = 1000 tranzistoare, din 100 în 100 h până la 3000 h (575 defectate). ẑ are formă de cadă de baie
  (scade până la ~500 h, ~2·10⁻⁴ h⁻¹ între 500 și 2400 h, crește după 2500 h). t̂₀,₁ ≈ 231 h (interpolare), t̂₀,₅ ≈ 2780 h, t̂₀,₉ nu se poate;
  R̂(500, 1500) = 0,685/0,833 = 0,822; m̂, D̂, σ̂ nu se pot estima (trunchiată). Problema: n = 200, 1000 h, defectări 5, 7, 3, 2, 3, 4:
  F̂(200) = 0,06; R̂(600) = 0,915; F̂(1500) nu; f̄(200,400) = 7,5·10⁻⁵ h⁻¹; z̄(100,600) = 1,23·10⁻⁴ h⁻¹; z̄(200,600) = 6,65·10⁻⁵ h⁻¹;
  m̂, σ̂ nu; t̂₀,₀₅ ≈ 171 h; t̂₀,₁ = 800 h; t̂₀,₂ nu.
- **L3 – Estimare parametrică:** 24 de fotodiode (încercare exhaustivă), hârtii probabilistice exponențială / Weibull / normală, F̂ = i/25,
  testul K-S în aplicația EMI. Exponențiala respinsă (acceptată doar la 0,995), normala respinsă la 0,01, **Weibull acceptată la toate** →
  se adoptă Weibull: **β = 2,974, α = 1,953·10⁸, η ≈ 613 h**. λ = 0,001821 h⁻¹; normală μ = 549 h, σ = 205,08 h.
- **L4 – Modele structurale:** serie 1000 × 10⁻⁵: R(50) = e^(−0,5) = 0,6065, m = 100 h; paralel λ₁ = 3·10⁻⁵, λ₂ = 5·10⁻⁵: R(1000) = 0,9986,
  m_p = 40833 h vs m_s = 12500 h; mixt R = 0,98 → R_sis = 0,9987; puntea (Bayes, legături AB, CD, AED, CEB; tăieturi AC, BD, AED, CEB);
  rețea inel R = 0,7720 (legături E, ABCD), mesh R = 0,9814 (16 legături), F_inel/F_mesh ≈ 12,3.
- **L5 – Solicitări și mediu (MIL-HDBK-217, sqconline):** sistem de 4 R, 3 C, 1 T → model **serie**, λ_S = Σλᵢ. λ_p (10⁻⁶ h⁻¹):
  rezistor 0,000329 / 0,009279 / 0,005785, condensator 0,045481 / 1,654289 / 1,683068 (laborator 20 °C / aerian 40 °C / naval 60 °C).
  R(t) = e^(−λ_p t) pe 0…1000 h. Scăderea temperaturii și calitatea mai bună (R → S, ~×3,3) scad λ; derating: rezistor 0,5 → 0,25 W
  (−42 %), condensator 5 V → 0,5 V (de ~370 de ori mai mic).

### Întrebări probabile la colocviu (cu răspunsuri)

### Lucrarea 1 – Controlul statistic de recepție (MIL-STD-105E)
- **Ce este controlul statistic de recepție și de ce se face prin sondaj?** Decizia de acceptare / respingere a unui lot pe baza unui eșantion aleator de n produse. Controlul 100% e scump, lent și imposibil la încercări distructive; sondajul e un test de ipoteze statistice: H1 p ≤ p0 (accept), H2 p > p0 (resping).
- **Ce este caracteristica operativă? Arată pe graficul tău AQL, LQ, α, β.** Pacc(p) = probabilitatea de ACCEPTARE a lotului în funcție de proporția de defecte. AQL = p la care Pacc = 1 − α; LQ = p la care Pacc = β; p0: Pacc = 0,5. α = riscul furnizorului (lot bun respins), β = riscul beneficiarului (lot slab acceptat). La controlul 100% curba e o treaptă în p0.
- **Cum ai ales planul? (N = 5000)** N = 5000 și nivel II → litera de cod L (tabelul I) → din tabelul II-A pentru AQL: n, A, R. Ex. AQL 0,65%: n = 200, A = 3, R = 4.
- **Ce înseamnă săgețile din tabel? Dar # la sondajul multiplu?** Săgeata = se folosește primul plan de sub / de deasupra săgeții, cu volumul de eșantion al acelui plan (de aceea la AQL 0,15% n = 315, la AQL 10% n = 125). # = acceptarea nu e permisă la acel pas (doar continuare sau respingere).
- **De ce la ultimul pas (dublu / multiplu) R = A + 1?** Ca să se ia obligatoriu o decizie: orice număr de defecte este fie ≤ A (accept), fie ≥ R (resping).
- **Ce sunt nivelurile de control? Ce efect au?** 3 generale (I, II, III; uzual II) și 4 speciale (S-1…S-4). Nivel mai mare → n mai mare → curbă OC mai abruptă → riscuri α, β mai mici, cost mai mare.
- **Normal, sever, redus – când se trece de la unul la altul?** Normal → sever: 2 din 5 loturi consecutive respinse la prima prezentare. Sever → normal: 5 loturi consecutive acceptate. Normal → redus: niciun lot respins și numărul total de defecte din ultimele 10 loturi sub limita din tabelul VIII. La sever (pct. 4: 7/8 → 5/6) A și R scad, n rămâne.
- **De ce curbele pentru AQL mic sunt mai la stânga?** Planurile pentru AQL mic acceptă puține defecte (A mic), deci probabilitatea de acceptare scade deja la proporții mici de defecte.
- **Simplu, dublu sau multiplu – când?** Aceeași protecție (aceeași OC). Pentru loturi foarte bune sau foarte slabe dublul / multiplul decid repede (n mediu mai mic); pentru calitate intermediară simplul e mai avantajos și mai ușor de aplicat.
- **Exemple de defecte critice / majore / minore la produsul tău (monitor).** Critic: carcasă sub tensiune (pericol). Major: nu afișează imagine. Minor A: 1–2 pixeli morți. Minor B: zgârietură pe carcasă.

### Lucrarea 2 – Indicatori de fiabilitate, metoda neparametrică
- **Când se folosește metoda neparametrică? Care e dezavantajul ei?** Când nu se cunoaște / nu se poate identifica legea de distribuție. Simplă, dar valorile nu se pot extrapola în afara duratei încercării.
- **Scrie F̂, R̂, f̂, ẑ și explică diferența dintre f̂ și ẑ.** F̂ = r/n, R̂ = (n − r)/n, f̂(t,t+Δt) = Δr/(n·Δt), ẑ(t,t+Δt) = Δr/(n(t)·Δt) = f̂/R̂(t). f̂ raportează la numărul inițial n, ẑ la produsele încă bune la începutul intervalului n(t) (rata „condiționată”). Unități: h⁻¹.
- **De ce f și z se estimează doar pe intervale?** Din date se cunoaște doar numărul de defecte pe interval, deci se obțin valori medii, considerate constante pe intervale mici, nu valori instantanee.
- **Interpretează graficul z(t).** „Cada de baie”: rata scade la început (defectări timpurii / de rodaj, până la ~500 h), e aproape constantă ~2·10⁻⁴ h⁻¹ (defectări aleatoare, viața utilă) și crește la sfârșit (uzură, după ~2500 h).
- **Ce este cuantila t_α? Cum ai calculat t₀,₁?** Momentul până la care s-au defectat n·α produse (F̂(t_α) = α) = perioada de garanție. t₀,₁: 100 de defecte, între 200 h (90) și 300 h (122) → interpolare ≈ 231 h. t₀,₉ nu se poate (s-au defectat doar 575).
- **Ce înseamnă R̂(500, 1500) = 0,822?** Fiabilitatea pe interval (condiționată): probabilitatea ca un tranzistor care funcționa la 500 h să funcționeze și la 1500 h = R̂(1500)/R̂(500).
- **De ce nu ai calculat m̂, D̂, σ̂?** Încercarea e trunchiată: la 3000 h funcționau încă 425 din 1000. Formula m̂ = Σtᵢ/n cere momentele tuturor celor n defectări. Se poate da doar o margine inferioară (m > ~2078 h). La fel la problemă (176 din 200 încă bune).
- **Ce e o încercare trunchiată, fără înlocuire, exhaustivă?** Trunchiată = oprită la un timp fixat (sau la un număr fixat de defecte), înainte să se defecteze toate. Fără înlocuire = produsele defecte nu se înlocuiesc (r ≤ n). Exhaustivă = continuă până se defectează toate (lucrarea 3).
- **Estimație punctuală vs. interval de încredere?** Punctuală = o singură valoare. Interval de încredere = limite care conțin valoarea adevărată cu probabilitatea 1 − α (nivel de încredere); bilateral sau unilateral.
- **Când se folosește R̂ = (n − r + 1)/(n + 1)?** Când ultima din cele r defectări coincide chiar cu momentul t.

### Lucrarea 3 – Metode parametrice, hârtii probabilistice, Kolmogorov–Smirnov
- **Care sunt etapele estimării parametrice?** a) identificarea legii de distribuție (test de concordanță); b) estimarea parametrilor; c) calculul indicatorilor (se pot extrapola).
- **Ce este o hârtie probabilistică? De ce F̂ = i/(n+1)?** Grafic cu scările transformate astfel încât funcția de repartiție a legii testate să devină dreaptă (Weibull: ln t și ln ln(1/(1−F))). i/(n+1) e estimația lui F la momentul celei de-a i-a defectări (nu ajunge la 1 pentru ultima defectare, care nu se poate pune pe hârtie).
- **În ce constă testul Kolmogorov–Smirnov?** Ipoteza H0 (legea presupusă) vs H1. Se calculează ecartul maxim e_max dintre F̂ din date și F a legii; se compară cu e0(n, α): e_max ≤ e0 → accept, altfel resping. Eroare de ordinul I: resping H0 adevărată (α); ordinul II: accept H0 falsă (β, testul nu-l precizează).
- **De ce ai ales Weibull?** Singura acceptată la toate riscurile și cu ecartul cel mai mic (0,089); exponențiala e respinsă (ecart 0,325), normala respinsă la 0,01.
- **Ce înseamnă β ≈ 3 și η ≈ 613 h?** β = parametru de formă: β < 1 rată descrescătoare (rodaj), β = 1 exponențială (rată constantă), β > 1 rată crescătoare (uzură); β ≈ 3,5 seamănă cu normala. η = parametru de scară = timpul la care F = 63,2%. În forma din lucrare R(t) = e^(−t^β/α), α = η^β.
- **Cum citești β și η pe hârtia Weibull?** η: unde dreapta taie linia de 63,2%. β: panta dreptei (pe hârtia ReliaSoft – paralela prin punctul de pe linia η până la scara β).
- **De ce în aplicație exponențiala e acceptată la 0,995?** Pentru valoarea 0,995 banda verde din aplicație (F̂ ± limita) e foarte largă, deci aproape orice lege încape în ea; la 0,01, 0,2 și 0,5 banda e îngustă și exponențiala iese din ea.
- **Ce metodă folosești dacă ai doar număr de defecte pe intervale Δt?** Metoda neparametrică (lucrarea 2): se obțin 4 indicatori, F, R (la capete) și f, z (medii pe intervale).
- **Parametrii exponențial / normal din aplicație?** Exponențial λ = 0,001821 h⁻¹ (m = 1/λ ≈ 549 h). Normal μ = 549 h, σ = 205,08 h. Weibull β = 2,974, α = 1,953·10⁸.

### Lucrarea 4 – Modele structurale de fiabilitate
- **Ce este modelul structural de fiabilitate?** Graful stărilor de succes: noduri = componente în bună funcționare, arce = legături logice; sistemul merge dacă există o cale de la intrare la ieșire.
- **Serie vs paralel: formule și media timpului de funcționare.** Serie: Rs = ΠRi; cu λ constante λs = Σλi, ms = 1/Σλi (ex. 1: 1000 × 10⁻⁵ → ms = 100 h, Rs(50) = 0,607). Paralel: Rs = 1 − Π(1 − Ri); la două componente mp = 1/λ1 + 1/λ2 − 1/(λ1+λ2) = 40833 h față de 12500 h serie.
- **Rezervă caldă vs rece?** Caldă: rezervele funcționează și sunt solicitate ca principala, preiau instantaneu (modelul paralel). Rece: așteaptă oprite, e nevoie de sesizarea defectului și comutare (se modelează separat).
- **Ce este k din n?** Sistemul merge dacă funcționează cel puțin k din n componente; k = n → serie, k = 1 → paralel.
- **Cum ai rezolvat puntea (ex. 4)?** Formula probabilității totale cu E element cheie: Rs = RE·P(S/E) + (1 − RE)·P(S/Ē); E bun → (A∥C)(B∥D); E defect → (A–B) ∥ (C–D).
- **Definește legătura și tăietura minimală. Dă exemple la punte.** Legătură = elemente a căror funcționare asigură funcționarea sistemului; minimală = fără submulțime cu aceeași proprietate (AB, CD, AED, CEB). Tăietură = elemente a căror defectare defectează sistemul; minimală idem (AC, BD, AED, CEB).
- **Altă metodă pentru sisteme nedecompozabile?** Transfigurarea triunghi–stea (aproximativă, pentru elemente foarte fiabile), enumerarea stărilor, metoda legăturilor / tăieturilor minimale.
- **De ce rețeaua mesh e mai fiabilă decât inelul?** Are 16 legături minimale între 1 și 5 (inelul doar 2: E și ABCD): F scade de la 0,228 la 0,0186 (de ~12 ori), cu prețul a 10 elemente în loc de 5.
- **Clasificarea modelelor de fiabilitate (criterii).** Dependență între componente; formalism (ansambluri minimale / procese stochastice); comportament exponențial sau nu; coerență; defectări simultane sau nu; caracter aleator.

### Lucrarea 5 – Influența solicitărilor și a mediului asupra ratei defectărilor
- **Ce model structural ai folosit și de ce?** Serie: defectarea oricărei componente defectează sistemul; λs = Σλi = 4λR + 3λC + λT, R(t) = e^(−λs t), MTBF = 1/λs.
- **Ce spune legea lui Arrhenius?** λ = λr + (λ0 + λ1K + λ2Kⁿ)·exp(−B/T), B = Qa/k: rata crește exponențial cu temperatura și cu solicitarea electrică K. La rezistoare se aproximează: λ se dublează la fiecare +27,5 °C.
- **Formula MIL-HDBK-217 pentru rezistor și ce înseamnă factorii π.** λp = λb·πT·πP·πS·πQ·πE [defectări/10⁶ h]: λb rata de bază; πT temperatură; πP putere; πS stres electric; πQ calitate; πE mediu.
- **Ce medii ai ales pe sqconline?** GB (Ground, Benign) – laborator; AIF (Airborne, Inhabited, Fighter) – aerian; NS (Naval, Sheltered) – naval.
- **Cum influențează mediul și temperatura?** Mediul are efectul cel mai mare (condensator: ×36 din laborator în aerian). Scăderea temperaturii (aerian 40 → 30 °C) și calitatea mai bună (R → S, ~×3,3) scad λ.
- **Ce este derating-ul? Ce a arătat punctul 5?** Folosirea componentelor sub valorile nominale. Rezistor 0,5 → 0,25 W: λ scade cu 42%. Condensator 5 V aplicați pe 1 V nominal (suprasolicitare, πV ≈ 580) → 0,5 V: λ scade de ~370 de ori.
- **De ce graficele R(t) arată ca niște drepte?** λp·t e foarte mic (sub 0,002 la 1000 h), deci e^(−λt) ≈ 1 − λt; axa verticală trebuie mărită mult (nu pornește de la 0).
- **RDF 2000 (bonus): din ce e format λ?** λ = λdie (temperatura joncțiunii) + λpackage (ciclurile termice: n, ΔT) + λoverstress (supratensiuni, EOS), în FIT = 10⁻⁹ h⁻¹, pe baza profilului de misiune.
