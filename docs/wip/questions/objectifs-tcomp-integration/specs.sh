#!/bin/bash
# specs.sh : règle les specs des quatre modèles, 4 à la fois ; journaux dans $LOGS
D=$(cd "$(dirname "$0")" && pwd); cd "$D/../../../.."
export LOGS=${LOGS:-/tmp/logs-tcomp-integration}; rm -rf "$LOGS"; mkdir -p "$LOGS"
ls scripts/questions/tcomp-objectifs-integration/*.json | xargs -P 4 -n 1 "$D/un.sh" | sort -k2
