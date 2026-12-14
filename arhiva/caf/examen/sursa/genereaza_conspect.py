"""Conspectul pentru lucrarea finala CAF: info examen + teorie + grile din anii trecuti rezolvate + grile noi probabile.

Intrari (markdown, in sursa/): teorie.md, banca_grile.md, grile_noi.md. Iesire: caf/examen/CAF conspect lucrare finala.pdf
"""
import html as H
import os
import re
import subprocess

import markdown

AICI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AICI, "..", "..", "..", ".."))
CHROME = os.environ.get("CHROME", "google-chrome")

CSS = """
@page { size: A4; margin: 13mm 13mm 14mm; }
body { font-family: "Liberation Serif", "Times New Roman", serif; font-size: 11pt; line-height: 1.38; color: #1a1a1a; }
h1 { font-size: 20pt; color: #8a3b12; margin: 0 0 4px; }
h1.parte { page-break-before: always; border-bottom: 2px solid #c8742c; padding-bottom: 3px; }
h2 { font-size: 14pt; color: #8a3b12; margin: 14px 0 5px; border-bottom: 1px solid #e3b98f; padding-bottom: 2px; break-after: avoid; }
h3 { font-size: 12pt; color: #5c2a0c; margin: 9px 0 3px; break-after: avoid; }
p { margin: 3px 0; }
ul, ol { margin: 2px 0 4px; padding-left: 22px; }
li { margin: 1px 0; }
table { border-collapse: collapse; margin: 5px 0; font-size: 10pt; break-inside: avoid; }
td, th { border: 1px solid #b9a089; padding: 2px 6px; vertical-align: top; }
th { background: #f6e6d4; }
blockquote { margin: 5px 0; padding: 4px 9px; background: #fff3e0; border-left: 4px solid #e08a2c; break-inside: avoid; }
blockquote p { margin: 1px 0; }
.sub { color: #555; margin-bottom: 10px; }
.info { background: #fbf4ea; border: 1px solid #e3c9a8; padding: 8px 12px; margin: 8px 0; }
.q { border: 1px solid #e0cbb3; border-radius: 4px; padding: 5px 9px 6px; margin: 7px 0; break-inside: avoid; background: #fffdfa; }
.q .t { font-weight: bold; margin-bottom: 3px; }
.q ul.o { list-style: none; padding-left: 4px; margin: 2px 0 3px; }
.q ul.o li { margin: 1px 0; padding-left: 20px; text-indent: -20px; }
.q li.ok { color: #1f6b2a; font-weight: bold; }
.q li.ok::before { content: "☑ "; }
.q li.no { color: #555; }
.q li.no::before { content: "☐ "; }
.q li.nu { color: #7a4b00; font-style: italic; }
.q .x { font-size: 9.8pt; color: #333; margin: 1px 0 0; }
.q .x b { color: #8a3b12; }
.q .x.src { color: #777; font-size: 9pt; }
.cap { break-before: page; }
.toc li { margin: 2px 0; }
"""


def inline(s):
    """**bold** si escapare HTML pentru o linie de text."""
    s = H.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<i>\1</i>", s)
    return s


def banca_html(text, renumeroteaza=False):
    """Converteste formatul ### n. intrebare / - [x] / - [ ] / > **...:** in blocuri HTML."""
    out = []
    q = None
    cap_nr = 0
    nr = 0

    def inchide():
        nonlocal q
        if q is not None:
            opts = "".join(q["opts"])
            xs = "".join(q["xs"])
            out.append(f'<div class="q"><div class="t">{q["t"]}</div><ul class="o">{opts}</ul>{xs}</div>')
            q = None

    for raw in text.splitlines():
        line = raw.rstrip()
        if not line.strip():
            continue
        if line.startswith("# "):
            continue  # titlul fisierului il pune generatorul
        if line.startswith("## "):
            inchide()
            cap_nr += 1
            out.append(f"<h2>{inline(line[3:])}</h2>")
            continue
        if line.startswith("### "):
            inchide()
            t = line[4:]
            if renumeroteaza:
                nr += 1
                t = re.sub(r"^\d+[a-z]?\.\s*", f"{nr}. ", t)
            q = {"t": inline(t), "opts": [], "xs": []}
            continue
        m = re.match(r"^\s*-\s*\[(x|X| )\]\s*(.*)$", line)
        if m and q is not None:
            cls = "ok" if m.group(1).lower() == "x" else "no"
            q["opts"].append(f'<li class="{cls}">{inline(m.group(2))}</li>')
            continue
        if q is not None and re.match(r"^\s*-\s+variantele", line):
            q["opts"].append(f'<li class="nu">{inline(line.strip()[2:])}</li>')
            continue
        if line.startswith(">"):
            body = line.lstrip("> ").strip()
            if q is not None:
                cls = "x src" if body.startswith("**Sursă") else "x"
                q["xs"].append(f'<p class="{cls}">{inline(body)}</p>')
            else:
                out.append(f"<blockquote><p>{inline(body)}</p></blockquote>")
            continue
        # text liber (paragrafe, liste din sectiunile de la final)
        inchide()
        if line.lstrip().startswith("- "):
            out.append(f'<ul><li>{inline(line.lstrip()[2:])}</li></ul>')
        else:
            out.append(f"<p>{inline(line)}</p>")
    inchide()
    return "\n".join(out).replace("</ul>\n<ul>", "\n")


def teorie_html(text):
    text = "\n".join(l for l in text.splitlines() if not l.startswith("# "))
    return markdown.markdown(text, extensions=["tables", "sane_lists"])


INFO = """
<div class="info">
<p><b>Lucrarea finală de verificare:</b> marți <b>15 decembrie 2026, ora 13:00</b>, sala <b>A01</b> (LEU, corp A, parter), prezență fizică obligatorie,
cu <b>act de identitate</b>. Quiz pe Moodle, de pe <b>laptopul / telefonul tău</b>: internet, baterie încărcată (nu sunt prize), user, parolă,
aplicația pentru codul OTP.</p>
<p><b>Ai voie cu:</b> o foaie de formule <b>scrisă de mână, față-verso, doar formule</b> (fără text sau scheme), foi de ciornă și un calculator științific
(sau calculatorul din telefon). Orice altă pagină web sau aplicație deschisă în timpul testului = tentativă de fraudă.</p>
<p><b>Cum se notează:</b> întrebările au <b>1 sau mai multe</b> răspunsuri corecte și valorează 1–3 puncte. Se notează <b>totul sau nimic</b>: dacă bifezi doar o parte
din variantele corecte sau bifezi și una greșită, iei <b>0</b> (în toate cele ~200 de încercări din 2021 nu apare niciun „Partially correct”).
Te poți întoarce la orice întrebare. Testul se închide automat la expirarea timpului sau cel târziu la <b>13:46</b> (ceasul serverului).
La final: <b>Finish attempt</b> → verifici → <b>Submit all and finish</b>.</p>
</div>
<h3>Strategie</h3>
<ul>
<li>Fă întâi întrebările de teorie pe care le știi (1 punct, 20–30 s fiecare), apoi calculele (3 puncte). Nu rămâne blocat: marchează cu <i>Flag</i> și revino.</li>
<li>La fiecare variantă întreabă-te separat „e adevărată?”. Multe întrebări au <b>2 variante corecte</b>. „niciunul dintre celelalte răspunsuri” e corect doar dacă toate celelalte sunt false.</li>
<li>Verifică <b>unitățile</b>: f și z sunt în <b>h⁻¹</b>, m, σ și t<sub>α</sub> în <b>h</b>, F și R fără unitate. Profesorul pune variante cu unitatea greșită.</li>
<li>La tabele cu r<sub>cum</sub>: nu se extrapolează după durata încercării; la încercare trunchiată <b>m și D nu se pot estima</b> neparametric.</li>
<li>La diagrame: legătura minimală = drum IN→OUT fără element în plus; tăietura minimală = elemente care, defecte, taie toate drumurile, fără element în plus.
Un element în serie (ex. A la intrare) e singur tăietură minimală și apare în toate legăturile.</li>
<li>Bifează conform <b>cheii Moodle</b> din grilele de mai jos chiar dacă pare ciudat (ex. „lipsa imaginii” = defect critic; f̂(200,400) din tabelul cu n = 100): așa a fost corectat.</li>
</ul>
"""


def main():
    teorie = open(os.path.join(AICI, "teorie.md"), encoding="utf-8").read()
    banca = open(os.path.join(AICI, "banca_grile.md"), encoding="utf-8").read()
    noi = open(os.path.join(AICI, "grile_noi.md"), encoding="utf-8").read()
    corp = f"""
<h1>CAF – pregătire pentru lucrarea finală (test grilă)</h1>
<div class="sub">Calitate și fiabilitate, prof. I. Bacivarov · cursurile 1–6, lucrările 1–5, toate grilele din Drive (2021 și aprilie 2026) · File-Mitița Traian, 441A</div>
{INFO}
<h3>Ce conține</h3>
<ol class="toc">
<li><b>Partea I – Teoria pe scurt</b>: ce poate pica, din cele 6 cursuri și din laboratoare. Casetele <b>★ A picat la grile</b> sunt obligatorii; tabelele „de recunoscut” sunt doar ca să elimini variante. Codurile cu ani, istoricul și detaliile care n-au picat niciodată au fost scoase.</li>
<li><b>Partea II – Grilele din anii trecuți, rezolvate</b>: fiecare întrebare o singură dată, cu răspunsul corect bifat, explicația și sursa (cheia Moodle, punctajul).</li>
<li><b>Partea III – Grile noi probabile</b>: întrebări construite din cursuri, în stilul profesorului, cu răspuns și explicație; la final o anexă cu 10 grile pe detalii puțin probabile (coduri, ani), de sărit dacă n-ai timp.</li>
</ol>
<p>Ordinea recomandată: citește Partea I o dată, apoi treci de 2 ori prin Partea II (acolo e cea mai mare parte din punctaj), apoi Partea III.
Foaia de formule e într-un PDF separat.</p>
<h1 class="parte">Partea I – Teoria pe scurt</h1>
{teorie_html(teorie)}
<h1 class="parte">Partea II – Grilele din anii trecuți, rezolvate</h1>
<p class="sub">☑ verde = variantă corectă (de bifat) · ☐ gri = variantă greșită · „Sursă” = de unde știm răspunsul.</p>
{banca_html(banca)}
<h1 class="parte">Partea III – Grile noi probabile (din cursuri)</h1>
<p class="sub">Întrebări noi construite din slide-uri, în stilul profesorului. ☑ = corect.</p>
{banca_html(noi, renumeroteaza=True)}
"""
    doc = f"""<!doctype html><html lang="ro"><head><meta charset="utf-8"><title>CAF conspect lucrare finala</title>
<style>{CSS}</style></head><body>{corp}</body></html>"""
    h = os.path.join(AICI, "conspect.html")
    with open(h, "w", encoding="utf-8") as f:
        f.write(doc)
    out = os.path.join(REPO, "caf", "examen", "CAF conspect lucrare finala.pdf")
    subprocess.run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={out}", "file://" + h], check=True, capture_output=True)
    print("scris", out)


if __name__ == "__main__":
    main()
