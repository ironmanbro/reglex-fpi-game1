# Calmer Play Screen Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make the question screen calmer and easier to take in (case, question and four answers on one screen, one compact status row) and replace ambient motion with short reaction-only animations, keeping the detective theme.

**Architecture:** All changes are inside `index.html` (inline CSS plus template-string renderers). Status rows above the folder are merged into one `.hud` row; the folder and answer area are tightened; animations are added as CSS keyframes gated by `prefers-reduced-motion:no-preference`. New layout and motion behaviour is pinned by one new Playwright test, `tests/e2e/calm.js`.

**Tech Stack:** Vanilla HTML/CSS/JS single file, Playwright e2e tests (`tests/e2e/run.sh`, served by `tests/e2e/serve.py` on port 8771).

**Spec:** `docs/superpowers/specs/2026-12-17-calmer-play-screen-design.md`

## Global Constraints

- Detective/case-file theme stays: manila folder, Cleared/Escalated stamps, case numbers, noir palette (existing CSS variables such as `--amber`, `--moss`, `--blood`).
- No change to scoring, the picker (`drawNext`), questions, rooms logic, Supabase, or `config.js`.
- First screen at 1280x800 shows the folder, the question and all four answers without scrolling; at 390x844 there is no horizontal overflow.
- Every animation: under 0.4s (rank-up and round-end up to 0.8s), reaction to a player action, wrapped in `@media (prefers-reduced-motion:no-preference)`. Nothing loops or runs on its own. Removed: the wrong-answer shake (`@keyframes shake`), the looping crown bob (`@keyframes bob`).
- Blitz timer (`.timer`) stays; it only gets the `low` colour in the last 15 s (already the case); no pulse.
- Keep these selectors working, since existing tests use them: `#go`, `#openBook`, `.sndbtn`, `.strip .seg` (`data-i`), `#toReview`, `.opt`, `.stamp`, `#score`, `#correct`, `#count`, `#ll5050`, `#llTime`, `#oath`.
- Existing e2e suite (`tests/e2e/run.sh local`) must pass after every task.

## Review Focus

- Room play (`S.room`): the `.hud` row must still show the room bar and omit the Rulebook button; answers still lock and wait. Pinned in Task 2.
- Review mode (`S.view` set, `renderLocked`) and "Previous files": tapping a `.strip .seg` still opens read-only review. Pinned in Task 2.
- Phone width (390px) with a long case title and long option text: no horizontal scroll, options still tappable (min height 56px kept). Pinned in Task 3.
- Reduced motion: with `prefers-reduced-motion:reduce` no element on the play screen has a running animation or transition longer than 0s. Pinned in Task 4.
- A player who has never seen the flag hint and one who has: hint shows once, then only the "?" remains; flagging still works. Pinned in Task 3.

---

### Task 1: Layout and motion test (failing first)

**Files:**
- Create: `tests/e2e/calm.js`
- Modify: `tests/e2e/run.sh` (add `run calm.js` after `run fun.js`)

**Interfaces:**
- Produces: `calm.js`, a standalone Playwright script in the style of `tests/e2e/fun.js` (same `BASE`, `ok(name, bool, extra)` helper printing `PASS`/`FAIL`, Supabase route stub). Later tasks add assertions to it and run it with `NODE_PATH=$PWD/node_modules node -r ./preload.js calm.js` from `tests/e2e/`.

- [ ] **Step 1: Run the current suite to record a baseline**

Run: `cd tests/e2e && NODE_PATH=$PWD/../../node_modules ./run.sh local 2>&1 | grep -c "^FAIL"`
Expected: a number; write it in your notes. If it is not 0, list the failing test names so later failures can be told apart from pre-existing ones. (Install first if needed: `npm install --no-save playwright axe-core` at the repo root.)

- [ ] **Step 2: Write `calm.js` with these checks (each is one `ok(...)` line)**
  - helper `startRound(page)`: load `/`, dismiss the guide with `#guide` Skip if visible, fill `#name` with `Test`, click `#go`, wait for `.folder`.
  - at 1280x800: `bottom of the last .opt <= 800` named `four answers fit on the first screen (laptop)`.
  - at 390x844: `document.documentElement.scrollWidth <= 390` named `no horizontal overflow (phone)`.
  - count of elements matching `.rankbar, .combo, .strikes, .flaghint` that are visible above the `.folder` is 0, and `.hud` exists with height under 64px, named `one compact status row`.
  - after clicking the first `.opt`: `.stamp` is visible and `getComputedStyle(folder).animationName` is not `shake`, named `no wrong-answer shake`.
  - with `reducedMotion:'reduce'` context: after answering, every element in `#game` has `animation-name` equal to `none` and `transition-duration` equal to `0s`, named `reduced motion removes all motion`.

- [ ] **Step 3: Run it to verify it fails**

Run: `cd tests/e2e && python3 serve.py 8771 & sleep 1; NODE_PATH=$PWD/../../node_modules node -r ./preload.js calm.js`
Expected: FAIL lines for the layout, status-row and reduced-motion checks (the current screen needs scrolling and has four rows); a pass for no overflow is fine.

- [ ] **Step 4: Commit**

```bash
git add tests/e2e/calm.js tests/e2e/run.sh
git commit -m "Add layout and motion tests for the calmer play screen"
```

### Task 2: One compact status row

**Files:**
- Modify: `index.html` (CSS near lines 84-110 and 409-411; `renderCase` at about line 951; `stripHTML` at about line 945; header CSS at line 46)

**Interfaces:**
- Consumes: `stripHTML(active)`, `comboHTML()`, `sndBtn()`, `roomBarHTML()`, `reviewableCount()`, `RANK`, `PTS` (all existing).
- Produces: `function hudHTML(c: Case): string` returning `<div class="hud">…</div>` and `renderCase` calling it in place of the `.rankbar`, `comboHTML()` and `.strikes` lines. Markup order inside `.hud`: difficulty chevrons plus `RANK[c.d] · PTS[c.d]` text, then (only when active) the combo and strike pips inline, then right-aligned compact buttons `#toReview` (only when `reviewableCount()`), `#openBook` (not in rooms) and `.sndbtn`. The `.strip` stays directly above `.hud` but becomes a 3px-high line (segments stay buttons with a 9px hit area via `padding-block`).

- [ ] **Step 1: Extend `calm.js`**
  - `room play keeps the status row and hides the rulebook`: open a room as host via the existing helper pattern in `tests/e2e/room_test.js` is live-DB only, so instead set `S.room={...}` minimally is brittle; assert it with `hudHTML` directly: `page.evaluate(()=>{S.room={paced:false};const h=hudHTML(CASES[S.cur]);S.room=null;return !h.includes('openBook')})` equals true.
  - `previous files still opens read-only review`: answer file 1, click `#next` (or the existing continue button id used in `tests/e2e/regress.js`), click `.strip .seg[data-i="0"]`, assert `S.view===0`.

- [ ] **Step 2: Run `calm.js`; the two new checks and the status-row check fail**

- [ ] **Step 3: Implement `hudHTML` and the CSS**
  - `.hud{display:flex;align-items:center;gap:12px;flex-wrap:wrap;font-family:var(--f-type);font-size:13px;color:var(--smoke);margin:8px 0 0}`; buttons inside use class `linkbtn` and 44px minimum tap height via padding.
  - Combo and strike markup move into `hudHTML` (same inner HTML as `comboHTML` and the `.strikes` block, but not wrapped in their own rows).
  - `.strip i` and `.strip .seg` visual height 4px.
  - In `renderCase`, remove the separate `.rankbar`, `comboHTML()` and `.strikes` lines.
  - Header on play screen: reduce `h1` size when `S.screen==="play"` via `document.body.dataset.screen=S.screen` set in `render()` and CSS `body[data-screen=play] h1{font-size:28px}` and `body[data-screen=play] .eyebrow{display:none}`.

- [ ] **Step 4: Run the full suite**

Run: `cd tests/e2e && NODE_PATH=$PWD/../../node_modules ./run.sh local`
Expected: no new FAIL versus the baseline; `calm.js` status-row and review checks PASS.

- [ ] **Step 5: Commit**

```bash
git add index.html tests/e2e/calm.js
git commit -m "Merge difficulty, combo, strikes and tools into one compact status row"
```

### Task 3: Tighter folder and answer area

**Files:**
- Modify: `index.html` (`.folder` and `.evidence` CSS around lines 92-104; `.flaghint` line 290; `.q` line 133; `.opt` line 135; `.lifes` line 430; `.oathrow` line 110; `renderCase`)

**Interfaces:**
- Consumes: `lifeHTML()`, existing `[data-fi]` flag handlers, `lsGet`/`lsSet` helpers.
- Produces: localStorage key `cdl-flaghint-seen` (`"1"` once the hint has been shown on a file); `renderCase` prints the full `.flaghint` paragraph only when that key is unset, then sets it; otherwise prints a `<button class="linkbtn qmark" type="button" aria-label="How flagging works" title="Tap a detail to flag it. Flags are your own notes.">?</button>` inside the `.fhead`.

- [ ] **Step 1: Extend `calm.js`**
  - `flag hint shows once, then only a ? remains`: first file shows `.flaghint`; after `localStorage.setItem('cdl-flaghint-seen','1')` and reload plus restart, `.flaghint` count is 0 and `.qmark` count is 1.
  - `flagging still works`: click the first `.fl`, assert `S.flags[S.cur].length===1`.
  - `long text on a phone`: at 390x844 set `CASES[S.cur].title` to a 90-character string and one option to 160 characters, call `renderCase()`, assert `scrollWidth<=390` and last `.opt` height at least 56.

- [ ] **Step 2: Run `calm.js`; new checks and the laptop-fit check fail**

- [ ] **Step 3: Implement**
  - Folder padding 26px to 18px; `padding-bottom:72px` stays only when a stamp is shown (add class `has-stamp` on the article when `stamp!==null`); `.folder h2` margin to `6px 0 10px`; `.evidence` row gap reduced; `.q` font-size 20px, margin-top 14px.
  - `.opt` padding reduced by 4px vertically; keep `min-height:56px` in the phone media query.
  - Lifelines and oath render in one flex row (`.lifes` with the oath button inside it) above `.opts`; remove the `Lifelines` label text, keep `aria-label` on the group.
  - Flag hint behaviour as in Interfaces.
  - Re-measure at 1280x800 with a screenshot (`/tmp/claude-0/s/299175819547/scratchpad/shot2.js` pattern: skip the guide, enter a name, click `#go`); if the fourth answer still crosses 800px on a Detective-level file, reduce `.evidence` font size, not option size.

- [ ] **Step 4: Run the full suite; Expected: no new FAIL versus baseline; laptop-fit PASS on files of all three difficulties** (loop `S.cur` over one case per `d` value in `calm.js`).

- [ ] **Step 5: Commit**

```bash
git add index.html tests/e2e/calm.js
git commit -m "Tighten folder and answers so the whole case fits one screen; show flag hint once"
```

### Task 4: Reaction-only animation

**Files:**
- Modify: `index.html` (CSS lines 115, 130-131, 368-374, 414, 429; `pick` at about line 812; `renderCase`; `render()` score line)

**Interfaces:**
- Consumes: `.stamp` thud (keep), `.rxf`, `#rankup` animations (keep, shorten to at most 0.8s), `S.score`.
- Produces: `function countUp(el: HTMLElement, to: number, ms = 350): void` that animates `el.textContent` from its current integer to `to` with `requestAnimationFrame`, and sets it immediately when `matchMedia("(prefers-reduced-motion:reduce)").matches`; `render()` uses it for `#score` instead of a direct assignment.

- [ ] **Step 1: Extend `calm.js`**
  - `right option glows, wrong option outlines`: after answering, the correct `.opt.right` has a non-`none` `animation-name`, a wrong pick `.opt.wrong` has a non-`none` `animation-name`, and neither is `shake`.
  - `why panel opens with a transition`: `.debrief` computed `animation-name` is not `none` (not under reduced motion).
  - `no looping animation`: no element in the document has `animation-iteration-count` of `infinite` (checks the removed crown bob).
  - `score counts up`: call `countUp(el,500,50)` with a stub element, then after 120ms assert `el.textContent==="500"`; with reduced motion it is `"500"` immediately.

- [ ] **Step 2: Run `calm.js`; new checks fail**

- [ ] **Step 3: Implement (CSS inside `@media (prefers-reduced-motion:no-preference)`)**
  - Remove `@keyframes shake` and its rule; remove `.winner .crown{animation:bob…}` and `@keyframes bob`.
  - `.opt:active:not(:disabled){transform:scale(.985)}` with `transition:transform .1s`.
  - `.opt.right{animation:glow .35s ease-out}` (box-shadow from `rgba(147,184,108,.6)` to `0 0 0 rgba(147,184,108,0)`); `.opt.wrong{animation:ring .3s ease-out}` (outline-offset from 6px to 0 in `--blood`).
  - `.debrief{animation:open .3s ease-out both}` using `from{opacity:0;transform:translateY(8px)}`.
  - `.folder.enter{animation:slidein .3s ease-out}`; `renderCase` adds class `enter` to the folder only when the file number changed since the last render (track `S.lastShown`).
  - `.strip .seg,.strip i{transition:background-color .25s}`; `.combo .pips i{transition:background-color .15s}`; rank-up `#rankup h2` duration stays at most .8s total.
  - Add `@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}` as a last-resort guard.

- [ ] **Step 4: Run the full suite; Expected: no new FAIL versus baseline; all `calm.js` checks PASS**

- [ ] **Step 5: Commit**

```bash
git add index.html tests/e2e/calm.js
git commit -m "Reaction-only animation: answer glow, panel open, slide-in, score count-up; remove shake and bob"
```

### Task 5: Home screen shows the start button first

**Files:**
- Modify: `index.html` (`renderIntro` at about line 871, hero and `.proof` CSS around line 196)

**Interfaces:**
- Consumes: `progressHTML()`, `dueHTML()`, `badgesPanel()`, `sndBtn()` (existing).
- Produces: new order inside `renderIntro`'s `.hero`: `h2`, `p.lede`, the start folder (`article.startfile`, which contains `#name`, length buttons, modes, `#go`, `#hostRoom`, `#joinRoom`), then a `<details class="more"><summary>Your progress and badges</summary>…</details>` holding `progressHTML()`, `dueHTML()`, `badgesPanel()` and the `.proof` list; the guide link, career line and `sndBtn()` row move into one small row under the lede.

- [ ] **Step 1: Extend `calm.js`**
  - `start button is visible without scrolling (laptop)`: on the intro screen at 1280x800, `#go` bounding box bottom is at most 800.
  - `progress and badges are still reachable`: `details.more` exists and opening it reveals `.badges` or the progress panel element (use the class names returned by `badgesPanel()`).

- [ ] **Step 2: Run `calm.js`; start-button check fails**

- [ ] **Step 3: Implement the reorder.** Keep every id and `data-*` attribute unchanged so the wiring code after `renderIntro` and the guide test keep working. If a `data-guide` link ends up inside `details`, keep it outside it.

- [ ] **Step 4: Run the full suite; Expected: no new FAIL versus baseline, `guide.js` and `a11y.js` included**

- [ ] **Step 5: Commit**

```bash
git add index.html tests/e2e/calm.js
git commit -m "Home screen: start the first file without scrolling; fold progress and badges"
```

### Task 6: Visual check and handoff

**Files:**
- Modify: `README.md` (one line under "What it does": calmer play screen; update the layout table only if file paths changed, which they should not)

- [ ] **Step 1: Take screenshots** at 1280x800 and 390x844 of the intro, a question before answering, and the same question after a right and a wrong answer, with a script in `/tmp/claude-0/s/299175819547/scratchpad/` (pattern: `shot2.js`). Look at each image; fix any overlap or clipped text found and re-run the suite.

- [ ] **Step 2: Run `cd tests/e2e && ./run.sh local` once more; Expected: exit code 0 or the same failures as the Task 1 baseline.**

- [ ] **Step 3: Commit and push**

```bash
git add README.md
git commit -m "Document the calmer play screen"
git push -u origin claude/sharp-ptolemy-trchwb
```
