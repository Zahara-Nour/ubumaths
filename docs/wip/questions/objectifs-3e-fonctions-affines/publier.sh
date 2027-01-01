#!/bin/bash
# Publie les quatre lots : sans argument, simulation ; « --publier » écrit en PROD (David seul).
cd "$(dirname "$0")/../../../.." || exit 1
for g in expression droite lecture situations; do
	pnpm -s tsx scripts/questions/publier-lot.ts --dir "scripts/questions/3e-objectifs-fonctions-affines-$g" "$@" || exit 1
done
