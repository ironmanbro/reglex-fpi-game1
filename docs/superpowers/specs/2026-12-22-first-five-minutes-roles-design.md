# First five minutes and roles (design)

Date: 2026-12-22. Status: awaiting approval.

## Intent and why
The owner wants the whole custody industry to play: Indian and global custodians, DDPs, FPI desks, fund managers, brokers, advisers and learners. Today a new player faces many choices before the first file, the phone layout hides the answers, and few come back (saved rounds, 3 to 22 Dec 2026: 12 rounds, 5 finished, 1 of 8 names on a second day; a tiny sample that may include the owner's own tests).

## Goals
- A new visitor reaches the first question with one tap, with no name needed.
- One game and one link for everyone; an optional role changes the case mix.
- The question and answers are reachable quickly on a phone.
- The owner can tell how many people visit, finish and return.

## Non-goals (each needs its own design later)
- Domestic custody cases (custodian regulations, mutual funds, AIFs, PMS). Next after this.
- Firm-vs-firm league, weekly email, certificates, accounts.
- A new visual theme. The case-file noir look stays.

## Anti-goals
- Publishing any individual's or firm's score.
- Using any custodian's name or logo.
- Breaking rooms, challenge links, saved rounds or existing progress.

## Approaches
| Option | Trade-off |
|---|---|
| **One game with a role choice (chosen)** | Keeps one player pool; cases must be mapped to roles |
| Separate domestic and foreign versions | Focused, but splits a small player base and doubles upkeep |
| Domestic cases first, then launch | Complete, but delays launch behind regulation checking |

## Design

### Home screen
```
REGLEX   The custody regulation game
[ PLAY TODAY'S 5 FILES ]
I work in: Custody/DDP · Global custodian/FPI · Fund/broker/adviser · Just learning
Host a team room · Join a room
> More ways to play
```
- "More ways to play" (closed by default) holds name, length, modes, stakes and open rooms.
- "Continue your round", due reviews and saved files still show when they exist.
- The first-time guide no longer opens by itself; the "How to play" link stays.

### Today's 5
- The daily changes from 10 files to 5: same files for everyone, difficulty 1, 1, 2, 2, 3. It ignores role.
- No name is asked. The round is saved under `Player-XXXX` (random, kept on the device). A name can be added after the round; it is used only for sharing and rooms, not to rename saved rows.
- `?daily=1` links keep working. Challenge stays at 10 files.

### Roles
Optional, remembered on the device, and changeable. It doubles the draw weight of these topics (ref prefix) in Classic and Blitz only:

| Role | Topics |
|---|---|
| Custody/DDP | DDO, DDP, KYC, ONB, CMD, SET |
| Global custodian/FPI | ONB, KYC, SWG, GSF, FEE |
| Fund/broker/adviser | INV, OBL, MON, CMD |
| Just learning | none; starts at Rookie |

This mapping is my proposal. A player with no history starts at Rookie for two files, whatever the role.

### Play screen and end screen
- Phone (390 x 664): tighter header and fact rows, shorter flag hint. Target: the question and first answer are visible without scrolling on most files.
- After an answer: result, why right, why the player's pick was wrong, the quoted rule. Other wrong options fold away. "Next file" stays reachable without scrolling.
- End screen: "Challenge a colleague" and "Play again" lead; copy, share, WhatsApp, image and change name go under "More".
- Lighten the edge shading so text and buttons are not dimmed. Keep the typewriter font for labels and case facts.

### Glossary
About 20 terms (for example FPI, DDP, ODI, KYC, CP code, GS-FPI, SWAGAT-FI) get a tap-to-explain underline on the play screen. Each definition is checked against the cited SEBI text; a term that cannot be checked is left out. Built into `index.html`.

### Measurement and speed
- Saved rounds gain a random device id and the chosen role. This gives return and finish rates per device without names.
- Cloudflare Web Analytics (free, cookieless) counts visits. The owner creates the token in the Cloudflare dashboard; `_headers` must allow its two hosts.
- The privacy line on the home screen says both of these.
- Compress `questions.csv` in transit (628 KB uncompressed today); confirm on the live site.

## Database change (the owner runs it)
`rounds.total` only allows 10, 15, 20 or 25, so a 5-file round is rejected today. A new SQL file allows 5 and adds nullable `player_id` and `role`. `save_round` accepts them as optional values so cached old pages keep saving. It must run before the page is deployed.

## Testing
- Existing Playwright tests stay green, updated where controls move.
- New test: one tap to the first file with no name; 5-file daily; role weighting; phone visibility; glossary; SQL not yet applied does not break play.

## Success (my starting thresholds, not industry benchmarks)
With 30 real players: at least 60% finish a round and 20% play again within a week.

## Left to the builder
Exact spacing, glossary markup and wording, the order of work.
