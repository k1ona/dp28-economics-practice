# Online feedback: set-up (optional)

The app works fully without this. The school's policy allows it (confirmed 11 Dec 2026); it is switched on by default once these steps are done.

What it does: when a student presses **Detailed feedback (online)** on a Paper 1/2/3 written answer, or on an IA *practice* commentary (app-provided articles only), the answer goes to this script, which asks Claude Haiku for feedback against the app's markbands and checklist and returns a level, strengths, 2–3 quoted points and a redraft task. Answer text is not stored. The **Log** tab keeps metadata only.

## Steps (about 20 minutes)

1. Go to script.google.com → **New project**. Name it "DP Econ Practice Feedback".
2. Paste `Code.gs` over the default file. Project Settings → tick "Show appsscript.json", then paste `appsscript.json`.
3. Run **setup** once (accept the permissions). It creates the sheet *DP Econ Practice Feedback* with tabs Students, Log, Settings.
4. Project Settings → **Script properties** → add `ANTHROPIC_API_KEY` = your key from console.anthropic.com. Never paste the key anywhere else.
5. In the sheet, **Settings** tab: set `feedback.siteUrl` to the app's published address (ending in `/`).
6. **Students** tab: one row per student. `studentId` S01, S02, …; `initials` (e.g. Timur T.); `level` HL or SL; `active` TRUE; type a 4–8 digit PIN in the last column. Run **hashNewPins** (it also runs hourly); the typed PINs are replaced by hashes. Give each student their ID and PIN privately.
7. Run **testFeedback** and check the log shows sensible feedback.
8. **Deploy → New deployment → Web app**: Execute as *Me*, Who has access *Anyone*. Copy the `/exec` address.
9. Send the `/exec` address to Claude to put in `config.json` (`feedbackEndpoint`) and republish the app.
10. `feedback.enabled` is TRUE by default. Set it to FALSE in Settings at any time to pause.

## Cost and limits (Settings tab)

- Model `claude-haiku-5-5` at effort `low`. One request is roughly 2,000–4,000 input tokens and a few hundred output tokens. At the listed price of $0.10 / $0.50 per million tokens that is well under one US cent per request. [Estimate; check the Log token columns after the first week.]
- `limit.perStudentPerHour` 5, `limit.perStudentPerDay` 15, `limit.perDay` 150 for the whole class.
- Wrong PINs: 10 an hour per student, then that ID is locked for an hour.

## Not included, on purpose

- No grades and no tracking of results. The Log has no answer text.
- No feedback on real IA drafts: the script only accepts the app's practice article IDs.
