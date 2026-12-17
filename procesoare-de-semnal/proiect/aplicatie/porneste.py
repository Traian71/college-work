"""Lansatorul Văzduh: pornește serverul, simulatorul de senzori și deschide aplicația în browser.

  python porneste.py                 # totul, cu datele din date/masuratori.csv (le face dacă lipsesc)
  python porneste.py --date-noi      # descarcă din nou datele reale (sau sintetice, fără internet)
  python porneste.py --sursa demo    # date sintetice, fără internet
  python porneste.py --verifica      # cu aplicația pornită: arată dacă datele de la senzori curg

Pe Mac se pornește cu ./porneste.sh sau make run (care pregătesc mai întâi Python-ul cu uv).
Ctrl+C oprește tot.
"""
import argparse
import json
import os
import secrets
import signal
import socket
import subprocess
import sys
import threading
import time
import urllib.request
import webbrowser
from datetime import datetime
from pathlib import Path

DIR = Path(__file__).resolve().parent
DATE = DIR / "date"
CULORI = {"server": "\033[36m", "senzori": "\033[35m", "date": "\033[33m", "văzduh": "\033[32m"}


def scrie(sursa, text):
    culoare = CULORI.get(sursa, "") if sys.stdout.isatty() else ""
    sfarsit = "\033[0m" if culoare else ""
    print(f"{culoare}[{sursa}]{sfarsit} {text}", flush=True)


def mediu(**extra):
    env = dict(os.environ, PYTHONUTF8="1", PYTHONUNBUFFERED="1")
    env.update({k: str(v) for k, v in extra.items()})
    return env


def get_json(url, timeout=5):
    with urllib.request.urlopen(url, timeout=timeout) as r:
        return json.loads(r.read())


def port_liber(host, port):
    with socket.socket() as s:
        s.settimeout(0.5)
        return s.connect_ex(("127.0.0.1" if host == "0.0.0.0" else host, port)) != 0


def ruleaza_cu_jurnal(nume, comanda, env, jurnal):
    """Pornește un proces și îi trimite ieșirea în terminal (cu prefix) și în date/jurnal/<nume>.log."""
    proces = subprocess.Popen(comanda, cwd=DIR, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                              text=True, encoding="utf-8", errors="replace", bufsize=1)

    def citeste():
        with open(jurnal, "a", encoding="utf-8") as f:
            for rand in proces.stdout:
                rand = rand.rstrip("\n")
                f.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} {rand}\n")
                f.flush()
                bucati = [b for b in rand.split("\r") if b.strip()]
                if bucati:  # o linie de progres rescrisă cu \r: arătăm doar starea finală
                    scrie(nume, bucati[-1])

    threading.Thread(target=citeste, daemon=True).start()
    return proces


def pregateste_date(sursa, zile, refa):
    fisier = DATE / "masuratori.csv"
    if fisier.exists() and not refa:
        scrie("date", f"folosesc setul existent {fisier.relative_to(DIR)} (--date-noi îl descarcă din nou)")
        return
    surse = ["reale", "demo"] if sursa == "auto" else [sursa]
    for s in surse:
        scrie("date", f"pregătesc setul de date ({s}, {zile} zile)...")
        r = subprocess.run([sys.executable, "pregatire_date.py", "--sursa", s, "--zile", str(zile)], cwd=DIR,
                           env=mediu(), text=True, encoding="utf-8", errors="replace", capture_output=True,
                           timeout=600)
        ultimul = (r.stdout.strip().splitlines() or [""])[-1]
        if r.returncode == 0:
            scrie("date", ultimul)
            return
        scrie("date", f"nu a mers ({(r.stderr.strip().splitlines() or ['eroare'])[-1]})")
    raise SystemExit("Nu am putut pregăti setul de date.")


def verifica(url):
    """Două citiri ale stării la 40 de secunde: dacă numărul de măsurători crește, datele curg."""
    try:
        a = get_json(f"{url}/api/sanatate")
    except OSError:
        raise SystemExit(f"Serverul {url} nu răspunde. Pornește aplicația cu ./porneste.sh")
    print(f"server: {url} · {a['masuratori']} măsurători în baza de date · texte AI: {a['ai']}")
    print("aștept 40 de secunde...")
    time.sleep(40)
    b = get_json(f"{url}/api/sanatate")
    noi = b["masuratori"] - a["masuratori"]
    proaspete = [s for s, n in b["noduri"].items() if b["server"] - n["ultima"] < 120]
    print(f"măsurători noi: {noi} · stații cu citiri în ultimele 2 minute: {len(proaspete)}/{b['statii']}")
    for s, n in sorted(b["noduri"].items()):
        print(f"  {s:12} ultima citire acum {b['server'] - n['ultima']:>4} s · {n['primite']} primite")
    if noi > 0 and proaspete:
        print("OK: datele simulate ajung live la server.")
    else:
        raise SystemExit("Datele NU curg: verifică terminalul în care rulează porneste.sh (rândurile [senzori]).")


def cheie_ingest():
    """Cheia pentru POST /api/ingest (antetul X-Cheie): din CHEIE_INGEST sau din date/cheie_ingest, creată o singură
    dată, ca să o poată folosi și alt simulator sau un nod ESP32 real."""
    if os.environ.get("CHEIE_INGEST"):
        return os.environ["CHEIE_INGEST"]
    fisier = DATE / "cheie_ingest"
    if fisier.exists() and fisier.read_text(encoding="utf-8").strip():
        return fisier.read_text(encoding="utf-8").strip()
    cheie = secrets.token_urlsafe(16)
    fisier.write_text(cheie + "\n", encoding="utf-8")
    try:
        fisier.chmod(0o600)
    except OSError:
        pass
    return cheie


def opreste(procese):
    for p in procese:
        if p.poll() is None:
            p.terminate()
    termen = time.time() + 8
    for p in procese:
        try:
            p.wait(timeout=max(0.1, termen - time.time()))
        except subprocess.TimeoutExpired:
            p.kill()


def main():
    ap = argparse.ArgumentParser(description="Pornește Văzduh: server + simulatoare de senzori + interfață")
    ap.add_argument("--port", type=int, default=int(os.environ.get("PORT", 8050)))
    ap.add_argument("--lan", action="store_true", help="accesibil și de pe telefon, din aceeași rețea Wi-Fi")
    ap.add_argument("--interval", type=float, default=30, help="secunde între două citiri ale unui nod")
    ap.add_argument("--sursa", choices=("auto", "reale", "demo"), default="auto",
                    help="setul de date: reale (internet), demo (sintetic) sau auto (reale, altfel demo)")
    ap.add_argument("--zile", type=int, default=8, help="câte zile are setul de date")
    ap.add_argument("--date-noi", action="store_true", help="refă setul de date chiar dacă există")
    ap.add_argument("--baza-noua", action="store_true", help="șterge baza de date (măsurătorile primite)")
    ap.add_argument("--fara-browser", action="store_true", help="nu deschide browserul")
    ap.add_argument("--verifica", action="store_true", help="doar verifică dacă datele curg spre un server pornit")
    a = ap.parse_args()

    host = "0.0.0.0" if a.lan else "127.0.0.1"
    url = f"http://localhost:{a.port}"
    if a.verifica:
        verifica(url)
        return
    if sys.version_info < (3, 11):
        raise SystemExit("Văzduh are nevoie de Python 3.11 sau mai nou (./porneste.sh îl instalează cu uv).")

    (DATE / "jurnal").mkdir(parents=True, exist_ok=True)
    if not port_liber(host, a.port):
        try:
            get_json(f"{url}/api/sanatate", timeout=2)
            raise SystemExit(f"Văzduh rulează deja pe {url}. Oprește-l (Ctrl+C în terminalul lui) sau folosește --port.")
        except OSError:
            raise SystemExit(f"Portul {a.port} e ocupat de alt program. Alege altul: ./porneste.sh --port 8060")
    pregateste_date(a.sursa, a.zile, a.date_noi)
    if a.baza_noua:
        for sufix in ("", "-wal", "-shm"):
            (DATE / f"vazduh.db{sufix}").unlink(missing_ok=True)
        scrie("văzduh", "baza de date ștearsă")

    cheie = cheie_ingest()
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))  # `kill` pe lansator oprește și serverul, și simulatorul
    procese = []
    try:
        server = ruleaza_cu_jurnal("server", [sys.executable, "server.py"],
                                   mediu(PORT=a.port, HOST=host, CHEIE_INGEST=cheie), DATE / "jurnal" / "server.log")
        procese.append(server)
        for _ in range(60):
            try:
                get_json(f"{url}/api/sanatate", timeout=2)
                break
            except OSError:
                if server.poll() is not None:
                    raise SystemExit("Serverul s-a oprit la pornire (vezi date/jurnal/server.log).")
                time.sleep(0.5)
        else:
            raise SystemExit("Serverul nu a pornit în 30 de secunde (vezi date/jurnal/server.log).")

        simulator = ruleaza_cu_jurnal("senzori", [sys.executable, "simulator.py", "--url", url,
                                                  "--interval", str(a.interval)],
                                      mediu(CHEIE_INGEST=cheie), DATE / "jurnal" / "senzori.log")
        procese.append(simulator)

        for _ in range(300):  # istoricul de 7 zile intră în câteva secunde; așteptăm primele citiri live
            if simulator.poll() is not None:
                raise SystemExit("Simulatorul s-a oprit (vezi date/jurnal/senzori.log).")
            stare = get_json(f"{url}/api/sanatate")
            if stare.get("acum") and stare["server"] - stare["acum"] < 120:
                break
            time.sleep(1)
        scrie("văzduh", f"aplicația e gata: {url}" + (" (și din rețea, pe IP-ul Mac-ului)" if a.lan else ""))
        scrie("văzduh", "cheia pentru /api/ingest (antetul X-Cheie) e în date/cheie_ingest · jurnalele în date/jurnal/")
        scrie("văzduh", "Ctrl+C oprește serverul și simulatorul")
        if not a.fara_browser:
            webbrowser.open(url)

        while True:
            for p, nume in ((server, "serverul"), (simulator, "simulatorul")):
                if p.poll() is not None:
                    raise SystemExit(f"{nume} s-a oprit (cod {p.returncode}); opresc tot. Jurnalele sunt în date/jurnal/.")
            time.sleep(1)
    except KeyboardInterrupt:
        scrie("văzduh", "opresc...")
    finally:
        opreste(procese)


if __name__ == "__main__":
    main()
