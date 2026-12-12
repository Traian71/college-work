"""Descarcă din Eurostat rata șomajului pe niveluri de educație (lfsa_urgaed) și face tabelul pentru temă.

Utilizare: python3 eurostat_tabel.py [fisier.json]   (fără argument descarcă din API)
"""
import json
import sys
import urllib.request

URL = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/lfsa_urgaed?format=JSON&lang=EN"
       "&geo=RO&geo=EU27_2020&sex=T&age=Y25-64&isced11=ED0-2&isced11=ED3_4&isced11=ED5-8&isced11=TOTAL&sinceTimePeriod=2014")

d = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else json.load(urllib.request.urlopen(URL))
dims, size = d["id"], d["size"]
idx = {k: d["dimension"][k]["category"]["index"] for k in dims}


def valoare(**kw):
    poz = 0
    for k, s in zip(dims, size):
        poz = poz * s + (idx[k][kw[k]] if k in kw else 0)
    return d["value"].get(str(poz)), d.get("status", {}).get(str(poz), "")


print("geo;an;ED0-2;ED3_4;ED5-8;TOTAL")
for geo in ("RO", "EU27_2020"):
    for an in sorted(idx["time"], key=int):
        rand = [valoare(geo=geo, time=an, isced11=e) for e in ("ED0-2", "ED3_4", "ED5-8", "TOTAL")]
        print(";".join([geo, an] + [f"{v}{s}" for v, s in rand]))
