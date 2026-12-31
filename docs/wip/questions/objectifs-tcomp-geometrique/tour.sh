#!/bin/bash
# tour.sh <n> <groupe> : génère, règle les specs (deuxième passe seulement si des messages sont réécrits), puis formules
D=$(cd "$(dirname "$0")" && pwd); cd "$D/../../../.."; export LOGS=/tmp/logs-tcomp-geometrique-$2 G=$1; m="$D/msgs-$1.json"
a=$(cat "$m" 2>/dev/null); python3 "$D/g$1.py" || exit 1; "$D/specs.sh" $2 >/dev/null; r=$(python3 "$D/msgs.py")
if [ "$a" != "$(cat "$m")" ]; then python3 "$D/g$1.py"; "$D/specs.sh" $2 >/dev/null; r=$(python3 "$D/msgs.py"); fi
echo "=== $2"; echo "$r"; node "$D/formules.mjs"; grep -h -i 'avertis' $LOGS/*.log | cut -c1-220
