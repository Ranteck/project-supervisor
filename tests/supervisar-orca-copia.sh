#!/usr/bin/env bash
set -euo pipefail

fail() {
    printf 'falla %s\n' "$*" >&2
    exit 1
}

root=$(cd -- "$(dirname -- "$0")/.." && pwd)
canonical="$root/supervisar/skills/supervisar/scripts"
copy="$root/supervisar-orca/scripts"

for script in estado avisos responder canal canales.py traza genai.py medidas.py agy_uso.py; do
    [[ -f $copy/$script ]] || fail "falta supervisar-orca/scripts/$script"
    cmp -s "$canonical/$script" "$copy/$script" ||
        fail "supervisar-orca/scripts/$script difiere de supervisar/skills/supervisar/scripts/$script"
    printf 'ok %s idéntico\n' "$script"
done
