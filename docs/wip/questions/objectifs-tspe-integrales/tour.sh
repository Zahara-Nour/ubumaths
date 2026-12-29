#!/bin/bash
# tour.sh <n> <groupe> : génère, règle les specs (deuxième passe seulement si des messages sont réécrits),
# puis formules et courbes en parallèle
D=$(cd "$(dirname "$0")" && pwd); cd "$D/../../../.."; export LOGS=/tmp/logs-integrales-$2 G=$1; m="$D/msgs-$1.json"
a=$(cat "$m" 2>/dev/null); python3 "$D/g$1.py" || exit 1; "$D/specs.sh" $2 >/dev/null; r=$(python3 "$D/msgs.py")
if [ "$a" != "$(cat "$m")" ]; then python3 "$D/g$1.py"; "$D/specs.sh" $2 >/dev/null; r=$(python3 "$D/msgs.py"); fi
{ echo "=== $2"; echo "$r"; node "$D/formules.mjs"; } > "$LOGS.txt" & pnpm -s tsx scripts/questions/sonde-courbes.ts --dir scripts/questions/tspe-objectifs-integrales-$2 2>&1 | grep -v '✓' > "$LOGS.sonde" & wait
cat "$LOGS.txt" "$LOGS.sonde"; grep -h -i 'avertis' $LOGS/*.log | cut -c1-220
