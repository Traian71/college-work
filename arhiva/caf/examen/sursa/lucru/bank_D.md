# Banca de grile D (partea finală din OCR: poze de pe ecran făcute în timpul examenului)

**Număr de întrebări distincte: 25.** Câteva teme apar în două variante, iar fiecare variantă e numărată separat: Q4/Q23 (m ↔ σ), Q6/Q7 (intervale diferite la estimarea neparametrică) și Q11/Q17 (aceeași diagramă, R sau F).

**Întrebări nesigure:**
- **Q14** (legături minimale, diagrama A–S): figura lipsește și am reconstruit-o din poziția etichetelor în OCR. Încredere mică.
- **Q25** (tăieturi minimale, diagrama A–S): aceeași figură lipsă. Concluzia nu se schimbă pentru majoritatea topologiilor plauzibile. Încredere medie.
- **Q22** (legi statistice pentru modelarea fiabilității): niciun review nu confirmă răspunsul. Încredere medie.
- **Q19** (variația ratei defectărilor cu solicitările, Arrhenius): niciun review nu confirmă răspunsul. Încredere medie.
- **Q23** (σ = 10³ h, deci m = ?): variantele nu se văd în OCR. Răspunsul teoretic e sigur. Încredere medie, doar din cauza variantelor lipsă.
- **Q4** (m = 10³ h, deci σ = ?): teoria e sigură, σ = m = 10³ h. În review-urile din celelalte bucăți, toți cei 4 studenți au luat 0 la ea, dar nu se vede ce au bifat. Încredere mare pe teorie.

Notă: în bucata D nu există bife de corect/greșit. Unde am găsit aceeași întrebare corectată în review-urile din bucățile A, B sau C, am scris asta la „Motivare”.

---

### Q1. Indicatorul de fiabilitate t₀,₂ = 2000 h are semnificația:
- Text OCR original (scurt): „Indicatorul de fiabilitate t0.2 = 2000 h are semnificaţia: … media timpului de bună funcţionare … inferioară a 2000 h / frecvenţa defectărilor … 0,2 / … garantat … 20% / … garantat … 80%” (pag. 129, 133, 151, 161, 166)
- Figură: nu e cazul.
- Variante:
  - media timpului de bună funcționare a sistemului este inferioară valorii de 2000 h
  - frecvența defectărilor sistemului corespunzătoare unei durate a misiunii de 2000 h este de 0,2
  - sistemul poate fi garantat că funcționează 2000 h cu probabilitatea de 20%
  - sistemul poate fi garantat că funcționează 2000 h cu probabilitatea de 80%
- **Răspuns corect:** sistemul poate fi garantat că funcționează 2000 h cu probabilitatea de 80%
- Motivare: t₀,₂ e cuantila de ordin 0,2: F(2000 h) = 0,2, deci R(2000 h) = 0,8. Asta e perioada de garanție. „Frecvența defectărilor” înseamnă f(t), densitatea, nu F(t), deci varianta e falsă. Media nu e inferioară: la legea exponențială, m = 2000/ln(1/0,8) ≈ 8963 h > 2000 h. Într-un review din bucata A, cine a bifat și „frecvența … 0,2” a luat 0.
- Încredere: mare

### Q2. Normativul MIL-STD-105 / ISO 2859 se referă la:
- Text OCR original (scurt): „Normativul MIL-STD 105 / ISO 2859 se referă la: controlul statistic al calităţii la recepţie prin atribute / … prin măsurare / controlul pe flux al calităţii prin atribute / controlul progresiv al calităţii prin măsurare” (pag. 129, 132, 133, 148, 153, 163, 175)
- Figură: nu e cazul.
- Variante:
  - controlul statistic al calității la recepție prin atribute
  - controlul statistic al calității la recepție prin măsurare
  - controlul pe flux al calității prin atribute
  - controlul progresiv al calității prin măsurare
- **Răspuns corect:** controlul statistic al calității la recepție prin atribute
- Motivare: MIL-STD-105E / ISO 2859 sunt planuri de eșantionare pentru recepție prin atribute. Pentru recepția prin măsurare există MIL-STD-414 / ISO 3951.
- Încredere: mare

### Q3. Pentru un televizor cu tub cinescop, implozia tubului cinescop constituie:
- Text OCR original (scurt): „implozia tubului cinescop: constituie un defect critic pentru care AQL se alege în gama [1,5 ... 4 %] / … major … [1,5 ... 4 %] / … major … [0,1 ... 0,4 %] / … critic … [0,1 ... 0,4 %]” (pag. 130, 151)
- Figură: nu e cazul.
- Variante:
  - un defect critic, pentru care AQL se alege în gama [1,5 … 4 %]
  - un defect major, pentru care AQL se alege în gama [1,5 … 4 %]
  - un defect major, pentru care AQL se alege în gama [0,1 … 0,4 %]
  - un defect critic, pentru care AQL se alege în gama [0,1 … 0,4 %]
- **Răspuns corect:** un defect critic, pentru care AQL se alege în gama [0,1 … 0,4 %]
- Motivare: implozia pune în pericol utilizatorul, deci defectul e critic. Defectele critice primesc cel mai mic AQL, adică 0,1…0,4 %. Gama 1,5…4 % e pentru defecte minore. Pentru comparație, în bucata B „lipsa imaginii” are ca variantă „defect major [0,4…1,5 %]”.
- Încredere: mare

### Q4. Dacă pentru o componentă, având legea uzuală de distribuție pentru componente electronice, media timpului de bună funcționare este de 10³ ore, abaterea medie pătratică a timpului de funcționare este:
- Text OCR original (scurt): „media timpului de bună funcţionare este de 103 ore, abaterea medie pătratică … este: 10-6 ore / 106 ore / 10 3 ore / 10 ore” (pag. 147). Pag. 130 conține aceeași întrebare, foarte deformată.
- Figură: nu e cazul.
- Variante:
  - 10⁻⁶ ore [nesigur: ar putea fi 10⁻³]
  - 10⁶ ore
  - 10³ ore
  - 10 ore
- **Răspuns corect:** 10³ ore
- Motivare: legea uzuală pentru componente electronice e cea exponențială, la care σ = m = 1/λ, deci σ = 10³ h. 10⁶ ar fi dispersia D = σ², în h², nu abaterea. În bucata A, 4 studenți au luat 0 aici, dar din OCR nu se vede ce au bifat.
- Încredere: mare (pe teorie)

### Q5. Conform normativului MIL-STD-105E / ISO 2859, se definesc un număr de:
- Text OCR original (scurt): „5 niveluri de control (2 generale 3 speciale) / 9 niveluri (4 generale, 5 speciale) / 7 niveluri (3 generale, 4 speciale) / 4 niveluri (2 generale, 2 speciale)” (pag. 131, 144, 150)
- Figură: nu e cazul.
- Variante:
  - 4 niveluri de control (2 generale, 2 speciale)
  - 5 niveluri de control (2 generale, 3 speciale)
  - 7 niveluri de control (3 generale, 4 speciale)
  - 9 niveluri de control (4 generale, 5 speciale)
- **Răspuns corect:** 7 niveluri de control (3 generale, 4 speciale)
- Motivare: există 3 niveluri generale (I, II, III, cu II nivelul normal) și 4 speciale (S-1…S-4).
- Încredere: mare

### Q6. Încercare de fiabilitate pe n = 100 componente, cu t(h) = 100, 200, 300, 400 și r_cum = 5, 10, 15, 20. Se pot calcula următorii indicatori de fiabilitate (varianta pe intervalul 200–400 h):
- Text OCR original (scurt): „Az(200,400) = 5,5•10·4 h·1 / Af(200,400) = 5,10·4 h·1 / Af(200,400) = 5,10·4 h / Az(200,400) = 5,10·4 h·1” (pag. 150). Pag. 131 are același tabel, cu enunțul „se poate calcula următorul indicator de fiabilitate”, dar fără variante vizibile.
- Figură: nu e cazul. Tabelul e în text.
- Variante:
  - ẑ(200,400) = 5,5·10⁻⁴ h⁻¹ (probabil 5,55 sau 5,56, ultima cifră s-a pierdut)
  - f̂(200,400) = 5·10⁻⁴ h⁻¹
  - f̂(200,400) = 5·10⁻⁴ h
  - ẑ(200,400) = 5·10⁻⁴ h⁻¹
- **Răspuns corect:** ẑ(200,400) ≈ 5,5(6)·10⁻⁴ h⁻¹ și f̂(200,400) = 5·10⁻⁴ h⁻¹
- Motivare:
  - Δr = 20 − 10 = 10 și Δt = 200 h.
  - f̂ = Δr/(n·Δt) = 10/(100·200) = 5·10⁻⁴ h⁻¹. Varianta cu unitatea „h” e greșită.
  - ẑ = Δr/(n(200)·Δt) = 10/(90·200) = 5,56·10⁻⁴ h⁻¹, unde n(200) = 100 − 10 = 90 de componente încă în funcțiune la începutul intervalului.
  - Tabel complet, pentru varianta de la pag. 131 sau pentru alte intervale:
    - F̂(100, 200, 300, 400) = 0,05; 0,10; 0,15; 0,20 și R̂ = 0,95; 0,90; 0,85; 0,80.
    - f̂ = 5·10⁻⁴ h⁻¹ pe orice interval.
    - ẑ(0,100) = 5·10⁻⁴, ẑ(100,200) = 5,26·10⁻⁴, ẑ(200,300) = 5,56·10⁻⁴, ẑ(300,400) = 5,88·10⁻⁴, ẑ(100,300) = 5,26·10⁻⁴ h⁻¹.
    - m și D nu se pot estima neparametric, fiindcă încercarea e trunchiată (au cedat doar 20 din 100). Nu se extrapolează nimic dincolo de 400 h.
- Încredere: mare

### Q7. Aceeași încercare (n = 100; r_cum = 5, 10, 15, 20 la 100…400 h), varianta pe intervalul 300–400 h:
- Text OCR original (scurt): „Af(300,400) = 15-10-4 h / Az(300,400) = 5,88·10-4 h-1 / Az(300,400) = 15·10-4 h-1 / Af(300,400) = 5·10-4 h-1” (pag. 159, 164)
- Figură: nu e cazul.
- Variante:
  - f̂(300,400) = 15·10⁻⁴ h
  - ẑ(300,400) = 5,88·10⁻⁴ h⁻¹
  - ẑ(300,400) = 15·10⁻⁴ h⁻¹
  - f̂(300,400) = 5·10⁻⁴ h⁻¹
- **Răspuns corect:** ẑ(300,400) = 5,88·10⁻⁴ h⁻¹ și f̂(300,400) = 5·10⁻⁴ h⁻¹
- Motivare: Δr = 5 și Δt = 100 h. f̂ = 5/(100·100) = 5·10⁻⁴ h⁻¹. ẑ = 5/(85·100) = 5,88·10⁻⁴ h⁻¹, cu n(300) = 85. Valoarea 15·10⁻⁴ ar folosi r_cum = 15 în loc de Δr, deci e greșită.
- Încredere: mare

### Q8. O diagramă cauză-efect este o combinație între:
- Text OCR original (scurt): „O diagramă cauză-efect este o combinaţie între: arborii de evenimente şi reţelele Petri / arborii de defectare şi arborii de evenimente / … şi grafurile de fiabilitate / … şi diagramele de fiabilitate” (pag. 132, 147)
- Figură: nu e cazul.
- Variante:
  - arborii de evenimente și rețelele Petri
  - arborii de defectare și arborii de evenimente
  - arborii de defectare și grafurile de fiabilitate
  - arborii de defectare și diagramele de fiabilitate
- **Răspuns corect:** arborii de defectare și arborii de evenimente
- Motivare: diagrama cauză-consecință combină un arbore de defectare, pentru cauze, cu un arbore de evenimente, pentru consecințe.
- Încredere: mare

### Q9. Caracteristica operativă a planului de control de recepție atributiv prin sondaj:
- Text OCR original (scurt): „reprezintă variaţia probabilităţii de acceptare a lotului în funcţie de proporţia de defecte din lot / este cu atât mai abruptă cu cât controlul este mai sever / … mai puţin sever / … probabilităţii de respingere …” (pag. 130, 147, 156, 165, 175)
- Figură: nu e cazul.
- Variante:
  - reprezintă variația probabilității de acceptare a lotului în funcție de proporția de defecte din lot
  - este cu atât mai abruptă cu cât controlul este mai sever
  - este cu atât mai abruptă cu cât controlul este mai puțin sever
  - reprezintă variația probabilității de respingere a lotului în funcție de proporția de defecte din lot
- **Răspuns corect:** variația probabilității de **acceptare** în funcție de proporția de defecte, plus „este cu atât mai abruptă cu cât controlul este mai sever”
- Motivare: curba OC este Pa(p). Un control mai sever o face mai abruptă și o apropie de caracteristica ideală. Bucata A confirmă cu bife (2/2).
- Încredere: mare

### Q10. Dacă pentru o componentă, având legea uzuală de distribuție pentru componente electronice (exponențială), rata defectărilor este de 10⁻² ore⁻¹, cuantila de ordinul 0,2 a timpului de funcționare este:
- Text OCR original (scurt): „rata defectărilor este de 10· 2 ore · 1, cuantila de ordinul 0,2 … 10· 2 , ln(1/0,8) ore / 102 • ln(1/0,8) ore / 102 • ln(1 /0,2) ore / 1 o· 2 . ln(1 /0,2) ore” (pag. 144, 146, 162, 163, 171, 173)
- Figură: nu e cazul.
- Variante:
  - 10⁻² · ln(1/0,8) ore
  - 10² · ln(1/0,8) ore
  - 10² · ln(1/0,2) ore
  - 10⁻² · ln(1/0,2) ore
- **Răspuns corect:** 10² · ln(1/0,8) ore (≈ 22,3 h)
- Motivare: F(t_α) = α, deci 1 − e^(−λt) = 0,2 și t₀,₂ = (1/λ)·ln(1/(1−0,2)) = 10²·ln(1/0,8) h.
- Încredere: mare

### Q11. Se consideră diagrama de fiabilitate de mai jos, unde R_A = … = R_E = 0,8. Pentru sistemul considerat rezultă funcția de fiabilitate:
- Text OCR original (scurt): „RA = ... = RE = 0,8. IN A B E C … OUT … Rs = 0,394 / 0,494 / 0,594 / 0,694” (pag. 146)
- Figură: lipsește. Din aranjarea etichetelor (IN–A … E–OUT, cu B sus și C, D jos) rezultă A în serie cu [B ∥ (C–D)], în serie cu E. Valoarea e confirmată de review-urile din bucata B.
- Variante:
  - Rs = 0,394
  - Rs = 0,494
  - Rs = 0,594
  - Rs = 0,694
- **Răspuns corect:** Rs = 0,594
- Motivare: Rs = R_A·R_E·[1 − (1 − R_B)(1 − R_C·R_D)] = 0,64·[1 − 0,2·0,36] = 0,64·0,928 = 0,5939 ≈ 0,594. Și verificarea cu Q17 se potrivește: F = 1 − 0,594 = 0,406.
- Încredere: mare

### Q12. O componentă de nivel de fiabilitate „grand-public” are:
- Text OCR original (scurt): „funcţia de fiabilitate mai mică de 0,99 / rata de defectare mai mare de 10-6 h-1 / rata de defectare mai mică de 10-6 h / … mai mică de 10-6 h-1” (pag. 148)
- Figură: nu e cazul.
- Variante:
  - funcția de fiabilitate mai mică de 0,99
  - rata de defectare mai mare de 10⁻⁶ h⁻¹
  - rata de defectare mai mică de 10⁻⁶ h
  - rata de defectare mai mică de 10⁻⁶ h⁻¹
- **Răspuns corect:** rata de defectare mai mare de 10⁻⁶ h⁻¹
- Motivare: clasele de fiabilitate sunt grand-public λ > 10⁻⁶ h⁻¹, industrial (10⁻⁶, 10⁻⁹], profesional (10⁻⁹, 10⁻¹²] și spațial < 10⁻¹² h⁻¹. R(t) depinde de t, deci nu definește clasa. Varianta cu „h” are unitatea greșită.
- Încredere: mare

### Q13. Calitatea și conformitatea:
- Text OCR original (scurt): „conformitatea este latura statică a calităţii / calitatea este latura statică a conformităţii / sunt concepte identice / conformitatea este latura dinamică a calităţii” (pag. 148)
- Figură: nu e cazul.
- Variante:
  - conformitatea este latura statică a calității
  - calitatea este latura statică a conformității
  - sunt concepte identice
  - conformitatea este latura dinamică a calității
- **Răspuns corect:** conformitatea este latura statică a calității
- Motivare: conformitatea înseamnă respectarea specificațiilor la momentul livrării (t = 0), adică latura statică. Latura dinamică a calității, calitatea în timp, este fiabilitatea.
- Încredere: mare

### Q14. Cu referire la diagrama de fiabilitate din figura de mai jos, reprezintă legături minimale următoarele combinații:
- Text OCR original (scurt): „reprezintă legături minimale următoarele combinaţii: … ABCIN, AEFLMOP / ADJKOQ AEFHOP / ABCGHJKQ ADHJKRS / ADLMRS, ABCGHJKN” (pag. 149, probabil și pag. 167)
- Figură: **lipsește** (diagramă mare, cu elementele A…S). Din pozițiile etichetelor din OCR (pag. 149, 167, 178) am reconstruit, aproximativ, următoarea structură:
  - IN–A, apoi trei ramuri: sus B–C, la mijloc D, jos E–F.
  - G e un element vertical între nodul de după C și nodul de după D.
  - Treapta a doua: sus I, la mijloc H–J–K, jos L–M.
  - La ieșire e un bloc de 4 ramuri în paralel spre OUT: N ∥ (O–P) ∥ Q ∥ (R–S).
  - Ce susține reconstrucția: rândul de etichete „A D H J K Q” (H e pe rândul din mijloc, deci orizontal) și rândul „IN G O P” (G e între rândul de sus și cel din mijloc, deci vertical).
- Variante:
  - ABCIN, AEFLMOP
  - ADJKOQ, AEFHOP
  - ABCGHJKQ, ADHJKRS
  - ADLMRS, ABCGHJKN
- **Răspuns corect (după reconstrucție):** „ABCIN, AEFLMOP” și „ABCGHJKQ, ADHJKRS”
- Motivare: am enumerat drumurile cu python pe structura reconstruită.
  - ABCIN, AEFLMOP, ABCGHJKQ, ADHJKRS și ABCGHJKN sunt legături minimale.
  - ADJKOQ nu e legătură: O și Q sunt pe ramuri diferite ale blocului de ieșire, iar fără P drumul nu ajunge la OUT. În plus, sare peste H.
  - AEFHOP nu e legătură: nu există o conexiune de jos la mijloc și lipsesc J și K.
  - ADLMRS nu e legătură: nu există conexiune D → L.
  - De aceea variantele 2 și 4 sunt false. Varianta 1 pare sigură: rândul de sus și rândul de jos sunt drumuri „drepte”.
  - Dacă în figura reală H ar fi vertical (mijloc ↔ jos), atunci ar fi corectă doar varianta 1.
- Încredere: mică

### Q15. Pentru o componentă electronică se cunoaște R(t) = 3·exp(−λt) − 3·exp(−2λt) + exp(−3λt). Pe această bază se poate calcula:
- Text OCR original (scurt): „media timpului de bună funcţionare m =5/(6·λ) / m = 15/(6·λ) / dispersia timpului de bună funcţionare m = 16/(6·λ) / media … m = 11/(6·λ) … R(t) = 3-exp(-λt) - 3-exp(-2λt) + exp(-3λt)” (pag. 149)
- Figură: nu e cazul.
- Variante:
  - media timpului de bună funcționare m = 5/(6λ)
  - media timpului de bună funcționare m = 15/(6λ)
  - dispersia timpului de bună funcționare = 16/(6λ) [nesigur: OCR scrie „dispersia … m = 16/(6λ)”]
  - media timpului de bună funcționare m = 11/(6λ)
- **Răspuns corect:** m = 11/(6λ)
- Motivare: m = ∫₀^∞ R dt = 3/λ − 3/(2λ) + 1/(3λ) = (18 − 9 + 2)/(6λ) = 11/(6λ). Este un sistem cu 3 componente identice în paralel: R = 1 − (1 − e^(−λt))³. Dispersia reală este D = 2∫t·R dt − m² = 85/(18λ²) − 121/(36λ²) = 49/(36λ²), iar o dispersie are oricum unitatea 1/λ². Bucata C confirmă m = 11/(6λ).
- Încredere: mare

### Q16. Comparând metodele neparametrice, respectiv parametrice de estimare a indicatorilor de fiabilitate, care dintre următoarele aserțiuni sunt valabile:
- Text OCR original (scurt): „metodele neparametrice permit extrapolarea … / metodele parametrice permit extrapolarea … / metodele neparametrice permit o mai bună valorificare … / metodele parametrice permit o mai bună valorificare …” (pag. 151, 154, 170, 172)
- Figură: nu e cazul.
- Variante:
  - metodele neparametrice permit extrapolarea indicatorilor de fiabilitate pentru durate de timp diferite de durata încercării
  - metodele parametrice permit extrapolarea indicatorilor de fiabilitate pentru durate de timp diferite de durata încercării
  - metodele neparametrice permit o mai bună valorificare a rezultatelor încercării
  - metodele parametrice permit o mai bună valorificare a rezultatelor încercării
- **Răspuns corect:** cele două aserțiuni despre metodele **parametrice** (extrapolare și mai bună valorificare)
- Motivare: odată ce ai identificat legea și i-ai estimat parametrii, poți calcula indicatorii pentru orice t, iar informația din încercare e folosită mai bine. Estimările neparametrice sunt valabile numai în intervalul încercării. Bucata A confirmă cu bife.
- Încredere: mare

### Q17. Se consideră diagrama de fiabilitate de mai jos, unde R_A = … = R_E = 0,8. Pentru sistemul considerat rezultă funcția de nonfiabilitate:
- Text OCR original (scurt): „unde RA = .. = RE = 0,8 … IN E OUT A C D … funcţia de nonfiabilitate: Fs = 0,306 / 0,606 / 0,506 / 0,406” (pag. 155, 156, 174)
- Figură: lipsește. E aceeași diagramă ca la Q11: A în serie cu [B ∥ (C–D)], în serie cu E.
- Variante:
  - Fs = 0,306
  - Fs = 0,406
  - Fs = 0,506
  - Fs = 0,606
- **Răspuns corect:** Fs = 0,406
- Motivare: Fs = 1 − Rs = 1 − 0,594 = 0,406 (calculul e la Q11). Bucata A are bifa la 0,406.
- Încredere: mare

### Q18. Pentru proiectarea unui plan de control prin atribute folosind normativul MIL-STD-105 / ISO 2859 trebuie date:
- Text OCR original (scurt): „volumul eşantionului, riscul cumpărătorului, nivelul de control, AQL / volumul eşantionului, nivelul de control, riscul producătorului, riscul cumpărătorului / volumul lotului, nivelul de control, AQL, tipul sondajului / volumul lotului, tipul sondajului, riscul producătorului, riscul cumpărătorului” (pag. 157, 179)
- Figură: nu e cazul.
- Variante:
  - volumul eșantionului, riscul cumpărătorului, nivelul de control, AQL
  - volumul eșantionului, nivelul de control, riscul producătorului, riscul cumpărătorului
  - volumul lotului, nivelul de control, AQL, tipul sondajului
  - volumul lotului, tipul sondajului, riscul producătorului, riscul cumpărătorului
- **Răspuns corect:** volumul lotului, nivelul de control, AQL, tipul sondajului
- Motivare: volumul lotului și nivelul de control dau litera-cod. Litera-cod, AQL și tipul sondajului (simplu, dublu sau multiplu), la severitate normală, întărită sau redusă, dau n, A și R. Volumul eșantionului rezultă din tabel, nu e o dată de intrare. Riscurile α și β nu se dau în MIL-STD-105; ele apar la alte metode de proiectare.
- Încredere: mare

### Q19. Modelarea variației ratei defectărilor în funcție de solicitări este realizată utilizând:
- Text OCR original (scurt): „Modelarea variaţiei ratei defectărilor în funcţie de solicitări este realizată utilizând: legea binomială / legea lui Arrhenius / legea lui Kolmogorov - Smirnov / legea lineară” (pag. 157–158, 167, 174)
- Figură: nu e cazul.
- Variante:
  - legea binomială
  - legea lui Arrhenius
  - legea lui Kolmogorov–Smirnov
  - legea lineară
- **Răspuns corect:** legea lui Arrhenius
- Motivare: dependența lui λ de solicitarea termică se modelează cu legea Arrhenius, λ ∝ exp(−Ea/kT), care stă și la baza factorilor π_T din MIL-HDBK-217. Kolmogorov–Smirnov e un test de concordanță, binomiala e o lege discretă de eșantionare, iar „legea lineară” e un distractor.
- Încredere: medie

### Q20. Sunt modele de fiabilitate bazate pe insucces (defectare):
- Text OCR original (scurt): „arborii de evenimente / reţelele Petri / arborii de defectare / AMDEC / FMEA” (pag. 158, 164, 167, 176)
- Figură: nu e cazul.
- Variante:
  - arborii de evenimente
  - rețelele Petri
  - arborii de defectare
  - AMDEC / FMEA
- **Răspuns corect:** arborii de defectare și AMDEC / FMEA
- Motivare: arborii de defectare și AMDEC/FMEA pornesc de la defectări, adică de la insucces. Diagramele și grafurile de fiabilitate sunt modele bazate pe succes. Bucata A are bifele pe aceste două variante (corect, 1/1).
- Încredere: mare

### Q21. Controlul calității prin atribute presupune că:
- Text OCR original (scurt): „calitatea produselor se controlează prin eşantionare / se ia o decizie binară (de tipul "produs corespunzător"/"produs necorespunzător") … / niciunul dintre răspunsuri / se face un control 100% …” (pag. 160, 167, 168, 170)
- Figură: nu e cazul.
- Variante:
  - calitatea produselor se controlează prin eșantionare
  - se ia o decizie binară („produs corespunzător” / „produs necorespunzător”) asupra calității produselor
  - niciunul dintre răspunsuri
  - se face un control 100% asupra calității produselor
- **Răspuns corect:** se ia o decizie binară („corespunzător” / „necorespunzător”) asupra calității produselor
- Motivare: „prin atribute” înseamnă că fiecare produs e clasat bun sau defect, fără să se măsoare o valoare. Asta poate fi făcut prin eșantionare sau 100%, deci niciuna dintre aceste două variante nu e o presupunere a controlului. În review-urile din bucățile A și B, cine a bifat „eșantionare” a luat 0, iar bifa ✓ e pe „decizie binară”.
- Încredere: mare

### Q22. Modelarea fiabilității componentelor și sistemelor poate fi realizată utilizând una sau ambele legi statistice menționate mai jos:
- Text OCR original (scurt): „legea log-normală; legea Weibull / legea binomială; legea hipergeometrică / legea liniară; legea binomială / legea exponenţială; legea normală” (pag. 160–161, 165, 179)
- Figură: nu e cazul.
- Variante:
  - legea log-normală; legea Weibull
  - legea binomială; legea hipergeometrică
  - legea liniară; legea binomială
  - legea exponențială; legea normală
- **Răspuns corect:** „legea log-normală; legea Weibull” și „legea exponențială; legea normală”
- Motivare: legile exponențială, normală, log-normală și Weibull sunt legile continue clasice pentru timpul de bună funcționare. Binomiala și hipergeometrica țin de controlul statistic prin eșantionare. Binomiala apare și la sistemele k din n, dar hipergeometrica nu e o lege de fiabilitate. „Legea liniară” nu e o lege statistică. De aceea variantele 2 și 3 sunt false.
- Încredere: medie

### Q23. Dacă pentru o componentă, având legea uzuală de distribuție a timpului de bună funcționare pentru componente electronice, abaterea medie pătratică a timpului de bună funcționare este de 10³ ore, atunci media timpului de bună funcționare este:
- Text OCR original (scurt): „abaterea medie pătratică a timpului de bună funcţionare este de 10 3 ore, atunci media timpului de bună …” (pag. 164; variantele sunt tăiate)
- Figură: nu e cazul.
- Variante: [nesigur: nu se văd în OCR. Probabil sunt ca la Q4: 10⁻⁶ (sau 10⁻³), 10⁶, 10³ și 10 ore]
- **Răspuns corect:** 10³ ore
- Motivare: la legea exponențială m = σ = 1/λ, deci m = 10³ h. Dispersia ar fi 10⁶ h², dar asta nu e media.
- Încredere: medie (teoria e sigură, variantele lipsesc)

### Q24. Pentru o componentă electronică se cunoaște f(t) = c₁·λ₁·exp(−λ₁t) + c₂·λ₂·exp(−λ₂t). Pe această bază se poate calcula indicatorul de fiabilitate:
- Text OCR original (scurt): „F(t) = c1·exp(-λ1 t) - c2·exp(-λ2 t) / F(t) = c1·exp(-λ1 t) + c2·exp(-λ2 t) / funcţia de fiabilitate: R(t) = c1·exp(-λ1 t) + c2·exp(-λ2 t) / R(t) = (c1+c2)·exp(-λ1 t) + (c1+c2)·exp(-λ2 t)” (pag. 165, 168, 169)
- Figură: nu e cazul.
- Variante:
  - funcția de repartiție a timpului de funcționare: F(t) = c₁·exp(−λ₁t) − c₂·exp(−λ₂t)
  - funcția de repartiție a timpului de funcționare: F(t) = c₁·exp(−λ₁t) + c₂·exp(−λ₂t)
  - funcția de fiabilitate: R(t) = c₁·exp(−λ₁t) + c₂·exp(−λ₂t)
  - funcția de fiabilitate: R(t) = (c₁ + c₂)·exp(−λ₁t) + (c₁ + c₂)·exp(−λ₂t)
- **Răspuns corect:** funcția de fiabilitate R(t) = c₁·exp(−λ₁t) + c₂·exp(−λ₂t)
- Motivare: R(t) = ∫ₜ^∞ f(u) du = c₁e^(−λ₁t) + c₂e^(−λ₂t), cu c₁ + c₂ = 1. De aici F = 1 − R = 1 − c₁e^(−λ₁t) − c₂e^(−λ₂t), care nu corespunde niciunei variante cu F. Bucata A are bifa ✓ pe această variantă.
- Încredere: mare

### Q25. Cu referire la diagrama de fiabilitate din figura de mai jos, reprezintă tăieturi minimale următoarele combinații:
- Text OCR original (scurt): „reprezintă tăieturi minimale următoarele combinaţii: … ~ A, NOQS / ~ BDF, IJM / (l ABEF, IJARS / n 111<1 M l\l()P()R<;” (pag. 178)
- Figură: **lipsește**. E aceeași diagramă A–S ca la Q14 (vezi reconstrucția de acolo): A în serie la intrare, prima treaptă B–C / D / E–F, a doua treaptă I / H–J–K / L–M și la ieșire N ∥ O–P ∥ Q ∥ R–S.
- Variante:
  - A, NOQS
  - BDF, IJM
  - ABEF, IJ?RS [nesigur: poate IJKRS]
  - ? M, NOPQRS [nesigur: OCR complet stricat, poate „IJKLM, NOPQRS” sau „HJKLM, NOPQRS”]
- **Răspuns corect:** „A, NOQS” și „BDF, IJM”
- Motivare:
  - A e în serie (apare în toate drumurile), deci {A} e tăietură minimală.
  - {N, O, Q, S} taie toate cele 4 ramuri ale blocului de ieșire, deci e tăietură minimală.
  - {B, D, F} taie cele 3 ramuri de după A, deci e tăietură minimală.
  - {I, J, M} taie cele 3 ramuri ale treptei a doua, deci e tăietură minimală.
  - ABEF îl conține pe A, care singur e deja tăietură, deci nu e minimală. Varianta 3 e falsă oricum ar arăta figura.
  - NOPQRS îl conține pe NOQS, deci nu e minimală. Varianta 4 e falsă.
  - Am verificat cu python pe structura reconstruită.
  - Risc: dacă în figura reală H ar ocoli J (H direct spre ieșire), IJM n-ar mai fi tăietură. Pentru restul concluziilor, topologia nu contează.
- Încredere: medie
