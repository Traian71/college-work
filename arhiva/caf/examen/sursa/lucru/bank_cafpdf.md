# Banca de întrebări CAF — extrasă din `caf.pdf` (Moodle „Attempt review", mai 2021)

Sursa: `/home/user/college-work/arhiva/caf/examen/materiale/drive/caf.pdf` (41 de pagini; pagina 27 e goală).

- **Încercări (attempts): 5** (T1–T5), 5 × 20 = 100 de întrebări.
- **Întrebări distincte: 45** (Q1–Q45).
- **Întrebări nesigure (încredere medie/mică):**
  - Q16 (medie) – f/z din r_cum 5/10/15/25, „Se pot calcula": nicio confirmare Moodle pozitivă, doar calcul + analogie.
  - Q21 (medie) – „Calculul previzional de fiabilitate implică".
  - Q24 (mică) – F_S cu variantele 0,3566 / 0,2576 / 0,4566 / 0,5166: nicio variantă nu dă valoarea corectă 0,406.
  - Q28 (medie) – circuitul cu tranzistor: serie + suma ratelor.
  - Q32 (mică) – „Cu arborele de defectare se poate face".
  - Q40 (medie) – „Pentru un televizor, lipsa imaginii constituie": cheia Moodle (critic) contrazice teoria.
  - Q41 (mică) – „Pentru un televizor, lipsa imaginii:" (27 mai): „critic" a luat 0.
  - Q42 (mică) – ISO 9000: trei variante au fost eliminate, a rămas d) (prin eliminare).

## Încercările

| Cod | Data / ora | Curs Moodle | attempt id | Notă | Pagini |
|---|---|---|---|---|---|
| T1 | joi 27 mai 2021, 11:00–11:34 (33 min 47 s) | 04-ELECTRONICA-L-A3-S2-CFi-E | 824305 | 27/40 | 1–11 |
| T2 | marți 11 mai 2021, 9:06–9:41 (34 min 55 s) | 04-ELECTRONICA-L-A4-S2-CFi | 742001 | 27/40 | 12–19 |
| T3 | marți 11 mai 2021, 9:07–9:41 (34 min) | 04-ELECTRONICA-L-A4-S2-CFi | (fără URL) | 27/40 | 20–26 |
| T4 | marți 11 mai 2021, 9:06–9:40 (34 min 35 s) | 04-ELECTRONICA-L-A4-S2-CFi | 741964 | 36/40 | 28–34 |
| T5 | marți 11 mai 2021, 9:06–9:41 (35 min) | 04-ELECTRONICA-L-A4-S2-CFi | 741928 | 30/40 | 35–41 |

## Metodă și observații importante

1. **Starea este mereu „Complete"** (T1/Q5: „Not answered"). Moodle nu afișează Correct/Incorrect și nici iconițe ✓/✗. În stratul de text nu există caracterele U+F00C/U+F00D, singurul glif privat fiind U+F062, săgeata „sus" FontAwesome din T2. Singura dovadă Moodle este deci **nota**.
2. **Notarea este all-or-nothing.** În cele 100 de întrebări nu există nicio notă parțială, doar 0 sau maximul. Exemple: T3/Q15, T2/Q12, T3/Q7 și T3/Q4 au bifat corect doar unul din cele două răspunsuri și au primit 0. Prin urmare:
   - **notă maximă ⇒ setul bifat este exact cheia;**
   - **notă 0 ⇒ setul bifat diferă de cheie.**
3. Nu există note negative pe întrebare: un răspuns greșit valorează cât unul lipsă, adică 0 la acea întrebare. O singură bifă greșită anulează însă întreaga întrebare.
4. Bifele au fost detectate automat din desenul vectorial al căsuțelor (bifa e un traseu alb în căsuță). Apoi le-am verificat vizual pe toate cele 41 de pagini. Ca test, am recalculat suma notelor din fiecare încercare: ea coincide cu nota afișată (27, 27, 27, 36, 30).
5. **Evidențierile galbene și marcajele de mână (Ink) din PDF sunt adnotări adăugate ulterior** (PDF editat în 2023), nu marcaje Moodle. Uneori sunt greșite (T5/Q5, T2/Q11, T1/Q20), așa că le-am folosit doar ca indiciu.
6. Cele două texte de feedback (T1/Q1 și T1/Q2) sunt adnotări text (FreeText) așezate sub, respectiv lângă întrebare. Sunt reproduse verbatim.
7. Calculele au fost refăcute în Python (sympy, enumerare de legături/tăieturi). Pentru teorie am verificat cursurile CAF 1–6 din `arhiva/caf/teme/materiale/curs/`.

## Cheie rapidă

| Q | Subiect | Răspuns | Încr. |
|---|---|---|---|
| Q1 | R=3e^-λt−3e^-2λt+e^-3λt | m = 11/(6λ) | mare |
| Q2 | R=3e^-λt−2e^-2λt+2e^-3λt | m = 8/(3λ) | mare |
| Q3 | f=c₁λ₁e..+c₂λ₂e.. → R/F | R = c₁e^-λ₁t + c₂e^-λ₂t | mare |
| Q4 | f=c₁λ₁e..+c₂λ₂e.. → m/D | m = c₁/λ₁ + c₂/λ₂ | mare |
| Q5 | m = 10³ h → σ | 10³ ore | mare |
| Q6 | λ=10⁻² → t₀,₂ | 10²·ln(1/0,8) ore | mare |
| Q7 | t₀,₂ = 1000 h | garantat 1000 h cu prob. 80% | mare |
| Q8 | t₀,₂ = 2000 h | garantat 2000 h cu prob. 80% | mare |
| Q9 | perioada de garanție | cuantila | mare |
| Q10 | indicator obligatoriu la cumpărare | cuantila | mare |
| Q11 | indicator de catalog | rata de defectare | mare |
| Q12 | „grand-public" | λ > 10⁻⁶ h⁻¹ | mare |
| Q13 | parametric vs neparametric | param. extrapolare + param. valorificare | mare |
| Q14 | estimare cu date până la 500 h | NU param. F,R + DA neparam. F,R | mare |
| Q15 | n=1000 | F(300)=0,02 + t₀,₀₁=100 h | mare |
| Q16 | n=100, 5/10/15/25, „Se pot calcula" | f(200,300)=5·10⁻⁴ | medie |
| Q17 | n=100, 5/10/15/25, „Rezultă" | f(100,200)=5·10⁻⁴ | mare |
| Q18 | n=100, 10/15/20/25 (F(300)=0,8…) | t₀,₁ = 100 h | mare |
| Q19 | n=100, 10/15/20/25 (t₀,₂=20…) | t₀,₂ = 300 h + F(400)=0,25 | mare |
| Q20 | Kolmogorov-Smirnov | testarea legii de distribuție | mare |
| Q21 | calcul previzional | pornind de la modelele funcțional și de fiabilitate | medie |
| Q22 | A–(B∥CD)–E, F_S | 0,406 | mare |
| Q23 | A–(B∥CD)–E, R_S | 0,594 | mare |
| Q24 | A–(B∥CD)–E, F_S (0,3566…) | corect 0,406, nu e printre variante; ghicire 0,2576 | mică |
| Q25 | punte | Bayes + triunghi-stea | mare |
| Q26 | legături minimale | ABGO + ADEJKL | mare |
| Q27 | tăieturi minimale | L̄N̄ŌP̄ + B̄C̄D̄ | mare |
| Q28 | circuit amplificator | serie, suma ratelor | medie |
| Q29 | modele bazate pe insucces | arbori de defectare + AMDEC/FMEA | mare |
| Q30 | modele bazate pe succes | diagrame + grafuri de fiabilitate | mare |
| Q31 | diagrama cauză-efect | arbori de evenimente + arbori de defectare | mare |
| Q32 | arborele de defectare | (probabil) cantitativă + cauze | mică |
| Q33 | control prin atribute | doar decizia binară | mare |
| Q34 | caracteristica operativă | mai abruptă la control sever + prob. de acceptare | mare |
| Q35 | MIL-STD-105 / ISO 2859 | control statistic la recepție prin atribute | mare |
| Q36 | niveluri de control | 7 (3 generale, 4 speciale) | mare |
| Q37 | proiectare plan MIL-STD-105 | N, AQL, N_C, tip sondaj, severitate | mare |
| Q38 | sondaj dublu, ultima etapă | R = A+1 | mare |
| Q39 | implozia cinescopului | critic [0,1…0,4 %] | mare |
| Q40 | „lipsa imaginii constituie:" | cheia 2021: critic [0,1…0,4 %] (conflict) | medie |
| Q41 | „lipsa imaginii:" (27 mai) | (probabil) major [0,4…1,5 %] | mică |
| Q42 | ISO 9000 | (prin eliminare) „specificarea terminologiei…" | mică |
| Q43 | ISO 9001 | certificarea SMC | mare |
| Q44 | ISO 27000 | specificarea terminologiei… securității IT | mare |
| Q45 | ISO 27001 | certificarea SM al securității IT | mare |

---

# I. Indicatori de fiabilitate

### Q1. Pentru o componentă electronică se cunoaște: R(t) = 3 exp(-λt) - 3 exp(-2λt) + exp(-3λt). Pe această bază se poate calcula:
- **Apariții:**
  - T2/Q2 (p.12) – 3,00/3,00 – Complete
  - T3/Q13 (p.24) – 3,00/3,00 – Complete
  - T4/Q10 (p.31) – 3,00/3,00 – Complete
  - T5/Q8 (p.37) – 3,00/3,00 – Complete
- **Figură:** —
- **Variante:**
  - a) media timpului de bună funcționare: m = 9/(6λ)
  - b) dispersia timpului de bună funcționare: D = 16/(6λ)
  - c) media timpului de bună funcționare: m = 11/(6λ)
  - d) media timpului de bună funcționare: m = 15/(6λ)
- **Bifate de student:** T2: c; T3: c; T4: c; T5: c
- **Răspuns corect:** c) m = 11/(6λ)
- **Dovada:**
  - Moodle: de 4 ori notă maximă cu exact {c}.
  - Calcul: m = ∫₀^∞ R dt = 3/λ − 3/(2λ) + 1/(3λ) = (18 − 9 + 2)/(6λ) = **11/(6λ)**.
  - R(t) = 1 − (1 − e^{−λt})³, adică 3 elemente identice în paralel.
  - D = 2∫₀^∞ t·R dt − m² = 49/(36λ²), deci „D = 16/(6λ)" e fals (D se măsoară în h², nu în h).
  - Calculul concordă cu Moodle.
- **Feedback profesor:** —
- **Încredere:** mare

### Q2. Pentru o componentă electronică se cunoaște: R(t) = 3 exp(-λt) - 2 exp(-2λt) + 2 exp(-3λt). Pe această bază se poate calcula:
- **Apariții:** T1/Q2 (p.2) – 3,00/3,00 – Complete
- **Figură:** —
- **Variante:**
  - a) media timpului de bună funcționare: m = 5/(3λ)
  - b) media timpului de bună funcționare: m = 8/(3λ)
  - c) media timpului de bună funcționare: m = 15/(6λ)
  - d) media timpului de bună funcționare: m = 11/(3λ)
- **Bifate de student:** T1: b
- **Răspuns corect:** b) m = 8/(3λ)
- **Dovada:**
  - Moodle: 3/3 cu exact {b}.
  - Calcul: m = 3/λ − 2/(2λ) + 2/(3λ) = 2/λ + 2/(3λ) = **8/(3λ)**.
  - Observație: R(0) = 3, deci funcția din enunț nu e o funcție de fiabilitate validă; asta nu contează pentru calcul.
  - Calculul concordă cu Moodle.
- **Feedback profesor** (adnotare lângă varianta bifată): „m = integrala de la 0 la infinit din R(t) dt"
- **Încredere:** mare

### Q3. Pentru o componentă electronică se cunoaște: f(t) = c₁ λ₁ exp(-λ₁t) + c₂ λ₂ exp(-λ₂t). Pe această bază se poate calcula:
- **Apariții** (în T2 și T3 textul este „Pentru o componenta electronica se cunoaște:"):
  - T1/Q7 (p.4) – 3,00/3,00 – Complete
  - T2/Q3 (p.13) – 3,00/3,00 – Complete
  - T3/Q14 (p.24) – 3,00/3,00 – Complete
- **Figură:** —
- **Variante:**
  - a) funcția de fiabilitate: R(t) = (c₂ - c₁) exp(-λ₁t) + (c₁ - c₂) exp(-λ₂t) *(doar T1)*
  - a′) funcția de fiabilitate: R(t) = (c₁ + c₂) exp(-λ₁t) + (c₁ + c₂) exp(-λ₂t) *(T2, T3)*
  - b) funcția de fiabilitate: R(t) = c₁ exp(-λ₁t) + c₂ exp(-λ₂t)
  - c) funcția de repartiție a timpului de funcționare: F(t) = c₁ exp(-λ₁t) + c₂ exp(-λ₂t)
  - d) funcția de repartiție a timpului de funcționare: F(t) = c₁ exp(-λ₁t) - c₂ exp(-λ₂t)
- **Bifate de student:** T1: b; T2: b; T3: b
- **Răspuns corect:** b)
- **Dovada:**
  - Moodle: de 3 ori notă maximă cu exact {b}.
  - R(t) = ∫_t^∞ f(τ) dτ = c₁e^{−λ₁t} + c₂e^{−λ₂t}. Cu c₁ + c₂ = 1, avem R(0) = 1.
  - F = 1 − R = 1 − c₁e^{−λ₁t} − c₂e^{−λ₂t}, deci c) și d) sunt false.
  - a) dă R(0) = 0, iar a′) dă R(0) = 2: ambele false.
- **Feedback profesor:** —
- **Încredere:** mare

### Q4. Pentru o componentă electronică se cunoaște: f(t) = c₁ λ₁ exp(-λ₁t) + c₂ λ₂ exp(-λ₂t). Pe această bază se poate calcula:
- **Apariții:**
  - T4/Q2 (p.28) – 3,00/3,00 – Complete
  - T5/Q20 (p.41) – 3,00/3,00 – Complete
- **Figură:** —
- **Variante:**
  - a) media timpului de bună funcționare: m = c₁ / λ₁ + c₂ / λ₂
  - b) media timpului de bună funcționare: m = λ₁ / c₁ + λ₂ / c₂
  - c) media timpului de bună funcționare: m = λ₁ / (2 c₁) + λ₂ / (2 c₂)
  - d) dispersia timpului de bună funcționare: D = c₁ / λ₁ + c₂ / λ₂
- **Bifate de student:** T4: a; T5: a
- **Răspuns corect:** a)
- **Dovada:**
  - Moodle: de 2 ori notă maximă cu exact {a}.
  - m = ∫R dt = c₁/λ₁ + c₂/λ₂.
  - D = 2(c₁/λ₁² + c₂/λ₂²) − (c₁/λ₁ + c₂/λ₂)², deci d) e fals (are unitate de timp, D are timp²).
  - b) și c) au unitatea 1/h, deci sunt false.
- **Feedback profesor:** —
- **Încredere:** mare

### Q5. Dacă pentru o componentă - având legea uzuală de distribuție pentru componente electronice - media timpului de bună funcționare este de 10³ ore, abaterea medie pătratică a timpului de funcționare este:
- **Apariții:**
  - T1/Q10 (p.6) – 2,00/2,00 – Complete
  - T2/Q18 (p.18) – 2,00/2,00 – Complete
  - T3/Q11 (p.23) – 2,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) niciun răspuns corect *(T1)* / a′) 10 ore *(T2, T3)*
  - b) 10⁻⁶ ore
  - c) 10⁶ ore
  - d) 10³ ore
- **Bifate de student:** T1: d; T2: d; T3: d
- **Răspuns corect:** d) 10³ ore
- **Dovada:**
  - Moodle: de 3 ori notă maximă cu exact {d}.
  - Legea uzuală pentru componente electronice este cea exponențială, la care m = σ = 1/λ. Deci σ = 10³ h.
  - D = σ² = 10⁶ h²: aceasta e capcana variantei „10⁶".
- **Feedback profesor:** —
- **Încredere:** mare

### Q6. Dacă pentru o componentă - având legea uzuală de distribuție pentru componente electronice - rata defectărilor este de 10⁻² ore⁻¹, cuantila de ordinul 0,2 a timpului de funcționare este:
- **Apariții:**
  - T4/Q20 (p.34) – 3,00/3,00 – Complete
  - T5/Q17 (p.40) – 3,00/3,00 – Complete
- **Figură:** —
- **Variante:**
  - a) 10⁻² * ln(1/0,8) ore
  - b) 10² * ln(1/0,2) ore
  - c) 10⁻² * ln(1/0,2) ore
  - d) 10² * ln(1/0,8) ore
- **Bifate de student:** T4: d; T5: d
- **Răspuns corect:** d) 10² · ln(1/0,8) ore
- **Dovada:**
  - Moodle: de 2 ori notă maximă cu exact {d}.
  - F(t_α) = α ⇒ e^{−λt_α} = 1 − α ⇒ t_α = (1/λ)·ln(1/(1−α)).
  - t₀,₂ = 100·ln(1/0,8) = 100·ln(1,25) ≈ 22,3 h.
- **Feedback profesor:** —
- **Încredere:** mare

### Q7. Indicatorul de fiabilitate t₀,₂ = 1000 h are semnificația:
- **Apariții:** T1/Q11 (p.6) – 2,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) sistemul poate fi garantat că funcționează 1000 h cu probabilitatea de 20%
  - b) frecvența defectărilor sistemului corespunzătoare unei durate a misiunii de 1000 h este de 0,2
  - c) media timpului de bună funcționare a sistemului este 1000 h cu probabilitate de eroare 0,2
  - d) sistemul poate fi garantat că funcționează 1000 h cu probabilitatea de 80%
- **Bifate de student:** T1: d
- **Răspuns corect:** d)
- **Dovada:**
  - Moodle: 2/2 cu exact {d}.
  - F(t₀,₂) = 0,2 ⇒ R(1000 h) = 0,8.
- **Feedback profesor:** —
- **Încredere:** mare

### Q8. Indicatorul de fiabilitate t₀,₂ = 2000 h are semnificația:
- **Apariții:**
  - T2/Q13 (p.16) – 2,00/2,00 – Complete
  - T3/Q19 (p.26) – 2,00/2,00 – Complete
  - T4/Q18 (p.34) – 2,00/2,00 – Complete
  - T5/Q6 (p.36) – 2,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) sistemul poate fi garantat că funcționează 2000 h cu probabilitatea de 80%
  - b) sistemul poate fi garantat că funcționează 2000 h cu probabilitatea de 20%
  - c) media timpului de bună funcționare a sistemului este inferioară valorii de 2000 h
  - d) frecvența defectărilor sistemului corespunzătoare unei durate a misiunii de 2000 h este de 0,2
- **Bifate de student:** T2: a; T3: a; T4: a; T5: a
- **Răspuns corect:** a)
- **Dovada:**
  - Moodle: de 4 ori notă maximă cu exact {a}.
  - R(2000) = 1 − 0,2 = 0,8.
  - c) e fals: pentru legea exponențială t₀,₂ = m·ln(1/0,8) ≈ 0,223·m ⇒ m ≈ 8963 h > 2000 h. În general, t₀,₂ nu spune nimic despre m.
- **Feedback profesor:** —
- **Încredere:** mare

### Q9. Care dintre următorii indicatori de fiabilitate are semnificația perioadei de garanție a sistemului?
- **Apariții:**
  - T4/Q6 (p.30) – 2,00/2,00 – Complete
  - T5/Q12 (p.38) – 2,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) media timpului de bună funcționare
  - b) frecvența defectărilor
  - c) abaterea medie pătratică a timpului de funcționare
  - d) cuantila timpului de funcționare
- **Bifate de student:** T4: d; T5: d
- **Răspuns corect:** d) cuantila timpului de funcționare
- **Dovada:**
  - Moodle: de 2 ori notă maximă cu exact {d}.
  - Curs 3: „tα = timpul până la care apar n∙α defectări = perioada de garanție".
- **Feedback profesor:** —
- **Încredere:** mare

### Q10. Indicatorul de fiabilitate care se specifică în mod obligatoriu beneficiarului la cumpărarea unui sistem electronic este:
- **Apariții:**
  - T2/Q7 (p.14) – 0,00/2,00 – Complete
  - T3/Q8 (p.22) – 2,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) cuantila timpului de funcționare
  - b) funcția de fiabilitate a sistemului
  - c) media timpului de bună funcționare
  - d) dispersia timpului de funcționare
- **Bifate de student:** T2: b; T3: a
- **Răspuns corect:** a) cuantila timpului de funcționare
- **Dovada:**
  - T3: notă maximă cu exact {a}.
  - T2: {b} → 0.
  - Cuantila corespunde garanției (vezi Q9).
- **Feedback profesor:** —
- **Încredere:** mare

### Q11. Indicatorul de fiabilitate caracteristic componentelor electronice (dată de catalog) este:
- **Apariții:**
  - T4/Q12 (p.32) – 1,00/1,00 – Complete
  - T5/Q10 (p.37) – 0,00/1,00 – Complete
- **Figură:** —
- **Variante:**
  - a) funcția de repartiție a timpului de funcționare
  - b) rata de defectare
  - c) frecvența defectărilor
  - d) funcția de fiabilitate
- **Bifate de student:** T4: b; T5: a
- **Răspuns corect:** b) rata de defectare
- **Dovada:**
  - T4: notă maximă cu exact {b}.
  - T5: {a} → 0.
  - Curs 3: „λ este dată de catalog pentru componentele electronice".
- **Feedback profesor:** —
- **Încredere:** mare

### Q12. O componentă de nivel de fiabilitate „grand-public" are:
- **Apariții:**
  - T2/Q6 (p.14) – 2,00/2,00 – Complete
  - T3/Q1 (p.20) – 2,00/2,00 – Complete
  - T4/Q17 (p.33) – 2,00/2,00 – Complete
  - T5/Q1 (p.35) – 2,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) rata de defectare mai mică de 10⁻⁶ h⁻¹
  - b) funcția de fiabilitate mai mică de 0,99
  - c) rata de defectare mai mare de 10⁻⁶ h⁻¹
  - d) rata de defectare mai mică de 10⁻⁶ h
- **Bifate de student:** T2: c; T3: c; T4: c; T5: c
- **Răspuns corect:** c) rata de defectare mai mare de 10⁻⁶ h⁻¹
- **Dovada:**
  - Moodle: de 4 ori notă maximă cu exact {c}.
  - Curs 3: grand public λ > 10⁻⁶ h⁻¹; industrial (10⁻⁶, 10⁻⁹]; profesional (10⁻⁹, 10⁻¹²]; spațial < 10⁻¹² h⁻¹.
- **Feedback profesor:** —
- **Încredere:** mare

# II. Estimarea indicatorilor din date experimentale

### Q13. Comparând metodele neparametrice, respectiv parametrice de estimare a indicatorilor de fiabilitate, care dintre următoarele aserțiuni sunt valabile?
- **Apariții:**
  - T1/Q15 (p.8) – 2,00/2,00 – Complete
  - T2/Q12 (p.16) – 0,00/2,00 – Complete
  - T3/Q7 (p.22) – 0,00/2,00 – Complete
  - T4/Q19 (p.34) – 2,00/2,00 – Complete
  - T5/Q5 (p.36) – 0,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) metodele neparametrice permit extrapolarea indicatorilor de fiabilitate pentru durate de timp diferite de durata încercării
  - b) metodele parametrice permit extrapolarea indicatorilor de fiabilitate pentru durate de timp diferite de durata încercării
  - c) metodele parametrice permit o mai bună valorificare a rezultatelor încercării
  - d) metodele neparametrice permit o mai bună valorificare a rezultatelor încercării
- **Bifate de student:** T1: b, c; T2: b; T3: b; T4: b, c; T5: a
- **Răspuns corect:** b), c)
- **Dovada:**
  - T1 (27 mai) și T4 (11 mai): notă maximă cu exact {b, c}.
  - T2 și T3 au bifat doar {b} și au primit 0: dovadă clară a notării all-or-nothing.
  - T5: {a} → 0.
  - Curs 3, despre estimarea neparametrică: „Dezavantaj: nu este posibilă extrapolarea…".
  - Evidențierea galbenă din T5 pe d) este contrazisă de Moodle.
- **Feedback profesor:** —
- **Încredere:** mare

### Q14. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 100 de componente electronice se obțin datele de fiabilitate (r_cum este numărul cumulat de defectări): t(h) = 100, 200, 300, 400, 500; r_cum = 10, 15, 20, 24, 29. Cu aceste date:
- **Apariții:** T1/Q1 (p.1) – 2,00/2,00 – Complete
- **Figură:** tabel cu două rânduri: t(h): 100 | 200 | 300 | 400 | 500; r_cum: 10 | 15 | 20 | 24 | 29
- **Variante:**
  - a) nu se poate face o estimare parametrică a indicatorilor de fiabilitate F(t), R(t)
  - b) se poate face o estimare parametrică a indicatorilor de fiabilitate F(t), R(t)
  - c) se poate face o estimare neparametrică a indicatorilor de fiabilitate m, D
  - d) se poate face o estimare neparametrică a indicatorilor de fiabilitate F(t), R(t)
- **Bifate de student:** T1: a, d
- **Răspuns corect:** a), d)
- **Dovada:**
  - Moodle: 2/2 cu exact {a, d}.
  - Neparametric se pot estima F̂(t) = r/n și R̂ = (n−r)/n la momentele din tabel. Exemplu: F̂(500) = 0,29, R̂(500) = 0,71.
  - m și D cer toate momentele de defectare, dar s-au defectat doar 29 din 100 de componente, deci nu se pot estima neparametric.
  - Estimarea parametrică presupune întâi determinarea legii de distribuție; cheia consideră că nu se poate face cu aceste date.
- **Feedback profesor:** „Pentru F(t) și R(t) se poate face o estimare neparametrica, iar pentru m și D nu se poate face o astfel de estimare."
- **Încredere:** mare

### Q15. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 1000 de componente electronice (r_cum este numărul cumulat de defectări): t(h) = 100, 200, 300, 400, 500, 600; r_cum = 10, 15, 20, 24, 29, 30. Care dintre valorile estimate sunt corecte?
- **Apariții:** T1/Q9 (p.5) – 2,00/2,00 – Complete
- **Figură:** tabel t(h): 100 | 200 | 300 | 400 | 500 | 600; r_cum: 10 | 15 | 20 | 24 | 29 | 30
- **Variante:**
  - a) F(300) = 0,02
  - b) R(400) = 0,024
  - c) t₀,₀₁₅ > 600 h
  - d) t₀,₀₁ = 100 h
- **Bifate de student:** T1: a, d
- **Răspuns corect:** a), d)
- **Dovada:**
  - Moodle: 2/2 cu exact {a, d}.
  - a) F̂(300) = 20/1000 = 0,02 ✓
  - b) R̂(400) = (1000−24)/1000 = 0,976 ✗ (0,024 este F̂(400))
  - c) t₀,₀₁₅: n·α = 15 defectări, atinse la 200 h ⇒ t₀,₀₁₅ = 200 h, nu > 600 h ✗
  - d) t₀,₀₁: n·α = 10 defectări, atinse la 100 h ✓
- **Feedback profesor:** —
- **Încredere:** mare

### Q16. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 100 de componente electronice (r_cum este numărul cumulat de defectări): t(h) = 100, 200, 300, 400; r_cum = 5, 10, 15, 25. Se pot calcula:
- **Apariții:**
  - T2/Q4 (p.13) – 0,00/3,00 – Complete
  - T3/Q6 (p.22) – 0,00/3,00 – Complete
- **Figură:** tabel t(h): 100 | 200 | 300 | 400; r_cum: 5 | 10 | 15 | 25
- **Variante:**
  - a) f(200,300) = 5·10⁻⁴ h⁻¹
  - b) z(100,400) = 10⁻³ h⁻¹
  - c) f(0,200) = 15·10⁻⁴ h⁻¹
  - d) z(200,300) = 5·10⁻⁴ h⁻¹
- **Bifate de student:** T2: a, c; T3: b
- **Răspuns corect:** a)
- **Dovada:** formulele sunt f̂ = Δr/(n·Δt) și ẑ = Δr/(n(t_start)·Δt), unde n(t_start) = numărul de componente în funcțiune la începutul intervalului.
  - a) f(200,300) = (15−10)/(100·100) = 5,00·10⁻⁴ ✓
  - b) z(100,400) = (25−5)/(95·300) = 7,02·10⁻⁴ ≠ 10⁻³ ✗
  - c) f(0,200) = 10/(100·200) = 5,00·10⁻⁴ ≠ 15·10⁻⁴ ✗
  - d) z(200,300) = 5/(90·100) = 5,56·10⁻⁴ ≠ 5·10⁻⁴ ✗
  - Moodle confirmă doar că {a, c} și {b} sunt greșite; ambele rezultate concordă cu calculul (c și b sunt false).
  - Analogie cu Q17: acolo „z(100,200) = 5·10⁻⁴" (valoare reală 5,26·10⁻⁴) NU era în cheie. Asta arată că profesorul calculează z cu supraviețuitorii și nu aproximează z ≈ f. Deci d) e fals.
  - Nu există o confirmare Moodle pozitivă a setului {a}.
- **Feedback profesor:** —
- **Încredere:** medie

### Q17. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 100 de componente electronice (r_cum este numărul cumulat de defectări): t(h) = 100, 200, 300, 400; r_cum = 5, 10, 15, 25. Rezultă:
- **Apariții:**
  - T4/Q4 (p.29) – 3,00/3,00 – Complete
  - T5/Q18 (p.40) – 0,00/3,00 – Complete
- **Figură:** tabel t(h): 100 | 200 | 300 | 400; r_cum: 5 | 10 | 15 | 25
- **Variante:**
  - a) z(200,400) = 15·10⁻⁴ h⁻¹
  - b) f(100,200) = 5·10⁻⁴ h⁻¹
  - c) f(200,400) = 15·10⁻⁴ h⁻¹
  - d) z(100,200) = 5·10⁻⁴ h⁻¹
- **Bifate de student:** T4: b; T5: b, c
- **Răspuns corect:** b)
- **Dovada:**
  - Moodle: T4 notă maximă cu exact {b}; T5 {b, c} → 0.
  - b) f(100,200) = 5/(100·100) = 5,00·10⁻⁴ ✓
  - c) f(200,400) = 15/(100·200) = 7,5·10⁻⁴ ✗ (15·10⁻⁴ ar rezulta împărțind la 100 h în loc de 200 h)
  - a) z(200,400) = 15/(90·200) = 8,33·10⁻⁴ ✗
  - d) z(100,200) = 5/(95·100) = 5,26·10⁻⁴ ✗
- **Feedback profesor:** —
- **Încredere:** mare

### Q18. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 100 de componente electronice (r_cum este numărul cumulat de defectări): t(h) = 100, 200, 300, 400; r_cum = 10, 15, 20, 25. Se pot calcula:
- **Apariții:**
  - T2/Q16 (p.18) – 0,00/2,00 – Complete
  - T3/Q20 (p.26) – 2,00/2,00 – Complete
- **Figură:** tabel t(h): 100 | 200 | 300 | 400; r_cum: 10 | 15 | 20 | 25
- **Variante:**
  - a) F(300) = 0,8
  - b) t₀,₁ = 100 h
  - c) t₀,₁ = 10
  - d) R(400) = 0,25
- **Bifate de student:** T2: d; T3: b
- **Răspuns corect:** b) t₀,₁ = 100 h
- **Dovada:**
  - Moodle: T3 notă maximă cu exact {b}; T2 {d} → 0.
  - a) F̂(300) = 20/100 = 0,2 ✗
  - d) R̂(400) = 0,75 ✗
  - b) t₀,₁: n·α = 10 defectări, atinse la 100 h ✓
  - c) „t₀,₁ = 10" e fără unitate și cu valoare greșită ✗
- **Feedback profesor:** —
- **Încredere:** mare

### Q19. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 100 de componente electronice (r_cum este numărul cumulat de defectări): t(h) = 100, 200, 300, 400; r_cum = 10, 15, 20, 25. Se pot calcula:
- **Apariții:**
  - T4/Q8 (p.30) – 0,00/2,00 – Complete
  - T5/Q11 (p.38) – 0,00/2,00 – Complete
- **Figură:** tabel t(h): 100 | 200 | 300 | 400; r_cum: 10 | 15 | 20 | 25
- **Variante:**
  - a) t₀,₂ = 20
  - b) t₀,₂ = 300 h
  - c) R(200) = 0,15
  - d) F(400) = 0,25
- **Bifate de student:** T4: c; T5: c
- **Răspuns corect:** b), d)
- **Dovada:**
  - b) t₀,₂: n·α = 20 defectări, atinse la 300 h ✓
  - d) F̂(400) = 25/100 = 0,25 ✓
  - c) R̂(200) = 85/100 = 0,85 ✗ (0,15 este F̂(200))
  - a) „t₀,₂ = 20" ✗
  - Moodle: {c} → 0 de două ori, concordant cu calculul.
  - Metoda pentru t_α e confirmată de Moodle la Q15 și Q18.
- **Feedback profesor:** —
- **Încredere:** mare (calcul; nu există o confirmare Moodle pozitivă directă)

### Q20. Testul Kolmogorov-Smirnov se folosește pentru:
- **Apariții:** T1/Q13 (p.7) – 2,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) testarea legii de distribuție a momentelor de defectare, estimată pe baza datelor experimentale
  - b) proiectarea unui plan de control statistic la recepție prin atribute
  - c) calculul indicatorilor de fiabilitate în etapa de proiectare
  - d) calculul estimatelor punctuale ale indicatorilor de fiabilitate pe baza datelor experimentale
- **Bifate de student:** T1: a
- **Răspuns corect:** a)
- **Dovada:**
  - Moodle: 2/2 cu exact {a}.
  - Testul K-S este un test de concordanță care verifică legea de distribuție.
- **Feedback profesor:** —
- **Încredere:** mare

### Q21. Calculul previzional de fiabilitate implică:
- **Apariții:** T1/Q14 (p.8) – 0,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) analiza modurilor și mecanismelor de defectare ale unui sistem
  - b) controlul indicatorilor de fiabilitate pe fluxul fabricației unui sistem
  - c) determinarea indicatorilor de fiabilitate prin metode parametrice și neparametrice
  - d) determinarea indicatorilor de fiabilitate pornind de la modelele funcțional și de fiabilitate ale sistemului
- **Bifate de student:** T1: c, d
- **Răspuns corect (probabil):** d)
- **Dovada:**
  - Moodle: {c, d} diferă de cheie.
  - Curs 3: fiabilitatea previzională se determină din faza de proiectare (model funcțional → diagramă de fiabilitate + λ din catalog).
  - Metodele parametrice/neparametrice prelucrează date experimentale (fiabilitate experimentală), deci c) e greșit. Asta explică nota 0.
  - a) ține de AMDEC/fizica defectelor, b) de controlul pe flux.
  - Rămâne totuși posibil ca a) să fie și ea în cheie.
- **Feedback profesor:** —
- **Încredere:** medie

# III. Modele structurale de fiabilitate

**Figura D1** (folosită la Q22, Q23, Q24): IN → **A** → [bloc paralel] → **E** → OUT.
- Ramura superioară a blocului paralel: **B**.
- Ramura inferioară: **C** și **D** în serie.
- Formula: A serie (B ∥ (C–D)) serie E.

### Q22. Se consideră diagrama de fiabilitate de mai jos, unde R_A =…= R_E = 0,8. Pentru sistemul considerat rezultă funcția de nonfiabilitate:
- **Apariții:**
  - T2/Q5 (p.14) – 3,00/3,00 – Complete
  - T3/Q9 (p.23) – 0,00/3,00 – Complete
- **Figură:** Figura D1
- **Variante:**
  - a) F_S = 0,306
  - b) F_S = 0,406
  - c) F_S = 0,606
  - d) F_S = 0,506
- **Bifate de student:** T2: b; T3: d
- **Răspuns corect:** b) F_S = 0,406
- **Dovada:**
  - Moodle: T2 notă maximă cu exact {b}; T3 {d} → 0.
  - R_CD = 0,8² = 0,64
  - R_{B∥CD} = 1 − 0,2·0,36 = 0,928
  - R_S = 0,8·0,928·0,8 = 0,59392
  - F_S = 1 − R_S = **0,40608**
- **Feedback profesor:** —
- **Încredere:** mare

### Q23. Se consideră diagrama de fiabilitate de mai jos, unde R_A =…= R_E = 0,8. Pentru sistemul considerat rezultă funcția de fiabilitate:
- **Apariții:**
  - T4/Q5 (p.29) – 3,00/3,00 – Complete
  - T5/Q2 (p.35) – 3,00/3,00 – Complete
- **Figură:** Figura D1
- **Variante:**
  - a) R_S = 0,694
  - b) R_S = 0,494
  - c) R_S = 0,394
  - d) R_S = 0,594
- **Bifate de student:** T4: d; T5: d
- **Răspuns corect:** d) R_S = 0,594
- **Dovada:**
  - Moodle: de 2 ori notă maximă cu exact {d}.
  - R_S = 0,8 · [1 − 0,2·(1 − 0,64)] · 0,8 = **0,59392** (calculul de la Q22).
- **Feedback profesor:** —
- **Încredere:** mare

### Q24. Se consideră diagrama de fiabilitate de mai jos, unde R_A =…= R_E = 0,8. Pentru sistemul considerat rezultă funcția de nonfiabilitate: (varianta din 27 mai)
- **Apariții:** T1/Q5 (p.3) – Not answered – Marked out of 3,00
- **Figură:** Figura D1 (aceeași imagine)
- **Variante:**
  - a) F_S = 0,3566
  - b) F_S = 0,2576
  - c) F_S = 0,4566
  - d) F_S = 0,5166
- **Bifate de student:** nimic
- **Răspuns corect:** valoarea corectă este F_S = 0,40608, care **nu este printre variante**.
  - Singura variantă cu o derivare coerentă este **b) 0,2576** = 1 − 0,8·0,928, adică rezultatul obținut dacă lipsește unul dintre elementele serie A sau E.
  - Dacă întrebarea apare identic, merită verificate datele din enunț sau din figură. Altfel, b) este o ghicire (un răspuns greșit dă oricum 0, ca unul lipsă).
- **Dovada:**
  - Calculul de la Q22.
  - Am căutat prin forță brută R_i ∈ {0,70; 0,75; …; 0,95} pentru fiecare element: nicio combinație „curată" nu dă 0,3566, 0,4566 sau 0,5166.
  - Nu există dovadă Moodle.
- **Feedback profesor:** —
- **Încredere:** mică

### Q25. Modelul structural de fiabilitate alăturat reprezintă:
- **Apariții:**
  - T1/Q6 (p.4) – 0,00/1,00 – Complete
  - T2/Q20 (p.19) – 1,00/1,00 – Complete
  - T3/Q4 (p.21) – 0,00/1,00 – Complete
  - T4/Q9 (p.31) – 1,00/1,00 – Complete
  - T5/Q14 (p.39) – 1,00/1,00 – Complete
- **Figură:** **punte** (bridge).
  - „In" intră într-un nod stânga, iar din nodul dreapta iese „Out".
  - Ramura de sus: **R_A** apoi **R_B**. Ramura de jos: **R_C** apoi **R_D**.
  - **R_E** este vertical, între nodul dintre R_A și R_B și nodul dintre R_C și R_D.
- **Variante:**
  - a) diagrama de fiabilitate a unui subsistem nedecompozabil - poate fi soluționată utilizând teorema probabilității totale (Bayes)
  - b) schema unui circuit electric (Rᵢ = rezistențe) - poate fi soluționată pe baza legii lui Ohm
  - c) diagrama de fiabilitate a unui subsistem nedecompozabil - poate fi soluționată utilizând transfigurările triunghi - stea
  - d) diagrama de fiabilitate a unui subsistem nedecompozabil - poate fi soluționată utilizând teorema Kolgomorov-Smirnov
- **Bifate de student:** T1: c, d; T2: c, a; T3: a; T4: a, c; T5: a, c
- **Răspuns corect:** a), c)
- **Dovada:**
  - Moodle: T2, T4, T5 notă maximă cu exact {a, c}; T3 doar {a} → 0; T1 {c, d} → 0.
  - Rezolvare Bayes pe R_E: R = R_E·(1−F_A F_C)(1−F_B F_D) + (1−R_E)·[1−(1−R_A R_B)(1−R_C R_D)].
  - Pentru elemente egale p: R = 2p⁵ − 5p⁴ + 2p³ + 2p². La p = 0,8: R = 0,91136.
- **Feedback profesor:** —
- **Încredere:** mare

**Figura D2** (folosită la Q26, Q27). Toate conexiunile sunt fără puncte de nod:
1. IN – **A** – nodul N1.
2. Din N1 pleacă două căi:
   - sus: **B** până la nodul N2;
   - jos: blocul **C ∥ (D–E serie)** până la nodul N3.
3. **F** este vertical, între N2 (sus) și N3 (jos).
4. Din N2: **G** până la nodul N4.
5. Din N3: blocul **(H–I serie) ∥ (J–K serie)** până la același nod N4.
6. N4 intră în blocul final: **[L ∥ (M–N serie) ∥ O] ∥ (P–Q serie)**.
   - Liniile lui L și O formează o buclă.
   - Linia M–N traversează verticalele buclei și se leagă de verticalele exterioare.
7. Din blocul final iese OUT.

### Q26. Pentru diagrama de fiabilitate de mai jos: Sunt legături minimale următoarele combinații:
- **Apariții:**
  - T2/Q15 (p.17) – 2,00/2,00 – Complete
  - T3/Q2 (p.20) – 2,00/2,00 – Complete
- **Figură:** Figura D2
- **Variante:**
  - a) ACFGM
  - b) ABGO
  - c) ADEJKL
  - d) ABGFHIL
- **Bifate de student:** T2: b, c; T3: c, b
- **Răspuns corect:** b) ABGO, c) ADEJKL
- **Dovada:**
  - Moodle: de 2 ori notă maximă cu exact {b, c}.
  - b) ABGO este o cale IN–A–B–G–O–OUT, minimală ✓
  - c) ADEJKL este o cale A–D–E–J–K–L, minimală ✓
  - a) ACFGM nu e legătură: M e în serie cu N, deci N lipsește (ACFGMN ar fi legătură) ✗
  - d) ABGFHIL nu e minimală, pentru că include ABGL ✗
  - Enumerarea în Python găsește 36 de legături minimale: ABGL, ABGO, ABGMN, ABGPQ, ACFGL, …, ADEJKL, ….
- **Feedback profesor:** —
- **Încredere:** mare

### Q27. Pentru diagrama de fiabilitate de mai jos: Sunt tăieturi minimale următoarele combinații:
- **Apariții:**
  - T4/Q14 (p.32) – 2,00/2,00 – Complete
  - T5/Q13 (p.38) – 2,00/2,00 – Complete
- **Figură:** Figura D2. Variantele sunt imagini; bara înseamnă element defect.
- **Variante:**
  - a) L̄N̄ŌP̄
  - b) B̄C̄D̄
  - c) ĀB̄C̄Ē
  - d) ĀL̄M̄ŌQ̄ *(în T5 ordinea c/d e inversată)*
- **Bifate de student:** T4: a, b; T5: a, b
- **Răspuns corect:** a) L̄N̄ŌP̄, b) B̄C̄D̄
- **Dovada:**
  - Moodle: de 2 ori notă maximă cu exact {a, b}.
  - a) LNOP întrerupe L, ramura M–N (prin N), O și ramura P–Q (prin P): tăietură minimală ✓
  - b) BCD: după A, toate căile trec prin B, C sau D–E: tăietură minimală ✓
  - c) și d) conțin A, iar A singur este o tăietură minimală, deci nu sunt minimale ✗
  - Tăieturi minimale de ordin ≤ 5 (Python): A, BCD, BCE, GHJ, GHK, GIJ, GIK, BFHJ, BFHK, BFIJ, BFIK, CDFG, CEFG, LMOP, LMOQ, LNOP, LNOQ.
  - Marcajele de mână (Ink) din PDF încercuiesc a) și b); sunt adnotări ulterioare.
- **Feedback profesor:** —
- **Încredere:** mare

### Q28. Se dă circuitul cu componente cu ratele de defectare constante cu timpul:
- **Apariții:** T1/Q19 (p.10) – 0,00/2,00 – Complete
- **Figură:** etaj amplificator cu tranzistor bipolar T (NPN) în conexiune emitor comun. Total: 1 T, 4 R, 3 C.
  - Intrare: borna de intrare → **C** (cuplaj) → nodul bazei.
  - Baza: divizor format din **R** (sus, spre linia de alimentare) și **R** (jos, spre linia de masă).
  - Colector: **R** spre linia de sus și **C** de cuplaj spre borna de ieșire.
  - Emitor: **R** spre masă, cu **C** (decuplare) în paralel.
- **Variante:**
  - a) modelul de fiabilitate este de tip serie, rata defectărilor este suma ratelor de defectare ale elementelor componente
  - b) modelul de fiabilitate este de tip mixt, rata defectărilor este media armonica a ratelor de defectare ale elementelor componente
  - c) modelul de fiabilitate este de tip serie, rata defectărilor este produsul ratelor de defectare ale elementelor componente
  - d) modelul de fiabilitate este de tip mixt, rata defectărilor este suma ratelor de defectare ale elementelor componente
- **Bifate de student:** T1: c
- **Răspuns corect (probabil):** a)
- **Dovada:**
  - Moodle: {c} diferă de cheie.
  - Defectarea oricărei componente (întrerupere sau scurtcircuit) scoate etajul din funcțiune. Modelul de fiabilitate este deci de tip **serie**, indiferent de topologia electrică (C_E ∥ R_E e paralel electric, dar serie în fiabilitate).
  - Pentru serie: R_S = ∏e^{−λᵢt} = e^{−(Σλᵢ)t} ⇒ λ_S = Σλᵢ. Varianta c) („produsul") e deci falsă, concordant cu nota 0.
  - „Mixt + suma" e incoerent, pentru că la un model mixt rata nu e constantă și nu e o sumă.
  - Evidențierea galbenă (adnotare) pune d), dar nu e dovadă Moodle.
- **Feedback profesor:** —
- **Încredere:** medie

### Q29. Sunt modele de fiabilitate bazate pe insucces (defectare):
- **Apariții:**
  - T1/Q16 (p.9) – 0,00/1,00 – Complete
  - T2/Q14 (p.17) – 1,00/1,00 – Complete
  - T3/Q5 (p.21) – 1,00/1,00 – Complete
- **Figură:** —
- **Variante:**
  - a) arborii de defectare
  - b) AMDEC / FMEA
  - c) arborii de evenimente
  - d) modelele structurale de fiabilitate *(doar T1)* / d′) rețelele Petri *(T2, T3)*
- **Bifate de student:** T1: a; T2: b, a; T3: a, b
- **Răspuns corect:** a), b)
- **Dovada:**
  - Moodle: T2 și T3 notă maximă cu exact {a, b}; T1 doar {a} → 0 (lipsea AMDEC).
  - Cursurile 4/5: „Modele de fiabilitate bazate pe defectare (insucces): AMDEC / FMEA - FMECA, Arbori de defectare, Diagrame cauză-efect".
  - Arborii de evenimente, rețelele Petri și modelele structurale (diagrame/grafuri) sunt modele bazate pe succes.
- **Feedback profesor:** —
- **Încredere:** mare

### Q30. Sunt modele de fiabilitate bazate pe succes (buna funcționare):
- **Apariții:**
  - T4/Q7 (p.30) – 2,00/2,00 – Complete
  - T5/Q4 (p.36) – 2,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) grafurile de fiabilitate
  - b) FMECA
  - c) diagramele cauză-efect
  - d) diagramele de fiabilitate
- **Bifate de student:** T4: a, d; T5: d, a
- **Răspuns corect:** a), d)
- **Dovada:**
  - Moodle: de 2 ori notă maximă cu exact {a, d}.
  - Concordă cu clasificarea din curs (FMECA și cauză-efect sunt modele bazate pe insucces).
- **Feedback profesor:** —
- **Încredere:** mare

### Q31. O diagramă cauză-efect este o combinație între:
- **Apariții:**
  - T4/Q16 (p.33) – 1,00/1,00 – Complete
  - T5/Q15 (p.39) – 1,00/1,00 – Complete
- **Figură:** —
- **Variante:**
  - a) arborii de defectare și grafurile de fiabilitate
  - b) arborii de evenimente și rețelele Petri
  - c) arborii de evenimente și arborii de defectare
  - d) arborii de defectare și diagramele de fiabilitate
- **Bifate de student:** T4: c; T5: c
- **Răspuns corect:** c)
- **Dovada:**
  - Moodle: de 2 ori notă maximă cu exact {c}.
  - Curs 4: „Combinație între arborii de evenimente și arborii de defectare".
- **Feedback profesor:** —
- **Încredere:** mare

### Q32. Cu arborele de defectare se poate face:
- **Apariții:** T1/Q4 (p.3) – 0,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) o evaluare calitativă a procesului de diagnoză pentru sistemul considerat
  - b) o evaluare cantitativă a probabilității de apariție a unui eveniment critic
  - c) o evaluare a cauzelor apariției unui eveniment critic din sistemul analizat
  - d) o modelare a funcției de fiabilitate a sistemului analizat
- **Bifate de student:** T1: c
- **Răspuns corect (probabil):** b), c)
- **Dovada:**
  - Moodle: {c} singur diferă de cheie, deci cheia mai conține cel puțin o variantă (dacă o conține pe c).
  - Curs 6: AD „stabilește relația între defectarea critică a sistemului (evenimentul critic) și mulțimea evenimentelor (defectărilor) primare" ⇒ c).
  - Curs 6: „Evaluarea calitativă și cantitativă a arborelui de defectare"; „Evaluarea cantitativă: calcule bazate pe probabilitățile de defectare, P(1∩2) = P(1)P(2), P(1∪2) = P(1)+P(2)−P(1)P(2)" ⇒ b).
  - Adnotatorul PDF a evidențiat {a, c}, fără confirmare.
  - d) e posibilă și ea (AD este un model de fiabilitate bazat pe insucces). Rămâne nesigur.
- **Feedback profesor:** —
- **Încredere:** mică

# IV. Controlul calității

### Q33. Controlul calității prin atribute presupune că:
- **Apariții:**
  - T1/Q3 (p.2) – 1,00/1,00 – Complete
  - T2/Q10 (p.15) – 0,00/1,00 – Complete
  - T3/Q3 (p.21) – 0,00/1,00 – Complete
  - T4/Q13 (p.32) – 1,00/1,00 – Complete
  - T5/Q19 (p.40) – 0,00/1,00 – Complete
- **Figură:** —
- **Variante:**
  - a) se face un control 100% asupra calității produselor
  - b) niciunul dintre răspunsuri
  - c) produsele se controlează prin eșantionare *(T1)* / calitatea produselor se controlează prin eșantionare *(T2–T5)*
  - d) se ia o decizie binară (corespunzător / necorespunzător) asupra calității produselor
- **Bifate de student:** T1: d; T2: d, c; T3: d, c; T4: d; T5: c, d
- **Răspuns corect:** d) — **doar** decizia binară
- **Dovada:**
  - Moodle: T1 și T4 notă maximă cu exact {d}; T2, T3 și T5 au bifat {c, d} și au primit 0.
  - Deci eșantionarea nu e în cheie: controlul prin atribute poate fi și 100%, iar ce îl definește este decizia binară.
- **Feedback profesor:** —
- **Încredere:** mare

### Q34. Caracteristica operativă a planului de control de recepție atributiv prin sondaj:
- **Apariții:**
  - T1/Q8 (p.5) – 2,00/2,00 – Complete
  - T2/Q17 (p.18) – 0,00/2,00 – Complete
  - T3/Q15 (p.25) – 0,00/2,00 – Complete
  - T4/Q15 (p.33) – 0,00/2,00 – Complete
  - T5/Q7 (p.37) – 2,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) este cu atât mai abruptă cu cât controlul este mai puțin sever
  - b) reprezintă variația probabilității de respingere a lotului în funcție de proporția de defecte din lot
  - c) este cu atât mai abruptă cu cât controlul este mai sever
  - d) reprezintă variația probabilității de acceptare a lotului în funcție de proporția de defecte din lot
- **Bifate de student:** T1: c, d; T2: a, d; T3: d; T4: b, c; T5: c, d
- **Răspuns corect:** c), d)
- **Dovada:**
  - Moodle: T1 și T5 notă maximă cu exact {c, d}.
  - T3 doar {d} → 0 (notare all-or-nothing).
  - T2 {a, d} și T4 {b, c} → 0.
  - Curs 2: CO = P_acceptare(p); CO ideală corespunde controlului 100%.
- **Feedback profesor:** —
- **Încredere:** mare

### Q35. Normativul MIL-STD-105 / ISO 2859 se referă la:
- **Apariții:**
  - T1/Q12 (p.7) – 2,00/2,00 – Complete
  - T2/Q8 (p.15) – 2,00/2,00 – Complete
  - T3/Q18 (p.26) – 2,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) controlul statistic al calității la recepție prin măsurare
  - b) controlul progresiv al calității prin măsurare
  - c) controlul statistic al calității la recepție prin atribute
  - d) controlul statistic pe flux al calității prin atribute *(T1)* / controlul pe flux al calității prin atribute *(T2, T3)*
- **Bifate de student:** T1: c; T2: c; T3: c
- **Răspuns corect:** c)
- **Dovada:**
  - Moodle: de 3 ori notă maximă cu exact {c}.
  - Curs 2: MIL-STD-105E / ISO 2859 = prin atribute; MIL-STD-414 / ISO 3951 = prin măsurare; MIL-STD-1235C = secvențial (producție continuă).
- **Feedback profesor:** —
- **Încredere:** mare

### Q36. Conform normativului MIL-STD-105E / ISO 2859 se definesc un număr de:
- **Apariții:**
  - T2/Q1 (p.12) – 2,00/2,00 – Complete
  - T3/Q16 (p.25) – 2,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) 9 niveluri de control (4 generale, 5 speciale)
  - b) 5 niveluri de control (2 generale, 3 speciale)
  - c) 7 niveluri de control (3 generale, 4 speciale)
  - d) 4 niveluri de control (2 generale, 2 speciale)
- **Bifate de student:** T2: c; T3: c
- **Răspuns corect:** c)
- **Dovada:**
  - Moodle: de 2 ori notă maximă cu exact {c}.
  - Curs 2: „3 niveluri de control generale (I, II, III) şi 4 niveluri speciale (S1, S2, S3, S4)".
- **Feedback profesor:** —
- **Încredere:** mare

### Q37. Pentru proiectarea unui plan de control statistic prin atribute cu ajutorul lui MIL-STD-105 trebuie cunoscute:
- **Apariții:** T1/Q18 (p.10) – 2,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) N - volum lot, tα - cuantila timpului de funcționare, N_C - nivel de control, AQL, β - risc cumpărător
  - b) N_C - nivel de control, n - volum eșantion, AQL, β - risc cumpărător
  - c) N - volum lot, AQL, N_C - nivel de control, tip sondaj, severitate control
  - d) niciunul dintre răspunsuri
- **Bifate de student:** T1: c
- **Răspuns corect:** c)
- **Dovada:**
  - Moodle: 2/2 cu exact {c}.
  - Curs 2: se specifică N, Nc și AQL, plus tipul sondajului și severitatea (normal/sever/redus).
  - Din standard rezultă n, A și R, deci n nu este o dată de intrare.
- **Feedback profesor:** —
- **Încredere:** mare

### Q38. Într-un plan de control cu sondaj dublu, care este relația dintre numărul de acceptare (A) și numărul de respingere (R) pentru ultima etapă a planului?
- **Apariții:** T1/Q17 (p.9) – 2,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) R ≥ A+1
  - b) R = 2·A
  - c) R = A+1
  - d) niciunul din răspunsurile enunțate
- **Bifate de student:** T1: c
- **Răspuns corect:** c) R = A+1
- **Dovada:**
  - Moodle: 2/2 cu exact {c}.
  - La ultima etapă decizia trebuie să fie obligatoriu acceptare sau respingere, deci R₂ = A₂ + 1.
- **Feedback profesor:** —
- **Încredere:** mare

### Q39. Pentru un televizor cu tub cinescop, implozia tubului cinescop constituie:
- **Apariții:**
  - T4/Q1 (p.28) – 2,00/2,00 – Complete
  - T5/Q3 (p.36) – 2,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) un defect critic pentru care AQL se alege în gama [0,1…0,4 %]
  - b) un defect major pentru care AQL se alege în gama [0,1…0,4 %]
  - c) un defect major pentru care AQL se alege în gama [1,5…4 %]
  - d) un defect critic pentru care AQL se alege în gama [1,5…4 %]
- **Bifate de student:** T4: a; T5: a
- **Răspuns corect:** a)
- **Dovada:**
  - Moodle: de 2 ori notă maximă cu exact {a}.
  - Tabelul din Curs 2:

    | Tip defect | Definiție | AQL |
    |---|---|---|
    | critic | efecte grave asupra sistemului, mediului sau oamenilor | 0,1 (0,01)…0,4 % |
    | major | reduce semnificativ utilizarea | 0,4…1 % |
    | minor tip A | reduce puțin utilizarea | 1,5…4 % |
    | minor tip B | estetic | 4…10 % |
- **Feedback profesor:** —
- **Încredere:** mare

### Q40. Pentru un televizor, lipsa imaginii constituie:
- **Apariții** (în T2 enunțul e scris cu font normal, nu îngroșat):
  - T2/Q9 (p.15) – 2,00/2,00 – Complete
  - T3/Q10 (p.23) – 2,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) un defect minor tip A pentru care AQL se alege în gama [1,5…4 %]
  - b) un defect major pentru care AQL se alege în gama [1,5…4 %]
  - c) un defect major, pentru care AQL se alege în gama [0,4…1,5 %]
  - d) un defect critic pentru care AQL se alege în gama [0,1…0,4 %]
- **Bifate de student:** T2: d; T3: d
- **Răspuns corect** (cheia Moodle din 2021 pentru această formulare): d) defect critic [0,1…0,4 %]
- **Dovada:**
  - Moodle: de 2 ori notă maximă cu exact {d}.
  - Coroborare: în `CAF_GRILE_2 (text din Drive).txt` (ianuarie 2021, OCR), aceeași formulare apare „Correct, 2/2", cu marcajul „v" lângă varianta „critic".
  - **CONFLICT 1:** teoria din curs („Defecte majore: reduc semnificativ utilizarea sistemului — AQL 0,4…1 %") indică c).
  - **CONFLICT 2:** în varianta din 27 mai (Q41), bifarea doar a „critic" a luat 0.
  - Dacă cheia a fost corectată între timp, răspunsul ar fi c).
- **Feedback profesor:** —
- **Încredere:** medie

### Q41. Pentru un televizor, lipsa imaginii: (varianta din 27 mai; variantele încep cu „constituie …")
- **Apariții:** T1/Q20 (p.11) – 0,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) constituie un defect major pentru care AQL se alege în gama [1,5…4 %]
  - b) constituie un defect minor tip A pentru care AQL se alege în gama [1,5…4 %]
  - c) constituie un defect major, pentru care AQL se alege în gama [0,4…1,5 %]
  - d) constituie un defect critic pentru care AQL se alege în gama [0,1…0,4 %]
- **Bifate de student:** T1: d
- **Răspuns corect (probabil):** c) defect major, AQL [0,4…1,5 %]
- **Dovada:**
  - Moodle: {d} diferă de cheie.
  - Curs 2: lipsa imaginii reduce semnificativ utilizarea, deci e defect major, cu AQL 0,4…1(,5) %. Rezultă c).
  - Evidențierea galbenă pe d) e contrazisă de notă.
- **Feedback profesor:** —
- **Încredere:** mică

# V. Standarde

### Q42. Standardul ISO 9000 este utilizat pentru:
- **Apariții:**
  - T2/Q11 (p.16) – 0,00/1,00 – Complete
  - T3/Q17 (p.25) – 0,00/1,00 – Complete
- **Figură:** —
- **Variante:**
  - a) niciunul dintre celelalte răspunsuri
  - b) certificarea sistemului de management al calității unei companii
  - c) certificarea calității produselor unei companii
  - d) specificarea terminologiei pentru certificarea sistemului de management al securității IT al unei companii
- **Bifate de student:** T2: c; T3: a
- **Răspuns corect (prin eliminare, probabil):** d)
- **Dovada:**
  - Moodle în caf.pdf: {c} → 0 și {a} → 0.
  - Coroborare externă: în `CAF_GRILE_2 (text din Drive).txt` (ianuarie 2021, OCR), ISO 9000 apare „Incorrect 0/1" de două ori, cu „x" imediat după varianta b). Deci {b} singur a fost și el respins.
  - Rămâne d) ca singura variantă simplă neeliminată.
  - Explicația plauzibilă: întrebarea a fost clonată din cea despre ISO 27000 (Q44). ISO 9000:2015 este „Sisteme de management al calității. Principii fundamentale și vocabular" (Curs 1), adică terminologie, iar textul variantei a rămas cu „securității IT".
  - Atenție: Curs 1 numește familia ISO 9000 „certificarea sistemelor de management al calității", ceea ce ar susține b) — dar b) a fost respinsă în ianuarie 2021.
- **Feedback profesor:** —
- **Încredere:** mică

### Q43. Standardul ISO 9001 este utilizat pentru:
- **Apariții:**
  - T4/Q11 (p.31) – 2,00/2,00 – Complete
  - T5/Q16 (p.39) – 2,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) atât pentru certificarea calității produselor unei companii, cât și pentru certificarea sistemului de management al calității unei companii
  - b) certificarea calității produselor unei companii
  - c) certificarea sistemului de management al calității unei companii
  - d) niciunul dintre celelalte răspunsuri
- **Bifate de student:** T4: c; T5: c
- **Răspuns corect:** c)
- **Dovada:**
  - Moodle: de 2 ori notă maximă cu exact {c}.
  - ISO 9001 = „Sisteme de management al calității. Cerințe" (Curs 1).
- **Feedback profesor:** —
- **Încredere:** mare

### Q44. Standardul ISO 27000 este utilizat pentru:
- **Apariții:**
  - T4/Q3 (p.29) – 1,00/1,00 – Complete
  - T5/Q9 (p.37) – 0,00/1,00 – Complete
- **Figură:** —
- **Variante:**
  - a) certificarea calității și securității produselor unei companii
  - b) niciunul dintre răspunsuri
  - c) specificarea terminologiei pentru certificarea sistemului de management al securității IT al unei companii
  - d) certificarea sistemului de management al securității IT al unei companii
- **Bifate de student:** T4: c; T5: d
- **Răspuns corect:** c)
- **Dovada:**
  - Moodle: T4 notă maximă cu exact {c}; T5 {d} → 0.
  - ISO 27000 = prezentare generală și vocabular. Certificarea se face după ISO 27001 (vezi Q45).
- **Feedback profesor:** —
- **Încredere:** mare

### Q45. Standardele ISO 27001 sunt utilizate pentru:
- **Apariții:**
  - T2/Q19 (p.19) – 2,00/2,00 – Complete
  - T3/Q12 (p.24) – 2,00/2,00 – Complete
- **Figură:** —
- **Variante:**
  - a) niciunul dintre celelalte răspunsuri
  - b) certificarea sistemului de management al securității IT al unei companii
  - c) atât pentru certificarea calității și securității produselor unei companii, cât și pentru certificarea sistemului de management al securității IT al unei companii
  - d) certificarea calității și securității produselor unei companii
- **Bifate de student:** T2: b; T3: b
- **Răspuns corect:** b)
- **Dovada:** Moodle: de 2 ori notă maximă cu exact {b}.
- **Feedback profesor:** —
- **Încredere:** mare
