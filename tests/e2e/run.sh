#!/usr/bin/env bash
# Usage: tests/e2e/run.sh [local|live]
#   local (default): no database writes; Supabase calls are blocked. This is what CI runs.
#   live: also runs the room and report tests against the real database. Test rows use the
#         name prefix "ZZ"; delete them afterwards (see README).
set -u
cd "$(dirname "$0")"; ROOT=$(cd ../..; pwd); fail=0
python3 serve.py 8771 >/dev/null 2>&1 & SRV=$!; trap 'kill $SRV' EXIT; sleep 1
run() { echo "== $1"; out=$(timeout 240 env "${@:2}" node -r ./preload.js "$1" 2>&1); echo "$out" | tail -n 25; echo "$out" | grep -q "^FAIL\|Error:" && fail=1; }
for t in products regress stakes2 trap bt feat2 engage csp; do run $t.js; done; run guide.js SHOW_GUIDE=1; run fun.js; run calm.js; run save.js; run badges.js; run lifelines.js; run extras.js; run reactions.js; run challenge.js; run first5.js; run grow.js; run modes.js; run looks.js; run norepeat.js; node -e "require('axe-core')" 2>/dev/null && run a11y.js
if [ "${1:-local}" = live ]; then for t in feat1 room_test room_test2 room_test3 room_test4 room_extras; do run $t.js LIVE_DB=1; done; fi
exit $fail
