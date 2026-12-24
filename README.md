# Reglex

**Reglex: the custody regulation game**, an adaptive, case-based game on the rules custody desks in India work under: FPI registration and limits, SWAGAT-FI, GS-FPI, and domestic custody.

**Play:** https://reglex.ironmanbro.workers.dev/

## What it does

- **Case files** built from public SEBI and RBI material, covering Chapters II–VI and the Second Schedule of the SEBI (FPI) Regulations 2019, plus SWAGAT-FI, GS-FPI, 44 domestic custody cases, and mutual fund, AIF, PMS, IPO, FDI and FVCI cases.
- **Adaptive difficulty:** a right answer brings a harder case (Easy → Medium → Hard); a wrong answer an easier one. Rounds of 10, 15, 20 or 25.
- **After every answer:** why the right option is right, why each other option is wrong, and **the exact wording of the regulation** behind it.
- **Look back during a round:** revisit earlier answers read-only; answers are locked.
- **End-of-round review:** every question, your answer vs the correct one, filters, copy as text, download as CSV.
- **Calm play screen:** one status row, the case and all four answers on one screen, and only short reaction animations (no looping motion). All motion switches off for reduced-motion settings.
- **Home, pause and save:** the Reglex title goes home from any screen (asks first mid-round). Solo rounds can be saved and continued later on the same device; one saved round at a time, not for rooms. Star any answered file to keep it in Saved files on the home screen and re-read its regulation anytime. "Quiz me on these" replays only your saved files. A solo round is also auto-saved if you close or leave the tab, so you can continue it later.

All entities are fictional. Built only from public SEBI material. Not legal advice.

## Project layout

| Path | What it is |
|---|---|
| `index.html` | The game, noir design (served by GitHub Pages from the repo root) |
| `admin.html`, `manifest.webmanifest`, `sw.js`, `icons/` | Private admin view, installable-app files |
| `supabase/extras.sql` | Name check, problem reports, admin RPCs |
| `og.png` | 1200×630 link preview image for LinkedIn and other sites |
| `designs/classic/index.html` | Previous light "Custody Desk League" design |
| `questions.csv` | The question bank the game reads at load time |
| `config.js` | Public league-table settings (Supabase URL + anon key; database rules allow read + insert only) |
| `question-bank/Question_Bank.xlsx` | Master question bank: edit and review here (status, checks, summary) |
| `supabase/supabase-setup.sql` | Creates the `scores` table and its access rules |
| `designs/noir/index.html` | Early noir prototype (built-in questions only) |
| `tools/` | Scripts that rebuild the workbook and CSV from `tools/data/questions.json`, and extract regulation quotes |
| `tickets.js` | Trade Desk: the rules, and the recipes that make a fresh ticket from each |
| `modes.js`, `modes.css`, `modes-data.js` | The extra ways to learn, and their hand-written content (case references, hidden numbers, rule changes, paths, desk emails) |
| `tests/e2e/`, `.github/workflows/e2e.yml` | Playwright end-to-end tests and CI (`tests/` also holds older reference scripts) |

**Where the right answer sits.** The position of the correct option (A to D) is planned for each round, not left to chance: never the same position three times in a row, no A,B,A,B pattern, no A,B,C staircase, and all four positions used about equally. Daily and room rounds plan it from the same seed, so everyone sees the same order.

## Quick start and roles

- **Play today's 5 files**: one tap, no name needed (saved as `Player-XXXX`). Same five files for everyone that day, difficulty 1, 1, 2, 2, 3. Other modes sit under "More ways to play".
- **Roles** (optional): Custody/DDP, Global custodian/FPI, Fund/broker/adviser, Just learning. In Classic and Blitz the role's topics are drawn twice as often (`ROLE_TOPICS` in `index.html`). A first-time player's first two files are Rookie.
- **Coming back**: the daily set turns over at midnight India time. The first result of each day is kept on the device (`cdl-days`, 14 days) and shown on the start card. "Remind me on weekdays" downloads a calendar file; nothing is sent anywhere.
- **One area**: "Practise one area", or a link such as `?area=CUS` (codes are the keys of `CH`).
- **Products**: seven cards on the home page (FPI, FDI, FVCI, MF, AIF, PMS, IPO), each with its own page and link, such as `?product=mf`. `PRODUCTS` in `index.html` decides which files belong to each; a file can sit in more than one. The first round on a product is five of its easiest files. `cdl-prod` counts finished rounds per product on the device. "Which route?" (`?product=route`) is a mixed round under the seven cards. PMS cases (chapter `PMS`) use the 2026 regulations; `newRules()` labels them "1 April 2027" and drops the label on that day; it does the same for `MF/NET` (1 April 2027) and the commodity files (1 June 2027). PMS files that rest on the July 2025 Master Circular apply today and carry no label.
- **Product head round**: a second button on every product page. It deals only files with a `kind` (`twin`, `close`, `numbers`, `error` or `route`, a column in the question bank) at Detective or Inspector rank, and puts two files on the same rule back to back where it can. The kind is also shown as a line on the file in every other round. The cards are written in `tools/data/ph_*.py` in the short format of `tools/data/cards2.py`; `python3 -I tools/add_cases.py ph_pms` merges one file, and `tools/check_quotes.py` checks its quotes. Refs follow the order of the cards, so once published add new cards only at the end of a file. `tools/data/questions.json` is the master copy: more than 200 older cases were corrected there directly, so don't merge the older case files again, as that would undo the corrections.
- **Glossary**: `GLOSSARY` in `index.html`; every entry has its source. Add a term only with one.
- **Database**: run `supabase/first5.sql` once, before deploying. It allows 5-file rounds and stores an anonymous device id and role.
- **Visits**: put a Cloudflare Web Analytics token in `config.js` (`cfAnalyticsToken`). Empty means no beacon.

## Adding cases and rebuilding

1. Put the cases in `tools/data/<name>.py` (easiest: the plain-text cards in `fpi_more.py`; the format is explained in `cards.py`), then `python3 -I tools/add_cases.py <name>`.
2. Check quotes against the source text: `python3 -I tools/check_quotes.py <name> <folder of .txt files>`.
3. Rebuild: `cd tools && python3 build_question_bank.py`, then from the root `python3 -I tools/sync_fallback.py` and `python3 -I tools/build_learn.py`.

**Watch:** RBI released draft Foreign Exchange Management (Foreign Investment) Rules on 21 July 2026 to replace the 2019 rules. Once they are final, recheck chapters FDI and RTE and the RBI-sourced FVC cases.

`learn/`, `sitemap.xml` and `robots.txt` are generated for search engines; do not edit them by hand. `supabase/stats.sql` (run once, read-only) adds player, return and role counts to `admin.html`.

## How cases are picked and scored

**Picker** (`drawNext` in `index.html`): weighted random draw over cases not yet used in the round. A case's weight is

| Factor | Effect |
|---|---|
| Difficulty fit | 1.0 at the player's current level, 0.35 one step away, 0.08 two steps |
| Topic spacing | topic = first two parts of the ref (e.g. `INV/LIM`); ×0.01 if asked last turn, ×0.08 if within the last 4 |
| Chapter spread | ×0.6 if same chapter as the last case, and ÷(1 + 0.5 × cases already drawn from that chapter) |
| Freshness | ÷(1 + times shown on this browser)^1.5, so unseen cases come first across rounds |
| Revisit | ×(1 + 0.5 × recent misses on the topic, max 2) so missed topics return |

Memory (`cdl-mem`) is kept only in the browser's localStorage. Simulation of 25-case rounds: 0–1 same-topic repeats in a window of four, 21–25 distinct topics, all chapters appear.

**Points:** base 100 / 200 / 300 for Rookie / Detective / Inspector files, plus a streak bonus (+25 per correct answer in a row, max +100) and +25 the first time a topic is cleared on this browser. A wrong answer scores 0 and resets the streak. Difficulty adapts up after a right answer and down after a wrong one.

## Updating questions

1. Edit `question-bank/Question_Bank.xlsx` (Questions sheet). Only `status = live` rows reach players; the `check` column must say OK.
2. File → Save As → **CSV UTF-8** → `questions.csv` (Questions sheet open), replacing the one in the repo root.
3. Commit and push. GitHub Pages republishes in about a minute.

The start screen shows how many live questions loaded and names any skipped rows.

## Sources

- [SEBI (Foreign Portfolio Investors) Regulations, 2019, amended to 7 July 2026](https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1785911821382.pdf)
- [FPI Master Circular, 30 May 2024](https://www.sebi.gov.in/sebi_data/attachdocs/may-2024/1717066343989.pdf). **Read it together with the circulars that changed it**: 5 June 2024 (CIR/2024/76 material changes, CIR/2024/77 selling after expiry), 27 June 2024 (CIR/2024/89 IFSC funds), [17 December 2024 (ODIs)](https://www.sebi.gov.in/sebi_data/attachdocs/dec-2024/1734433925581.pdf), 9 April 2025 (CIR/2025/52, ₹50,000 crore), [10 September 2025 (GS-FPIs)](https://www.sebi.gov.in/sebi_data/attachdocs/sep-2025/1757511993247.pdf), 7 September 2026 (investor groups) and 30 October 2026 (KYC review). On 20 November 2026 SEBI proposed dropping the additional disclosure rules; recheck `INV/DSC`, `INV/EXM`, `INV/RLN` and `INV/ODS` if that becomes final.
- [Commodity derivatives circular, 27 November 2026](https://www.sebi.gov.in/sebi_data/attachdocs/nov-2026/1795778944519.PDF)
- Derivatives limits: 29 May 2025 (CIR/2025/79) and [1 September 2025](https://www.sebi.gov.in/sebi_data/attachdocs/sep-2025/1756745625835.pdf) (CIR/2025/122). They replace the equity limits in Part C para 11 of the Master Circular
- [Currency derivatives, 5 November 2026](https://www.sebi.gov.in/sebi_data/attachdocs/nov-2026/1793872119320.pdf). It replaces the USD 100 million limit in Part C para 13(iv) of the Master Circular with USD 5 million
- SEBI circular HO/24/13/(1)2026-IMD-POD-2/I/25242/2026, 5 November 2026 (net settlement for mutual funds, from 1 April 2027)
- SEBI press releases [PR 3/2026](https://www.sebi.gov.in/sebi_data/attachdocs/jan-2026/1767880097158.pdf) (digital signatures) and [PR 30/2026](https://www.sebi.gov.in/sebi_data/attachdocs/may-2026/1778851040133.pdf) (PAN for FPIs)
- [SEBI (Custodian) Regulations 1996, amended to 8 July 2026](https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1786106014004.pdf)
- [SEBI Guidelines for Custodians, circular HO/19/(1)2025-AFD-FPICELL/I/5928/2026 of 4 March 2026](https://www.sebi.gov.in/sebi_data/attachdocs/mar-2026/1772622419912.pdf)
- [SEBI (Mutual Funds) Regulations 2026](https://www.sebi.gov.in/sebi_data/attachdocs/oct-2026/1792659909505.pdf), Regulation 13
- [SEBI (AIF) Regulations 2012](https://www.sebi.gov.in/sebi_data/attachdocs/oct-2026/1792668513871.pdf), Regulation 20(11) and (11A)
- [SEBI (Portfolio Managers) Regulations 2020](https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1786956716890.pdf), Regulation 26. **By 1 April 2027 move `DOM/PMS/871` to Regulation 19** and recheck chapter PMS against any SEBI circulars, when the [2026 regulations](https://www.sebi.gov.in/sebi_data/attachdocs/oct-2026/1791802492923.pdf) take over.
- Master Circulars: [AIFs, 3 June 2026, updated 5 November 2026](https://taxguru.in/wp-content/uploads/2026/11/sebi-aif-master-circular-updated-november-5-2026-new-accredited-investor.pdf) (copy hosted by TaxGuru), [mutual funds, 20 March 2026](https://www.sebi.gov.in/sebi_data/attachdocs/mar-2026/1774024028162.pdf) and [portfolio managers, 16 July 2025](https://www.sebi.gov.in/sebi_data/attachdocs/jul-2025/1752664428748.pdf). The last one is written under the 2020 regulations: recheck the `PMS/PHD` files that cite it around 1 April 2027
- SEBI circular HO/19/34/14(5)2025-AFD-POD2/I/2703/2026, 16 January 2026 (SWAGAT-FI)
- CDSSF SOP for Registration as SWAGAT-FI, updated 27 May 2026

## Rooms (host a mini competition)

A host opens a room from the start screen and gets a 5-letter code and link. The host chooses the number of files (5, 10, 15, 20), the mode (classic or blitz), pacing (own pace or host-paced) and whether they play too. Players join with a name only, and the host accepts or rejects each one. Everyone gets the same files in the same order. No sign-in.

- **Own pace:** everyone plays at their own speed; a live board shows progress and score.
- **Host-paced:** the host reveals each answer and moves the room on. The reveal shows how many picked each option, who was right and the scoreboard, so the group can discuss before the next file.
- The host can limit a room to chosen regulation chapters (default: all). The page shows how many files the selection holds and blocks a count the selection cannot fill. The database takes at most eight chapter codes, or all of them, so the page refuses anything between. First-clear bonus is off in rooms; the no-peek bonus and the rulebook drawer apply to own-pace rooms only. Room scores do not change career rank.
- **Public or private.** A host can list the room on the home page ("Open rooms", newest flagged "new"). Anyone can ask to join; the host still accepts or rejects each player. Private rooms are never listed. Listed rooms disappear once play starts. Cap: 40 listed rooms.
- **Player streaks.** Tap any name on the board to see that player's current and best streak and a right/wrong tick for each file. Files nobody should see yet stay hidden (host-paced: unrevealed files; own pace: files you have not answered yet) until the room is finished.
- **Winner.** When a room ends, the winner gets a podium, a score count-up and confetti (no animation if the device asks for reduced motion). Ties are decided on most right, then fastest.
- **QR join.** The host lobby shows a QR code for the join link. It uses qrcode-generator 2.0.4 (MIT, Kazuhiko Arase), kept in `vendor/qrcode.min.js` and loaded only when a host lobby opens, so no outside CDN is needed.
- **Motion.** A wrong answer shakes the case folder; shake, stamp and confetti are skipped when the device asks for reduced motion.
- **Trap bonus (solo play).** On cards that carry a `key_fact` (about half the bank), flagging the deciding detail, and at most one other, earns +25 when you then answer correctly. Flagging everything earns nothing. The bonus is not used in rooms. `key_fact` is a column in the question bank (1 to 4, blank for none). It marks which fact decides the case; it is not a regulatory claim.
- **Blitz timer.** Solo blitz can run at 60 s or 45 s a file (rooms stay at 60 s).
- **Stakes (solo play only; none of these apply in rooms).**
  - *Audit strikes:* an optional switch on the start screen. Each wrong call or timeout is a strike and shows a SEBI show-cause notice. The third strike suspends the licence and ends the round, and the report says so.
  - *Certify under oath:* on Inspector files you can double the points for that file. A right call pays double (300 base becomes 600 or more). A wrong call costs up to 300, never below zero, so the round score and career reputation never go negative.
- The room code shows as a tap-to-copy chip on every room screen.
- Backend: `supabase/rooms.sql` (run once in the Supabase SQL editor). Tables are closed to visitors; the page calls functions only (`room_create`, `room_join`, `room_decide`, `room_start`, `room_answer`, `room_reveal`, `room_next`, `room_close`, `room_state`, `room_public_list`, `room_player_log`). The page polls `room_state` every 1.5 seconds. Rooms are deleted after 24 hours.
- Limit: scores are counted in the browser. The server caps points per answer and enforces file order, but a player who reads the public CSV can answer perfectly. Fine for friends, a class or a team; not for prizes.
- Design and plan: `docs/superpowers/specs/2026-12-04-rooms-design.md`, `docs/superpowers/plans/2026-12-04-rooms.md`.

## Extra ways to learn

The home page has three tabs: **Play**, **Learn** and **Progress**.

| Mode | What it does | Direct link |
|---|---|---|
| Trade Desk | Eight tickets a shift: orders, settlements, deadlines and tax, with new names, amounts and dates every time | `?mode=trade` |
| Stamp It | Yes/No files against a 60-second clock; swipe, tap or arrow keys | `?mode=stamp` |
| Redacted | Find the hidden number in a real rule, ten at a time | `?mode=redacted` |
| A Day on the Desk | Three days of eight emails; a wrong reply can come back later that day | `?mode=desk` |
| Learning paths | Three tracks of seven days, five files a day | `?mode=paths` |
| What changed | Recent and upcoming rule changes, with files to practise | `?mode=changes` |
| Numbers wall | Cards for limits, fees and deadlines | `?mode=numbers` |
| Case map | Topics cleared, started and missed on this device | `?mode=map` |

- Rules, explanations and quotes always come from `questions.csv`. Only `modes-data.js` is written by hand.
- **No repeats.** `meet()` in `index.html` records every file dealt in any mode, on that device. `freshest()` deals files nobody has met there first. `holds()` in `modes.js` keeps some files for one mode: 150 for the daily (30 days, same for everyone), the Redacted and desk files, and up to 90 for Stamp It. Rooms, challenges and Review my misses can still bring a file back.
- **Trade Desk** tickets are made by `tickets.js`. Most rules point to a case in `questions.csv`; the tax rules carry their own quotes. After changing it, run `node tests/check_tickets.js`, which works every answer out a second time.
- **Check the tax tickets after every Finance Act.** They were written on 23 December 2026 from: the Income-tax Act, 2025 (sections 2(101), 108, 196, 198, 210, 393) as published in the Gazette on 21 August 2025; the Finance Bill, 2026, whose list of amended sections leaves the rates in 196, 198 and 210 alone; the Taxation and Other Laws (Amendment) Act, 2026 (No. 21 of 2026); NSE circular NSE/FATAX/73524 for STT; and NSE's stamp duty page. The Finance Act, 2026 as passed was not read.
- After changing either file, run `node tests/check_modes.js`. It fails if a case is missing or a hidden number is no longer in its quote. It can't tell whether the wording of a rule change, a wall answer or an email is still right, so reread those when a case changes.
- Stamp It picks its files automatically: a question that starts "Is", "Can", "Must" and so on, with a plain "Yes." or "No." answer and short facts. Conditional answers are left out.
- Stamp It, Redacted and A Day on the Desk keep their scores in the browser. They don't change career rank or send anything to the database. Missed files join "Review my misses".
- After an answer, the deciding fact (`key_fact`) gets a red circle, and the number listed in `modes-data.js` is highlighted in the quote.
- If you change `modes.js`, `tickets.js`, `modes.css` or `modes-data.js`, raise its `?v=` number in both `index.html` and `sw.js`.
- **Look and feel.** Text sizes are 12, 14, 16, 18, 20, 24 and 28px, plus larger headings; nothing goes below 12px. Icons come from `ICON` in `index.html`, not emoji. Never show right or wrong by colour alone. `tests/e2e/looks.js` checks these.

## Practice, streaks, desks and names

- **Practise your weakest chapter**: the progress panel offers a round drawn only from your lowest chapter (needs 3 answers and under 75% right).
- **Day streak**: at least one round on a calendar day (your local time). Stored in `cdl-mem.st`, synced with the account, and shown on the start screen.
- **Host export**: when a room has finished, the host gets two CSV files: results (rank, score, right/wrong per file) and a file summary (percent wrong, most picked wrong option). `room_export` is host-token only and refuses until the room is done.
- **Challenge a friend**: pick the Challenge mode for a fixed set of 10 files (seeded by a random code). The end screen shares a link `?ch=<code>&by=<name>&s=<score>&c=<cleared>`; the friend plays the same ten files and sees whether they beat the score. No database. The score in the link is not verified (it is a friendly challenge, not a league), the name is stripped of markup, and numbers are clamped.
- **Reserved names** (legacy): the server can still refuse a name reserved in the old `reserved_names` table (`claim_name`, `name_reserved`), but nothing in the game creates reservations any more now that sign-in is Clerk. See the sign-in section.
- **Admin page** now shows the card text next to the counts, flags "Key may be wrong" (a wrong option picked more often than the marked answer, from 5 answers) and "Strong distractor" (over half the picks), lets you set each report to open, fixed or dismissed, and downloads a fix list CSV. Flags are prompts to check the cited rule, not proof.

## Reporting, review and install

- **Report a problem**: every case has a button that sends the card reference, a reason and an optional 300-character note to `card_reports` through the `report_card` RPC. Rate-limited and length-checked on the server; no personal information is stored.
- **Name check**: room names go through `_name_ok` on the server (token based, so real names are not caught by accident). Same message for every refusal.
- **Review my misses**: spaced repetition. A missed file comes back after 1 day, then 3, then 7; three right answers in a row clear it. The start screen shows "N files due for review today" with a Review now button. Rounds deal due files first. Per-card results live in `localStorage` (`cdl-mem.cm`), nothing is sent for this.
- **Progress by chapter**: accuracy per chapter on the start screen (`cdl-mem.cs`), with a clear button.
- **Save as image**: the end screen draws a 1080x1080 scorecard on a canvas and shares it (Web Share) or downloads a PNG.
- **Rules as of**: each case shows its `as_of` date in the debrief; the footer links a change log. Edit the list in `index.html` (`#clogbox`) when cases change.
- **Install as an app**: `manifest.webmanifest`, `icons/` and `sw.js` (network first, cache as offline fallback; database calls are never cached). Bump `V` in `sw.js` only if the cache shape changes.
- **Admin page**: `admin.html` (not linked, `noindex`) lists the hardest cards and problem reports. It needs the admin key, which is checked on the server by `admin_hard_cards` and `admin_reports`; only its SHA-256 hash is stored (`admin_keys`). To rotate: run the SQL at the end of `supabase/extras.sql`.

## No accounts

There is no sign-in. Progress (reputation, solved cases, badges, streaks, chapter counts) lives only in this browser's `localStorage`; clearing site data or switching device starts fresh. A short Clerk sign-in with cross-device sync existed earlier and was removed; it is in the git history (merge `clerk-login`).

## First-time guide

New visitors see a five-step "How to play" card once: the job, scoring and bonuses, the Flag and Rulebook tools, ways to play, and what is private. It is skipped for anyone with a saved name, progress or rank, and for room links. Anyone can reopen it from "How to play" on the start screen or in the footer. The point values in the text come from the game's own `PTS` table, so they cannot drift; the other numbers (bonus sizes, review days, blitz seconds) are written in the `STEPS` list near the end of `index.html` and need updating by hand if the rules change. Tested by `tests/e2e/guide.js`.

## Security

Audit of 6 Dec 2026, fixes in `supabase/hardening.sql` and `_headers`:
- `_headers` sets a Content-Security-Policy (inline scripts are allowed because the game is one file; connections are limited to this site and the Supabase project, fonts to Google Fonts), plus `X-Frame-Options: DENY`, `nosniff`, a referrer policy, HSTS and a permissions policy. `wrangler.jsonc` copies it into the deployed folder. The test server (`tests/e2e/serve.py`) sends the same headers, so a CSP break fails `tests/e2e/csp.js`.
- `save_round` validates each answer (ref pattern, pick A to D or T, level 1 to 3, boolean ok, at most 4 keys), caps the size at 4000 bytes and new rounds at 5000 a day.
- `_admin_ok` is no longer callable from the browser; the admin functions still use it internally. The old `scores` table takes no anonymous inserts. `profiles` grants only select, insert and update to signed-in users.
- CI actions are pinned to commit hashes. To update them, look up the new commit for the tag and replace the hash.
- Still to do by hand in the dashboards: Supabase Auth rate limits and code expiry, and an optional Cloudflare rate-limit rule for the public room functions. The unrelated tables in the Supabase project (`applications`, `companies`, `job_*`, `users`) are not Reglex's; they are blocked by row-level security only.

## Tests and CI

`tests/e2e/run.sh local` serves the site and runs the Playwright scripts with all Supabase calls blocked (this is what `.github/workflows/e2e.yml` runs on every push and pull request). `tests/e2e/run.sh live` also runs the room and report tests against the real database. Test rows use the name prefix `ZZ`; delete them afterwards:

```sql
delete from public.rounds where name like 'ZZ%';
delete from public.card_reports where note like 'ZZ%';
with t as (select distinct code from room_players where name like 'ZZ %') delete from rooms where code in (select code from t);
```
`tests/e2e/room_extras.js` (live) also leaves one empty rematch room that has no players, so the query above does not find it. Delete it by code: `delete from rooms where code = '<code>' and not exists (select 1 from room_players p where p.code = rooms.code);`.

## Fallback cases

`index.html` embeds 60 current cases (20 per rank) that only show if `questions.csv` cannot load. After editing `tools/data/questions.json`, refresh them with `python3 -I tools/sync_fallback.py` and commit `index.html`.
