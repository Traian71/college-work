"""Pregătește setul de date pe care îl redă simulatorul: date/masuratori.csv (timp, statie, parametru, valoare).

  python pregatire_date.py --sursa reale --zile 8   date reale pentru București (necesită internet):
        PM2.5/PM10, temperatură și umiditate de la cel mai apropiat senzor Sensor.Community (SDS011/SPS30 +
        BME280) de fiecare stație, NO2 și CO din modelul CAMS (Open-Meteo) pentru coordonatele stației;
        stațiile fără senzor cetățean la cel mult 3 km primesc PM din CAMS și vremea din modelul Open-Meteo
  python pregatire_date.py --sursa demo --zile 8    date sintetice, fără internet, pentru teste și demonstrații
"""
import argparse
import csv
import io
import json
import math
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

DIR = Path(__file__).resolve().parent
PAS = 600  # un eșantion la 10 minute
ORA_LOCALA = ZoneInfo("Europe/Bucharest")


def scrie(randuri, fisier):
    fisier.parent.mkdir(parents=True, exist_ok=True)
    with open(fisier, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["timp", "statie", "parametru", "valoare"])
        for t, statie, parametru, valoare in sorted(randuri):
            w.writerow([datetime.fromtimestamp(t, timezone.utc).isoformat(), statie, parametru, valoare])
    print(f"{len(randuri)} măsurători scrise în {fisier}")


# ---------------- date sintetice ----------------

def gauss(h, centru, latime):
    return math.exp(-((h - centru) / latime) ** 2)


def date_demo(statii, zile, sfarsit, seed=7):
    rnd = random.Random(seed)
    start = sfarsit - zile * 86400
    # cât de stagnant e aerul în fiecare zi (vânt slab, inversiune termică); ultima zi se încarcă seara
    stagnare = [rnd.uniform(0.75, 1.5) for _ in range(zile + 2)]
    stagnare[-2], stagnare[-3] = 1.55, 1.15
    randuri = []
    zgomot = {}
    for t in range(start, sfarsit + 1, PAS):
        local = datetime.fromtimestamp(t, ORA_LOCALA)
        h = local.hour + local.minute / 60
        zi = (t - start) / 86400
        k = int(zi)
        s = stagnare[k] + (stagnare[k + 1] - stagnare[k]) * (zi - k)
        trafic = 0.45 + 0.6 * gauss(h, 8, 1.6) + 0.75 * gauss(h, 18.5, 2.0)
        incalzire = 0.65 + 0.55 * gauss(h, 21, 3) + 0.3 * gauss(h, 7, 2) + 0.35 * gauss(h, 1, 3)
        amestec = 1 - 0.3 * gauss(h, 14, 3)
        temp = 3.5 + 4 * math.sin(2 * math.pi * (h - 9) / 24) + 1.5 * math.sin(zi)
        umid = min(97, 82 - 12 * math.sin(2 * math.pi * (h - 9) / 24) + 4 * math.sin(1.3 * zi))
        fond = 13 * s * incalzire * amestec
        for st in statii:
            x = 1 + (sum(map(ord, st["id"])) % 21 - 10) / 100  # mică diferență între stații de același tip
            if st["tip"] == "trafic":
                intens = 1.25 if st["id"] in ("unirii", "victoriei", "basarab") else 1.0
                pm25 = fond * x + 9 * trafic * s * intens
                pm10 = pm25 * 1.35 + 11 * trafic * intens
                no2 = 20 + 60 * trafic * s ** 0.7 * intens
                co = 0.35 + 0.85 * trafic * intens
            elif st["tip"] == "parc":
                pm25 = fond * 0.8 * x
                pm10 = pm25 * 1.25 + 3
                no2 = 10 + 14 * trafic
                co = 0.25 + 0.15 * trafic
            elif st["tip"] == "scoala":
                pm25 = fond * x + 4 * trafic * s
                pm10 = pm25 * 1.3 + 6 * trafic
                no2 = 16 + 42 * trafic * s ** 0.7
                co = 0.3 + 0.45 * trafic
            else:  # industrial
                intens = 1.3 if st["id"] == "pallady" else 1.0
                pm25 = fond * 1.1 * x + 6 * intens
                pm10 = pm25 * 1.55 + 14 * intens
                no2 = 24 + 32 * trafic
                co = 0.4 + 0.45 * trafic
            reale = {"pm25": pm25, "pm10": pm10, "no2": no2, "co": co,
                     "temp": temp + rnd.gauss(0, 0.3), "umid": umid + rnd.gauss(0, 1.5)}
            for p, v in reale.items():
                cheie = (st["id"], p)
                zgomot[cheie] = 0.85 * zgomot.get(cheie, 0) + rnd.gauss(0, 0.05)
                if p in ("temp", "umid"):
                    valoare = v
                else:
                    valoare = v * (1 + zgomot[cheie])
                    if p in ("pm25", "pm10"):
                        # senzorul optic numără și apa din particule: supraestimează la umiditate mare
                        valoare *= 1 + (0.4 / 1.65) / (100 / min(reale["umid"], 95) - 1)
                    valoare *= 1 + rnd.gauss(0, 0.04)
                    if rnd.random() < 0.006:
                        valoare *= rnd.uniform(2.5, 4)  # vârf fals (praf ridicat, eroare de citire)
                if rnd.random() < 0.004:
                    valoare = -200  # lipsă, marcată ca în setul UCI
                randuri.append((t, st["id"], p, round(valoare, 3 if p == "co" else 1)))
    return randuri


# ---------------- date reale ----------------

TIPURI_PM = ("sds011", "sps30", "pms5003", "pms7003", "pms3003", "hpm")       # coloanele P1 (PM10) și P2 (PM2.5)
TIPURI_CLIMA = ("bme280", "sht31", "sht35", "htu21d", "dht22")                # temperature, humidity
RAZA_KM = 3  # cel mai apropiat senzor cetățean trebuie să fie la cel mult 3 km de stație


def distanta_km(a, b):
    return 6371 * math.hypot(math.radians(a[0] - b[0]), math.radians(a[1] - b[1]) * math.cos(math.radians(a[0])))


def descarca_zi(sesiune, tip, id_, zi, coloane):
    """O zi din arhiva Sensor.Community pentru un senzor, ca medii pe intervale de 10 minute."""
    url = f"https://archive.sensor.community/{zi}/{zi}_{tip}_sensor_{id_}.csv"
    try:
        r = sesiune.get(url, timeout=30)
    except Exception:
        return {}
    if r.status_code != 200:
        return {}
    medii = {}
    for rand in csv.DictReader(io.StringIO(r.text), delimiter=";"):
        try:
            t = int(datetime.fromisoformat(rand["timestamp"]).replace(tzinfo=timezone.utc).timestamp())
        except (KeyError, TypeError, ValueError):
            continue
        for col, p in coloane.items():
            try:
                v = float(rand[col])
            except (KeyError, TypeError, ValueError):
                continue  # câmp gol sau lipsă în rândul acesta
            medii.setdefault((t - t % PAS, p), []).append(v)
    return {cheie: sum(v) / len(v) for cheie, v in medii.items()}


def open_meteo(sesiune, url, lat, lon, zile, coloane):
    """Serii orare de la Open-Meteo (CAMS pentru poluanți, modelul meteo pentru temperatură și umiditate)."""
    import time
    for incercare in range(4):
        try:
            r = sesiune.get(url, timeout=30, params={
                "latitude": lat, "longitude": lon, "timezone": "GMT", "past_days": min(zile, 92),
                "forecast_days": 1, "hourly": ",".join(c for c, _, _ in coloane)})
            r.raise_for_status()
            h = r.json()["hourly"]
            break
        except Exception as e:  # Open-Meteo dă uneori 503 trecător: reîncercăm de câteva ori
            if incercare == 3:
                print(f"  Open-Meteo indisponibil ({e.__class__.__name__}) pentru {lat}, {lon}")
                return {}
            time.sleep(2 * (incercare + 1))
    rezultat = {}
    for i, ora in enumerate(h["time"]):
        t0 = int(datetime.fromisoformat(ora).replace(tzinfo=timezone.utc).timestamp())
        for col, p, scala in coloane:
            if h[col][i] is not None:
                rezultat[(t0, p)] = h[col][i] * scala
    return rezultat


def date_reale(statii, zile, sfarsit):
    """PM și temperatură/umiditate de la cel mai apropiat senzor Sensor.Community (≤ 3 km), NO₂ și CO din CAMS.
    O stație fără senzor cetățean în apropiere primește PM din CAMS și temperatura/umiditatea din modelul meteo."""
    import requests
    from concurrent.futures import ThreadPoolExecutor

    sesiune = requests.Session()
    sesiune.headers["User-Agent"] = "vazduh/1.0 (proiect studentesc UPB)"
    sesiune.mount("https://", requests.adapters.HTTPAdapter(pool_connections=4, pool_maxsize=16))

    live = sesiune.get("https://data.sensor.community/airrohr/v1/filter/area=44.4268,26.1025,25", timeout=60).json()
    senzori = {}
    for m in live:
        tip = m["sensor"]["sensor_type"]["name"].lower()
        if tip in TIPURI_PM + TIPURI_CLIMA:
            senzori[(tip, m["sensor"]["id"])] = (float(m["location"]["latitude"]), float(m["location"]["longitude"]))
    print(f"{len(senzori)} senzori Sensor.Community activi în jurul Bucureștiului")

    def cel_mai_apropiat(st, tipuri):
        candidati = [(distanta_km((st["lat"], st["lon"]), poz), tip, id_) for (tip, id_), poz in senzori.items()
                     if tip in tipuri]
        return min(candidati) if candidati else (None, None, None)

    zile_arhiva = [(datetime.fromtimestamp(sfarsit, timezone.utc).date() - timedelta(days=i)).isoformat()
                   for i in range(zile, 0, -1)]
    alegeri, de_descarcat = {}, set()
    for st in statii:
        for grup, tipuri, coloane in (("pm", TIPURI_PM, (("P2", "pm25"), ("P1", "pm10"))),
                                      ("clima", TIPURI_CLIMA, (("temperature", "temp"), ("humidity", "umid")))):
            dist, tip, id_ = cel_mai_apropiat(st, tipuri)
            if id_ is not None and dist <= RAZA_KM:
                alegeri[(st["id"], grup)] = (tip, id_, dict(coloane))
                de_descarcat |= {(tip, id_, zi, coloane) for zi in zile_arhiva}
                print(f"  {st['nume']:26} {grup:5} senzor {tip} #{id_} la {dist:.1f} km")
            else:
                print(f"  {st['nume']:26} {grup:5} niciun senzor la ≤ {RAZA_KM} km: folosesc modelul Open-Meteo")

    print(f"descarc {len(de_descarcat)} fișiere zilnice din arhiva Sensor.Community...")
    arhiva = {}
    with ThreadPoolExecutor(max_workers=8) as ex:
        sarcini = {ex.submit(descarca_zi, sesiune, tip, id_, zi, dict(col)): (tip, id_) for tip, id_, zi, col in de_descarcat}
        for k, (sarcina, cheie) in enumerate(sarcini.items(), start=1):
            arhiva.setdefault(cheie, {}).update(sarcina.result())
            if k % 20 == 0 or k == len(sarcini):
                print(f"  {k}/{len(sarcini)}", end="\r", flush=True)
    print()

    randuri = []
    for st in statii:
        cams = open_meteo(sesiune, "https://air-quality-api.open-meteo.com/v1/air-quality", st["lat"], st["lon"], zile,
                          (("nitrogen_dioxide", "no2", 1), ("carbon_monoxide", "co", 0.001),
                           ("pm2_5", "pm25", 1), ("pm10", "pm10", 1)))
        orare = {"no2": cams, "co": cams}
        meteo = None
        for grup, parametri in (("pm", ("pm25", "pm10")), ("clima", ("temp", "umid"))):
            tip, id_, _ = alegeri.get((st["id"], grup), (None, None, None))
            serie = arhiva.get((tip, id_), {})
            for p in parametri:
                din_senzor = [(t, v) for (t, q), v in serie.items() if q == p and t <= sfarsit]
                if len(din_senzor) >= 72:  # măcar 12 ore de date ale senzorului în arhivă
                    randuri += [(t, st["id"], p, round(v, 1)) for t, v in din_senzor]
                elif grup == "pm":
                    orare[p] = cams
                else:
                    if meteo is None:
                        meteo = open_meteo(sesiune, "https://api.open-meteo.com/v1/forecast", st["lat"], st["lon"],
                                           zile, (("temperature_2m", "temp", 1), ("relative_humidity_2m", "umid", 1)))
                    orare[p] = meteo
        for p, sursa in orare.items():
            for (t0, q), v in sursa.items():
                if q == p and t0 <= sfarsit:
                    # modelul e orar: valoarea orei se repetă pe cele 6 intervale de 10 minute
                    randuri += [(t0 + k * PAS, st["id"], p, round(v, 3 if p == "co" else 1)) for k in range(6)
                                if t0 + k * PAS <= sfarsit]
    return randuri


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sursa", choices=("reale", "demo"), default="reale")
    ap.add_argument("--zile", type=int, default=8, help="câte zile în urmă (prognoza are nevoie de 7)")
    ap.add_argument("--sfarsit", help="ultimul moment, ISO (implicit: acum)")
    ap.add_argument("--iesire", default=str(DIR / "date" / "masuratori.csv"))
    a = ap.parse_args()
    statii = json.loads((DIR / "statii.json").read_text(encoding="utf-8"))
    sfarsit = int(datetime.fromisoformat(a.sfarsit).timestamp()) if a.sfarsit else int(datetime.now().timestamp())
    sfarsit -= sfarsit % PAS
    randuri = date_reale(statii, a.zile, sfarsit) if a.sursa == "reale" else date_demo(statii, a.zile, sfarsit)
    scrie(randuri, Path(a.iesire))
