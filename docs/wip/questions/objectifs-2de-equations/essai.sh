#!/bin/bash
# Écrit puis vérifie un groupe : bash docs/wip/questions/objectifs-2de-equations/essai.sh g1 premier-degre <sortie>
D=docs/wip/questions/objectifs-2de-equations
S=scripts/questions/2de-objectifs-equations-$2
python3 $D/$1.py $S || exit 1
pnpm -s tsx docs/wip/questions/objectifs-2de-calcul-algebrique/verifier.ts $S $3/$1.txt &
(pnpm -s tsx scripts/create-questions.ts --dir $S 2>&1 | grep -vE "✓|✅" | tail -15) &
wait
