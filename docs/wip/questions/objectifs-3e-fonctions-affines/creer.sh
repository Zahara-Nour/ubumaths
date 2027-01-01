#!/bin/bash
# Les quatre lots en base PROD, en brouillon : sans argument, simulation ; « --publier » écrit (David seul).
cd "$(dirname "$0")/../../../.." || exit 1
for g in expression droite lecture situations; do
	pnpm -s tsx scripts/create-questions.ts --dir "$PWD/scripts/questions/3e-objectifs-fonctions-affines-$g" "$@" || exit 1
done
