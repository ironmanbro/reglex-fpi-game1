# Reglex Rooms: host a mini competition

Status: draft for approval. Date: 2026-12-04.

## Intent

A host opens a room, shares a 5-letter code or link, approves who may join, and everyone plays the same files for points. Built for friends, classes and teams who want a small contest. No login anywhere.

## Goals

- Host sets up in one screen: number of files, mode, pacing, whether the host plays.
- Players join by code or link with a name only. Host accepts or rejects each one.
- Everyone gets the same files in the same order.
- Live scoreboard during the round; final board after.
- Host-paced option: host moves the room one file at a time, so the group can discuss after each answer.

## Non-goals

- Choosing individual topics below chapter level. (Added 2026-12-04: the host can choose regulation chapters; see `room_create` `p_chapters`.)
- Accounts, passwords, email, saved room history, prizes.
- Cheat-proof scoring (see Approaches).
- Replacing solo modes. Solo play is untouched.

## Anti-goals

- A room that needs a sign-in or app install.
- A page that reads database tables directly with the public key.
- A host button that anyone but the host can press.

## Host settings (all chosen when the room is made)

| Setting | Values | Default |
|---|---|---|
| Files | 5, 10, 15, 20 | 10 |
| Mode | classic, blitz (60 s per file) | classic |
| Pacing | self-paced, host-paced | self-paced |
| Host plays | yes / no | yes |
| Approve players | always on (host accepts or rejects each) | n/a |

## Flow

1. Host picks settings, gets code (5 letters, no vowels or look-alikes) and a share link `/?room=CODE`.
2. Player opens link or types code, enters a name. Status "waiting for host".
3. Host sees pending list, taps Accept or Reject. Rejected player sees a plain message. Accepted player sees the lobby.
4. Host taps Start. Room becomes live.
5. Self-paced: each player moves at their own speed. Board updates as files finish. Room ends when all accepted players finish, or host taps Close.
6. Host-paced: see below.
7. Final board shown to everyone. Room data kept 24 hours, then removed.

## Host-paced rounds

Per file the room moves through three phases, all driven by the host:

1. **Question**: everyone sees the same file and answers. Each player's pick locks when made. Host sees "7 of 9 answered". Blitz mode adds the 60 s timer; at 0 unanswered players count as timed out.
2. **Reveal**: opens when all accepted players have answered, the timer ends, or the host taps Reveal. Everyone sees the correct option, the rulebook explanation and quotes, plus for this file:
   - how many picked each option,
   - which players were right or wrong (names),
   - points each player earned on this file,
   - the live scoreboard with rank changes.
3. **Next**: host taps Next file. Last file leads to the final board.

Players cannot see others' picks during Question phase. Rulebook drawer is off in host-paced rooms (it would end the discussion's fairness); available in self-paced rooms.

## Scoring in rooms (my calls)

- Base 100/200/300 by file rank + streak bonus (max 100). Same as solo.
- Blitz speed bonus kept (up to 50) in blitz rooms.
- No "first clear of a topic" bonus (it depends on one player's saved memory, unfair in a room).
- No "no-peek" bonus in host-paced rooms (drawer is off); kept in self-paced.
- Ties broken by correct count, then total answer time.
- Room scores do not feed the solo career rank or `rounds` table.

## Files and fairness

- File list is generated in the browser from a seed stored on the room (the code), using the same seeded random method as daily mode, over the live bank. Host's browser and players' browsers must produce the same list, so the room stores the bank size and a bank hash; a mismatch shows "reload the page".
- Rank mix follows the daily plan scaled to the chosen count.
- Option order is seeded per file so all players see the same order.

## Architecture

Supabase project `ehhljhueboqwyyxjstpa`, no login. Tables are never read directly by the page: row-level security denies all anon access, and the page calls RPC functions (the way `save_round` works now).

Tables: `rooms` (code, host_token_hash, settings, status, cur_index, phase, created_at, closes_at), `room_players` (room code, player id, name, status pending/accepted/rejected, joined_at), `room_answers` (room code, player id, file index, pick, ms, points).

RPCs (security definer, with input limits and name length caps):

- `room_create(settings)` returns code and host token (shown once, kept in the host's localStorage; only its hash is stored).
- `room_join(code, name)` returns player id and token.
- `room_decide(code, host_token, player_id, accept)`
- `room_start`, `room_reveal`, `room_next`, `room_close` (all need host token).
- `room_answer(code, player_token, index, pick, ms)`: one answer per player per file; rejected unless the room is live and, in host-paced, the file is the current one in Question phase. Points are bounded by file rank (base + streak + speed caps) so a faked client cannot post more than 525 per correct answer, and cannot answer ahead.
- `room_state(code, token)`: returns settings, status, phase, players, board, and (after reveal only) pick counts per option for the current file.

Live updates: Supabase Realtime broadcast on channel `room:CODE` carries only "something changed", and clients then call `room_state`. A 4 s poll runs as fallback if the socket drops. This avoids exposing table changes through Realtime.

Limits: max 30 accepted players per room, name 1 to 20 characters, name profanity not filtered (host can reject), max 3 open rooms per host token, rooms auto-close after 3 hours idle, rows deleted after 24 hours (cleanup runs on room creation; no scheduled job needed).

## UI additions (in `index.html`, same visual style)

- Intro: new "Host a room" and "Join a room" buttons below Mode.
- Host create screen (settings above), host lobby (code, link, pending list with Accept/Reject, accepted list, Start).
- Player join screen, waiting screen, rejected screen.
- In-room play view reusing the existing case card; adds a top strip with room code, file x of N, and a mini board.
- Host-paced: host control bar (Reveal, Next file, Close); reveal panel (option counts, who got it, points, board).
- Final board plus share text in the existing 🟩/🟥 grid style.
- Mobile-safe at 360 px and up.

## Approaches considered

| | A. Realtime, browser scores (chosen) | B. Polling only | C. Server holds answers and scores |
|---|---|---|---|
| Trade-off | Live feel, light build; scores can be faked within the per-answer cap | Slower, more requests | Cheat-proof, but moves the answer key off the public CSV and rewrites scoring on the server |

A chosen by the user. Step up to C if prizes or real stakes appear.

## Constraints

- Free tier only. No new paid service.
- Static site on Cloudflare Workers; only `index.html`, `questions.csv`, `config.js`, `og.png` are deployed.
- Another Supabase project (`india-capital-tracker`) must not be touched.
- No model identifiers in repo files.

## Honest limits

- A player with dev tools can read the right answer from `questions.csv` and answer perfectly. Cap stops inflated points, not perfect play. In host-paced rooms discussion happens in person, which limits it in practice.
- Realtime plus polling can lag a few seconds on poor networks.
- Rooms do not survive a host losing the token (clearing browser data). Mitigation: the host token is also shown once as a short recovery code.

## Left to the builder

SQL for tables, RLS and RPC functions; exact copy and layout; code alphabet; cleanup method; test plan (two to four Playwright contexts: host plus players on desktop and phone profile; save paths against the live DB using a throwaway room code, then delete rows).

## Build plan outline

1. SQL migration (tables, RLS deny-all, RPCs) with SQL tests.
2. Client: room module (join, state, realtime and poll, answer, host actions).
3. UI screens and in-room play, self-paced first, then host-paced.
4. Playwright multi-browser test on a local server; then live test after deploy; delete test rows.
5. README section and "Rooms" note in the About footer.

## Addendum 2026-12-05: public rooms, player log, winner show

- `rooms.is_public` (default false). `room_public_list()` returns up to 12 lobby rooms active in the last 45 minutes; at most 40 public lobby rooms exist. Host approval of each player is unchanged, so listing does not bypass the host.
- `room_player_log(...)` returns one player's per-file right/wrong. Leak guard: host-paced live rooms show files before the current one plus the current one after reveal; own-pace live rooms show only files the viewer has answered; finished rooms show everything; a non-playing host sees everything.
- Winner podium and confetti are client-side only and skipped under `prefers-reduced-motion`.
- Known limits: names and host names are not filtered and appear publicly on the home page for public rooms; scores are still computed in the browser.
