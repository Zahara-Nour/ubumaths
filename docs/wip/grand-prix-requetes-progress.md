# Chantier `grand-prix-requetes` — un Grand Prix qui demande moins à Supabase

## Reprendre ici

_Mis à jour le 2026-12-18, après l'analyse de la vraie course en classe._

- **État** : C, doublon et A en prod (v0.151.0). **Vraie course analysée le 2026-12-18**
  (section « Course en classe du 2026-12-18 ») : la course elle-même ne charge plus la base
  (0 erreur, 0 doublon de carte, 95 % des requêtes sous 90 ms). **Report des cartes : inutile.**
- **Ce qui a fait ralentir la base** n'est pas le Grand Prix : la collection des Mathoux / la
  Descente (**V317**) et la liste de tous les modèles (**V318**), au registre.
- **Prochaine action** : David a validé le 2026-12-18 un chantier `badges-legers` ([clos le 2026-12-19](../archive/wip/badges-legers-progress.md)) (V317, ouvert, phase 0 écrite ;
  badges des points en une fonction en base, phase 0 d'abord) et le correctif de V318 (liste
  des modèles). Ce chantier-ci peut être clos une fois ces deux-là ouverts.
- **En attente de David** : capture Supabase « Database → Memory » (et CPU / IOwait) du
  2026-12-18, 15 h 30 – 16 h 20, pour confirmer le swap à 16 h 09. Leviers 3 et 4 (sécurité).
- **Pièges en cours** : journaux de Supabase = données réelles d'élèves, jamais ici (chiffres
  agrégés seulement). `db:migrate` pousse toutes les migrations en attente.
- **Worktree / branche** : aucun.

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

## Mesure après C, doublon et A (2026-12-13)

**Décor** : `origin/main` à `0e42a3d9bb` (C, doublon et A mergés), base locale à jour
(`20261213113034` comprise), serveur de dev d'un worktree détaché. Même classe locale de
6 élèves, course solo courte jouée par script HTTP (3 élèves en parallèle ; la course s'arrête
à la première arrivée, donc 16 réponses par course), les deux mêmes modèles qu'à la première
mesure, trois courses. Chaque appel sortant vers la pile locale est journalisé et rattaché à sa
requête entrante. **Aucun fichier du dépôt modifié** : `globalThis.fetch` et
`http.Server.prototype.emit` enveloppés par un module chargé avec `NODE_OPTIONS=--import`
(`AsyncLocalStorage`), script et module hors dépôt. Durées = HTTP vu du serveur, base locale
au repos (ordre de grandeur seulement).

| Requête                                        | Avant      | Après     |
| ---------------------------------------------- | ---------- | --------- |
| Réponse fausse, modèle sans point du programme | 13         | **9**     |
| Réponse juste, modèle sans point du programme  | 14         | **10**    |
| Réponse juste, modèle rattaché au programme    | 16         | **12**    |
| Dernière réponse de la course (arrivée)        | 17 à 19    | 11 / 13   |
| Relecture des 12 s, élève (`me`)               | 6          | **4**     |
| Relecture des 12 s, prof (tableau)             | 9          | **4**     |
| Lancer / rejoindre / démarrer                  | 10 / 8 / 5 | 9 / 7 / 4 |
| Page de l'élève (HTML seul)                    | 8          | 5 à 7     |
| Page du prof (HTML seul)                       | 19 à 21    | 14        |

**Une réponse juste, modèle rattaché au programme, aujourd'hui (12 appels)** :

| #     | Appel                                                | ms    |
| ----- | ---------------------------------------------------- | ----- |
| 1     | `GET /auth/v1/user`                                  | 18    |
| 2     | `profiles` (une seule fois)                          | 1     |
| 3     | RPC `check_and_increment_rate_limit` (écriture)      | 3     |
| 4-5   | RPC `grand_prix_answer_context`, `grand_prix_answer` | 1 / 3 |
| 6     | diffusion Realtime (réponse juste seulement)         | 2     |
| 7     | `question_template_points`                           | 1 à 6 |
| 8-9   | `srs_card_stats` lecture puis écriture               | 1 / 3 |
| 10    | `skill_attempts` (écriture)                          | 3     |
| 11-12 | `srs_decks`, RPC `srs_ensure_programme_card`         | 1 / 1 |

- **Conforme à l'attendu de A** (16 → 12). Une réponse refusée (course finie) : 5 appels.
- **Plus aucun échec d'insertion de carte** : 0 appel en erreur sur les 3 courses, 0 ligne
  `uq_srs_cards_deck_template` dans le journal de la base.
- **Ce que le report à la fin de la course enlèverait** : les appels 7 à 12, soit 4 (modèle sans
  point) à **6** (modèle rattaché) des 10 à 12 appels d'une réponse, dont 2 à 3 écritures. Il
  resterait 6 appels par réponse (session, profil, anti-abus, les deux fonctions, diffusion),
  dont 2 écritures.
- **La session pèse désormais la moitié du temps** : ~370 ms sur ~760 ms cumulés pour les
  réponses d'une course (48 %), contre ~40 % avant. C'est le levier de sécurité (à David).
- **Relecture des 12 s, 30 élèves** : (30 × 4 + 4) / 12 ≈ 10 appels / s en continu, contre ~15.
- **Non mesuré** (inchangé) : temps SQL côté base, Realtime du navigateur, charge réelle,
  autres modèles ; les pages sont comptées sans les requêtes que le navigateur lance ensuite.

**Décision de David, 2026-12-13 (« je suis tes recos »)** : pas de report des cartes et des
traces à la fin de la course pour l'instant. On livre d'abord C, le doublon et A, puis on regarde
une vraie course en classe.

## Course en classe du 2026-12-18 (journaux de Supabase, MCP en lecture)

**Décor** : prod, machine Nano. Course finie de 15 h 39 à 15 h 42 (heure de Paris), 11 cavaliers,
124 réponses ; puis un Czar (15 h 45 – 15 h 50) ; puis une 2ᵉ course créée à 16 h 09, restée en
salle d'attente. Chiffres tirés des `edge_logs` (temps = `response.origin_time`) et des
`postgres_logs`, agrégés ; **la mémoire elle-même n'est pas lisible par les journaux**.

**La course** : 514 / 754 / 854 requêtes / min (comme le 11, mais 124 réponses en 2 min 30 :
course plus rapide). Par réponse, les appels attendus (`grand_prix_answer_context` 125,
`grand_prix_answer` 124, `srs_ensure_programme_card` 76…). **0 erreur 4xx / 5xx, 0 ligne
`uq_srs_cards_deck_template`**, temps médian 16 à 19 ms, 95 % sous 90 ms. → A, C et le doublon
ont porté ; **le report des cartes à la fin de la course ne se justifie pas**.

**Le ralentissement de 16 h 09 – 16 h 11** (David : création de la 2ᵉ course très lente, élèves
lents à la rejoindre) : toute la base a ralenti, puis est revenue d'elle-même à 16 h 12.

| Minute (Paris) | Requêtes | Médiane | 95 %   | Session (max) | Rejoindre (max) |
| -------------- | -------- | ------- | ------ | ------------- | --------------- |
| 15 h 41        | 854      | 16 ms   | 70 ms  | 0,08 s        | —               |
| 16 h 09        | 1 241    | 217 ms  | 11 s   | 4,3 s         | —               |
| 16 h 10        | 1 166    | 294 ms  | 2,5 s  | 4,5 s         | 2,2 s           |
| 16 h 11        | 307      | 1,2 s   | 10 s   | 3,3 s         | 1,9 s           |
| 16 h 12        | 121      | 25 ms   | 0,13 s | 0,08 s        | —               |

Temps de base cumulé sur ces 3 minutes : `question_template_points` 469 lectures / 1 439 s,
`student_point_state` 216 / 570 s, `srs_card_stats` 511 / 441 s (signature de
`mathoux/collection.ts` et `computePointBadges` : lectures découpées par paquets d'ids, pour
tous les points du niveau de l'élève) → **V317**. La liste publique de tous les modèles
(`/api/questions/templates/all`, 4 388 modèles, 5 pages de 1 000, compte anonyme limité à 3 s) :
22 lectures / 131 s, **8 coupées** (« canceling statement due to statement timeout », 500), non
gardées en cache, donc relues à chaque essai → **V318**.

Épisode plus court pendant le Czar (15 h 45) : 95 % à 3,7 s.

**Graphiques de Supabase (captures de David, 15 h 30 – 16 h 21)** :

- **Mémoire** : RAM totale ~400 Mo ; utilisée ~250 Mo, cache ~130 Mo ; **swap 430 à 520 Mo en
  continu** (plus que la RAM ; 150 à 250 Mo le 11), pics ~590 Mo vers 15 h 46 (Czar) et
  **~650 Mo vers 16 h 09**. Mémoire engagée 1,89 Go (pic 2,1 Go à 16 h 09) pour une limite
  ~1,4 Go : Supabase l'affiche « SEVERE ».
- **Processeur** : IOwait **73 % vers 16 h 10** (Idle ~10 %) ; 35 % vers 15 h 46 (Czar) ;
  pendant la course (15 h 39 – 15 h 42), IOwait sous 20 %.
- **Disque** : ~7 IOPS sur 3 000 et débit ~135 Ko/s sur 125 Mo/s, plats : l'attente vient du
  swap, pas des lectures de la base. Espace : 453 Mo sur 1,9 Go.
- **Connexions** : 21 à 29 sur 60 (pic vers 15 h 46), pas un goulot.
- **Réseau sortant** : 1,3 Mo/s vers 15 h 46 (Czar), 800 Ko/s vers 16 h 10.

**Cause trouvée (2026-12-18, 3ᵉ course de 16 h 24, même ralentissement)** : ce n'est ni le Grand
Prix ni le Czar, c'est le **retour des élèves sur `/dashboard`** entre deux activités. Chaque
retour calcule deux fois les badges de tous les points du niveau (`computePointBadges`) : tuile
« Ma progression » (`getNotionsProgression`, chargement de la page) et annonce du Palotin
(`BuddyWidget` → `/api/student/mathoux`). 11 élèves = 22 calculs lourds d'un coup. Même
signature à 16 h 24 (`question_template_points` 259 lectures / 917 s) et après le Czar (15 h 46).
V317 réécrit en ce sens ; pas d'écart séparé pour le Czar.

**Conclusion** : le Grand Prix allégé ne fait plus de pic. La machine est en manque de mémoire
**en permanence** (swap plus grand que la RAM) : n'importe quelle page qui lit beaucoup d'un coup
(Chatterie / Descente V317, liste des modèles V318, Czar) la fait basculer. Les correctifs de
lecture repoussent le problème ; la taille de la machine (Pro + Micro, 1 Go) reste la décision de
David.
