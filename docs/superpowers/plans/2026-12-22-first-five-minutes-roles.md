# First Five Minutes and Roles Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** One tap to the first question, an optional role, a usable phone screen, and a way to measure return visits.

**Architecture:** All UI stays in `index.html` (inline CSS and template strings), following the existing pattern. One new SQL file extends `save_round`. New behaviour is proven by one new Playwright script, `tests/e2e/first5.js`.

**Tech Stack:** Plain HTML/JS, Supabase (Postgres RPC), Playwright.

**Spec:** `docs/superpowers/specs/2026-12-22-first-five-minutes-roles-design.md`

## Global Constraints

- Daily is 5 files, difficulty `[1,1,2,2,3]`, the same for everyone, and ignores role. Challenge stays at 10.
- No name is needed to play; anonymous name is `Player-XXXX` and is never written to `cdl-name`.
- Roles: `custody`, `global`, `fund`, `learn`, or none. Labels: `Custody/DDP`, `Global custodian/FPI`, `Fund/broker/adviser`, `Just learning`.
- Rooms, challenge links, `?daily=1`, saved rounds and existing progress keep working.
- No individual or firm score is published; no custodian name or logo.
- No new third-party code except the Cloudflare Web Analytics beacon.
- Works at 390px wide; tap targets at least 44px; all motion off under `prefers-reduced-motion`.

## Review Focus

1. Tap "Play today's 5 files" before `questions.csv` has loaded: it must wait, never deal from the 60 fallback cases (Task 2).
2. `localStorage` blocked: one tap still starts a round (Task 2).
3. Database SQL not yet run: play continues and the save is retried the old way (Task 1).
4. A saved round exists and the player taps the big button: the existing replace dialog appears (Task 2).
5. A paused Rookie warm-up resumes as a warm-up (Task 3).

## Test conventions

`tests/e2e/first5.js` follows `calm.js`: `ok(name, value, extra)` prints `PASS`/`FAIL`, and contexts route `**/rest/v1/**`. Add it to the list in `tests/e2e/run.sh`. Single run:

```bash
cd tests/e2e && (python3 serve.py 8771 >/dev/null 2>&1 & echo $! > /tmp/srv.pid; sleep 1; node -r ./preload.js first5.js; kill $(cat /tmp/srv.pid))
```

Full run: `tests/e2e/run.sh local`, expected exit 0 with no `FAIL`. Where controls move (into "More ways to play" or the end screen "More"), update the old scripts to open that `<details>` first; do not remove assertions. Each commit ends with the session attribution lines.

---

### Task 1: Device id, role and 5-file saving

**Files:** Create `supabase/first5.sql`, `tests/e2e/first5.js`; Modify `index.html` (`saveRound`), `tests/e2e/run.sh`.

**Interfaces:** Produces `playerId(): string` (uuid, stored in `cdl-pid`, kept in memory if storage fails), `roleGet(): ""|"custody"|"global"|"fund"|"learn"` (key `cdl-role`).

- [ ] **Step 1:** Test `save sends player and role`: set `cdl-role=custody`, capture the `save_round` body after one answer; assert `p_player` matches a uuid and `p_role==="custody"`. Test `old database falls back`: the route returns 404 when the body has `p_player`; assert a second request without `p_player` and `p_role`.
- [ ] **Step 2:** Run `first5.js`; expect both FAIL.
- [ ] **Step 3:** `supabase/first5.sql`: replace the `total` check with `(5,10,15,20,25)`; add nullable `player_id uuid`, `role text check (role in ('custody','global','fund','learn'))`; **drop** the 8-argument `save_round` and create it again from the body in `supabase/hardening.sql` plus `p_player uuid default null, p_role text default null`; redo revoke and grant. Old cached pages then still resolve. Add the two columns to `rounds_report`.
- [ ] **Step 4:** Implement the two functions and the 404 retry in `saveRound`.
- [ ] **Step 5:** Run `first5.js`; expect PASS. Commit `Save device id and role; allow 5-file rounds`.

### Task 2: One-tap start and the new home screen

**Files:** Modify `index.html` (`renderIntro`, `begin`, `dailyPlan`, guide auto-open, `STEPS` text), `tests/e2e/first5.js`, `guide.js` and scripts that use moved controls.

**Interfaces:** Consumes `playerId()`, `roleGet()`. Produces `anonName(): string` (`"Player-"` + first 4 hex of the id, upper case), `quickStart(): Promise<void>`; DOM `#quick`, `#roles button[data-role]`, `details#ways`.

- [ ] **Step 1:** Tests:
  - `one tap starts`: fresh visitor, `#guide` hidden after 1.5s, click `#quick` → `.folder` visible, `S.daily.list.length===5`, levels `[1,1,2,2,3]`, `S.name` matches `/^Player-[0-9A-F]{4}$/`, `localStorage['cdl-name']` is null.
  - `waits for the bank`: delay `questions.csv` 2s, click at once → every `CASES[k].ref` in the list is in the CSV and `BANK.source==="questions.csv"`.
  - `storage blocked`: `Storage.prototype.getItem/setItem` throw → `.folder` still appears.
  - `saved round asks`: with a saved round, click `#quick` → dialog "Replace your saved round?".
  - `quick button on first screen`: at 390×664 its bottom ≤ 664.
  - `ways closed by default`, and `#name`, `.mode`, `.len`, `.tog` are inside `#ways`.
- [ ] **Step 2:** Run; expect FAIL.
- [ ] **Step 3:** Home order: headline, continue card, `#quick` ("Play today's 5 files", with today's best if any), "I work in" `#roles` (tapping the selected one clears it), `#hostRoom` `#joinRoom`, due and saved files, `details#ways` (summary "More ways to play": name, length, modes, stakes, `#go`, open rooms), progress. `#ways` is open when a challenge link or a non-daily `?` mode needs it, and stays open across re-renders once opened. `begin()` uses `anonName()` when the name is empty. `quickStart` awaits `BANK.ready`, sets mode `daily`, calls `begin()`, and leaves `cdl-mode` unchanged. `dailyPlan` uses `[1,1,2,2,3]`. Remove the guide's automatic open; keep its links. Change "10 files" daily copy to 5.
- [ ] **Step 4:** In `guide.js`, replace the auto-open assertions with `new visitor is not interrupted`, opening it from `.hero [data-guide]` for the rest. Update other scripts for the moved controls and 5-file daily.
- [ ] **Step 5:** Full run passes. Commit `One-tap daily five and simpler home screen`.

### Task 3: Roles and a gentle start

**Files:** Modify `index.html` (`weightOf`, `drawNext`, `begin`, `pauseRound`, `resumeRound`), `tests/e2e/first5.js`.

**Interfaces:** Consumes `roleGet()`. Produces `ROLE_TOPICS={custody:["DDO","DDP","KYC","ONB","CMD","SET"],global:["ONB","KYC","SWG","GSF","FEE"],fund:["INV","OBL","MON","CMD"],learn:[]}`, state `S.warm: boolean`.

- [ ] **Step 1:** Tests:
  - `role doubles weight`: for one `KYC` case, `weightOf` with role `custody` is 2× that with none, in `classic`; equal in `review` and in a room.
  - `daily ignores role`: `dailyPlan().list` is identical across all roles.
  - `new player gets two Rookie files`: 30 fresh classic rounds, answering file 1 right; files 1 and 2 have `d===1`.
  - `learner starts at Rookie`: role `learn`, `S.level===1`.
  - `warm-up survives pause`: save after file 1, resume, answer, next file `d===1`.
- [ ] **Step 2:** Run; expect FAIL.
- [ ] **Step 3:** `S.warm` = classic or blitz, and no `cdl-mem.seen`. While `S.warm` and fewer than 2 files drawn, `weightOf` targets level 1 and `drawNext` only considers `d===1` cases. Add `warm` to the snapshot.
- [ ] **Step 4:** Run `first5.js` and `save.js`; PASS. Commit `Role-weighted case mix and Rookie warm-up`.

### Task 4: Phone play screen and after-answer panel

**Files:** Modify `index.html` (CSS, `notesHTML`, `flagHintText`), `tests/e2e/first5.js`.

**Interfaces:** Produces `details.others` (the other wrong options) and `.nextrow` around `#next`.

- [ ] **Step 1:** Tests at 390×664:
  - `question and first answer visible`: loop all cases as `calm.js` does, hint hidden; `#opt0` bottom ≤ 664 on at least 70% (my threshold).
  - `after a wrong answer`: `.why`, the picked option's reason and `.law` are visible; `details.others` is closed and holds 2 options (3 after a right answer).
  - `next is on screen`: `#next` bottom ≤ 664 without scrolling.
- [ ] **Step 2:** Run; expect FAIL.
- [ ] **Step 3:** Inside `@media (max-width:640px)`: smaller header and meters, tighter `.folder` and `.evidence` rows, shorter hint; `.nextrow{position:sticky;bottom:0}` with a solid background. In `notesHTML` show why-right and the picked reason, then the law, then `<details class="others"><summary>Why the other options fail</summary>`.
- [ ] **Step 4:** Run `first5.js`, `calm.js`, `save.js`; PASS. Commit `Tighter phone layout; fold the other wrong options`.

### Task 5: End screen and readability

**Files:** Modify `index.html` (`renderEnd`, CSS), `tests/e2e/first5.js`, `extras.js`, `feat2.js`, `save.js`.

**Interfaces:** Produces `#challengeBtn`, `details#endmore` (holds `#share #shareNative #shareWa #shareImg` and `#endname`, `#endnameSave`).

- [ ] **Step 1:** Tests: after a solo round only `#challengeBtn` and `#again` are visible buttons in `.report` above a closed `#endmore`; saving `Asha` in `#endname` updates `S.name`, `cdl-name` and `#shareTxt`; the shading layer's z-index is below `.wrap`.
- [ ] **Step 2:** Run; expect FAIL.
- [ ] **Step 3:** `#challengeBtn` ("Challenge a colleague") calls `shareOut(shareText(),"",button)`; `#again` reads "Play again". Replace `#rename` with the inline name field. Room end screens keep their current row. `body::after`: max alpha `.3`, `z-index:0`. Use the serif for `.linkbtn`, `.mode small`, `.flaghint`, `.cite`.
- [ ] **Step 4:** Full run passes. Commit `Simpler end screen; lighter shading`.

### Task 6: Glossary

**Files:** Modify `index.html`; `tests/e2e/first5.js`.

**Interfaces:** Produces `GLOSSARY: Record<string,string>`, `termsHTML(text: string): string` (escaped text with `<button class="term" data-t="…">`), `#termtip` (`role="status"`).

- [ ] **Step 1:** Write definitions, one sentence each, for about 20 terms used in the bank (candidates: FPI, DDP, ODI, KYC, CP code, GS-FPI, SWAGAT-FI, IFSC, NRI, OCI, AIF, BIS, IOSCO, FVCI, PoA, TM, CDSSF). Check each against SEBI text (the regulations, the Master Circular, or the bank's `quote_1`); drop any you cannot check. List the source of each in a comment beside it.
- [ ] **Step 2:** Tests: a question containing `DDP` has `.q .term`; tapping shows the definition in `#termtip`, again hides it, `Escape` hides it; a term found only in the facts appears in `.termline`; no `.term` inside `.fl` or `.opt`; whole words only (`TM` must not match `ATM`); case text containing `<` stays escaped.
- [ ] **Step 3:** Run; FAIL. Implement: underline in the question and why text; fact-only terms in a one-line `.termline` under the question (facts are already flag buttons, so no nesting). Tapping a term never selects an answer.
- [ ] **Step 4:** Run `first5.js` including the Task 4 visibility test, and `a11y.js`; PASS. Commit `Tap-to-explain terms`.

### Task 7: Visit counting, privacy line, compression, docs

**Files:** Modify `index.html`, `config.js`, `_headers`, `README.md`; `tests/e2e/first5.js`.

**Interfaces:** `window.CDL_CONFIG.cfAnalyticsToken: string` (empty by default).

- [ ] **Step 1:** Tests: empty token → no `cloudflareinsights` script; token `test` → one script with `data-cf-beacon` containing `test` and no CSP violation (route the beacon to an empty 200); home text contains `random device ID` and `Cloudflare`.
- [ ] **Step 2:** Run; FAIL.
- [ ] **Step 3:** Inject `https://static.cloudflareinsights.com/beacon.min.js` only when a token exists. CSP: add that host to `script-src` and `https://cloudflareinsights.com` to `connect-src`. Privacy line: "No public scores. Your answers, a random device ID and your role are saved privately to improve the game; Cloudflare counts visits without cookies." Add to `_headers`: `/questions.csv` → `Content-Type: text/plain; charset=utf-8`. README: daily five, roles, `first5.sql`, the token.
- [ ] **Step 4:** Full run passes. Commit `Visit counting, privacy line, compressed question bank`.

## Release (owner steps, in this order)

1. Run `supabase/first5.sql` in the Supabase SQL editor.
2. Create a Cloudflare Web Analytics token and put it in `config.js` (can follow later).
3. Merge to `main`, which deploys.
4. Check compression: `curl -s -o /dev/null -w '%{size_download}' -H 'accept-encoding: gzip' https://reglex.ironmanbro.workers.dev/questions.csv` should be well under 627790.
