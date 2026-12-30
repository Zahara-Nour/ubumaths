#!/bin/bash
# Met un lot dans la base LOCALE (copie dans <travail>, les ids locaux y restent) puis en photographie les variations.
# Usage : bash photos.sh <dossier du lot> <travail> <port> [filtres…]
set -e
C="$2/local-$(basename "$1")"
mkdir -p "$C"
python3 - "$1" "$C" <<'P'
import glob, json, os, sys
for f in glob.glob(sys.argv[1] + '/*.json'):
    m, copie = json.load(open(f)), os.path.join(sys.argv[2], os.path.basename(f))
    m.pop('id', None)
    ancien = json.load(open(copie)).get('id') if os.path.exists(copie) else None
    if ancien:
        m = {'id': ancien, **m}
    json.dump(m, open(copie, 'w'), ensure_ascii=False, indent='\t')
P
grep -q '^PUBLIC_SUPABASE_URL=http://127.0.0.1' .env.local || { echo "⛔ .env.local ne vise pas la base locale"; exit 1; }
(set -a; . ./.env.local; set +a; pnpm -s tsx scripts/create-questions.ts --dir "$C" --publier --mettre-a-jour 2>&1 | tail -2)
V="$2/vues-$(basename "$1")"
rm -rf "$V"* # planches d'un passage précédent, écrites par ce script
# Filtres (objectifs) en paramètres suivants : deux navigateurs à la fois
shift 2
P="$1"; shift
[ $# -gt 0 ] || set -- O # « xargs » ne lance rien pour une ligne vide
printf '%s\n' "$@" | xargs -P 2 -I{} pnpm exec tsx docs/wip/questions/voir-le-lot.ts "$C" "$V{}" "$P" "{}"
ls -d "$V"*/planche*
