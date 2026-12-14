# CAF – Lucrarea finală de verificare (test grilă)

- **Când/unde:** marți 15 dec 2026, ora 13:00, sala A01 (LEU, corp A, parter), prezență fizică, act de identitate. Quiz Moodle pe
  laptopul/telefonul propriu (internet, baterie, user/parolă/OTP; nu sunt prize). Se închide cel târziu la 13:46 (ceasul serverului).
  Voie: o foaie de formule scrisă de mână, față-verso, doar formule (fără text/scheme), ciornă, calculator științific. Orice altă pagină
  web / aplicație = fraudă. Întrebări cu 1 sau mai multe răspunsuri corecte; răspunsurile incomplete nu se punctează (în toate
  încercările din 2021: totul-sau-nimic). Punctaj final: 40% lab, 40% lucrarea finală, 20% teme.
- **Cererea lui Traian (12–13 dec 2026):** să treacă prin toate grilele și pozele din Drive (folderul 1B6fyo1p2VWIJlbO9ZCpT2f5oQGbbmzpa),
  să le rezolve, teorie inițială, grile noi probabile din cursuri, plus foaia de formule; „de bun simț”, punctaj cât mai mare.
- **Livrabile (`caf/examen/`):**
  - `CAF conspect lucrare finala.pdf` – info + strategie; Partea I teorie (11 capitole, din cursurile 1–6 + laboratoare); Partea II
    grilele din anii trecuți (52 distincte, din ~200 de apariții), cu răspunsul bifat, explicație, sursă, încredere; Partea III grile noi
    (102, din cursuri și fișa L5).
  - `CAF context AI.md` (14 dec) – context pentru un LLM care rezolvă grile, la cererea lui Traian strict sub 12 000 de caractere
    (~10 400): cum alege variantele, cheia Moodle a grilelor repetate pe un rând fiecare, algoritmi și formule, teorie minimă; fără
    logistică de examen și fără moduri de tutorat. Scris direct. Versiunea lungă (~206 000 de caractere, cu tot conspectul, P1–P52,
    N1–N102, laboratoare, colocviu) e în `sursa/lucru/CAF context AI (lung).md` (`sursa/genereaza_context_ai.py`).
  - `CAF foaie de formule (model de copiat).pdf` – 2 pagini A4, doar formule, de copiat de mână pe o foaie față-verso.
- **Materiale (`materiale/drive/`):** `caf.pdf` (5 încercări mai 2021), `CAF Probleme rezolvate.pdf`, 5 poze apr 2026,
  `CAF_GRILE_2 (text din Drive).txt` (OCR-ul celor 179 de pagini; PDF-ul de 44,8 MB nu trece de limita de 10 MB a conectorului Drive),
  `caf-copy (enunturile, din Drive).txt` (doar enunțurile; PDF-ul de 12,8 MB nu s-a putut descărca).
- **Surse (`sursa/`):** `banca_grile.md` (banca unificată), `grile_noi.md`, `teorie.md`, `genereaza_conspect.py`
  (markdown → HTML → PDF cu Chrome; `pip install markdown`), `foaie_formule.py`; `lucru/` = băncile parțiale pe surse (A, B, C = ian 2021,
  D = poze, cafpdf = mai 2021) și notițele pe cursuri (toate slide-urile citite ca imagini).
- **Observații despre cheie:**
  - În OCR-ul din Drive bifele Moodle au rămas ca U+F00C (✓ în cheie) / U+F00D (✗).
  - La tabelul n = 100 (5/10/15/25) cheia s-a schimbat între ian și mai 2021.
  - „Lipsa imaginii” depinde de formulare: „constituie:” → critic; „lipsa imaginii:” → major.
  - t₀,₂ = 2000 h fără varianta „80%” (apr 2026) → „niciunul”.
- **Status:** gata de învățat (13 dec 2026).
