#!/bin/bash
# Le Type Check d'un commit de version peut-il être repris de main ?
# (quality.yml, job `version`)
#
# Le commit de version (`chore(release): …`, écrit par `pnpm release`) ne change
# que CHANGELOG.md, la ligne `version` de package.json et
# scripts/docs-index/a-reverifier.json : aucun des trois ne peut changer le
# verdict de `pnpm check` (le numéro de version et le fichier des docs à
# revérifier sont lus au build, par vite.config.ts). Le Type Check de la version
# refaisait donc, pendant ~8 min, celui du merge d'avant.
#
# Repris seulement si TOUT est vrai :
#  - push de main, commit de version ;
#  - le commit ne touche que ces trois fichiers, et package.json ne change que
#    sur sa ligne `version` ;
#  - le dernier commit de main qui a une CI, en n'enjambant que des commits de
#    doc (ceux que le filtre `paths` de quality.yml ignore), a son job
#    « Type Check » VERT chez GitHub, dans le run de quality.yml lancé par le
#    PUSH de main. Pas dans celui d'une PR : un commit arrivé sur main par
#    avance rapide porte le sha de la tête de sa PR, dont le vert a été obtenu
#    sur une autre base.
# En cours (`pnpm deploy:prod` n'attend pas la CI allégée de main), rouge, sauté,
# annulé, absent, GitHub illisible : le Type Check tourne, comme avant. On ne
# remonte jamais au-delà d'un commit de code sans verdict : sur main, un run en
# attente peut être remplacé par le suivant, et son commit n'a alors jamais été
# vérifié.
#
# Écrit `typecheck_repris=true|false` sur la sortie standard (pour
# $GITHUB_OUTPUT), la raison sur l'erreur standard. Dans le doute : false.
# Demande `gh` (GH_TOKEN), GITHUB_REPOSITORY, et assez d'historique pour lire le
# parent (`fetch-depth` du job).
# Tests : scripts/__tests__/ci-typecheck-repris.test.ts.
set -uo pipefail

JOB="Type Check"
# Au plus 30 commits de doc enjambés : au-delà, autant refaire le Type Check.
PROFONDEUR=30

non() {
	echo "ci-typecheck-repris : $1 → le Type Check tourne" >&2
	echo "typecheck_repris=false"
	exit 0
}

# Vrai si la CI de push ignore ce commit : même filtre que `paths` de
# quality.yml et que `sans_ci` de scripts/deploy-prod.sh. Un commit sans aucun
# fichier lisible (historique coupé) n'est pas enjambé.
# Sur un commit de merge, `-m` liste les fichiers qui diffèrent de CHACUN des
# deux parents (`--first-parent` n'y change rien, diff-tree l'ignore) : le merge
# d'une PR de doc pendant laquelle main a reçu du code n'est donc pas enjambé.
# C'est le sens prudent : jamais « doc seule » à tort.
sans_ci() {
	local fichiers f
	fichiers="$(git diff-tree --no-commit-id --name-only -r -m --first-parent "$1" 2>/dev/null)" || return 1
	[ -n "$fichiers" ] || return 1
	while IFS= read -r f; do
		case "$f" in
		data/* | src/* | static/*) return 1 ;;
		docs/* | *.md | .github/dependabot.yml) ;;
		*) return 1 ;;
		esac
	done <<<"$fichiers"
}

[ "${GITHUB_EVENT_NAME:-}" = push ] && [ "${GITHUB_REF:-}" = refs/heads/main ] ||
	non "pas un push de main"
sujet="$(git log -1 --format=%s HEAD 2>/dev/null)" || sujet=""
case "$sujet" in
'chore(release): '*) ;;
*) non "pas un commit de version" ;;
esac
depot="${GITHUB_REPOSITORY:-}"
[ -n "$depot" ] || non "GITHUB_REPOSITORY vide"
git rev-parse -q --verify 'HEAD^' >/dev/null 2>&1 || non "parent du commit de version introuvable"

fichiers="$(git diff --name-only 'HEAD^' HEAD 2>/dev/null)" || non "fichiers du commit de version illisibles"
[ -n "$fichiers" ] || non "commit de version vide"
while IFS= read -r f; do
	case "$f" in
	CHANGELOG.md | package.json | scripts/docs-index/a-reverifier.json) ;;
	*) non "le commit de version touche $f" ;;
	esac
done <<<"$fichiers"

# Lignes de package.json ajoutées ou retirées, hors en-têtes du diff.
lignes="$(git diff -U0 'HEAD^' HEAD -- package.json 2>/dev/null | grep -E '^[+-]' | grep -vE '^(\+\+\+|---) ')" || true
if [ -n "$lignes" ] && grep -qvE '^[+-][[:space:]]*"version": "[^"]*",?[[:space:]]*$' <<<"$lignes"; then
	non "package.json change ailleurs que sur sa ligne version"
fi

commits="$(git rev-list --first-parent -n "$PROFONDEUR" 'HEAD^' 2>/dev/null)" || non "historique illisible"
for sha in $commits; do
	if sans_ci "$sha"; then
		echo "ci-typecheck-repris : ${sha:0:10} enjambé (doc, sans CI)" >&2
		continue
	fi
	# Le run de quality.yml que le push de main a lancé sur ce commit, puis son
	# job Type Check (dernière tentative, par défaut).
	run="$(gh api "repos/$depot/actions/workflows/quality.yml/runs?head_sha=$sha&event=push&branch=main" \
		--jq '.workflow_runs[0].id // empty' 2>/dev/null)" ||
		non "CI de ${sha:0:10} : illisible"
	[ -n "$run" ] || non "CI de ${sha:0:10} : aucun run de push sur main"
	etat="$(gh api "repos/$depot/actions/runs/$run/jobs?per_page=100" \
		--jq "[.jobs[] | select(.name == \"$JOB\")][0] | if . == null then \"absent\" elif .status != \"completed\" then \"pending\" else .conclusion end" 2>/dev/null)" ||
		etat="illisible"
	[ "$etat" = success ] || non "Type Check de ${sha:0:10} : ${etat:-illisible}"
	echo "ci-typecheck-repris : verdict repris de ${sha:0:10} (Type Check vert), le Type Check de la version est sauté" >&2
	echo "typecheck_repris=true"
	exit 0
done
non "aucun commit de main avec une CI dans les $PROFONDEUR derniers"
