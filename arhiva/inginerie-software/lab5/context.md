# Inginerie Software – Lab 5 (diagrame de secvență și colaborare)

- **Handout:** `materiale/IS Laborator 4 - Diagrame Sequence si Collaboration(Interaction).pdf` (Moodle, IS_Laborator_5, pus vineri 27 nov 2026 16:25).
- **Exercițiu (din fișă):** „Sa se elaboreze o diagrama de tip secventa reprezentand scenariul de promovare a unui student la un curs la care
  participa (participare la curs, laborator, sustinerea examen, eventual re-evaluare/restanta, plata taxe etc).”
- **Teams:** pe 27 nov n-am putut verifica (Teams cerea sign-in în browser pane). La Lab 4 instrucțiunea reală de pe Teams era alta decât fișa,
  deci de verificat General din ISo-A când e logat.
- **Rezolvare (27 nov):** diagramă de secvență în app.diagrams.net, ca la Lab 4: obiecte s:Student, sec:Secretariat, p:Profesor, c:Catalog,
  15 mesaje numerotate cu sintaxa din fișă ([condiție] *[iterații] nr : var := operație(arg)), perioade de activare, un mesaj către sine
  (8 : notaExamen := corecteaza(lucrare)), mesaje de răspuns punctate, bloc `alt` [notaExamen ≥ 5] promovare / [notaExamen < 5] restanță
  (plată taxă, chitanță, susținere restanță, notă). Generată cu `sursa/drawio/genereaza.py` → `.drawio` + link `#R`, printscreen editor
  cu Chrome headless 1440×900.
- **Livrabil:** `inginerie-software/lab5/IS_Lab5_secventa_promovare_student_FileMitita_Traian.png`.
- **Moodle:** pe 27 nov nu exista încă assignment; diagrama de mai sus e acum doar versiunea 1, în `sursa/versiunea1_promovare_student/`.
- **Assignmentul real (3 dec 2026): „L5 IS”**, assignid 10992, termen 4 dec 2026 00:00, orice fișiere (max 20):
  „Proiectati diagramele de secventa si colaborare pentru algoritmii din L5 APD1 - sortarea paralela.”
- **Versiunea 2 (3 dec, predată):** 4 diagrame în app.diagrams.net, generate cu `sursa/drawio/genereaza_l5_apd.py`
  (printscreen editor, Chrome headless 1440×900):
  - secvență QuickSortPar / MergeSortPar: p:Program, leftThread:Thread, rightThread:Thread (create la `new Thread`),
    1 Partition / calculul lui m, 2–3 creare, 4–5 Start(), bloc `par` cu 4.1 / 5.1 (sortarea serială în fiecare thread),
    6–7 Join() cu răspuns, la MergeSort 8 Merge(l, m, r);
  - colaborare: aceleași obiecte pe un rând, mesajele numerotate pe legături, mesajele către sine sub/peste obiecte.
  - Fișiere: `inginerie-software/lab5/IS_L5_{secventa,colaborare}_{QuickSortPar,MergeSortPar}_FileMitita_Traian.png`.
  - **Încărcat pe Moodle 3 dec 2026, status submitted** (4 fișiere).
