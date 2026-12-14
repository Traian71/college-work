"""Test grila interactiv CAF: toate grilele (anii trecuti + noi), amestecate, cu explicatie la greseli.

python3 genereaza_test.py  ->  caf/examen/CAF test grile interactiv.html
"""
import base64
import html as H
import json
import os
import re
import unicodedata

AICI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AICI, "..", "..", "..", ".."))
IMG_AQ = "data:image/png;base64," + base64.b64encode(open(os.path.join(AICI, "diagrama_AQ.png"), "rb").read()).decode()


def fmt(s):
    s = unicodedata.normalize("NFD", s.strip())
    s = H.escape(s, quote=False)
    s = re.sub(r"([A-Za-z])\u0304", r'<span class="ov">\1</span>', s)
    s = unicodedata.normalize("NFC", s)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)


TAG = re.compile(r"\s*\((?:doar )?în (?:varianta|variantele|setul|poze)[^\n]*\)\s*$|\s*\(doar în poze[^\n]*\)\s*$")


def parse(fn, sursa):
    s = open(os.path.join(AICI, fn), encoding="utf-8").read()
    out = []
    anexa = False
    for b in re.split(r"(?m)^(?=### |## )", s):
        if b.startswith("## "):
            anexa = anexa or b.startswith("## Anexă")
            continue
        if not b.startswith("### "):
            continue
        lines = b.strip().splitlines()
        m = re.match(r"### (\d+)[a-z]?\.\s*(.*)", lines[0])
        q = {"nr": int(m.group(1)), "t": m.group(2), "o": [], "x": [], "d": "", "src": "", "tip": sursa}
        if anexa:
            q["tip"] = "anexa"
        for l in lines[1:]:
            mo = re.match(r"^- \[(x|X| )\]\s*(.*)$", l)
            if mo:
                q["o"].append([TAG.sub("", mo.group(2)), mo.group(1).lower() == "x"])
            elif l.startswith("- variantele"):
                q["o"] = None
            elif l.startswith("> **Diagrama:**"):
                q["d"] = l[len("> **Diagrama:**"):].strip()
            elif l.startswith("> **Sursă:**"):
                q["src"] = re.sub(r"\s*·\s*\*\*Încredere:\*\*.*$", "", l[len("> **Sursă:**"):]).strip()
            elif l.startswith(">"):
                q["x"].append(l.lstrip("> ").strip())
        out.append(q)
    return out


def item(t, opts, de_ce, d="", img=False, src=""):
    return {"t": t, "o": opts, "x": [f"**De ce:** {de_ce}"], "d": d, "img": img, "src": src}


DIAG_AE = "IN – A – [B ∥ (C – D)] – E – OUT: A și E în serie la capete; între ele B în paralel cu ramura C – D."
CARD = "Pe baza rezultatelor unei încercări de fiabilitate pe n = 100 de componente (r_cum = număr cumulat de defectări): "

# variantele care difera de la an la an, despartite in intrebari separate
OVERRIDE = {
    15: [
        item("Pentru proiectarea unui plan de control statistic prin atribute cu ajutorul lui MIL-STD-105 trebuie cunoscute:", [
            ["N – volum lot, t_α – cuantila timpului de funcționare, N_C – nivel de control, AQL, β – risc cumpărător", False],
            ["N_C – nivel de control, n – volum eșantion, AQL, β – risc cumpărător", False],
            ["N – volum lot, AQL, N_C – nivel de control, tip sondaj, severitate control", True],
            ["niciunul dintre răspunsuri", False]],
            "Intrări: N + nivelul de control (dau litera de cod), AQL, tipul sondajului, severitatea. n, A, R ies din tabel; riscurile nu se dau.", src="mai 2021 (2/2)"),
        item("Pentru proiectarea unui plan de control prin atribute folosind normativul MIL-STD-105 / ISO 2859 trebuie date:", [
            ["volumul eșantionului, riscul cumpărătorului, nivelul de control, AQL", False],
            ["volumul eșantionului, nivelul de control, riscul producătorului, riscul cumpărătorului", False],
            ["volumul lotului, nivelul de control, AQL, tipul sondajului", True],
            ["volumul lotului, tipul sondajului, riscul producătorului, riscul cumpărătorului", False]],
            "Singura variantă fără volumul eșantionului (care iese din tabel) și fără riscuri.", src="poze examen"),
    ],
    19: [
        item("Pentru un televizor, lipsa imaginii constituie:", [
            ["un defect critic pentru care AQL se alege în gama [0,1…0,4 %]", True],
            ["un defect major, pentru care AQL se alege în gama [0,4…1,5 %]", False],
            ["un defect major pentru care AQL se alege în gama [1,5…4 %]", False],
            ["un defect minor tip A pentru care AQL se alege în gama [1,5…4 %]", False]],
            "Cheia Moodle la formularea „lipsa imaginii constituie:” e CRITIC [0,1…0,4 %] (confirmată de 8 ori). Contraintuitiv, dar așa e cheia.",
            src="ian + 11 mai 2021"),
        item("Pentru un televizor, lipsa imaginii:", [
            ["constituie un defect critic pentru care AQL se alege în gama [0,1…0,4 %]", False],
            ["constituie un defect major, pentru care AQL se alege în gama [0,4…1,5 %]", True],
            ["constituie un defect major pentru care AQL se alege în gama [1,5…4 %]", False],
            ["constituie un defect minor tip A pentru care AQL se alege în gama [1,5…4 %]", False]],
            "La formularea „lipsa imaginii:” (variante care încep cu „constituie…”), „critic” a luat 0 → bifezi MAJOR [0,4…1,5 %], ca în curs.",
            src="27 mai 2021"),
    ],
    20: [
        item("Indicatorul de fiabilitate t₀,₂ = 2000 h are semnificația:", [
            ["sistemul poate fi garantat că funcționează 2000 h cu probabilitatea de 80%", True],
            ["sistemul poate fi garantat că funcționează 2000 h cu probabilitatea de 20%", False],
            ["frecvența defectărilor sistemului corespunzătoare unei durate a misiunii de 2000 h este de 0,2", False],
            ["media timpului de bună funcționare a sistemului este inferioară valorii de 2000 h", False]],
            "F(2000) = 0,2 ⇒ R(2000) = 0,8: garanție 2000 h cu 80%. „Frecvența defectărilor” = f(t), nu F → greșit.", src="2021 (cheie Moodle)"),
        item("Indicatorul de fiabilitate t₀,₂ = 2000 h are semnificația (varianta aprilie 2026):", [
            ["niciunul dintre celelalte răspunsuri", True],
            ["sistemul poate fi garantat că funcționează 2000 h cu probabilitatea de 20%", False],
            ["frecvența defectărilor sistemului corespunzătoare unei durate a misiunii de 2000 h este de 0,2", False],
            ["media timpului de bună funcționare a sistemului este inferioară valorii de 2000 h", False]],
            "Corect ar fi „80%”, dar nu e printre variante ⇒ „niciunul”. 20% e greșit, frecvența defectărilor (f) nu e F, media nu se poate afirma.",
            src="apr 2026"),
    ],
    25: [
        item("Pentru o componentă electronică se cunoaște: R(t) = 3·exp(−λt) − 3·exp(−2λt) + exp(−3λt). Pe această bază se poate calcula:", [
            ["media timpului de bună funcționare: m = 9/(6λ)", False],
            ["dispersia timpului de bună funcționare: D = 16/(6λ)", False],
            ["media timpului de bună funcționare: m = 11/(6λ)", True],
            ["media timpului de bună funcționare: m = 15/(6λ)", False]],
            "m = ∫R dt = 3/λ − 3/(2λ) + 1/(3λ) = (18 − 9 + 2)/(6λ) = 11/(6λ). D are unitatea h², deci 16/(6λ) e greșit.", src="ian + mai 2021"),
        item("Pentru o componentă electronică se cunoaște: R(t) = 3·exp(−λt) − 2·exp(−2λt) + 2·exp(−3λt). Pe această bază se poate calcula:", [
            ["media timpului de bună funcționare: m = 5/(3λ)", False],
            ["media timpului de bună funcționare: m = 8/(3λ)", True],
            ["media timpului de bună funcționare: m = 11/(3λ)", False],
            ["media timpului de bună funcționare: m = 15/(6λ)", False]],
            "m = 3/λ − 2/(2λ) + 2/(3λ) = 2/λ + 2/(3λ) = 8/(3λ).", src="mai 2021 (3/3)"),
    ],
    26: [
        item("Pentru o componentă electronică se cunoaște: f(t) = c₁·λ₁·exp(−λ₁t) + c₂·λ₂·exp(−λ₂t). Pe această bază se poate calcula:", [
            ["funcția de fiabilitate: R(t) = c₁·exp(−λ₁t) + c₂·exp(−λ₂t)", True],
            ["funcția de fiabilitate: R(t) = (c₂ − c₁)·exp(−λ₁t) + (c₁ − c₂)·exp(−λ₂t)", False],
            ["funcția de repartiție a timpului de funcționare: F(t) = c₁·exp(−λ₁t) + c₂·exp(−λ₂t)", False],
            ["funcția de repartiție a timpului de funcționare: F(t) = c₁·exp(−λ₁t) − c₂·exp(−λ₂t)", False]],
            "R(t) = ∫ₜ^∞ f(u)du = c₁e^(−λ₁t) + c₂e^(−λ₂t); F = 1 − R, deci variantele cu F sunt false.", src="ian + mai 2021"),
        item("Pentru o componentă electronică se cunoaște: f(t) = c₁·λ₁·exp(−λ₁t) + c₂·λ₂·exp(−λ₂t). Pe această bază se poate calcula:", [
            ["media timpului de bună funcționare: m = c₁/λ₁ + c₂/λ₂", True],
            ["media timpului de bună funcționare: m = λ₁/c₁ + λ₂/c₂", False],
            ["media timpului de bună funcționare: m = λ₁/(2c₁) + λ₂/(2c₂)", False],
            ["dispersia timpului de bună funcționare: D = c₁/λ₁ + c₂/λ₂", False]],
            "m = ∫R dt = c₁/λ₁ + c₂/λ₂ (în h). λ/c are unitatea h⁻¹; D se măsoară în h².", src="ian 2021"),
    ],
    33: [
        item(CARD + "t(h) = 100, 200, 300, 400; r_cum = 5, 10, 15, 25. Se pot calcula:", [
            ["f(200,300) = 5·10⁻⁴ h⁻¹", True],
            ["z(100,400) = 10⁻³ h⁻¹", False],
            ["f(0,200) = 15·10⁻⁴ h⁻¹", False],
            ["z(200,300) = 5·10⁻⁴ h⁻¹", False]],
            "f̂(200,300) = 5/(100·100) = 5·10⁻⁴ h⁻¹ ✓. f̂(0,200) = 10/(100·200) = 5·10⁻⁴; ẑ(200,300) = 5/(90·100) = 5,56·10⁻⁴; ẑ(100,400) = 20/(95·300) = 7,02·10⁻⁴.",
            src="mai 2021"),
    ],
    34: [
        item(CARD + "t(h) = 100, 200, 300, 400; r_cum = 10, 15, 20, 25. Se pot calcula:", [
            ["F(300) = 0,8", False], ["t₀,₁ = 100 h", True], ["t₀,₁ = 10", False], ["R(400) = 0,25", False]],
            "t₀,₁: n·α = 10 defectări → atinse la 100 h. F̂(300) = 0,20; R̂(400) = 0,75; „10” e număr de defectări, nu timp.", src="mai 2021 (2/2)"),
        item(CARD + "t(h) = 100, 200, 300, 400; r_cum = 10, 15, 20, 25. Se pot calcula:", [
            ["t₀,₂ = 20", False], ["t₀,₂ = 300 h", True], ["R(200) = 0,15", False], ["F(400) = 0,25", True]],
            "t₀,₂: 20 de defectări → la 300 h. F̂(400) = 25/100 = 0,25. R̂(200) = 0,85 (0,15 e F̂).", src="mai 2021"),
    ],
    35: [
        item(CARD + "t(h) = 100, 200, 300, 400; r_cum = 5, 10, 15, 20. Se pot calcula următorii indicatori:", [
            ["ẑ(200,400) = 5,56·10⁻⁴ h⁻¹", True], ["f̂(200,400) = 5·10⁻⁴ h⁻¹", True],
            ["f̂(200,400) = 5·10⁻⁴ h", False], ["ẑ(200,400) = 5·10⁻⁴ h⁻¹", False]],
            "Δr = 10, Δt = 200 h: f̂ = 10/(100·200) = 5·10⁻⁴ h⁻¹; ẑ = 10/(90·200) = 5,56·10⁻⁴ h⁻¹ (90 bune la 200 h). Unitatea „h” la f e greșită.",
            src="poze examen"),
        item(CARD + "t(h) = 100, 200, 300, 400; r_cum = 5, 10, 15, 20. Se pot calcula următorii indicatori:", [
            ["f̂(300,400) = 15·10⁻⁴ h", False], ["ẑ(300,400) = 5,88·10⁻⁴ h⁻¹", True],
            ["ẑ(300,400) = 15·10⁻⁴ h⁻¹", False], ["f̂(300,400) = 5·10⁻⁴ h⁻¹", True]],
            "Δr = 5, Δt = 100 h: f̂ = 5/(100·100) = 5·10⁻⁴ h⁻¹; ẑ = 5/(85·100) = 5,88·10⁻⁴ h⁻¹. 15·10⁻⁴ folosește r_cum în loc de Δr.",
            src="poze examen"),
    ],
    38: [
        item("Se consideră diagrama de fiabilitate de mai jos, unde R_A = … = R_E = 0,8. Pentru sistemul considerat rezultă funcția de nonfiabilitate:", [
            ["F_S = 0,306", False], ["F_S = 0,406", True], ["F_S = 0,506", False], ["F_S = 0,606", False]],
            "R_S = 0,8·[1 − 0,2·(1 − 0,64)]·0,8 = 0,64·0,928 = 0,594 ⇒ F_S = 1 − 0,594 = 0,406.", d=DIAG_AE, src="ian + mai 2021"),
    ],
    40: [
        item("Pentru diagrama de fiabilitate de mai jos: Sunt legături minimale următoarele combinații:", [
            ["ACFGM", False], ["ABGO", True], ["ADEJKL", True], ["ABGFHIL", False]],
            "ABGO și ADEJKL sunt drumuri IN → OUT fără element în plus. ACFGM nu e drum (M e în serie cu N); ABGFHIL conține ABGL.",
            img=True, src="ian + mai 2021"),
        item("Pentru diagrama de fiabilitate de mai jos: Sunt legături minimale următoarele combinații:", [
            ["ACFHIO", False], ["BGL", False], ["ACJKPQ", True], ["ADEFGL", True]],
            "ACJKPQ și ADEFGL sunt minimale. ACFHIO are F în plus (ACHIO e deja drum); BGL nu are A, care e în serie cu tot.",
            img=True, src="apr 2026"),
    ],
    41: [
        item("Pentru diagrama de fiabilitate de mai jos: Sunt tăieturi minimale următoarele combinații:", [
            ["L̄N̄ŌP̄", True], ["B̄C̄D̄", True], ["ĀB̄C̄Ē", False], ["ĀL̄M̄ŌQ̄", False]],
            "LNOP taie blocul final (L, M–N, O, P–Q); BCD taie tot după A. Combinațiile cu A nu sunt minimale: A singur e deja tăietură.",
            img=True, src="ian + mai 2021"),
        item("Pentru diagrama de fiabilitate de mai jos: Sunt tăieturi minimale următoarele combinații:", [
            ["L̄N̄ŌQ̄", True], ["ĀḠH̄ĪK̄", False], ["B̄C̄Ē", True], ["B̄F̄ḠJ̄K̄L̄", False]],
            "LNOQ taie blocul final; BCE taie tot după A. AGHIK conține A (deja tăietură); BFGJKL nu e tăietură (rămâne A–C–H–I–M–N).",
            img=True, src="apr 2026"),
    ],
}


def build():
    qs = []
    for q in parse("banca_grile.md", "vechi"):
        if q["nr"] in OVERRIDE:
            for it in OVERRIDE[q["nr"]]:
                qs.append({"t": fmt(it["t"]), "o": [[fmt(a), c] for a, c in it["o"]], "x": [fmt(v) for v in it["x"]],
                           "d": fmt(it["d"]), "img": it["img"], "src": fmt(it["src"]), "tip": "vechi"})
            continue
        if not q["o"]:
            continue  # variantele nu se vad: nu se poate exersa
        qs.append({"t": fmt(q["t"]), "o": [[fmt(a), c] for a, c in q["o"]], "x": [fmt(v) for v in q["x"]],
                   "d": fmt(q["d"]), "img": q["nr"] in (40, 41), "src": fmt(q["src"]), "tip": "vechi"})
    for q in parse("grile_noi.md", "noi"):
        if not q["o"]:
            continue
        qs.append({"t": fmt(q["t"]), "o": [[fmt(a), c] for a, c in q["o"]], "x": [fmt(v) for v in q["x"]],
                   "d": fmt(q["d"]), "img": False, "src": fmt(q["src"]), "tip": q["tip"]})
    for i, q in enumerate(qs):
        q["id"] = i
    return qs


PAGE = r"""<!DOCTYPE html>
<html lang="ro"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CAF – test grilă de exersare</title>
<meta name="claude:search" content="Test grilă interactiv pentru examenul de Calitate și fiabilitate: întrebări cu variante multiple, în ordine aleatoare, cu verificare, scor și explicații la răspunsurile greșite. Seamănă cu un quiz Moodle de exersare, cu buton de reluare amestecată și reluare doar a greșelilor.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@600;700&family=Red+Hat+Text:wght@400;500;700&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--band:light-dark(#0b1f4b,#070f26);--bg:light-dark(#eef1f7,#0b142e);--card:light-dark(#ffffff,#131f40);--ink:light-dark(#141a2b,#e9edf7);
--mute:light-dark(#5a6377,#9aa6c2);--acc:#e0115f;--ok:light-dark(#0f7a43,#4fd18b);--okbg:light-dark(#e3f6ec,#12352a);--bad:light-dark(#c3122f,#ff6b81);--badbg:light-dark(#fde8ec,#3a1520);--line:light-dark(#d6dbe7,#2a3963)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16.5px/1.55 "Red Hat Text",system-ui,sans-serif;overflow-x:clip}
header{background:var(--band);color:#fff;padding:18px 16px 16px}
.w{max-width:860px;margin:0 auto}
h1{font:700 clamp(26px,5vw,38px)/1.05 "Red Hat Display",sans-serif;margin:0 0 6px}
header p{margin:0;color:#c9d3ee;font-size:15px}
.bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:14px}
.chip{border:1px solid #5d6f9e;background:transparent;color:#fff;border-radius:999px;padding:9px 14px;font:500 15px "Red Hat Text",sans-serif;min-height:44px;cursor:pointer}
.chip[aria-pressed=true]{background:#fff;color:#0b1f4b;border-color:#fff}
.chip.go{background:var(--acc);border-color:var(--acc);color:#fff;font-weight:700}
main{padding:16px}
.stat{display:flex;flex-wrap:wrap;gap:14px 22px;align-items:baseline;margin:2px 0 12px;color:var(--mute);font-size:15px}
.stat b{color:var(--ink);font:700 22px "Red Hat Display",sans-serif}
.prog{height:6px;background:var(--line);border-radius:6px;overflow:hidden;margin-bottom:14px}.prog i{display:block;height:100%;background:var(--acc);width:0}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:18px 18px 16px}
.tag{display:inline-block;font-size:13px;font-weight:700;padding:3px 9px;border-radius:999px;margin-bottom:8px;background:var(--line);color:var(--ink)}
.tag.vechi{background:var(--acc);color:#fff}
.q{font:700 19px/1.4 "Red Hat Display",sans-serif;margin:0 0 10px}
.diag{font-size:15px;background:var(--bg);border-left:4px solid var(--acc);padding:8px 10px;margin:0 0 12px;border-radius:4px}
.img{margin:0 0 12px;overflow-x:auto}.img img{max-width:100%;border-radius:6px;display:block}
.hint{font-size:13.5px;color:var(--mute);margin:0 0 8px}
.opts{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.opts label{display:flex;gap:12px;align-items:flex-start;border:1.5px solid var(--line);border-radius:10px;padding:11px 12px;cursor:pointer;min-height:48px}
.opts input{width:22px;height:22px;margin:1px 0 0;flex:none;accent-color:var(--acc)}
.opts label:has(input:checked){border-color:var(--acc)}
.opts label.ok{border-color:var(--ok);background:var(--okbg)}
.opts label.bad{border-color:var(--bad);background:var(--badbg)}
.opts label.miss{border-color:var(--ok);border-style:dashed}
.opts small{display:block;font-weight:700;font-size:13px;margin-top:2px}
.opts .ok small{color:var(--ok)}.opts .bad small{color:var(--bad)}.opts .miss small{color:var(--ok)}
.acts{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
button.b{font:700 16px "Red Hat Text",sans-serif;border-radius:10px;padding:11px 20px;min-height:46px;cursor:pointer;border:0;background:var(--band);color:#fff}
button.b.acc{background:var(--acc)}button.b.sec{background:transparent;color:var(--ink);border:1.5px solid var(--line)}
button:focus-visible,label:focus-within{outline:3px solid var(--acc);outline-offset:2px}
.fb{margin-top:14px;border-radius:10px;padding:12px 14px;font-size:15.5px}
.fb.ok{background:var(--okbg)}.fb.bad{background:var(--badbg)}
.fb h3{margin:0 0 6px;font:700 18px "Red Hat Display",sans-serif}.fb.ok h3{color:var(--ok)}.fb.bad h3{color:var(--bad)}
.fb p{margin:4px 0}.fb .src{color:var(--mute);font-size:13.5px}
.ov{text-decoration:overline;text-decoration-thickness:1.5px}
details summary{cursor:pointer;font-weight:700;color:var(--mute);margin-top:6px}
.end{text-align:center;padding:26px 18px}.end .big{font:700 52px/1 "Red Hat Display",sans-serif;color:var(--acc);margin:6px 0}
.end p{color:var(--mute)}
footer{color:var(--mute);font-size:13px;text-align:center;padding:8px 16px 26px}
@media (prefers-reduced-motion:no-preference){.prog i{transition:width .3s}}
</style></head><body>
<header><div class="w">
<h1>CAF – test grilă de exersare</h1>
<p>Bifează toate variantele corecte, apoi „Verifică”. Se notează ca pe Moodle: totul sau nimic.</p>
<div class="bar" id="filt">
<button class="chip" data-f="toate" aria-pressed="true">Toate</button>
<button class="chip" data-f="vechi" aria-pressed="false">Din anii trecuți</button>
<button class="chip" data-f="noi" aria-pressed="false">Noi, din curs</button>
<button class="chip" data-f="anexa" aria-pressed="false">+ anexa (detalii)</button>
<button class="chip go" id="restart">Ia-o de la capăt (amestecă)</button>
</div></div></header>
<main><div class="w">
<div class="stat"><span>Întrebarea <b id="pos">1</b> / <span id="tot">0</span></span><span>Corecte <b id="sc">0</b> din <span id="ans">0</span></span><span id="pct"></span></div>
<div class="prog"><i id="pg"></i></div>
<div id="box"></div>
</div></main>
<footer>Grilele din anii trecuți (2021 – aprilie 2026) au răspunsul din cheia Moodle; cele noi sunt construite din cursuri.</footer>
<script>
{
const Q=__DATA__;
const IMG="__IMG__";
let mode="toate", anexa=false, order=[], i=0, score=0, answered=0, wrong=[], checked=false;
const $=id=>document.getElementById(id);
function shuffle(a){for(let k=a.length-1;k>0;k--){const j=Math.floor(Math.random()*(k+1));[a[k],a[j]]=[a[j],a[k]]}return a}
function pool(){return Q.filter(q=>(mode==="toate"? q.tip!=="anexa"||anexa : mode==="vechi"? q.tip==="vechi" : mode==="noi"? (q.tip==="noi"||(anexa&&q.tip==="anexa")) : true)).map(q=>q.id)}
function start(ids){order=shuffle(ids||pool());i=0;score=0;answered=0;wrong=[];show()}
function stats(){$("pos").textContent=Math.min(i+1,order.length);$("tot").textContent=order.length;$("sc").textContent=score;$("ans").textContent=answered;
 $("pct").textContent=answered?Math.round(100*score/answered)+"% corecte":"";$("pg").style.width=(order.length?100*i/order.length:0)+"%"}
function show(){
 checked=false;stats();
 if(i>=order.length){return end()}
 const q=Q[order[i]];const opts=shuffle(q.o.map((o,k)=>({h:o[0],c:o[1],k})));
 const nc=q.o.filter(o=>o[1]).length;
 $("box").innerHTML=`<div class="card"><span class="tag ${q.tip}">${q.tip==="vechi"?"A picat în anii trecuți":q.tip==="anexa"?"Anexă – detaliu":"Nouă, din curs"}</span>
 <p class="q">${q.t}</p>${q.img?`<div class="img"><img src="${IMG}" alt="Diagrama de fiabilitate A…Q"></div>`:""}${q.d?`<p class="diag"><b>Diagrama:</b> ${q.d}</p>`:""}
 <p class="hint">Una sau mai multe variante corecte.</p>
 <ul class="opts">${opts.map(o=>`<li><label data-c="${o.c}"><input type="checkbox"><span>${o.h}</span></label></li>`).join("")}</ul>
 <div class="acts"><button class="b acc" id="chk">Verifică</button><button class="b sec" id="skip">Sari peste</button></div><div id="fb"></div></div>`;
 $("chk").onclick=check;$("skip").onclick=()=>{i++;show()};
}
function check(){
 if(checked){i++;return show()}
 checked=true;const q=Q[order[i]];let good=true;
 document.querySelectorAll(".opts label").forEach(l=>{const c=l.dataset.c==="true",on=l.querySelector("input").checked;l.querySelector("input").disabled=true;
  if(c&&on){l.classList.add("ok");l.insertAdjacentHTML("beforeend","")}
  else if(!c&&on){l.classList.add("bad");good=false;l.querySelector("span").insertAdjacentHTML("beforeend","<small>bifată greșit</small>")}
  else if(c&&!on){l.classList.add("miss");good=false;l.querySelector("span").insertAdjacentHTML("beforeend","<small>trebuia bifată</small>")}});
 answered++;if(good)score++;else wrong.push(order[i]);
 const ex=q.x.map(x=>`<p>${x}</p>`).join("")+(q.src?`<p class="src">Sursa: ${q.src}</p>`:"");
 $("fb").innerHTML=good?`<div class="fb ok"><h3>Corect</h3><details><summary>Vezi explicația</summary>${ex}</details></div>`
  :`<div class="fb bad"><h3>Greșit – răspunsul corect e marcat cu verde</h3>${ex}</div>`;
 $("chk").textContent=i+1<order.length?"Următoarea":"Vezi rezultatul";$("skip").remove();stats();$("chk").focus();
}
function end(){
 const p=answered?Math.round(100*score/answered):0;
 $("box").innerHTML=`<div class="card end"><p>Ai terminat setul</p><div class="big">${score} / ${answered}</div><p>${p}% corecte${wrong.length?` · ${wrong.length} greșite`:""}</p>
 <div class="acts" style="justify-content:center">${wrong.length?`<button class="b acc" id="rw">Refă doar greșelile (${wrong.length})</button>`:""}<button class="b" id="ra">Ia-o de la capăt (amestecă)</button></div></div>`;
 if(wrong.length)$("rw").onclick=()=>start(wrong.slice());$("ra").onclick=()=>start();
}
document.querySelectorAll("#filt .chip[data-f]").forEach(b=>b.onclick=()=>{
 if(b.dataset.f==="anexa"){anexa=!anexa;b.setAttribute("aria-pressed",anexa)}
 else{mode=b.dataset.f;document.querySelectorAll("#filt .chip[data-f]:not([data-f=anexa])").forEach(x=>x.setAttribute("aria-pressed",x===b))}
 start()});
$("restart").onclick=()=>start();
start();
}
</script>
</body></html>"""

if __name__ == "__main__":
    qs = build()
    page = PAGE.replace("__DATA__", json.dumps(qs, ensure_ascii=False)).replace("__IMG__", IMG_AQ)
    out = os.path.join(REPO, "caf", "examen", "CAF test grile interactiv.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    n = {t: sum(q["tip"] == t for q in qs) for t in ("vechi", "noi", "anexa")}
    print("scris", out, len(qs), n, len(page))
