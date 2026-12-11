# Mutarea pe laptopul cu Windows (dec 2026)

Laptopul de serviciu (Mac) nu mai are Claude, deci tot ce era doar acolo e acum în repo. Pe Windows,
în primul chat cu Claude Code din folderul repo-ului, spune-i: „Citește instrumente/MIGRARE-WINDOWS.md și
refă setup-ul.” Pașii care cer drepturi de administrator sau parole îi faci tu.

## 1. Programe (le instalezi tu)

- Git: https://git-scm.com/download/win. Apoi setează-ți identitatea personală (nu cea de la serviciu):
  `git config --global user.name "Traian File-Mitita"` și `git config --global user.email <mailul tău personal>`.
- Python 3.12 de pe python.org (bifează „Add python.exe to PATH”). Pe Windows comanda e `python`, nu `python3`.
- uv (pentru MCP-ul de Packet Tracer): `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
- .NET 8 SDK (pentru APD): https://dotnet.microsoft.com/download/dotnet/8.0. Pe Windows `dotnet` e în PATH.
- Google Chrome (PDF-urile se fac cu Chrome headless), VS Code, aplicația Claude (Code tab).
- Cisco Packet Tracer **9.0.1 pentru Windows**, de pe netacad.com (Resources > Download Packet Tracer, cu contul
  tău). Kitul nu e în repo: e peste 100 MB, se descarcă doar cu cont NetAcad, iar cel de Mac nu merge pe Windows.
  Păstrează 9.0.1: fișierele .pkt din teme sunt făcute cu ea.

## 2. Repo-ul

```
git clone https://github.com/Traian71/college-work.git %USERPROFILE%\college\college-work
```

Repo-ul e **public**. Tokenuri, parole și transcrieri de chat nu intră în el.

## 3. Memoria lui Claude

`instrumente/claude/memory/` are fișierele de memorie de pe Mac (MEMORY.md + câte un fișier pe subiect).
Claude le copiază în folderul lui de memorie pentru proiectul ăsta (pe Windows e ceva de forma
`%USERPROFILE%\.claude\projects\C--Users-<user>-college-college-work\memory\`). Contextul fiecărei teme e
oricum în `arhiva/<materie>/<task>/context.md`.

Transcrierile conversațiilor de pe Mac **nu** sunt în repo (repo public, iar una conținea tokenul Moodle).
Sunt în arhiva `claude-transcrieri-mac-dec2026.tar.gz` de pe Desktop-ul Mac-ului, cu tokenul șters.
Copiază-o tu pe un stick sau în cloud-ul personal, dacă o vrei.

## 4. MCP-ul pentru Packet Tracer

1. Serverul:
   `claude mcp add cisco-pt-mcp --scope user -- uvx cisco-pt-mcp==0.1.8`
   (fără internet: `uvx --from instrumente\packet-tracer\cisco_pt_mcp-0.1.8-py3-none-any.whl cisco-pt-mcp`).
2. Extensia din Packet Tracer: Extensions > Scripting > Configure PT Script Modules > Add >
   `instrumente\packet-tracer\cisco-pt-mcp.pts`, apoi repornești Packet Tracer.
3. Când lucrezi: Extensions > Packet Tracer MCP (fereastra trebuie să rămână deschisă).

Pe Mac era instalată o extensie mai veche (`cisco-pt-mcp-vechi-nov2026.pts`, păstrată doar ca arhivă). Cu ea
`getNetwork` dădea eroare (`getPort1 is not a function`), iar `getWorkspaceImage` lipsea. Pe Windows pune-o pe cea
nouă (`cisco-pt-mcp.pts`, de pe GitHub-ul proiectului, licență MIT în `LICENSE-cisco-pt-mcp.txt`).

Ce nu face MCP-ul pe plăcile SBC-PT: nu pune IP-uri și nu rulează codul. Acolo se lucrează din fereastra plăcii
(Config > FastEthernet0, Programming > Run). Programele salvate în .pkt pornesc singure când deschizi fișierul.

Puntea `arhiva/apd/proiect-027/sursa/pt/pt_daemon.py` merge și pe Windows. În schimb `clic.swift`, `trage3.swift`,
`rot.swift` și scripturile `deschide`, `setip`, `proiect` sunt doar pentru Mac. Pe Windows se fac clicurile prin
computer use din aplicația Claude.

## 5. Moodle

Tokenul vechi rămâne pe Mac. Pe Windows ia unul nou, cu pașii din CLAUDE.md (UPB Login în panoul browser,
`launch.php ... confirmed=1`). Claude îl scrie direct în `%USERPROFILE%\.moodle-upb-token` (în afara repo-ului),
fără să-l afișeze. Alternativa: `setx MOODLE_UPB_TOKEN <token>` într-un terminal nou.
`instrumente/moodle.py` caută tokenul, în ordine: variabila `MOODLE_UPB_TOKEN`, fișierul `~/.moodle-upb-token`,
apoi Keychain-ul (doar pe Mac).

Test: `python instrumente\moodle.py whoami`.

## 6. Teams

Te autentifici tu în Teams web (teams.cloud.microsoft) în panoul browser al aplicației Claude. `instrumente/teams_sweep.js`
merge la fel.

## 7. Taskurile programate

Pe Mac erau `moodle-weekly-check` (luni 08:30) și `teams-weekly-sweep` (luni 08:45). Textele lor, adaptate pentru
Windows (python, notificare Windows în loc de osascript), sunt în `instrumente/claude/scheduled-tasks/`.
Claude le recreează cu aceleași nume și ore.

## 8. Fișiere mari

`ia2/evaluator/Evaluator exemplu test1-20261111/expected_train2.npz` are 235 MB, prea mult pentru GitHub.
În repo e arhivat ca `expected_train2.npz.zip`; îl dezarhivezi lângă el.

## 9. Ce era doar pentru Mac

- `osascript` (notificări, salvare Excel ca PDF): pe Windows se face cu PowerShell sau din Excel, prin computer use.
- `~/.dotnet/dotnet`: pe Windows comanda e direct `dotnet`.
- Comenzile din `context.md`-urile vechi, cu căi `/Users/traianfile/...`: înlocuiește-le cu `%USERPROFILE%\...`.
