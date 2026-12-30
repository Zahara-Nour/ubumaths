#!/bin/bash
# specs.sh <groupe>… : règle les specs de chaque modèle, 4 à la fois ; journaux dans $LOGS
D=$(cd "$(dirname "$0")" && pwd); cd "$D/../../../.."
export LOGS=${LOGS:-/tmp/logs-tcomp-ajustement}; rm -rf "$LOGS"; mkdir -p "$LOGS"
for g in "$@"; do ls scripts/questions/tcomp-objectifs-ajustement-$g/*.json; done | xargs -P ${JOBS:-4} -n 1 "$D/un.sh" | sort -k2
