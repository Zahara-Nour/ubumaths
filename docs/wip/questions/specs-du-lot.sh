#!/bin/bash
# Joue `question:specs` sur chaque fichier d'un lot, trois à la fois, et n'affiche que les écarts.
# Usage : bash docs/wip/questions/specs-du-lot.sh scripts/questions/<lot>
sortie=$(mktemp -d)
for f in "$1"/*.json; do
	while [ "$(jobs -rp | wc -l)" -ge 3 ]; do sleep 0.2; done
	pnpm -s question:specs --file "$f" >"$sortie/$(basename "$f" .json).txt" 2>&1 &
done
wait
grep -c 'VERDICT : importable' "$sortie"/*.txt | awk -F: '{n+=$NF; t++} END {print n "/" t " importables"}'
grep -HE '❌|VERDICT : NON|Avertissement|refus' "$sortie"/*.txt | sed "s|$sortie/||" | cut -c1-430
