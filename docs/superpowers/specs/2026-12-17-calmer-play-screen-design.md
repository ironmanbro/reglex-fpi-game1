# Calmer play screen (design, short)

Date: 2026-12-17. Status: awaiting approval.

## Intent and why
Players said the game is "too much to take in" and over-animated. The detective theme stays; the clutter around the case goes. Goal: a player sees the case file and all four answers on the first screen, and the explanation after answering is what draws the eye (it is the teaching part).

## Goals
- Case folder + question + four answers fit on one laptop screen (about 800px high) without scrolling, before answering.
- One thin top bar replaces the stacked rows above the folder (file strip, rank/difficulty row, rulebook, sound, combo, strikes).
- Motion only for real events (stamp landing on an answer, rank-up). No background or looping motion; the wrong-answer shake goes.
- Everything else keeps working: rooms, daily, challenge a friend, rulebook drawer, review, league table.

## Non-goals
- No new game modes, no change to scoring, picker, questions or Supabase.
- No switch to a formal/regulator look (rejected by the owner: "doesn't look like a game").

## Anti-goals
- A redesign that breaks the Playwright tests or room play.
- Hiding information players need (why-wrong explanations, quoted regulation).

## Approaches considered
1. A, Noir cleared desk (chosen by owner's delegation; recommended): current dark look, chrome collapsed into one bar. Smallest change, keeps what players know.
2. B, Case board: answers as pinned evidence cards beside the folder. More playful; bigger layout change, awkward on phones.
3. C, Daylight bureau: light paper desk. Easier on the eyes; changes the whole palette and every screen.

## Design (what the player sees)
- Top bar, one row: REGLEX mark, "File 3 of 10", points, and a small menu button holding Rulebook, Sound, and Previous files. The 10-segment progress strip becomes a 3px line under the bar (segments stay tappable for review).
- Difficulty becomes a small label on the folder ("Detective · 200") instead of its own row.
- Combo pips and strike count sit inside the bar, shown only when active.
- The flag-a-detail hint becomes a one-line tooltip on first file only, then a small "?" beside the facts.
- Lifelines, oath and timer (timed mode only, already the case) move into the answers' header line, one row.
- Typewriter font stays for labels; body text uses the serif at a larger size.
- Home screen: hero, rules panel and badges trimmed so "Open the first file" is visible without scrolling.

## Constraints
- Single file `index.html` (about 1740 lines); designs are inline CSS plus template strings (`renderCase`, `folderHTML`, `lifeHTML`, `comboHTML`).
- Must work at 375px wide and respect `prefers-reduced-motion`.
- Existing e2e tests in `tests/e2e/` must pass; update selectors only where markup moves.

## Left to the builder
Exact menu implementation, spacing values, which home-screen blocks to fold away, and test selector updates.
