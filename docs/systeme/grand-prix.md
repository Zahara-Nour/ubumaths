---
couvre:
  - supabase/migrations/20261210123758_grand_prix_effacement_nocturne.sql
  - supabase/migrations/20261210140238_grand_prix_effacement_echec_visible.sql
  - tests/integration/grand-prix-effacement.test.ts
  - 'src/lib/grand-prix/**'
  - 'src/lib/server/grand-prix/**'
  - 'src/lib/server/class-game/**'
  - 'src/lib/class-game/**'
  - src/lib/server/validation/grand-prix.ts
  - 'src/routes/api/grand-prix/**'
  - 'src/lib/components/grand-prix/**'
  - 'src/routes/(protected)/grand-prix/**'
  - 'src/routes/(protected)/dashboard/teacher/grand-prix/**'
  - 'src/routes/(public)/automaths/panier/__tests__/panier-grand-prix.svelte.test.ts'
  - e2e/verifs/grand-prix.spec.ts
  - e2e/verifs/grand-prix-b3.spec.ts
verifie: 2026-12-13
---

# Le Grand Prix de Phynances — course de chevaux en classe

> Décisions : [ADR 0051](../adr/0051-grand-prix-sixieme-forme-de-serie.md) (sixième forme de série,
> course individuelle en complément), [ADR 0052](../adr/0052-grand-prix-correction-serveur-course-ephemere.md)
> (correction par le serveur, course effacée après coup). Chantier et phase 0 :
> [course-chevaux-progress.md](../archive/course-chevaux-progress.md). Base et droits :
> [base-de-donnees.md](base-de-donnees.md) § Grand Prix ; canal : [realtime.md](realtime.md).

Le prof lance une course tirée d'une série pour une de ses classes ; les élèves rejoignent par un
code et répondent sur leur appareil ; la piste est projetée au tableau. La course est effacée par la tâche
de nuit (au plus tard le surlendemain matin) ; les traces des réponses restent.

## Deux formes

- **Écuries** (`teams`, 2 à 6) : élèves répartis dans l'écurie la moins remplie ; la ligne d'une
  écurie vaut la longueur × ses cavaliers (3, 5 ou 8 bonnes réponses par cavalier en moyenne).
- **Individuelle** (`solo`, 8 cavaliers au plus) : un couloir par cavalier (une « écurie » d'un
  seul) ; ligne de 5, 10 ou 15 bonnes réponses.

Règles partagées par le serveur et les écrans : `src/lib/grand-prix/rules.ts` (longueurs, noms
des écuries, noms de course, classement par part de piste parcourue).

## Le serveur

`src/lib/server/grand-prix/race.ts`, appelé par les routes `/api/grand-prix/**` (`http.ts` : acteurs
de la session, erreurs) :

Ce qui ne tient pas au Grand Prix vit dans `src/lib/server/class-game/questions.ts`, partagé avec
la Bataille contre le Czar ([ADR 0056](../adr/0056-bataille-contre-le-czar-septieme-forme-de-serie.md)) :
code d'accès (`src/lib/class-game/rules.ts`), composition (série ou panier) et modèles relus sous
RLS, tirage par tours, correction par le serveur, trace et révision, correction montrée après une
erreur. Chaque jeu y passe ses erreurs (`GameErrors`) : le Grand Prix lève toujours
`GrandPrixError`.

| Route                                | Qui               | Ce qu'elle fait                                                                                                                                                                                          |
| ------------------------------------ | ----------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `POST /api/grand-prix`               | prof              | Lance d'une série (`seriesId`) ou du panier (`items`, bornes d'une série enregistrée), jamais des deux : questions tirées par tours (120 au moins), écuries, code ; classe déjà en course → cette course |
| `POST /api/grand-prix/join`          | élève             | Rejoint par le code (membre actif de la classe, au lobby) ; déjà inscrit → sa place                                                                                                                      |
| `GET /api/grand-prix/[id]/me`        | cavalier          | Son état : écurie, nom de course, question en cours, trébuchement, bilan de fin                                                                                                                          |
| `POST /api/grand-prix/[id]/start`    | prof de la course | Départ : écuries vides retirées, lignes figées                                                                                                                                                           |
| `POST /api/grand-prix/[id]/answer`   | cavalier          | Réponse corrigée par le serveur : foulée, ou trébuchement et correction montrée                                                                                                                          |
| `POST /api/grand-prix/[id]/flag`     | cavalier          | Signale une question (`{ position }` seul) : rapport de bug composé par le serveur (`flag-report.ts`) au nom du prof ; question en cours sautée, question passée signalée seulement                      |
| `POST /api/grand-prix/[id]/stop`     | prof de la course | Arrête : gagne la plus grande part de piste parcourue                                                                                                                                                    |
| `GET /api/grand-prix/[id]`           | prof de la course | Tableau : état, code, écuries, cavaliers (écurie et nom de course, jamais un identifiant d'élève)                                                                                                        |
| `GET /api/grand-prix/[id]/questions` | prof de la course | Course finie : questions répondues, correction, réussite (justes / fausses, sans nom) ; sinon 409                                                                                                        |
| `DELETE /api/grand-prix/[id]`        | prof de la course | Abandonne : course effacée, puis annoncée ; les traces restent                                                                                                                                           |

**Une seule partie ouverte par classe, Bataille contre le Czar comprise** (décision de David du
2026-12-13, ADR 0056) : le trigger `class_game_one_open_per_class` refuse (`23P01`) une course
quand la classe a une bataille non finie ([base-de-donnees.md](base-de-donnees.md)). `launchRace`
le vérifie avant de tirer les questions, et traduit aussi le `23P01` d'un lancement simultané :
**409 « Cette classe a une bataille contre le Czar en cours »**, avec `openGame: { kind: 'czar', id }`
(l'écran peut y renvoyer). Une bataille au sablier vide depuis plus de 2 s ne bloque pas : le
trigger la termine avant l'insertion. La bataille fait de même dans l'autre sens
(`openGame: { kind: 'grand_prix', id }`).

Écritures en service_role par les fonctions `grand_prix_*` (verrou de la course). Chaque réponse
laisse une trace `skill_attempts` au lieu `grand_prix` et une révision (FSRS), comme les autres
formes de série ; aucune séance `test_sessions` (réservées aux évaluations ; écart avec la phase 0
de la PR 2 accepté par David le 2026-12-10). Ni gidouille ni XP. Chaque réponse compte aussi dans
la réussite de sa question (`grand_prix_questions.correct_count` / `wrong_count`, sans nom).

**Une réponse = deux appels à la base** autour de la correction, qui reste faite par le serveur
(ADR 0052 ; chantier `grand-prix-requetes`, migration `20261213113034`, test
`tests/integration/grand-prix-reponse-deux-appels.test.ts`). `grand_prix_answer_context` lit le
rang du cavalier, la course, et la question à corriger (seulement si la course est partie et que
c'est bien son rang ; pas cavalier → rien). `grand_prix_answer` enregistre le verdict et rend la
suite : la question suivante, ou à l'arrivée le classement et les compteurs du cavalier (bilan et
annonce de fin sans relecture). Les deux sont réservées à `service_role`.

**Signaler une question** (chantier `grand-prix`, PR B, phase 0 validée par David le 2026-12-11,
accès le 2026-12-12) : le navigateur n'envoie que le rang ; le serveur compose le rapport
(`src/lib/server/grand-prix/flag-report.ts` : modèle et lien de son éditeur, graine de la ligne
tirée, variation, variables, énoncé, réponse attendue, course et rang) et `grand_prix_flag` l'écrit.
Le même `composeFlagReport` sert à la Bataille contre le Czar (`game: 'czar'` : « Bataille contre
le Czar » dans le titre, `source: 'czar'` et `battleId` dans le contexte ; Grand Prix par défaut).
**Un rapport par question tirée** (un tour suivant compte sur le même), catégorie « Erreur de
contenu », **auteur : le prof de la course** (l'élève relirait graine et réponse attendue dans « Mes
rapports ») ; un élève compte une fois par question ; titre « … (N élèves) », jamais un nom. Rang
= question en cours → **sautée**, ni juste ni fausse, **au premier signalement de l'élève seulement** (au tour suivant, déjà signalée : 409, il y répond ; audit C1, décision du 2026-12-12) ; rang passé → signalée seulement ; rang non
atteint → 400 ; pendant un trébuchement, la question en cours ne se saute pas (409). La réponse de
l'élève n'est pas dans le rapport : le serveur ne la garde pas. Aucune page ne rejoue une graine :
le rapport donne le lien de l'éditeur, la graine en texte.

## Les écrans

Phase 0 validée par David le 2026-12-10 ([course-chevaux-progress.md](../archive/course-chevaux-progress.md)
§ Phase 0 de la PR 3). Règles d'affichage pures : `src/lib/grand-prix/display.ts` (casaques des
8 couloirs, nom d'un couloir, classement d'arrivée, photo-finish, questions difficiles) ; écoute du
canal : `src/lib/grand-prix/race-channel.ts`. Composants : `src/lib/components/grand-prix/`
(habillage `grand-prix.css`, importé par les pages du jeu seulement).

- **Lancer** : « Mes séries » ou le panier (« Ma série », `/automaths/panier`) → « Lancer » /
  « Commencer » → carte « Grand Prix » (prof seulement, `TestModeDialog` prop `onGrandPrix` ;
  classes chargées par `loadGrandPrixClasses`) → `GrandPrixLaunchDialog` (prop `source` : série
  enregistrée ou panier) : classe, forme, écuries, longueur ; en individuelle, une classe de plus
  de 8 élèves est signalée (renvoi aux écuries). Une classe qui a déjà une course non finie y est
  ramenée. Depuis le panier, la série n'est pas enregistrée : le panier part tel quel (lignes à 0
  répétition exclues), la course s'appelle « Ma série » et n'a pas de série liée ; un panier de
  cartes de cours seulement rend la carte indisponible (`classGameDisabledReason`, la même pour la
  carte de la bataille contre le Czar). Une bataille contre le Czar ouverte dans la classe : 409
  `openGame`, message et lien « Aller à la bataille » dans la fenêtre ([bataille-czar.md](bataille-czar.md)).
- **Tableau projeté** `/dashboard/teacher/grand-prix/[id]` (prof de la course ; « Plein écran » met
  le tableau seul en plein écran) : attente (code, QR vers `/grand-prix?code=…`, cavaliers par
  écurie, « Donner le départ » dès 2), course (`RaceTrack` : 3-2-1, chevaux, foulées/ligne,
  commentaire), arrivée (`RacePodium` : photo-finish, podium), questions (`RaceQuestionsReview`, partagé avec la bataille contre le Czar : route, nom du jeu et
  bouton de retour en props :
  « les moins réussies d'abord », question à moins de 2 réponses non classée, ou ordre de la course ;
  la carte se retourne pour montrer la correction). « Arrêter la course » et « Abandonner » se
  confirment. Les foulées gardent le maximum reçu ; l'état est relu à la jonction du canal et au
  retour au premier plan.
- **Élève** : `/grand-prix` (adresse annoncée au tableau, code rempli par le QR ; tuile « Grand Prix »
  du tableau de bord élève ; carte de la page Jeux `/games`, retour vers elle par `?depuis=jeux`) → `/grand-prix/[id]`
  : nom de course et écurie, « Attends le départ… », la question (`QuestionCard`, réponse envoyée au
  serveur), « +1 foulée », trébuchement (cheval qui trébuche, correction en flash-card retournée,
  compte à rebours, puis « Repartir »), bilan de fin (place, foulées, bonnes réponses). Ni piste ni
  rang pendant la course. Course abandonnée : « Course annulée par ton prof ». « Signaler cette
  question » sous la question (signalée et sautée, question suivante aussitôt) et sous la
  correction d'un trébuchement (signalée, le bouton disparaît) ; toast « Question signalée, merci ».
- **Compteur du prof** : « N signalements de question » à côté du titre du tableau, dès le premier
  (annonce `flagged`, relu avec le tableau, `RaceBoard.flagCount`) ; le détail est dans la page des
  rapports de bug.
- **Relecture de l'état** de l'élève (`/me`, toutes les 12 s, au départ, à l'arrivée, au retour au
  premier plan) : jamais en arrière (`refreshedRider`, `display.ts`). Côté serveur : `/me` = 1 lecture de la course avec son cavalier, puis la question (ou les écuries) ; le tableau du prof = 1 lecture de la course avec classe, cavaliers et écuries, puis le compte des signalements. Si la question n'a pas changé, la
  page met à jour les autres champs **sur place** et garde l'objet question affiché : un objet neuf,
  même identique, remet à zéro les réponses de `QuestionCard`. Avant le 2026-12-12, un tableau de
  signes de 7 à 10 cases, plus long à remplir que 12 s, se vidait sans cesse et l'élève ne pouvait
  plus répondre (B3 du chantier `grand-prix`).

**Requête refusée** (`raceFailureMessage`, `src/lib/grand-prix/display.ts`) : le `{ error }` du
serveur prime (409, 400, 503 « Le serveur est lent ») ; un **401** dit « session perdue,
reconnecte-toi » (élève) ou « Session expirée » (prof), une seule fois même pendant les
relectures ; sinon « indisponible ». Avant le 2026-12-11, un 401 disait « indisponible » et le
prof réessayait en vain d'arrêter une course.

## Annonces

`announce.ts` diffuse sur le canal privé `grand-prix:<id>` (REST Realtime, `private: true`, par
l'annonceur commun aux jeux de classe `src/lib/server/class-game/announce.ts`, typé par jeu) :
`rider_joined`, `started`, `strides`, `finished`, `abandoned`, `flagged` (nombre de signalements
de la course, sans rang) — jamais un identifiant d'élève ni une
réponse. Non bloquantes ; elles peuvent arriver dans le désordre : un écran garde le **maximum** des
foulées reçues.

## Effacement nocturne

`purge_grand_prix_races()` (migration `20261210123758_grand_prix_effacement_nocturne.sql`) efface
les courses **finies depuis plus de 2 h** et les courses **jamais finies** (salle d'attente ou en
cours) **créées depuis plus de 4 h** (décisions B et D de David, 2026-12-10) ; écuries, cavaliers et
questions (réussite par question comprise) partent par cascade. Restent les traces
(`skill_attempts` au lieu `grand_prix`, sans lien vers la course) et les révisions.

Pas de cron à part : c'est l'étape 4 de `run_cleanup_all()` (pg_cron `cleanup-all`, chaque jour à
2 h UTC ; [serveur.md § 3](serveur.md#3-tâches-planifiées)). Chaque étape a son propre bloc
d'exception : une étape qui échoue n'arrête pas les autres. Si l'effacement du Grand Prix échoue,
le run est noté **`failed`** avec son message (`error_message` « Grand Prix cleanup failed: … »,
migration `20261210140238`) : visible dans l'historique des tâches (`background_job_runs`, page
`/dashboard/admin/cron`, vue `admin_job_failures`). Sinon, règle héritée du baseline : `success` dès
qu'une étape réussit. Seule exception, héritée : une erreur hors des blocs d'étape relance
l'exception et annule le run entier, qui ne reste alors que dans les journaux de pg_cron. Les métadonnées portent aussi `grand_prix_races_deleted` et
`grand_prix_success`. Depuis `20261213172204`, une étape 5 efface de même les batailles contre le
Czar, avec la même règle d'échec ([bataille-czar.md](bataille-czar.md#effacement-nocturne)) ; si
les deux échouent, les deux messages sont joints par « ; ».

Délais réels : la tâche passe une fois par nuit, à 2 h UTC. Une course finie à 16 h est effacée à
la passe suivante ; une course finie moins de 2 h avant la passe (ex. 1 h 30 UTC) attend la nuit
d'après, soit jusqu'à environ 26 h. Une salle d'attente abandonnée bloque sa classe jusqu'à environ
28 h (décision C) : le prof peut l'abandonner lui-même pour en relancer une.

Serveur seul : ni élève ni prof ne peut lancer l'effacement.

Ce que voit chacun le lendemain : le prof qui rouvre le tableau lit « Course introuvable » (404) ;
l'élève est renvoyé à « Rejoindre ». Une course effacée libère sa classe (une seule course ouverte
par classe, décision C). L'abandon par le prof (`DELETE /api/grand-prix/[id]`) efface tout de
suite.

## Tests

`tests/integration/grand-prix-base.test.ts` (droits, canal), `grand-prix-serveur.test.ts`
(fonctions), `grand-prix-parcours.test.ts` (parcours complet, tableau, réussite par question),
`grand-prix-signalements.test.ts` (signaler : saut, rapport unique au nom du prof, droits,
effacement), `grand-prix-effacement.test.ts` (effacement nocturne, seuils, traces gardées, droits, échec visible) ;
unitaires sous `src/lib/grand-prix/__tests__/` et `src/lib/server/grand-prix/__tests__/`. À
l'écran : `e2e/verifs/grand-prix.spec.ts` (base locale, eleve28 et eleve29 ; une course par
écuries entière et une course individuelle, captures `.captures/verifs/grand-prix/`) ; `e2e/verifs/grand-prix-b3.spec.ts` : un tableau de signes rempli
survit à une relecture de l'état, puis part juste (vrai modèle publié de la base locale).
