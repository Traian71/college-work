# CAF – rezolvarea grilelor (Calitate și Fiabilitate, UPB ETTI, prof. Bacivarov)

## Cum alegi variantele
- Fiecare grilă are 1 sau mai multe variante corecte (des 2 din 4). Notarea e totul-sau-nimic: dai setul complet de variante corecte, nimic în plus. Judeci fiecare variantă separat (adevărat/fals).
- Dacă grila apare în „Cheia Moodle” de mai jos, urmezi cheia chiar dacă pare ciudată.
- Unități: F, R fără unitate; f, z, λ în h⁻¹; m, σ, t_α, MTBF în h; D în h². O variantă cu unitatea greșită (ex. „5·10⁻⁴ h”, „10⁻⁶ h”) e falsă.
- „niciunul dintre celelalte” e corect doar dacă toate celelalte sunt false. Atenție la R/F inversate, α vs 1−α, 10² vs 10⁻², fiabilitate (R) vs nonfiabilitate (F), acceptare vs respingere, f („frecvența defectărilor”) vs z („rata”).
- Răspunsul: variantele corecte, apoi 1–2 rânduri de justificare (la calcule, pașii).

## Cheia Moodle (grile repetate)
**Calitate, standarde**
- Calitatea și conformitatea → conformitatea e latura statică a calității.
- ISO 9000 → „specificarea terminologiei…” (nu certificarea SMC, nu produse, nu „niciunul”).
- ISO 9001 → certificarea sistemului de management al calității (ISO nu certifică produse).
- ISO 27000 → specificarea terminologiei pentru SM al securității IT. ISO 27001 → certificarea SM al securității IT. Seria 27000 → securitatea informației.
- Responsabilitate socială → SA 8000 (ISO 26000 e doar ghid). Standardele de SM se implementează pe baza ciclului PDCA (roata lui Deming).
- „CE” → „Conformitate Europeană” + marcare obligatorie (nu Calitate / Comisia Europeană).
- Securitatea și siguranța în funcționare → sunt concepte diferite + securitatea e componenta dinamică a siguranței în funcționare.

**Control de recepție**
- Control prin atribute → doar decizia binară corespunzător/necorespunzător (NU „prin eșantionare”, NU 100 %).
- Caracteristica operativă → probabilitatea de acceptare a lotului în funcție de proporția de defecte + mai abruptă cu cât controlul e mai sever.
- MIL-STD-105 / ISO 2859 → control statistic la recepție prin atribute (nu pe flux, nu prin măsurare).
- MIL-STD-105E definește 7 niveluri de control (3 generale, 4 speciale).
- Date pentru proiectarea planului cu MIL-STD-105 → volumul lotului N, nivelul de control, AQL, tipul sondajului (+ severitatea); NU volumul eșantionului, NU riscurile.
- Ultima etapă la sondaj dublu/multiplu → R = A + 1. Sondaj secvențial → volumul eșantionului nu e fixat apriori (MIL-STD-1235C).
- Implozia tubului cinescop → defect critic, AQL [0,1…0,4 %].
- Lipsa imaginii TV: enunț „…lipsa imaginii constituie:” → critic [0,1…0,4 %]; enunț „…lipsa imaginii:” cu variante „constituie…” → major [0,4…1,5 %].

**Indicatori**
- t₀,₂ = 2000 h (sau 1000 h) → sistemul poate fi garantat că funcționează 2000 h cu probabilitatea 80 %. Dacă varianta 80 % lipsește → „niciunul”. „Frecvența defectărilor … 0,2” e mereu falsă.
- Perioada de garanție; indicatorul specificat obligatoriu beneficiarului → cuantila timpului de funcționare.
- Indicatorul de catalog al componentelor electronice → rata de defectare.
- „Grand public” → rata de defectare mai mare de 10⁻⁶ h⁻¹.

**Calcule**
- R = 3e^(−λt) − 3e^(−2λt) + e^(−3λt) → m = 11/(6λ). R = 3e^(−λt) − 2e^(−2λt) + 2e^(−3λt) → m = 8/(3λ).
- f = c₁λ₁e^(−λ₁t) + c₂λ₂e^(−λ₂t) → R = c₁e^(−λ₁t) + c₂e^(−λ₂t); m = c₁/λ₁ + c₂/λ₂.
- Legea uzuală, m = 10³ h → σ = 10³ h (și invers; 10⁶ e D).
- Legea uzuală, λ = 10⁻² h⁻¹ → t₀,₂ = 10²·ln(1/0,8) ore.

**Estimare**
- Parametric vs neparametric → metodele parametrice permit extrapolarea + valorifică mai bine rezultatele încercării.
- n = 100, r_cum = 10, 15, 20, 24, 29 (100…500 h) → nu se poate estimare parametrică a F, R + se poate estimare neparametrică a F, R (m, D nu).
- n = 1000, r_cum = 10, 15, 20, 24, 29, 30 → F(300) = 0,02 + t₀,₀₁ = 100 h.
- n = 100, r_cum = 5, 10, 15, 25 (100…400 h), „Rezultă” → f(100,200) = 5·10⁻⁴ h⁻¹; dacă z-urile apar cu unitatea „h” (versiunea veche) → și f(200,400) = 15·10⁻⁴ h⁻¹ (cheia veche). „Se pot calcula” → f(200,300) = 5·10⁻⁴ h⁻¹ (versiunea veche: f(100,400) = 15·10⁻⁴ h⁻¹, nesigur).
- n = 100, r_cum = 10, 15, 20, 25 → t₀,₁ = 100 h; t₀,₂ = 300 h + F(400) = 0,25.
- n = 100, r_cum = 5, 10, 15, 20 → (200,400): f̂ = 5·10⁻⁴ h⁻¹ + ẑ ≈ 5,56·10⁻⁴ h⁻¹; (300,400): f̂ = 5·10⁻⁴ h⁻¹ + ẑ = 5,88·10⁻⁴ h⁻¹.
- Testul Kolmogorov-Smirnov → testarea legii de distribuție a momentelor de defectare, estimată din date experimentale.

**Diagrame**
- A – [B ∥ (C–D)] – E, toate 0,8 → R_S = 0,594, F_S = 0,406 (dacă variantele sunt 0,3566 / 0,2576 / 0,4566 / 0,5166 → 0,2576, nesigur).
- Punte, „modelul alăturat reprezintă” → subsistem nedecompozabil: Bayes (probabilitate totală) + triunghi–stea (NU Ohm, NU Kolmogorov-Smirnov).
- Diagrama A…Q (IN–A; sus B, jos C ∥ (D–E); F vertical între ele; sus G, jos (H–I) ∥ (J–K); final L ∥ (M–N) ∥ O ∥ (P–Q)–OUT): legături minimale ABGO, ADEJKL, ACJKPQ, ADEFGL (NU ACFGM, ABGFHIL, ACFHIO, BGL); tăieturi minimale LNOP, LNOQ, BCD, BCE (NU combinații cu A + altele, NU BFGJKL).
- Diagrama A…S: legături „ABCIN, AEFLMOP” și „ABCGHJKQ, ADHJKRS”; tăieturi „A, NOQS” și „BDF, IJM”.

**Previzional, modele**
- Calculul previzional → determinarea indicatorilor pornind de la modelele funcțional și de fiabilitate ale sistemului.
- Modelarea ratei defectărilor în funcție de solicitări → legea lui Arrhenius.
- Legi pentru modelarea fiabilității → log-normală + Weibull; exponențială + normală (NU binomială, hipergeometrică, liniară).
- Circuit cu rate de defectare constante → model serie, rata = suma ratelor.
- Bazate pe succes → diagramele de fiabilitate + grafurile de fiabilitate (și Markov, rețele Petri, arbori de evenimente). Bazate pe insucces → arborii de defectare + AMDEC/FMEA (și diagrame cauză-efect).
- Diagrama cauză-efect = combinație între arborii de evenimente și arborii de defectare.
- Cu arborele de defectare se poate face → evaluare cantitativă a probabilității evenimentului critic + evaluarea cauzelor (nesigur).
- Arbori: evenimentul de așteptat să apară în mod uzual → pentagon.

## Algoritmi și formule
- Relații: F = 1 − R; f = dF/dt = −dR/dt; z = f/R; R = exp(−∫₀ᵗ z); R(t, t+x) = R(t+x)/R(t); m = ∫₀^∞ R dt; D = 2∫₀^∞ t·R dt − m²; σ = √D; F(t_α) = α.
- ∫₀^∞ e^(−kλt) dt = 1/(kλ) ⇒ R = Σcᵢe^(−kᵢλt) → m = Σcᵢ/(kᵢλ).
- Exponențiala (legea uzuală a componentelor electronice): R = e^(−λt), z = λ, m = σ = 1/λ, D = 1/λ², t_α = (1/λ)·ln(1/(1−α)), R(m) = 0,368.
- Paralel cu 2 identice: m = 3/(2λ); 3 identice: 11/(6λ); 2 din 3: 5/(6λ); λ₁ ∥ λ₂: 1/λ₁ + 1/λ₂ − 1/(λ₁+λ₂). Serie: λ = Σλᵢ, m = 1/Σλᵢ.
- Weibull: R = exp[−((t−γ)/η)^β] = exp(−t^β/α), α = η^β scară, β formă, γ poziție, η viață caracteristică (F(η) = 63,2 %); β < 1 z descrescătoare (infantile), β = 1 exponențială, β > 1 z crescătoare (uzură).
- Tabel neparametric (n, r_cum): n(t) = n − r; F̂ = r/n; R̂ = (n−r)/n; f̂(t₁,t₂) = Δr/(n·Δt); ẑ(t₁,t₂) = Δr/(n(t₁)·Δt), cu n(t₁) = în funcțiune la începutul intervalului; t̂_α = momentul la care r_cum = n·α. NU se estimează: valori după durata încercării (fără extrapolare); m̂, D̂, σ̂ dacă nu s-au defectat toate; t̂_α neatins. Capcane: r_cum în loc de Δr, Δt greșit, unitatea „h”, n = 1000 vs 100.
- Serie R = ∏Rᵢ; paralel R = 1 − ∏(1−Rᵢ); punte cu E la mijloc: R = R_E(1 − F_AF_C)(1 − F_BF_D) + (1 − R_E)[1 − (1 − R_AR_B)(1 − R_CR_D)]; legături AB, CD, AED, CEB; tăieturi AC, BD, AED, CEB. Triunghi → stea: F₁ ≅ F₁₂F₃₁ (elemente foarte fiabile).
- Legătură minimală = drum IN → OUT din care nu poți scoate niciun element; un element în serie apare în toate. Tăietură minimală = elemente care, defecte, taie toate drumurile, fără element în plus; un element în serie e singur tăietură, deci combinațiile care îl conțin plus altele nu sunt minimale; la un bloc paralel trebuie câte un element din fiecare ramură.
- Recepție: d ≤ A acceptare, d ≥ R respingere; P_a(AQL) = 1 − α (riscul producătorului ~5 %), P_a(LQ) = β (riscul beneficiarului ~10 %), P_a(p₀) = 0,5; AOQ = p·P_a. AQL: critic 0,1…0,4 %, major 0,4…1 %, minor A 1,5…4 %, minor B 4…10 %. Sever: A și R mai mici, n la fel. Multiplu: ≤ 7 eșantioane. MIL-STD-414 = ISO 3951 = prin măsurare.
- Arbori: ȘI P = ∏Pᵢ; SAU P = 1 − ∏(1 − Pᵢ) ≈ ΣPᵢ. Simboluri: cerc = eveniment de bază, romb = nedezvoltat, dreptunghi = intermediar, pentagon (casă) = eveniment de așteptat să apară, elipsă = condițional, triunghi = transfer. FMEA: RPN = S·O·D.
- Previzional: MIL-HDBK-217 = predicția fiabilității (MIL-STD-781 = încercări); λ_p = λ_b·π_T·π_P·π_S·π_Q·π_E; R = e^(−λ_p·t); MTBF = 1/λ_p; Arrhenius: λ = λ_r + (λ₀ + λ₁K + λ₂Kⁿ)·e^(−B/T); temperatura e cauza a 55 % din defectări.

## Teorie minimă
- Laturile calității: conformitate (t = 0, statică); fiabilitate, mentenabilitate, securitate (dinamice). Fiabilitate + mentenabilitate ⇒ disponibilitate. Siguranța în funcționare = concept integrator al laturilor dinamice.
- Fiabilitate = probabilitate pe intervalul [0, t]; disponibilitate = la momentul t. Mentenabilitate = aptitudine; mentenanță = ansamblu de activități. Securitate = lipsa ieșirilor periculoase: safety (hardware), security (software).
- Fiabilitate previzională (proiectare), experimentală (laborator, prototip), operațională (exploatare reală), nominală (prescrisă în contract / caiet de sarcini).
- Cada de baie: infantile (z scade), viață utilă (z = λ constant, exponențială), uzură (z crește). Clase λ: grand public > 10⁻⁶; industrial 10⁻⁹…10⁻⁶; profesional 10⁻¹²…10⁻⁹; spațial < 10⁻¹² h⁻¹.
- Neparametric: simplu, fără lege, fără extrapolare. Parametric: întâi legea (test de concordanță: K-S, χ²), apoi parametrii; permite extrapolarea. K-S cere încercare exhaustivă; respingerea unei ipoteze e mai semnificativă decât acceptarea (β necunoscut).
- MTBF = MTTD + MTTR + MTTF. Cuantila t_α = perioada de garanție.
- Exponențială: R(t, t+x) = e^(−λx), nu depinde de vârsta t. Hârtia Weibull: η la F = 63,2 %, β = panta dreptei; hârtia normală: μ la F = 50 %.
- k din n: k = n ⇒ serie, k = 1 ⇒ paralel. Enumerarea stărilor: 2ⁿ stări. Nivel de control mai mare ⇒ n mai mare ⇒ CO mai abruptă, riscuri mai mici.
- Hipergeometrică = extragere fără repunere; binomială = cu repunere. Eroarea de ordinul I = respingi H₀ adevărată (α); ordinul II = accepți H₀ falsă (β).
- AMDEC/FMEA = analiza modurilor de defectare și a efectelor; FMECA adaugă criticitatea. Arbore de defectare: definirea sistemului (cu AMDEC) → construcția arborelui → evaluare calitativă și cantitativă → măsuri corective.
