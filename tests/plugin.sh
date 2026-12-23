#!/usr/bin/env bash
set -euo pipefail
shopt -s globstar nullglob

cd "$(dirname "${BASH_SOURCE[0]}")/.."

echo "=== claude plugin validate . ==="
claude plugin validate .

echo "=== claude plugin validate orquestar ==="
claude plugin validate orquestar

echo "=== claude plugin validate supervisar ==="
claude plugin validate supervisar

echo "=== claude plugin validate handoff-clear ==="
claude plugin validate handoff-clear

echo "=== check no bare .claude/skills/ in skills ==="
if bad_refs=$(grep -rnF '.claude/skills/' orquestar/skills ai-native-sdlc/skills jam-noctura/skills supervisar/skills handoff-clear/skills | grep -vF '${CLAUDE_PLUGIN_ROOT}'); then
  printf '%s\n' "$bad_refs" >&2
  echo "FAIL: found '.claude/skills/' without '\${CLAUDE_PLUGIN_ROOT}' on the same line" >&2
  exit 1
fi
echo "OK: no bare '.claude/skills/' found"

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

echo "=== handoff-clear/tests/test_contexto.sh ==="
bash handoff-clear/tests/test_contexto.sh

echo "=== handoff-clear/tests ==="
python3 -m unittest discover -s handoff-clear/tests

echo "=== supervisar/tests ==="
python3 -m unittest discover -s supervisar/tests
