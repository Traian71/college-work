# Banca de grile CAF – fragmentul A (grile_A.txt)

## Rezumat

- **Încercări văzute:** 6 complete (Î1–Î6, câte 20 de întrebări, toate din 18.01.2021) + antetul unei a 7-a încercări pe pagina 45 (trunchiată, fără întrebări).
  - La toate cele 6 încercări, suma punctajelor pe întrebări dă exact nota afișată (32, 23, 24, 28, 28, 31 din 40). Deci stările Correct/Incorrect au fost citite corect.
- **Întrebări distincte:** 30 de familii de întrebări (33 cu variantele numerice separate: Q2a/Q2b, Q6a/Q6b, Q8a/Q8b).
- **Două seturi de întrebări:** Î1–Î2 (cmid=167676) și Î3–Î6 (cmid=167697). Unele întrebări apar în ambele seturi.
- **Notarea este totul-sau-nimic:** în niciun fișier (A–D) nu apare starea „Partially correct”.
  - Exemplu: la Q9, șapte încercări (2 în A, 4 în B, plus Î4) au bifat doar „Bayes”, care este corect, și toate au luat 0.
  - Concluzie: trebuie bifate TOATE variantele din cheie și NUMAI ele.
- **Răspunsuri nesigure sau de reținut:**
  - **Q10** (tăieturi minimale, diagramă lipsă): variantele sunt imagini ilizibile.
    - Din grile_B (✓ U+F00C) știm doar că **exact 2 variante sunt corecte**.
    - **Care sunt cele două rămâne necunoscut.**
  - **Q6b** (tabel neparametric, „Se pot calcula”) – încredere **medie**.
    - Cheia probabilă: f̂(100,400) = 15·10⁻⁴ h⁻¹. Am dedus-o prin eliminare și prin analogie cu Q6a.
    - Prin calcul valoarea ar fi 6,67·10⁻⁴, deci nu se verifică.
  - **Q6a** (tabel neparametric, „Rezultă”) – cheia Moodle e **sigură**: f̂(100,200) și f̂(200,400) (✓ în grile_B, încercări Correct 3/3).
    - **ATENȚIE:** f̂(200,400) = 15·10⁻⁴ h⁻¹ CONTRAZICE calculul (corect ar fi 7,5·10⁻⁴). Se bifează după cheie.
  - **Q28** (ISO 9000) – încredere **medie**: „niciunul”, dedus prin eliminare.
    - Varianta „certificarea SMC” are ✗ de mai multe ori.
    - Nu am văzut ✓ pe nicio variantă.

## Convenții de citire a OCR-ului

- **Iconițele Moodle în grile_A:** acest fișier NU conține caracterele private U+F00C / U+F00D (am verificat: 0 apariții). Iconițele au supraviețuit doar ca litere:
  - „v”, „Vv”, „~”, „<a”, „vo”, „v7” = bifă verde: opțiunea a fost **bifată și este în cheie**;
  - „x”, „x*”, „*” = cruce roșie: opțiunea a fost **bifată și NU este în cheie**.
- Moodle afișează aceste iconițe numai lângă opțiunile bifate. În OCR, iconița apare aproape întotdeauna pe linia de **după** opțiunea ei. Am verificat pe zeci de cazuri. Excepție dovedită: Î6-Q11.
- **Confirmări din grile_B / grile_C:** acolo iconițele au rămas ca U+F00C (✓ = opțiune în cheie) și U+F00D (✗ = opțiune care nu e în cheie), pe linia de după opțiune. În text le notez „B✓ / B✗ / C✓ / C✗ (linia N)”. Le-am folosit ca dovadă principală acolo unde A nu are bife.
- Notație: „Î3-Q7 C 2/2” = încercarea 3, întrebarea 7, Correct, 2 din 2. „I 0/3” = Incorrect, 0 din 3.
- Exponenții sunt deseori distruși de OCR („10°”, „104”, „107”). I-am reconstituit din grile_B/C, unde exponenții apar pe linii separate.

### Tabelul încercărilor

| Încercare | attempt id | Pagini | Nota |
|---|---|---|---|
| Î1 | 299157 (cmid 167676) | 1–8 | 32/40 |
| Î2 | 299136 (cmid 167676) | 9–15 | 23/40 |
| Î3 | 299227 (cmid 167697) | 16–21 | 24/40 |
| Î4 | 299246 (cmid 167697, interfață RO) | 22–29 | 28/40 |
| Î5 | 299226 (cmid 167697) | 30–37 | 28/40 |
| Î6 | 299163 (cmid 167697, interfață RO) | 38–44 | 31/40 |
| (Î7) | – | 45 | doar antet, fără întrebări |

---

# A. Fiabilitate – calcule și indicatori

### Q1. Pentru o componentă electronică se cunoaște: R(t) = 3·exp(−λt) − 3·exp(−2λt) + exp(−3λt). Pe această bază se poate calcula:
- Apariții: Î1-Q1 C 3/3 · Î2-Q10 C 3/3 (v pe m = 11/(6λ)) · Î3-Q17 C 3/3 (v pe m = 11/(6λ)) · Î4-Q19 C 3/3 · Î5-Q5 C 3/3 · Î6-Q6 C 3/3
- Figură: –
- Variante:
  - dispersia timpului de bună funcționare: D = 16/(6λ)
  - media timpului de bună funcționare: m = 11/(6λ)
  - media timpului de bună funcționare: m = 9/(6λ)
  - media timpului de bună funcționare: m = 15/(6λ)
- **Răspuns corect:** media timpului de bună funcționare: m = 11/(6λ) (singura)
- Dovada:
  - Moodle: 6 din 6 încercări Correct, iar bifa v e pe m = 11/(6λ). Confirmări: B✓ (liniile 1741, 1923, 2937, 3023), C✓ (linia 297).
  - Calcul: m = ∫₀^∞ R dt = 3/λ − 3/(2λ) + 1/(3λ) = (18 − 9 + 2)/(6λ) = **11/(6λ)**.
  - D = 2∫ tR dt − m² = 49/(36λ²). Deci D = 16/(6λ) e greșit, inclusiv dimensional.
  - R(t) = 1 − (1 − e^(−λt))³, adică 3 elemente identice în paralel.
  - Moodle și calculul concordă.
- Încredere: mare

### Q2. Pentru o componentă electronică se cunoaște: f(t) = c₁·λ₁·exp(−λ₁t) + c₂·λ₂·exp(−λ₂t). Pe această bază se poate calcula: (două variante)

#### Q2a – variantă cu m și D
- Apariții: Î1-Q2 C 3/3 · Î2-Q14 I 0/3 (fără bife vizibile)
- Variante:
  - media timpului de bună funcționare: m = λ₁/(2c₁) + λ₂/(2c₂)
  - media timpului de bună funcționare: m = λ₁/c₁ + λ₂/c₂
  - dispersia timpului de bună funcționare: D = c₁/λ₁ + c₂/λ₂
  - media timpului de bună funcționare: m = c₁/λ₁ + c₂/λ₂
- **Răspuns corect:** m = c₁/λ₁ + c₂/λ₂ (singura)
- Dovada:
  - Calcul: m = ∫ t·f dt = c₁/λ₁ + c₂/λ₂.
  - D = 2c₁/λ₁² + 2c₂/λ₂² − m², deci varianta cu D e greșită.
  - Variantele cu λ/c au unitatea h⁻¹, deci nu pot fi o medie.
  - B✓ (liniile 2195, 2523, 3431) pe „m = c/λ + c/λ”. La linia 3431, „D = c/λ + c/λ” e nebifată, iar ✓ e pe m.
  - Moodle și calculul concordă.
- Încredere: mare

#### Q2b – variantă cu R(t) și F(t)
- Apariții: Î3-Q5 C 3/3 · Î4-Q14 C 3/3 (v pe R = c₁e^(−λ₁t) + c₂e^(−λ₂t)) · Î5-Q14 C 3/3 (v pe aceeași) · Î6-Q18 C 3/3
- Variante:
  - funcția de fiabilitate: R(t) = c₁·exp(−λ₁t) + c₂·exp(−λ₂t)
  - funcția de fiabilitate: R(t) = (c₁ + c₂)·exp(−λ₁t) + (c₁ + c₂)·exp(−λ₂t)
  - funcția de repartiție a timpului de funcționare: F(t) = c₁·exp(−λ₁t) + c₂·exp(−λ₂t)
  - funcția de repartiție a timpului de funcționare: F(t) = c₁·exp(−λ₁t) − c₂·exp(−λ₂t)
- **Răspuns corect:** R(t) = c₁·exp(−λ₁t) + c₂·exp(−λ₂t) (singura)
- Dovada:
  - Calcul: R(t) = ∫ₜ^∞ f = c₁e^(−λ₁t) + c₂e^(−λ₂t), iar F = 1 − R, deci niciuna dintre variantele cu F nu e corectă.
  - A doua variantă cu R dă R(0) = 2, deci e greșită.
  - Confirmări: B✓ (linia 1167), C✓ (linia 49) pe R(t) = c₁e + c₂e.
- Încredere: mare

### Q3. Dacă pentru o componentă – având legea uzuală de distribuție pentru componente electronice – media timpului de bună funcționare este de 10³ ore, abaterea medie pătratică a timpului de funcționare este:
- Apariții:
  - Î3-Q3 I 0/2 („*” = x pe 10⁶)
  - Î4-Q7 I 0/2 (x pe o opțiune „10°”)
  - Î5-Q15 I 0/2 (x pe o opțiune „10°”)
  - Î6-Q17 I 0/2 (x pe o opțiune „10°”)
- Figură: –
- Variante:
  - 10⁶ ore
  - 10 ore
  - 10³ ore
  - 10⁻⁶ ore
- **Răspuns corect:** 10³ ore
- Dovada:
  - Legea uzuală pentru componente electronice este legea exponențială, pentru care σ = m = 1/λ. Deci σ = 10³ ore.
  - Capcanele sunt 10⁶ (= D = m²) și 10⁻⁶.
  - Exponenții, din grile_B/C: enunțul are exponentul 3, iar opțiunile au exponenții {6, 3, −6, fără exponent}.
  - B✓ (linia 1417) și C✓ (linia 551, încercare Correct 2/2): în ambele, bifa cade pe poziția care, la maparea exponenților, corespunde lui 10³.
  - În A nimeni nu a răspuns corect.
- Încredere: mare

### Q4. Dacă pentru o componentă – având legea uzuală de distribuție pentru componente electronice – rata defectărilor este de 10⁻² ore⁻¹, cuantila de ordinul 0,2 a timpului de funcționare este:
- Apariții: Î1-Q19 C 3/3 („Vv” pe 10²·ln(1/0,8)) · Î2-Q1 I 0/3 (x pe ultima opțiune, probabil 10⁻²·ln(1/0,8))
- Figură: –
- Variante:
  - 10⁻²·ln(1/0,2) ore
  - 10²·ln(1/0,8) ore
  - 10⁻²·ln(1/0,8) ore
  - 10²·ln(1/0,2) ore
- **Răspuns corect:** 10²·ln(1/0,8) ore (≈ 22,3 h)
- Dovada:
  - Calcul: F(t) = 1 − e^(−λt) = 0,2, deci t₀,₂ = ln(1/0,8)/λ = 10²·ln(1/0,8) = 22,31 h.
  - B✓ (liniile 2115, 2439, 3117) pe „10^2·ln(1/0,8)”. Exponenții ordonați din B (−2, 2, 2, −2) confirmă.
  - Moodle și calculul concordă.
- Încredere: mare

### Q5. Indicatorul de fiabilitate t₀,₂ = 2000 h are semnificația:
- Apariții:
  - Î1-Q12 I 0/2 („Vv” pe 80 %, x pe „frecvența … 0,2”)
  - Î2-Q5 I 0/2
  - Î3-Q10 I 0/2 (v pe 80 %, „*” pe „frecvența”)
  - Î4-Q2 C 2/2 (v pe 80 %)
  - Î5-Q2 C 2/2
  - Î6-Q13 C 2/2
- Figură: –
- Variante:
  - sistemul poate fi garantat că funcționează 2000 h cu probabilitatea de 80 %
  - sistemul poate fi garantat că funcționează 2000 h cu probabilitatea de 20 %
  - frecvența defectărilor sistemului corespunzătoare unei durate a misiunii de 2000 h este de 0,2
  - media timpului de bună funcționare a sistemului este inferioară valorii de 2000 h
- **Răspuns corect:** sistemul poate fi garantat că funcționează 2000 h cu probabilitatea de 80 % (singura)
- Dovada:
  - Teorie: F(2000) = 0,2, deci R(2000) = 0,8.
  - „Frecvența” este o densitate, f, nu F.
  - Pentru legea exponențială, m ≈ 8963 h > 2000 h, deci „media inferioară” e falsă.
  - Confirmări: B✓ 80 % (liniile 1609, 2251, 2899, 3273); B✗ „frecvența” (liniile 2257, 2905, 3279); C✓ 80 % (linia 485); C✗ „frecvența” (linia 491).
- Încredere: mare

### Q6. Pe baza rezultatelor unei încercări de fiabilitate efectuate asupra unui eșantion de n = 100 de componente electronice (r_cum este numărul cumulat de defectări): (două variante)

Tabel (același în ambele variante):

| t (ore) | 100 | 200 | 300 | 400 |
|---|---|---|---|---|
| r_cum | 5 | 10 | 15 | 25 |

Calcul de referință (f̂ = Δr/(n·Δt); ẑ = Δr/(n(t)·Δt), cu n(t) = n − r(t) la ÎNCEPUTUL intervalului):

| interval | Δr | f̂ (h⁻¹) | ẑ (h⁻¹) |
|---|---|---|---|
| (0,100) | 5 | 5,00·10⁻⁴ | 5/(100·100) = 5,00·10⁻⁴ |
| (100,200) | 5 | 5,00·10⁻⁴ | 5/(95·100) = 5,26·10⁻⁴ |
| (200,400) | 15 | 7,50·10⁻⁴ | 15/(90·200) = 8,33·10⁻⁴ |
| (100,400) | 20 | 6,67·10⁻⁴ | 20/(95·300) = 7,02·10⁻⁴ |

**Unități (capcana profesorului):**
- Opțiunile f̂ sunt scrise cu unitatea h⁻¹, iar opțiunile ẑ apar cu unitatea „h”. Asta e confirmat de exponenții separați din grile_B/C: „−4 −1” la f, doar „−4” la z.
- O opțiune ẑ cu unitatea „h” **nu a fost niciodată în cheie**.
- Concluzie practică: la această întrebare, cheia pare să conțină opțiunile f̂ cu h⁻¹, chiar dacă valoarea numerică nu se verifică.

#### Q6a – „Rezultă:”
- Apariții:
  - Î1-Q9 I 0/3 și Î2-Q20 I 0/3 (fără bife lizibile în A).
  - **grile_B: B✓ pe f̂(100,200) ȘI B✓ pe f̂(200,400)** în trei încercări (liniile 1839/1843, 2809/2813, 3205/3209). Două dintre ele (attempt 299184 Q8 și încercarea cu Q2) sunt **Correct 3/3**.
- Variante:
  - ẑ(100,200) = 5·10⁻⁴ h
  - ẑ(200,400) = 15·10⁻⁴ h
  - f̂(100,200) = 5·10⁻⁴ h⁻¹
  - f̂(200,400) = 15·10⁻⁴ h⁻¹
- **Răspuns corect (cheia Moodle):** f̂(100,200) = 5·10⁻⁴ h⁻¹ **și** f̂(200,400) = 15·10⁻⁴ h⁻¹
- Dovada:
  - Cheia Moodle e dovedită: încercări Correct 3/3 cu exact aceste două bife, iar notarea e totul-sau-nimic.
  - Calculul confirmă f̂(100,200) = 5/(100·100) = 5·10⁻⁴ h⁻¹.
  - **Calculul NU confirmă f̂(200,400):** 15/(100·200) = 7,5·10⁻⁴ h⁻¹. Valoarea din cheie corespunde lui Δt = 100 h în loc de 200 h, deci probabil o greșeală a profesorului.
  - Moodle și calculul NU concordă pentru f̂(200,400). La examen se bifează după cheie.
  - Opțiunile ẑ sunt greșite: au unitatea h, iar valorile nu se verifică (5,26·10⁻⁴; 8,33·10⁻⁴).
- Încredere: mare pentru cheie (dovadă directă)

#### Q6b – „Se pot calcula:”
- Apariții:
  - Î3-Q18 I 0/3
  - Î4-Q15 I 0/3
  - Î5-Q9 I 0/3 (x pe ẑ(0,100) = 5·10⁻⁴ h)
  - Î6-Q9 I 0/3 (x pe f̂(0,100) = 15·10⁻⁴ h)
  - Confirmări: C✗ (linia 463) pe ẑ(0,100); B✗ (linia 1587) pe f̂(0,100).
  - Nicio bifă ✓ văzută în niciun fișier.
- Variante:
  - f̂(0,100) = 15·10⁻⁴ h
  - ẑ(0,100) = 5·10⁻⁴ h
  - ẑ(100,400) = 10⁻³ h
  - f̂(100,400) = 15·10⁻⁴ h⁻¹
- **Răspuns corect (probabil):** f̂(100,400) = 15·10⁻⁴ h⁻¹ (singura)
- Dovada:
  - Prin calcul, nicio variantă nu e corectă și ca valoare, și ca unitate:
    - f̂(0,100) = 5·10⁻⁴;
    - ẑ(0,100) = 5·10⁻⁴, dar unitatea afișată e „h”;
    - ẑ(100,400) = 7,02·10⁻⁴;
    - f̂(100,400) = 6,67·10⁻⁴.
  - Moodle a marcat ✗ pe ẑ(0,100) (de 2 ori) și pe f̂(0,100) (de 2 ori).
  - Singura opțiune scrisă cu h⁻¹ este f̂(100,400) = 15·10⁻⁴ h⁻¹, cu exact aceeași valoare „greșită” pe care cheia o acceptă la Q6a. Analogia cu Q6a (cheie = opțiunile f̂ cu h⁻¹, ẑ cu h niciodată în cheie) și faptul că întrebarea trebuie să aibă cel puțin o variantă corectă indică această opțiune.
  - ẑ(100,400) = 10⁻³ h are unitatea „h”, ca toate opțiunile ẑ, care nu au fost niciodată în cheie.
- Încredere: medie (dedus prin eliminare și analogie, fără ✓ direct; calculul nu confirmă valoarea)

### Q7. Comparând metodele neparametrice, respectiv parametrice de estimare a indicatorilor de fiabilitate, care dintre următoarele aserțiuni sunt valabile?
- Apariții:
  - Î1-Q4 C 2/2 (v pe „parametrice … valorificare”, v pe „parametrice … extrapolarea”)
  - Î2-Q4 C 2/2
  - Î3-Q4 I 0/2
  - Î4-Q11 C 2/2
  - Î5-Q8 I 0/2
  - Î6-Q1 C 2/2 (aceleași două bife)
- Figură: –
- Variante:
  - metodele neparametrice permit extrapolarea indicatorilor de fiabilitate pentru durate de timp diferite de durata încercării
  - metodele parametrice permit o mai bună valorificare a rezultatelor încercării
  - metodele parametrice permit extrapolarea indicatorilor de fiabilitate pentru durate de timp diferite de durata încercării
  - metodele neparametrice permit o mai bună valorificare a rezultatelor încercării
- **Răspuns corect:** cele două variante cu „parametrice”:
  - metodele parametrice permit o mai bună valorificare a rezultatelor încercării
  - metodele parametrice permit extrapolarea indicatorilor de fiabilitate pentru durate de timp diferite de durata încercării
- Dovada:
  - Încercări Correct cu exact aceste două bife.
  - Confirmări: B✓ (liniile 2139/2147, 2421/2429, 3355/3361); C✓ (liniile 317/325); B✗ (linia 1677) pe „neparametrice … valorificare”.
  - Teoria cursului: metodele neparametrice nu pot extrapola.
- Încredere: mare

### Q8. Se consideră diagrama de fiabilitate de mai jos, unde R_A = … = R_E = 0,8. (două variante)
- Figură: diagramă lipsă. Structura reconstituită din etichete și din potrivirea numerică exactă: **IN – A – [B ∥ (C – D)] – E – OUT**.

#### Q8a – „Pentru sistemul considerat rezultă funcția de fiabilitate:”
- Apariții: Î1-Q16 C 3/3 · Î2-Q18 C 3/3 (fără bife în A)
- Variante:
  - R_S = 0,494
  - R_S = 0,394
  - R_S = 0,694
  - R_S = 0,594
- **Răspuns corect:** R_S = 0,594
- Dovada:
  - R_S = R_A·R_E·[1 − (1 − R_B)(1 − R_C·R_D)] = 0,64·0,928 = 0,59392.
  - Confirmări: B✓ (liniile 2087, 2497, 3483) pe 0,594.
  - O punte completă cu 5 elemente ar da 0,911, care nu e printre variante.
  - Moodle și calculul concordă.
- Încredere: mare

#### Q8b – „Pentru sistemul considerat rezultă funcția de nonfiabilitate:”
- Apariții: Î3-Q13 C 3/3 (v pe 0,406) · Î4-Q5 C 3/3 · Î5-Q12 C 3/3 (v pe 0,406) · Î6-Q15 C 3/3 (v pe 0,406)
- Variante:
  - F_S = 0,606
  - F_S = 0,506
  - F_S = 0,306
  - F_S = 0,406
- **Răspuns corect:** F_S = 0,406
- Dovada:
  - F_S = 1 − 0,59392 = 0,40608.
  - Confirmări: B✓ (linia 1389), C✓ (linia 143).
  - Moodle și calculul concordă.
- Încredere: mare

### Q9. Modelul structural de fiabilitate alăturat reprezintă:
- Apariții:
  - Î1-Q20 I 0/1
  - Î2-Q3 I 0/1
  - Î3-Q9 I 0/1 (v doar pe Bayes)
  - Î4-Q18 I 0/1 (v doar pe Bayes)
  - Î5-Q7 I 0/1
  - Î6-Q3 C 1/1 (v pe Bayes ȘI v pe triunghi–stea)
- Figură: diagramă lipsă. Etichetele R_A, R_B, R_C, R_D, R_E, In, Out indică o **punte** (structură nedecompozabilă în serie–paralel).
- Variante:
  - diagrama de fiabilitate a unui subsistem nedecompozabil – poate fi soluționată utilizând transfigurările triunghi–stea
  - diagrama de fiabilitate a unui subsistem nedecompozabil – poate fi soluționată utilizând teorema Kolmogorov–Smirnov
  - schema unui circuit electric (Rᵢ = rezistențe) – poate fi soluționată pe baza legii lui Ohm
  - diagrama de fiabilitate a unui subsistem nedecompozabil – poate fi soluționată utilizând teorema probabilității totale (Bayes)
- **Răspuns corect:** cele două variante:
  - … nedecompozabil – teorema probabilității totale (Bayes)
  - … nedecompozabil – transfigurările triunghi–stea
- Dovada:
  - Î6 este Correct cu ambele bife.
  - În grile_B, patru încercări au B✓ doar pe Bayes (liniile 1343, 2027, 2693, 3165), iar toate patru sunt **Incorrect 0/1**. La fel Î3 și Î4 din A.
  - Bayes singur nu ajunge, deci trebuie bifată și varianta triunghi–stea.
  - Kolmogorov–Smirnov este un test de concordanță, nu se aplică aici.
- Încredere: mare

### Q10. Pentru diagrama de fiabilitate de mai jos: Sunt tăieturi minimale următoarele combinații:
- Apariții: Î1-Q11 C 2/2 · Î2-Q16 C 2/2
- Figură: diagramă lipsă. Probabil aceeași rețea cu blocuri A…Q ca la Q11.
- Variante: **ilizibile** (combinațiile de litere erau imagini).
  - Fragmente OCR în A: „rp”, „FY”, „wD”, „ALMOQ”, „SD”, „B”.
  - În grile_B apar fragmentele „LNOP”, „BCD”, „DFR”, „FATAD”.
- **Răspuns corect:** NECUNOSCUT.
  - Din grile_B (liniile 1981/1983, 2647/2649, 3263/3265: câte două ✓ consecutive, în încercări Correct 2/2) știm că **exact 2 dintre cele 4 variante sunt corecte**.
  - Care sunt cele două nu se poate determina fără imagine.
- Încredere: mică (trebuie rezolvat din diagramă sau din alte surse)

### Q11. Pentru diagrama de fiabilitate de mai jos: Sunt legături minimale următoarele combinații:
- Apariții:
  - Î3-Q12 C 2/2 (v pe ADEJKL, v pe ABGO)
  - Î4-Q13 C 2/2 (v pe ABGO, v pe ADEJKL)
  - Î5-Q10 C 2/2 (v pe ABGO, v pe ADEJKL)
  - Î6-Q8 C 2/2
- Figură: diagramă lipsă (rețea cu blocuri A…Q).
- Variante:
  - ADEJKL
  - ABGFHIL
  - ABGO
  - ACFGM
- **Răspuns corect:** ABGO și ADEJKL
- Dovada: trei încercări Correct cu exact aceste două bife. Confirmări: B✓ (liniile 1485/1489), C✓ (liniile 33/37).
- Încredere: mare

### Q12. Sunt modele de fiabilitate bazate pe succes (bună funcționare):
- Apariții: Î1-Q15 C 2/2 · Î2-Q11 C 2/2 („~” = v pe grafuri, „Vv” pe diagrame)
- Variante:
  - FMECA
  - diagramele de fiabilitate
  - grafurile de fiabilitate
  - diagramele cauză–efect
- **Răspuns corect:** diagramele de fiabilitate și grafurile de fiabilitate
- Dovada: încercarea Correct cu aceste două bife. Confirmări: B✓ (liniile 2333/2341, 2837/2841, 3563/3569).
- Încredere: mare

### Q13. Sunt modele de fiabilitate bazate pe insucces (defectare):
- Apariții:
  - Î3-Q16 C 1/1 (v pe arborii de defectare, v pe AMDEC/FMEA)
  - Î4-Q3 C 1/1 (aceleași bife)
  - Î5-Q11 C 1/1 (aceleași bife)
  - Î6-Q20 C 1/1
- Variante:
  - arborii de defectare
  - AMDEC / FMEA
  - arborii de evenimente
  - rețelele Petri
- **Răspuns corect:** arborii de defectare și AMDEC / FMEA
- Dovada: trei încercări Correct cu aceste două bife. Confirmări: B✗ (linia 1699) pe „arborii de evenimente”; B✓ (linia 1703) și C✓ (linia 309) pe AMDEC.
- Încredere: mare

### Q14. O diagramă cauză–efect este o combinație între:
- Apariții: Î1-Q14 C 1/1 · Î2-Q19 C 1/1 (fără bife în A)
- Variante:
  - arborii de defectare și grafurile de fiabilitate
  - arborii de evenimente și arborii de defectare
  - arborii de evenimente și rețelele Petri
  - arborii de defectare și diagramele de fiabilitate
- **Răspuns corect:** arborii de evenimente și arborii de defectare
- Dovada: B✓ (liniile 2043, 2407, 3045) pe exact această variantă. Concordă cu definiția standard (cause–consequence diagram).
- Încredere: mare

### Q15. Care dintre următorii indicatori de fiabilitate are semnificația perioadei de garanție a sistemului?
- Apariții: Î1-Q13 C 2/2 (v pe cuantilă) · Î2-Q7 I 0/2
- Variante:
  - media timpului de bună funcționare
  - abaterea medie pătratică a timpului de funcționare
  - cuantila timpului de funcționare
  - frecvența defectărilor
- **Răspuns corect:** cuantila timpului de funcționare
- Dovada: bifa din încercarea Correct. Confirmări: B✓ (liniile 2267, 3037). Teorie: t_α este timpul garantat cu probabilitatea 1 − α.
- Încredere: mare

### Q16. Indicatorul de fiabilitate care se specifică în mod obligatoriu beneficiarului la cumpărarea unui sistem electronic este:
- Apariții:
  - Î3-Q19 C 2/2
  - Î4-Q1 C 2/2 (v pe cuantilă)
  - Î5-Q13 C 2/2 (v pe cuantilă)
  - Î6-Q16 I 0/2 („*” = x pe dispersie)
- Variante:
  - media timpului de bună funcționare
  - cuantila timpului de funcționare
  - funcția de fiabilitate a sistemului
  - dispersia timpului de funcționare
- **Răspuns corect:** cuantila timpului de funcționare (NU media)
- Dovada: două încercări Correct cu o singură bifă, pe cuantilă. Confirmări: B✓ (linia 1509) pe cuantilă; C✗ (linia 391) pe „funcția de fiabilitate”.
- Încredere: mare

### Q17. Indicatorul de fiabilitate caracteristic componentelor electronice (dat de catalog) este:
- Apariții: Î1-Q17 C 1/1 (v pe rata de defectare) · Î2-Q15 C 1/1
- Variante:
  - frecvența defectărilor
  - rata de defectare
  - funcția de fiabilitate
  - funcția de repartiție a timpului de funcționare
- **Răspuns corect:** rata de defectare
- Dovada: bifa din încercarea Correct. Confirmări: B✓ (liniile 2351, 2627, 3293).
- Încredere: mare

### Q18. O componentă de nivel de fiabilitate „grand-public” are:
- Apariții:
  - Î1-Q7 C 2/2
  - Î2-Q13 C 2/2
  - Î3-Q11 C 2/2 („vo” pe „mai mare”)
  - Î4-Q9 C 2/2 („Vv” pe „mai mare”)
  - Î5-Q19 C 2/2 (v pe „mai mare”)
  - Î6-Q7 C 2/2
- Variante (exponenți din grile_B, toți −6):
  - rata de defectare mai mică de 10⁻⁶ h⁻¹
  - funcția de fiabilitate mai mică de 0,99
  - rata de defectare mai mare de 10⁻⁶ h⁻¹
  - rata de defectare mai mică de 10⁻⁶ h (unitate greșită)
- **Răspuns corect:** rata de defectare mai mare de 10⁻⁶ h⁻¹
- Dovada: bife în încercări Correct. Confirmări: B✓ (liniile 1261, 1869, 2707, 3547), C✓ (linia 585). Clasele cursului: grand public λ > 10⁻⁶ h⁻¹.
- Încredere: mare

---

# B. Calitate, control statistic, standarde

### Q19. Calitatea și conformitatea:
- Apariții: Î1-Q10 C 2/2 · Î2-Q17 C 2/2 (fără bife în A)
- Variante:
  - sunt concepte identice
  - conformitatea este latura statică a calității
  - conformitatea este latura dinamică a calității
  - calitatea este latura statică a conformității
- **Răspuns corect:** conformitatea este latura statică a calității
- Dovada: B✓ (liniile 2853, 3371) pe „latura statică”; B✗ (linia 1943) pe „latura dinamică”. Concordă cu cursul: calitate = conformitate (static) + fiabilitate (dinamic).
- Încredere: mare

### Q20. Securitatea și siguranța în funcționare:
- Apariții: Î3-Q6 I 0/2 · Î4-Q16 I 0/2 · Î5-Q1 I 0/2 · Î6-Q12 C 2/2 (fără bife în A)
- Variante:
  - securitatea este componenta dinamică a siguranței în funcționare
  - siguranța în funcționare este componenta dinamică a securității
  - sunt concepte identice
  - sunt concepte diferite
- **Răspuns corect:** sunt concepte diferite (singura)
- Dovada:
  - C✓ (linia 365) pe „sunt concepte diferite”; B✗ (linia 1331) pe „siguranța în funcționare este componenta dinamică a securității”.
  - Teorie: siguranța în funcționare (dependability) cuprinde fiabilitatea, mentenabilitatea, disponibilitatea și securitatea. Securitatea nu este „componenta dinamică” a ei.
- Încredere: mare

### Q21. Caracteristica operativă a planului de control de recepție atributiv prin sondaj:
- Apariții:
  - Î1-Q3 C 2/2 (v pe „mai sever”, v pe „acceptare”)
  - Î2-Q12 I 0/2 (v doar pe „acceptare”)
  - Î3-Q20 I 0/2
  - Î4-Q20 C 2/2
  - Î5-Q20 C 2/2 („Vv” pe „mai sever”, v pe „acceptare”)
  - Î6-Q19 C 2/2
- Variante:
  - reprezintă variația probabilității de respingere a lotului în funcție de proporția de defecte din lot
  - este cu atât mai abruptă cu cât controlul este mai puțin sever
  - este cu atât mai abruptă cu cât controlul este mai sever
  - reprezintă variația probabilității de acceptare a lotului în funcție de proporția de defecte din lot
- **Răspuns corect:**
  - reprezintă variația probabilității de **acceptare** …
  - este cu atât mai abruptă cu cât controlul este **mai sever**
- Dovada:
  - Două încercări Correct cu aceste două bife.
  - Confirmări: B✓ (liniile 1799/1805, 2635/2639); B✗ (linia 1147) pe „mai puțin sever”; C✓ (linia 503) pe „acceptare”.
  - Î2 a bifat doar „acceptare” și a luat 0.
- Încredere: mare

### Q22. Controlul calității prin atribute presupune că:
- Apariții:
  - Î1-Q5 I 0/1 (x pe „100 %”)
  - Î2-Q8 I 0/1
  - Î3-Q2 I 0/1 („x*” pe „eșantionare”)
  - Î4-Q6 I 0/1
  - Î5-Q16 I 0/1
  - Î6-Q10 I 0/1 (x pe „eșantionare”, **v pe „decizie binară”**)
  - Nicio încercare din A nu e Correct.
- Variante:
  - se face un control 100 % asupra calității produselor
  - calitatea produselor se controlează prin eșantionare
  - se ia o decizie binară (corespunzător / necorespunzător) asupra calității produselor
  - niciunul dintre răspunsuri
- **Răspuns corect:** se ia o decizie binară (corespunzător / necorespunzător) asupra calității produselor (DOAR aceasta)
- Dovada:
  - B✓ pe „decizie binară” (liniile 1289, 1933, 2583).
  - B✗ pe „eșantionare” (liniile 1929, 2577, 3507) și C✗ (linia 179).
  - În A: x pe „100 %” și x pe „eșantionare”.
  - Teorie: controlul prin atribute înseamnă clasificare bun / defect. Se poate face și 100 %, și prin sondaj.
  - Aproape toți studenții cad în capcana bifării suplimentare a variantei „eșantionare”.
- Încredere: mare

### Q23. Normativul MIL-STD-105 / ISO 2859 se referă la:
- Apariții:
  - Î3-Q7 C 2/2
  - Î4-Q4 C 2/2
  - Î5-Q3 C 2/2
  - Î6-Q11 C 2/2: OCR-ul pune „v” după „pe flux”, dar e iconița opțiunii următoare. Singurul caz de plasare inversă.
- Variante:
  - controlul progresiv al calității prin măsurare
  - controlul pe flux al calității prin atribute
  - controlul statistic al calității la recepție prin atribute
  - controlul statistic al calității la recepție prin măsurare
- **Răspuns corect:** controlul statistic al calității la recepție prin atribute (singura)
- Dovada:
  - C✓ (linia 247) pe „recepție prin atribute”; **B✗ (linia 1275) pe „controlul pe flux … prin atribute”**. Asta confirmă că bifa din Î6 era plasată greșit.
  - MIL-STD-105E = „inspection by attributes”.
- Încredere: mare

### Q24. Conform normativului MIL-STD-105E / ISO 2859 se definesc un număr de:
- Apariții:
  - Î3-Q15 C 2/2 (v pe „7 niveluri”)
  - Î4-Q8 C 2/2 (v pe „7 niveluri”)
  - Î5-Q4 C 2/2
  - Î6-Q14 C 2/2
- Variante:
  - 4 niveluri de control (2 generale, 2 speciale)
  - 9 niveluri de control (4 generale, 5 speciale)
  - 5 niveluri de control (2 generale, 3 speciale)
  - 7 niveluri de control (3 generale, 4 speciale)
- **Răspuns corect:** 7 niveluri de control (3 generale, 4 speciale)
- Dovada: bife în încercări Correct. Confirmări: B✓ (linia 1687), C✓ (linia 167). Nivelurile generale sunt I–III, iar cele speciale S-1…S-4.
- Încredere: mare

### Q25. Pentru un televizor cu tub cinescop, implozia tubului cinescop constituie:
- Apariții: Î1-Q8 C 2/2 (un „v” rătăcit la final de pagină) · Î2-Q6 C 2/2
- Variante:
  - un defect major pentru care AQL se alege în gama [0,1…0,4 %]
  - un defect major pentru care AQL se alege în gama [1,5…4 %]
  - un defect critic pentru care AQL se alege în gama [0,1…0,4 %]
  - un defect critic pentru care AQL se alege în gama [1,5…4 %]
- **Răspuns corect:** un defect critic pentru care AQL se alege în gama [0,1…0,4 %]
- Dovada: B✓ (liniile 2277, 2719, 3339) pe exact această variantă. Implozia pune în pericol utilizatorul, deci e defect critic, cu cel mai mic AQL.
- Încredere: mare

### Q26. Pentru un televizor, lipsa imaginii constituie:
- Apariții:
  - Î3-Q1 C 2/2 („Vv” pe „critic”, ultima opțiune)
  - Î4-Q10 C 2/2
  - Î5-Q17 C 2/2 (v pe „critic”)
  - Î6-Q2 C 2/2 (v pe „critic”)
- Variante:
  - un defect major pentru care AQL se alege în gama [1,5…4 %]
  - un defect minor tip A pentru care AQL se alege în gama [1,5…4 %]
  - un defect major, pentru care AQL se alege în gama [0,4…1,5 %]
  - un defect critic pentru care AQL se alege în gama [0,1…0,4 %]
- **Răspuns corect:** un defect critic pentru care AQL se alege în gama [0,1…0,4 %]
- Dovada:
  - Trei bife în încercări Correct. Confirmări: C✓ (linia 231) pe „critic”; B✗ (linia 1499) pe „major [0,4…1,5 %]”.
  - Atenție: intuitiv ai spune „major”, dar cheia spune **critic**.
- Încredere: mare

### Q27. Standardul ISO 9001 este utilizat pentru:
- Apariții: Î1-Q6 C 2/2 · Î2-Q2 C 2/2 (v pe „certificarea SMC”)
- Variante:
  - niciunul dintre celelalte răspunsuri
  - certificarea calității produselor unei companii
  - atât pentru certificarea calității produselor unei companii, cât și pentru certificarea sistemului de management al calității unei companii
  - certificarea sistemului de management al calității unei companii
- **Răspuns corect:** certificarea sistemului de management al calității unei companii
- Dovada: bifa din încercarea Correct. Confirmări: B✓ (liniile 1989, 2769, 3095).
- Încredere: mare

### Q28. Standardul ISO 9000 este utilizat pentru:
- Apariții:
  - Î3-Q14 I 0/1 (x pe „certificarea SMC”)
  - Î4-Q12 I 0/1
  - Î5-Q6 I 0/1
  - Î6-Q5 I 0/1 (x pe „certificarea SMC”)
- Variante:
  - specificarea terminologiei pentru certificarea sistemului de management al securității IT al unei companii
  - niciunul dintre celelalte răspunsuri
  - certificarea sistemului de management al calității unei companii
  - certificarea calității produselor unei companii
- **Răspuns corect:** niciunul dintre celelalte răspunsuri
- Dovada:
  - ✗ pe „certificarea SMC” în Î3, Î6, B (linia 1623) și C (linia 381). Nicio ✓ văzută în niciun fișier.
  - ISO 9000 = principii fundamentale și **vocabular** pentru SMC, nu standard de certificare (acela e ISO 9001).
  - Varianta cu „terminologie … securității IT” descrie ISO 27000, deci e o capcană.
  - „Certificarea produselor” e falsă.
  - Rămâne „niciunul”, dedus prin eliminare.
- Încredere: medie

### Q29. Standardul ISO 27000 este utilizat pentru:
- Apariții: Î1-Q18 I 0/1 (x pe „certificarea SMSI”) · Î2-Q9 C 1/1
- Variante:
  - certificarea calității și securității produselor unei companii
  - specificarea terminologiei pentru certificarea sistemului de management al securității IT al unei companii
  - certificarea sistemului de management al securității IT al unei companii
  - niciunul dintre răspunsuri
- **Răspuns corect:** specificarea terminologiei pentru certificarea sistemului de management al securității IT al unei companii
- Dovada:
  - B✗ pe „certificarea SMSI” (liniile 2325, 2947), B✗ pe „niciunul” (linia 3101), plus x în Î1.
  - ISO/IEC 27000 = „Overview and vocabulary”.
- Încredere: mare

### Q30. Standardele ISO 27001 sunt utilizate pentru:
- Apariții:
  - Î3-Q8 C 2/2 (v pe „certificarea SMSI”)
  - Î4-Q17 I 0/2
  - Î5-Q18 C 2/2 (v pe aceeași)
  - Î6-Q4 C 2/2 (v pe aceeași)
- Variante:
  - certificarea sistemului de management al securității IT al unei companii
  - atât pentru certificarea calității și securității produselor unei companii, cât și pentru certificarea sistemului de management al securității IT al unei companii
  - niciunul dintre celelalte răspunsuri
  - certificarea calității și securității produselor unei companii
- **Răspuns corect:** certificarea sistemului de management al securității IT al unei companii
- Dovada: trei încercări Correct cu această unică bifă. Confirmări: B✓ (linia 1441), C✓ (linia 223).
- Încredere: mare

---

## Index rapid (întrebare → răspuns)

| Q | Subiect | Răspuns | Încredere |
|---|---|---|---|
| 1 | R(t)=3e^(−λt)−3e^(−2λt)+e^(−3λt) | m = 11/(6λ) | mare |
| 2a | f(t) amestec – m/D | m = c₁/λ₁ + c₂/λ₂ | mare |
| 2b | f(t) amestec – R/F | R = c₁e^(−λ₁t) + c₂e^(−λ₂t) | mare |
| 3 | σ pentru m = 10³ h | 10³ ore | mare |
| 4 | t₀,₂ pentru λ = 10⁻² h⁻¹ | 10²·ln(1/0,8) ore | mare |
| 5 | t₀,₂ = 2000 h | garantat 2000 h cu prob. 80 % | mare |
| 6a | tabel „Rezultă” | f̂(100,200) = 5·10⁻⁴ h⁻¹ + f̂(200,400) = 15·10⁻⁴ h⁻¹ (cheie; al doilea contrazice calculul) | mare (cheie) |
| 6b | tabel „Se pot calcula” | f̂(100,400) = 15·10⁻⁴ h⁻¹ (probabil) | medie |
| 7 | parametrice vs. neparametrice | ambele „parametrice …” | mare |
| 8a | R_S, A–[B∥CD]–E | 0,594 | mare |
| 8b | F_S, aceeași | 0,406 | mare |
| 9 | punte | Bayes + triunghi–stea | mare |
| 10 | tăieturi minimale | necunoscut (exact 2 variante corecte) | mică |
| 11 | legături minimale | ABGO + ADEJKL | mare |
| 12 | modele succes | diagrame + grafuri de fiabilitate | mare |
| 13 | modele insucces | arbori de defectare + AMDEC/FMEA | mare |
| 14 | cauză–efect | arbori de evenimente + arbori de defectare | mare |
| 15 | perioada de garanție | cuantila | mare |
| 16 | obligatoriu la cumpărare | cuantila | mare |
| 17 | dat de catalog | rata de defectare | mare |
| 18 | grand-public | λ > 10⁻⁶ h⁻¹ | mare |
| 19 | calitate și conformitate | conformitatea = latura statică a calității | mare |
| 20 | securitate și siguranță în funcționare | sunt concepte diferite | mare |
| 21 | caracteristica operativă | acceptare + mai abruptă la control mai sever | mare |
| 22 | control prin atribute | doar decizie binară | mare |
| 23 | MIL-STD-105 / ISO 2859 | control statistic la recepție prin atribute | mare |
| 24 | niveluri de control | 7 (3 generale, 4 speciale) | mare |
| 25 | implozie cinescop | critic, AQL [0,1…0,4 %] | mare |
| 26 | lipsa imaginii | critic, AQL [0,1…0,4 %] | mare |
| 27 | ISO 9001 | certificarea SMC | mare |
| 28 | ISO 9000 | niciunul | medie |
| 29 | ISO 27000 | specificarea terminologiei (SMSI) | mare |
| 30 | ISO 27001 | certificarea SMSI | mare |
