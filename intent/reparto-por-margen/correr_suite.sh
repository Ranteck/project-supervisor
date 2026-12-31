#!/bin/bash
# Corre supervisar/tests por clase, en paralelo. Uso: correr_suite.sh <carpeta del repo>
cd "$1" || exit 1; D=$(mktemp -d /tmp/rm-suite.XXXX)
for f in supervisar/tests/test_*.py; do m=$(basename $f .py); grep -oP '^class \K\w+(?=\()' $f | while read c; do echo "$m.$c"; done; done > $D/ids
cd supervisar/tests
xargs -P 12 -I{} sh -c 'cd "$1"; PYTHONPATH=supervisar/tests python3 -m unittest {} >"$2/{}.log" 2>&1 || echo "FALLA {}"' _ "$1" "$D" < $D/ids
grep -h "^Ran" $D/*.log | awk '{s+=$2} END {print "tests:",s}'; echo "logs: $D"
