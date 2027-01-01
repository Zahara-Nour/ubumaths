#!/bin/bash
# Écrit puis vérifie un groupe : bash essai.sh g1 <dossier du lot> <sortie>. Specs, courbes et simulation en parallèle.
set -e
D=docs/wip/questions/objectifs-3e-racine-carree
python3 $D/$1.py $2 2>&1 | tail -6
bash docs/wip/questions/objectifs-3e-thales/verifier.sh $2 $3/$1 | grep -v "sortie 0" | cut -c1-420 | head -40 &
(pnpm -s tsx scripts/questions/sonde-courbes.ts --dir $2 2>&1 | grep -v "✓" | sort | uniq -c | tail -8) &
(pnpm -s tsx scripts/create-questions.ts --dir $2 2>&1 | grep -v "✓" | tail -12) &
wait
