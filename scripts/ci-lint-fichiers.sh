#!/bin/bash
# Quels fichiers ESLint relit-il ? (quality.yml, job `Lint`)
#
# Sur une PR : les fichiers de code que la PR ajoute ou modifie, plus les `.svelte`
# qui importent un `.ts`/`.js` qu'elle modifie ou supprime. Relire tout l'arbre
# prenait 19 à 24 min par PR (cache ESLint de main périmé : main ne lance pas le Lint).
#
# Pourquoi ces `.svelte` : presque toutes les règles d'erreur sont AST ou de jeton et
# ne lisent qu'un fichier (cf. eslint.fast.config.js), sauf `svelte/no-unused-props`
# (erreur dans `svelte.configs.recommended`) qui lit les types : changer le type des
# props défini dans un `.ts` change le verdict du composant qui l'importe. Un import
# indirect (type d'un type), ou des props importées d'un autre `.svelte` (en suivre les
# parents relirait trop), peuvent échapper : le filet est `lint-nocturne.yml`, qui
# relit tout l'arbre chaque nuit sur main.
#
# Tout l'arbre (`.`) quand un fichier change le verdict de TOUS les autres : config
# ESLint, règles maison, dépendances, .gitignore (ignores), config Svelte/Vite,
# tsconfig, types globaux `.d.ts`, version de Node ; hors PR ; diff illisible ; plus
# de 300 fichiers de code changés.
#
# Sur `pull_request` : le checkout est alors le commit de merge, dont le premier parent
# est la base ; `git diff HEAD^1 HEAD` = ce que la PR change.
#
# Commit de version (`chore(release): …` de `pnpm deploy:prod`, `CI_LINT_BASE` posé par
# quality.yml, qui la demande à scripts/ci-base-version-verte.sh) : ce qui a changé depuis
# la dernière version à la CI verte (`git diff <base> HEAD`),
# avec les importeurs `.svelte` comme sur une PR. Mais ni config, ni dépendance, ni
# nombre de fichiers ne font relire tout l'arbre : la PR qui a changé la config ou les
# dépendances l'a déjà relu entier (règle ci-dessous), chaque autre fichier a été linté
# sur sa PR, et lint-nocturne.yml relit tout chaque nuit. Le 2026-12-11 (v0.145.0), une
# config ESLint changée le midi avait invalidé le cache : tout l'arbre a dépassé 45 min
# et fait abandonner la mise en prod. Base illisible → tout l'arbre.
#
# Écrit les fichiers sur la sortie standard, un par ligne (`.` = tout l'arbre, rien =
# aucun fichier à relire) ; la raison sur l'erreur standard. Dans le doute : `.`.
# Tests : scripts/__tests__/ci-lint-fichiers.test.ts.
set -uo pipefail

tout() {
	echo "ci-lint-fichiers : $1 → tout l'arbre" >&2
	echo "."
	exit 0
}

# Base du diff : le premier parent du commit de merge (PR) ou la version en prod.
base="HEAD^1"

# quotepath=off : un chemin accentué sort tel quel, pas en octal entre guillemets.
diff_pr() {
	git -c core.quotepath=off diff "$@" "$base" HEAD 2>/dev/null
}

if [ "${GITHUB_EVENT_NAME:-}" = "push" ] && [ -n "${CI_LINT_BASE:-}" ]; then
	base="$CI_LINT_BASE"
	git rev-parse -q --verify "$base^{commit}" >/dev/null || tout "aucune version à la CI verte à comparer"
else
	[ "${GITHUB_EVENT_NAME:-}" = "pull_request" ] || tout "pas une PR"
	git rev-parse -q --verify HEAD^2 >/dev/null || tout "pas un commit de merge"
fi
changes="$(diff_pr --name-only --diff-filter=ACMR)" || tout "diff illisible"
# Supprimés, et ancien nom des renommés (2e colonne de --name-status).
supprimes="$(diff_pr --name-status --diff-filter=DR)" || tout "diff illisible"
supprimes="$(echo "$supprimes" | cut -f2)"

version=0
[ "$base" = "HEAD^1" ] || version=1

# Sur une PR seulement (voir l'en-tête pour le commit de version).
if [ "$version" = 0 ]; then
	while IFS= read -r f; do
		case "$f" in
		eslint.config.* | eslint.fast.config.* | eslint-rules/* | package.json | pnpm-lock.yaml | \
			pnpm-workspace.yaml | .gitignore | svelte.config.* | vite.config.* | tsconfig*.json | \
			*.d.ts | .nvmrc)
			tout "$f change le verdict de tous les fichiers"
			;;
		esac
	done <<<"$changes"$'\n'"$supprimes"
fi

CODE='\.(ts|mts|cts|js|mjs|cjs|svelte)$'
a_relire="$(echo "$changes" | grep -E "$CODE" || true)"
[ "$version" = 1 ] || [ "$(echo "$a_relire" | grep -c .)" -le 300 ] || tout "plus de 300 fichiers de code"

# Motifs d'import des modules TS/JS modifiés ou supprimés : `/logger.` et `/logger'`
# couvrent `#lib/utils/logger.ts` comme `./logger` ; un `index` se cherche par son
# dossier (`/button/index`, `/button'`). Un sur-ensemble suffit.
motifs="$(
	echo "$changes"$'\n'"$supprimes" | grep -E '\.(ts|mts|cts|js|mjs|cjs)$' |
		while IFS= read -r f; do
			nom="$(basename "$f")"
			nom="${nom%.*}"
			if [ "$nom" = "index" ]; then
				dossier="$(basename "$(dirname "$f")")"
				printf '/%s/index\n/%s'"'"'\n/%s"\n' "$dossier" "$dossier" "$dossier"
			else
				printf '/%s.\n/%s'"'"'\n/%s"\n' "$nom" "$nom" "$nom"
			fi
		done
)"
if [ -n "$motifs" ]; then
	importeurs="$(git ls-files -z '*.svelte' | xargs -0 grep -lF -- "$motifs" 2>/dev/null || true)"
	a_relire="$(printf '%s\n%s\n' "$a_relire" "$importeurs" | grep . | sort -u || true)"
fi

echo "ci-lint-fichiers : $(echo "$a_relire" | grep -c . || true) fichier(s) à relire" >&2
[ -n "$a_relire" ] && echo "$a_relire"
exit 0
