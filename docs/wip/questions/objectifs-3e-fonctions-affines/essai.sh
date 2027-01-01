#!/bin/bash
# Écrit puis vérifie les quatre groupes : bash essai.sh <sortie> [g1 g2…]. Specs, courbes, écritures, simulation.
D=docs/wip/questions/objectifs-3e-fonctions-affines
S=$1; shift
[ $# -gt 0 ] || set -- g1 g2 g3 g4
for g in "$@"; do
	case $g in g1) n=expression ;; g2) n=droite ;; g3) n=lecture ;; g4) n=situations ;; esac
	Q=scripts/questions/3e-objectifs-fonctions-affines-$n
	python3 $D/$g.py $Q >$S.$g.log 2>&1 || { tail -5 $S.$g.log; continue; }
	echo "== $g : $(ls $Q | wc -l) fichiers"
	bash docs/wip/questions/objectifs-2de-fonctions/verifier.sh $Q $S/$g | grep -v "sortie 0" | cut -c1-420 | head -40 &
	(pnpm -s tsx scripts/questions/sonde-courbes.ts --dir $Q 2>&1 | grep -v "✓" | sort | uniq -c | cut -c1-300 | tail -14) &
	wait
	(pnpm -s tsx scripts/questions/sonde-ecritures.ts --dir $Q 2>&1 | cut -c1-300 | tail -14) &
	(pnpm -s tsx scripts/create-questions.ts --dir $Q 2>&1 | grep -v "✓" | cut -c1-400 | tail -12) &
	wait
done
