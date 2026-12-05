#!/usr/bin/env bash
# Usage: tests/e2e/run.sh [local|live]
#   local (default): no database writes; Supabase calls are blocked. This is what CI runs.
#   live: also runs the room and report tests against the real database. Test rows use the
#         name prefix "ZZ"; delete them afterwards (see README).
set -u
cd "$(dirname "$0")"; ROOT=$(cd ../..; pwd); fail=0
python3 -m http.server 8771 -d "$ROOT" >/dev/null 2>&1 & SRV=$!; trap 'kill $SRV' EXIT; sleep 1
run() { echo "== $1"; out=$(timeout 240 node $2 "$1" 2>&1); echo "$out" | tail -n 25; echo "$out" | grep -q "^FAIL\|Error:" && fail=1; }
for t in regress stakes2 trap bt feat2 auth engage; do run $t.js "-r ./nodb.js"; done
if [ "${1:-local}" = live ]; then for t in feat1 room_test room_test2 room_test3 room_test4; do run $t.js ""; done; fi
exit $fail
