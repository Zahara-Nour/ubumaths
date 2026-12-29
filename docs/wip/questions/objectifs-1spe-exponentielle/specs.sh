#!/bin/bash
# specs.sh <groupe>… : regle les specs de chaque modele, 5 a la fois ; journaux dans $LOGS
D=$(cd "$(dirname "$0")" && pwd); cd "$D/../../../.."
export LOGS=${LOGS:-/tmp/logs-exponentielle}; rm -rf "$LOGS"; mkdir -p "$LOGS"
for g in "$@"; do ls scripts/questions/1spe-objectifs-exponentielle-$g/*.json; done | xargs -P 5 -n 1 "$D/../objectifs-tspe-logarithme/un.sh" | sort -k2
