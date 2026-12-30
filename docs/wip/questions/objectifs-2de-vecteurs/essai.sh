#!/bin/bash
# Écrit puis vérifie un groupe : bash essai.sh g1 scripts/questions/<dossier> <sortie>. Specs, sondes, simulation : en parallèle.
set -e
D=docs/wip/questions/objectifs-2de-vecteurs
python3 $D/$1.py $2 2>&1 | tail -4
ls $2 | wc -l
bash $D/verifier.sh $2 $3/$1 | grep -v "sortie 0" | cut -c1-400 | head -30 &
(pnpm -s tsx scripts/questions/sonde-courbes.ts --dir $2 2>&1 | grep -v "✓" | sort | uniq -c | tail -14) &
(pnpm -s tsx scripts/questions/sonde-figures.ts --dir $2 2>&1 | grep -v "✓" | sort | uniq -c | tail -14) &
(pnpm -s tsx scripts/create-questions.ts --dir $2 2>&1 | grep -v "✓" | tail -12) &
wait
