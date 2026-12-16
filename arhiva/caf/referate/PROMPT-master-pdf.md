# Prompt pentru următorul chat: PDF-ul master CAF (temele + referatele L1–L5)

Copiază tot ce e sub linie în chatul nou (PC, repo `~/college/college-work`, fă `git pull` întâi).

---

Citește `CLAUDE.md`, apoi `arhiva/caf/referate/context.md` și `arhiva/caf/teme/context.md`. Lucrăm la CAF (Controlul și
asigurarea fiabilității). Termenul pe Moodle e **17 dec 2026, 08:59**. Am scris de mână toate temele și toate referatele.
Acum trebuie să le unești cu tabelele din Excel și cu desenele de pe foaia milimetrică, ca să iasă un PDF final.

**Ce am:**
- `caf/teme/teme_lucrari.pdf`: scanul meu de mână, 17 pagini (15 MB), cu Temele 1–4 și referatele Lucrărilor 1–5.
- `caf/Lucrarea 3/foaie-milimetrica.pdf`: cele 3 grafice de la L3, desenate de mine pe milimetric (Herlitz A4). Am pus
  punctele, dar **nu am tras dreptele**.
- `caf/Lucrarea N/CAF LN rezolvare.xlsx` (N = 1…5): tabelele calculate în Excel.
- `caf/Lucrarea N/CAF LN referat de copiat.pdf` și `caf/teme/CAF_TemaN_de_copiat.pdf`: modelele după care am copiat. Le
  folosești ca să știi ce trebuia să fie pe fiecare pagină și ce tabel lipsește unde.
- Modelele L3 la scara foii: `caf/Lucrarea 3/CAF L3 graficul N model.pdf`, generate de
  `arhiva/caf/referate/sursa/grafice_foaie_l3.py`. Scările și coordonatele punctelor în mm sunt în caseta gri din fiecare
  model și în `context.md`.

**Ce vreau:**
1. Ia scanul pagină cu pagină: randează la rezoluție mică ca să vezi conținutul și compară cu modelul de copiat.
2. Unde am lăsat loc pentru un tabel, sau unde am început un tabel de mână și l-am mâzgălit:
   - taie pagina orizontal în locul acela;
   - **scoate complet partea mâzgălită**, să nu se mai vadă nimic din ea;
   - inserează acolo tabelul corespunzător din `CAF LN rezolvare.xlsx`, ca imagine curată și lizibilă, cu aceleași
     valori ca în Excel. Doar tabelul cerut, fără formatări fancy.
   - Apoi continuă cu restul paginii de mână. Fă așa la fiecare temă și la fiecare lucrare.
3. La L3, pe fiecare din cele 3 foi milimetrice:
   - trage dreapta care se potrivește cel mai bine pe punctele mele (regresie pe punctele văzute în scan, sau pe
     coordonatele din model aliniate la caroiajul scanat);
   - linie subțire, să pară trasă cu rigla, cu pix albastru sau negru, ca restul;
   - pune foile la locul lor în referatul L3.
4. Ordinea: Tema 1, 2, 3, 4, apoi Lucrarea 1, 2, 3 (cu cele 3 foi milimetrice), 4, 5. Scoate un **PDF master**.
   - Moodle cere separat „Referate laborator” = **5 PDF-uri, câte unul pe lucrare**, iar temele au temele lor.
   - Întreabă-mă într-o linie dacă vreau și împărțirea pe fișiere pentru upload; master-ul fă-l oricum.
   - PDF-ul să fie sub ~20 MB: recomprimă imaginile, JPEG ~150 dpi e suficient.
5. Arată-mi paginile unde ai tăiat și ai inserat, ca să verific înainte de upload. Nu încărca nimic până nu zic eu.
6. Rezultatul:
   - master-ul în `caf/` (de ex. `caf/CAF teme si referate.pdf`) și o copie pe Desktop;
   - scriptul în `arhiva/caf/referate/sursa/` (de ex. `master_pdf.py`; PyMuPDF merge prin
     `uv run --no-project --with pymupdf,openpyxl`);
   - actualizează `arhiva/caf/referate/context.md` și împinge tot pe `main`.

Economisește usage: nu randa toate paginile la rezoluție mare și nu citi PDF-urile mari de referință (MIL-STD etc.).
