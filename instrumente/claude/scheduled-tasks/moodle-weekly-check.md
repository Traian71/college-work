---
name: moodle-weekly-check
description: Every Monday morning, list Moodle (curs.upb.ro) assignments due or overdue that aren't submitted, and notify Traian.
---

Weekly Moodle check for Traian's college work (UPB, curs.upb.ro/2026). This is READ-ONLY: never submit, upload, delete or change anything on Moodle, and don't edit files in the repo.

1. Run: `python ~/college/college-work/instrumente/moodle.py due --days 14 --past 30`
   It lists assignments that are due in the next 14 days or overdue (last 30 days) and are NOT submitted yet (status new/draft), plus other calendar deadlines (quizzes etc.). The Moodle token is read by the script from the MOODLE_UPB_TOKEN environment variable (or ~/.moodle-upb-token); never print it. If the script fails with an auth error (invalidtoken / accessexception), say the Moodle token expired and that Traian should ask Claude to renew it (sign-in via UPB Login in the browser pane, launch.php with confirmed=1, as in CLAUDE.md), then stop.
2. For each item, look in `~/college/college-work/arhiva/` for a matching task folder (`arhiva/<subject>/<task>/context.md`) to see whether work on it already exists, and note it.
3. Show a Windows notification with the count and the nearest deadline, e.g.:
   `powershell -NoProfile -Command "Add-Type -AssemblyName System.Windows.Forms; $n=New-Object System.Windows.Forms.NotifyIcon; $n.Icon=[System.Drawing.SystemIcons]::Information; $n.Visible=$true; $n.ShowBalloonTip(10000,'Moodle','3 teme de predat; prima: IOM lab 3, dum 15 nov','Info'); Start-Sleep 10; $n.Dispose()"`
   If nothing is due, notify "Moodle: nimic de predat în următoarele 2 săptămâni".
4. Finish with a short summary in English, nearest deadline first: course, assignment name, due date (mark OVERDUE ones), assignid, whether work already exists in the repo, and what Claude would need to do it (e.g. "download lab 3 handout from course 5323 and solve", or "needs Traian: runs on the Mac / needs measurements"). Skip items that are clearly optional bonuses only if their deadline passed more than 7 days ago; otherwise list them marked "bonus".