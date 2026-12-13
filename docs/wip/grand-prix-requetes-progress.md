# Chantier `grand-prix-requetes` — un Grand Prix qui demande moins à Supabase

## Reprendre ici

_Mis à jour le 2026-12-13, ouverture du chantier (aucun code)._

- **État** : chantier ouvert par la session `base-lente` ; rien de mesuré ni de codé. Constats tirés
  de la lecture du code, à vérifier (section « Constats »).
- **Prochaine action** : créer le worktree `ubumaths-wt-grand-prix-requetes` (branche
  `perf/grand-prix-requetes`), puis **mesurer** (section « Mesure à faire »), puis phase 0 des
  leviers 1 et 2 en mots simples, et **attendre la validation de David** avant de coder.
- **En attente de David** : rien pour l'instant ; les leviers 3 et 4 sont à lui (sécurité).
- **Pièges en cours** : journaux de Supabase = adresses réelles d'élèves, jamais ici. Migration →
  question d'accès d'abord (« qui pourra lire quoi, qu'il ne pouvait pas lire avant ? »).
- **Worktree / branche** : aucun (à créer).

## Pourquoi

Le 2026-12-11, pendant un Grand Prix (11 comptes), Supabase a ralenti pour tout le monde : 500 à
760 requêtes / min, machine Nano (~0,45 Go) déjà en swap au repos. Détail : journal
[`base-lente`](base-lente-progress.md) (sections « Incident du 2026-12-11 » et « Graphiques de
Supabase »). Le forfait Pro (machine plus grande) est reporté par David : on baisse donc la charge.

La mémoire de la machine est surtout fixe (`shared_buffers` 224 Mo + services) ; baisser les
réglages de Postgres ferait lire plus le disque, qui était déjà le goulot. **Le levier, c'est le
nombre de requêtes et d'écritures par réponse d'élève.**

## Constats (lecture du code, 2026-12-13, à vérifier par la mesure)

Une réponse d'élève (`POST /api/grand-prix/[id]/answer` → `answerQuestion`, `src/lib/server/grand-prix/race.ts`)
coûte environ dix allers-retours vers Supabase :

1. vérification de session (`GET /auth/v1/user`, hook `supabase.ts`) ;
2. profil (`profiles`, `userProfileHandle.ts`) ;
3. compteur anti-abus **écrit** en base (`rateLimit` → RPC `check_and_increment_rate_limit`) ;
4. cavalier, course, question (`grand_prix_riders`, `readRace`, `readQuestion`) ;
5. correction (RPC `grand_prix_answer`) ;
6. diffusion Realtime (HTTP, pas la base) ;
7. cartes de révision (`recordSeriesReviews`, `src/lib/server/srs/record-series-reviews.ts`) : source
   probable des `duplicate key … uq_srs_cards_deck_template` toutes les quelques secondes ;
8. question suivante (`publicQuestionAt`), ou résumé en fin de course (`summaryOf`).

À côté : relecture de l'état toutes les 12 s par écran (`REFRESH_MS`, pages élève et prof),
peu de poids a priori.

## Mesure à faire (avant toute phase 0)

- Course locale (base locale, `pnpm dev` dans le worktree) : compter les appels à Supabase **par
  réponse**, par type (auth, PostgREST lecture / écriture, RPC), et pour `me`, la relecture de 12 s,
  le tableau du prof. Moyen possible : `global.fetch` du client serveur (voir `supabase.ts`) ou
  journaux de la pile locale. Écrire les chiffres ici avec leur décor.
- Si possible, le temps base de chaque appel (lequel coûte, pas seulement combien).

## Leviers (proposés par la session `base-lente`, non validés)

1. **Une seule fonction en base par réponse** : lire cavalier, course, question, corriger, rendre
   la question suivante d'un coup (~10 allers-retours → 3 ou 4). Migration : `SECURITY DEFINER`
   avec garde d'appelant, tests d'intégration, `security-auditor`.
2. **Cartes de révision pendant la course** : dédoublonner (`on conflict do nothing`) ou reporter à
   la fin de la course ; supprime les insertions en échec et leurs écritures d'erreur.
3. **Compteur anti-abus** : ne plus l'écrire en base à chaque réponse (la correction refuse déjà les
   doublons). Protection de sécurité → **décision de David**.
4. **Session vérifiée sans le serveur d'auth** (signature du jeton lue localement) : une requête de
   moins sur trois ou quatre, sur tout le site ; un élève bloqué resterait accepté jusqu'à 1 h.
   Architecture et sécurité → **décision de David**, plus tard.

Recommandation de départ : mesurer, puis 1 et 2.
