"""Simulatorul de senzori: fiecare stație din statii.json devine un nod virtual (ESP32 cu SDS011, BME280 și
senzori de NO₂/CO) care trimite continuu măsurători JSON către server, la fel ca nodurile reale.

Semnalul „adevărat” vine din setul de date pregătit de pregatire_date.py (date/masuratori.csv: date reale
Sensor.Community + Open-Meteo sau date sintetice). Setul e redat pe ora reală: o citire de la 14:05 azi ia
valoarea de la 14:05 dintr-o zi a setului (pe zile întregi, ca să se păstreze profilul zilnic), iar după ultima
zi o ia de la capăt. Peste semnal, fiecare senzor virtual pune ce face un senzor ieftin: zgomot, derivă lentă,
vârfuri izolate (praf, erori de citire) și citiri lipsă (−200, ca în setul UCI).

Trimiterea e cea optimizată din P3: loturi JSON (nu câte o măsurătoare pe cerere), comprimate gzip când sunt
mari, pe o conexiune HTTP păstrată deschisă; dacă serverul nu răspunde, nodul păstrează citirile și le trimite
când serverul revine (store-and-forward).

  python simulator.py                          # completează istoricul (7 zile), apoi trimite live, la 30 s
  python simulator.py --interval 10            # mai des
  python simulator.py --statii trafic,upb      # doar stațiile de trafic și Campus Politehnica
  python simulator.py --fara-istoric           # fără completarea istoricului
"""
import argparse
import bisect
import csv
import gzip
import http.client
import json
import math
import os
import random
import signal
import sys
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

DIR = Path(__file__).resolve().parent
PAS = 600                     # pasul istoricului și al setului de date: 10 minute
LIPSA = -200
PARAMETRI = ("pm25", "pm10", "no2", "co", "temp", "umid")
LOT = 2000                    # câte măsurători intră într-o cerere la completarea istoricului


# ---------------- semnalul: setul de date redat pe ora reală ----------------

class SetDate:
    def __init__(self, fisier):
        serii = {}
        with open(fisier, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                v = float(r["valoare"])
                if v == LIPSA or math.isnan(v):
                    continue
                t = int(datetime.fromisoformat(r["timp"]).timestamp())
                serii.setdefault((r["statie"], r["parametru"]), {})[t] = v
        self.timpi, self.valori, self.perioada = {}, {}, {}
        for cheie, s in serii.items():
            timpi = sorted(s)
            valori = [s[t] for t in timpi]
            # mediana pe 3 scoate vârfurile senzorilor din set; vârfurile le pune apoi senzorul virtual, controlat
            valori = [sorted(valori[max(0, i - 1): i + 2])[len(valori[max(0, i - 1): i + 2]) // 2]
                      for i in range(len(valori))]
            zile = max(1, (timpi[-1] - timpi[0]) // 86400)
            self.timpi[cheie], self.valori[cheie] = timpi, valori
            self.perioada[cheie] = (timpi[-1] - zile * 86400, zile * 86400)  # (început, lungime) pe zile întregi
        self.statii = sorted({s for s, _ in serii})

    def valoare(self, statie, parametru, t):
        """Valoarea semnalului la momentul t (interpolare liniară între eșantioanele de 10 minute)."""
        cheie = (statie, parametru)
        if cheie not in self.timpi:
            return None
        baza, lungime = self.perioada[cheie]
        t = baza + (t - baza) % lungime
        timpi, valori = self.timpi[cheie], self.valori[cheie]
        i = bisect.bisect_left(timpi, t)
        if i < len(timpi) and timpi[i] == t:
            return valori[i]
        if 0 < i < len(timpi) and timpi[i] - timpi[i - 1] <= 3 * PAS:
            f = (t - timpi[i - 1]) / (timpi[i] - timpi[i - 1])
            return valori[i - 1] + f * (valori[i] - valori[i - 1])
        for j in (i - 1, i):
            if 0 <= j < len(timpi) and abs(timpi[j] - t) <= 3 * PAS:
                return valori[j]
        return None  # gol în set: senzorul nu are ce raporta


# ---------------- senzorul virtual ----------------

class Senzor:
    """Erorile unui senzor ieftin: zgomot alb, derivă lentă (proces AR(1) cu τ = 20 min), vârfuri, lipsuri."""
    ZGOMOT = {"pm25": 0.04, "pm10": 0.04, "no2": 0.05, "co": 0.04}       # relativ
    ZGOMOT_ABS = {"temp": 0.15, "umid": 0.8}                              # °C, %
    P_VARF, P_LIPSA, TAU, DERIVA = 0.004, 0.003, 1200, 0.05

    def __init__(self, statie, set_date, seed):
        self.statie, self.set = statie, set_date
        self.rnd = random.Random(seed)
        self.deriva = {p: 0.0 for p in PARAMETRI}
        self.t_anterior = None

    def citeste(self, t):
        a = math.exp(-(t - self.t_anterior) / self.TAU) if self.t_anterior else 0.0
        self.t_anterior = t
        citiri = []
        for p in PARAMETRI:
            v = self.set.valoare(self.statie, p, t)
            if v is None:
                continue
            self.deriva[p] = a * self.deriva[p] + math.sqrt(1 - a * a) * self.rnd.gauss(0, self.DERIVA)
            if p in self.ZGOMOT_ABS:
                v += self.rnd.gauss(0, self.ZGOMOT_ABS[p])
                if p == "umid":
                    v = min(100.0, max(0.0, v))
            else:
                v *= (1 + self.deriva[p]) * (1 + self.rnd.gauss(0, self.ZGOMOT[p]))
                if self.rnd.random() < self.P_VARF:
                    v *= self.rnd.uniform(2.5, 4)  # vârf fals: praf ridicat, insectă în cameră, eroare de citire
                v = max(0.0, v)
            if self.rnd.random() < self.P_LIPSA:
                v = LIPSA  # citire ratată, marcată ca în setul UCI; serverul o respinge la validare
            citiri.append({"statie": self.statie, "timp": datetime.fromtimestamp(t, timezone.utc).isoformat(),
                           "parametru": p, "valoare": round(v, 3 if p == "co" else 1)})
        return citiri


# ---------------- trimiterea ----------------

class Legatura:
    """O conexiune HTTP păstrată deschisă (keep-alive) spre server; JSON comprimat gzip peste 2 KB."""

    def __init__(self, url, cheie):
        u = urlsplit(url)
        self.host, self.port = u.hostname, u.port or (443 if u.scheme == "https" else 80)
        self.https, self.cale = u.scheme == "https", (u.path.rstrip("/") + "/api/ingest")
        self.cheie, self.con = cheie, None

    def trimite(self, lot):
        corp = json.dumps(lot, separators=(",", ":")).encode()
        antete = {"Content-Type": "application/json", "X-Cheie": self.cheie, "Connection": "keep-alive"}
        if len(corp) > 2048:
            corp, antete["Content-Encoding"] = gzip.compress(corp, 5), "gzip"
        for incercare in range(2):  # a doua încercare pe o conexiune nouă, dacă serverul a închis-o pe cea veche
            try:
                if self.con is None:
                    clasa = http.client.HTTPSConnection if self.https else http.client.HTTPConnection
                    self.con = clasa(self.host, self.port, timeout=30)
                self.con.request("POST", self.cale, body=corp, headers=antete)
                r = self.con.getresponse()
                raspuns = r.read()
                if r.status == 401:
                    raise PermissionError("serverul cere altă cheie (CHEIE_INGEST / --cheie)")
                if r.status != 200:
                    raise ConnectionError(f"HTTP {r.status}")
                return json.loads(raspuns)
            except (OSError, http.client.HTTPException):
                if self.con is not None:
                    self.con.close()
                self.con = None
                if incercare == 1:
                    raise
        return None


class Statistici:
    def __init__(self):
        self.lacat = threading.Lock()
        self.trimise = self.acceptate = self.respinse = self.esecuri = 0
        self.recente = []

    def adauga(self, rezultat, n):
        with self.lacat:
            self.trimise += n
            self.acceptate += rezultat["acceptate"]
            self.respinse += rezultat["respinse"]
            self.recente.append((time.time(), n))


class Nod(threading.Thread):
    """Un nod de măsurare: citește senzorii la fiecare `interval` secunde și trimite lotul serverului."""
    MAX_COADA = 20000

    def __init__(self, senzor, url, cheie, interval, oprire, statistici, detaliat):
        super().__init__(name=f"nod-{senzor.statie}", daemon=True)
        self.senzor, self.interval, self.oprire = senzor, interval, oprire
        self.legatura, self.statistici, self.detaliat = Legatura(url, cheie), statistici, detaliat
        self.coada, self.ultima_eroare = [], None

    def run(self):
        urmatoarea = time.time() + self.senzor.rnd.uniform(0, self.interval)  # nodurile nu trimit toate odată
        while not self.oprire.wait(max(0.0, urmatoarea - time.time())):
            urmatoarea += self.interval
            if urmatoarea < time.time():  # calculatorul a fost suspendat: nu recuperăm citirile ratate
                urmatoarea = time.time() + self.interval
            self.coada += self.senzor.citeste(int(time.time()))
            self.coada = self.coada[-self.MAX_COADA:]
            while self.coada and not self.oprire.is_set():
                lot = self.coada[:500]
                try:
                    rezultat = self.legatura.trimite(lot)
                except PermissionError as e:
                    print(f"[{self.senzor.statie}] {e}", flush=True)
                    self.oprire.set()
                    return
                except (OSError, http.client.HTTPException, ValueError) as e:
                    with self.statistici.lacat:
                        self.statistici.esecuri += 1
                    if self.ultima_eroare is None:
                        print(f"[{self.senzor.statie}] serverul nu răspunde ({e.__class__.__name__}); "
                              f"păstrez citirile și reîncerc", flush=True)
                    self.ultima_eroare = time.time()
                    break
                if self.ultima_eroare is not None:
                    print(f"[{self.senzor.statie}] serverul a revenit, trimit {len(self.coada)} citiri păstrate", flush=True)
                    self.ultima_eroare = None
                del self.coada[:len(lot)]
                self.statistici.adauga(rezultat, len(lot))
                if self.detaliat:
                    print(f"[{self.senzor.statie}] {len(lot)} citiri, acceptate {rezultat['acceptate']}", flush=True)


# ---------------- programul ----------------

def cere_json(url, cale, asteapta):
    """GET pe server, cu așteptare până pornește (lansatorul pornește serverul și simulatorul aproape odată)."""
    u = urlsplit(url)
    termen = time.time() + asteapta
    while True:
        try:
            clasa = http.client.HTTPSConnection if u.scheme == "https" else http.client.HTTPConnection
            con = clasa(u.hostname, u.port or (443 if u.scheme == "https" else 80), timeout=10)
            con.request("GET", u.path.rstrip("/") + cale)
            r = con.getresponse()
            if r.status == 200:
                return json.loads(r.read())
        except OSError:
            pass
        if time.time() > termen:
            return None
        time.sleep(1)


def completeaza_istoric(set_date, statii, url, cheie, zile, noduri_server):
    """Trimite pe loturi mari ce ar fi măsurat nodurile în ultimele `zile` zile (la 10 minute), ca serverul să aibă
    istoric pentru grafice și prognoză. La o repornire completează doar golul de după ultima citire primită."""
    acum = int(time.time())
    mesaje = []
    for k, statie in enumerate(statii):
        ultima = (noduri_server.get(statie) or {}).get("ultima")
        start = max(acum - int(zile * 86400), (ultima or 0) + 1)
        start += -start % PAS
        if ultima and acum - ultima < 2 * PAS:
            continue  # serverul are deja date proaspete de la acest nod
        senzor = Senzor(statie, set_date, seed=1000 + k)
        for t in range(start, acum - PAS // 2, PAS):
            mesaje += senzor.citeste(t)
    if not mesaje:
        print("istoric: serverul are deja datele, nu e nimic de completat", flush=True)
        return
    mesaje.sort(key=lambda m: m["timp"])
    legatura, total, acceptate, t0 = Legatura(url, cheie), len(mesaje), 0, time.time()
    print(f"istoric: trimit {total} măsurători din ultimele {zile:g} zile, în loturi de {LOT}...", flush=True)
    for k, i in enumerate(range(0, total, LOT), start=1):
        rezultat = legatura.trimite(mesaje[i:i + LOT])
        acceptate += rezultat["acceptate"]
        if k % 10 == 0:
            print(f"istoric: {min(i + LOT, total)}/{total}", flush=True)
    print(f"istoric: gata în {time.time() - t0:.0f} s, acceptate {acceptate} "
          f"({total - acceptate} respinse la validare: lipsuri −200)", flush=True)


def alege_statii(set_date, filtru):
    statii_json = json.loads((DIR / "statii.json").read_text(encoding="utf-8"))
    tip = {s["id"]: s["tip"] for s in statii_json}
    alese = [s for s in set_date.statii if s in tip]
    if filtru:
        cuvinte = {x.strip() for x in filtru.split(",") if x.strip()}
        alese = [s for s in alese if s in cuvinte or tip[s] in cuvinte]
    return alese


def main():
    ap = argparse.ArgumentParser(description="Simulatorul de senzori Văzduh")
    ap.add_argument("--url", default=os.environ.get("VAZDUH_URL", "http://localhost:8050"))
    ap.add_argument("--cheie", default=os.environ.get("CHEIE_INGEST", ""), help="cheia serverului (antetul X-Cheie)")
    ap.add_argument("--fisier", default=str(DIR / "date" / "masuratori.csv"))
    ap.add_argument("--interval", type=float, default=30, help="secunde între două citiri ale aceluiași nod")
    ap.add_argument("--zile-istoric", type=float, default=7, help="câte zile de istoric se completează la pornire")
    ap.add_argument("--fara-istoric", action="store_true", help="nu completa istoricul, trimite doar live")
    ap.add_argument("--doar-istoric", action="store_true", help="completează istoricul și oprește-te")
    ap.add_argument("--statii", help="doar anumite stații sau tipuri, separate prin virgulă (ex. trafic,upb)")
    ap.add_argument("--raport", type=float, default=30, help="secunde între două rânduri de raport")
    ap.add_argument("--detaliat", action="store_true", help="un rând pentru fiecare lot trimis")
    a = ap.parse_args()

    if not Path(a.fisier).exists():
        print(f"Lipsește setul de date {a.fisier}.\nFă-l cu: python pregatire_date.py --sursa reale "
              f"(sau --sursa demo, fără internet)", file=sys.stderr)
        sys.exit(2)
    set_date = SetDate(a.fisier)
    statii = alege_statii(set_date, a.statii)
    if not statii:
        print("Nicio stație de simulat (verifică --statii și setul de date).", file=sys.stderr)
        sys.exit(2)
    try:
        nume_set = Path(a.fisier).resolve().relative_to(DIR)
    except ValueError:
        nume_set = a.fisier
    print(f"set de date: {nume_set} · {len(statii)} noduri · server {a.url}", flush=True)

    sanatate = cere_json(a.url, "/api/sanatate", asteapta=60)
    if sanatate is None:
        print(f"Serverul {a.url} nu răspunde. Pornește-l întâi (python server.py).", file=sys.stderr)
        sys.exit(1)
    if not a.fara_istoric:
        try:
            completeaza_istoric(set_date, statii, a.url, a.cheie, a.zile_istoric, sanatate.get("noduri", {}))
        except PermissionError as e:
            print(f"istoric: {e}", file=sys.stderr)
            sys.exit(1)
    if a.doar_istoric:
        return

    oprire, statistici = threading.Event(), Statistici()
    signal.signal(signal.SIGINT, lambda *_: oprire.set())
    signal.signal(signal.SIGTERM, lambda *_: oprire.set())
    noduri = [Nod(Senzor(s, set_date, seed=k), a.url, a.cheie, a.interval, oprire, statistici, a.detaliat)
              for k, s in enumerate(statii)]
    for n in noduri:
        n.start()
    print(f"live: {len(noduri)} noduri trimit câte o citire la {a.interval:g} s (Ctrl+C oprește)", flush=True)

    while not oprire.wait(a.raport):
        with statistici.lacat:
            acum = time.time()
            statistici.recente = [(t, n) for t, n in statistici.recente if acum - t < 60]
            pe_minut = sum(n for _, n in statistici.recente)
            in_asteptare = sum(len(n.coada) for n in noduri)
            print(f"{datetime.now():%H:%M:%S}  trimise {statistici.trimise} (acceptate {statistici.acceptate}, "
                  f"respinse {statistici.respinse}) · {pe_minut}/min · în așteptare {in_asteptare}"
                  + (f" · erori de rețea {statistici.esecuri}" if statistici.esecuri else ""), flush=True)
    for n in noduri:
        n.join(timeout=5)
    print("simulator oprit", flush=True)


if __name__ == "__main__":
    main()
