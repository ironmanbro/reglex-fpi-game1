# New ways to learn (design and plan)

Date: 2026-12-23. Status: approved by the owner in conversation, all five phases.

## Why
Every existing mode is the same four-option question with a different timer or case list. New ways to play should bring custody professionals back and help new joiners learn.

## Goals
| Phase | What ships |
|---|---|
| 1 Clean-up | Home page with Play, Learn and Progress tabs; no split words on phones; Learn pages match the game; no empty gaps after an answer |
| 2 Stamp It | 60-second Yes/No swipe mode; red circle on the deciding fact |
| 3 Numbers | Redacted, the numbers wall, highlighter on the key words of a quote |
| 4 Keep learning | What changed, case map, three 7-day learning paths |
| 5 A Day on the Desk | Three story days; early calls come back later the same day |

## Non-goals
Door Rush, Build the Chain, Boss Audit, public scores, looping or background motion, any new regulatory claim.

## Rules for the content
- Every new screen points at live cases by reference. The rule, explanation and quote always come from the bank, so correcting a case corrects every mode.
- `modes-data.js` holds the only new writing. `tests/check_modes.js` fails if a reference is missing, a number is not in its quote, or an answer disagrees with the case.
- Stamp It uses only answers that are a plain "Yes." or "No.". Conditional answers are left out. Yes and No are drawn equally often, because the bank leans about 3 to 1 towards No.
- Stamp It, Redacted and A Day on the Desk keep their own best scores and never change career rank. Files missed there join "Review my misses".

## Approaches
| Option | Trade-off |
|---|---|
| **Separate `modes.js`, `modes-data.js`, `modes.css` (chosen)** | Keeps `index.html` from growing by half; three more files to deploy and cache |
| Everything inside `index.html` | One file, but already 280 KB and hard to review |
| A framework rewrite | Cleaner parts, but risks rooms, saved rounds and 20 test scripts |

## Motion
Only in reply to something the player did, under 0.5 s, off under `prefers-reduced-motion`.

## Checks
Full local suite, `tests/check_modes.js`, `tests/e2e/modes.js`, axe on each new screen, 390 px and 1280 px screenshots.
