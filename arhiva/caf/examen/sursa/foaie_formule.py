"""Foaia de formule CAF (model de copiat de mana, fata-verso, doar formule). python3 foaie_formule.py"""
import os
import subprocess

AICI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AICI, "..", "..", "..", ".."))
CHROME = os.environ.get("CHROME", "google-chrome")


def fr(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'


def ex(s):
    """exponent"""
    return f"<sup>{s}</sup>"


I0 = "∫<sub>0</sub><sup>∞</sup>"
I0t = "∫<sub>0</sub><sup>t</sup>"

FATA = [
    # 1. relatii intre indicatori
    f"""F(t) = 1 − R(t) = {I0t}f(u)du &nbsp;&nbsp; f = {fr('dF', 'dt')} = −{fr('dR', 'dt')} &nbsp;&nbsp; z(t) = {fr('f(t)', 'R(t)')} = −{fr("R'(t)", 'R(t)')}<br>
R(t) = exp[−{I0t}z(u)du] &nbsp;&nbsp; R(t, t+x) = {fr('R(t+x)', 'R(t)')} = exp[−∫<sub>t</sub><sup>t+x</sup>z(u)du]<br>
m = {I0}t·f(t)dt = {I0}R(t)dt &nbsp;&nbsp; D = {I0}(t−m)²f(t)dt = {I0}t²f(t)dt − m² = 2{I0}t·R(t)dt − m² &nbsp;&nbsp; σ = √D<br>
F(t<sub>α</sub>) = α &nbsp;&nbsp; [F] = [R] = 1 &nbsp; [f] = [z] = h⁻¹ &nbsp; [m] = [σ] = [t<sub>α</sub>] = h &nbsp; [D] = h²""",
    # 2. integrale si constante
    f"""{I0}e{ex('−at')}dt = {fr('1', 'a')} &nbsp; {I0}t·e{ex('−at')}dt = {fr('1', 'a²')} &nbsp; {I0}t²e{ex('−at')}dt = {fr('2', 'a³')} &nbsp; {I0}tⁿe{ex('−at')}dt = {fr('n!', 'a<sup>n+1</sup>')}<br>
Γ(x+1) = x·Γ(x) &nbsp; Γ(n+1) = n! &nbsp; Γ(1) = 1 &nbsp; Γ(½) = √π &nbsp; Γ(1,5) = 0,886 &nbsp; Γ(2) = 1 &nbsp; Γ(z) = {I0}t{ex('z−1')}e{ex('−t')}dt<br>
e⁻¹ = 0,368 &nbsp; 1 − e⁻¹ = 0,632 &nbsp; ln{fr('1', '0,9')} = 0,105 &nbsp; ln{fr('1', '0,8')} = 0,223 &nbsp; ln 2 = 0,693 &nbsp; ln 10 = 2,303""",
    # 3. exponentiala
    f"""f = λe{ex('−λt')} &nbsp; F = 1 − e{ex('−λt')} &nbsp; R = e{ex('−λt')} &nbsp; z = λ = ct. &nbsp; m = {fr('1', 'λ')} &nbsp; D = {fr('1', 'λ²')} &nbsp; σ = {fr('1', 'λ')} = m<br>
t<sub>α</sub> = {fr('1', 'λ')}·ln{fr('1', '1 − α')} &nbsp;&nbsp; R(m) = e⁻¹ = 0,368 &nbsp;&nbsp; λ<sub>GP</sub> &gt; 10⁻⁶ &nbsp; 10⁻⁹ ≤ λ<sub>I</sub> &lt; 10⁻⁶ &nbsp; 10⁻¹² ≤ λ<sub>P</sub> &lt; 10⁻⁹ &nbsp; λ<sub>S</sub> &lt; 10⁻¹² [h⁻¹]<br>
0 → T₁: z ↘ &nbsp;&nbsp; T₁ → T₂: z = λ &nbsp;&nbsp; t &gt; T₂: z ↗""",
    # 4. Weibull
    f"""F = 1 − exp[−({fr('t − γ', 'η')}){ex('β')}] &nbsp; R = exp[−({fr('t − γ', 'η')}){ex('β')}] = exp(−{fr('t<sup>β</sup>', 'α')}) &nbsp; α = η<sup>β</sup> &nbsp; η = α<sup>1/β</sup><br>
f = {fr('β(t − γ)<sup>β−1</sup>', 'η<sup>β</sup>')}·exp[−({fr('t − γ', 'η')}){ex('β')}] &nbsp; z = {fr('β(t − γ)<sup>β−1</sup>', 'η<sup>β</sup>')} = {fr('β', 'α')}t<sup>β−1</sup><br>
m = γ + η·Γ(1 + {fr('1', 'β')}) = {fr('η', 'β')}Γ({fr('1', 'β')}) &nbsp; D = η²[Γ(1 + {fr('2', 'β')}) − Γ²(1 + {fr('1', 'β')})] &nbsp; t<sub>F</sub> = γ + η[ln{fr('1', '1 − F')}]<sup>1/β</sup><br>
F(η) = 0,632 &nbsp; β &lt; 1: z ↘ &nbsp; β = 1: z = ct. &nbsp; β &gt; 1: z ↗ &nbsp; β = 2: z ∝ t &nbsp; β ≈ 3,5 ≈ N<br>
−ln[ln{fr('1', '1 − F')}] = −β·ln t + ln α &nbsp;&nbsp; F̂(t<sub>i</sub>) = {fr('i', 'n + 1')}""",
    # 5. normala + lognormala
    f"""f = {fr('1', 'σ₀√(2π)')}exp[−½({fr('t − m₀', 'σ₀')})²] &nbsp; F = Φ({fr('t − m₀', 'σ₀')}) &nbsp; R = Φ({fr('m₀ − t', 'σ₀')}) &nbsp; z = {fr('f', 'R')} &nbsp; m = m₀ &nbsp; D = σ₀² &nbsp; t<sub>F</sub> = m₀ + σ₀Φ⁻¹(F)<br>
Φ(x) = ∫<sub>−∞</sub><sup>x</sup>{fr('1', '√(2π)')}e<sup>−u²/2</sup>du &nbsp; Φ(0) = 0,5 &nbsp; Φ(1) = 0,8413 &nbsp; Φ(2) = 0,9772 &nbsp; Φ(3) = 0,9987 &nbsp; Φ(−x) = 1 − Φ(x)<br>
μ ± σ: 68,27% &nbsp; μ ± 2σ: 95,45% &nbsp; μ ± 3σ: 99,73% &nbsp; Φ⁻¹(0,9) = 1,282 &nbsp; Φ⁻¹(0,95) = 1,645<br>
ln: f = {fr('1', 't·σ₀√(2π)')}exp[−½({fr('ln t − m₀', 'σ₀')})²] &nbsp; F = Φ({fr('ln t − m₀', 'σ₀')}) &nbsp; m = e<sup>m₀ + σ₀²/2</sup> &nbsp; D = e<sup>2m₀ + σ₀²</sup>(e<sup>σ₀²</sup> − 1) &nbsp; t<sub>F</sub> = e<sup>m₀ + σ₀Φ⁻¹(F)</sup>""",
    # 6. combinatii de exponentiale
    f"""f = a₁λ₁e{ex('−λ₁t')} + a₂λ₂e{ex('−λ₂t')}, a₁ + a₂ = 1 ⇒ R = a₁e{ex('−λ₁t')} + a₂e{ex('−λ₂t')} &nbsp; m = {fr('a₁', 'λ₁')} + {fr('a₂', 'λ₂')} &nbsp; z = {fr('a₁λ₁e<sup>−λ₁t</sup> + a₂λ₂e<sup>−λ₂t</sup>', 'a₁e<sup>−λ₁t</sup> + a₂e<sup>−λ₂t</sup>')}<br>
R = Σc<sub>i</sub>e{ex('−k<sub>i</sub>λt')} ⇒ m = Σ{fr('c<sub>i</sub>', 'k<sub>i</sub>λ')} &nbsp; {I0}t·R dt = Σ{fr('c<sub>i</sub>', '(k<sub>i</sub>λ)²')}<br>
3e{ex('−λt')} − 3e{ex('−2λt')} + e{ex('−3λt')} → {fr('11', '6λ')} &nbsp; 2e{ex('−λt')} − e{ex('−2λt')} → {fr('3', '2λ')} &nbsp; 3e{ex('−2λt')} − 2e{ex('−3λt')} → {fr('5', '6λ')}""",
    # 7. neparametric + parametric
    f"""n(t) = n − r &nbsp; F̂(t) = {fr('r', 'n')} &nbsp; R̂(t) = {fr('n − r', 'n')} &nbsp; R̂ = {fr('n − r + 1', 'n + 1')} &nbsp; f̂(t, t+Δt) = {fr('n(t) − n(t+Δt)', 'n·Δt')} = {fr('Δr', 'n·Δt')}<br>
ẑ(t, t+Δt) = {fr('n(t) − n(t+Δt)', 'n(t)·Δt')} = {fr('Δr', 'n(t)·Δt')} = {fr('f̂', 'R̂(t)')} &nbsp; r(t̂<sub>α</sub>) = n·α &nbsp; R̂(t₁, t₂) = {fr('R̂(t₂)', 'R̂(t₁)')}<br>
m̂ = {fr('Σt<sub>i</sub>', 'n')} &nbsp; D̂ = {fr('Σ(t<sub>i</sub> − m̂)²', 'n')} &nbsp; σ̂ = √D̂ &nbsp;&nbsp; r &lt; n ⇒ ∄ m̂, D̂, σ̂ &nbsp;&nbsp; t &gt; T ⇒ ∄ F̂(t), R̂(t)<br>
F̂(t<sub>i</sub>) = {fr('i', 'n + 1')} &nbsp; F̂(t<sub>j</sub>) = {fr('n − n(t<sub>j</sub>)', 'n')} &nbsp; e<sub>max</sub> = max|F̂(t<sub>i</sub>) − F(t<sub>i</sub>)| ≤ e₀(n, α) ⇒ H₀<br>
P(θ &lt; θ<sub>inf</sub>) = P(θ &gt; θ<sub>sup</sub>) = α/2 &nbsp;&nbsp; P(θ &gt; θ<sub>inf</sub>) = 1 − α &nbsp;&nbsp; P<sub>n</sub>(r) = C<sub>n</sub><sup>r</sup>F<sup>r</sup>(1 − F)<sup>n−r</sup>""",
]

SPATE = [
    # 8. serie / paralel
    f"""R<sub>S</sub> = ∏R<sub>i</sub> &nbsp; R<sub>S</sub> = e<sup>−Σλ<sub>i</sub>t</sup> &nbsp; λ<sub>S</sub> = Σλ<sub>i</sub> &nbsp; m<sub>S</sub> = {fr('1', 'Σλ<sub>i</sub>')} &nbsp;&nbsp; R<sub>A∩B</sub> = R<sub>A</sub>R<sub>B</sub> &nbsp;&nbsp; S = E₁ ∩ E₂ ∩ … ∩ E<sub>n</sub><br>
F<sub>P</sub> = ∏F<sub>i</sub> &nbsp; R<sub>P</sub> = 1 − ∏(1 − R<sub>i</sub>) &nbsp; R<sub>C∪D</sub> = R<sub>C</sub> + R<sub>D</sub> − R<sub>C</sub>R<sub>D</sub> &nbsp; S̄ = Ē₁ ∩ Ē₂ ∩ … ∩ Ē<sub>n</sub><br>
2 ∥ (λ): R = 2e{ex('−λt')} − e{ex('−2λt')}, m = {fr('3', '2λ')} &nbsp; n ∥ (λ): m = {fr('1', 'λ')}Σ<sub>k=1</sub><sup>n</sup>{fr('1', 'k')} &nbsp; λ₁ ∥ λ₂: m = {fr('1', 'λ₁')} + {fr('1', 'λ₂')} − {fr('1', 'λ₁ + λ₂')}<br>
k/n: R = Σ<sub>j=k</sub><sup>n</sup>C<sub>n</sub><sup>j</sup>R<sup>j</sup>(1 − R)<sup>n−j</sup> &nbsp; 2/3: R = 3R² − 2R³, m = {fr('5', '6λ')} &nbsp; P<sub>S</sub> = ∏<sub>i</sub>(1 − ∏<sub>j</sub>q<sub>ij</sub>) &nbsp; P<sub>S</sub> = 1 − ∏<sub>i</sub>(1 − ∏<sub>j</sub>p<sub>ij</sub>) &nbsp; R* = 1 − (1 − ∏R<sub>i</sub>)<sup>k+1</sup>""",
    # 9. Bayes, punte, triunghi-stea
    f"""R<sub>S</sub> = R<sub>X</sub>·P(S/X) + (1 − R<sub>X</sub>)·P(S/X̄)<br>
R<sub>S</sub>(E) = R<sub>E</sub>(R<sub>A</sub> + R<sub>C</sub> − R<sub>A</sub>R<sub>C</sub>)(R<sub>B</sub> + R<sub>D</sub> − R<sub>B</sub>R<sub>D</sub>) + (1 − R<sub>E</sub>)(R<sub>A</sub>R<sub>B</sub> + R<sub>C</sub>R<sub>D</sub> − R<sub>A</sub>R<sub>B</sub>R<sub>C</sub>R<sub>D</sub>)<br>
R = 0,9: 0,9² = 0,81 &nbsp; 0,9³ = 0,729 &nbsp; 1 − 0,1² = 0,99 &nbsp;&nbsp; R = 0,8: 0,64 &nbsp; 0,512 &nbsp; 0,96 &nbsp; 1 − 0,2·0,36 = 0,928 &nbsp; 0,64·0,928 = 0,594<br>
S = L₁ ∪ L₂ ∪ … ∪ L<sub>m</sub> &nbsp;&nbsp; S̄ = T̄₁ ∪ T̄₂ ∪ … &nbsp;&nbsp; F₁ ≅ F₁₂F₃₁ &nbsp; F₂ ≅ F₂₃F₁₂ &nbsp; F₃ ≅ F₃₁F₂₃ &nbsp;&nbsp; F₁₂ ≅ √({fr('F₁F₂', 'F₃')}) &nbsp; F<sub>i</sub> &lt; 10⁻²""",
    # 10. MTBF, disponibilitate
    f"""MTBF = MTTD + MTTR + MTTF &nbsp;&nbsp; A = {fr('MTTF', 'MTTF + MTTR')} &nbsp;&nbsp; SAIDI = {fr('ΣU<sub>i</sub>N<sub>i</sub>', 'N<sub>T</sub>')} &nbsp;&nbsp; R(1000) = 0,99 ↔ [0, 1000] &nbsp; A(1000) = 0,99 ↔ t = 1000""",
    # 11. control de receptie
    f"""d ≤ A ⇒ ✓ &nbsp; d ≥ R ⇒ ✗ &nbsp; R = A + 1 &nbsp;&nbsp; d₁ ≤ A₁ ✓, d₁ ≥ R₁ ✗, A₁ &lt; d₁ &lt; R₁ → d₁ + d₂ ≤ A₂ ✓ / ≥ R₂ ✗ &nbsp;&nbsp; k ≤ 7<br>
P<sub>a</sub>(AQL) = 1 − α &nbsp; P<sub>a</sub>(LQ) = β &nbsp; P<sub>a</sub>(p₀) = 0,5 &nbsp; α = P(d ≥ R | p₁) = 5% &nbsp; β = P(d ≤ A | p₂) = 10%<br>
P<sub>a</sub>(p) = Σ<sub>d=0</sub><sup>A</sup>C<sub>n</sub><sup>d</sup>p<sup>d</sup>(1 − p)<sup>n−d</sup> ≈ Σ<sub>d=0</sub><sup>A</sup>e<sup>−np</sup>{fr('(np)<sup>d</sup>', 'd!')} &nbsp; P(d) = {fr('C<sub>D</sub><sup>d</sup>·C<sub>N−D</sub><sup>n−d</sup>', 'C<sub>N</sub><sup>n</sup>')} &nbsp; AOQ = p·P<sub>a</sub>(p)<br>
d ≤ −h₁ + s·n ✓ &nbsp; d ≥ h₂ + s·n ✗ &nbsp; K = lg{fr('p₂', 'p₁')} + lg{fr('1 − p₁', '1 − p₂')} &nbsp; h₁ = {fr('lg[(1 − α)/β]', 'K')} &nbsp; h₂ = {fr('lg[(1 − β)/α]', 'K')} &nbsp; s = {fr('lg[(1 − p₁)/(1 − p₂)]', 'K')}<br>
AQL [%]: 0,1…0,4 &nbsp;|&nbsp; 0,4…1 &nbsp;|&nbsp; 1,5…4 &nbsp;|&nbsp; 4…10 &nbsp;&nbsp;&nbsp; N<sub>c</sub>: I, II, III + S1…S4 = 7 &nbsp;&nbsp; N → S: 2/5 ✗ &nbsp; S → N: 5 ✓ &nbsp; N → R: 10 ✓""",
    # 12. litere de cod (nivel II)
    f"""<table class="t"><tr><td>N</td><td>2–8</td><td>9–15</td><td>16–25</td><td>26–50</td><td>51–90</td><td>91–150</td><td>151–280</td><td>281–500</td><td>501–1200</td><td>1201–3200</td><td>3201–10⁴</td><td>10⁴–35000</td><td>35001–150000</td><td>–5·10⁵</td><td>&gt;5·10⁵</td></tr>
<tr><td>II</td><td>A</td><td>B</td><td>C</td><td>D</td><td>E</td><td>F</td><td>G</td><td>H</td><td>J</td><td>K</td><td>L</td><td>M</td><td>N</td><td>P</td><td>Q</td></tr>
<tr><td>n</td><td>2</td><td>3</td><td>5</td><td>8</td><td>13</td><td>20</td><td>32</td><td>50</td><td>80</td><td>125</td><td>200</td><td>315</td><td>500</td><td>800</td><td>1250</td></tr></table>""",
    # 13. previzionala
    f"""λ = λ<sub>r</sub> + (λ₀ + λ₁K + λ₂K<sup>n</sup>)·e<sup>−B/T</sup> &nbsp; B = {fr('Q<sub>a</sub>', 'k')} &nbsp; k = 1,38·10⁻²³ J/K = 8,617·10⁻⁵ eV/K &nbsp; K = {fr('P<sub>d</sub>', 'P<sub>max</sub>')}<br>
λ<sub>R</sub> = (0,2 + 4,8K²·2<sup>(θ − 30)/27,5</sup>)·10⁻⁹ h⁻¹ &nbsp;&nbsp; π<sub>T</sub> = exp[−{fr('E<sub>a</sub>', '8,617·10⁻⁵')}({fr('1', 'T + 273')} − {fr('1', '298')})]<br>
λ<sub>p</sub> = λ<sub>b</sub>π<sub>T</sub>π<sub>P</sub>π<sub>S</sub>π<sub>Q</sub>π<sub>E</sub> &nbsp; λ<sub>p</sub> = λ<sub>b</sub>π<sub>T</sub>π<sub>C</sub>π<sub>V</sub>π<sub>SR</sub>π<sub>Q</sub>π<sub>E</sub> &nbsp; λ<sub>p</sub> = λ<sub>b</sub>π<sub>T</sub>π<sub>A</sub>π<sub>R</sub>π<sub>S</sub>π<sub>Q</sub>π<sub>E</sub> &nbsp; [10⁻⁶ h⁻¹]<br>
R(t) = e<sup>−λ<sub>p</sub>t</sup> &nbsp; MTBF = {fr('1', 'λ<sub>p</sub>')} &nbsp; 1 FIT = 10⁻⁹ h⁻¹ &nbsp; λ = λ<sub>die</sub> + λ<sub>package</sub> + λ<sub>overstress</sub> &nbsp; K<sub>m</sub>: 1, 16, 28, 50, 90, 120, 500""",
    # 14. arbori, FMEA, cauza-efect, risc
    f"""P(1 ∩ 2) = P₁P₂ &nbsp; P(1 ∪ 2) = P₁ + P₂ − P₁P₂ ≅ P₁ + P₂ &nbsp; P(∩) = ∏P<sub>i</sub> &nbsp; P(∪) = 1 − ∏(1 − P<sub>i</sub>) ≅ ΣP<sub>i</sub><br>
10⁻⁷ | 10⁻⁶ | 10⁻⁵ | 10⁻⁴ | 10⁻³ | 10⁻² &nbsp;&nbsp; ○ ◇ ▭ ⌂ ⬭ △ &nbsp;&nbsp; RPN = S·O·D ∈ [1, 1000] &nbsp;&nbsp; Risc = L·C ∈ [1, 25]<br>
P(T) = P<sub>ō</sub>F<sub>A</sub>(T) + (1 − P<sub>ō</sub>)∫<sub>0</sub><sup>T</sup>f<sub>A</sub>(t₁)Q<sub>B</sub>(t₁)dt₁ + (1 − P<sub>ō</sub>)∫<sub>0</sub><sup>T</sup>f<sub>A</sub>(t₁)[1 − Q<sub>B</sub>(t₁)]F<sub>B</sub>(T − t₁)dt₁""",
]

CSS = """
@page { size: A4; margin: 6mm 6mm; }
body { font-family: "Liberation Serif", "Times New Roman", serif; font-size: 10.3pt; line-height: 1.5; color: #000; margin: 0; }
.b { border-bottom: 0.6px solid #aaa; padding: 3px 2px 4px; break-inside: avoid; }
.pb { page-break-before: always; }
sub, sup { font-size: 72%; }
.fr { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; margin: 0 1px; line-height: 1.05; }
.fr > span:first-child { border-bottom: 0.7px solid #000; padding: 0 2px; }
.fr > span { font-size: 92%; }
table.t { border-collapse: collapse; font-size: 8.6pt; }
table.t td { border: 0.5px solid #888; padding: 0 3px; text-align: center; }
"""


def html():
    fata = "".join(f'<div class="b">{b}</div>' for b in FATA)
    spate = "".join(f'<div class="b">{b}</div>' for b in SPATE)
    return f"""<!doctype html><html lang="ro"><head><meta charset="utf-8"><title>CAF formule</title><style>{CSS}</style></head>
<body>{fata}<div class="pb"></div>{spate}</body></html>"""


if __name__ == "__main__":
    out_dir = os.path.join(REPO, "caf", "examen")
    os.makedirs(out_dir, exist_ok=True)
    h = os.path.join(AICI, "foaie_formule.html")
    with open(h, "w", encoding="utf-8") as f:
        f.write(html())
    pdf = os.path.join(out_dir, "CAF foaie de formule (model de copiat).pdf")
    subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf}", "file://" + h], check=True, capture_output=True)
    print("scris", pdf)
