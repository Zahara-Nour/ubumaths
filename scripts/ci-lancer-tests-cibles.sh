#!/bin/bash
# Lance les tests d'un shard sur une PR de code ciblée (quality.yml, jobs de tests).
#
#   bash scripts/ci-lancer-tests-cibles.sh <server|client> <shard> <nombre de shards>
#
# scripts/ci-tests-lies.ts dit quels tests sont liés aux fichiers que la PR change :
#  - aucun : rien à lancer, le job est vert et le dit ;
#  - 50 au plus : le shard 1 les lance tous, les autres s'arrêtent ;
#  - de 51 à 200 : chaque shard lance sa part de ces tests (vitest les répartit, --shard) ;
#  - plus de 200, ou le script en échec : suite entière, chaque shard prend sa part.
# La liste finit toujours par une ligne `FIN` : sans elle (script coupé avant d'avoir écrit),
# suite entière. Jamais « aucun test » par accident : dans le doute, suite entière.
set -uo pipefail

projet="$1"
shard="$2"
nombre="$3"
liste="$(mktemp)"
# Seuil choisi, pas mesuré : en dessous, le partage ne gagnerait presque rien. Un seul point
# de mesure (2026-12-23) : 197 tests client liés, 603 s sur le shard 1, autant que la suite
# entière, et rien sur le shard 2.
# Limite connue : chaque shard calcule sa liste. Si le calcul échoue sur un seul shard, il
# lance sa part de la suite entière et les autres leur part des tests liés : quelques tests
# liés peuvent n'être lancés nulle part (docs/wip/runners-satures-progress.md, PR 5).
SEUIL_PARTAGE=50

suite_entiere() {
	echo "::notice title=Tests $projet::$1 : suite entière (shard $shard/$nombre)."
	exec pnpm exec vitest run --project "$projet" --shard="$shard/$nombre"
}

pnpm exec tsx scripts/ci-tests-lies.ts "$projet" --sortie "$liste" || suite_entiere "Tests liés introuvables"
[ "$(tail -1 "$liste")" = "FIN" ] || suite_entiere "Liste des tests liés incomplète"
[ "$(head -1 "$liste")" != "TOUT" ] || suite_entiere "Plus de 200 tests liés, ou fichier chargé par tous les tests"

tests="$(mktemp)"
grep -v -x 'FIN' "$liste" | grep . >"$tests" || true
liste="$tests"
lies="$(grep -c . "$liste" || true)"
if [ "$lies" -eq 0 ]; then
	echo "::notice title=Tests $projet::Aucun test $projet lié aux fichiers changés : rien à lancer."
	exit 0
fi
if [ "$lies" -gt "$SEUIL_PARTAGE" ]; then
	echo "::notice title=Tests $projet::$lies fichier(s) de test $projet liés aux fichiers changés, partagés entre les $nombre shards (suite entière : étiquette ci-complete)."
	cat "$liste"
	# shellcheck disable=SC2046
	exec pnpm exec vitest run --project "$projet" --shard="$shard/$nombre" $(cat "$liste")
fi
if [ "$shard" -ne 1 ]; then
	echo "Le shard 1 lance les $lies test(s) $projet liés aux fichiers changés : rien à faire ici."
	exit 0
fi

echo "::notice title=Tests $projet::$lies fichier(s) de test $projet liés aux fichiers changés (suite entière : étiquette ci-complete)."
cat "$liste"
# Un chemin par argument : aucun fichier de test du dépôt n'a d'espace dans son nom.
# shellcheck disable=SC2046
exec pnpm exec vitest run --project "$projet" $(cat "$liste")
