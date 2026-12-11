# Rules for college assignments

These are homework tasks I hand in myself. Every deliverable has to look like something a student
wrote in about an hour.

- **Do exactly what the task asks, nothing more.** If it says "pseudocode and flowchart", give
  pseudocode and a flowchart. No complexity analysis, correctness proofs, test tables, traces,
  code implementations or extra diagrams unless the task asks for them.
- **Max 2 pages** unless the task or I say otherwise.
- **Deliverable format is whatever the teacher asks for in that lab** (e.g. an Excel workbook if the
  lab says Excel). When the lab doesn't say, use a PDF.
- **No extra files.** A task folder holds only the deliverable (PDF, PNG, code), no Markdown/README, nothing
  else: no scripts, tests, image exports or zips. Everything else goes in `arhiva/` (see below).
- **Plain student style.** Short explanations, simple formatting. No table of contents, no
  specification tables, no "documentation" structure.
- **Ask before adding anything extra.** One line, before building it, not after.
- Write in the task's language (usually Romanian, with diacritics).
- One folder per subject, named after it (e.g. `inginerie-software/`), one subfolder per task.
- `iubita/` holds my girlfriend's homework, with the same rules and layout inside it (`iubita/<materie>/<task>/`,
  archive in `arhiva/iubita/...`).

## Two chats

- **Cloud chat (from my iPhone)** is the main one. I send it the tasks and files. It solves them, pushes to
  `main` and sends me the deliverables in the chat, ready to upload.
- It can't reach my laptop. When a step has to run on the laptop (an IDE, real measurements, local apps), it does
  everything else first. Then it ends with one ready-to-paste message for the PC chat: the context, the repo
  path, the exact steps, what to push and what to give back. It does this only when it's needed.
- **PC chat (Claude Code running locally on my laptop)** only takes over those handoffs. It runs the steps,
  pushes to `main` and copies the deliverable to my Desktop.
- **Since Dec 2026 the laptop is my personal Windows PC** (the work Mac is gone; nothing college-related runs
  there anymore). The repo is at `~/college/college-work` (`%USERPROFILE%\college\college-work`, the only clone).
  Use `python`, not `python3`. Use Chrome for PDFs (`C:\Program Files\Google\Chrome\Application\chrome.exe`).
  Setup and what changed from the Mac: `instrumente/MIGRARE-WINDOWS.md`. Old Mac-only notes in `arhiva/` (osascript,
  Keychain, `clic`/`trage3`/`rot` Swift helpers, `~/.dotnet/dotnet`) don't apply on Windows.

## Git is the backup: push everything

The container gets wiped, so whatever isn't pushed is lost. At the end of every task (and after every fix),
push everything to `main`, not just the deliverable.

- `arhiva/<materie>/<task>/` holds everything except the deliverable:
  - `context.md`: what the task asked (verbatim if possible), the due date, where the deliverable is and what was
    uploaded, the decisions and my requests along the way, and the status. Keep it short and update it when
    something changes.
  - `materiale/`: every file I sent for the task (lab PDFs, sheets, teacher code, screenshots of the task,
    recordings, zips), exactly as received. Save them here at the start of the task, before working.
  - `sursa/`: working files (generators, HTML/Markdown sources, measurement outputs, old versions).
- If I ask about an old task, read its `arhiva/.../context.md` first.
- The PC chat does the same for anything it produces (e.g. measurement results).
- Only skip what can be recreated and isn't material: `.DS_Store`, Office lock files, virtual envs, `bin/`, `obj/`,
  `__pycache__` (all in `.gitignore`). Files over 100 MB can't go to GitHub: ask me, and note them in `context.md`.


## Moodle (curs.upb.ro/2026), PC only

`instrumente/moodle.py` talks to Moodle through the mobile app API. The token is in the `MOODLE_UPB_TOKEN`
environment variable or in `~/.moodle-upb-token` (outside the repo), never in the repo or in chat.

- `due` lists what's due or overdue and not submitted; `show <assignid>` the task text and accepted file types;
  `files <courseid> [--grep lab]` + `get <url> <file>` download handouts (save them to `arhiva/.../materiale/`);
  `submit <assignid> <file>` shows what it would upload, `--yes` actually submits.
- "Check my Moodle": run `due`, then for each item say what you can do alone and what needs me.
- **Uploading homework is pre-approved (7 Nov 2026):** submit finished work without asking, then tell me what was
  uploaded where. Keep it student level: only what the task asks, with the methods and style from our labs, no
  functions or techniques we haven't been taught.
- A weekly scheduled task (`moodle-weekly-check`, Mondays 08:30) runs `due` and sends a Windows notification.
  Both scheduled tasks' prompts are in `instrumente/claude/scheduled-tasks/`.
- Teams (teachers often post only in each team's General channel): Teams web is signed in inside the Claude app's
  browser pane (teams.cloud.microsoft). `instrumente/teams_sweep.js` clicks through this year's teams and returns
  the General posts (run it with javascript_tool, batches of 6). The `teams-weekly-sweep` task does this Mondays
  08:45. Read-only: never post, and never read Teams' login tokens. If the page asks for sign-in, I sign in myself.
- Token expired: sign me in via UPB Login in the browser pane, then fetch
  `admin/tool/mobile/launch.php?service=moodle_mobile_app&passport=x&urlscheme=moodlemobile&confirmed=1` from the
  signed-in page and decode the `moodlemobile://token=` link (base64, token after `:::`). Write it straight to
  `~/.moodle-upb-token` without printing it.

## Packet Tracer

PT 9.0.1 with the `cisco-pt-mcp` MCP server (`uvx cisco-pt-mcp==0.1.8`) and its PT extension
`instrumente/packet-tracer/cisco-pt-mcp.pts` (Extensions > Packet Tracer MCP opens the bridge window; if it's closed
the bridge disconnects). On SBC-PT boards the MCP can't set IPs or run code: use the device window (Config,
Programming > Run). Programs saved in a .pkt start by themselves when the file is opened: Stop + Clear Outputs on
every board before a timed run. Never save a submitted .pkt.
