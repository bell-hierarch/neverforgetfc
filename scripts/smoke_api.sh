#!/usr/bin/env bash
# Smoke test for the game API against a local Worker with the SAMPLE seed.
# Run: npm run smoke   (applies migrations and the sample seed locally, starts wrangler dev, checks, stops)
set -euo pipefail
PORT=8799
npx wrangler d1 migrations apply neverforgetfc --local >/dev/null
npx wrangler d1 execute neverforgetfc --local --file scripts/sample_seed.sql >/dev/null
npx wrangler d1 execute neverforgetfc --local --command "DELETE FROM picks" >/dev/null
npx wrangler dev --port "$PORT" >/tmp/nffc-dev.log 2>&1 &
DEV=$!
trap 'kill $DEV 2>/dev/null' EXIT
for _ in $(seq 60); do curl -s "localhost:$PORT/api/day" >/dev/null && break; sleep 1; done

B="http://localhost:$PORT/api"
fail() { echo "FAIL: $1"; exit 1; }
post() { curl -s -X POST "$B/answer" -H 'content-type: application/json' -d "$1"; }

DAY=$(curl -s "$B/day" | node -e 'const d=JSON.parse(require("fs").readFileSync(0));if(d.rounds.length!==11||JSON.stringify(d).match(/answer|prior/))process.exit(1);console.log(d.day)') || fail "/api/day must give 11 questions and no answers"
post "{\"day\":\"$DAY\",\"shirt\":1,\"text\":\"Hans Segers\"}" | grep -q '"points":100' || fail "rare keeper should score 100"
post "{\"day\":\"$DAY\",\"shirt\":1,\"text\":\"southal\"}" | grep -q '"name":"Neville Southall"' || fail "typo'd bare surname should match"
post "{\"day\":\"$DAY\",\"shirt\":1,\"text\":\"Alan Shearer\"}" | grep -q '"wrong-question"' || fail "a real player who doesn't fit should say so"
post "{\"day\":\"$DAY\",\"shirt\":1,\"text\":\"Nobody Atall\"}" | grep -q '"miss"' || fail "an unknown name should miss"
post "{\"day\":\"$DAY\",\"shirt\":1,\"text\":\"Hans Segers\",\"used\":[12]}" | grep -q '"used"' || fail "a player already in the XI should be refused"
post "{\"day\":\"1999-01-01\",\"shirt\":1,\"text\":\"Hans Segers\"}" | grep -q 'over' || fail "an old day should be refused"
echo "pass: game API smoke test"
