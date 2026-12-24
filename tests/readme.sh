#!/usr/bin/env bash
# Verifies root README.md (all 8 skills, 6 folders, and 6 mirror repos) and folder README mirror notices.
# Exits non-zero if any check fails.

set -u

cd "$(dirname "$0")/.." || exit 1

fails=0

fail() {
  printf 'FAIL: %s\n' "$1" >&2
  fails=$((fails + 1))
}

root_readme="README.md"
if [ ! -f "$root_readme" ]; then
  fail "missing $root_readme"
else
  skills=(
    "supervisar"
    "repartir"
    "orquestar"
    "handoff-clear"
    "ai-native-sdlc"
    "turno-noche"
    "apagado-seguro"
    "despertador-limite"
  )
  for skill in "${skills[@]}"; do
    grep -qF "$skill" "$root_readme" || fail "$root_readme does not name skill '$skill'"
  done

  folders=(
    "supervisar/"
    "orquestar/"
    "handoff-clear/"
    "ai-native-sdlc/"
    "jam-noctura/"
    "supervisar-orca/"
  )
  for folder in "${folders[@]}"; do
    grep -qF "$folder" "$root_readme" || fail "$root_readme does not name folder '$folder'"
  done

  if grep -qF "*(pending)*" "$root_readme"; then
    fail "$root_readme still marks entries as pending"
  fi

  mirrors=(
    "Ranteck/claude-orquestador"
    "Ranteck/ai-native-sdlc"
    "Ranteck/jam-noctura"
    "Ranteck/supervisor-orchestrator"
    "Ranteck/handoff-clear"
    "Ranteck/supervisar-orca"
  )
  for mirror in "${mirrors[@]}"; do
    grep -qF "$mirror" "$root_readme" || fail "$root_readme does not name mirror '$mirror'"
  done
fi

folder_readmes=(
  "supervisar/README.md"
  "orquestar/README.md"
  "handoff-clear/README.md"
  "ai-native-sdlc/README.md"
  "jam-noctura/README.md"
  "supervisar-orca/README.md"
)
link="https://github.com/Ranteck/project-supervisor"
for readme in "${folder_readmes[@]}"; do
  if [ ! -f "$readme" ]; then
    fail "missing $readme"
  else
    grep -qF "$link" "$readme" || fail "$readme does not link to $link"
  fi
done

if [ "$fails" -gt 0 ]; then
  printf '%d check(s) failed\n' "$fails" >&2
  exit 1
fi

printf 'OK: root README and 6 folder READMEs verified\n'
