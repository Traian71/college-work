# Banca de grile B (din `grile_B.txt`), CAF, Lucrare de verificare finală, 18 ian. 2021

## Rezumat

- **Încercări văzute:** 6 complete (A1–A6, câte 20 de întrebări). La sfârșitul fișierului mai apare antetul unei a 7-a încercări (A7 = attempt 299240, cmid 167697), dar fără nicio întrebare: conținutul ei continuă în `grile_C.txt`.
- **Întrebări distincte:** 33, grupate pe 7 teme. Variantele numerice sau de formulare apar ca întrebări separate, în același grup.
- **Întrebări cu răspuns nesigur:**
  - **Q4** (tăieturi minimale): diagrama și textul variantelor lipsesc. Se știe doar că sunt exact 2 variante corecte. Pe baza OCR-ului, cel mai probabil sunt „LNOP” și „DFR”. Încredere mică.
  - **Q12** (n = 100, varianta „Se pot calcula”): cheia Moodle nu respectă calculul strict. Răspunsul probabil, obținut prin eliminare, este f(100,400) = 15·10⁻⁴ h⁻¹. Încredere mică.
  - **Q24** (ISO 9000): răspunsul „niciunul dintre celelalte răspunsuri” e dedus prin eliminare. Nu există nicio încercare notată Correct. Încredere medie.
  - **Q23** (securitate vs. siguranță în funcționare): „sunt concepte diferite” + „securitatea este componenta dinamică a siguranței în funcționare”. Deducție din grile_C (✓ pe „diferite”, dar Incorrect) și din această bancă (✗ pe varianta inversă). Încredere medie.
  - **Q33** (TV, lipsa imaginii): în fișierul B se vede doar că varianta „major [0,4…1,5 %]” e greșită. Răspunsul „defect critic [0,1…0,4 %]” vine din grile_A și grile_C și contrazice intuiția. Încredere medie spre mare.
  - **Q11** (n = 100, varianta „Rezultă”): Moodle acceptă f(100,200) + f(200,400), confirmat de 3 ori cu 3/3. Calculul strict dă însă f(200,400) = 7,5·10⁻⁴, nu 15·10⁻⁴. La examen bifați ce acceptă Moodle.
  - **Q9** (σ): ordinea exponenților din variante nu se poate reconstitui. Răspunsul σ = 10³ ore este sigur din teorie.

### Legenda încercărilor

| Cod | attempt | cmid | Notă | Pagini PDF | Tip OCR |
|---|---|---|---|---|---|
| A1 | 299229 | 167676 | 25/40 | 46–53 | OCR pe imagine; bifele apar ca „v”, „Vv”, „x”, „<”, „~”, „4” |
| A2 | 299166 | 167676 | 31/40 | 53–60 | OCR pe imagine (bife rare) |
| A3 | 299173 | **167697** | 24/40 | 60–68 | text PDF; icoane ✓/✗ |
| A4 | 299176 | 167676 | 33/40 | 68–75 | text PDF; icoane ✓/✗ |
| A5 | 299160 | 167676 | 35/40 | 75–82 | text PDF; icoane ✓/✗ |
| A6 | 299184 | 167676 | 33/40 | 82–89 | text PDF; icoane ✓/✗ |
| A7 | 299240 | 167697 | – | 89 | doar antetul (continuă în grile_C) |

Am verificat, pentru fiecare încercare, că suma punctelor pe întrebările Correct dă exact nota afișată. Asocierea dintre antete și textele întrebărilor este deci corectă. Există două seturi de subiecte: cmid 167676 (A1, A2, A4, A5, A6) și cmid 167697 (A3), cu o parte din întrebări diferite.

### Cum se interpretează dovezile (important)

- În paginile cu text PDF (A3–A6), caracterele Unicode private U+F00C și U+F00D sunt icoanele Moodle. **✓ (U+F00C)** înseamnă că varianta bifată e în cheie. **✗ (U+F00D)** înseamnă că varianta bifată NU e în cheie. Icoana apare imediat **după** varianta la care se referă.
- **Notarea este „totul sau nimic”.** În cele 120 de întrebări nu există nicio stare „Partially correct”. Exemplu: la A6 Q15 s-a bifat doar „acceptare” (cu ✓), deși cheia are 2 variante, și s-a obținut Incorrect 0/2. Consecințe:
  - o întrebare marcată Correct înseamnă că varianta bifată e exact cheia;
  - un ✓ pe o întrebare marcată Incorrect înseamnă că în cheie mai există și alte variante.
- În OCR-ul pe imagine (A1, A2), semnele „v”, „Vv”, „x”, „~”, „4” stau de regulă **după** variantă. Semnul „<” a apărut **înaintea** variantei bifate în ambele cazuri verificabile (A1 Q13 și A2 Q2).
- Am consultat punctual și `grile_A.txt`, `grile_C.txt` și `grile_D.txt`, fără să le modific, doar pentru a confirma Q3, Q12, Q20, Q23, Q30 și Q33. Acolo unde am folosit aceste dovezi, scrie explicit în fișa întrebării.

---

## Grupul 1: Diagrame de fiabilitate și modele structurale

### Q1. Se consideră diagrama de fiabilitate de mai jos, unde R_A = … = R_E = 0,8. Pentru sistemul considerat rezultă funcția de fiabilitate:
- **Apariții:** A1 Q1 Correct 3/3; A2 Q15 Correct 3/3; A4 Q11 Correct 3/3; A5 Q4 Correct 3/3; A6 Q17 Correct 3/3.
- **Figură:** diagramă lipsă. Din resturile OCR („IN – A”, „E – OUT”, B sus, C și D jos) se deduce structura **A – [B ∥ (C–D)] – E**: A și E în serie, iar între ele B în paralel cu ramura serie C–D. Această structură reproduce exact valoarea cheii.
- **Variante:**
  - R_S = 0,394
  - R_S = 0,494
  - R_S = 0,594
  - R_S = 0,694
- **Răspuns corect:** **R_S = 0,594**
- **Dovada:** ✓ pe 0,594 în A4, A5 și A6 (toate Correct 3/3). În A1 apare „v” după 0,594 (Correct). Calcul: R_S = R_A·R_E·[1 − (1−R_B)(1−R_C·R_D)] = 0,64·(1 − 0,2·0,36) = 0,64·0,928 = 0,59392 ≈ 0,594. Calculul și Moodle concordă.
- **Încredere:** mare

### Q2. Se consideră diagrama de fiabilitate de mai jos, unde R_A = … = R_E = 0,8. Pentru sistemul considerat rezultă funcția de nonfiabilitate:
- **Apariții:** A3 Q8 Correct 3/3.
- **Figură:** aceeași diagramă ca la Q1 (A – [B ∥ (C–D)] – E).
- **Variante:**
  - F = 0,306
  - F = 0,406
  - F = 0,506
  - F = 0,606
- **Răspuns corect:** **F = 0,406**
- **Dovada:** ✓ pe F = 0,406 (Correct 3/3). Calcul: F = 1 − 0,594 = 0,406. Calculul și Moodle concordă.
- **Încredere:** mare

### Q3. Modelul structural de fiabilitate alăturat reprezintă:
- **Apariții:** A1 Q3 Incorrect 0/1; A2 Q5 Incorrect 0/1; A3 Q7 Incorrect 0/1; A4 Q9 Incorrect 0/1; A5 Q10 Incorrect 0/1; A6 Q7 Incorrect 0/1. În toate cele 6 s-a bifat doar Bayes.
- **Figură:** diagramă lipsă. Este o structură în **punte** cu 5 elemente R_a … R_e între In și Out, deci nedecompozabilă.
- **Variante:**
  - schema unui circuit electric (R_i = rezistențe) – poate fi soluționată pe baza legii lui Ohm
  - diagrama de fiabilitate a unui subsistem nedecompozabil – poate fi soluționată utilizând teorema probabilității totale (Bayes)
  - diagrama de fiabilitate a unui subsistem nedecompozabil – poate fi soluționată utilizând transfigurările triunghi–stea
  - diagrama de fiabilitate a unui subsistem nedecompozabil – poate fi soluționată utilizând teorema Kolmogorov–Smirnov
- **Răspuns corect:** **Bayes (probabilitatea totală) + transfigurările triunghi–stea** (ambele)
- **Dovada:** în A3–A6, Bayes are ✓, dar întrebarea e Incorrect 0/1. Cu notare „totul sau nimic”, asta înseamnă că în cheie mai există o variantă. Prin teorie și eliminare, aceasta este triunghi–stea: Kolmogorov–Smirnov e un test statistic de concordanță, iar legea lui Ohm nu are legătură. Confirmare: `grile_A.txt` are o încercare Correct 1/1 cu Bayes și triunghi–stea bifate.
- **Încredere:** mare

### Q4. Pentru diagrama de fiabilitate de mai jos sunt tăieturi minimale următoarele combinații:
- **Apariții:** A1 Q11 Correct 2/2; A2 Q18 Correct 2/2; A4 Q7 Correct 2/2; A5 Q9 Correct 2/2; A6 Q9 Correct 2/2.
- **Figură:** diagramă lipsă. Este o rețea mare, cu litere până la cel puțin R. În paginile cu text PDF variantele erau și ele imagini, deci textul lor lipsește complet.
- **Variante (doar OCR din A1, parțial ilizibil):**
  - „FATAD” (ilizibil, combinație de litere)
  - LNOP
  - DFR
  - BCD
- **Răspuns corect:** **exact 2 variante.** Cel mai probabil sunt **LNOP și DFR**.
- **Dovada:** în A4, A5 și A6 apar exact două ✓ și starea Correct, deci cheia are 2 variante. În A1 (Correct), semnul „<” stă între „FATAD” și „LNOP”, iar „<” precede de regulă varianta bifată, deci indică LNOP. Semnul „~” stă după „DFR”, iar „~” urmează de regulă varianta bifată, deci indică DFR. Nu pot verifica prin calcul fără diagramă.
- **Încredere:** mică (diagrama și variantele lipsesc; poziția semnelor OCR este doar euristică)

### Q5. Pentru diagrama de fiabilitate de mai jos sunt legături minimale următoarele combinații:
- **Apariții:** A3 Q11 Correct 2/2.
- **Figură:** diagramă lipsă. Este o rețea cu blocurile A…O.
- **Variante:**
  - ACFGM
  - ABGO
  - ADEJKL
  - ABGFHIL
- **Răspuns corect:** **ABGO + ADEJKL**
- **Dovada:** ✓ pe ABGO și ✓ pe ADEJKL, Correct 2/2 („totul sau nimic”, deci exact cheia). Aceeași pereche apare bifată și în grile_A.
- **Încredere:** mare

---

## Grupul 2: Indicatori calculați din R(t) / f(t) (lege exponențială)

### Q6. Pentru o componentă electronică se cunoaște R(t) = 3·exp(−λt) − 3·exp(−2λt) + exp(−3λt). Pe această bază se poate calcula:
- **Apariții:** A1 Q6 Correct 3/3; A2 Q9 Correct 3/3; A3 Q20 Correct 3/3; A4 Q4 Correct 3/3; A5 Q19 Correct 3/3; A6 Q1 Correct 3/3.
- **Variante:**
  - media timpului de bună funcționare: m = 9/(6λ)
  - dispersia timpului de bună funcționare: D = 16/(6λ)
  - media timpului de bună funcționare: m = 11/(6λ)
  - media timpului de bună funcționare: m = 15/(6λ)
- **Răspuns corect:** **m = 11/(6λ)** (doar aceasta)
- **Dovada:** ✓ pe 11/(6λ) în A3–A6 (Correct). Calcul: R(t) = 1 − (1 − e^(−λt))³, adică 3 elemente identice în paralel. m = ∫R dt = 3/λ − 3/(2λ) + 1/(3λ) = (18 − 9 + 2)/(6λ) = 11/(6λ). Dispersia reală: E[T²] = 2∫t·R dt = 85/(18λ²), deci D = 85/(18λ²) − 121/(36λ²) = **49/(36λ²)**. Varianta D = 16/(6λ) e greșită, inclusiv ca unitate de măsură. Calculul și Moodle concordă.
- **Încredere:** mare

### Q7. Pentru o componentă electronică se cunoaște f(t) = c₁λ₁·exp(−λ₁t) + c₂λ₂·exp(−λ₂t). Pe această bază se poate calcula (varianta cu m și D):
- **Apariții:** A1 Q15 Incorrect 0/3 (fără bife vizibile); A2 Q8 Correct 3/3; A4 Q14 Correct 3/3; A5 Q5 Correct 3/3; A6 Q16 Correct 3/3.
- **Variante:**
  - media timpului de bună funcționare: m = c₁/λ₁ + c₂/λ₂
  - dispersia timpului de bună funcționare: D = c₁/λ₁ + c₂/λ₂
  - media timpului de bună funcționare: m = λ₁/c₁ + λ₂/c₂
  - media timpului de bună funcționare: m = λ₁/(2c₁) + λ₂/(2c₂)
- **Răspuns corect:** **m = c₁/λ₁ + c₂/λ₂** (doar aceasta)
- **Dovada:** ✓ pe m = c₁/λ₁ + c₂/λ₂ în A4, A5 și A6 (Correct 3/3). Calcul: m = ∫t·f dt = c₁/λ₁ + c₂/λ₂. Dispersia reală este D = 2(c₁/λ₁² + c₂/λ₂²) − m², deci varianta cu D e greșită. Calculul și Moodle concordă.
- **Încredere:** mare

### Q8. Pentru o componentă electronică se cunoaște f(t) = c₁λ₁·exp(−λ₁t) + c₂λ₂·exp(−λ₂t). Pe această bază se poate calcula (varianta cu R și F):
- **Apariții:** A3 Q2 Correct 3/3.
- **Variante:**
  - funcția de fiabilitate: R(t) = (c₁ + c₂)·exp(−λ₁t) + (c₁ + c₂)·exp(−λ₂t)
  - funcția de fiabilitate: R(t) = c₁·exp(−λ₁t) + c₂·exp(−λ₂t)
  - funcția de repartiție a timpului de funcționare: F(t) = c₁·exp(−λ₁t) + c₂·exp(−λ₂t)
  - funcția de repartiție a timpului de funcționare: F(t) = c₁·exp(−λ₁t) − c₂·exp(−λ₂t)
- **Răspuns corect:** **R(t) = c₁·exp(−λ₁t) + c₂·exp(−λ₂t)** (doar aceasta)
- **Dovada:** ✓ pe această variantă, Correct 3/3. Calcul: R(t) = ∫ₜ^∞ f(u) du = c₁e^(−λ₁t) + c₂e^(−λ₂t), cu c₁ + c₂ = 1. F = 1 − R, deci ambele variante pentru F sunt greșite. Calculul și Moodle concordă.
- **Încredere:** mare

### Q9. Dacă pentru o componentă – având legea uzuală de distribuție pentru componente electronice – media timpului de bună funcționare este de 10³ ore, abaterea medie pătratică a timpului de funcționare este:
- **Apariții:** A3 Q9 Correct 2/2 (✓ pe a 3-a variantă afișată).
- **Variante:** patru variante de forma „10^k ore”. Exponenții extrași din textul PDF sunt 6, 3 și −6; al patrulea s-a pierdut. Variantele sunt deci 10³ ore, 10⁶ ore, 10⁻⁶ ore și încă una necunoscută.
- **Răspuns corect:** **10³ ore** (σ = m)
- **Dovada:** legea uzuală este cea exponențială, pentru care σ = m = 1/λ = 10³ ore (D = 10⁶ ore² este o capcană). În A3, varianta bifată (a 3-a afișată) a primit ✓ și Correct 2/2. Ordinea exponenților nu se poate reconstitui sigur, dar teoria e univocă.
- **Încredere:** mare (pe teorie)

### Q10. Dacă pentru o componentă – având legea uzuală de distribuție pentru componente electronice – rata defectărilor este de 10⁻² ore⁻¹, cuantila de ordinul 0,2 a timpului de funcționare este:
- **Apariții:** A1 Q14 Correct 3/3; A2 Q19 Correct 3/3; A4 Q12 Correct 3/3; A5 Q3 Correct 3/3; A6 Q6 Correct 3/3.
- **Variante:**
  - 10⁻²·ln(1/0,2) ore
  - 10²·ln(1/0,8) ore
  - 10²·ln(1/0,2) ore
  - 10⁻²·ln(1/0,8) ore
- **Răspuns corect:** **10²·ln(1/0,8) ore** (≈ 22,3 ore)
- **Dovada:** ✓ pe 10²·ln(1/0,8) în A4, A5 și A6 (Correct). Exponenții au fost reconstituiți consecvent din ordinea superscripturilor în toate trei. Calcul: t_α = −ln(1 − α)/λ = ln(1/0,8)/10⁻² = 100·0,2231 = 22,31 ore. Calculul și Moodle concordă.
- **Încredere:** mare

---

## Grupul 3: Estimare neparametrică și metode de estimare

Tabelul comun pentru Q11 și Q12: n = 100 componente; r_cum este numărul cumulat de defectări.

| t (ore) | 100 | 200 | 300 | 400 |
|---|---|---|---|---|
| r_cum | 5 | 10 | 15 | 25 |

### Q11. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 100 de componente electronice (tabelul de mai sus) rezultă:
- **Apariții:** A1 Q9 Incorrect 0/3; A2 Q10 Incorrect 0/3; A4 Q2 Correct 3/3; A5 Q14 Correct 3/3; A6 Q8 Correct 3/3.
- **Variante** (unitățile sunt cele afișate; la variantele cu z, textul are „h”, nu „h⁻¹”):
  - f(100,200) = 5·10⁻⁴ h⁻¹
  - f(200,400) = 15·10⁻⁴ h⁻¹
  - z(100,200) = 5·10⁻⁴ h
  - z(200,400) = 15·10⁻⁴ h
- **Răspuns corect (cheia Moodle):** **f(100,200) = 5·10⁻⁴ h⁻¹ + f(200,400) = 15·10⁻⁴ h⁻¹**
- **Dovada:** ✓ pe ambele variante f în A4, A5 și A6, toate Correct 3/3 („totul sau nimic”, deci exact cheia). Calcul propriu:
  - f̂(100,200) = (10 − 5)/(100·100) = **5·10⁻⁴ h⁻¹**: concordă.
  - f̂(200,400) = (25 − 10)/(100·200) = **7,5·10⁻⁴ h⁻¹**: **NU concordă** cu 15·10⁻⁴. Cheia pare să fi împărțit la Δt = 100 în loc de 200.
  - ẑ(100,200) = 5/(95·100) = 5,26·10⁻⁴ h⁻¹, deci ≠ 5·10⁻⁴, iar unitatea „h” e greșită.
  - ẑ(200,400) = 15/(90·200) = 8,33·10⁻⁴ h⁻¹, deci ≠ 15·10⁻⁴.

  Moodle pare să considere corecte exact variantele cu unitatea h⁻¹.
- **Încredere:** mare pentru ce acceptă Moodle (3 confirmări); calculul strict contrazice f(200,400). **La examen: bifați f(100,200) și f(200,400).**

### Q12. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 100 de componente electronice (același tabel) se pot calcula:
- **Apariții:** A3 Q14 Incorrect 0/3 (✗ pe f(0,100)).
- **Variante** (unitățile sunt cele din textul PDF):
  - f(100,400) = 15·10⁻⁴ h⁻¹
  - z(0,100) = 5·10⁻⁴ h
  - z(100,400) = 10⁻³ h
  - f(0,100) = 15·10⁻⁴ h
- **Răspuns corect:** cel mai probabil **f(100,400) = 15·10⁻⁴ h⁻¹** (singura variantă cu unitatea h⁻¹). Eventual și z(100,400).
- **Dovada:**
  - În B: f(0,100) are ✗ (A3).
  - În grile_C (A7 = attempt 299240): z(0,100) are ✗.
  - Rămân deci în cheie doar f(100,400) și/sau z(100,400).
  - Calcul strict: f̂(0,100) = 5·10⁻⁴; ẑ(0,100) = 5·10⁻⁴ h⁻¹ (numeric corect, dar afișat cu „h” și marcat ✗); f̂(100,400) = 20/(100·300) = 6,67·10⁻⁴ h⁻¹; ẑ(100,400) = 20/(95·300) = 7,02·10⁻⁴ h⁻¹.
  - **Nicio variantă rămasă nu concordă numeric.** Cheia profesorului pentru acest tabel nu urmează calculul strict, ca și la Q11. Regula care explică toate datele văzute este: corecte sunt variantele cu unitatea h⁻¹.
- **Încredere:** mică

### Q13. Comparând metodele neparametrice, respectiv parametrice de estimare a indicatorilor de fiabilitate, care dintre următoarele aserțiuni sunt valabile?
- **Apariții:** A1 Q17 Correct 2/2; A2 Q2 Correct 2/2; A3 Q17 Incorrect 0/2; A4 Q13 Correct 2/2; A5 Q2 Correct 2/2; A6 Q13 Correct 2/2.
- **Variante:**
  - metodele neparametrice permit extrapolarea indicatorilor de fiabilitate pentru durate de timp diferite de durata încercării
  - metodele parametrice permit extrapolarea indicatorilor de fiabilitate pentru durate de timp diferite de durata încercării
  - metodele neparametrice permit o mai bună valorificare a rezultatelor încercării
  - metodele parametrice permit o mai bună valorificare a rezultatelor încercării
- **Răspuns corect:** **parametricele permit extrapolarea + parametricele permit o mai bună valorificare**
- **Dovada:** ✓✓ pe cele două variante „parametrice”, Correct, în A4, A5 și A6. În A3: ✓ pe „parametrice – extrapolare” și ✗ pe „neparametrice – valorificare”, deci Incorrect. Teorie: metodele neparametrice nu pot extrapola dincolo de durata încercării (convenția cursului).
- **Încredere:** mare

---

## Grupul 4: Semnificația indicatorilor de fiabilitate

### Q14. Indicatorul de fiabilitate t₀,₂ = 2000 h are semnificația:
- **Apariții:** A1 Q10 Incorrect 0/2; A2 Q17 Incorrect 0/2; A3 Q15 Correct 2/2; A4 Q15 Incorrect 0/2; A5 Q17 Incorrect 0/2; A6 Q10 Incorrect 0/2.
- **Variante:**
  - media timpului de bună funcționare a sistemului este inferioară valorii de 2000 h
  - sistemul poate fi garantat că funcționează 2000 h cu probabilitatea de 20%
  - sistemul poate fi garantat că funcționează 2000 h cu probabilitatea de 80%
  - frecvența defectărilor sistemului corespunzătoare unei durate a misiunii de 2000 h este de 0,2
- **Răspuns corect:** **doar „… garantat că funcționează 2000 h cu probabilitatea de 80%”**
- **Dovada:** în A3, doar 80% a primit ✓ și starea Correct 2/2. În A4, A5 și A6, 80% are ✓, dar „frecvența defectărilor … 0,2” are ✗, deci Incorrect. Teorie: F(t₀,₂) = 0,2, deci R(2000 h) = 0,8.
- **Încredere:** mare

### Q15. Care dintre următorii indicatori de fiabilitate are semnificația perioadei de garanție a sistemului?
- **Apariții:** A1 Q12 Incorrect 0/2 (semn „*” lângă „media”); A2 Q7 Correct 2/2; A4 Q16 Correct 2/2; A5 Q18 Correct 2/2; A6 Q2 Correct 2/2.
- **Variante:**
  - frecvența defectărilor
  - abaterea medie pătratică a timpului de funcționare
  - media timpului de bună funcționare
  - cuantila timpului de funcționare
- **Răspuns corect:** **cuantila timpului de funcționare**
- **Dovada:** ✓ pe cuantilă, Correct, în A4, A5 și A6.
- **Încredere:** mare

### Q16. Indicatorul de fiabilitate care se specifică în mod obligatoriu beneficiarului la cumpărarea unui sistem electronic este:
- **Apariții:** A3 Q13 Correct 2/2.
- **Variante:**
  - cuantila timpului de funcționare
  - dispersia timpului de funcționare
  - funcția de fiabilitate a sistemului
  - media timpului de bună funcționare
- **Răspuns corect:** **cuantila timpului de funcționare**
- **Dovada:** ✓ pe cuantilă, Correct 2/2. În grile_C, varianta „funcția de fiabilitate a sistemului” are ✗.
- **Încredere:** mare

### Q17. Indicatorul de fiabilitate caracteristic componentelor electronice (dată de catalog) este:
- **Apariții:** A1 Q20 Correct 1/1; A2 Q11 Incorrect 0/1; A4 Q20 Correct 1/1; A5 Q7 Correct 1/1; A6 Q11 Correct 1/1.
- **Variante:**
  - rata de defectare
  - funcția de fiabilitate
  - frecvența defectărilor
  - funcția de repartiție a timpului de funcționare
- **Răspuns corect:** **rata de defectare**
- **Dovada:** ✓ pe rata de defectare, Correct, în A4, A5 și A6. În A1, semnul „~” apare după aceeași variantă.
- **Încredere:** mare

### Q18. O componentă de nivel de fiabilitate „grand-public” are:
- **Apariții:** A1 Q13 Correct 2/2; A2 Q20 Correct 2/2; A3 Q3 Correct 2/2; A4 Q3 Correct 2/2; A5 Q11 Correct 2/2; A6 Q19 Correct 2/2.
- **Variante** (exponenții sunt reconstituiți din textul PDF; una dintre variantele „mai mică” apare cu unitatea „h” în loc de „h⁻¹”):
  - rata de defectare mai mică de 10⁻⁶ h⁻¹
  - rata de defectare mai mică de 10⁻⁶ h
  - rata de defectare mai mare de 10⁻⁶ h⁻¹
  - funcția de fiabilitate mai mică de 0,99
- **Răspuns corect:** **rata de defectare mai mare de 10⁻⁶ h⁻¹**
- **Dovada:** ✓ pe „mai mare”, Correct, în A3–A6. Teorie: clasa grand-public are λ > 10⁻⁶ h⁻¹.
- **Încredere:** mare

---

## Grupul 5: Modele de fiabilitate

### Q19. Sunt modele de fiabilitate bazate pe succes (bună funcționare):
- **Apariții:** A1 Q16 Correct 2/2; A2 Q13 Correct 2/2; A4 Q19 Correct 2/2; A5 Q15 Correct 2/2; A6 Q20 Correct 2/2.
- **Variante:**
  - FMECA
  - diagramele cauză-efect
  - diagramele de fiabilitate
  - grafurile de fiabilitate
- **Răspuns corect:** **diagramele de fiabilitate + grafurile de fiabilitate**
- **Dovada:** ✓✓ pe cele două variante, Correct, în A4, A5 și A6.
- **Încredere:** mare

### Q20. Sunt modele de fiabilitate bazate pe insucces (defectare):
- **Apariții:** A3 Q19 Incorrect 0/1.
- **Variante:**
  - rețelele Petri
  - arborii de defectare
  - arborii de evenimente
  - AMDEC / FMEA
- **Răspuns corect:** **arborii de defectare + AMDEC / FMEA**
- **Dovada:** în A3, „arborii de evenimente” are ✗ și „AMDEC / FMEA” are ✓, deci Incorrect. Arborii de defectare sunt prin definiție un model bazat pe defectare. Confirmare: în grile_A există o încercare Correct 1/1 cu „arborii de defectare” și „AMDEC / FMEA” bifate.
- **Încredere:** mare

### Q21. O diagramă cauză-efect este o combinație între:
- **Apariții:** A1 Q18 Correct 1/1; A2 Q1 Correct 1/1; A4 Q10 Correct 1/1; A5 Q1 Correct 1/1; A6 Q3 Correct 1/1.
- **Variante:**
  - arborii de evenimente și rețelele Petri
  - arborii de evenimente și arborii de defectare
  - arborii de defectare și grafurile de fiabilitate
  - arborii de defectare și diagramele de fiabilitate
- **Răspuns corect:** **arborii de evenimente și arborii de defectare**
- **Dovada:** ✓ pe această variantă, Correct, în A4, A5 și A6. În A2 apare „¥v” după aceeași variantă.
- **Încredere:** mare

---

## Grupul 6: Calitate, siguranță în funcționare, standarde ISO

### Q22. Calitatea și conformitatea:
- **Apariții:** A1 Q5 Incorrect 0/2; A2 Q3 Correct 2/2; A4 Q6 Incorrect 0/2; A5 Q16 Correct 2/2; A6 Q14 Correct 2/2.
- **Variante:**
  - sunt concepte identice
  - conformitatea este latura dinamică a calității
  - conformitatea este latura statică a calității
  - calitatea este latura statică a conformității
- **Răspuns corect:** **conformitatea este latura statică a calității**
- **Dovada:** ✓ pe această variantă, Correct, în A5 și A6; în A2 apare „v” după ea. În A4, „latura dinamică” are ✗. În A1 apare „x” după „calitatea este latura statică a conformității”.
- **Încredere:** mare

### Q23. Securitatea și siguranța în funcționare:
- **Apariții:** A3 Q6 Incorrect 0/2 (✗ pe „siguranța în funcționare este componenta dinamică a securității”).
- **Variante:**
  - sunt concepte identice
  - sunt concepte diferite
  - securitatea este componenta dinamică a siguranței în funcționare
  - siguranța în funcționare este componenta dinamică a securității
- **Răspuns corect:** **sunt concepte diferite + securitatea este componenta dinamică a siguranței în funcționare**
- **Dovada:** în B, varianta inversă („siguranța … componenta dinamică a securității”) are ✗. În grile_C (A7, Q12), „sunt concepte diferite” are ✓, dar starea e Incorrect 0/2. Cu notare „totul sau nimic”, cheia mai conține o variantă. „Identice” contrazice „diferite”, iar varianta inversă e ✗, deci a doua variantă corectă este „securitatea este componenta dinamică a siguranței în funcționare”.
- **Încredere:** medie (deducție prin eliminare; nu am văzut nicio încercare Correct)

### Q24. Standardul ISO 9000 este utilizat pentru:
- **Apariții:** A3 Q16 Incorrect 0/1 (✗ pe „certificarea sistemului de management al calității”).
- **Variante:**
  - niciunul dintre celelalte răspunsuri
  - certificarea sistemului de management al calității unei companii
  - specificarea terminologiei pentru certificarea sistemului de management al securității IT al unei companii
  - certificarea calității produselor unei companii
- **Răspuns corect:** **niciunul dintre celelalte răspunsuri** (probabil)
- **Dovada:** varianta SMC are ✗ aici și, după cum am verificat, și în grile_A și grile_C. ISO 9000 = „Sisteme de management al calității – principii fundamentale și vocabular”; certificarea se face după ISO 9001. Varianta cu „terminologia … securității IT” descrie ISO 27000. ISO nu certifică produse. Nu am găsit nicio încercare Correct.
- **Încredere:** medie

### Q25. Standardul ISO 9001 este utilizat pentru:
- **Apariții:** A1 Q2 Correct 2/2; A2 Q16 Correct 2/2; A4 Q8 Correct 2/2; A5 Q13 Correct 2/2; A6 Q4 Correct 2/2.
- **Variante:**
  - certificarea calității produselor unei companii
  - niciunul dintre celelalte răspunsuri
  - atât pentru certificarea calității produselor unei companii, cât și pentru certificarea sistemului de management al calității unei companii
  - certificarea sistemului de management al calității unei companii
- **Răspuns corect:** **certificarea sistemului de management al calității unei companii**
- **Dovada:** ✓ pe această variantă, Correct, în A4, A5 și A6.
- **Încredere:** mare

### Q26. Standardul ISO 27000 este utilizat pentru:
- **Apariții:** A1 Q4 Incorrect 0/1; A2 Q6 Incorrect 0/1; A4 Q18 Incorrect 0/1; A5 Q20 Incorrect 0/1; A6 Q5 Incorrect 0/1.
- **Variante:**
  - niciunul dintre răspunsuri
  - specificarea terminologiei pentru certificarea sistemului de management al securității IT al unei companii
  - certificarea sistemului de management al securității IT al unei companii
  - certificarea calității și securității produselor unei companii
- **Răspuns corect:** **specificarea terminologiei pentru certificarea sistemului de management al securității IT**
- **Dovada:** „certificarea SMSI” are ✗ în A4 și A5, iar în A1 și A2 apare „x” după ea. În A6, „niciunul” are ✗. Varianta cu produsele e exclusă de teorie (ISO nu certifică produse). Teorie: ISO/IEC 27000 = prezentare generală și vocabular; certificarea se face după ISO 27001. În grile_A există o încercare Correct 1/1 la această întrebare.
- **Încredere:** mare

### Q27. Standardele ISO 27001 sunt utilizate pentru:
- **Apariții:** A3 Q10 Correct 2/2.
- **Variante:**
  - atât pentru certificarea calității și securității produselor unei companii, cât și pentru certificarea sistemului de management al securității IT al unei companii
  - niciunul dintre celelalte răspunsuri
  - certificarea calității și securității produselor unei companii
  - certificarea sistemului de management al securității IT al unei companii
- **Răspuns corect:** **certificarea sistemului de management al securității IT al unei companii**
- **Dovada:** ✓ pe această variantă, Correct 2/2.
- **Încredere:** mare

---

## Grupul 7: Control statistic al calității (recepție, AQL)

### Q28. Caracteristica operativă a planului de control de recepție atributiv prin sondaj:
- **Apariții:** A1 Q7 Correct 2/2; A2 Q12 Correct 2/2; A3 Q1 Incorrect 0/2; A4 Q1 Correct 2/2; A5 Q8 Correct 2/2; A6 Q15 Incorrect 0/2.
- **Variante:**
  - este cu atât mai abruptă cu cât controlul este mai puțin sever
  - reprezintă variația probabilității de respingere a lotului în funcție de proporția de defecte din lot
  - este cu atât mai abruptă cu cât controlul este mai sever
  - reprezintă variația probabilității de acceptare a lotului în funcție de proporția de defecte din lot
- **Răspuns corect:** **„mai abruptă cu cât controlul este mai sever” + „variația probabilității de acceptare …”**
- **Dovada:** ✓✓ pe cele două variante, Correct, în A4 și A5; în A1 apare „v” după fiecare. În A6 s-a bifat doar „acceptare” (✓), cu rezultat Incorrect, ceea ce dovedește notarea „totul sau nimic”. În A3, „mai puțin sever” are ✗.
- **Încredere:** mare

### Q29. Controlul calității prin atribute presupune că:
- **Apariții:** A1 Q8 Incorrect 0/1; A2 Q14 Incorrect 0/1; A3 Q5 Correct 1/1; A4 Q5 Incorrect 0/1; A5 Q6 Incorrect 0/1; A6 Q18 Incorrect 0/1.
- **Variante:**
  - se ia o decizie binară (corespunzător / necorespunzător) asupra calității produselor
  - niciunul dintre răspunsuri
  - se face un control 100% asupra calității produselor
  - calitatea produselor se controlează prin eșantionare
- **Răspuns corect:** **doar „se ia o decizie binară (corespunzător / necorespunzător)”**
- **Dovada:** în A3, doar varianta binară a primit ✓ și starea Correct. În A4, A5 și A6, „eșantionare” are ✗ (Incorrect), chiar și atunci când „binară” avea ✓. Capcană: **nu** bifați „eșantionare”.
- **Încredere:** mare

### Q30. Normativul MIL-STD-105 / ISO 2859 se referă la:
- **Apariții:** A3 Q4 Incorrect 0/2 (✗ pe „controlul pe flux al calității prin atribute”).
- **Variante:**
  - controlul progresiv al calității prin măsurare
  - controlul pe flux al calității prin atribute
  - controlul statistic al calității la recepție prin atribute
  - controlul statistic al calității la recepție prin măsurare
- **Răspuns corect:** **controlul statistic al calității la recepție prin atribute**
- **Dovada:** în B doar „pe flux” are ✗. Teorie: MIL-STD-105 / ISO 2859 = planuri de eșantionare pentru inspecția prin atribute (pentru inspecția prin măsurare există MIL-STD-414 / ISO 3951). Confirmare: în grile_C, această variantă are ✓.
- **Încredere:** mare

### Q31. Conform normativului MIL-STD-105E / ISO 2859 se definesc un număr de:
- **Apariții:** A3 Q18 Correct 2/2.
- **Variante:**
  - 9 niveluri de control (4 generale, 5 speciale)
  - 4 niveluri de control (2 generale, 2 speciale)
  - 7 niveluri de control (3 generale, 4 speciale)
  - 5 niveluri de control (2 generale, 3 speciale)
- **Răspuns corect:** **7 niveluri de control (3 generale, 4 speciale)**
- **Dovada:** ✓ pe această variantă, Correct 2/2. Teorie: nivelurile generale sunt I, II, III, iar cele speciale S-1 … S-4.
- **Încredere:** mare

### Q32. Pentru un televizor cu tub cinescop, implozia tubului cinescop constituie:
- **Apariții:** A1 Q19 Correct 2/2; A2 Q4 Correct 2/2; A4 Q17 Correct 2/2; A5 Q12 Correct 2/2; A6 Q12 Correct 2/2.
- **Variante:**
  - un defect major pentru care AQL se alege în gama [0,1…0,4 %]
  - un defect critic pentru care AQL se alege în gama [1,5…4 %]
  - un defect critic pentru care AQL se alege în gama [0,1…0,4 %]
  - un defect major pentru care AQL se alege în gama [1,5…4 %]
- **Răspuns corect:** **un defect critic pentru care AQL se alege în gama [0,1…0,4 %]**
- **Dovada:** ✓ pe această variantă, Correct, în A4, A5 și A6; în A2 apare „v” după ea.
- **Încredere:** mare

### Q33. Pentru un televizor, lipsa imaginii constituie:
- **Apariții:** A3 Q12 Incorrect 0/2 (✗ pe „defect major, AQL [0,4…1,5 %]”).
- **Variante:**
  - un defect critic pentru care AQL se alege în gama [0,1…0,4 %]
  - un defect major, pentru care AQL se alege în gama [0,4…1,5 %]
  - un defect major pentru care AQL se alege în gama [1,5…4 %]
  - un defect minor tip A pentru care AQL se alege în gama [1,5…4 %]
- **Răspuns corect:** **un defect critic pentru care AQL se alege în gama [0,1…0,4 %]** (conform cheii profesorului)
- **Dovada:** în B se vede doar că „major [0,4…1,5 %]” e greșit. În grile_C, varianta „critic [0,1…0,4 %]” are ✓. În grile_A există o încercare Correct 2/2 cu „Vv” după „critic [0,1…0,4 %]”. Intuitiv, lipsa imaginii ar fi un defect major, dar cheia Moodle o tratează drept critic.
- **Încredere:** medie spre mare (dovezile vin din fișierele A și C, nu din B)
