#!/bin/bash
# Un groupe de l'espace, d'un coup : écriture, specs, puis simulation, sonde des solides et photos en parallèle.
# Usage : bash docs/wip/questions/controler-le-lot.sh <groupe> <dossier des photos> <port>
F=scripts/questions/tspe-objectifs-espace-$1
PYTHONPATH=docs/wip/questions python3 docs/wip/questions/objectifs-tspe-espace-$1.py "$F" || exit 1
bash docs/wip/questions/specs-du-lot.sh "$F" | awk -F: '{c[$1]++; if(c[$1]<5) print}'
(pnpm -s exec tsx scripts/create-questions.ts --dir "$F" 2>&1 | cut -c1-200 | tail -2) &
(pnpm -s exec tsx "$(git ls-files | grep sonde-cubes.ts)" --dir "$F" 2>&1 | tail -4) &
(pnpm exec tsx docs/wip/questions/photos-du-lot.ts "$F" "$2/$1" "$3" 2>&1 | tail -8) &
wait
