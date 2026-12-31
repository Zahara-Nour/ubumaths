#!/bin/bash
# tour.sh : génère, règle les specs (deuxième passe seulement si des messages sont réécrits), puis formules
D=$(cd "$(dirname "$0")" && pwd); cd "$D/../../../.."; export LOGS=/tmp/logs-tcomp-integration G=1; m="$D/msgs-1.json"
a=$(cat "$m" 2>/dev/null); python3 "$D/gen.py" || exit 1; "$D/specs.sh" >/dev/null; r=$(python3 "$D/msgs.py")
if [ "$a" != "$(cat "$m")" ]; then python3 "$D/gen.py"; "$D/specs.sh" >/dev/null; r=$(python3 "$D/msgs.py"); fi
echo "$r"; node "$D/formules.mjs"; grep -h -i 'avertis' $LOGS/*.log | cut -c1-220
