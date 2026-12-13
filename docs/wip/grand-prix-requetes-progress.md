# Chantier `grand-prix-requetes` — un Grand Prix qui demande moins à Supabase

## Reprendre ici

_Mis à jour le 2026-12-13, après #3981._

- **État** : mesure faite ; C mergée (#3977) ; **doublon des cartes de révision mergé (#3981)** :
  fonction en base `srs_ensure_programme_card`, serveur seul, appelée par
  `ensureProgrammeDeckCard`. **Migration `20261213110924` PAS encore jouée en prod**, rien de
  déployé (aucun `deploy:prod` demandé).
- **Prochaine action** : `pnpm db:migrate` de `20261213110924` dès qu'elle est seule en attente
  (le 2026-12-13, deux migrations d'autres sessions attendaient aussi : `20261213092758_ecarts_rgpd_acces`
  et `20261213095016_questions_2de_series_arithmetique_rangement_tags` → arrêt, `db:migrate`
  pousse tout). À jouer AVANT tout `deploy:prod` : le code de `main` appelle la fonction. Puis A
  (une seule fonction en base par réponse), puis remesurer.
- **En attente de David** : dire si je joue les trois migrations en attente d'un coup, ou attendre
  que les sessions `ecarts` (RGPD) et `questions-2de` jouent les leurs. Report des cartes à la fin
  de la course : à décider APRÈS la mesure qui suivra A. Leviers 3 et 4 (sécurité) toujours à lui.
- **Pièges en cours** : journaux de Supabase = adresses réelles d'élèves, jamais ici. Un test
  serveur qui appelle `requireAuth` doit donner le rôle du scénario à `createMockLocals` : lancer
  la suite serveur ENTIÈRE avant d'ouvrir une PR qui touche l'auth.
- **Worktree / branche** : aucun (retiré après #3981).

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

## Mesure du 2026-12-13

**Décor** : base locale, serveur de dev du worktree, `global.fetch` du serveur journalisé (tous les
clients : session, service role, anti-abus, Realtime), chaque appel rattaché à sa requête entrante.
Classe locale de 6 élèves, course solo, jouée par script (3 élèves en parallèle au plus). Deux
modèles : un sans point du programme, un avec. Durées = HTTP vu du serveur, base locale au repos
(ordre de grandeur seulement). Instrumentation non commitée.

**Une réponse d'élève** : 13 appels (fausse), 14 (juste), **16** (juste, modèle rattaché au
programme), 17 à 19 pour la dernière de la course.

| #     | Appel                                                                                | ms        |
| ----- | ------------------------------------------------------------------------------------ | --------- |
| 1     | `GET /auth/v1/user`                                                                  | 33        |
| 2-3   | `profiles` lu **deux fois** (`userProfileHandle`, puis `requireAuth`, `auth.ts:150`) | 2         |
| 4     | RPC `check_and_increment_rate_limit` (écriture)                                      | 4         |
| 5-7   | `grand_prix_riders`, `grand_prix_races`, `grand_prix_questions`                      | 1,5 à 1,8 |
| 8     | RPC `grand_prix_answer` (écriture)                                                   | 3,5       |
| 9     | diffusion Realtime (réponse juste seulement)                                         | 3         |
| 10    | `question_template_points`                                                           | 9         |
| 11-12 | `srs_card_stats` lecture puis écriture                                               | 1,8 / 3,3 |
| 13    | `skill_attempts` (écriture)                                                          | 3,5       |
| 14-15 | `srs_decks` puis insertion `srs_cards` (modèle rattaché au programme)                | 2,8 / 3,1 |
| 16    | `grand_prix_questions` (question suivante)                                           | 1,8       |

Soit 5 écritures par réponse, plus une 6e qui échoue. La vérification de session pèse ~40 % du
temps cumulé en local.

**Doublons de cartes de révision : confirmés.** `ensureProgrammeDeckCard` (`programme-deck.ts:139`,
appelé par `record-series-reviews.ts:164`) insère sans lire avant ; la 1re réponse d'un élève sur un
modèle réussit, **toutes les suivantes échouent** (409, une ligne d'erreur dans le journal de la
base). 2e course : 13 réponses, 3 insertions, 10 échecs, 10 lignes `uq_srs_cards_deck_template`.

**Relecture des 12 s : plus lourde que prévu.** Élève (`me`) : 6 appels ; prof : 9. Pour 30 élèves,
~15 appels / s en continu, sans que personne ne réponde.

**Pages** : élève 8 appels, prof 19 à 21. Lancer 10, rejoindre 8, démarrer 5.

**Non mesuré** : temps SQL côté base, Realtime du navigateur, charge réelle (11 ou 30 élèves),
autres modèles.

**Levier 5 (nouveau, tiré de la mesure)** : alléger la relecture des 12 s (profil lu une seule
fois ; `me` et tableau du prof en moins d'appels).

## Phase 0 validée le 2026-12-13

David a validé (« je valide ») : **A** une seule fonction en base par réponse (même affichage,
mêmes refus, rien de plus lisible qu'avant) ; **B** carte de révision créée seulement si elle
n'existe pas, et cartes + traces enregistrées à la fin de la course ; **C** profil lu une fois,
relecture des 12 s allégée. Ordre : B, C, puis A.

**Découvert après la validation (à retrancher par David)** : le report à la fin de la course
n'est pas « petit, sans migration ». Aucune table ne garde les réponses une à une
(`grand_prix_riders` n'a que des compteurs) : il faut les stocker (migration, donnée d'élève), et
`abandonRace` promet « la course est effacée, les traces restent ».

Le doublon seul demande aussi une migration : `uq_srs_cards_deck_template` est un index unique
**partiel** (`baseline_schema.sql:35062`), que l'upsert de PostgREST ne sait pas viser (pas de
prédicat dans `on_conflict` ; à vérifier sur la pile de test). Correctif propre : une fonction en
base réservée au service (`insert … on conflict … do nothing`). La carte est déjà insérée par le
client de service (`programme-deck.ts:136`). **Rien de codé : B entier attend David.**

**Décision de David, 2026-12-13 (« je te suis »)** : ordre C → doublon par une fonction en base
réservée au serveur (personne ne lit ni n'écrit rien de plus) → A → nouvelle mesure, et seulement
alors la décision sur le report à la fin de la course.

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

## Doublon des cartes de révision (2026-12-13)

- **Essai de l'upsert de l'API sur la pile de test** : `on_conflict=deck_id,template_id` échoue en
  `42P10` (aucune contrainte ne correspond : l'index est partiel). La fonction en base est donc
  nécessaire ; l'essai reste dans le test d'intégration.
- **Fait** : migration `20261213110924_srs_carte_programme_sans_doublon` (additive) : fonction
  `srs_ensure_programme_card(p_deck_id, p_template_id)`, `security invoker`, exécutable par
  `service_role` seul, qui refuse un paquet qui n'est pas un paquet Programme et rend vrai (carte
  posée) ou faux (déjà là). `ensureProgrammeDeckCard` l'appelle au lieu d'insérer.
- **Preuve rouge** : `tests/integration/srs-carte-programme-sans-doublon.test.ts`, 3 tests rouges
  sans la migration (fonction absente), 5 verts avec.
- **Effet attendu** : même nombre d'appels par réponse, mais plus d'insertion en échec ni de ligne
  d'erreur dans le journal de la base. À confirmer à la prochaine mesure.
