#!/bin/bash
# quelques.sh <motif de fichier>… : rejoue les specs de ces modèles seulement, 5 à la fois
D=$(cd "$(dirname "$0")" && pwd); cd "$D/../../../.."
export LOGS=${LOGS:-/tmp/logs-tcomp-continuite}; rm -rf "$LOGS"; mkdir -p "$LOGS"
for g in "$@"; do ls scripts/questions/tcomp-objectifs-continuite-*/$g*.json; done | xargs -P 5 -n 1 "$D/un.sh" | sort -k2
