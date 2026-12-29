#!/bin/bash
# specs.sh <groupe>… : règle les specs de chaque modèle, 5 à la fois ; journaux dans $LOGS.
# FILTRE='O15a|O17' : ne rejoue que ces modèles (les journaux des autres restent).
D=$(cd "$(dirname "$0")" && pwd); cd "$D/../../../.."
export LOGS=${LOGS:-/tmp/logs-trigo1}; [ -z "$FILTRE" ] && rm -f "$LOGS"/*.log; mkdir -p "$LOGS"
for g in "$@"; do ls scripts/questions/1spe-objectifs-trigonometrie-$g/*.json; done | grep -E "${FILTRE:-.}" | xargs -P 5 -n 1 "$D/un.sh" | sort -k2
