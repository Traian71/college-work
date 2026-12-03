# CAF – Lucrarea 5 (predicted reliability, MIL-HDBK-217)

- **Task:** `desfasurarea lucrarii 5.pdf`. A system of 4 R (carbon film), 3 C (ceramic) and 1 T in 3 environments: lab 20 °C,
  airborne 40 °C, naval 60 °C.
  1. Structural model and graph.
  2. λp table from sqconline.com (MIL-HDBK-217, Resistor/Capacitor MTBF).
  3. R(t) = e^(−λp·t) over 0–1000 h in 100 h steps, with 2 charts.
  4. How λ changes when one parameter changes.
  5. Lowering the electrical stress.
  - Bonus: 6. RDF 2000 models and failure rates for 2 active components (favourable / unfavourable). 7. The model for a
    complex component, e.g. a hybrid circuit.
  - Traian asked (3 Dec 2026) for it "in an excel" in `caf/Lucrarea 5/`.
- **Deliverable:** `caf/Lucrarea 5/CAF L5 rezolvare.xlsx`, one sheet per exercise, `Ex1`–`Ex7`. There are no titles
  and no explanatory text, only what the handout asks.
  - Traian's requests (3 Dec 2026):
    - first "simplifică-l mult mai mult";
    - then one sheet per exercise, strictly the lab's content, plus the bonus.
  - Sheets:
    - `Ex1`: "Model serie" and the chain of blocks.
    - `Ex2`: the handout's λp table.
    - `Ex3`: R(t) table and 2 charts.
    - `Ex4`, `Ex5`: tables only.
    - `Ex6`, `Ex7`: parameter and λ tables only; Traian did not want the formulas written out.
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
- **Bonus (RDF 2000, UTE C 80-810).** Mission profile:

  | Case | Ambient | Operation | Cycles | Other |
  |---|---|---|---|---|
  | Favourable | 30 °C | permanent | n = 365/year, ΔT = 8 °C | |
  | Unfavourable | 70 °C, higher power | on/off twice a day (n = 730) | ΔT = ΔTj/3 + tac − 15 | the IC is an interface on railways: λEOS = 100 FIT |

  - **Ex6, diode** 1N4148, DO-35 (λ0 0.07, λB 2.5, Rja 400): 2.56 FIT favourable, 19.29 FIT unfavourable.
  - **Ex6, IC** LM741, bipolar linear, N = 20, a = 22, PDIL 8 (λ3 = 9.72, Rja = 171, πα = 1.05): 11.81 FIT favourable,
    212.96 FIT unfavourable.
  - **Ex7, hybrid amplifier.**
    - Inputs:
      - Alumina substrate on FR4.
      - Add-ons: the IC and 2 diodes from Ex6, favourable case.
      - D = 25 mm, S = 6 cm².
      - 6 thick-film resistors.
    - Result: A = 48.03 FIT, B = 0.31 FIT, λ = 48.34 FIT.
  - All of these choices are my own, as the task allows ("la alegere").
- **Sources:**
  - `sursa/genereaza_l5.py` builds the workbook.
  - `sursa/genereaza_l5_v1_detaliat.py` is the first, longer version, with π-factor tables, formulas and observations.
- **Materials:** `materiale/` holds copies of the PDFs in `caf/Lucrarea 5/`.
