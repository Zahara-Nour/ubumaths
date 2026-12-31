#!/bin/bash
# tour.sh : génère les 13 modèles, règle leurs specs (5 à la fois ; deuxième passe si des messages sont réécrits), contrôle les formules
D=$(cd "$(dirname "$0")" && pwd); cd "$D/../../../.."; export LOGS=/tmp/logs-equa-diff-tcomp
passe() { python3 "$D/gen.py" || exit 1; rm -rf "$LOGS"; mkdir -p "$LOGS"; ls scripts/questions/tcomp-objectifs-equa-diff-*/*.json | xargs -P 5 -n 1 "$D/un.sh" | sort -k2; r=$(python3 "$D/msgs.py"); }
a=$(cat "$D/msgs-1.json" 2>/dev/null); passe >/dev/null
[ "$a" != "$(cat "$D/msgs-1.json")" ] && passe >/dev/null
echo "$r"; node "$D/formules.mjs"; grep -h -i 'avertis' "$LOGS"/*.log | cut -c1-220
