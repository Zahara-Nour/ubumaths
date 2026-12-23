#!/bin/bash
# Que change la PR, et quels contrôles peut-elle sauter ? (quality.yml, job `version`)
#
# 1. `contenu` : la PR ne touche-t-elle que du contenu ?
# Contenu = modèles de questions (`scripts/questions/**/*.json`), fichiers de séries de
# chapitre (`scripts/series/chapitres/*.json`, depuis le 2026-12-23 : ~150 PR de séries en
# 8 jours lançaient la suite entière, dont aucun test ne lisait ces fichiers), doc
# (`docs/**`, dont les scripts générateurs `docs/wip/questions/*.py`) et `.md` hors `src/`,
# `static/`, `data/`. Rien de cela n'est importé par le code : typecheck, build, audit et
# garde SECURITY DEFINER ne peuvent pas changer de verdict, on les saute ; les tests client
# aussi (aucun ne lit ces dossiers ni docs/). Les tests serveur se réduisent à ceux qui
# lisent ces JSON (scripts/ci-tests-contenu.sh) ; le Lint (sans ESLint) garde la doc.
#
# 2. `cible` : les tests peuvent-ils se réduire à ceux liés aux fichiers changés ?
# Oui si la PR n'est pas du contenu seul et que chacun de ses fichiers est soit du code que
# les imports suivent (`.ts`, `.js`, `.mjs`, `.svelte` sous `src/` ou `scripts/`), soit de la
# doc. Les jobs de tests lancent alors `scripts/ci-tests-lies.ts`. Tout autre fichier (JSON,
# CSS, `.d.ts`, `data/`, `static/`, `tests/`, config, workflow, migration, script shell…) peut
# changer le verdict d'un test sans qu'un import le relie à lui : suite entière.
# `CI_COMPLETE=true` (étiquette `ci-complete` de la PR, lue par quality.yml) : suite entière.
# Filet : la suite entière tourne sur main toutes les 2 heures (suite-entiere-main.yml) et
# sur le commit de version.
#
# Seulement sur `pull_request` : le checkout est alors le commit de merge, dont le
# premier parent est la base ; `git diff HEAD^1 HEAD` = ce que la PR change.
# Sur main (push) : ni contenu ni ciblage (quality.yml y allège déjà la CI).
#
# Écrit deux lignes sur la sortie standard (pour $GITHUB_OUTPUT) : `contenu=true|false`
# puis `cible=true|false` ; la raison sur l'erreur standard. Dans le doute : false, false.
# Tests : scripts/__tests__/ci-nature-changement.test.ts.
set -uo pipefail

non() {
	echo "ci-nature-changement : $1 → CI complète" >&2
	echo "contenu=false"
	echo "cible=false"
	exit 0
}

[ "${GITHUB_EVENT_NAME:-}" = "pull_request" ] || non "pas une PR"
git rev-parse -q --verify HEAD^2 >/dev/null || non "pas un commit de merge"
# `--no-renames` : un fichier déplacé compte à son ancien chemin comme au nouveau.
fichiers="$(git diff --name-only --no-renames HEAD^1 HEAD 2>/dev/null)" || non "diff illisible"
[ -n "$fichiers" ] || non "aucun fichier changé"

contenu=true
cible=true
raison_contenu=""
raison_cible=""
pas_contenu() { [ -n "$raison_contenu" ] || raison_contenu="$1"; contenu=false; }
pas_cible() { [ -n "$raison_cible" ] || raison_cible="$1"; cible=false; }

# L'ordre des motifs compte : le premier qui correspond l'emporte.
while IFS= read -r f; do
	case "$f" in
	scripts/questions/*.json | scripts/series/chapitres/*.json)
		pas_cible "$f est lu par des tests sans import"
		;;
	docs/*) ;;
	*.d.ts)
		pas_contenu "$f n'est pas du contenu"
		pas_cible "$f : déclarations de types, hors du graphe des imports"
		;;
	src/*.ts | src/*.js | src/*.mjs | src/*.svelte | scripts/*.ts | scripts/*.js | scripts/*.mjs)
		pas_contenu "$f touche le code"
		;;
	src/* | static/* | data/*)
		pas_contenu "$f touche le code ou des données servies"
		pas_cible "$f n'est pas suivi par les imports"
		;;
	*.md) ;;
	*)
		pas_contenu "$f n'est pas du contenu"
		pas_cible "$f n'est pas suivi par les imports"
		;;
	esac
done <<<"$fichiers"

if [ "$contenu" = true ]; then
	echo "ci-nature-changement : contenu seul → typecheck, build, audit et garde SECURITY DEFINER sautés" >&2
	echo "contenu=true"
	echo "cible=false"
	exit 0
fi

echo "ci-nature-changement : $raison_contenu → pas une PR de contenu" >&2
echo "contenu=false"
if [ "$cible" = true ] && [ "${CI_COMPLETE:-}" = "true" ]; then
	pas_cible "étiquette ci-complete"
fi
if [ "$cible" = true ]; then
	echo "ci-nature-changement : code suivi par les imports → tests liés aux fichiers changés" >&2
else
	echo "ci-nature-changement : $raison_cible → suite de tests entière" >&2
fi
echo "cible=$cible"
