# Tema 027: pregătire pentru prezentare (9 dec 2026)

## Ordinea prezentării (5–7 minute)
1. Ce cere tema, câte o propoziție pe materie (APD1, IS, RC).
2. APD: ideea, codul (Producator, Consumator, bucla din SortareParalela), rularea, tabelul, de ce S ≈ 1,5.
3. IS: schema fluxului, pseudocodul unui nivel, diagrama de stări a consumatorului.
4. RC: topologia, protocolul (DATA/JOIN/LEAVE/ACK/END), rularea în Packet Tracer, cele două evenimente, trimiterile per eșantion.

## Demo
- APD pe Mac: `cd ~/college/college-work/apd/proiect-027/MergeSortCoada && ~/.dotnet/dotnet run -c Release`
  (~20 s; cifrele ies puțin diferite de cele din PDF, e normal).
- RC: deschide `apd/proiect-027/RC/Tema027_RC_FileMitita_Traian.pkt`, pornește B, C, D, E la ~8 s unul după altul,
  apoi A (ca în rularea din raport). C pleacă la 45 s după pornirea lui și E intră la 15 s după pornirea lui, deci:
  C trebuie pornit cu 5–45 s înainte de A, iar E cu cel mult 15 s înainte de A. Altfel evenimentele cad în afara fluxului de 40 s.

## Packet Tracer pas cu pas (RC)
- Packet Tracer 9.0.1, modul Realtime. Fișierul: `~/college/college-work/apd/proiect-027/RC/Tema027_RC_FileMitita_Traian.pkt`.
- Ce arăți: topologia (5 SBC-PT + switch 2960, legături verzi); pe o placă, tabul Physical (modulul PT-IOT-NM-1CFE)
  și Config (IP-ul); tabul Programming cu proiectul plăcii (Sursa_A pe A, Membru_B … Membru_E), fișierul main.py.
- Rulare: pe fiecare placă, Programming → main.py → Run; ordinea B, C, D, E la ~8 s, apoi A. Ieșirea apare în consola de jos.
  La A urmărești: JOIN-urile, „trimiteri: 4” de la n = 16, „LEAVE de la 192.168.1.3 … 46”, „trimiteri: 3” după, rezumatul final (266).
- Programele nu se opresc singure (rămân într-o buclă la final): înainte de o rulare nouă dai Stop pe toate plăcile.
- Dacă nu merge live, arăți capturile din raportul RC (fig. 1–7), care sunt din rularea bună.

## Cifre de știut
- B = 512, K = 4 consumatori, p = 5 (1 producător + 4), capacități 1/8/64, n = 1.000.000 și 4.000.000, MacBook Air M2 (8 nuclee logice).
- S ≈ 1,40–1,45 (1M) și 1,50–1,53 (4M); E ≈ 0,3; C ≈ 3,3–3,6 × Ts.
- n = 1M: 1954 blocuri, 11 niveluri de interclasare (w = 512 … 524.288), 977 de perechi pe primul nivel, 1 pe ultimul.
  n = 4M: 13 niveluri. Fiecare nivel pornește 5 threaduri noi.
- RC: A_s = 10, T = 4 s, fs = 2 eșantioane/s (8 pe perioadă), 80 de eșantioane (40 s), UDP port 5000, 192.168.1.1–.5/24, switch 2960.
  JOIN E: următorul la A = 16 = primul primit de E. LEAVE C: următorul = 46, ultimul primit de C = 45. Trimiteri 0, 2, 3, 4, 3; total 266.

## Întrebări probabile
- De ce S doar ~1,5 la p = 5? Sortarea blocurilor e secvențială (cum cere enunțul): ~9 din ~20 de niveluri (45% din muncă).
  După Amdahl, cu 4 consumatori, maximul ar fi ~1/(0,45 + 0,55/4) ≈ 1,7. În plus, pe ultimele niveluri sunt 1–2 perechi,
  deci lucrează un consumator, iar threadurile se creează din nou la fiecare nivel.
- De ce E ≈ 0,3? Producătorul e numărat în p, dar doar pune descrieri mici în coadă și apoi stă; consumatorii așteaptă la final.
- Ce face capacitatea? Cu 1, producătorul se blochează după fiecare Add până ia cineva perechea (puțin mai lent).
  8 și 64 sunt aproape la fel: o pereche are 3 întregi, se produce mult mai repede decât se interclasează.
- De ce nu e nevoie de lock? Consumatorii doar citesc din sursă și scriu în intervale disjuncte din destinație;
  BlockingCollection e sigură pentru mai multe threaduri.
- La ce folosește CompleteAdding? Fără el, GetConsumingEnumerable nu se termină niciodată: consumatorii ar aștepta la infinit, iar Join s-ar bloca.
- De ce Join înainte de nivelul următor? Nivelul următor citește rezultatul acestui nivel (barieră între niveluri).
- De ce copiezi intervalul fără pereche înainte de swap? Altfel, după schimbarea vectorilor, acea bucată ar avea date vechi în noua sursă.
- Duplicate? `a[i] <= a[j]` ia din stânga la egalitate (sortare stabilă); am verificat cu valori în [0, 100) și față de Array.Sort.
- Ce ai îmbunătăți? Threaduri refolosite (nu create la fiecare nivel), blocuri sortate și ele în paralel, mai mulți consumatori pe primele niveluri.
- Starea consumatorului: Așteaptă (coadă goală) → Interclasează (a luat o pereche) → înapoi la Așteaptă; Terminat când coada e închisă și goală.
- RC: de ce unicast, nu broadcast? Așa cere tema (distribuție la nivel de aplicație); de aceea traficul lui A crește liniar cu numărul de membri (3 → 4 → 3).
- RC: UDP nu garantează livrarea. JOIN/LEAVE se repetă la 1 s până vine ACK; un JOIN dublat nu adaugă de două ori (`if ip not in membri`), dar se confirmă din nou.
  DATA nu se retransmite: e un semnal în timp real, un eșantion întârziat nu mai folosește.
- RC: cum nu se oprește generarea? Bucla din main() generează și trimite; cererile sunt tratate în callback-ul onUDPReceive,
  iar A trimite către o copie a listei (`list(membri)`), ca lista să nu se schimbe în timpul trimiterii.
- RC: de ce B primește primul eșantionul 1 și D eșantionul 2? n = 0 a plecat înainte ca A să proceseze vreun JOIN (0 trimiteri), iar JOIN-ul lui D a ajuns puțin mai târziu.
- RC: de ce modulul PT-IOT-NM-1CFE? SBC-PT din Packet Tracer 9 are doar Wireless și Bluetooth; modulul îi dă un port FastEthernet pentru switch.
- RC: fs față de semnal: f = 1/T = 0,25 Hz, fs = 2 Hz > 2f (Nyquist), 8 eșantioane pe perioadă.

## Lămuriri (8 dec) și cum aș optimiza
- Un bon `Pereche(st, mij, dr)` = două bucăți vecine deja sortate: [st, mij) și [mij, dr) (pe nivelul 1, câte 512 numere), nu două numere.
- Consumatorii nu își împart bonurile pe sferturi: fiecare ia următorul bon din coadă când e liber; încep cât timp producătorul încă scrie.
- Un singur vector destinație, comun; fiecare bon scrie în [st, dr), bucăți care nu se suprapun, deci fără lock.
- Threadul principal (Main) ≠ producătorul: pornește 1 producător + 4 consumatori pe fiecare nivel, face Join pe toți, copiază bucata fără pereche, inversează sursa/destinația. Coadă nouă și CompleteAdding la fiecare nivel.
- Sursa/destinația: interclasarea nu se poate face pe loc, deci se citește dintr-un vector și se scrie în altul; la nivelul următor se citește din cel scris (se inversează doar referințele, nu se copiază un milion de numere).
- Optimizări, în ordinea câștigului: (1) și sortarea blocurilor pe bonuri (45% din muncă devine paralelă); (2) ultimele lipituri mari tăiate în 4 lipituri independente (căutare binară), ca să lucreze toți consumatorii; (3) threaduri refolosite în loc de 5 noi pe nivel (55 în total), cu barieră; (4) producătorul să ia și el bonuri după CompleteAdding (E mai bun); (5) de testat B și K (B = 4096 a dat S ≈ 1,25–1,35). Nu ajută: capacitatea cozii. Limită: lățimea de bandă a memoriei.

