#!/bin/bash
# Un groupe du produit scalaire de 1re spé : écriture et specs, puis simulation, sonde des figures et photos en parallèle.
# Usage : bash docs/wip/questions/controler-1spe-prodscal.sh <groupe> [<dossier des photos> <port>]
F=scripts/questions/1spe-objectifs-produit-scalaire-$1
PYTHONPATH=docs/wip/questions python3 docs/wip/questions/objectifs-1spe-prodscal-$1.py "$F" || exit 1
bash docs/wip/questions/specs-du-lot.sh "$F" | awk -F: '{c[$1]++; if(c[$1]<5) print}'
(pnpm -s exec tsx scripts/create-questions.ts --dir "$F" 2>&1 | cut -c1-300 | tail -4) &
(pnpm -s exec tsx scripts/questions/sonde-figures.ts --dir "$F" 2>&1 | tail -6) &
[ -n "$3" ] && (pnpm exec tsx docs/wip/questions/photos-du-lot.ts "$F" "$2/$1" "$3" 2>&1 | tail -8) &
wait
