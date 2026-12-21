# Home button, pause a round, bookmark files (design, short)

Date: 2026-12-21. Status: awaiting approval.

## Intent and why
Today a player cannot leave a round except by refreshing, which throws the round away, and there is no way to keep a file to study later. Owner asked for: a way back to the home screen from anywhere, a way to pause a round and continue later, and bookmarks for files. Saving is for single-player modes only.

## Goals
- A "Home" control on every screen (the REGLEX title becomes a button).
- Mid-round, Home asks: **Save and go home**, **Leave without saving**, **Keep playing**.
- Pause and continue: a saved round restores exactly: file, option order, answers so far, score, streak, lifelines (incl. any 50/50 already used on this file), flags, strikes, oath, rulebook-peek state, Blitz time left.
- Home shows a "Continue your round: file 4 of 10" card when a saved round exists.
- Bookmarks: a "Save this file" star after answering and when reviewing. Home lists saved files (reference, title, chapter). Tapping one opens a read-only study view (case folder, answer, why, regulation quote) with a remove button.
- Works in classic, Blitz, review-my-misses, file of the day and challenge-a-friend. Not in rooms (hosting, joining, playing).

## Non-goals
- No accounts, no server storage, no sync between devices (browser-only, same as progress today).
- No autosave on every answer (possible later).
- No "practise my saved files" round (possible later).
- More than one saved round.

## Anti-goals
- Saving or resuming must never let a player re-roll or re-see a different question order, or skip points.
- Never replace a saved round silently: starting a new round while one is saved asks first.
- Rooms never save; leaving a room asks for confirmation and uses the existing leave path.

## Approaches considered
1. **Snapshot of round state in localStorage (chosen).** Save the round's own fields plus the list of case references; restore by copying back. Simple, exact, no new services.
2. Replay from seed and answers. Rejected: the picker is weighted random driven by round state, so replay is fragile and would drift when the bank changes.
3. Server-side save (Supabase). Rejected: sign-in was removed, there are no accounts to attach it to, and it would send player data off the device.

## Design
- Storage keys: `cdl-saved-round` (one JSON snapshot with a version number and save time) and `cdl-bookmarks` (array of `{ref, at}`).
- Case identity is the stable `c.ref`. On resume, every ref must still exist in the current bank; if not, the saved round is dropped with the message "That saved round is out of date."
- Blitz: the timer is paused while saved; remaining milliseconds are stored and restored.
- Daily: a saved daily resumes and counts for the day it was started (my call).
- If localStorage is unavailable or full, Save shows "Could not save here" and offers Leave without saving; nothing breaks.
- Home confirm dialog uses the existing dialog styling, is keyboard accessible (Escape = Keep playing) and tap-friendly on phones.
- Motion: reaction-only, as in the calm-screen design.

## Constraints
- Single file `index.html`; keep the e2e suite green; add `tests/e2e/save.js` for save/resume/bookmark/home behaviour.
- Works at 390px wide; all targets at least 44px.

## Left to the builder
Exact dialog markup, snapshot field list (derive from the round state `S` and what `render*` reads), study-view layout, star icon and wording.
