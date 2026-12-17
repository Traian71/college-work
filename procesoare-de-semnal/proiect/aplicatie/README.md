# Văzduh: pornire pe macOS

Calitatea aerului în București, stație cu stație: 18 noduri de măsurare simulate trimit date live către server,
care le prelucrează (validare, corecție de umiditate, filtru median, medie mobilă, medii orare, indicele EEA,
limitele din Legea 104/2011), face prognoza pe 24 de ore și le arată pe hartă.

## O singură dată pe Mac

1. **Xcode Command Line Tools** (aduc `git` și `make`): `xcode-select --install`
2. **Homebrew** (recomandat): instrucțiunile de pe https://brew.sh
3. **uv** (instalează Python-ul și dependențele): `brew install uv`.
   Dacă ai Homebrew și uiți pasul ăsta, `./porneste.sh` îl face singur. Fără Homebrew:
   `curl -LsSf https://astral.sh/uv/install.sh | sh`.

Nu trebuie Python de pe python.org: uv descarcă singur Python 3.12 (scris în `.python-version`) și instalează
exact versiunile din `uv.lock` într-un `.venv` local. Merge pe Mac cu Apple Silicon și cu Intel.

## Pornire

```bash
git clone https://github.com/Traian71/college-work.git      # sau, dacă îl ai deja: git pull
cd college-work/procesoare-de-semnal/proiect/aplicatie
./porneste.sh                                                 # sau: make run
```

Ce face, în ordine:

1. pregătește Python 3.12 și dependențele (prima dată ~1 minut, apoi o secundă);
2. dacă lipsește `date/masuratori.csv`, descarcă 8 zile de date reale pentru București (~30 s, vezi „Datele”);
   fără internet face date sintetice;
3. pornește serverul pe http://localhost:8050;
4. pornește simulatorul: întâi trimite istoricul ultimelor 7 zile (câteva secunde), apoi fiecare nod trimite
   câte o citire la 30 de secunde;
5. deschide aplicația în browser.

**Ctrl+C** oprește tot. La următoarea pornire datele primite rămân (baza `date/vazduh.db`), iar simulatorul
completează doar golul de când a fost oprit.

Opțiuni utile (`./porneste.sh --help` le arată pe toate):

```bash
./porneste.sh --sursa demo        # date sintetice, fără internet (sau: make demo)
./porneste.sh --date-noi          # descarcă din nou datele reale
./porneste.sh --baza-noua         # șterge măsurătorile primite și pornește de la zero
./porneste.sh --interval 10       # nodurile trimit la 10 s în loc de 30 s
./porneste.sh --port 8060         # alt port
./porneste.sh --lan               # se vede și de pe telefon, din același Wi-Fi: http://<IP-ul Mac-ului>:8050
```

## Porturi

- **8050**: serverul (API-ul și interfața web, același port). Nu 5000: pe macOS portul 5000 îl ocupă
  AirPlay Receiver.
- Simulatorul nu deschide porturi, doar trimite `POST /api/ingest` la 8050.
- Implicit serverul ascultă doar pe calculatorul tău (127.0.0.1 și ::1). Cu `--lan` ascultă pe toate interfețele
  și macOS întreabă o dată dacă permite conexiuni către Python: alege „Allow”.

## Cum verifici că datele curg

- `make verifica` (sau `uv run python porneste.py --verifica`): citește starea de două ori la 40 de secunde și
  spune câte măsurători noi au venit și cât de recentă e ultima citire a fiecărei stații.
- În terminal, la fiecare 30 de secunde: `[senzori] 09:12:09  trimise 864 (acceptate 861, respinse 3) · 216/min`
  (18 noduri × 6 mărimi × 2 citiri pe minut = 216).
- În aplicație: eticheta „Live · HH:MM” din colț avansează; în pagina unei stații, la „Calitatea semnalului”,
  „Ritm de raportare: la 30 s” și „Ultima citire: … acum 12 s”.
- `curl -s localhost:8050/api/sanatate | python3 -m json.tool`: numărul de măsurători și ultima citire a fiecărui nod.
- Jurnalele: `tail -f date/jurnal/senzori.log` și `date/jurnal/server.log`.

## Ce e în folder

- `porneste.sh` / `Makefile`: comanda de pornire pentru Mac (pregătesc Python cu uv și rulează `porneste.py`).
- `porneste.py`: lansatorul (server + simulator + browser, oprire curată, jurnale).
- `server.py`: serverul Flask (servit cu waitress): `POST /api/ingest`, `GET /api/stare`, `GET /api/statie/<id>`,
  `GET /api/comunitate`, `GET /api/sanatate`.
- `prelucrare.py`: prelucrarea semnalelor. `prognoza.py`: prognoza pe 24 h și textele (Claude sau reguli).
- `simulator.py`: cele 18 noduri virtuale. Fiecare nod e un fir de execuție care citește „senzorii” la fiecare
  interval (semnalul din setul de date plus zgomot, derivă, vârfuri false și citiri lipsă −200) și trimite lotul
  JSON pe o conexiune păstrată deschisă; loturile mari (istoricul) merg comprimate gzip; dacă serverul nu
  răspunde, nodul păstrează citirile și le trimite când revine.
- `pregatire_date.py`: face setul de date `date/masuratori.csv`.
- `statii.json`: cele 18 stații. `static/`: interfața (HTML, CSS, JS fără framework, Leaflet, harta orașului).
- `date/` (nu e în git): setul de date, baza SQLite, cheia de acces și jurnalele.

## Datele

`pregatire_date.py --sursa reale` ia pentru fiecare stație PM2.5/PM10, temperatura și umiditatea de la cel mai
apropiat senzor cetățean Sensor.Community (SDS011/SPS30 + BME280, cel mult 3 km), iar NO₂ și CO din modelul CAMS
(Open-Meteo). Unde nu e niciun senzor cetățean aproape, PM vine din CAMS și vremea din modelul Open-Meteo.
`--sursa demo` face date sintetice cu profil zilnic (trafic dimineața și seara, încălzire seara, aer stagnant).
Simulatorul redă setul pe ora reală, pe zile întregi, și îl ia de la capăt când se termină, deci rulează oricât.

## Trimiți o măsurătoare de mână

Cheia de acces e în `date/cheie_ingest` (o face lansatorul la prima pornire):

```bash
curl -X POST localhost:8050/api/ingest -H "Content-Type: application/json" \
  -H "X-Cheie: $(cat date/cheie_ingest)" \
  -d '{"statie": "unirii", "timp": "'"$(date -u +%Y-%m-%dT%H:%M:%SZ)"'", "parametru": "pm25", "valoare": 18.5}'
```

Același format îl va folosi și un nod ESP32 real (o listă de astfel de obiecte merge într-o singură cerere).

## Pornire manuală, pe componente

Fără lansator, fiecare componentă în terminalul ei (cheia poate fi orice text, dar aceeași la amândouă):

```bash
CHEIE_INGEST=secret uv run python server.py                                   # terminalul 1: serverul, port 8050
CHEIE_INGEST=secret uv run python simulator.py --statii trafic --interval 10  # terminalul 2: doar stațiile de trafic
open http://localhost:8050                                                    # interfața
```

`uv run python simulator.py --help` arată toate opțiunile simulatorului (`--statii`, `--interval`,
`--zile-istoric`, `--fara-istoric`, `--doar-istoric`, `--detaliat`).

## Textele scrise de Claude (opțional)

Fără nicio setare, rezumatul orașului și prognoza stațiilor sunt texte după reguli. Ca să le scrie Claude:
`ant auth login` (contul din Claude Console), apoi `VAZDUH_AI=1 ./porneste.sh`; sau o cheie API:
`ANTHROPIC_API_KEY=... ./porneste.sh`. Textele se cer în fundal (pagina nu așteaptă) și se păstrează o oră.

## Probleme

- `permission denied: ./porneste.sh`: `chmod +x porneste.sh` (sau `bash porneste.sh`).
- „Portul 8050 e ocupat”: `./porneste.sh --port 8060`.
- Fără internet: aplicația merge cu `--sursa demo`; nu apar doar stratul „Străzi”, „Senzori cetățeni” și partea
  CAMS din prognoză.
- De la zero: `make curata` (șterge baza și jurnalele) sau `./porneste.sh --baza-noua --date-noi`.
