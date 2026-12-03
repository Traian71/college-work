# CAF – Lucrarea 5 (predicted reliability, MIL-HDBK-217)

- **Task:** `desfasurarea lucrarii 5.pdf`. A system of 4 R (carbon film), 3 C (ceramic) and 1 T in 3 environments: lab 20 °C,
  airborne 40 °C, naval 60 °C.
  1. Structural model and graph.
  2. λp table from sqconline.com (MIL-HDBK-217, Resistor/Capacitor MTBF).
  3. R(t) = e^(−λp·t) over 0–1000 h in 100 h steps, with 2 charts.
  4. How λ changes when one parameter changes.
  5. Lowering the electrical stress.
  - The bonus 6–7 (RDF 2000) was not done.
  - Traian asked (3 Dec 2026) for it "in an excel" in `caf/Lucrarea 5/`.
- **Deliverable:** `caf/Lucrarea 5/CAF L5 rezolvare.xlsx`, one sheet `Aplicatie`, fits on 1 printed page:
  - the series model as a row of blocks;
  - the λp table, the R(t) table and 2 charts;
  - small tables for questions 4 and 5, one line each.
  - Traian asked for it much simpler, without text: "simplifică-l mult mai mult".
  - Not uploaded. Moodle "Referate laborator" wants PDFs, and that is his.
- **Values** (from sqconline, 3 Dec 2026, in failures/10⁶ h):
  - Inputs:
    - Resistor RL: film, quality R, 0.5 W of 1 W.
    - Capacitor CK: ceramic, 1 µF, quality R, rated 1 V, applied 5 V, as in the handout.
    - Environments: GB / AIF / NS.

    | Component | Lab 20 °C | Airborne 40 °C | Naval 60 °C |
    |---|---|---|---|
    | Resistor | 0.000329 | 0.009279 | 0.005785 |
    | Capacitor | 0.045481 | 1.654289 | 1.683068 |

  - Q4 (airborne):

    | Change | Resistor | Capacitor |
    |---|---|---|
    | 30 °C | 0.008413 | 1.077985 |
    | Quality S | 0.002784 | 0.496287 |

  - Q5:
    - Resistor at 0.25 W: 0.000191 / 0.005378 / 0.003353.
    - Capacitor at 0.5 V: 0.000124 / 0.004505 / 0.004583. The handout's 5 V on a 1 V capacitor gives πV ≈ 580.
- **Sources:**
  - `sursa/genereaza_l5.py` builds the workbook.
  - `sursa/genereaza_l5_v1_detaliat.py` is the first, longer version, with π-factor tables, formulas and observations.
- **Materials:** `materiale/` holds copies of the PDFs in `caf/Lucrarea 5/`.
