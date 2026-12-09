#!/usr/bin/env bash
set -euo pipefail
shopt -s globstar nullglob

cd "$(dirname "${BASH_SOURCE[0]}")/.."

echo "=== claude plugin validate . ==="
claude plugin validate .

echo "=== claude plugin validate orquestar ==="
claude plugin validate orquestar

echo "=== check no .claude/skills/ in skills ==="
if grep -rnF '.claude/skills/' orquestar/skills ai-native-sdlc/skills jam-noctura/skills; then
  echo "FAIL: found '.claude/skills/' in skill files" >&2
  exit 1
fi
echo "OK: no '.claude/skills/' found"

jam_tests=(jam-noctura/skills/**/*.test.sh)
if [[ ${#jam_tests[@]} -eq 0 ]]; then
  echo "FAIL: no test files matched jam-noctura/skills/**/*.test.sh" >&2
  exit 1
fi

for t in "${jam_tests[@]}"; do
  echo "=== $t ==="
  bash "$t"
done

echo "=== orquestar/tests/check.sh ==="
sh orquestar/tests/check.sh
