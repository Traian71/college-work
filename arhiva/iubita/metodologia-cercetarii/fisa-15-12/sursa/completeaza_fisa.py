# Completează fișa din 15.12 (docx-ul profesorului din materiale/) și scrie sursa/fisa_completata.docx.
# PDF-ul se face apoi din Word: sursa/docx_in_pdf.ps1.
# Rulare: uv run --no-project --with python-docx python -I completeaza_fisa.py
import sys
from pathlib import Path

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt

AICI = Path(__file__).resolve().parent
ORIGINAL = next((AICI.parent / "materiale").glob("fisa aaa1 15.12*.docx"))
IESIRE = AICI / "fisa_completata.docx"

TABEL = [
    ("Calitativ", "Analiza de conținut a discursului"),
    ("Calitativ", "Interviu"),
    ("Calitativ", "Analiza de conținut a declarațiilor"),
    ("Calitativ", "Analiza documentelor (presa vremii, arhive)"),
    ("Cantitativ", "Chestionar"),
    ("Cantitativ", "Chestionar"),
    ("Cantitativ", "Chestionar"),
    ("Cantitativ", "Analiza statistică"),
    ("Cantitativ", "Chestionar"),
    ("Calitativ", "Interviu"),
    ("Calitativ", "Observație (cu grilă de observație)"),
    ("Calitativ", "Analiza de conținut a discursului"),
    ("Cantitativ", "Analiza statistică"),
    ("Cantitativ", "Analiza statistică"),
    ("Cantitativ", "Analiza statistică"),
    ("Cantitativ", "Chestionar (anonim)"),
    ("Cantitativ", "Chestionar"),
    ("Calitativ", "Observație participativă"),
    ("Cantitativ", "Analiza statistică"),
    ("Cantitativ", "Analiza statistică"),
    ("Calitativ", "Analiza de conținut (emisiuni, spoturi)"),
    ("Cantitativ", "Chestionar"),
]

# (temă, metodă, întrebare, ipoteză, eticheta celor 3 elemente, cele 3 elemente)
TEME = [
    ("Motivațiile funcționarilor publici în realizarea sarcinilor de serviciu", "calitativ, interviu",
     "Ce îi motivează pe funcționarii publici să își îndeplinească sarcinile de serviciu?",
     "Funcționarii publici sunt motivați mai mult de siguranța postului și de aprecierea șefilor decât de salariu.",
     "Întrebări de interviu",
     ["Ce vă motivează cel mai mult în munca de zi cu zi?",
      "Cum vă simțiți când munca dumneavoastră este apreciată sau, din contră, ignorată de șef?",
      "Ce v-ar face să lucrați cu mai mult interes?"]),
    ("Opiniile cetățenilor privind investițiile Primăriei Capitalei", "cantitativ, chestionar",
     "Cum apreciază bucureștenii investițiile făcute de Primăria Capitalei în ultimii ani?",
     "Locuitorii din cartierele de la marginea orașului sunt mai nemulțumiți de investițiile Primăriei decât cei din zona centrală.",
     "Întrebări de chestionar",
     ["Cât de mulțumit sunteți de investițiile Primăriei Capitalei din ultimii 2 ani? (foarte mulțumit / mulțumit / nemulțumit / foarte nemulțumit)",
      "În ce domeniu ar trebui să investească Primăria mai mult? (transport / străzi / spitale / parcuri / altul)",
      "În ce sector locuiți? (1–6)"]),
    ("Efectul stresului asupra procesului de învățare", "cantitativ, chestionar",
     "Influențează nivelul de stres rezultatele la învățătură ale studenților?",
     "Studenții care se simt foarte stresați în sesiune obțin note mai mici decât cei puțin stresați.",
     "Întrebări de chestionar",
     ["Cât de stresat v-ați simțit în ultima sesiune? (de la 1 = deloc la 5 = foarte mult)",
      "Câte ore ați dormit, în medie, pe noapte în timpul sesiunii?",
      "Ce medie ați obținut în ultima sesiune?"]),
    ("Evoluția inflației în ultimii 10 ani", "cantitativ, analiza statistică",
     "Cum a evoluat inflația în România în ultimii 10 ani și ce a influențat-o?",
     "Inflația a crescut cel mai mult în anii în care s-au scumpit energia și carburanții (2022–2023).",
     "Indicatori",
     ["rata anuală a inflației (indicele prețurilor de consum, INS)",
      "evoluția prețurilor la energie electrică, gaze și carburanți",
      "rata dobânzii de politică monetară stabilită de BNR"]),
    ("Opiniile cetățenilor privind transportul în comun în București", "cantitativ, chestionar",
     "Cât de mulțumiți sunt bucureștenii de transportul în comun?",
     "Cei care folosesc mai ales metroul sunt mai mulțumiți de transportul în comun decât cei care folosesc autobuzul sau tramvaiul.",
     "Întrebări de chestionar",
     ["Cât de des folosiți transportul în comun? (zilnic / de câteva ori pe săptămână / rar / deloc)",
      "Ce mijloc de transport folosiți cel mai des? (metrou / autobuz / tramvai / troleibuz)",
      "Cât de mulțumit sunteți de punctualitatea mijloacelor de transport? (de la 1 la 5)"]),
    ("Comportamentul funcționarilor publici la ghișeul de plată a taxelor auto", "calitativ, observație",
     "Cum se comportă funcționarii de la ghișeu cu cetățenii care vin să plătească taxele auto?",
     "Când coada este mare, funcționarii sunt mai puțin politicoși și dau mai puține explicații cetățenilor.",
     "Elemente din grila de observație",
     ["salutul și tonul funcționarului (politicos / neutru / nepoliticos)",
      "cât durează servirea unui cetățean și câte persoane sunt la coadă",
      "dacă funcționarul explică ce acte lipsesc sau unde trebuie mers mai departe (da / nu)"]),
    ("Discursul Președintelui cu ocazia Zilei Naționale", "calitativ, analiza de conținut",
     "Ce teme și valori pune în prim-plan Președintele în discursurile de 1 Decembrie?",
     "Discursurile de Ziua Națională vorbesc mai mult despre trecut (Marea Unire, istorie) decât despre problemele actuale ale țării.",
     "Categorii de analiză",
     ["referiri la istorie (Marea Unire, înaintași, sacrificiu)",
      "referiri la problemele de azi (economie, corupție, diaspora, educație)",
      "referiri la Uniunea Europeană, NATO și valorile europene"]),
    ("Integrarea persoanelor cu dizabilități pe piața muncii", "cantitativ, analiza statistică",
     "În ce măsură sunt integrate persoanele cu dizabilități pe piața muncii din România?",
     "Rata de ocupare a persoanelor cu dizabilități este mult mai mică decât cea a restului populației de vârstă activă.",
     "Indicatori",
     ["rata de ocupare a persoanelor cu dizabilități de 18–64 de ani, comparată cu a populației totale",
      "numărul persoanelor cu dizabilități angajate, pe ani",
      "ponderea angajatorilor care respectă obligația de 4% din Legea 448/2006 în loc să plătească statului"]),
    ("Evoluția abandonului școlar", "cantitativ, analiza statistică",
     "Cum a evoluat abandonul școlar în România în ultimii 10 ani?",
     "Abandonul școlar este mai mare la sat decât la oraș, iar diferența nu s-a micșorat în ultimii 10 ani.",
     "Indicatori",
     ["rata părăsirii timpurii a școlii la tinerii de 18–24 de ani (Eurostat)",
      "rata abandonului școlar pe medii, urban și rural (INS)",
      "rata abandonului pe niveluri: primar, gimnazial, liceal"]),
    ("Percepția corupției politice din România în rândul tinerilor", "cantitativ, chestionar",
     "Cum percep tinerii din România corupția din politică?",
     "Tinerii care se informează mai ales de pe rețelele sociale cred că există mai multă corupție politică decât cei care se informează de la televizor.",
     "Întrebări de chestionar",
     ["Cât de răspândită credeți că este corupția printre politicienii din România? (de la 1 la 5)",
      "De unde vă informați cel mai des despre politică? (televizor / rețele sociale / site-uri de știri / familie și prieteni)",
      "Ați votat la ultimele alegeri? (da / nu)"]),
]


def rand(p, text, bold=False, size=11):
    r = p.add_run(text)
    r.bold = bold
    r.font.size = Pt(size)
    return r


def main():
    d = docx.Document(str(ORIGINAL))

    nume = d.paragraphs[0].insert_paragraph_before()
    nume.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    rand(nume, "Maria Anastasia Tablică", size=12)

    tabel = d.tables[0]
    assert len(tabel.rows) == len(TABEL) + 1
    for rand_tabel, (metoda, tehnica) in zip(tabel.rows[1:], TABEL):
        for celula, text in zip(rand_tabel.cells[1:], (metoda, tehnica)):
            rand(celula.paragraphs[0], text, size=12)

    d.add_paragraph()
    for i, (tema, metoda, intrebare, ipoteza, eticheta, elemente) in enumerate(TEME, 1):
        p = d.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.keep_with_next = True
        rand(p, f"{i}. {tema}", bold=True)
        rand(p, f" ({metoda})")
        for nume_camp, valoare in (("Întrebare de cercetare: ", intrebare), ("Ipoteză: ", ipoteza)):
            p = d.add_paragraph()
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.keep_with_next = True
            rand(p, nume_camp, bold=True)
            rand(p, valoare)
        p = d.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.keep_with_next = True
        rand(p, eticheta + ":", bold=True)
        for j, element in enumerate(elemente, 1):
            p = d.add_paragraph()
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.left_indent = Pt(18)
            if j < 3:
                p.paragraph_format.keep_with_next = True
            rand(p, f"{j}) {element}")

    d.save(str(IESIRE))
    print("scris", IESIRE)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
