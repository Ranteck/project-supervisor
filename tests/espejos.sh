#!/usr/bin/env bash
set -euo pipefail

fail() {
    printf 'falla %s\n' "$*" >&2
    exit 1
}

root=$(cd -- "$(dirname -- "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
export GIT_ALLOW_PROTOCOL=file GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null
export ESPEJOS_URL_BASE="$tmp/mirrors"
export GIT_AUTHOR_NAME="Mirror Test" GIT_AUTHOR_EMAIL="mirror-test@example.invalid"
export GIT_COMMITTER_NAME="$GIT_AUTHOR_NAME" GIT_COMMITTER_EMAIL="$GIT_AUTHOR_EMAIL"
unset MIRROR_TOKEN

git clone --quiet --no-local "$root" "$tmp/clone"
cd "$tmp/clone"
mkdir -p scripts
cp "$root/espejos.txt" .
cp "$root/scripts/espejos" scripts/

declare -A mirrors initial
while read -r folder repo; do
    [[ -z $folder || $folder == \#* ]] && continue
    mirror="$ESPEJOS_URL_BASE/$repo.git"
    mkdir -p "$(dirname "$mirror")"
    git init --quiet --bare "$mirror"
    initial[$folder]=$(git subtree split --quiet --prefix="$folder" HEAD)
    git push --quiet "$mirror" "${initial[$folder]}:refs/heads/main"
    mirrors[$folder]=$mirror
done < espejos.txt

mirror_main() {
    git --git-dir="${mirrors[$1]}" rev-parse refs/heads/main
}

change_folder() {
    printf '%s\n' "$2" >> "$1/mirror-test.txt"
    git add "$1/mirror-test.txt"
    git commit --quiet -m "$2"
}

expect_statuses() {
    local failed=${1:-} folder status
    [[ $(wc -l < "$tmp/stdout") -eq ${#mirrors[@]} ]] || fail 'cantidad de resultados'
    for folder in "${!mirrors[@]}"; do
        status=ok
        [[ $folder != "$failed" ]] || status=falla
        grep -q "^$folder $status ." "$tmp/stdout" || fail "resultado esperado para $folder: $status"
    done
}

run_mirrors() {
    local expected=$1 actual=0
    scripts/espejos "$2" > "$tmp/stdout" 2> "$tmp/stderr" || actual=$?
    if [[ $expected == ok && $actual -ne 0 || $expected == falla && $actual -eq 0 ]]; then
        cat "$tmp/stdout" "$tmp/stderr" >&2
        fail "salida inesperada de $2 (código $actual)"
    fi
}

run_mirrors ok --verificar
expect_statuses
printf 'ok espejos iguales\n'

change_folder jam-noctura 'Change jam-noctura in the monorepo'
run_mirrors ok --verificar
expect_statuses
MIRROR_TOKEN=token-de-prueba run_mirrors ok --publicar
expect_statuses
updated=$(mirror_main jam-noctura)
[[ $updated != "${initial[jam-noctura]}" ]] || fail 'jam-noctura no avanzó'
git merge-base --is-ancestor "${initial[jam-noctura]}" "$updated"
[[ $updated == "$(git subtree split --quiet --prefix=jam-noctura HEAD)" ]] || fail 'split distinto'
printf 'ok avance rápido\n'
if grep -Fq token-de-prueba "$tmp/stdout" "$tmp/stderr" .git/config; then
    fail 'token expuesto'
fi
printf 'ok token ausente en stdout, stderr y .git/config\n'

base=${initial[orquestar]}
own=$(git --git-dir="${mirrors[orquestar]}" commit-tree "$base^{tree}" -p "$base" -m 'Mirror-only commit')
git --git-dir="${mirrors[orquestar]}" update-ref refs/heads/main "$own"
change_folder orquestar 'Change orquestar in the monorepo'
change_folder supervisar 'Change supervisar in the monorepo'
run_mirrors falla --verificar
expect_statuses orquestar
run_mirrors falla --publicar
expect_statuses orquestar
[[ $(mirror_main orquestar) == "$own" ]] || fail 'orquestar perdió su commit'
[[ $(mirror_main supervisar) == "$(git subtree split --quiet --prefix=supervisar HEAD)" ]] ||
    fail 'supervisar no avanzó después del rechazo'
printf 'ok rechazo aislado y continuación\n'

change_folder jam-noctura 'Change jam-noctura before invalid configuration'
printf '%s\n' 'línea mal formada' >> espejos.txt
run_mirrors falla --publicar
[[ ! -s "$tmp/stdout" && $(mirror_main jam-noctura) == "$updated" ]] ||
    fail 'se procesaron espejos con configuración inválida'
printf 'ok configuración inválida sin publicar\n'

cp "$root/espejos.txt" .
sed -i 's|Ranteck/supervisor-orchestrator|Ranteck/jam-noctura|' espejos.txt
declare -A before_dup
for folder in "${!mirrors[@]}"; do
    before_dup[$folder]=$(mirror_main "$folder")
done
run_mirrors falla --publicar
[[ ! -s "$tmp/stdout" ]] || fail 'se procesaron espejos con destino duplicado'
grep -qxF 'espejos.txt:5: destino duplicado' "$tmp/stderr" ||
    fail 'mensaje esperado para destino duplicado'
for folder in "${!mirrors[@]}"; do
    [[ $(mirror_main "$folder") == "${before_dup[$folder]}" ]] ||
        fail "el espejo bare de $folder cambió con destino duplicado"
done
printf 'ok destino duplicado sin publicar\n'
