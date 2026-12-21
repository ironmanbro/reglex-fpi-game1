# Home Button, Pause a Round, Bookmark Files Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Let a single-player round be paused and continued later, let players bookmark files, and give every screen a way home.

**Architecture:** All changes are inside `index.html`. A round's state `S` is snapshotted to one localStorage slot using stable case refs (`c.ref`) instead of `CASES` indexes, and copied back on resume. Bookmarks are a second localStorage list. One shared promise-based dialog helper serves the Home confirm and the replace-saved-round confirm.

**Tech Stack:** Vanilla HTML/CSS/JS single file, Playwright e2e tests (`tests/e2e/run.sh`, server `tests/e2e/serve.py` on port 8771).

**Spec:** `docs/superpowers/specs/2026-12-21-home-and-save-design.md`

## Global Constraints

- No accounts, no server calls, no sync: browser localStorage only (`cdl-saved-round`, `cdl-bookmarks`).
- Save works in classic, blitz, review, daily and challenge modes. Never in rooms (`S.room` set).
- One saved round only. Starting a new round while one is saved must ask first. Never replace silently.
- Resume must restore the exact question state: same option order (`S.perm`), hidden options (`S.hide`), `S.f5`, `S.fT`, `S.ll`, `S.oath`, `S.peeked`, flags, strikes. No re-roll.
- Do not name anything `saveRound` (already exists: it writes the finished round to Supabase, `index.html` about line 681).
- Targets at least 44px; works at 390px wide; motion is reaction-only and off under `prefers-reduced-motion`.
- Existing e2e suite (`tests/e2e/run.sh local`) stays green after every task. Read logs for `TimeoutError`: `run.sh` can miss it.
- Existing selectors keep working: `#go`, `#openBook`, `.sndbtn`, `.strip .seg`, `.opt`, `#next`, `#dueGo`, `[data-wk]`, `.debrief`, `.folder`.

## Review Focus

- A question paused before answering restores the same option order, hidden 50/50 options, oath and flags, with no reshuffle. Pinned in Task 1.
- A round paused after answering (debrief showing) resumes on that debrief, and Next file continues. Pinned in Task 1.
- The question bank changes between save and resume: a missing ref drops the saved round with "That saved round is out of date." and nothing crashes. Pinned in Task 1.
- localStorage unavailable or full: Save says it could not save, the player stays in the round, nothing is lost. Pinned in Task 2.
- Starting a new round with a saved round asks first; Escape or Keep leaves the saved round untouched. Pinned in Task 3. Bookmarked refs missing from the bank are ignored and pruned. Pinned in Task 4.

---

### Task 1: Pause and resume engine

**Files:**
- Modify: `index.html` (new functions next to `begin`, about line 741; constants near `PTS`, about line 534)
- Create: `tests/e2e/save.js` (style of `tests/e2e/calm.js`: `ok(name, bool, extra)`, Supabase route stub, helpers `open(vp)`, `start(p)`, `answer(p, right)`)
- Modify: `tests/e2e/run.sh` (add `run save.js` after `run calm.js;`)

**Interfaces:**
- Produces, all global functions in `index.html`:
  - `const PAUSE_KEY="cdl-saved-round", PAUSE_VER=1`
  - `pauseRound(): boolean` snapshots `S` into `PAUSE_KEY`; returns `false` (and writes nothing) when `S.room`, `S.screen!=="play"`, the round is finished (`S.hist.length>=S.len||S.ended`), or storage throws.
  - `pausedGet(): null | {v:number, at:number, mode:string, len:number, done:number}` where `done` is files answered; returns `null` for missing, unparsable or wrong-version data.
  - `pausedClear(): void`
  - `resumeRound(): "ok" | "stale" | "none"` restores `S` from the slot and clears the slot on `"ok"` and on `"stale"`.
- Snapshot content (stored with refs, not indexes): `mode,len,level,name,score,correct,streak,strikeN,strikesOn,ended,suspended,rid,pos,oath,peeked,picked,perm,hide,f5,fT,ll,chIn,chSeed,chOnly`; `used` and `cur` as refs; `flags` keyed by ref; `hist` entries with `k` replaced by ref; `daily` (`key`, `list` as refs, `perms`); and `leftMs` = `Math.max(1000, S.deadline-Date.now())` when `S.picked===null`.
- On resume: map refs back to `CASES` indexes; set `S.screen="play"`, `S.view=null`, `S.deadline=Date.now()+leftMs`, `S.qStart=Date.now()`, `S.lastShown=null`; call `render()`.

- [ ] **Step 1: Write failing tests in `save.js` (each is one `ok` line)**
  - `round trip keeps score, streak, answers and file`: play 3 files (2 right, 1 wrong), record `S.score,S.streak,S.hist.length,CASES[S.cur].ref`; `pauseRound()` is `true`; `pausedGet().done===3`; reload the page; `resumeRound()` is `"ok"`; the same four values match; `.folder` visible.
  - `unanswered question keeps its option order and 50/50`: on file 4 use `#ll5050`, record `S.perm` and `S.hide`; pause, reload, resume; `S.perm` and `S.hide` deep-equal, `S.f5` true, `S.ll.f===0`.
  - `answered question resumes on its debrief`: answer file 4, pause, reload, resume; `.debrief` visible and `#next` click leads to file 5 (`S.hist.length===4` then `S.used.length===5`).
  - `blitz time left is kept`: `S.mode="blitz"`, `S.deadline=Date.now()+20000`; pause; wait 1500 ms; resume; `Math.abs((S.deadline-Date.now())-20000)<700`.
  - `daily and challenge plans survive`: start with `[data-m=daily]` and again with a challenge URL `/?ch=abcd12&by=Sam&s=500&c=6`; pause, reload, resume; `S.daily.list` refs equal the originals.
  - `stale bank drops the round`: pause, then in the page change one stored ref in `localStorage["cdl-saved-round"]` to `"ZZ/NONE/000"`; `resumeRound()` is `"stale"` and `pausedGet()` is `null`.
  - `no saving in rooms or on the home screen`: set `S.room={}` then `pauseRound()` is `false`; on the intro screen it is `false`.
  - `storage failure returns false`: override `Storage.prototype.setItem` to throw; `pauseRound()` is `false`.

- [ ] **Step 2: Run `save.js`; expected: every check FAIL (functions not defined)**

Run: `cd tests/e2e && python3 serve.py 8771 & sleep 1; node -r ./preload.js save.js`

- [ ] **Step 3: Implement the four functions and constants** as specified above. Use `lsGet`/`lsSet` for storage but check `lsSet` succeeded by reading the key back (they swallow errors). Reuse a `refOf(k)=CASES[k].ref` and `idxOf(ref)=CASES.findIndex(c=>c.ref===ref)` pair; `idxOf` returning `-1` for any ref means `"stale"`.

- [ ] **Step 4: Run `save.js` then the full suite; expected: all `save.js` PASS, no new FAIL, no `TimeoutError` in the log**

- [ ] **Step 5: Commit**

```bash
git add index.html tests/e2e/save.js tests/e2e/run.sh
git commit -m "Pause and resume a single-player round (engine)"
```

### Task 2: Home button and confirm dialog

**Files:**
- Modify: `index.html` (header markup about line 463; header CSS about line 46; render dispatch)
- Test: `tests/e2e/save.js`

**Interfaces:**
- Consumes: `pauseRound()`, `roomLeave(msg)`, `render()`.
- Produces:
  - `askDialog(o:{title:string, body:string, choices:{id:string,label:string,primary?:boolean}[], cancelId:string}): Promise<string>` renders a modal (`role="dialog"`, `aria-modal`, focus moves in and is restored, Escape and backdrop resolve `cancelId`, buttons carry `data-choice="<id>"`, min height 44px).
  - `goHome(): void`. Intro screen: scroll to top, nothing else. Finished round (`S.screen==="end"`): go to intro directly. Single-player round in progress: `askDialog` with choices `save`, `leave`, `keep` (cancel is `keep`). Room screens (`S.room` set): choices `leave`, `keep`; `leave` calls `roomLeave("")`.
  - `save`: if `pauseRound()` is true, go to intro; otherwise show `Could not save on this device. Your round is still open.` inside the dialog area (`#dlgErr`) and stay in the round.
  - The header title becomes `<h1><button type="button" id="homeBtn" class="homebtn" aria-label="Home">Reg<span>lex</span></button></h1>`; `.homebtn` visually identical to today's `h1` text (reset button styles, 44px tap height).

- [ ] **Step 1: Write failing tests**
  - `title is a Home button on the play screen`: `#homeBtn` visible during a round.
  - `Keep playing leaves the round untouched`: click `#homeBtn`, `[data-choice=keep]`; `S.screen==="play"` and `S.hist.length` unchanged.
  - `Escape keeps playing`: click `#homeBtn`, press Escape; still `play`.
  - `Leave without saving goes home and writes nothing`: choice `leave`; `S.screen==="intro"`, `pausedGet()===null`.
  - `Save and go home stores the round`: choice `save`; `S.screen==="intro"`, `pausedGet().done` equals files answered.
  - `save failure keeps you in the round`: throwing `setItem`; choice `save`; `#dlgErr` visible, `S.screen==="play"`.
  - `finished round goes home without a dialog`: finish a round of 10 by answering all; click `#homeBtn`; no `[role=dialog]` visible and `S.screen==="intro"`.
  - `Home on the intro screen does nothing visible`: no dialog.
  - `dialog fits a 390px phone`: `scrollWidth<=390` and every `[data-choice]` height at least 44.

- [ ] **Step 2: Run `save.js`; expected: the new checks FAIL**
- [ ] **Step 3: Implement `askDialog`, `goHome`, the header button and its handler (bind once after `start()`; the header is static HTML)**
- [ ] **Step 4: Run `save.js` and the full suite; expected: green, including `a11y.js` and `guide.js`**
- [ ] **Step 5: Commit** `git add index.html tests/e2e/save.js && git commit -m "Home button with save/leave/keep dialog"`

### Task 3: Continue card and replace-confirm

**Files:**
- Modify: `index.html` (`renderIntro` about line 889; `begin` about line 741; wiring near `$("go").onclick` about line 936)
- Test: `tests/e2e/save.js`

**Interfaces:**
- Consumes: `pausedGet()`, `resumeRound()`, `pausedClear()`, `askDialog`.
- Produces: `continueHTML(): string` returning `""` when nothing is saved, else `<section class="resume">` with text `Continue your round: file <done+1> of <len> · <mode label>`, a primary button `#resumeGo` ("Continue") and a quiet `#resumeDrop` ("Discard"). Placed in `renderIntro` directly above the start folder. `begin(ch)` asks first when `pausedGet()` is non-null: `askDialog` choices `replace` and `keep` (cancel `keep`); on `replace` it calls `pausedClear()` and continues the normal start; on `keep` it returns without starting.
- `#resumeGo` calls `resumeRound()`; on `"stale"` it shows `That saved round is out of date.` in `#nameErr` and re-renders the intro.

- [ ] **Step 1: Write failing tests**
  - `Continue card shows after saving`: pause at file 4 of 10, go home; `.resume` text contains `file 4 of 10`... (done is 3, so shows 4) and `#resumeGo` is visible and its bottom is at most 800 at 1280x800.
  - `Continue brings the round back`: click `#resumeGo`; `S.screen==="play"` and `S.hist.length===3`; `pausedGet()===null`.
  - `Discard clears the saved round`: `#resumeDrop` then `.resume` count 0.
  - `new round asks before replacing`: with a saved round click `#go`; dialog visible; choice `keep` leaves `pausedGet()` non-null and `S.screen==="intro"`.
  - `Escape also keeps the saved round`.
  - `Replace starts a fresh round and clears the slot`.
  - `stale saved round shows the message`: corrupt one ref, click `#resumeGo`; `#nameErr` contains `out of date`.
  - `fresh player sees no card and the start button stays on screen` (existing `calm.js` check still passes).

- [ ] **Step 2: Run; expected: new checks FAIL**
- [ ] **Step 3: Implement `continueHTML`, the `begin` guard and the click wiring.** The name check in `begin` runs first, then the replace question.
- [ ] **Step 4: Run `save.js`, `calm.js` and the full suite; expected: green**
- [ ] **Step 5: Commit** `git add index.html tests/e2e/save.js && git commit -m "Continue card on home and ask before replacing a saved round"`

### Task 4: Bookmarks

**Files:**
- Modify: `index.html` (`renderCase` debrief area about line 976, `renderLocked` about line 1019, `render` dispatch about line 880, `renderIntro`, CSS)
- Test: `tests/e2e/save.js`

**Interfaces:**
- Consumes: `folderHTML(c, stamp, flags, clickable)`, `notesHTML(c, perm, picked, mineLabel)` (use `perm=[0,1,2,3]`, `picked=-2`, `mineLabel=""`, as `roomRevealHTML` does).
- Produces:
  - `const BM_KEY="cdl-bookmarks"`; `bmList(): {ref:string,at:number}[]` (drops entries whose ref is not in `CASES`, and rewrites storage without them); `bmHas(ref): boolean`; `bmToggle(ref): boolean` returns the new state (true = saved).
  - `starHTML(c): string` returning `<button class="linkbtn bmstar" type="button" data-ref="<ref>" aria-pressed="<bool>">★ Save this file</button>` (label `★ Saved` when saved); shown in the answered debrief and the locked review view, wired so a tap toggles and re-renders in place without moving the scroll position.
  - `bookmarksHTML(): string` returns `""` when empty, else `<section class="savedlist">` with `Saved files (N)` and a list of buttons `[data-study="<ref>"]` (reference, title, chapter). Placed in `renderIntro` below the start folder and the due banner, above `details.more`.
  - `S.screen==="study"` with `S.studyRef`; `renderStudy()` shows the case folder, then `notesHTML`, with buttons `#studyBack` ("Back to home") and `#studyRemove` ("Remove from saved"); removing returns home. `openStudy(ref): void`, `closeStudy(): void`. `goHome()` from the study screen goes straight to intro.

- [ ] **Step 1: Write failing tests**
  - `star appears after answering and toggles`: answer a file; `.bmstar` visible with `aria-pressed=false`; click; `bmHas(ref)` true and button text `Saved`; click again; false.
  - `star also works in locked review`: open review of file 1; star toggles.
  - `saved files list on home`: save two files, go home; `.savedlist` shows `Saved files (2)` and two `[data-study]`.
  - `study view shows answer and regulation`: click a saved file; `.folder` and `.law` visible, read-only (no `.opt` buttons); `#studyBack` returns to intro.
  - `remove deletes it`: `#studyRemove`; `bmList().length` is one less.
  - `bookmarks survive a reload`.
  - `missing refs are ignored and pruned`: write `[{"ref":"ZZ/NONE/000","at":1}]`; reload; `.savedlist` count 0 and the stored array is empty.
  - `no horizontal overflow on a phone` for the list and study view at 390px.
  - `bookmarks work in a room`: not required; ensure the star is omitted in room debriefs (`S.room` set) so the spec's single-player rule holds.

- [ ] **Step 2: Run; expected: new checks FAIL**
- [ ] **Step 3: Implement the helpers, star, list, study screen and dispatch**
- [ ] **Step 4: Run `save.js` and the full suite; expected: green**
- [ ] **Step 5: Commit** `git add index.html tests/e2e/save.js && git commit -m "Bookmark files and study them from home"`

### Task 5: Check, document, push

**Files:**
- Modify: `README.md` (one bullet under "What it does": pause and continue, bookmarks, Home button; single-player only; saved in this browser)

- [ ] **Step 1: Take screenshots at 1280x800 and 390x844** of: the Home dialog, the home screen with a Continue card and two saved files, the study view. Open each image and fix overlaps or clipped text; re-run the suite after any fix.
- [ ] **Step 2: Run `cd tests/e2e && ./run.sh local` and read the whole log; expected: no `FAIL`, no `TimeoutError`**
- [ ] **Step 3: Commit and push**

```bash
git add README.md
git commit -m "Document Home, pause and bookmarks"
git push -u origin claude/sharp-ptolemy-trchwb
```
