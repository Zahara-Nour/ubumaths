#!/bin/bash
# Specs et 12 aperçus de chaque modèle d'un dossier, quatre à la fois ; journaux dans <sortie>.
# Usage : bash docs/wip/questions/objectifs-2de-information-chiffree/verifier.sh <dossier> <sortie>
if [ "$1" = --un ]; then
	n=$(basename "$3" .json)
	pnpm -s tsx scripts/question-specs.ts --file "$3" --apercu 12 >"$2/$n.txt" 2>&1
	echo "$n : sortie $?"
	exit 0
fi
mkdir -p "$2"
printf '%s\n' "$1"/*.json | xargs -P 4 -n 1 bash "$0" --un "$2" | sort
grep -HE "❌|Avertissement|NON importable|Error" "$2"/*.txt | sed 's|.*/||' | head -40
