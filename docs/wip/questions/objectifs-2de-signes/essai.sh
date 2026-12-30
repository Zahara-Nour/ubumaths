#!/bin/bash
# Écrit puis vérifie un groupe : bash essai.sh g1 scripts/questions/<dossier> <sortie>. Specs et simulation en parallèle.
set -e
python3 docs/wip/questions/objectifs-2de-signes/$1.py $2 2>&1 | tail -6
ls $2 | wc -l
bash docs/wip/questions/objectifs-2de-fonctions/verifier.sh $2 $3/$1 | grep -v "sortie 0" | head -40 &
(pnpm -s tsx scripts/create-questions.ts --dir $2 2>&1 | grep -v "✓" | tail -25) &
wait
