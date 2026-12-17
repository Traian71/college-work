# Procesoare de semnal – Proiect 2026

- **Temă (aleasă de Traian):** „Monitorizarea parametrilor de mediu în zone urbane, cu date preluate de la senzori cu
  raportare într-o aplicație web.”
- **Materiale (din Teams, echipa 04-ETTI-L-CTI-INF-A4-S1-PSPr…, canal General → Shared, de la Irina Petra MANCIU):**
  `materiale/Instructiuni realizare proiecte_202610.pdf` (liniile generale P0–P6, evaluare: documentație 40p,
  susținere 30p, funcționalitate 30p) și `materiale/Instrucțiuni și termene pentru etape de proiect_2026.pdf`.
  Pe Teams mai e și `PS_Proiect_2026.xlsx` (nedescărcat, probabil lista temelor).
- **Termene:**
  - 15/11/2026: P0, P1, P2 pe Moodle, o pagină PDF, nume `Pr2026 –Nume_StudentID_P0_P1_P2.pdf` → **încărcat 7 nov
    2026** (`procesoare-de-semnal/proiect/Pr2026 –File-Mitita_131451_P0_P1_P2.pdf`, status submitted).
  - 16–27/11: discuție pe P0–P2.
  - 30/11/2026: P3 (analiza SWOT) + un scurt studiu state-of-the-art, `Pr2026 –Nume_StudentID_Analiza.pdf`.
  - Susținere posibilă 7–18/12/2026. Bonus 5p pentru respectarea termenelor de încărcare.
- **Decizii P0–P2 (luate de mine, se pot schimba):** senzori pentru temperatură, umiditate, CO, NO₂, PM2.5/PM10;
  prelucrare (valori lipsă, medie mobilă, medii orare/zilnice, praguri din Legea 104/2011); aplicație web Flask +
  SQLite + Chart.js. **P2 = date din seturi de date folosite ca simulator de senzori** (UCI „Air Quality”, valori
  lipsă = −200), cu un nod fizic ESP32 + BME280 ca extensie posibilă, același format JSON.
- StudentID 131451 = `idnumber` din profilul Moodle.
- Sursa: `sursa/P0_P1_P2.html`, tipărită în PDF cu Chrome headless.
- **26 nov 2026:** discuția pe P0–P2 era la 17:00 și s-a mutat la 18:30. Traian a avut laborator 15–17, lucrează full-time și
  stă departe (mai sunt colegi în situație similară), deci a trimis profesoarei un mesaj pe Teams cerând susținere online.
  Mesajul e în `sursa/mesaj-teams-2026-11-26.txt`.
  Profesoara: online nu, dar se poate discuta mâine la laborator (dacă sunt doar 3). Traian: nu mai e nevoie, au
  laborator cu ea săptămâna viitoare. Ea a întrebat cine sunt ceilalți 2 și a zis că încearcă să ajungă mai
  devreme, iar Traian a răspuns că nu mai e cazul să se grăbească, rămân și o așteaptă (o neînțelegere:
  au aflat de mutare abia la facultate).
  Captura: `materiale/teams-2026-11-26.png`. **P0–P2 se prezintă tot azi, după 18.**
- **De reținut la date:** setul UCI „Air Quality” e o singură stație (un an, orar) și NU are PM2.5/PM10, doar CO,
  NOx, NO2, benzen, temperatură și umiditate. Pentru PM și mai multe stații reale se potrivește UCI „Beijing
  Multi-Site Air Quality” (12 stații, orar, PM2.5, PM10, NO2, CO, SO2, O3, temperatură și altele).

## P3 + aplicația „Văzduh” (26 nov 2026)

- **Cerere:** găsește minusurile din P0–P2 (setul de date, calitate, eficiență) și îmbunătățește produsul; caută
  API-uri cu date reale și concurenții (Airly etc.), cum ne vindem mai bine; prognoze AI cu Claude; aplicație web
  simplă și modernă (stil iOS/Notion, se încarcă repede) cu hartă, stații cu semne diferite pe tip, backend care
  primește JSON-uri de la un script Python. Previzualizare ca artefact. Traian o pune pe ThinkCentre-ul lui, cu
  tunel Cloudflare (partea de infrastructură o face el).
- **Termen P3:** 30/11/2026, `Pr2026 –Nume_StudentID_Analiza.pdf` (SWOT + scurt SOTA). PDF-ul nu e făcut încă:
  conținutul e în `sursa/analiza-p3.md`.
- **Aplicația:** `procesoare-de-semnal/proiect/aplicatie/`
  - `server.py`: Flask. `POST /api/ingest` (JSON `{statie, timp, parametru, valoare}` sau listă; cheie în antetul
    `X-Cheie` dacă e setat `CHEIE_INGEST`), `GET /api/stare`, `GET /api/statie/<id>`, `GET /api/comunitate`.
  - `prelucrare.py`: validare (−200 = lipsă), corecție de umiditate κ-Köhler, median 3 + medie mobilă 3 cauzale,
    medii orare cu completitudine 75%, indicele EEA (benzile noi, orare), limitele Legii 104/2011.
  - `prognoza.py`: profil zilnic + persistență (+ CAMS de la Open-Meteo dacă e internet), cel mai curat interval,
    texte de la Claude (`claude-opus-5-5`, effort low, structured output, fallbacks) cu cache pe oră; fără
    `ANTHROPIC_API_KEY` scrie texte după reguli.
  - `pregatire_date.py`: `--sursa reale` (Sensor.Community + Open-Meteo, netestat aici: containerul nu avea acces
    la acele site-uri) sau `--sursa demo` (date sintetice). `simulator.py`: redă CSV-ul spre server.
  - `statii.json`: 18 stații (6 trafic, 5 parcuri, 4 școli, 3 industrial), coordonate aproximative.
  - `static/`: `index.html`, `app.css`, `app.js` (fără framework), `harta.json` (contur ANCPI CC BY 4.0, cartiere
    OSM ODbL, din pachetele npm @nspot; generat cu `sursa/aplicatie/construieste_harta.py`), `vendor/leaflet`.
- **Pornire:** (versiunea de atunci, port 5000; înlocuită de `./porneste.sh` pe portul 8050, vezi secțiunea din 17 dec).
- **Testat aici:** server + simulator prin HTTP, toate rutele, previzualizarea pe desktop/telefon, luminos/întunecat.
- **Previzualizare (date demonstrative):** https://claude.ai/artifact/4fGRNyKrKr5kX7mQzb7PNC (privat), fișierele în
  `sursa/previzualizare/`, refăcute cu `sursa/aplicatie/export_demo.py` + `construieste_previzualizare.py`.

## P3 încărcat (3 dec 2026)

- Moodle „P3 Upload” (assignid 11001, termen extins 6 dec 2026, doar .pdf, 1 fișier).
- PDF: `procesoare-de-semnal/proiect/Pr2026 –File-Mitita_131451_Analiza.pdf` (2 pagini): soluția pe scurt, scurt SOTA
  (RNMCA, Sensor.Community, InfoAer, Airly, uRADMonitor, IQAir/WAQI, Google AQ API, CAMS, Legea 104/2011, Directiva 2024/2881,
  CJUE C-638/18), SWOT în tabel 2×2, ce rezultă pentru etapele următoare. Sursa: `sursa/Analiza_P3.html` (din `sursa/analiza-p3.md`,
  fără afirmațiile greu de verificat). **Status: submitted, 3 dec 2026.**

## Rulare pe macOS cu senzori simulați (17 dec 2026)

- **Cerere (Traian, prin sesiunea PC):** aplicația a fost prezentată; profesorul a cerut punctele slabe, optimizare
  și cum ar ieși pe piață. Acum: (1) aplicația 100% funcțională, fiecare buton, filtru, pagină și hartă face ce
  promite, fără erori în consolă și fără funcții moarte, interfața rămâne cum e; (2) programe Python care simulează
  senzori și trimit date continuu, pe baza seturilor de date ale proiectului, pornind de la trimiterea optimizată
  existentă; (3) pachet pentru macOS: `git clone`/`git pull` și o singură comandă; (4) testat tot; (5) push pe `main`,
  context pentru agentul de pe **MacBook-ul lui** (deși CLAUDE.md zice că Mac-ul nu mai e folosit, acum vrea s-o ruleze
  pe un MacBook) și un README lângă cod.
- **Pornire pe Mac, pas cu pas** (detalii în `procesoare-de-semnal/proiect/aplicatie/README.md`):
  1. o dată: `xcode-select --install`, Homebrew (https://brew.sh), `brew install uv`;
  2. `git clone https://github.com/Traian71/college-work.git` (sau `git pull`), apoi
     `cd college-work/procesoare-de-semnal/proiect/aplicatie`;
  3. `./porneste.sh` (sau `make run`): uv instalează Python 3.12 (`.python-version`) și pachetele din `uv.lock` în
     `.venv`, se descarcă 8 zile de date reale în `date/masuratori.csv` dacă lipsesc (fără internet: sintetice),
     pornește serverul, pornește simulatorul (istoric 7 zile în ~5 s, apoi o citire la 30 s de la fiecare nod) și
     deschide http://localhost:8050. Ctrl+C oprește tot.
- **Porturi:** doar **8050** (API + interfață). 5000 nu, pe macOS îl ia AirPlay Receiver. Serverul ascultă pe
  127.0.0.1 și ::1; `./porneste.sh --lan` ascultă pe toate interfețele (telefonul din același Wi-Fi).
- **Verifici că datele curg:** `make verifica` (două citiri ale `/api/sanatate` la 40 s: măsurători noi și vechimea
  ultimei citiri pe stație), rândurile `[senzori] … · 216/min` din terminal, „Live · HH:MM” care avansează,
  „Ritm de raportare: la 30 s” în pagina unei stații, `date/jurnal/*.log`.
- **Ce s-a schimbat:**
  - `simulator.py` rescris: 18 noduri virtuale (câte un fir), semnalul din set redat pe ora reală pe zile întregi și
    în buclă (rulează oricât; vechiul simulator se oprea după 6 ore de date redate și le punea în viitor), senzor
    virtual cu zgomot, derivă AR(1), vârfuri false și lipsuri −200; trimitere pe loturi JSON, keep-alive, gzip la
    loturi mari, store-and-forward când serverul cade; completează istoricul doar de la ultima citire primită.
  - `pregatire_date.py --sursa reale` reparat și testat (avea împărțire la zero la câmpuri goale din arhivă și lăsa
    stații fără date): descărcare paralelă (~25 s pentru 8 zile), SDS011/SPS30 + BME280 până la 3 km, altfel PM
    din CAMS și vremea din Open-Meteo, pe fiecare mărime; reîncercări la 503. Implicit 8 zile.
  - `server.py`: seriile și mediile orare agregate în SQL pe intervale de 10 minute (merge la orice ritm de
    trimitere), tabel `noduri` cu ultima citire pe stație, stații „fără semnal” după 15 min, `/api/sanatate`,
    gzip la ingest, respinge timpi din viitor, un singur scriitor SQLite, cache 3 s la `/api/stare`, retenție 8 zile,
    waitress, JSON la 404.
  - `prognoza.py`: textele Claude se cer în fundal (pagina nu mai așteaptă API-ul), cache negativ 10 min la erori,
    timeout 45 s, erori tratate pe tipuri; `VAZDUH_AI=1` pentru `ant auth login`, `VAZDUH_AI=0` le oprește;
    senzorii cetățeni deduplicați, cu `disponibil`.
  - Interfața (același design): actualizare live la 10 s (stația deschisă la 20 s), stări „Aștept date” și „Fără
    conexiune” cu reîncercare (înainte cădea pe un `demo.json` inexistent), fiecare stație are adresa ei
    (`#statie=unirii`, merg Înapoi și Escape), încărcare/eroare cu „Reîncearcă” la stație, „Fără semnal” în listă și
    pe hartă, eticheta cartierelor cu PM2.5 estimat, stratul „Străzi” mutat pe OpenStreetMap (CARTO cere acum cheie
    și afișa „API KEY REQUIRED”), senzorii cetățeni cu număr/„indisponibil acum”, „Ritm de raportare” și vechimea
    ultimei citiri, bare fără NaN, fără „-0 °C”, panoul se rescrie doar când se schimbă ceva (nu mai pierde clicuri),
    cronologia nu mai intră sub butoanele de zoom, favicon (fără 404).
  - Nou: `porneste.sh`, `porneste.py` (lansator; cheia de ingest în `date/cheie_ingest`), `Makefile`,
    `pyproject.toml` + `uv.lock` + `.python-version` (3.12), `.gitattributes` (LF la scripturi), `README.md`.
- **Testat (pe PC-ul cu Windows, 17 dec):** date reale descărcate; lansatorul complet prin `uv run` și prin
  `porneste.sh` (Git Bash); date reale și `--sursa demo`; în browserul din aplicație, la 1440×900, 1280×800 și
  telefon 375×812: filtre, ordonare, temă, listă, marcaje, alertă (NO₂ > 200 injectat), pagina stației (PM2.5/PM10/NO₂,
  semnal brut, survol pe grafic), Înapoi/Escape/butonul browserului, cronologie (redare, pauză, cursor), zoom,
  legendă (estimare, senzori cetățeni, străzi, luminos/întunecat), foaia de jos și legenda pe telefon; serverul
  oprit și repornit (pagina și simulatorul își revin, citirile păstrate se trimit); validarea la ingest (401, 400,
  timp în viitor, stație necunoscută, −200); `porneste.py --verifica`; previzualizarea din arhivă încă merge.
  Consola fără erori, în afară de `ERR_CONNECTION_REFUSED` cât timp serverul e oprit intenționat.
- **Ce rămâne / neverificat:** nu a rulat pe un Mac (aici uv nu poate instala Python-ul lui, testele au folosit
  Python 3.14 de pe PC): la prima rulare pe MacBook verifică `./porneste.sh` (bash 3.2, `brew install uv`, descărcarea
  Python 3.12, deschiderea browserului) și `make verifica`. Textele scrise de Claude netestate cu o cheie reală (doar
  ramura de eroare). Artefactul de previzualizare (`sursa/previzualizare/`) nu e refăcut cu interfața nouă.
  Dacă `./porneste.sh` dă „permission denied”, bitul de execuție nu s-a păstrat: `chmod +x porneste.sh`.
- **Status:** gata de rulat pe Mac; urcat pe `main` (17 dec 2026).

## Online pentru prezentare: https://vazduh.orioncloud.dev (17 dec 2026)

- Rulează pe Orion (Proxmox, Tailscale 100.122.119.92), în containerul LXC **230 `vazduh`** (Debian 13, Python 3.13), în `/opt/vazduh`, pe routerul LTE (DHCP, 192.168.100.140). Routerul de acasă (192.168.1.1) nu răspundea pe cablul lui Orion.
- Servicii systemd în container: `vazduh` (`porneste.py --fara-browser`: server + simulator, 18 noduri la 30 s) și `vazduh-tunel` (tunel Cloudflare cu nume `vazduh`, config în `/root/.cloudflared/config.yml`). Ambele pornesc singure la boot (`onboot=1`).
- Instalare: `sursa/deploy-orion.sh` (venv + requirements, cloudflared din release-ul oficial). Tunelurile rapide trycloudflare n-au primit DNS, de aceea s-a făcut tunelul cu nume pe `orioncloud.dev`.
- Pentru asta am oprit VM-urile Lyra 201, 220 și 221 (`qm shutdown`; rămân pe disc, au `onboot=1`, deci pornesc iar la un restart al lui Orion). VM-ul 210 `iot-platform` (Distrigaz, LTE) n-a fost atins.
- Verificare: `curl https://vazduh.orioncloud.dev/api/sanatate`; jurnale: `pct exec 230 -- journalctl -u vazduh -u vazduh-tunel -f`.
- **17 dec, seara:** graficul stației are acum vederea „Live 1 h” (implicit): fiecare citire din ultima oră (`serii.recent` în `/api/statie`), un punct care pulsează cu ultima valoare, reîmprospătare la ~10 s; „48 h” păstrează vederea veche cu prognoza. Cronologia scrie „Ultimele 24 h” (redă ultimele 24 de ore pe hartă, oră cu oră; la „Acum” harta e live). `index.html` cere `app.js`/`app.css` cu `?v=` (Cloudflare le ține 4 h în cache). Urcat și pe Orion.

## Prezentarea finală (P6, 17 dec 2026)

- **Cerere:** prezentare PowerPoint de ~10 slide-uri pentru produsul final: cum e aplicația, unde e găzduită, cum funcționează, punctele slabe ale PoC-ului cerute de profesoară și cum le-am rezolvat, cum ne diferențiem și cum o vindem.
- **Livrabil:** `procesoare-de-semnal/proiect/Pr2026 –File-Mitita_131451_Prezentare.pptx` (11 slide-uri, cu note pentru vorbitor), copie pe Desktop. Sursa: `sursa/prezentare/prezentare.js` (pptxgenjs) + capturile din aplicația live și codul QR spre vazduh.orioncloud.dev.
- Conținut: titlu, ce am construit, punctele slabe P0–P2 → acum, prelucrarea semnalului (grafic brut vs filtrat), arhitectură și găzduire (Orion, LXC 230, tunel Cloudflare), aplicația, concurenți, ce oferim în plus, cum o vindem, limite rămase și pași următori, final cu QR.
