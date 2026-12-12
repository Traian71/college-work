"""Intrebari probabile la colocviul de laborator CAF (discutie pe baza referatelor), cu raspunsuri scurte."""
import os
import subprocess
import sys

AICI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AICI, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "arhiva", "caf", "referate", "sursa"))
from genereaza_referate import CSS, CHROME  # noqa: E402

LAB = [
    ("Lucrarea 1 – Controlul statistic de recepție (MIL-STD-105E)", [
        ("Ce este controlul statistic de recepție și de ce se face prin sondaj?",
         "Decizia de acceptare / respingere a unui lot pe baza unui eșantion aleator de n produse. Controlul 100% e scump, lent și "
         "imposibil la încercări distructive; sondajul e un test de ipoteze statistice: H1 p ≤ p0 (accept), H2 p > p0 (resping)."),
        ("Ce este caracteristica operativă? Arată pe graficul tău AQL, LQ, α, β.",
         "Pacc(p) = probabilitatea de ACCEPTARE a lotului în funcție de proporția de defecte. AQL = p la care Pacc = 1 − α; "
         "LQ = p la care Pacc = β; p0: Pacc = 0,5. α = riscul furnizorului (lot bun respins), β = riscul beneficiarului (lot slab acceptat). "
         "La controlul 100% curba e o treaptă în p0."),
        ("Cum ai ales planul? (N = 5000)",
         "N = 5000 și nivel II → litera de cod L (tabelul I) → din tabelul II-A pentru AQL: n, A, R. Ex. AQL 0,65%: n = 200, A = 3, R = 4."),
        ("Ce înseamnă săgețile din tabel? Dar # la sondajul multiplu?",
         "Săgeata = se folosește primul plan de sub / de deasupra săgeții, cu volumul de eșantion al acelui plan (de aceea la AQL 0,15% "
         "n = 315, la AQL 10% n = 125). # = acceptarea nu e permisă la acel pas (doar continuare sau respingere)."),
        ("De ce la ultimul pas (dublu / multiplu) R = A + 1?",
         "Ca să se ia obligatoriu o decizie: orice număr de defecte este fie ≤ A (accept), fie ≥ R (resping)."),
        ("Ce sunt nivelurile de control? Ce efect au?",
         "3 generale (I, II, III; uzual II) și 4 speciale (S-1…S-4). Nivel mai mare → n mai mare → curbă OC mai abruptă → riscuri α, β mai mici, cost mai mare."),
        ("Normal, sever, redus – când se trece de la unul la altul?",
         "Normal → sever: 2 din 5 loturi consecutive respinse la prima prezentare. Sever → normal: 5 loturi consecutive acceptate. "
         "Normal → redus: niciun lot respins și numărul total de defecte din ultimele 10 loturi sub limita din tabelul VIII. "
         "La sever (pct. 4: 7/8 → 5/6) A și R scad, n rămâne."),
        ("De ce curbele pentru AQL mic sunt mai la stânga?",
         "Planurile pentru AQL mic acceptă puține defecte (A mic), deci probabilitatea de acceptare scade deja la proporții mici de defecte."),
        ("Simplu, dublu sau multiplu – când?",
         "Aceeași protecție (aceeași OC). Pentru loturi foarte bune sau foarte slabe dublul / multiplul decid repede (n mediu mai mic); "
         "pentru calitate intermediară simplul e mai avantajos și mai ușor de aplicat."),
        ("Exemple de defecte critice / majore / minore la produsul tău (monitor).",
         "Critic: carcasă sub tensiune (pericol). Major: nu afișează imagine. Minor A: 1–2 pixeli morți. Minor B: zgârietură pe carcasă."),
    ]),
    ("Lucrarea 2 – Indicatori de fiabilitate, metoda neparametrică", [
        ("Când se folosește metoda neparametrică? Care e dezavantajul ei?",
         "Când nu se cunoaște / nu se poate identifica legea de distribuție. Simplă, dar valorile nu se pot extrapola în afara duratei încercării."),
        ("Scrie F̂, R̂, f̂, ẑ și explică diferența dintre f̂ și ẑ.",
         "F̂ = r/n, R̂ = (n − r)/n, f̂(t,t+Δt) = Δr/(n·Δt), ẑ(t,t+Δt) = Δr/(n(t)·Δt) = f̂/R̂(t). f̂ raportează la numărul inițial n, "
         "ẑ la produsele încă bune la începutul intervalului n(t) (rata „condiționată”). Unități: h⁻¹."),
        ("De ce f și z se estimează doar pe intervale?",
         "Din date se cunoaște doar numărul de defecte pe interval, deci se obțin valori medii, considerate constante pe intervale mici, nu valori instantanee."),
        ("Interpretează graficul z(t).",
         "„Cada de baie”: rata scade la început (defectări timpurii / de rodaj, până la ~500 h), e aproape constantă ~2·10⁻⁴ h⁻¹ "
         "(defectări aleatoare, viața utilă) și crește la sfârșit (uzură, după ~2500 h)."),
        ("Ce este cuantila t_α? Cum ai calculat t₀,₁?",
         "Momentul până la care s-au defectat n·α produse (F̂(t_α) = α) = perioada de garanție. t₀,₁: 100 de defecte, între 200 h (90) și 300 h (122) → interpolare ≈ 231 h. "
         "t₀,₉ nu se poate (s-au defectat doar 575)."),
        ("Ce înseamnă R̂(500, 1500) = 0,822?",
         "Fiabilitatea pe interval (condiționată): probabilitatea ca un tranzistor care funcționa la 500 h să funcționeze și la 1500 h = R̂(1500)/R̂(500)."),
        ("De ce nu ai calculat m̂, D̂, σ̂?",
         "Încercarea e trunchiată: la 3000 h funcționau încă 425 din 1000. Formula m̂ = Σtᵢ/n cere momentele tuturor celor n defectări. "
         "Se poate da doar o margine inferioară (m > ~2078 h). La fel la problemă (176 din 200 încă bune)."),
        ("Ce e o încercare trunchiată, fără înlocuire, exhaustivă?",
         "Trunchiată = oprită la un timp fixat (sau la un număr fixat de defecte), înainte să se defecteze toate. Fără înlocuire = produsele defecte nu se înlocuiesc (r ≤ n). "
         "Exhaustivă = continuă până se defectează toate (lucrarea 3)."),
        ("Estimație punctuală vs. interval de încredere?",
         "Punctuală = o singură valoare. Interval de încredere = limite care conțin valoarea adevărată cu probabilitatea 1 − α (nivel de încredere); bilateral sau unilateral."),
        ("Când se folosește R̂ = (n − r + 1)/(n + 1)?", "Când ultima din cele r defectări coincide chiar cu momentul t."),
    ]),
    ("Lucrarea 3 – Metode parametrice, hârtii probabilistice, Kolmogorov–Smirnov", [
        ("Care sunt etapele estimării parametrice?",
         "a) identificarea legii de distribuție (test de concordanță); b) estimarea parametrilor; c) calculul indicatorilor (se pot extrapola)."),
        ("Ce este o hârtie probabilistică? De ce F̂ = i/(n+1)?",
         "Grafic cu scările transformate astfel încât funcția de repartiție a legii testate să devină dreaptă (Weibull: ln t și ln ln(1/(1−F))). "
         "i/(n+1) e estimația lui F la momentul celei de-a i-a defectări (nu ajunge la 1 pentru ultima defectare, care nu se poate pune pe hârtie)."),
        ("În ce constă testul Kolmogorov–Smirnov?",
         "Ipoteza H0 (legea presupusă) vs H1. Se calculează ecartul maxim e_max dintre F̂ din date și F a legii; se compară cu e0(n, α): "
         "e_max ≤ e0 → accept, altfel resping. Eroare de ordinul I: resping H0 adevărată (α); ordinul II: accept H0 falsă (β, testul nu-l precizează)."),
        ("De ce ai ales Weibull?",
         "Singura acceptată la toate riscurile și cu ecartul cel mai mic (0,089); exponențiala e respinsă (ecart 0,325), normala respinsă la 0,01."),
        ("Ce înseamnă β ≈ 3 și η ≈ 613 h?",
         "β = parametru de formă: β < 1 rată descrescătoare (rodaj), β = 1 exponențială (rată constantă), β > 1 rată crescătoare (uzură); "
         "β ≈ 3,5 seamănă cu normala. η = parametru de scară = timpul la care F = 63,2%. În forma din lucrare R(t) = e^(−t^β/α), α = η^β."),
        ("Cum citești β și η pe hârtia Weibull?",
         "η: unde dreapta taie linia de 63,2%. β: panta dreptei (pe hârtia ReliaSoft – paralela prin punctul de pe linia η până la scara β)."),
        ("De ce în aplicație exponențiala e acceptată la 0,995?",
         "Pentru valoarea 0,995 banda verde din aplicație (F̂ ± limita) e foarte largă, deci aproape orice lege încape în ea; la 0,01, 0,2 și 0,5 banda e îngustă și exponențiala iese din ea."),
        ("Ce metodă folosești dacă ai doar număr de defecte pe intervale Δt?",
         "Metoda neparametrică (lucrarea 2): se obțin 4 indicatori, F, R (la capete) și f, z (medii pe intervale)."),
        ("Parametrii exponențial / normal din aplicație?",
         "Exponențial λ = 0,001821 h⁻¹ (m = 1/λ ≈ 549 h). Normal μ = 549 h, σ = 205,08 h. Weibull β = 2,974, α = 1,953·10⁸."),
    ]),
    ("Lucrarea 4 – Modele structurale de fiabilitate", [
        ("Ce este modelul structural de fiabilitate?",
         "Graful stărilor de succes: noduri = componente în bună funcționare, arce = legături logice; sistemul merge dacă există o cale de la intrare la ieșire."),
        ("Serie vs paralel: formule și media timpului de funcționare.",
         "Serie: Rs = ΠRi; cu λ constante λs = Σλi, ms = 1/Σλi (ex. 1: 1000 × 10⁻⁵ → ms = 100 h, Rs(50) = 0,607). "
         "Paralel: Rs = 1 − Π(1 − Ri); la două componente mp = 1/λ1 + 1/λ2 − 1/(λ1+λ2) = 40833 h față de 12500 h serie."),
        ("Rezervă caldă vs rece?",
         "Caldă: rezervele funcționează și sunt solicitate ca principala, preiau instantaneu (modelul paralel). Rece: așteaptă oprite, e nevoie de sesizarea defectului și comutare (se modelează separat)."),
        ("Ce este k din n?", "Sistemul merge dacă funcționează cel puțin k din n componente; k = n → serie, k = 1 → paralel."),
        ("Cum ai rezolvat puntea (ex. 4)?",
         "Formula probabilității totale cu E element cheie: Rs = RE·P(S/E) + (1 − RE)·P(S/Ē); E bun → (A∥C)(B∥D); E defect → (A–B) ∥ (C–D)."),
        ("Definește legătura și tăietura minimală. Dă exemple la punte.",
         "Legătură = elemente a căror funcționare asigură funcționarea sistemului; minimală = fără submulțime cu aceeași proprietate (AB, CD, AED, CEB). "
         "Tăietură = elemente a căror defectare defectează sistemul; minimală idem (AC, BD, AED, CEB)."),
        ("Altă metodă pentru sisteme nedecompozabile?",
         "Transfigurarea triunghi–stea (aproximativă, pentru elemente foarte fiabile), enumerarea stărilor, metoda legăturilor / tăieturilor minimale."),
        ("De ce rețeaua mesh e mai fiabilă decât inelul?",
         "Are 16 legături minimale între 1 și 5 (inelul doar 2: E și ABCD): F scade de la 0,228 la 0,0186 (de ~12 ori), cu prețul a 10 elemente în loc de 5."),
        ("Clasificarea modelelor de fiabilitate (criterii).",
         "Dependență între componente; formalism (ansambluri minimale / procese stochastice); comportament exponențial sau nu; coerență; defectări simultane sau nu; caracter aleator."),
    ]),
    ("Lucrarea 5 – Influența solicitărilor și a mediului asupra ratei defectărilor", [
        ("Ce model structural ai folosit și de ce?",
         "Serie: defectarea oricărei componente defectează sistemul; λs = Σλi = 4λR + 3λC + λT, R(t) = e^(−λs t), MTBF = 1/λs."),
        ("Ce spune legea lui Arrhenius?",
         "λ = λr + (λ0 + λ1K + λ2Kⁿ)·exp(−B/T), B = Qa/k: rata crește exponențial cu temperatura și cu solicitarea electrică K. "
         "La rezistoare se aproximează: λ se dublează la fiecare +27,5 °C."),
        ("Formula MIL-HDBK-217 pentru rezistor și ce înseamnă factorii π.",
         "λp = λb·πT·πP·πS·πQ·πE [defectări/10⁶ h]: λb rata de bază; πT temperatură; πP putere; πS stres electric; πQ calitate; πE mediu."),
        ("Ce medii ai ales pe sqconline?", "GB (Ground, Benign) – laborator; AIF (Airborne, Inhabited, Fighter) – aerian; NS (Naval, Sheltered) – naval."),
        ("Cum influențează mediul și temperatura?",
         "Mediul are efectul cel mai mare (condensator: ×36 din laborator în aerian). Scăderea temperaturii (aerian 40 → 30 °C) și calitatea mai bună (R → S, ~×3,3) scad λ."),
        ("Ce este derating-ul? Ce a arătat punctul 5?",
         "Folosirea componentelor sub valorile nominale. Rezistor 0,5 → 0,25 W: λ scade cu 42%. Condensator 5 V aplicați pe 1 V nominal (suprasolicitare, πV ≈ 580) → 0,5 V: λ scade de ~370 de ori."),
        ("De ce graficele R(t) arată ca niște drepte?",
         "λp·t e foarte mic (sub 0,002 la 1000 h), deci e^(−λt) ≈ 1 − λt; axa verticală trebuie mărită mult (nu pornește de la 0)."),
        ("RDF 2000 (bonus): din ce e format λ?",
         "λ = λdie (temperatura joncțiunii) + λpackage (ciclurile termice: n, ΔT) + λoverstress (supratensiuni, EOS), în FIT = 10⁻⁹ h⁻¹, pe baza profilului de misiune."),
    ]),
]


def html():
    corp = ""
    for titlu, qs in LAB:
        corp += f"<h2>{titlu}</h2>"
        for k, (q, a) in enumerate(qs, 1):
            corp += f'<p class="q"><b>{k}. {q}</b></p><p class="a">{a}</p>'
    extra = """
.q { margin: 6px 0 1px; } .a { margin: 0 0 4px 18px; }
h2 { border-bottom: 1px solid #999; padding-bottom: 2px; }
"""
    return f"""<!doctype html><html lang="ro"><head><meta charset="utf-8"><title>Colocviu CAF</title>
<style>{CSS}{extra}</style></head><body>
<h1>CAF – întrebări probabile la colocviul de laborator</h1>
<div class="sub">discuție individuală pe baza referatelor – răspunsuri scurte, cu valorile din referatele tale</div>
<div class="nota"><b class="t">Cum te pregătești:</b> profesorul deschide referatul tău din Moodle și te întreabă despre ce ai scris.
Recitește fiecare referat (mai ales graficele și concluziile) și răspunde cu voce tare la întrebările de mai jos; valorile numerice sunt cele din referatele tale.</div>
{corp}
</body></html>"""


if __name__ == "__main__":
    out_dir = os.path.join(REPO, "caf", "colocviu")
    os.makedirs(out_dir, exist_ok=True)
    h = os.path.join(AICI, "colocviu.html")
    with open(h, "w", encoding="utf-8") as f:
        f.write(html())
    pdf = os.path.join(out_dir, "CAF colocviu - intrebari si raspunsuri.pdf")
    subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf}", "file://" + h], check=True, capture_output=True)
    print("scris", pdf)
