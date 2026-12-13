# Banca de grile C – CAF (Bacivarov), Lucrare de verificare finală, 18 ian. 2021

## Rezumat

- **Încercări în bucata C: 4 distincte (6 copii).**
  - **A** = attempt 299240, 25/40 (pag. 90–97). Bifele s-au păstrat ca U+F00C (✓) / U+F00D (✗).
  - **G** = PDF cu fonturi „codificate” (pag. 98–105), 32/40, început 11:00 și terminat 11:35. Textul l-am decodat ca substituție pe fiecare pagină, pornind de la întrebările cunoscute. Bifele apar ca litere izolate: ✓ și ✗ au glife diferite pe fiecare pagină. Cine e ✓ și cine e ✗ am stabilit din întrebările „Correct” de pe aceeași pagină.
  - **B** = attempt 299189, 38/40 (pag. 106–112, copie identică la pag. 123–128). **Nu are bife**: știm doar starea fiecărei întrebări.
  - **C** = attempt 299215, 24/40 (pag. 113–117, copie identică la pag. 118–122). Bifele apar ca `!` = ✓ și `"` = ✗.
- **Întrebări distincte: 33**, grupate pe teme. Variantele numerice și cele „R / F” sunt păstrate separat.
- **Notare: all-or-nothing.** Nu apare nicăieri „Partially correct”, iar notele sunt mereu 0 sau maximul. Când doar o variantă din cheie e bifată, întrebarea iese „Incorrect” cu un singur ✓ (vezi Q5, Q22, Q28).
  - Regula de citire: ✓ după o variantă = varianta e în cheie; ✗ = varianta nu e în cheie.
  - Bifele apar **după** textul variantei. Am verificat asta pe toate întrebările „Correct”.
- **Capcană de unități (important):** la întrebările cu tabelul n = 100, variantele z(…) sunt scrise în „h”, nu în „h⁻¹”. Doar variantele f(…) au exponentul −1. Cheia Moodle acceptă **doar variantele f în h⁻¹**, chiar și când valoarea calculată nu iese (vezi Q20–Q21). Aceeași capcană apare la „grand-public” (10⁻⁶ h față de 10⁻⁶ h⁻¹).
- **Întrebări cu răspuns NESIGUR:**
  - **Q21** (tabel n = 100, „Se pot calcula”). Nimeni nu a luat-o. z(0,100) și f(0,100) au ✗. Ghicitoarea mea: f(100,400) = 15·10⁻⁴ h⁻¹. Încredere mică.
  - **Q2** (tăieturi minimale). Variantele erau imagini și lipsesc din text.
  - **Q28** (securitate / siguranță). Am dedus prin eliminare. Încredere medie.
  - **Q30** (ISO 9000): „niciunul” e dedus prin eliminare. Încredere medie.
  - **Q20** (tabel n = 100, „Rezultă”). Cheia include f(200,400) = 15·10⁻⁴ h⁻¹, deși calculul dă 7,5·10⁻⁴. Dovada pentru f(200,400) vine din altă parte a fișierului sursă (attempt 299160, 3/3).
  - Încredere medie-mare, prin eliminare: **Q5** (puntea: Bayes + triunghi-stea), **Q33** (ISO 27000), **Q16** (indicatorul obligatoriu = cuantila).

> Notă: unde scrie „altă parte a sursei”, dovada vine din fișierul complet `CAF_GRILE_2 (text din Drive).txt`, din încercări care nu sunt în bucata C. Am folosit-o doar ca să confirm sau să lămuresc.

---

## 1. Modele structurale / diagrame

### Q1. Pentru diagrama de fiabilitate de mai jos: Sunt legături minimale următoarele combinații:
- Apariții: A Q1 (2/2 Correct); C Q18 (2/2 Correct).
- Figură: diagramă lipsă. Are componentele A…O, între IN și OUT; ramuri care conțin A-B-G-O și A-D-E-J-K-L.
- Variante:
  - ACFGM
  - ABGFHIL
  - ABGO
  - ADEJKL
- **Răspuns corect:** ABGO și ADEJKL
- Dovada: A are ✓ pe ABGO și ✓ pe ADEJKL și 2/2. C are aceleași două `!`, tot 2/2.
- Încredere: mare

### Q2. Pentru diagrama de fiabilitate de mai jos: Sunt tăieturi minimale următoarele combinații:
- Apariții: B Q15 (2/2 Correct); G Q11 (2/2 Correct, două bife ✓).
- Figură: diagramă lipsă, probabil aceeași schemă A…O ca la Q1. **Variantele erau tot imagini și nu apar în text.**
- Variante: lipsă din text (în G se văd doar două ✓, fără literele combinațiilor).
- **Răspuns corect:** necunoscut din această bucată. Știm doar că sunt **2 combinații corecte**.
- Dovada: G are două ✓ și „Correct”.
- Încredere: — (nu se poate stabili; de verificat în altă sursă / poză)

### Q3. Se consideră diagrama de fiabilitate de mai jos, unde R_A = … = R_E = 0,8. Pentru sistemul considerat rezultă funcția de **nonfiabilitate**:
- Apariții: A Q3 (3/3 Correct); C Q13 (3/3 Correct).
- Figură: diagramă lipsă, cu 5 blocuri A…E. „S” din OCR e indicele F_S. O structură compatibilă cu răspunsul: A–B în serie cu (C ∥ (D–E)), care dă R = 0,8²·[1 − 0,2·(1 − 0,64)] = 0,59392.
- Variante:
  - F_S = 0,606
  - F_S = 0,506
  - F_S = 0,306
  - F_S = 0,406
- **Răspuns corect:** F_S = 0,406
- Dovada: A ✓ pe 0,406 (3/3); C `!` pe 0,406 (3/3). Se potrivește cu Q4 (R = 0,594 → F = 1 − 0,594 = 0,406). Topologia nu se vede, dar calculul pe structura de mai sus dă exact 0,594 / 0,406.
- Încredere: mare

### Q4. Se consideră diagrama de fiabilitate de mai jos, unde R_A = … = R_E = 0,8. Pentru sistemul considerat rezultă funcția de **fiabilitate**:
- Apariții: B Q3 (3/3 Correct); G Q16 (3/3 Correct).
- Figură: aceeași diagramă lipsă ca la Q3.
- Variante:
  - R_S = 0,594
  - R_S = 0,494
  - R_S = 0,694
  - R_S = 0,394
- **Răspuns corect:** R_S = 0,594
- Dovada: G are ✓ pe varianta „0,?94” (a 4-a din G) și 3/3. Cifra lipsă nu e 3 (0,394 e altă variantă). Se potrivește cu Q3: 1 − 0,406 = 0,594. B e corect 3/3. Și în altă parte a sursei apare ✓ pe 0,594 de trei ori.
- Încredere: mare

### Q5. Modelul structural de fiabilitate alăturat reprezintă:
- Apariții:
  - A Q19 (0/1 Incorrect, ✓ doar pe Bayes)
  - B Q12 (1/1 Correct)
  - C Q4 (0/1 Incorrect, `!` doar pe Bayes)
  - G Q20 (0/1 Incorrect, o singură bifă, pe triunghi-stea)
- Figură: diagramă lipsă. E o structură în punte, nedecompozabilă serie-paralel, cu blocuri notate R.
- Variante:
  - schema unui circuit electric (R = rezistențe) – poate fi soluționată pe baza legii lui Ohm
  - diagrama de fiabilitate a unui subsistem nedecompozabil – poate fi soluționată utilizând teorema Kolmogorov-Smirnov
  - diagrama de fiabilitate a unui subsistem nedecompozabil – poate fi soluționată utilizând teorema probabilității totale (Bayes)
  - diagrama de fiabilitate a unui subsistem nedecompozabil – poate fi soluționată utilizând transfigurările triunghi – stea
- **Răspuns corect:** teorema probabilității totale (Bayes) **și** transfigurările triunghi – stea
- Dovada:
  - Bayes are ✓ (A, C), dar cine a bifat doar Bayes a luat 0. Pe notare all-or-nothing, asta înseamnă că în cheie mai e o variantă.
  - G a bifat doar triunghi-stea și a luat tot 0, adică i-a lipsit Bayes.
  - Ohm și Kolmogorov-Smirnov (test de concordanță) sunt clar greșite.
  - Cursul 5 dă pentru structuri nedecompozabile formula probabilității totale și, ca metodă aproximativă, transfigurarea triunghi–stea.
  - B (95%) a luat-o.
- Încredere: medie-mare (dedusă; nicio încercare bifată ambele în această bucată)

### Q6. Sunt modele de fiabilitate bazate pe insucces (defectare):
- Apariții: A Q10 (0/1, ✓ doar pe AMDEC/FMEA); C Q3 (1/1 Correct).
- Variante:
  - arborii de evenimente
  - arborii de defectare
  - rețelele Petri
  - AMDEC / FMEA
- **Răspuns corect:** arborii de defectare și AMDEC / FMEA
- Dovada: C are `!` pe ambele și 1/1. A a bifat doar AMDEC și a luat 0. Cursul 4: insucces = AMDEC/FMEA-FMECA, arbori de defectare, diagrame cauză-efect. Arborii de evenimente și rețelele Petri sunt bazate pe succes.
- Încredere: mare

### Q7. Sunt modele de fiabilitate bazate pe succes (bună funcționare):
- Apariții: B Q6 (2/2 Correct); G Q15 (2/2 Correct).
- Variante:
  - grafurile de fiabilitate
  - diagramele cauză-efect
  - FMECA
  - diagramele de fiabilitate
- **Răspuns corect:** grafurile de fiabilitate și diagramele de fiabilitate
- Dovada: G are ✓ pe ambele și 2/2. Se potrivește cu clasificarea din cursul 4.
- Încredere: mare

### Q8. O diagramă cauză-efect este o combinație între:
- Apariții: B Q5 (1/1 Correct); G Q14 (1/1 Correct).
- Variante:
  - arborii de defectare și diagramele de fiabilitate
  - arborii de evenimente și arborii de defectare
  - arborii de defectare și grafurile de fiabilitate
  - arborii de evenimente și rețelele Petri
- **Răspuns corect:** arborii de evenimente și arborii de defectare
- Dovada: G ✓, 1/1. Cursul 6: diagrama cauză = arbore de defectare, diagrama efect = arbore de evenimente / decizie.
- Încredere: mare

## 2. Indicatori de fiabilitate – calcule

### Q9. Pentru o componentă electronică se cunoaște: R(t) = 3·exp(−λt) − 3·exp(−2λt) + exp(−3λt). Pe această bază se poate calcula:
- Apariții: A Q9 (3/3); B Q4 (3/3); C Q8 (3/3); G Q1 (3/3). Toate Correct.
- Variante:
  - dispersia timpului de bună funcționare: D = 16/(6λ)
  - media timpului de bună funcționare: m = 15/(6λ)
  - media timpului de bună funcționare: m = 9/(6λ)
  - media timpului de bună funcționare: m = 11/(6λ)
- **Răspuns corect:** m = 11/(6λ)
- Dovada: A ✓ și C `!` pe 11/(6λ). Calculul meu (sympy):
  - R = 1 − (1 − e^{−λt})³, adică 3 elemente în paralel.
  - m = ∫R dt = 3/λ − 3/(2λ) + 1/(3λ) = (18 − 9 + 2)/(6λ) = 11/(6λ).
  - D = 2∫tR dt − m² = 85/(18λ²) − 121/(36λ²) = 49/(36λ²), deci D = 16/(6λ) e fals (și ca dimensiune).
  - Moodle și calculul se potrivesc.
- Încredere: mare

### Q10. Pentru o componentă electronică se cunoaște: f(t) = c₁λ₁·exp(−λ₁t) + c₂λ₂·exp(−λ₂t). Pe această bază se poate calcula (varianta R / F):
- Apariții: A Q2 (3/3 Correct); C Q17 (3/3 Correct).
- Variante:
  - funcția de repartiție a timpului de funcționare: F(t) = c₁·exp(−λ₁t) + c₂·exp(−λ₂t)
  - funcția de fiabilitate: R(t) = c₁·exp(−λ₁t) + c₂·exp(−λ₂t)
  - funcția de fiabilitate: R(t) = (c₁ + c₂)·exp(−λ₁t) + (c₁ + c₂)·exp(−λ₂t)
  - funcția de repartiție a timpului de funcționare: F(t) = c₁·exp(−λ₁t) − c₂·exp(−λ₂t)
- **Răspuns corect:** R(t) = c₁·exp(−λ₁t) + c₂·exp(−λ₂t)
- Dovada: A ✓ și C `!` doar pe această variantă (3/3). Calcul: R(t) = ∫ₜ^∞ f = c₁e^{−λ₁t} + c₂e^{−λ₂t}, cu c₁ + c₂ = 1. Atunci F = 1 − R = c₁(1 − e^{−λ₁t}) + c₂(1 − e^{−λ₂t}), deci ambele F-uri date sunt false.
- Încredere: mare

### Q11. Pentru o componentă electronică se cunoaște: f(t) = c₁λ₁·exp(−λ₁t) + c₂λ₂·exp(−λ₂t). Pe această bază se poate calcula (varianta m / D):
- Apariții: B Q13 (3/3 Correct); G Q2 (3/3 Correct; bifele nu s-au păstrat în decodare).
- Variante:
  - media timpului de bună funcționare: m = λ₁/(2c₁) + λ₂/(2c₂)
  - media timpului de bună funcționare: m = λ₁/c₁ + λ₂/c₂
  - dispersia timpului de bună funcționare: D = c₁/λ₁ + c₂/λ₂ (exponenții indicilor s-au pierdut)
  - media timpului de bună funcționare: m = c₁/λ₁ + c₂/λ₂
- **Răspuns corect:** m = c₁/λ₁ + c₂/λ₂
- Dovada:
  - Calcul: m = ∫t·f dt = c₁/λ₁ + c₂/λ₂.
  - D = 2(c₁/λ₁² + c₂/λ₂²) − (c₁/λ₁ + c₂/λ₂)², deci varianta cu D e falsă.
  - B și G au 3/3. Singura variantă corectă teoretic.
- Încredere: mare

### Q12. Dacă pentru o componentă – având legea uzuală de distribuție pentru componente electronice – media timpului de bună funcționare este de 10³ ore, abaterea medie pătratică a timpului de funcționare este:
- Apariții: A Q18 (2/2 Correct, ✓ pe a 4-a variantă din A); C Q19 (0/2 Incorrect, ✗ pe a 4-a variantă din C).
- Variante (OCR: „10 ore” × 4, exponenții separați):
  - 10³ ore
  - 10⁶ ore
  - 10⁻⁶ ore
  - a patra, cu exponent nelizibil (probabil 10⁻³ ore)
- **Răspuns corect:** 10³ ore
- Dovada: legea exponențială, deci σ = m = 1/λ = 10³ ore (D = m² = 10⁶ h² e capcana). Moodle nu contrazice: A a luat 2/2, iar C a bifat altă variantă și a luat 0.
- Încredere: mare

### Q13. Dacă pentru o componentă – având legea uzuală de distribuție pentru componente electronice – rata defectărilor este de 10⁻² ore⁻¹, cuantila de ordinul 0,2 a timpului de funcționare este:
- Apariții: B Q18 (3/3 Correct); G Q19 (3/3 Correct).
- Variante:
  - 10² · ln(1/0,8) ore
  - 10⁻² · ln(1/0,8) ore
  - 10² · ln(1/0,2) ore
  - 10⁻² · ln(1/0,2) ore
- **Răspuns corect:** 10² · ln(1/0,8) ore
- Dovada: G ✓ pe „10^… · ln(1/0,8)”, cea fără semn minus la exponent, cu 3/3. Calcul: t_α = −ln(1 − α)/λ = 100·ln(1/0,8) ≈ 22,3 h. Moodle și calculul se potrivesc.
- Încredere: mare

### Q14. Indicatorul de fiabilitate t₀,₂ = 2000 h are semnificația:
- Apariții:
  - A Q16 (0/2: ✓ pe 80%, ✗ pe „frecvența … 0,2”)
  - B Q14 (2/2 Correct)
  - C Q14 (0/2: `!` pe 80%, `"` pe frecvența 0,2)
  - G Q12 (0/2: ✓ pe 80%, ✗ pe frecvența 0,2)
- Variante:
  - sistemul poate fi garantat că funcționează 2000 h cu probabilitatea de 20%
  - sistemul poate fi garantat că funcționează 2000 h cu probabilitatea de 80%
  - media timpului de bună funcționare a sistemului este inferioară valorii de 2000 h
  - frecvența defectărilor sistemului corespunzătoare unei durate a misiunii de 2000 h este de 0,2
- **Răspuns corect:** doar „garantat 2000 h cu probabilitatea de 80%”
- Dovada:
  - 80% are ✓ în 3 încercări. „Frecvența defectărilor … 0,2” are ✗ în 3 încercări: frecvența = f(t), densitatea, nu F(t).
  - F(2000) = 0,2, deci R(2000) = 0,8.
  - Pentru exponențială t₀,₂ = 0,223·m < m, deci „media inferioară lui 2000 h” e fals.
- Încredere: mare

### Q15. Care dintre următorii indicatori de fiabilitate are semnificația perioadei de garanție a sistemului?
- Apariții: B Q8 (2/2 Correct); G Q13 (2/2 Correct).
- Variante:
  - abaterea medie pătratică a timpului de funcționare
  - cuantila timpului de funcționare
  - frecvența defectărilor
  - media timpului de bună funcționare
- **Răspuns corect:** cuantila timpului de funcționare
- Dovada: G ✓, 2/2. Se potrivește cu teoria: t_α = perioada de garanție.
- Încredere: mare

### Q16. Indicatorul de fiabilitate care se specifică în mod obligatoriu beneficiarului la cumpărarea unui sistem electronic este:
- Apariții: A Q14 (0/2, ✗ pe „funcția de fiabilitate a sistemului”); C Q10 (0/2, `"` = ✗ pe „media timpului de bună funcționare”).
- Variante:
  - cuantila timpului de funcționare
  - media timpului de bună funcționare
  - funcția de fiabilitate a sistemului
  - dispersia timpului de funcționare
- **Răspuns corect:** cuantila timpului de funcționare (perioada de garanție)
- Dovada: aici media și funcția de fiabilitate au ✗. În altă parte a sursei (attempt 299173) apare ✓ pe „cuantila timpului de funcționare”. Dispersia nu are sens ca indicator obligatoriu.
- Încredere: medie-mare

### Q17. Indicatorul de fiabilitate caracteristic componentelor electronice (dată de catalog) este:
- Apariții: B Q17 (1/1 Correct); G Q17 (1/1 Correct).
- Variante:
  - funcția de fiabilitate
  - rata de defectare
  - funcția de repartiție a timpului de funcționare
  - frecvența defectărilor
- **Răspuns corect:** rata de defectare
- Dovada: G ✓, 1/1.
- Încredere: mare

### Q18. O componentă de nivel de fiabilitate „grand-public” are:
- Apariții: A Q20 (2/2, ✓); B Q19 (2/2); C Q20 (2/2, `!`); G Q7 (2/2, ✓). Toate Correct.
- Variante (exponenții confirmați și de o grilă din anii următori):
  - rata de defectare mai mică de 10⁻⁶ h⁻¹
  - rata de defectare mai mică de 10⁻⁶ h (capcană de unitate)
  - rata de defectare mai mare de 10⁻⁶ h⁻¹
  - funcția de fiabilitate mai mică de 0,99
- **Răspuns corect:** rata de defectare mai mare de 10⁻⁶ h⁻¹
- Dovada: ✓ în A, C și G pe „mai mare”, toate 2/2. Clasa grand-public are λ > 10⁻⁶ h⁻¹.
- Încredere: mare

## 3. Estimare neparametrică / parametrică

### Q19. Comparând metodele neparametrice, respectiv parametrice de estimare a indicatorilor de fiabilitate, care dintre următoarele aserțiuni sunt valabile?
- Apariții: A Q11 (2/2); B Q16 (2/2); C Q5 (2/2); G Q4 (2/2). Toate Correct.
- Variante:
  - metodele parametrice permit extrapolarea indicatorilor de fiabilitate pentru durate de timp diferite de durata încercării
  - metodele neparametrice permit extrapolarea indicatorilor de fiabilitate pentru durate de timp diferite de durata încercării
  - metodele neparametrice permit o mai bună valorificare a rezultatelor încercării
  - metodele parametrice permit o mai bună valorificare a rezultatelor încercării
- **Răspuns corect:** cele două variante cu „parametrice”: extrapolarea și mai buna valorificare
- Dovada: ✓✓ în A, `!!` în C, ✓✓ în G, toate punctaj maxim. Se potrivește cu convenția cursului: neparametricul nu extrapolează.
- Încredere: mare

### Q20. Pe baza rezultatelor unei încercări de fiabilitate pe n = 100 de componente electronice (r_cum = număr cumulat de defectări): t (ore) = 100 / 200 / 300 / 400; r_cum = 5 / 10 / 15 / 25. **Rezultă:**
- Apariții: B Q11 (3/3 Correct); G Q9 (0/3: ✗ pe z(200,400), ✓ pe f(100,200)).
- Variante (unitățile din exponenți: z-urile au doar „h”, f-urile au „h⁻¹”):
  - z(100,200) = 5·10⁻⁴ h
  - z(200,400) = 15·10⁻⁴ h
  - f(100,200) = 5·10⁻⁴ h⁻¹
  - f(200,400) = 15·10⁻⁴ h⁻¹
- **Răspuns corect (cheia Moodle):** f(100,200) = 5·10⁻⁴ h⁻¹ **și** f(200,400) = 15·10⁻⁴ h⁻¹
- Dovada:
  - În G (decodat), f(100,200) are ✓ și z(200,400) are ✗; G are 0 pentru că nu a bifat și f(200,400).
  - În altă parte a sursei, attempt 299160 are această întrebare Correct 3/3 cu ✓ pe f(200,400) și ✓ pe f(100,200). Încă două încercări (299176, 299184) au aceleași două ✓.
  - Calculul meu, cu f̂ = Δr/(n·Δt) și ẑ = Δr/(n(t)·Δt), n(t) la începutul intervalului:
    - f(100,200) = 5/(100·100) = 5·10⁻⁴ h⁻¹ ✓
    - f(200,400) = 15/(100·200) = **7,5·10⁻⁴** h⁻¹ (nu 15·10⁻⁴)
    - z(100,200) = 5/(95·100) = 5,26·10⁻⁴ h⁻¹
    - z(200,400) = 15/(90·200) = 8,33·10⁻⁴ h⁻¹
  - **Moodle și calculul NU se potrivesc la f(200,400).** Cheia pare să urmeze unitatea (f în h⁻¹ = corect, z în „h” = greșit).
- Încredere: medie-mare pentru cheie (dovadă Moodle directă); valoarea f(200,400) e greșită numeric
- Pentru examen: bifează **ambele f-uri**.

### Q21. Pe baza rezultatelor unei încercări de fiabilitate pe n = 100 de componente electronice (același tabel: 100/200/300/400 h; 5/10/15/25). **Se pot calcula:**
- Apariții: A Q15 (0/3, ✗ pe z(0,100)); C Q6 (0/3, `"` = ✗ pe z(0,100)). **În toată sursa nicio încercare nu a luat-o.**
- Variante (după exponenți: doar f(100,400) are „h⁻¹”):
  - f(100,400) = 15·10⁻⁴ h⁻¹
  - z(100,400) = 10⁻³ h
  - f(0,100) = 15·10⁻⁴ h
  - z(0,100) = 5·10⁻⁴ h
- **Răspuns corect:** necunoscut. **Ghicitoare: f(100,400) = 15·10⁻⁴ h⁻¹**, singura variantă scrisă în h⁻¹. Am aplicat același tipar ca la Q20.
- Dovada:
  - z(0,100) are ✗ în A și C. Valoarea e corectă (5/(100·100) = 5·10⁻⁴), dar unitatea e „h”.
  - f(0,100) are ✗ în altă parte a sursei (attempt 299173).
  - Rămân f(100,400) și z(100,400); niciuna nu are dovadă pozitivă.
  - Calcul: f(0,100) = 5·10⁻⁴; z(0,100) = 5·10⁻⁴; f(100,400) = 20/(100·300) = 6,67·10⁻⁴; z(100,400) = 20/(95·300) = 7,02·10⁻⁴ (toate în h⁻¹). Niciuna nu e corectă și ca valoare, și ca unitate.
- Încredere: **mică**

## 4. Controlul calității (MIL-STD-105 / AQL)

### Q22. Caracteristica operativă a planului de control de recepție atributiv prin sondaj:
- Apariții:
  - A Q17 (0/2, ✓ doar pe „acceptare”)
  - B Q7 (2/2 Correct)
  - C Q9 (0/2, `!` doar pe „acceptare”)
  - G Q3 (2/2 Correct, ✓ pe „acceptare” și ✓ pe „mai sever”)
- Variante:
  - reprezintă variația probabilității de respingere a lotului în funcție de proporția de defecte din lot
  - este cu atât mai abruptă cu cât controlul este mai puțin sever
  - reprezintă variația probabilității de acceptare a lotului în funcție de proporția de defecte din lot
  - este cu atât mai abruptă cu cât controlul este mai sever
- **Răspuns corect:** „probabilitatea de acceptare …” **și** „mai abruptă cu cât controlul este mai sever”
- Dovada: G are ✓✓ și 2/2. A și C au bifat doar „acceptare” și au luat 0, ceea ce confirmă notarea all-or-nothing.
- Încredere: mare

### Q23. Controlul calității prin atribute presupune că:
- Apariții: A Q5 (0/1, ✗ pe eșantionare); B Q10 (0/1); C Q15 (0/1, ✗ pe eșantionare); G Q5 (0/1, ✗ pe eșantionare, ✓ pe decizie binară).
- Variante:
  - se face un control 100% asupra calității produselor
  - niciunul dintre răspunsuri
  - se ia o decizie binară (corespunzător / necorespunzător) asupra calității produselor
  - calitatea produselor se controlează prin eșantionare
- **Răspuns corect:** doar „se ia o decizie binară (corespunzător / necorespunzător)”
- Dovada: decizia binară are ✓ (G). „Eșantionare” are ✗ de 3 ori, iar toate cele 4 încercări au pierdut punctul pe ea. Cursul 2: „Control prin atribute (decizie dihotomică: go/no go)”.
- Încredere: mare

### Q24. Normativul MIL-STD-105 / ISO 2859 se referă la:
- Apariții: A Q8 (2/2 Correct, ✓); C Q1 (2/2 Correct, `!`).
- Variante:
  - controlul pe flux al calității prin atribute
  - controlul progresiv al calității prin măsurare
  - controlul statistic al calității la recepție prin atribute
  - controlul statistic al calității la recepție prin măsurare
- **Răspuns corect:** controlul statistic al calității la recepție prin atribute
- Dovada: ✓ în A și C. Cursul 2: MIL-STD-105E / ISO 2859 = atribute; MIL-STD-414 = măsurare.
- Încredere: mare

### Q25. Conform normativului MIL-STD-105E / ISO 2859 se definesc un număr de:
- Apariții: A Q4 (2/2, ✓); C Q11 (2/2, `!`).
- Variante:
  - 9 niveluri de control (4 generale, 5 speciale)
  - 4 niveluri de control (2 generale, 2 speciale)
  - 5 niveluri de control (2 generale, 3 speciale)
  - 7 niveluri de control (3 generale, 4 speciale)
- **Răspuns corect:** 7 niveluri de control (3 generale, 4 speciale)
- Dovada: ✓ în A și C. Cursul 2: niveluri generale I, II, III și speciale S1–S4.
- Încredere: mare

### Q26. Pentru un televizor, lipsa imaginii constituie:
- Apariții: A Q7 (2/2 Correct, ✓); C Q16 (2/2 Correct, `!`).
- Variante:
  - un defect critic pentru care AQL se alege în gama [0,1…0,4 %]
  - un defect minor tip A pentru care AQL se alege în gama [1,5…4 %]
  - un defect major pentru care AQL se alege în gama [1,5…4 %]
  - un defect major, pentru care AQL se alege în gama [0,4…1,5 %]
- **Răspuns corect:** un defect critic pentru care AQL se alege în gama [0,1…0,4 %]
- Dovada: ✓ pe „critic [0,1…0,4 %]” în A și în C, ambele 2/2. În altă parte a sursei, „major [0,4…1,5 %]” are ✗. Atenție: pare contraintuitiv, dar așa e cheia profesorului.
- Încredere: mare

### Q27. Pentru un televizor cu tub cinescop, implozia tubului cinescop constituie:
- Apariții: B Q1 (2/2 Correct); G Q8 (2/2 Correct, ✓).
- Variante:
  - un defect major pentru care AQL se alege în gama [1,5…4 %]
  - un defect critic pentru care AQL se alege în gama [1,5…4 %]
  - un defect major pentru care AQL se alege în gama [0,1…0,4 %]
  - un defect critic pentru care AQL se alege în gama [0,1…0,4 %]
- **Răspuns corect:** un defect critic pentru care AQL se alege în gama [0,1…0,4 %]
- Dovada: G ✓ și 2/2; e un defect de securitate.
- Încredere: mare

## 5. Concepte și standarde

### Q28. Securitatea și siguranța în funcționare:
- Apariții: A Q12 (0/2, ✓ doar pe „sunt concepte diferite”); C Q7 (0/2, `!` doar pe „sunt concepte diferite”). În toată sursa nu apare nicio încercare corectă.
- Variante:
  - siguranța în funcționare este componenta dinamică a securității
  - sunt concepte diferite
  - sunt concepte identice
  - securitatea este componenta dinamică a siguranței în funcționare
- **Răspuns corect (dedus):** „sunt concepte diferite” **și** „securitatea este componenta dinamică a siguranței în funcționare”
- Dovada:
  - „Diferite” are ✓, dar bifată singură dă 0, deci în cheie mai e o variantă.
  - „Identice” contrazice „diferite”.
  - În altă parte a sursei (attempt 299173), „siguranța în funcționare este componenta dinamică a securității” are ✗.
  - Rămâne „securitatea este componenta dinamică a SF”, în acord cu cursul 1: securitatea e una dintre laturile dinamice ale calității, iar siguranța în funcționare e conceptul integrator al acestor componente dinamice.
- Încredere: medie (prin eliminare; fără o încercare corectă)

### Q29. Calitatea și conformitatea:
- Apariții: B Q20 (2/2 Correct); G Q10 (2/2 Correct, ✓).
- Variante:
  - conformitatea este latura statică a calității
  - conformitatea este latura dinamică a calității
  - calitatea este latura statică a conformității
  - sunt concepte identice
- **Răspuns corect:** conformitatea este latura statică a calității
- Dovada: G ✓, 2/2. Cursul 1: „Conformitatea … este latura statică a calității”.
- Încredere: mare

### Q30. Standardul ISO 9000 este utilizat pentru:
- Apariții: A Q13 (0/1, ✗ pe „certificarea SM al calității”); C Q2 (0/1, `"` = ✗ pe aceeași variantă).
- Variante:
  - niciunul dintre celelalte răspunsuri
  - specificarea terminologiei pentru certificarea sistemului de management al securității IT al unei companii
  - certificarea calității produselor unei companii
  - certificarea sistemului de management al calității unei companii
- **Răspuns corect (dedus):** niciunul dintre celelalte răspunsuri
- Dovada:
  - Certificarea SMC are ✗ de mai multe ori; aceea e ISO 9001.
  - ISO 9000 = principii fundamentale și vocabular pentru SM al **calității**, deci varianta cu „securității IT” e capcana pentru ISO 27000.
  - ISO nu certifică produse.
- Încredere: medie (prin eliminare)

### Q31. Standardul ISO 9001 este utilizat pentru:
- Apariții: B Q9 (2/2 Correct); G Q6 (2/2 Correct, ✓).
- Variante:
  - niciunul dintre celelalte răspunsuri
  - atât pentru certificarea calității produselor unei companii, cât și pentru certificarea sistemului de management al calității unei companii
  - certificarea calității produselor unei companii
  - certificarea sistemului de management al calității unei companii
- **Răspuns corect:** certificarea sistemului de management al calității unei companii
- Dovada: G ✓, 2/2. Cursul 1: „ISO 9001 – certificarea sistemului de management al calității”.
- Încredere: mare

### Q32. Standardele ISO 27001 sunt utilizate pentru:
- Apariții: A Q6 (2/2 Correct, ✓); C Q12 (2/2 Correct, `!`).
- Variante:
  - atât pentru certificarea calității și securității produselor unei companii, cât și pentru certificarea sistemului de management al securității IT al unei companii
  - certificarea calității și securității produselor unei companii
  - certificarea sistemului de management al securității IT al unei companii
  - niciunul dintre celelalte răspunsuri
- **Răspuns corect:** certificarea sistemului de management al securității IT al unei companii
- Dovada: ✓ în A și C, 2/2. Cursul 1 spune același lucru.
- Încredere: mare

### Q33. Standardul ISO 27000 este utilizat pentru:
- Apariții: B Q2 (0/1 Incorrect); G Q18 (0/1, ✗ pe „certificarea SM al securității IT”).
- Variante:
  - certificarea sistemului de management al securității IT al unei companii
  - niciunul dintre răspunsuri
  - certificarea calității și securității produselor unei companii
  - specificarea terminologiei pentru certificarea sistemului de management al securității IT al unei companii
- **Răspuns corect:** specificarea terminologiei pentru certificarea sistemului de management al securității IT al unei companii
- Dovada:
  - Certificarea SMSI are ✗ în G și de încă 2 ori în altă parte a sursei; aceea e ISO 27001.
  - „Niciunul” are ✗ în altă parte a sursei.
  - ISO/IEC 27000 = prezentare generală și vocabular.
  - Chiar și B (95%) a greșit-o.
- Încredere: medie-mare (prin eliminare și teorie)

---

## Anexă – corespondența întrebărilor cu încercările

| Încercare | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Q9 | Q10 | Q11 | Q12 | Q13 | Q14 | Q15 | Q16 | Q17 | Q18 | Q19 | Q20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A 299240 (25/40) | legături ✓ | f(t) R/F ✓ | R=0,8 F ✓ | 7 niveluri ✓ | atribute ✗ | ISO 27001 ✓ | lipsa imaginii ✓ | MIL-STD-105 ✓ | R(t) 3exp ✓ | insucces ✗ | comparând ✓ | securitate ✗ | ISO 9000 ✗ | obligatoriu ✗ | n=100 „Se pot” ✗ | t₀,₂ ✗ | car. operativă ✗ | σ ✓ | punte ✗ | grand-public ✓ |
| B 299189 (38/40) | implozie ✓ | ISO 27000 ✗ | R=0,8 R ✓ | R(t) 3exp ✓ | cauză-efect ✓ | succes ✓ | car. operativă ✓ | garanție ✓ | ISO 9001 ✓ | atribute ✗ | n=100 „Rezultă” ✓ | punte ✓ | f(t) m/D ✓ | t₀,₂ ✓ | tăieturi ✓ | comparând ✓ | catalog ✓ | cuantilă λ ✓ | grand-public ✓ | conformitate ✓ |
| C 299215 (24/40) | MIL-STD-105 ✓ | ISO 9000 ✗ | insucces ✓ | punte ✗ | comparând ✓ | n=100 „Se pot” ✗ | securitate ✗ | R(t) 3exp ✓ | car. operativă ✗ | obligatoriu ✗ | 7 niveluri ✓ | ISO 27001 ✓ | R=0,8 F ✓ | t₀,₂ ✗ | atribute ✗ | lipsa imaginii ✓ | f(t) R/F ✓ | legături ✓ | σ ✗ | grand-public ✓ |
| G cod. (32/40) | R(t) 3exp ✓ | f(t) m/D ✓ | car. operativă ✓ | comparând ✓ | atribute ✗ | ISO 9001 ✓ | grand-public ✓ | implozie ✓ | n=100 „Rezultă” ✗ | conformitate ✓ | tăieturi ✓ | t₀,₂ ✗ | garanție ✓ | cauză-efect ✓ | succes ✓ | R=0,8 R ✓ | catalog ✓ | ISO 27000 ✗ | cuantilă λ ✓ | punte ✗ |

(✓ = Correct, ✗ = Incorrect)
