#!/bin/bash
# La suite de tests entière doit-elle tourner sur main maintenant ? (suite-entiere-main.yml)
#
#   bash scripts/ci-suite-entiere-utile.sh [<commit du dernier verdict>]
#
# Les PR de code ne lancent que les tests liés à leurs fichiers (scripts/ci-nature-changement.sh) :
# la suite entière tourne ici, toutes les 2 heures, pour attraper ce que le ciblage laisse passer.
# Elle ne tourne que si du code a changé depuis le dernier commit dont la suite entière est
# connue, c'est-à-dire le plus récent des deux :
#  - le commit du dernier passage VERT de ce workflow, donné en argument (un rouge ne sert
#    pas de référence : il peut venir d'une panne avant les tests, et il est rejoué) ;
#  - le dernier commit de version `chore(release): …`, dont la CI complète tourne dans quality.yml.
# Les commits de doc, nombreux sur main (journaux de chantier), ne comptent pas : même
# définition de la doc que le filtre `paths` de quality.yml.
#
# Écrit `utile=true` ou `utile=false` sur la sortie standard (pour $GITHUB_OUTPUT), la raison
# sur l'erreur standard. Dans le doute (commit inconnu, historique trop court) : true.
# Tests : scripts/__tests__/ci-suite-entiere-utile.test.ts.
set -uo pipefail

oui() {
	echo "ci-suite-entiere-utile : $1 → la suite entière tourne" >&2
	echo "utile=true"
	exit 0
}

connu() { [ -n "$1" ] && git cat-file -e "$1^{commit}" 2>/dev/null && git merge-base --is-ancestor "$1" HEAD 2>/dev/null; }

verdict="${1:-}"
version="$(git log -1 --format=%H --grep='^chore(release): ' HEAD 2>/dev/null || true)"

base=""
if connu "$verdict"; then base="$verdict"; fi
if connu "$version"; then
	# Le commit de version l'emporte s'il est plus récent que le dernier verdict.
	if [ -z "$base" ] || git merge-base --is-ancestor "$base" "$version"; then base="$version"; fi
fi
[ -n "$base" ] || oui "aucun commit de référence dans l'historique"

# `--no-renames` : un fichier de code déplacé vers docs/ compte à son ancien chemin.
fichiers="$(git diff --name-only --no-renames "$base" HEAD 2>/dev/null)" || oui "diff illisible depuis $base"

while IFS= read -r f; do
	[ -n "$f" ] || continue
	case "$f" in
	src/* | static/* | data/*) oui "$f a changé depuis ${base:0:10}" ;;
	docs/* | *.md | .github/dependabot.yml) ;;
	*) oui "$f a changé depuis ${base:0:10}" ;;
	esac
done <<<"$fichiers"

echo "ci-suite-entiere-utile : aucun code changé depuis ${base:0:10} → rien à lancer" >&2
echo "utile=false"
