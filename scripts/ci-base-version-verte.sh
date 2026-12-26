#!/bin/bash
# La dernière version dont la CI complète est verte (quality.yml, job `Lint`)
#
# Sur un commit de version, ESLint ne relit que ce qui a changé depuis une base
# (scripts/ci-lint-fichiers.sh). Cette base était `origin/production`. Depuis le
# 2026-12-24, `pnpm deploy:prod` avance `production` dès le tag poussé, AVANT la
# CI : quand le job démarre, `origin/production` est le commit de version
# lui-même, le diff est vide et ESLint ne relirait rien. Et après une version
# rouge que Vercel retient, `production` pointe sur un commit jamais vérifié.
#
# La base est donc cherchée ici : la version la plus récente parmi les ancêtres
# de HEAD (HEAD exclu) dont « CI Summary » est vert chez GitHub. Une version
# rouge, en cours ou sans CI est enjambée : ses fichiers seront relus avec ceux
# de la suivante.
#
# Écrit le commit sur la sortie standard, la raison sur l'erreur standard. Rien
# trouvé (ou GitHub illisible) : n'écrit rien, et quality.yml fait relire tout
# l'arbre. Demande `gh` (GH_TOKEN), GITHUB_REPOSITORY et l'historique complet
# avec les tags (`fetch-depth: 0`).
# Tests : scripts/__tests__/ci-base-version-verte.test.ts.
set -uo pipefail

CHECK="CI%20Summary"
# Au plus 10 versions regardées : au-delà, autant relire tout l'arbre.
PROFONDEUR=10
depot="${GITHUB_REPOSITORY:-}"
[ -n "$depot" ] || {
	echo "ci-base-version-verte : GITHUB_REPOSITORY vide" >&2
	exit 0
}

tags="$(git tag --list 'v*' --merged 'HEAD^' --sort=-version:refname 2>/dev/null | head -n "$PROFONDEUR")"
for tag in $tags; do
	sha="$(git rev-list -n 1 "$tag" 2>/dev/null)" || continue
	etat="$(gh api "repos/$depot/commits/$sha/check-runs?check_name=$CHECK" \
		--jq '.check_runs[0] | if . == null then "absent" elif .status != "completed" then "pending" else .conclusion end' 2>/dev/null)" ||
		etat="illisible"
	if [ "$etat" = success ]; then
		echo "ci-base-version-verte : $tag ($sha), CI verte" >&2
		echo "$sha"
		exit 0
	fi
	echo "ci-base-version-verte : $tag enjambée (CI : ${etat:-illisible})" >&2
done
echo "ci-base-version-verte : aucune version à la CI verte dans les $PROFONDEUR dernières" >&2
exit 0
