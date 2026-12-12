// Randează formulele TeX ($...$ și $$...$$) dintr-un HTML cu KaTeX și tipărește PDF-ul cu Chrome/Edge headless.
// Folosit de arhiva/caf/teme/sursa (CAF_TemaN.html) și arhiva/caf/referate/sursa/genereaza_referate.py.
// Folosire:  set NODE_PATH=<folder cu node_modules\katex>  apoi
//            node instrumente/katex_pdf.js <sursa.html> <iesire.pdf>
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const katex = require('katex');

const [src, outPdf] = process.argv.slice(2);
let html = fs.readFileSync(src, 'utf8');

const render = (tex, display) =>
  katex.renderToString(tex.trim(), { displayMode: display, throwOnError: true, strict: false, output: 'html' });
html = html.replace(/\$\$([\s\S]+?)\$\$/g, (_, t) => render(t, true));
html = html.replace(/\$([^$]+?)\$/g, (_, t) => render(t, false));

const katexDir = path.dirname(require.resolve('katex/dist/katex.min.css'));
const cssHref = 'file:///' + path.join(katexDir, 'katex.min.css').replace(/\\/g, '/');
html = html.replace('<head>', `<head>\n<link rel="stylesheet" href="${cssHref}">`);

// O formulă mai lată decât foaia face ca Chrome/Edge să micșoreze TOATĂ pagina la tipărire.
// Pe ecran pagina are lățimea zonei tipărite (A4 − 2·16 mm); formula prea lată se micșorează doar ea (zoom),
// iar lista lor ajunge în titlul PDF-ului dacă KATEX_RAPORT=1 (ca să fie rupte pe două rânduri în sursă).
const raport = process.env.KATEX_RAPORT === '1';
html = html.replace('</head>', `<style>@media screen { body { width: calc((178mm - 16px) * ${raport ? 0.94 : 1}); } }</style>\n</head>`);
html = html.replace('</body>', `<script>(function () {
  var z = [];
  document.querySelectorAll('.katex-display').forEach(function (d) {
    var k = d.querySelector('.katex'), W = d.clientWidth, w = k.scrollWidth;
    if (w > W + 1) { k.style.zoom = (W / w).toFixed(3); z.push(Math.round(100 * W / w) + '% ' + d.textContent.slice(0, 45)); }
  });
  if (${raport}) {
    var R = document.body.getBoundingClientRect().right + 1, alte = [];
    document.querySelectorAll('body *').forEach(function (e) {
      var r = e.getBoundingClientRect();
      if (r.right > R && !e.querySelector('*:not(span)')) alte.push(e.tagName + '+' + Math.round(r.right - R) + 'px ' + (e.textContent || '').slice(0, 30));
    });
    document.title += ' |ZOOM| ' + z.join(' || ') + ' |LAT| ' + alte.slice(0, 8).join(' || ');
  }
})();</script>\n</body>`);

const tmp = path.resolve(src.replace(/\.html$/, '.randat.html'));
fs.writeFileSync(tmp, html);

const browsers = [
  'C:/Program Files/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
  'C:/Program Files/Microsoft/Edge/Application/msedge.exe',
];
const exe = process.env.CHROME || browsers.find(fs.existsSync);
const profile = path.join(require('os').tmpdir(), 'caf-pdf-profil');
if (fs.existsSync(outPdf)) fs.unlinkSync(outPdf);   // altfel bucla de mai jos ar vedea PDF-ul vechi
execFileSync(exe, ['--headless', '--disable-gpu', '--no-sandbox', '--no-pdf-header-footer',
  `--user-data-dir=${profile}`, '--virtual-time-budget=8000',
  `--print-to-pdf=${path.resolve(outPdf)}`, tmp], { stdio: 'ignore' });
// Edge pe Windows scrie PDF-ul după ce procesul lansat s-a terminat: aștept fișierul
const sleep = ms => Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, ms);
let last = -1;
for (let i = 0; i < 120; i++) {
  sleep(500);
  const size = fs.existsSync(outPdf) ? fs.statSync(outPdf).size : -1;
  if (size > 0 && size === last) break;
  last = size;
}
fs.unlinkSync(tmp);
if (!fs.existsSync(outPdf)) throw new Error('PDF-ul nu a fost scris: ' + outPdf);
console.log('PDF:', path.resolve(outPdf));
