#!/bin/bash
# Écrit puis vérifie un groupe : bash essai.sh g1 scripts/questions/<dossier> <sortie>. Specs et simulation en parallèle.
set -e
D=docs/wip/questions/objectifs-6e-operations
python3 $D/$1.py $2 2>&1 | tail -4
ls $2 | wc -l
rm -f $3/$1/*.txt # journaux d'un passage précédent, écrits par ce script
bash docs/wip/questions/objectifs-3e-statistiques/verifier.sh $2 $3/$1 | grep -v "sortie 0" | cut -c1-400 | head -40 &
(pnpm -s tsx scripts/create-questions.ts --dir $2 2>&1 | grep -v "✓" | tail -14) &
wait
