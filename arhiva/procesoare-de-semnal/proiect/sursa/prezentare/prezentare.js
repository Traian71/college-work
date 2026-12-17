// Prezentarea finală Văzduh (Procesoare de semnal 2026). Rulare: node prezentare.js
const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");
const path = require("path");
const { applyTheme } = require(process.env.SKILL + "/scripts/apply_theme.js");

const DIR = __dirname;
const OUT = path.join(DIR, "Vazduh_prezentare.pptx");

const THEME = {
  name: "Vazduh",
  headFontFace: "Calibri",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1F1E1C", lt1: "FFFFFF", dk2: "161616", lt2: "F1F3F0",
    accent1: "2E9E6E", accent2: "E0B530", accent3: "E0504E",
    accent4: "3A7CA5", accent5: "6B6B66", accent6: "E8873A",
    hlink: "2E9E6E", folHlink: "6B6B66",
  },
};
const HEX = THEME.colors;

async function icon(Comp, color) {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#" + color, size: 256 }));
  const buf = await sharp(Buffer.from(svg)).resize(256, 256).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5
  pres.title = "Văzduh – prezentarea produsului";
  pres.author = "Traian File-Mitiță";
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  const C = pres.SchemeColor;

  pres.defineSlideMaster({
    title: "TITLU",
    background: { color: C.text2 },
    objects: [],
  });
  pres.defineSlideMaster({
    title: "CONTINUT",
    background: { color: C.background1 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.35, w: 12.1, h: 0.85, fontSize: 36, bold: true, color: C.text1, valign: "middle", margin: 0 }, text: "" } },
      { text: { text: "Văzduh · Procesoare de semnal 2026", options: { x: 0.6, y: 7.0, w: 6, h: 0.3, fontSize: 10, color: C.accent5, margin: 0 } } },
    ],
    slideNumber: { x: 12.2, y: 7.0, w: 0.5, h: 0.3, fontSize: 10, color: C.accent5, align: "right" },
  });
  pres.defineSlideMaster({
    title: "FINAL",
    background: { color: C.text2 },
    objects: [],
  });

  const I = {
    leaf: await icon(fa.FaLeaf, HEX.lt1), school: await icon(fa.FaSchool, HEX.lt1), car: await icon(fa.FaCar, HEX.lt1),
    industry: await icon(fa.FaIndustry, HEX.lt1), eye: await icon(fa.FaEye, HEX.lt1), map: await icon(fa.FaMapMarkedAlt, HEX.lt1),
    chart: await icon(fa.FaChartLine, HEX.lt1), file: await icon(fa.FaFileAlt, HEX.lt1), bolt: await icon(fa.FaBolt, HEX.lt1),
    code: await icon(fa.FaCode, HEX.lt1), city: await icon(fa.FaCity, HEX.lt1), home: await icon(fa.FaHome, HEX.lt1),
    users: await icon(fa.FaUsers, HEX.lt1), lock: await icon(fa.FaLock, HEX.lt1), sync: await icon(fa.FaSyncAlt, HEX.lt1),
    term: await icon(fa.FaTerminal, HEX.lt1), warn: await icon(fa.FaExclamationTriangle, HEX.lt1), check: await icon(fa.FaCheck, HEX.lt1),
    arrow: await icon(fa.FaArrowRight, HEX.accent5),
  };

  // cerc colorat cu iconiță (motivul vizual al prezentării)
  function bulina(slide, img, x, y, d, fill, name) {
    slide.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill }, line: { type: "none" }, objectName: name + " cerc" });
    const p = d * 0.25;
    slide.addImage({ data: img, x: x + p, y: y + p, w: d - 2 * p, h: d - 2 * p, objectName: name + " iconiță" });
  }
  function card(slide, x, y, w, h, name, fill) {
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.12, fill: { color: fill || C.background2 }, line: { type: "none" }, objectName: name });
  }

  // ---------- 1. Titlu ----------
  pres.addSection({ title: "Produsul" });
  let s = pres.addSlide({ masterName: "TITLU", sectionTitle: "Produsul" });
  s.addText("Văzduh", { x: 0.7, y: 1.6, w: 5.6, h: 1.2, fontSize: 66, bold: true, color: C.background1, margin: 0, isTextBox: true, objectName: "Titlu" });
  s.addText("Calitatea aerului din București, stradă cu stradă, în timp real", { x: 0.7, y: 2.9, w: 5.4, h: 1.0, fontSize: 22, color: C.background1, margin: 0, isTextBox: true, objectName: "Subtitlu" });
  s.addText([
    { text: "Proiect Procesoare de semnal 2026", options: { breakLine: true } },
    { text: "Traian File-Mitiță · grupa 441A" },
  ], { x: 0.7, y: 4.4, w: 5.4, h: 0.8, fontSize: 16, color: "B8B8B3", margin: 0, isTextBox: true, objectName: "Autor" });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.7, y: 5.6, w: 3.7, h: 0.55, rectRadius: 0.27, fill: { color: C.accent1 }, line: { type: "none" }, objectName: "Adresa fundal" });
  s.addText("vazduh.orioncloud.dev", { x: 0.7, y: 5.6, w: 3.7, h: 0.55, fontSize: 18, bold: true, color: C.background1, align: "center", valign: "middle", margin: 0, isTextBox: true, objectName: "Adresa" });
  s.addImage({ path: path.join(DIR, "harta.jpg"), x: 6.5, y: 1.35, w: 6.3, h: 3.93, rounding: false, objectName: "Captura hartă", altText: "Văzduh pe desktop: lista stațiilor și harta Bucureștiului" });
  s.addNotes("Văzduh este produsul final al proiectului: o aplicație web care arată calitatea aerului din București pe tipuri de loc (trafic, parcuri, școli, industrie). Rulează live la adresa de pe slide, cu 18 senzori simulați care trimit date continuu.");

  // ---------- 2. Ce am construit ----------
  s = pres.addSlide({ masterName: "CONTINUT", sectionTitle: "Produsul" });
  s.addText("Ce am construit", { placeholder: "title" });
  s.addText("O hartă live a aerului din București: 18 stații pe patru tipuri de loc, date care sosesc continuu și sunt filtrate la sosire.", { x: 0.6, y: 1.3, w: 12.1, h: 0.6, fontSize: 16, color: C.text1, margin: 0, isTextBox: true, objectName: "Descriere" });
  const stats = [
    ["18", "stații: 6 trafic, 5 parcuri, 4 școli, 3 industrie"],
    ["6", "mărimi: PM2.5, PM10, NO₂, CO, temperatură, umiditate"],
    ["30 s", "o citire nouă de la fiecare nod"],
    ["216", "citiri pe minut ajung la server"],
  ];
  stats.forEach(([n, t], i) => {
    const x = 0.6 + (i % 2) * 2.95, y = 2.15 + Math.floor(i / 2) * 2.35;
    card(s, x, y, 2.75, 2.1, "Indicator " + (i + 1));
    s.addText(n, { x: x + 0.25, y: y + 0.2, w: 2.3, h: 0.85, fontSize: 44, bold: true, color: C.accent1, margin: 0, isTextBox: true, objectName: "Număr " + (i + 1) });
    s.addText(t, { x: x + 0.25, y: y + 1.05, w: 2.3, h: 0.9, fontSize: 14, color: C.text1, margin: 0, valign: "top", isTextBox: true, objectName: "Etichetă " + (i + 1) });
  });
  s.addImage({ path: path.join(DIR, "statie.jpg"), x: 6.6, y: 2.15, w: 6.1, h: 3.8, objectName: "Captura stație", altText: "Pagina stației Piața Unirii cu valori și graficul pe 24 de ore" });
  s.addText("Pagina unei stații: valorile acum, graficul filtrat, prognoza pe 24 h", { x: 6.6, y: 6.05, w: 6.1, h: 0.35, fontSize: 12, color: C.accent5, margin: 0, isTextBox: true, objectName: "Legendă captură" });
  s.addNotes("Cifrele sunt din rularea live de pe server. Fiecare nod e un senzor virtual (ESP32 + SDS011 + BME280) care redă date reale din București, cu zgomot, derivă, vârfuri false și lipsuri, ca un senzor ieftin adevărat.");

  // ---------- 3. Puncte slabe ----------
  s = pres.addSlide({ masterName: "CONTINUT", sectionTitle: "Produsul" });
  s.addText("Punctele slabe ale PoC-ului, rezolvate", { placeholder: "title" });
  const hdr = (t) => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.text2 } } });
  const rows = [
    [hdr(""), hdr("Înainte (P0–P2)"), hdr("Acum")],
    ["Date", "UCI „Air Quality”: Italia, 2004, o stație, fără PM", "Date reale din București (Sensor.Community + CAMS), toate cele 6 mărimi"],
    ["Umiditate", "SDS011 numără și apa: valori prea mari la ceață", "Corecție κ-Köhler cu umiditatea de la BME280"],
    ["Filtrare", "Doar medie mobilă; un vârf fals dădea alertă", "Median 3 + medie mobilă 3; medie orară doar cu ≥75% date"],
    ["Praguri", "Valori orare comparate cu limite zilnice sau anuale", "Indicele EEA pe oră; Legea 104/2011 pe perioada ei"],
    ["Simulator", "Un flux, se oprea după 6 ore de date", "18 noduri live, store-and-forward când serverul cade"],
    ["Securitate", "Oricine putea trimite date", "Cheie la /api/ingest, validare, timpi din viitor respinși"],
  ].map((r, i) => i === 0 ? r : r.map((c, j) => ({ text: c, options: j === 0 ? { bold: true, color: C.text1 } : (j === 2 ? { color: C.text1 } : { color: C.accent5 }) })));
  s.addTable(rows, {
    x: 0.6, y: 1.45, w: 12.1, colW: [1.7, 4.9, 5.5], fontSize: 14, fontFace: "Calibri", valign: "middle",
    rowH: [0.5, 0.75, 0.75, 0.75, 0.75, 0.75, 0.75], border: { type: "solid", pt: 0.75, color: "DADAD5" },
    fill: { color: C.background1 }, margin: [0.05, 0.12, 0.05, 0.12], objectName: "Tabel înainte și acum",
  });
  s.addNotes("Acestea sunt minusurile găsite la discuția pe P0–P2 și în analiza SWOT. Cel mai important: setul de date nu era din București și nu avea particule. Acum datele sunt reale, iar prelucrarea elimină vârfurile false înainte de alerte.");

  // ---------- 4. Prelucrarea semnalului ----------
  s = pres.addSlide({ masterName: "CONTINUT", sectionTitle: "Produsul" });
  s.addText("Prelucrarea semnalului", { placeholder: "title" });
  const pasi = ["Validare\n(−200 = lipsă)", "Corecție de\numiditate", "Filtru\nmedian 3", "Medie\nmobilă 3", "Medii orare\n(≥75% date)", "Indice EEA\nși limite legale"];
  pasi.forEach((t, i) => {
    const x = 0.6 + i * 2.06;
    card(s, x, 1.45, 1.75, 1.05, "Pas " + (i + 1), i === 2 || i === 3 ? C.accent1 : C.background2);
    s.addText(t, { x, y: 1.45, w: 1.75, h: 1.05, fontSize: 14, bold: true, align: "center", valign: "middle", color: i === 2 || i === 3 ? C.background1 : C.text1, margin: 0, isTextBox: true, objectName: "Text pas " + (i + 1) });
    if (i < pasi.length - 1) s.addImage({ data: I.arrow, x: x + 1.84, y: 1.86, w: 0.22, h: 0.22, objectName: "Săgeată " + (i + 1) });
  });
  const brut = [40, 42, 41, 90, 43, 44, 46, 45, 47, 44, 95, 46];
  const med = brut.map((v, n) => n < 2 ? v : [brut[n - 2], brut[n - 1], v].sort((a, b) => a - b)[1]);
  const fil = med.map((v, n) => n < 2 ? v : Math.round(((med[n - 2] + med[n - 1] + v) / 3) * 10) / 10);
  const lab = brut.map((_, i) => "t" + (i + 1));
  s.addChart(pres.charts.LINE, [
    { name: "Semnal brut", labels: lab, values: brut },
    { name: "Filtrat (median 3 + medie 3)", labels: lab, values: fil },
  ], {
    x: 0.6, y: 2.85, w: 7.4, h: 3.95, chartColors: ["9A9A94", HEX.accent1], lineSize: 3, lineDataSymbol: "circle", lineDataSymbolSize: 7,
    showTitle: true, title: "PM10 (µg/m³): două vârfuri false", titleFontSize: 14, titleColor: HEX.dk1, titleFontFace: "+mn-lt",
    showLegend: true, legendPos: "b", legendFontSize: 12, legendFontFace: "+mn-lt", legendColor: HEX.dk1,
    catAxisLabelColor: HEX.accent5, valAxisLabelColor: HEX.accent5, catAxisLabelFontSize: 11, valAxisLabelFontSize: 11,
    catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt", valAxisMinVal: 30, valAxisMaxVal: 100,
    valGridLine: { color: "E2E2DD", size: 0.75 }, catGridLine: { style: "none" }, objectName: "Grafic semnal brut și filtrat",
  });
  card(s, 8.4, 2.85, 4.3, 3.95, "Concluzie");
  s.addText([
    { text: "Ce câștigăm", options: { bold: true, fontSize: 18, breakLine: true } },
    { text: "Medianul scoate vârful fals (90, 95), media netezește zgomotul mic.", options: { bullet: true, breakLine: true } },
    { text: "Nicio alertă falsă dintr-o singură citire greșită.", options: { bullet: true, breakLine: true } },
    { text: "Totul se face la sosirea datelor, nu offline.", options: { bullet: true, breakLine: true } },
    { text: "În aplicație, butonul „Semnal brut” arată ambele curbe.", options: { bullet: true } },
  ], { x: 8.65, y: 3.05, w: 3.85, h: 3.6, fontSize: 14, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 6, isTextBox: true, objectName: "Text concluzie" });
  s.addNotes("Partea de procesare de semnal: ordinea contează. Întâi scoatem lipsurile, apoi corectăm umiditatea, apoi medianul elimină vârfurile, iar media mobilă (filtru FIR trece-jos) netezește zgomotul. Mediile orare sunt valide doar dacă avem cel puțin 5 din 6 intervale de 10 minute.");

  // ---------- 5. Arhitectură și găzduire ----------
  s = pres.addSlide({ masterName: "CONTINUT", sectionTitle: "Produsul" });
  s.addText("Arhitectură și găzduire", { placeholder: "title" });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 3.08, y: 1.4, w: 4.64, h: 2.75, rectRadius: 0.12, fill: { color: "E6F3EC" }, line: { color: HEX.accent1, width: 1.25, dashType: "dash" }, objectName: "Container Orion" });
  s.addText("Orion (Proxmox) · container LXC 230, Debian 13", { x: 3.2, y: 1.48, w: 4.45, h: 0.35, fontSize: 12, bold: true, color: C.accent1, margin: 0, isTextBox: true, objectName: "Etichetă container" });
  const boxes = [
    ["Date reale", "Sensor.Community\n+ Open-Meteo CAMS", I.chart, C.accent4],
    ["simulator.py", "18 noduri, câte o\ncitire la 30 s", I.sync, C.accent1],
    ["server.py", "Flask + SQLite,\nprelucrare semnal", I.code, C.accent1],
    ["Cloudflare Tunnel", "HTTPS, fără porturi\ndeschise acasă", I.lock, C.accent6],
    ["Utilizatori", "browser sau telefon,\ndin orice rețea", I.users, C.accent4],
  ];
  boxes.forEach(([t, d, ic, col], i) => {
    const x = 0.6 + i * 2.5;
    card(s, x + 0.05, 1.95, 2.0, 2.05, "Componentă " + (i + 1), C.background1);
    bulina(s, ic, x + 0.75, 2.05, 0.55, col, "Componentă " + (i + 1));
    s.addText(t, { x: x + 0.05, y: 2.65, w: 2.0, h: 0.4, fontSize: 15, bold: true, align: "center", color: C.text1, margin: 0, isTextBox: true, objectName: "Nume componentă " + (i + 1) });
    s.addText(d, { x: x + 0.05, y: 3.05, w: 2.0, h: 0.75, fontSize: 12, align: "center", color: C.accent5, margin: 0, isTextBox: true, objectName: "Descriere componentă " + (i + 1) });
    if (i < boxes.length - 1) s.addImage({ data: I.arrow, x: x + 2.175, y: 2.85, w: 0.25, h: 0.25, objectName: "Săgeată flux " + (i + 1) });
  });
  s.addText("JSON pe loturi · gzip · cheie de acces", { x: 3.08, y: 4.2, w: 4.64, h: 0.3, fontSize: 12, italic: true, align: "center", color: C.accent5, margin: 0, isTextBox: true, objectName: "Protocol" });
  const info = [
    [I.lock, "Sigur", "Tunelul pleacă din container spre Cloudflare: niciun port deschis pe router, HTTPS gratuit."],
    [I.sync, "Pornește singur", "Servicii systemd (vazduh și vazduh-tunel) cu repornire automată; internet prin router LTE."],
    [I.term, "O singură comandă", "Local: ./porneste.sh sau make run (Mac, Linux). uv instalează Python 3.12 și pachetele."],
  ];
  info.forEach(([ic, t, d], i) => {
    const x = 0.6 + i * 4.1;
    card(s, x, 4.75, 3.9, 1.95, "Info " + (i + 1));
    bulina(s, ic, x + 0.25, 4.95, 0.55, C.text2, "Info " + (i + 1));
    s.addText(t, { x: x + 0.95, y: 4.98, w: 2.8, h: 0.5, fontSize: 16, bold: true, color: C.text1, valign: "middle", margin: 0, isTextBox: true, objectName: "Titlu info " + (i + 1) });
    s.addText(d, { x: x + 0.25, y: 5.6, w: 3.45, h: 1.0, fontSize: 13, color: C.text1, valign: "top", margin: 0, isTextBox: true, objectName: "Text info " + (i + 1) });
  });
  s.addNotes("Simulatorul și serverul rulează în același container pe serverul meu de acasă (Proxmox). Accesul public se face printr-un tunel Cloudflare: conexiunea pleacă din container spre Cloudflare, deci nu am deschis niciun port. Pe orice Mac sau Linux aplicația pornește cu o singură comandă.");

  // ---------- 6. Aplicația ----------
  s = pres.addSlide({ masterName: "CONTINUT", sectionTitle: "Produsul" });
  s.addText("Aplicația în funcțiune", { placeholder: "title" });
  s.addImage({ path: path.join(DIR, "harta.jpg"), x: 0.6, y: 1.5, w: 6.75, h: 4.21, objectName: "Captura desktop", altText: "Harta cu stațiile colorate după indicele de calitate" });
  s.addImage({ path: path.join(DIR, "telefon.jpg"), sizing: { type: "crop", w: 2.05, h: 4.21 }, x: 7.6, y: 1.5, w: 2.05, h: 4.21, objectName: "Captura telefon", altText: "Văzduh pe telefon" });
  s.addText("Desktop și telefon, temă întunecată", { x: 0.6, y: 5.85, w: 9.05, h: 0.35, fontSize: 12, color: C.accent5, margin: 0, isTextBox: true, objectName: "Legendă capturi" });
  s.addText([
    { text: "Forme diferite pe tip de loc", options: { bullet: true, breakLine: true } },
    { text: "Filtre și ordonare după poluare", options: { bullet: true, breakLine: true } },
    { text: "Pagina stației, cu semnal brut", options: { bullet: true, breakLine: true } },
    { text: "Prognoză 24 h și cel mai curat interval", options: { bullet: true, breakLine: true } },
    { text: "Grafic live pe ultima oră", options: { bullet: true, breakLine: true } },
    { text: "Cronologie: ultimele 24 h", options: { bullet: true, breakLine: true } },
    { text: "Alertă la depășirea limitelor", options: { bullet: true, breakLine: true } },
    { text: "Stație „Fără semnal” după 15 min", options: { bullet: true } },
  ], { x: 9.95, y: 1.5, w: 2.8, h: 4.4, fontSize: 14, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 8, isTextBox: true, objectName: "Funcții" });
  s.addNotes("Aici fac demonstrația live: deschid vazduh.orioncloud.dev, filtrez pe școli, deschid o stație, arăt graficul live care avansează la fiecare citire, pornesc semnalul brut, apoi redau pe hartă ultimele 24 de ore.");

  // ---------- 7. Piața ----------
  pres.addSection({ title: "Piața" });
  s = pres.addSlide({ masterName: "CONTINUT", sectionTitle: "Piața" });
  s.addText("Ce există deja pe piață", { placeholder: "title" });
  const h2 = (t) => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.text2 } } });
  const comp = [
    [h2("Soluție"), h2("Ce oferă"), h2("Ce lipsește")],
    ["RNMCA (calitateaer.ro)", "Stații de referință, certificate", "Puține în București și cu goluri; România trimisă la CJUE (dec. 2025)"],
    ["InfoAer (PMB)", "44 de senzori în oraș, din 2023", "Senzori necertificați, valori contestate în presă"],
    ["Airly", "Senzori proprii, campanie în școli", "API ~100 cereri/zi, fără drept de redistribuire"],
    ["IQAir, WAQI", "Agregare globală, prognoză", "Nu arată cum a fost prelucrat semnalul"],
    ["Google Air Quality API", "Model la 500 m, prognoză 96 h", "Model, nu măsurători; plătit peste 10.000 apeluri/lună"],
  ].map((r, i) => i === 0 ? r : r.map((c, j) => ({ text: c, options: { bold: j === 0, color: j === 2 ? C.accent3 : C.text1 } })));
  s.addTable(comp, {
    x: 0.6, y: 1.45, w: 12.1, colW: [3.0, 3.9, 5.2], fontSize: 14, fontFace: "Calibri", valign: "middle",
    rowH: [0.5, 0.8, 0.8, 0.8, 0.8, 0.8], border: { type: "solid", pt: 0.75, color: "DADAD5" },
    fill: { color: C.background1 }, margin: [0.05, 0.12, 0.05, 0.12], objectName: "Tabel concurenți",
  });
  card(s, 0.6, 6.15, 12.1, 0.65, "Concluzie piață", "E6F3EC");
  s.addText("Golul: date locale în care oamenii să aibă încredere, explicate pe înțeles și ieftine de extins.", { x: 0.85, y: 6.15, w: 11.6, h: 0.65, fontSize: 16, bold: true, color: C.text1, valign: "middle", margin: 0, isTextBox: true, objectName: "Text gol de piață" });
  s.addNotes("Din studiul state-of-the-art (P3). Rețeaua oficială e precisă dar rară, rețelele de senzori ieftini au o problemă de încredere, iar agregatoarele mari nu sunt locale și nu sunt transparente.");

  // ---------- 8. Diferențiere ----------
  s = pres.addSlide({ masterName: "CONTINUT", sectionTitle: "Piața" });
  s.addText("Ce oferim în plus", { placeholder: "title" });
  const dif = [
    [I.eye, C.accent1, "Transparență", "Semnalul brut lângă cel filtrat, vârfurile eliminate, completitudinea: exact ce lipsește la senzorii contestați."],
    [I.map, C.accent4, "Hiperlocal pe tip de loc", "Școli, parcuri, intersecții și industrie, cu forme diferite pe hartă."],
    [I.chart, C.accent6, "Prognoză explicată", "Pe 24 h, cu „cel mai curat interval” pentru ieșit, alergat sau aerisit."],
    [I.file, C.accent3, "Raport de conformitate", "Câte zile cu PM10 peste 50 (max. 35 pe an) și câte ore cu NO₂ peste 200 (max. 18 pe an), automat."],
    [I.bolt, C.accent2, "Ieftin și rapid", "Nod ESP32 + SDS011 + BME280; pagină fără framework, merge pe orice telefon."],
    [I.code, C.text2, "Date deschise", "API public cu datele prelucrate, pentru școli și cercetători."],
  ];
  dif.forEach(([ic, col, t, d], i) => {
    const x = 0.6 + (i % 3) * 4.1, y = 1.45 + Math.floor(i / 3) * 2.75;
    card(s, x, y, 3.9, 2.5, "Avantaj " + (i + 1));
    bulina(s, ic, x + 0.25, y + 0.25, 0.65, col, "Avantaj " + (i + 1));
    s.addText(t, { x: x + 1.05, y: y + 0.25, w: 2.7, h: 0.65, fontSize: 18, bold: true, color: C.text1, valign: "middle", margin: 0, isTextBox: true, objectName: "Titlu avantaj " + (i + 1) });
    s.addText(d, { x: x + 0.25, y: y + 1.05, w: 3.45, h: 1.3, fontSize: 14, color: C.text1, valign: "top", margin: 0, isTextBox: true, objectName: "Text avantaj " + (i + 1) });
  });
  s.addNotes("Diferențierea principală este încrederea: arătăm cum am ajuns la fiecare valoare. A doua este contextul local (școala copilului, parcul unde alergi). A treia este raportul pe limitele legale, care interesează primăriile și școlile.");

  // ---------- 9. Cum o vindem ----------
  s = pres.addSlide({ masterName: "CONTINUT", sectionTitle: "Piața" });
  s.addText("Cum o vindem", { placeholder: "title" });
  const seg = [
    [I.school, C.accent1, "Școli și părinți", "Nod la poarta școlii, notificare la 7:30, widget pe site-ul școlii.", "Abonament anual pe nod"],
    [I.city, C.accent4, "Primării și ONG-uri", "Rețea în cartier și raport lunar pe limitele legale.", "Contract anual"],
    [I.home, C.accent6, "Asociații de proprietari", "Senzor pe bloc, aerul din cartier în aplicație.", "Abonament mic, lunar"],
  ];
  seg.forEach(([ic, col, t, d, pret], i) => {
    const x = 0.6 + i * 4.1;
    card(s, x, 1.45, 3.9, 3.2, "Segment " + (i + 1));
    bulina(s, ic, x + 0.25, 1.7, 0.65, col, "Segment " + (i + 1));
    s.addText(t, { x: x + 1.05, y: 1.7, w: 2.75, h: 0.65, fontSize: 18, bold: true, color: C.text1, valign: "middle", margin: 0, isTextBox: true, objectName: "Titlu segment " + (i + 1) });
    s.addText(d, { x: x + 0.25, y: 2.55, w: 3.4, h: 1.2, fontSize: 14, color: C.text1, valign: "top", margin: 0, isTextBox: true, objectName: "Text segment " + (i + 1) });
    s.addText(pret, { x: x + 0.25, y: 3.95, w: 3.4, h: 0.45, fontSize: 15, bold: true, color: col, margin: 0, isTextBox: true, objectName: "Preț segment " + (i + 1) });
  });
  card(s, 0.6, 4.95, 5.95, 1.8, "De ce acum", "E6F3EC");
  s.addText([
    { text: "De ce acum", options: { bold: true, fontSize: 16, breakLine: true } },
    { text: "Directiva (UE) 2024/2881 scade limitele până în 2030 (transpunere până la 11 dec. 2026); Bucureștiul are deja condamnare CJUE pentru PM10 (C-638/18).", options: { fontSize: 14 } },
  ], { x: 0.85, y: 5.05, w: 5.5, h: 1.6, color: C.text1, valign: "top", margin: 0, isTextBox: true, objectName: "Text de ce acum" });
  card(s, 6.75, 4.95, 5.95, 1.8, "Model", C.background2);
  s.addText([
    { text: "Modelul", options: { bold: true, fontSize: 16, breakLine: true } },
    { text: "Aplicația publică e gratuită (aduce încredere și utilizatori); plătesc cei care vor senzorul lor, rapoarte și API. Primul pas: pilot cu 2–3 școli.", options: { fontSize: 14 } },
  ], { x: 7.0, y: 5.05, w: 5.5, h: 1.6, color: C.text1, valign: "top", margin: 0, isTextBox: true, objectName: "Text model" });
  s.addNotes("Nu vindem doar o hartă, vindem date locale de încredere. Clienții care plătesc sunt cei care au nevoie de date pentru un loc anume: școli, primării, asociații. Momentul e bun pentru că limitele legale scad până în 2030.");

  // ---------- 10. Limite și pași ----------
  pres.addSection({ title: "Final" });
  s = pres.addSlide({ masterName: "CONTINUT", sectionTitle: "Final" });
  s.addText("Limite rămase și pașii următori", { placeholder: "title" });
  s.addText("Limita de acum", { x: 0.6, y: 1.35, w: 5.6, h: 0.4, fontSize: 16, bold: true, color: C.accent3, margin: 0, isTextBox: true, objectName: "Antet limite" });
  s.addText("Ce facem", { x: 7.1, y: 1.35, w: 5.6, h: 0.4, fontSize: 16, bold: true, color: C.accent1, margin: 0, isTextBox: true, objectName: "Antet pași" });
  const lp = [
    ["Senzori ieftini, necertificați", "Calibrare automată față de cea mai apropiată stație RNMCA"],
    ["NO₂ și CO vin din model (CAMS)", "Senzori electrochimici pe nodurile de trafic"],
    ["Un singur server, acasă", "Copie în cloud și backup zilnic al bazei de date"],
    ["Open-Meteo e gratuit doar necomercial", "Plan comercial sau date RNMCA pentru varianta plătită"],
    ["Încă fără nod fizic pe stradă", "ESP32 cu LoRaWAN sau NB-IoT, panou solar, carcasă"],
  ];
  lp.forEach(([a, b], i) => {
    const y = 1.85 + i * 0.98;
    card(s, 0.6, y, 5.6, 0.82, "Limită " + (i + 1), "FBEAEA");
    s.addText(a, { x: 0.85, y, w: 5.2, h: 0.82, fontSize: 15, color: C.text1, valign: "middle", margin: 0, isTextBox: true, objectName: "Text limită " + (i + 1) });
    s.addImage({ data: I.arrow, x: 6.47, y: y + 0.26, w: 0.3, h: 0.3, objectName: "Săgeată pas " + (i + 1) });
    card(s, 7.1, y, 5.6, 0.82, "Pas următor " + (i + 1), "E6F3EC");
    s.addText(b, { x: 7.35, y, w: 5.2, h: 0.82, fontSize: 15, color: C.text1, valign: "middle", margin: 0, isTextBox: true, objectName: "Text pas următor " + (i + 1) });
  });
  s.addNotes("Sunt limitele pe care le-am identificat după implementare, fiecare cu soluția ei. Calibrarea față de rețeaua oficială e cel mai important pas pentru încredere.");

  // ---------- 11. Final ----------
  s = pres.addSlide({ masterName: "FINAL", sectionTitle: "Final" });
  s.addText("Mulțumesc!", { x: 0.7, y: 1.9, w: 7, h: 1.2, fontSize: 60, bold: true, color: C.background1, margin: 0, isTextBox: true, objectName: "Mulțumesc" });
  s.addText("Încearcă aplicația live, de pe telefon:", { x: 0.7, y: 3.3, w: 7, h: 0.5, fontSize: 20, color: "B8B8B3", margin: 0, isTextBox: true, objectName: "Invitație" });
  s.addText("vazduh.orioncloud.dev", { x: 0.7, y: 3.85, w: 7, h: 0.7, fontSize: 32, bold: true, color: C.accent1, margin: 0, isTextBox: true, objectName: "Adresa finală" });
  s.addText("Întrebări?", { x: 0.7, y: 5.0, w: 7, h: 0.6, fontSize: 24, color: C.background1, margin: 0, isTextBox: true, objectName: "Întrebări" });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 8.7, y: 1.6, w: 3.6, h: 3.6, rectRadius: 0.15, fill: { color: C.background1 }, line: { type: "none" }, objectName: "Fundal cod QR" });
  s.addImage({ path: path.join(DIR, "qr.png"), x: 8.95, y: 1.85, w: 3.1, h: 3.1, objectName: "Cod QR", altText: "Cod QR spre vazduh.orioncloud.dev" });
  s.addNotes("Las codul QR pe ecran ca profesoara și colegii să deschidă aplicația pe telefon în timpul întrebărilor.");

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("scris", OUT);
})().catch((e) => { console.error(e); process.exit(1); });
