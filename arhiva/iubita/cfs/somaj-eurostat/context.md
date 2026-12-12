# Iubita – șomajul în România, testarea unei ipoteze cu date Eurostat

- **Pentru cine:** Maria Anastasia Tablică. Materia nu e numită; am pus-o la `cfs/` (sociologie, ca TC2 despre
  stratificare). De mutat dacă e altă materie.
- **Cerința (din chat, 12 dec 2026, verbatim):** „formulati o intrebare de cercetare referitoare la somajul (din romania) /
  formulati o ipoteza pe care sa o puteti testa cu date din eurostat / intram pe eurostat si testam ipoteza”.
- **Ales:** întrebarea „Influențează nivelul de educație riscul de a fi șomer în România?”; ipoteza: rata șomajului scade
  pe măsură ce crește nivelul de educație (ISCED 0–2 > 3–4 > 5–8).
- **Date:** Eurostat `lfsa_urgaed`, România + UE-27, 25–64 ani, ambele sexe, 2014–2025 (actualizare 10.12.2026),
  descărcate prin API (`sursa/eurostat_tabel.py`, JSON brut și `tabel.csv` în `sursa/`). Rupturi de serie în 2014 și 2021.
- **Rezultat:** ordinea se păstrează în toți cei 12 ani, deci ipoteza se confirmă; 2025: 15,3% / 3,9% / 1,3%
  (raport ~12×, față de ~3× în UE: 10,9% / 4,8% / 3,6%).
- **Livrabil:** `iubita/cfs/somaj-eurostat/Maria Anastasia Tablică.pdf` (~1,3 pagini), din `sursa/somaj.html` (Chromium).
- **Rețea:** a fost nevoie să adaug `ec.europa.eu` la hosturile permise ale mediului „college tasks”.
