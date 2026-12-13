# Chantier `grand-prix-requetes` — un Grand Prix qui demande moins à Supabase

## Reprendre ici

_Mis à jour le 2026-12-13, après #3988._

- **État** : mesure faite ; C mergée (#3977) ; doublon des cartes mergé (#3981, migration jouée en
  prod) ; **A mergée (#3988)** : une réponse = deux appels à la base autour de la correction
  (section « A » en bas). **Migration `20261213113034` PAS jouée en prod** : au contrôle, deux
  migrations d'autres sessions attendaient aussi (`20261213113114`, `20261213113603`), donc arrêt.
  Aucun code du chantier en prod (aucun `deploy:prod` demandé).
- **Prochaine action** : (1) `pnpm exec supabase db push --linked --dry-run --include-all` ; si
  `20261213113034` est seule en attente (ou déjà jouée par une autre session), `pnpm db:migrate`
  ou rien ; (2) **remesurer** une course locale (nouveau worktree, instrumentation de
  `global.fetch` à refaire, non commitée) et écrire les chiffres ici ; (3) porter à David la
  décision sur le report des cartes à la fin de la course.
- **En attente de David** : rien avant la mesure. Leviers 3 et 4 (sécurité) toujours à lui.
- **Pièges en cours** : journaux de Supabase = adresses réelles d'élèves, jamais ici. La migration
  doit être en prod AVANT le `deploy:prod` qui livrera A (le code appelle
  `grand_prix_answer_context`). `db:migrate` pousse toutes les migrations en attente.
- **Worktree / branche** : aucun (retiré après #3988).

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

## A : une réponse en deux appels à la base (2026-12-13)

- **Pourquoi deux et pas un** : la correction est faite par le serveur, en TypeScript (ADR 0052).
  Il faut donc lire la question, corriger, puis enregistrer : un appel avant, un appel après.
- **Fait** : migration `20261213113034_grand_prix_reponse_deux_appels` (additive).
  - `grand_prix_answer_context` (nouvelle, lecture seule, `security invoker`, `service_role`
    seul) : rang du cavalier, course, et la question à corriger seulement si la course est partie
    et que c'est le rang du cavalier. Pas cavalier → `not_found`, rien de la course.
  - `grand_prix_answer` (même signature) rend en plus la question suivante, et à l'arrivée le
    classement et les compteurs du cavalier. Le code en prod ignore ces clés.
  - `answerQuestion` (`race.ts`) : 2 appels au lieu de 5 (cavalier, course, question, réponse,
    question suivante) ; à l'arrivée 2 au lieu de 8 (plus de relecture du cavalier ni du
    classement, lu deux fois).
- **Preuve rouge** : `tests/integration/grand-prix-reponse-deux-appels.test.ts`, 7 tests rouges
  sans la migration, verts avec. Les 6 suites `grand-prix-*` : 71 tests verts (dont le parcours
  du module : mêmes refus, même affichage).
- **Attendu à la mesure** : 3 appels de moins par réponse (16 → 12 avec C), 6 de moins à
  l'arrivée. Restent : session, profil, anti-abus, Realtime, révision (4 à 5 appels).
- **Revues** : `security-auditor` sans finding bloquant ni important (droits des deux fonctions
  identiques aux fonctions sœurs, rien de nouveau vers le navigateur) ; `code-reviewer` sans
  bloquant, une remarque appliquée (le schéma du contexte ne valide que ce dont la réponse se
  sert). Non couvert par un test : course finie entre les deux appels vue depuis `answerQuestion`
  (le refus `finished` de la fonction est testé seul).
