"""Văzduh: serverul de achiziție și aplicația web.

Primește măsurători JSON (POST /api/ingest), le prelucrează la sosire și le servește hărții.
Pornire: python server.py
Variabile: PORT (implicit 8050), HOST (implicit 127.0.0.1), VAZDUH_DB, CHEIE_INGEST, ANTHROPIC_API_KEY,
           VAZDUH_CAMS (1/0), VAZDUH_RETENTIE_ZILE (implicit 8)
"""
import gzip
import json
import os
import sqlite3
import threading
import time
from datetime import datetime
from pathlib import Path
from statistics import median

from flask import Flask, g, jsonify, request, send_from_directory

import prelucrare as pr
import prognoza

DIR = Path(__file__).resolve().parent
DB = os.environ.get("VAZDUH_DB", str(DIR / "date" / "vazduh.db"))
CHEIE_INGEST = os.environ.get("CHEIE_INGEST", "")
RETENTIE = float(os.environ.get("VAZDUH_RETENTIE_ZILE", 8)) * 86400
POLUANTI = ("pm25", "pm10", "no2")
PAS = 600           # seriile afișate și mediile orare se fac pe intervale de 10 minute
VIITOR_MAX = 600    # o măsurătoare cu ceasul mai în față de 10 minute e respinsă
OFFLINE = 900       # o stație fără date de 15 minute e marcată „fără semnal”

app = Flask(__name__, static_folder=None)
app.json.ensure_ascii = False
prognoza.CALE_DB = DB

STATISTICI = {"pornit": int(time.time()), "cereri": 0, "primite": 0, "acceptate": 0, "respinse": 0, "ultima_cerere": None}
_scriere = threading.Lock()          # un singur scriitor odată în SQLite
_cache_stare = {"timp": 0, "date": None}
_lacat_stare = threading.Lock()
_curatat = {"timp": 0}


def inauntru(lon, lat, geometrie):
    gasit = False
    for poligon in geometrie["coordinates"]:
        for k, inel in enumerate(poligon):
            c = False
            for i in range(len(inel)):
                (x1, y1), (x2, y2) = inel[i - 1], inel[i]
                if (y1 > lat) != (y2 > lat) and lon < (x2 - x1) * (lat - y1) / (y2 - y1) + x1:
                    c = not c
            if c:
                gasit = k == 0
        if gasit:
            return True
    return False


def incarca_statii():
    statii = json.loads((DIR / "statii.json").read_text(encoding="utf-8"))
    harta = json.loads((DIR / "static" / "harta.json").read_text(encoding="utf-8"))
    for s in statii:
        s["sector"] = next((x["nr"] for x in harta["sectoare"] if inauntru(s["lon"], s["lat"], x["geometrie"])), None)
    return {s["id"]: s for s in statii}


STATII = incarca_statii()


def conectare():
    con = sqlite3.connect(DB, timeout=30)
    con.execute("PRAGMA synchronous=NORMAL")
    return con


def initializeaza_db():
    Path(DB).parent.mkdir(parents=True, exist_ok=True)
    con = conectare()
    con.execute("PRAGMA journal_mode=WAL")
    con.executescript("""
        CREATE TABLE IF NOT EXISTS masuratori (
            statie TEXT, parametru TEXT, timp INTEGER,
            brut REAL, corectat REAL, median REAL, filtrat REAL, varf INTEGER,
            PRIMARY KEY (statie, parametru, timp));
        CREATE TABLE IF NOT EXISTS noduri (statie TEXT PRIMARY KEY, ultima INTEGER, primite INTEGER DEFAULT 0);
        CREATE TABLE IF NOT EXISTS cache_ai (cheie TEXT PRIMARY KEY, creat INTEGER, continut TEXT);
    """)
    if con.execute("SELECT COUNT(*) FROM noduri").fetchone()[0] == 0:
        # baza de date dintr-o versiune mai veche: refacem ultima citire a fiecărui nod
        con.execute("INSERT INTO noduri SELECT statie, MAX(timp), COUNT(*) FROM masuratori GROUP BY statie")
    con.commit()
    con.close()


initializeaza_db()


def db():
    if "db" not in g:
        g.db = conectare()
    return g.db


@app.teardown_appcontext
def inchide_db(_):
    con = g.pop("db", None)
    if con is not None:
        con.close()


def timp_unix(valoare):
    if isinstance(valoare, bool):
        raise ValueError("timp invalid")
    if isinstance(valoare, (int, float)):
        return int(valoare)
    return int(datetime.fromisoformat(str(valoare).replace("Z", "+00:00")).timestamp())


def salveaza(con, statie, parametru, t, valoare):
    """Prelucrare cauzală la sosirea fiecărui eșantion: corecție de umiditate, median pe 3, medie mobilă pe 3."""
    corectat = valoare
    if parametru in ("pm25", "pm10"):
        rand = con.execute("SELECT corectat FROM masuratori WHERE statie=? AND parametru='umid' "
                           "AND timp BETWEEN ? AND ? ORDER BY timp DESC LIMIT 1", (statie, t - 1800, t)).fetchone()
        corectat = pr.corectie_umiditate(valoare, rand[0] if rand else None)
    anterioare = con.execute("SELECT corectat, median FROM masuratori WHERE statie=? AND parametru=? "
                             "AND timp < ? AND timp >= ? ORDER BY timp DESC LIMIT 2",
                             (statie, parametru, t, t - 3600)).fetchall()
    med = pr.filtru_median([r[0] for r in reversed(anterioare)] + [corectat])[-1]
    medii = [r[1] for r in anterioare] + [med]
    filtrat = sum(medii) / len(medii)
    con.execute("INSERT OR REPLACE INTO masuratori VALUES (?,?,?,?,?,?,?,?)",
                (statie, parametru, t, valoare, corectat, med, filtrat, int(pr.este_varf(corectat, med))))


def curata_vechi(con, acum):
    """O dată pe oră șterge măsurătorile mai vechi decât perioada de retenție (prognoza folosește 7 zile)."""
    if time.time() - _curatat["timp"] < 3600:
        return
    _curatat["timp"] = time.time()
    con.execute("DELETE FROM masuratori WHERE timp < ?", (acum - RETENTIE,))
    con.execute("DELETE FROM cache_ai WHERE creat < ?", (int(time.time()) - 2 * 86400,))


@app.post("/api/ingest")
def ingest():
    if CHEIE_INGEST and request.headers.get("X-Cheie") != CHEIE_INGEST:
        return jsonify(eroare="Cheie de acces greșită sau lipsă (antetul X-Cheie)"), 401
    corp = request.get_data()
    if request.headers.get("Content-Encoding", "").lower() == "gzip":
        try:
            corp = gzip.decompress(corp)
        except (OSError, EOFError):
            return jsonify(eroare="Corpul comprimat gzip nu se poate citi"), 400
    try:
        date = json.loads(corp)
    except ValueError:
        return jsonify(eroare="Corpul cererii trebuie să fie JSON"), 400
    if isinstance(date, dict):
        date = [date]
    if not isinstance(date, list):
        return jsonify(eroare="Se așteaptă un obiect sau o listă de obiecte"), 400

    limita = time.time() + VIITOR_MAX
    acceptate, respinse = [], 0
    for m in date:
        try:
            statie, parametru, t = m["statie"], m["parametru"], timp_unix(m["timp"])
        except (KeyError, TypeError, ValueError, OverflowError):
            respinse += 1
            continue
        if statie not in STATII or t > limita or not pr.valid(parametru, m.get("valoare")):
            respinse += 1  # stație necunoscută, ceas greșit, valoare lipsă (-200) sau în afara domeniului senzorului
            continue
        acceptate.append((t, parametru != "umid", statie, parametru, float(m["valoare"])))

    with _scriere:
        con = db()
        with con:
            # umiditatea intră prima, ca să fie folosită la corecția PM din același moment
            ultime = {}
            for t, _, statie, parametru, valoare in sorted(acceptate):
                salveaza(con, statie, parametru, t, valoare)
                ultime[statie] = max(ultime.get(statie, 0), t)
            for statie, t in ultime.items():
                n = sum(1 for a in acceptate if a[2] == statie)
                con.execute("INSERT INTO noduri VALUES (?,?,?) ON CONFLICT(statie) DO UPDATE SET "
                            "ultima=MAX(ultima, excluded.ultima), primite=primite+excluded.primite", (statie, t, n))
            if ultime:
                curata_vechi(con, max(ultime.values()))
        STATISTICI["cereri"] += 1
        STATISTICI["primite"] += len(date)
        STATISTICI["acceptate"] += len(acceptate)
        STATISTICI["respinse"] += respinse
        STATISTICI["ultima_cerere"] = int(time.time())
    return jsonify(primite=len(date), acceptate=len(acceptate), respinse=respinse)


# ---------------- citiri din baza de date ----------------

def ultimul_timp(con):
    return con.execute("SELECT MAX(ultima) FROM noduri").fetchone()[0]


def ultimele_citiri(con):
    return dict(con.execute("SELECT statie, ultima FROM noduri").fetchall())


def serie(con, statie, parametru, de_la, pana_la, coloana="filtrat"):
    """Seria pe intervale de 10 minute (media eșantioanelor din fiecare interval), oricât de des trimite nodul."""
    return con.execute(f"SELECT timp - timp % {PAS} AS s, AVG({coloana}) FROM masuratori WHERE statie=? AND parametru=? "
                       "AND timp > ? AND timp <= ? GROUP BY s ORDER BY s", (statie, parametru, de_la, pana_la)).fetchall()


def orare(con, statie, parametru, de_la, pana_la):
    return pr.medii_orare(serie(con, statie, parametru, de_la, pana_la), PAS)


def valori_curente(con, statie, acum):
    """Media ultimei ore pentru poluanți (indicele EEA e pe valori orare), ultima valoare filtrată pentru rest."""
    rezultat = {}
    for p in pr.PARAMETRI:
        if p in POLUANTI:
            v = con.execute("SELECT AVG(filtrat) FROM masuratori WHERE statie=? AND parametru=? AND timp > ? AND timp <= ?",
                            (statie, p, acum - 3600, acum)).fetchone()[0]
        else:
            r = con.execute("SELECT filtrat FROM masuratori WHERE statie=? AND parametru=? AND timp > ? AND timp <= ? "
                            "ORDER BY timp DESC LIMIT 1", (statie, p, acum - 3600, acum)).fetchone()
            v = r[0] if r else None
        if v is not None:
            rezultat[p] = round(v, 2 if p == "co" else 1)
    return rezultat


def istoric_24h(orare_24h, acum):
    ore = []
    for k in range(23, -1, -1):
        ora = acum - acum % 3600 - k * 3600
        valori = {p: orare_24h[p].get(ora) for p in POLUANTI if orare_24h[p].get(ora) is not None}
        n, dominant = pr.indice(valori)
        ore.append({"ora": ora, "nivel": n, "dominant": dominant,
                    "valoare": round(valori[dominant], 1) if dominant else None,
                    "pm25": round(valori["pm25"], 1) if "pm25" in valori else None})
    return ore


def alerte_statie(statie, orare_24h):
    alerte = pr.depasiri(orare_24h["pm10"], orare_24h["no2"], orare_24h["co"])
    for a in alerte:
        a.update(statie=statie, nume=STATII[statie]["nume"])
    return alerte


def rezumat_statie(con, s, acum, ultima):
    """Starea unei stații: valorile curente, indicele, ultimele 24 de ore și depășirile legale."""
    curente = valori_curente(con, s["id"], acum)
    n, dominant = pr.indice({p: v for p, v in curente.items() if p in POLUANTI})
    o24 = {p: orare(con, s["id"], p, acum - 24 * 3600, acum) for p in (*POLUANTI, "co")}
    rezumat = dict(s, ultim=curente, nivel=n, dominant=dominant, istoric=istoric_24h(o24, acum),
                   ultima=ultima, fara_semnal=ultima is None or acum - ultima > OFFLINE)
    return rezumat, alerte_statie(s["id"], o24)


def calculeaza_stare():
    con = conectare()
    try:
        acum = ultimul_timp(con)
        if acum is None:
            return {"acum": None, "server": int(time.time()), "statii": list(STATII.values()), "alerte": [], "oras": None}
        ultime = ultimele_citiri(con)
        statii, alerte = [], []
        for s in STATII.values():
            r, a = rezumat_statie(con, s, acum, ultime.get(s["id"]))
            statii.append(r)
            alerte += a
        oras = prognoza.rezumat_oras(con, statii, alerte, acum)
        return {"acum": acum, "server": int(time.time()), "statii": statii, "alerte": alerte, "oras": oras}
    finally:
        con.close()


@app.get("/api/stare")
def stare():
    # rezultatul se refolosește 3 secunde: mai mulți clienți deschiși nu înmulțesc calculul
    with _lacat_stare:
        if time.time() - _cache_stare["timp"] > 3:
            _cache_stare.update(date=calculeaza_stare(), timp=time.time())
        return jsonify(_cache_stare["date"])


@app.get("/api/statie/<statie>")
def detalii(statie):
    if statie not in STATII:
        return jsonify(eroare="Stație necunoscută"), 404
    con = db()
    acum = ultimul_timp(con)
    if acum is None:
        return jsonify(eroare="Încă nu există măsurători"), 404
    ultima = ultimele_citiri(con).get(statie)
    s, alerte = rezumat_statie(con, STATII[statie], acum, ultima)

    de_la = acum - 48 * 3600
    brut = {p: dict(serie(con, statie, p, de_la, acum, "brut")) for p in POLUANTI}
    filtrat = {p: dict(serie(con, statie, p, de_la, acum)) for p in POLUANTI}
    timp = sorted(set().union(*(filtrat[p].keys() for p in POLUANTI)))
    serii = {"timp": timp}
    for p in POLUANTI:
        serii[p] = {"brut": [round(brut[p][t], 2) if t in brut[p] else None for t in timp],
                    "filtrat": [round(filtrat[p][t], 2) if t in filtrat[p] else None for t in timp]}
    # vederea live: fiecare citire din ultima oră, neagregată (graficul avansează la fiecare citire nouă)
    citiri = {p: {t: (b, f) for t, b, f in con.execute(
        "SELECT timp, brut, filtrat FROM masuratori WHERE statie=? AND parametru=? AND timp > ? AND timp <= ? ORDER BY timp",
        (statie, p, acum - 3600, acum))} for p in POLUANTI}
    timp_r = sorted(set().union(*(citiri[p].keys() for p in POLUANTI)))
    serii["recent"] = {"timp": timp_r}
    for p in POLUANTI:
        c = citiri[p]
        serii["recent"][p] = {"brut": [round(c[t][0], 2) if t in c and c[t][0] is not None else None for t in timp_r],
                              "filtrat": [round(c[t][1], 2) if t in c and c[t][1] is not None else None for t in timp_r]}

    zi = acum - 24 * 3600
    intervale = sum(con.execute(f"SELECT COUNT(DISTINCT timp - timp % {PAS}) FROM masuratori WHERE statie=? "
                                "AND parametru=? AND timp > ?", (statie, p, zi)).fetchone()[0] for p in POLUANTI)
    varfuri = con.execute("SELECT COALESCE(SUM(varf),0) FROM masuratori WHERE statie=? "
                          "AND parametru IN ('pm25','pm10','no2') AND timp > ?", (statie, zi)).fetchone()[0]
    recente = [r[0] for r in con.execute("SELECT timp FROM masuratori WHERE statie=? AND parametru='temp' "
                                         "ORDER BY timp DESC LIMIT 11", (statie,)).fetchall()]
    umid = s["ultim"].get("umid")
    calitate = {
        "completitudine": round(min(100, 100 * intervale / (len(POLUANTI) * 86400 / PAS))),
        "varfuri": varfuri,
        "umiditate": umid,
        "corectie_activa": umid is not None and umid >= 70,
        "ultima_citire": ultima,
        "ritm": round(median(a - b for a, b in zip(recente, recente[1:]))) if len(recente) > 1 else None,
    }
    istoric = {p: orare(con, statie, p, acum - 7 * 24 * 3600, acum) for p in POLUANTI}
    prog = prognoza.prognoza(s, istoric, acum)
    ai = prognoza.text_statie(con, s, istoric, prog, acum)
    return jsonify(dict(s, serii=serii, prognoza=prog, ai=ai, calitate=calitate, alerte=alerte))


@app.get("/api/comunitate")
def comunitate():
    return jsonify(prognoza.senzori_comunitate())


@app.get("/api/sanatate")
def sanatate():
    """Pentru lansator și pentru verificări: arată dacă datele curg (câte măsurători, ultima citire a fiecărei stații)."""
    con = db()
    acum = ultimul_timp(con)
    noduri = {r[0]: {"ultima": r[1], "primite": r[2]} for r in con.execute("SELECT statie, ultima, primite FROM noduri")}
    return jsonify(ok=True, server=int(time.time()), acum=acum, statii=len(STATII), noduri=noduri,
                   masuratori=con.execute("SELECT COUNT(*) FROM masuratori").fetchone()[0],
                   ai="claude" if prognoza.are_cheie() else "reguli", statistici=STATISTICI)


@app.route("/api/<path:_>", methods=["GET", "POST"])
def api_necunoscut(_):
    return jsonify(eroare="Rută necunoscută"), 404


@app.get("/")
def index():
    return send_from_directory(DIR / "static", "index.html")


@app.get("/<path:fisier>")
def static_files(fisier):
    return send_from_directory(DIR / "static", fisier)


@app.errorhandler(404)
def negasit(_):
    return jsonify(eroare="Negăsit"), 404


def porneste(host, port):
    try:
        from waitress import serve
    except ImportError:
        app.run(host=host, port=port, threaded=True)
        return
    print(f"Văzduh ascultă pe http://{'localhost' if host in ('127.0.0.1', '0.0.0.0') else host}:{port}", flush=True)
    if host == "127.0.0.1":
        # „localhost” înseamnă întâi ::1 (IPv6) pe macOS și Windows: ascultăm pe ambele, ca browserul să nu aștepte
        try:
            serve(app, listen=f"127.0.0.1:{port} [::1]:{port}", threads=12, ident="vazduh")
            return
        except OSError:
            pass
    serve(app, host=host, port=port, threads=12, ident="vazduh")


if __name__ == "__main__":
    try:
        porneste(os.environ.get("HOST", "127.0.0.1"), int(os.environ.get("PORT", 8050)))
    except KeyboardInterrupt:
        print("server oprit", flush=True)
