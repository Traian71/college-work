"""Context .md pentru un asistent AI (tutore CAF): instructiuni + examen + algoritmi de rezolvare + formule + teorie + grile + laboratoare.

Ruleaza: python3 genereaza_context_ai.py  ->  sursa/lucru/CAF context AI (lung).md
(versiunea scurta, < 12 000 de caractere, e scrisa de mana in caf/examen/CAF context AI.md)
Foloseste: teorie.md, banca_grile.md, grile_noi.md (din acest folder) si intrebarile de colocviu din arhiva/caf/colocviu/sursa.
"""
import os
import re

AICI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AICI, "..", "..", "..", ".."))


def _lab_colocviu():
    """Lista LAB din generatorul colocviului, citita fara import (acela depinde de alte module)."""
    import ast
    src = open(os.path.join(REPO, "arhiva", "caf", "colocviu", "sursa", "genereaza_colocviu.py"), encoding="utf-8").read()
    for nod in ast.parse(src).body:
        if isinstance(nod, ast.Assign) and getattr(nod.targets[0], "id", "") == "LAB":
            return ast.literal_eval(nod.value)
    raise RuntimeError("LAB negasit")


LAB = _lab_colocviu()


def citeste(nume):
    return open(os.path.join(AICI, nume), encoding="utf-8").read()


def coboara(text, cu=1):
    """Coboara titlurile markdown cu `cu` niveluri (## -> ###)."""
    return re.sub(r"(?m)^(#{1,5}) ", lambda m: "#" * (len(m.group(1)) + cu) + " ", text)


def banca_veche():
    s = citeste("banca_grile.md")
    s = re.sub(r"(?m)^# Banca de grile\s*$", "", s)
    s = re.sub(r"(?m)^### (\d+)\. ", r"### P\1. ", s)
    s = re.sub(r"întrebarea (\d+)", r"întrebarea P\1", s)
    s = re.sub(r"(?m)^- (\d+) \(", r"- P\1 (", s)
    s = re.sub(r"(?m)^- (\d+), (\d+) \(", r"- P\1, P\2 (", s)
    s = re.sub(r"(?m)^- (\d+) \(", r"- P\1 (", s)
    s = s.replace("- 8 (SA 8000), 9 (PDCA), 17 (control secvențial)", "- P8 (SA 8000), P9 (PDCA), P17 (control secvențial)")
    s = s.replace("- 44 (calcul previzional), 47 (circuit)", "- P44 (calcul previzional), P47 (circuit)")
    s = s.replace("- 45 (Arrhenius), 46 (legi statistice)", "- P45 (Arrhenius), P46 (legi statistice)")
    return coboara(s.strip(), 1)


def banca_noua():
    s = citeste("grile_noi.md")
    s = re.sub(r"(?m)^# Grile noi.*$", "", s)
    nr = 0
    out = []
    for line in s.splitlines():
        if line.startswith("### "):
            nr += 1
            line = re.sub(r"^### \d+[a-z]?\.\s*", f"### N{nr}. ", line)
        out.append(line)
    return coboara("\n".join(out).strip(), 1)


def teorie():
    s = citeste("teorie.md")
    s = s.replace("(vezi grila 2)", "(vezi grila P2)")
    return coboara(s.strip(), 1)


def colocviu():
    out = []
    for titlu, qs in LAB:
        out.append(f"### {titlu}")
        for q, a in qs:
            out.append(f"- **{q}** {a}")
        out.append("")
    return "\n".join(out)


ANTET = """# CAF – Calitate și Fiabilitate: context complet pentru un asistent AI (tutore + rezolvitor de grile)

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

"""

LABS = """## 7. Laboratoarele (ce a făcut Traian) și colocviul de laborator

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

"""


def main():
    doc = (
        ANTET
        + teorie()
        + "\n\n---\n\n## 5. Grilele din anii trecuți – rezolvate (P1–P52)\n\n"
        + "Format: `- [x]` = variantă corectă (de bifat), `- [ ]` = greșită; „De ce” = justificarea; „Sursă” = de unde știm cheia; "
          "„Încredere” = cât de sigur e răspunsul. Variantele marcate „(doar în varianta …)” apar numai într-o versiune a întrebării.\n\n"
        + banca_veche()
        + "\n\n---\n\n## 6. Grile noi probabile, construite din cursuri (N1–N102)\n\n"
        + "Același format. Nu au cheie Moodle; răspunsurile sunt luate direct din curs și verificate prin calcul. Anexa de la final "
          "(coduri, ani, personalități) are prioritate minimă.\n\n"
        + banca_noua()
        + "\n\n---\n\n"
        + LABS
        + colocviu()
    )
    out = os.path.join(AICI, "lucru", "CAF context AI (lung).md")
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    print("scris", out, len(doc), "caractere")


if __name__ == "__main__":
    main()
