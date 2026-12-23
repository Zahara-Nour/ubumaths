#!/bin/bash
# Lance les tests d'un shard sur une PR de code ciblée (quality.yml, jobs de tests).
#
#   bash scripts/ci-lancer-tests-cibles.sh <server|client> <shard> <nombre de shards>
#
# scripts/ci-tests-lies.ts dit quels tests sont liés aux fichiers que la PR change :
#  - aucun : rien à lancer, le job est vert et le dit ;
#  - 50 au plus : le shard 1 les lance tous, les autres s'arrêtent ;
#  - de 51 à 200 : chaque shard lance sa part de ces tests (vitest les répartit, --shard) ;
#  - plus de 200, ou un fichier chargé par tous les tests (ligne `TOUT`) : suite entière,
#    chaque shard prend sa part ;
#  - le script en échec, ou une liste sans sa dernière ligne `FIN` (script coupé avant
#    d'avoir écrit) : le job finit en ROUGE sans rien lancer. Chaque shard calcule sa liste :
#    un shard qui passerait seul en suite entière ne lancerait pas sa part des tests liés
#    que les autres se partagent, et des tests liés ne tourneraient nulle part, tout vert.
#    Jamais « aucun test » par accident, jamais un vert douteux.
set -uo pipefail

projet="$1"
shard="$2"
nombre="$3"
liste="$(mktemp)"
# Seuil choisi, pas mesuré : en dessous, le partage ne gagnerait presque rien. Un seul point
# de mesure (2026-12-23) : 197 tests client liés, 603 s sur le shard 1, autant que la suite
# entière, et rien sur le shard 2.
SEUIL_PARTAGE=50

suite_entiere() {
	echo "::notice title=Tests $projet::$1 : suite entière (shard $shard/$nombre)."
	exec pnpm exec vitest run --project "$projet" --shard="$shard/$nombre"
}

calcul_en_echec() {
	echo "::error title=Tests $projet::$1 (shard $shard/$nombre) : rien n'a été lancé. Panne passagère : relancer le job. Si l'échec revient : étiquette ci-complete sur la PR puis « Re-run all jobs » ou un push (« Re-run failed jobs » ne relit pas l'étiquette), et corriger scripts/ci-tests-lies.ts."
	exit 1
}

pnpm exec tsx scripts/ci-tests-lies.ts "$projet" --sortie "$liste" || calcul_en_echec "Calcul des tests liés en échec"
[ "$(tail -1 "$liste")" = "FIN" ] || calcul_en_echec "Liste des tests liés incomplète"
[ "$(head -1 "$liste")" != "TOUT" ] || suite_entiere "Plus de 200 tests liés, ou fichier chargé par tous les tests"

# sed et non grep : sans ligne à garder, grep sort en 1 comme sur une vraie erreur.
tests="$(mktemp)" || calcul_en_echec "Fichier temporaire impossible à créer"
sed -e '/^FIN$/d' -e '/^$/d' "$liste" >"$tests" || calcul_en_echec "Liste des tests liés illisible"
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
