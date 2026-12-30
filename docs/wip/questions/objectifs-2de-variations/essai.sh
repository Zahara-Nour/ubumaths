#!/bin/bash
# Écrit puis vérifie un groupe : bash essai.sh g3 scripts/questions/<dossier> <sortie>. Specs, courbes, simulation : en parallèle.
set -e
D=docs/wip/questions/objectifs-2de-variations
python3 $D/$1.py $2 2>&1 | tail -4
ls $2 | wc -l
bash docs/wip/questions/objectifs-2de-fonctions/verifier.sh $2 $3/$1 | grep -v "sortie 0" | head -30 &
(pnpm -s tsx scripts/questions/sonde-courbes.ts --dir $2 2>&1 | grep -v "✓" | sort | uniq -c | tail -14) &
(pnpm -s tsx scripts/create-questions.ts --dir $2 2>&1 | grep -v "✓" | tail -12) &
wait
