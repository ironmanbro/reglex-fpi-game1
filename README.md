# Reglex · FPI Game

**Reglex: the FPI regulation game** — an adaptive, case-based game on India's foreign portfolio investor (FPI) regulations: Regular FPI, SWAGAT-FI and GS-FPI.

**Play:** https://reglex.ironmanbro.workers.dev/

## What it does

- **Case files** built from public SEBI material, covering Chapters II–VI and the Second Schedule of the SEBI (FPI) Regulations 2019, plus SWAGAT-FI and GS-FPI.
- **Adaptive difficulty:** a right answer brings a harder case (Easy → Medium → Hard); a wrong answer an easier one. Rounds of 10, 15, 20 or 25.
- **After every answer:** why the right option is right, why each other option is wrong, and **the exact wording of the regulation** behind it.
- **Look back during a round:** revisit earlier answers read-only; answers are locked.
- **End-of-round review:** every question, your answer vs the correct one, filters, copy as text, download as CSV.
- **Live league table** (Supabase).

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
| `tests/e2e/`, `.github/workflows/e2e.yml` | Playwright end-to-end tests and CI (`tests/` also holds older reference scripts) |

**Where the right answer sits.** The position of the correct option (A to D) is planned for each round, not left to chance: never the same position three times in a row, no A,B,A,B pattern, no A,B,C staircase, and all four positions used about equally. Daily and room rounds plan it from the same seed, so everyone sees the same order.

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

- SEBI (Foreign Portfolio Investors) Regulations, 2019 (consolidated text, amended to Dec 2023)
- SEBI Operational Guidelines for FPIs, DDPs and EFIs (2019; since folded into the FPI Master Circular of 30 May 2024)
- SEBI circular HO/19/34/14(5)2025-AFD-POD2/I/2703/2026, 16 January 2026 (SWAGAT-FI)
- CDSSF SOP for Registration as SWAGAT-FI, updated 27 May 2026

Questions tagged **Verify** rely on secondary summaries (GS-FPI circulars of Sep 2025 / Sep 2026).

## Rooms (host a mini competition)

A host opens a room from the start screen and gets a 5-letter code and link. The host chooses the number of files (5, 10, 15, 20), the mode (classic or blitz), pacing (own pace or host-paced) and whether they play too. Players join with a name only, and the host accepts or rejects each one. Everyone gets the same files in the same order. No sign-in.

- **Own pace:** everyone plays at their own speed; a live board shows progress and score.
- **Host-paced:** the host reveals each answer and moves the room on. The reveal shows how many picked each option, who was right and the scoreboard, so the group can discuss before the next file.
- The host can limit a room to chosen regulation chapters (default: all). The page shows how many files the selection holds and blocks a count the selection cannot fill. First-clear bonus is off in rooms; the no-peek bonus and the rulebook drawer apply to own-pace rooms only. Room scores do not change career rank.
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

## Player sign-in (optional, Clerk)

Players can sign in with Google or a 6-digit email code through [Clerk](https://clerk.com). Sign-in is optional: the game works fully as a guest, and nothing from Clerk loads until a key is set.

What it does: syncs reputation, solved cases, chapter counts, badges, day streak and the player name between this browser and the account (`user.unsafeMetadata.reglexProgress`, limit 8 KB). Merging never lowers anything: higher reputation, union of solved cases, earliest badge dates. It does **not** sync the spaced-review schedule (too big for the 8 KB limit). Rooms and scores still go through Supabase and need no account.

One-time setup (in the Clerk dashboard, not something the code can do):
1. Create a Clerk application. Under User & authentication, turn on **Email** with the **email code** strategy and the **Google** social connection. Turn **Password**, **Username** and **Phone** off so the modal shows only Google and email. (Live check: the modal then shows "Continue with Google" and an email box.)
2. Optional: allow users to delete their own account (the Account menu then shows Delete account).
3. Copy the **Publishable key** (starts with `pk_test_` or `pk_live_`; it is public by design) and paste it into `CLERK_PUBLISHABLE_KEY` in `index.html`. Never paste a secret key (`sk_`).
4. Check `_headers`: the CSP allows `https://*.clerk.accounts.dev` (Clerk development instances). To see which host your key uses, run `node -e "console.log(Buffer.from('<key after pk_test_>','base64').toString())"`; if it is not under `clerk.accounts.dev` (for example a production custom domain), add that host to `script-src` and `connect-src`.
5. Add the live URL to the allowed origins in Clerk if it asks.

Notes: the page loads Clerk's own scripts from your Frontend API host at run time (core `@clerk/clerk-js@6` and `@clerk/ui@1`, no integrity hash), so Clerk's code runs on the page. Clerk **development** instances are for testing; a production instance needs a domain you own. Reserved room names are no longer enforced on the server (that needed Supabase accounts); the saved name only prefills. The old Supabase `profiles` table and `delete_my_account` function are unused and left in place.

Test without a real account: `tests/e2e/clerk.js` stubs Clerk.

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
