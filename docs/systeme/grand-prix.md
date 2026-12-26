---
rubrique: jeux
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
  - 'src/lib/components/class-game/**'
  - 'src/routes/(protected)/grand-prix/**'
  - 'src/routes/(protected)/dashboard/teacher/grand-prix/**'
  - 'src/routes/(public)/automaths/panier/__tests__/panier-grand-prix.svelte.test.ts'
  - e2e/verifs/grand-prix.spec.ts
  - e2e/verifs/grand-prix-b3.spec.ts
  - e2e/verifs/grand-prix-dashboard.spec.ts
  - e2e/verifs/grand-prix-demo.spec.ts
  - e2e/verifs/helpers/sons-grand-prix.ts
  - 'src/routes/(protected)/dev/grand-prix-demo/**'
  - 'static/sounds/grand-prix/**'
verifie: 2026-12-19
---

# Le Grand Prix de Phynances

> Décisions : [ADR 0051](../adr/0051-grand-prix-sixieme-forme-de-serie.md) (sixième forme de série,
> course individuelle en complément), [ADR 0052](../adr/0052-grand-prix-correction-serveur-course-ephemere.md)
> (correction par le serveur, course effacée après coup). Chantier et phase 0 :
> [course-chevaux-progress.md](../archive/course-chevaux-progress.md). Base et droits :
> [base-de-donnees.md](base-de-donnees.md) § Grand Prix ; canal : [realtime.md](realtime.md).

Le prof lance une course tirée d'une série pour une de ses classes ; les élèves rejoignent par un
code et répondent sur leur appareil ; la piste est projetée au tableau. La course est effacée par la tâche
de nuit (au plus tard le surlendemain matin) ; les traces des réponses restent.

## En clair

### Ce que ça fait

Le Grand Prix de Phynances est une **course de chevaux en classe**, tirée d'une série. Le prof la
lance et la projette au tableau ; chaque élève répond sur son appareil (téléphone, tablette ou
ordinateur). **Chaque bonne réponse fait avancer un cheval d'une foulée.** Tous ont les mêmes
questions, dans le même ordre, mais **chacun va à son rythme** : ce n'est pas un concours de
vitesse sur une même question.

Deux formes de course :

- **Par écuries** (2 à 6) : chaque élève est placé, à son arrivée, dans l'écurie la moins remplie
  (Sandomir, Sinusborg, Turingrad, Lobatchevsk, Cracovenn, Empoche-les-Bains). Les bonnes réponses
  de tous les cavaliers d'une écurie font avancer son cheval. La ligne d'arrivée grandit avec
  l'écurie (3, 5 ou 8 bonnes réponses par cavalier en moyenne, selon la longueur choisie) : une
  petite écurie n'est pas désavantagée.
- **Individuelle** : chacun son cheval, **8 cavaliers au plus**, 2 au moins. Le premier à sa ligne
  gagne (5, 10 ou 15 bonnes réponses).

**Une mauvaise réponse fait trébucher le cavalier** : pendant 3 secondes il ne peut plus répondre,
et la bonne réponse s'affiche sur une carte retournée ; puis « Repartir » et la question suivante.
Au lancement, la course tire d'avance au moins 120 questions : la série répétée, avec d'autres
nombres à chaque tour, et **chaque tour mélangé** (toutes les lignes de la série y sont, dans un
ordre tiré au hasard) : une course relancée sur la même série ne reprend pas le même enchaînement.
Si un cavalier les épuise, elles reprennent au début.

**Au tableau, jamais un prénom** : chaque élève reçoit un **nom de course** tiré au hasard
(« Comète Pifométrique », « Gidouille Volante »…). Le tableau montre l'attente, puis la piste
avec un commentaire (« Et ils sont partis ! », « … prend la tête ! », « Dernière ligne droite pour
… ! »), puis un **photo-finish** et un **podium**. Le tableau **fait du bruit** : bips du compte
à rebours, trompette au départ, fond de foule, sabots quand un cheval avance, hourra quand un
cheval prend la tête ou entre dans la dernière ligne droite, clameur et fanfare à l'arrivée. Les
appareils des élèves restent muets. Une **foule** remplit les tribunes au-dessus de la piste : en
course par écuries, chaque écurie a sa tribune à ses couleurs, qui sautille quand son cheval avance
et se lève quand il prend la tête ; une ola fait le tour du stade ; à l'arrivée, la tribune
gagnante fête sous les confettis, et la piste reste quelques secondes avant la photo-finish. En
course individuelle, la foule est mêlée : elle fête la course, jamais un élève contre un autre. La première écurie (ou le premier cavalier) à
sa ligne gagne ; les autres se classent selon la part de piste parcourue.

**L'élève ne voit ni la piste ni son rang pendant la course** : il suit son cheval au tableau. À
l'arrivée, son appareil lui montre son bilan, que lui seul voit : sa place (celle de son écurie
dans une course par écuries), les foulées qu'il a apportées et ses bonnes réponses.

**Chaque réponse compte comme du travail**, comme dans les autres formes de série : elle fait
avancer la maîtrise de la notion et ses révisions espacées (pour une question rattachée à un
point du programme). Ni gidouille ni récompense.

**La course est effacée** la nuit qui suit (au plus tard le surlendemain matin). Seules restent
les réponses de chaque élève, comptées dans son suivi. La revue des questions difficiles part
avec elle : elle se fait en classe, à l'arrivée.

### Comment s'en servir

**Le prof** :

1. Depuis « Mes séries » (bouton « Lancer ») ou le panier (« Commencer »), choisir la carte
   **« Grand Prix »**. Le panier part tel quel, sans être enregistré : la course s'appelle alors
   « Ma série ». Les cartes de cours sont retirées (elles ne se corrigent pas) ; un panier qui n'a
   que des cartes de cours ne peut pas lancer de course. Les **défis** (blocs `rayer`, `traverser`,
   `labyrinthe`, `tortue`, `motif`, `robot` : `CHALLENGE_KINDS` de `src/lib/class-game/rules.ts` ;
   et les épures, figures à compléter à budget de gestes),
   trop longs pour le rythme d'une course, ne sont jamais tirés ; une série de défis seuls est
   refusée au lancement, et le message nomme ses défis. Ou, plus court, depuis le **tableau de
   bord** : bouton **« Grand Prix »** de la carte « Ma classe », pour la classe choisie. Une
   fenêtre demande **quelle série** (les plus récentes en premier, avec une recherche sur le
   titre), puis la fenêtre de lancement s'ouvre, classe déjà choisie. Si la classe a déjà une
   course en cours, le bouton y mène tout droit ; si elle a une bataille contre le Czar en cours,
   un message le dit, avec un lien vers elle. Une classe sans élève a le bouton grisé.
2. Dans la fenêtre « Grand Prix de Phynances » : la **classe**, la **course** (« Par écuries » ou
   « Individuelle »), le **nombre d'écuries**, la **longueur de la piste** (« Courte »,
   « Normale », « Longue »). En individuelle, une classe de plus de 8 élèves est signalée : seuls
   les 8 premiers à taper le code courront, et un bouton propose de faire courir toute la classe
   par écuries. Puis « Ouvrir les écuries » ou « Ouvrir la piste ».
3. Le tableau s'ouvre : le **code** à 4 signes, un **QR code**, l'adresse à taper, les cavaliers
   qui arrivent. « Plein écran » met le tableau seul à l'écran. **« Donner le départ »** dès
   2 cavaliers : 3, 2, 1, partez. Personne ne peut plus entrer. Le bouton **« Son »** coupe ou
   rend l'ambiance sonore ; le choix est retenu sur cet ordinateur, et vaut aussi pour la
   bataille contre le Czar.

<!-- capture: /dashboard/teacher/grand-prix/9a000000-0000-4000-8000-000000000001 compte=prof zone="section[aria-label='Tableau de la course']" -->

![Le tableau projeté avant le départ : le code, le QR code, et trois écuries avec les noms de course de leurs cavaliers](images/grand-prix-attente.webp)

4. Pendant la course : **« Arrêter la course »** termine tout de suite (gagne la plus grande part
   de piste parcourue) ; **« Abandonner »** annule et efface la course (les réponses déjà
   données restent dans le suivi des élèves). Les deux se confirment.
5. À l'arrivée : photo-finish, podium, puis **« Revenir sur les questions difficiles »** (les
   moins réussies d'abord, avec le nombre de réponses justes, sans nom) ou **« Voir les questions
   et corrections »** (dans l'ordre de la course). On retourne une carte pour montrer sa
   correction à la classe. « Nouvelle course » ramène aux séries.

Si des élèves ont signalé des questions, « N signalements de question » s'affiche sous le titre
du tableau ; le détail arrive dans la page des rapports de bug, au nom du prof.

**L'élève** :

1. Tuile « Grand Prix » de son tableau de bord, carte « Grand Prix » de la page des jeux, ou QR
   code du tableau (le code est alors déjà rempli). Il tape le **code affiché au tableau**, puis
   **« Monter en selle »**.

<!-- capture: /grand-prix compte=eleve -->

![La page « Rejoindre la course » sur téléphone : le code affiché au tableau, puis « Monter en selle »](images/grand-prix-rejoindre.webp)

2. Il découvre son nom de course et son écurie, puis « Attends le départ… ».

<!-- capture: /grand-prix/9a000000-0000-4000-8000-000000000001 compte=eleve -->

![L'attente du départ sur le téléphone de l'élève : son cheval, son nom de course et son écurie](images/grand-prix-eleve-attente.webp)

3. Au départ, les questions arrivent une à une : « +1 foulée » quand c'est juste, « Ton cheval a
   trébuché ! » quand c'est faux.
4. « Signaler cette question » sous une question qui semble fausse : elle est signalée et
   **sautée** (ni juste ni fausse), la première fois ; si elle revient au tour suivant, il y
   répond. Sous la correction d'un trébuchement, elle est seulement
   signalée.
5. À l'arrivée, son bilan. Si le prof abandonne : « Course annulée par ton prof ».

Un élève qui recharge sa page ou perd le réseau reprend sa course où il en était, trébuchement
compris. Après le départ, un retardataire lit « La course est partie, tu courras la prochaine ».

Une course n'accepte que les élèves de la classe choisie, connectés à leur compte. Le prof ne
peut pas courir lui-même. Une classe n'a qu'**une partie ouverte à la fois**, Bataille contre le
Czar comprise : la fenêtre de lancement le dit et propose d'y aller.

**L'admin** : rien de particulier. L'effacement de la nuit apparaît dans l'historique des tâches
planifiées, en échec s'il a raté.

### Les décisions et pourquoi

Décidé par David le 2026-12-10 (ADR 0051 et 0052), complété ensuite :

- **Une forme de série de plus**, pas un jeu à part : le Grand Prix se lance d'une série, comme
  les autres formes. Le nom vient du Cheval à Phynances, gouverneur de la Pifométrie dans le lore.
- **Lancé par le prof, en classe** : pas d'appariement libre entre élèves à toute heure.
- **Chacun à son rythme**, plutôt qu'une même question pour tous où le plus rapide avancerait le
  plus.
- **Une mauvaise réponse fait trébucher**, plutôt que rien, ou un recul du cheval : quelques
  secondes de pause et la correction sous les yeux.
- **Des écuries pour toute la classe**, plutôt qu'un cheval par élève : 30 couloirs au tableau
  seraient illisibles. La course individuelle est plafonnée à 8 pour la même raison (2026-12-10).
- **Jamais un prénom au tableau**, ni le pseudo Chiphre : un nom de course au hasard. Le bilan
  personnel reste sur l'appareil de l'élève.
- **Le prof non plus ne voit pas, à l'écran, quel élève se cache derrière un nom de course**
  (voulu, confirmé par David le 2026-12-15), même si les droits de la base le lui permettraient
  (ADR 0052).
- **Pas de rang sur l'appareil de l'élève pendant la course** : la course se suit au tableau.
- **Aucune gidouille**, même pour le podium.
- **Le serveur corrige les réponses**, pas l'appareil de l'élève : un tricheur gâcherait la
  course de toute la classe.
- **Les réponses comptent dans le suivi** : ce n'est pas « qu'un jeu », c'est du vrai travail sur
  la série.
- **La course est effacée après coup** ; pas d'historique des courses pour le prof (qui a couru
  dans quelle écurie, combien de foulées) : moins de données gardées sur des mineurs.
- **Lancer depuis le panier sans enregistrer la série** (2026-12-11).
- **Une seule partie ouverte par classe**, Grand Prix et Bataille contre le Czar confondus
  (2026-12-13).
- **Un signalement vient de l'élève, mais le rapport part au nom du prof** (2026-12-12) :
  l'élève relirait sinon, dans « Mes rapports », la réponse attendue de la question.
- **Une ambiance sonore au tableau seulement** (2026-12-18) : de vrais enregistrements libres de
  droits (CC0) plutôt que des sons fabriqués, qui sonnent faux pour une foule ; **son actif par
  défaut** ; un **fond de foule** pendant toute la course. Pas un hourra par foulée : à 30 élèves,
  ce serait une bouillie sonore.

### Ce qu'on pourrait améliorer

- **La charge sur la base** : le 2026-12-11, une course à 11 comptes a ralenti Supabase pour
  tout le monde. Une réponse est passée de 16 à 12 appels (2026-12-13). Il reste à observer une
  vraie course en classe avant de décider d'aller plus loin (reporter les cartes de révision à la
  fin de la course, ce qui demande de garder les réponses une à une ; alléger le compteur anti-abus ou la vérification de session : ces deux
  derniers points touchent à la sécurité et restent à David).
- **Une salle d'attente oubliée bloque sa classe** jusqu'à environ 28 h, le temps de l'effacement
  de la nuit ; le prof peut l'abandonner lui-même pour en relancer une.
- **Le rapport d'une question signalée ne contient pas la réponse de l'élève** : le serveur ne la
  garde pas.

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
RLS, tirage par tours mélangés, correction par le serveur, trace et révision, correction montrée après une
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
- **Lancer du tableau de bord prof** (chantier `grand-prix-dashboard`, phase 0 du 2026-12-18) :
  boutons « Grand Prix » et « Czar » de la carte « Ma classe » (`TeacherDashboard.svelte`, grisés
  sans élève) → `ClassGameLauncher` (`src/lib/components/class-game/`), monté au clic pour la
  classe choisie. Il lit `GET /api/teacher/classes/[classId]/class-game?game=grand_prix|czar`
  (prof seulement, Zod sur la classe et le jeu ; `readClassGameLaunch`,
  `src/lib/server/class-game/launch-context.ts`) : la partie ouverte de la classe et les séries du
  prof (`id`, `title`, `updated_at` décroissant, 1 000 au plus), tout sous la RLS du prof
  (`*_select_teacher` : ses parties seulement, sans client service ; classe inconnue : 404 — en
  mono-professeur le prof voit toutes les classes, la garde est le `teacher_id` des parties). Une bataille au sablier vide
  depuis plus de 2 s ne bloque pas un Grand Prix, comme dans `launchRace`. Suite au clic
  (`launcherOutcome`, `src/lib/class-game/launcher.ts`) : partie du même jeu → sa page ; de
  l'autre jeu → message et lien ; sinon « Quelle série ? » (`filterSeries` : casse et accents
  ignorés) → `GrandPrixLaunchDialog` ou `CzarLaunchDialog` avec `initialClassId`. Le panier n'y
  est pas proposé.
  _Vérifié le 2026-12-18._
- **Tableau projeté** `/dashboard/teacher/grand-prix/[id]` (prof de la course ; « Plein écran » met
  le tableau seul en plein écran) : attente (code, QR vers `/grand-prix?code=…`, cavaliers par
  écurie, « Donner le départ » dès 2), course (`RaceTrack` : 3-2-1, chevaux, foulées/ligne,
  commentaire, foule `RaceCrowd`), arrivée (`RacePodium` : photo-finish, podium), questions (`RaceQuestionsReview`, partagé avec la bataille contre le Czar : route, nom du jeu et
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
  « Un souci ? » joint le rang de la question (`reportSource`), jamais son modèle.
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

## Ambiance sonore

Phase 0 validée par David le 2026-12-18 (chantier `grand-prix-son`) ; son d'arrivée le 2026-12-19
(chantier `grand-prix-son-arrivee` : hennissement et « ding » écartés par David). Sur le
**tableau projeté seulement**. Ce qui sonne et quand : `src/lib/grand-prix/race-sounds.ts` (pur, testé) ; le
lecteur Web Audio : `race-audio.ts`.

| Moment                                  | Son                                                                                                                                                                                                                                          |
| --------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Arrivée d'un élève (salle d'attente)    | sabots au pas (1 s) ; au plus un toutes les `ARRIVAL_GAP_MS` (1,5 s) : 30 élèves qui scannent ensemble ne font pas une bouillie ; aussi pour des cavaliers découverts par une relecture (un seul son) ; rien pour ceux déjà là à l'ouverture |
| Départ                                  | 3 bips synthétisés au rythme du 3-2-1 (`COUNTDOWN_STEP_MS`), trompette sur « Partez ! »                                                                                                                                                      |
| Course                                  | fond de foule en boucle (fondu à l'entrée et à la sortie), tant que la piste est affichée                                                                                                                                                    |
| Foulée                                  | extrait de 0,9 s des sabots, pris au hasard ; au plus un toutes les `HOOVES_GAP_MS` (350 ms)                                                                                                                                                 |
| Prise de tête, dernière ligne droite    | hourra, au plus un toutes les `CHEER_GAP_MS` (2,5 s)                                                                                                                                                                                         |
| Arrivée avec un gagnant                 | clameur et fanfare, une seule fois même si l'arrivée est annoncée deux fois                                                                                                                                                                  |
| Course arrêtée sans gagnant, abandonnée | silence                                                                                                                                                                                                                                      |

- **Fichiers** : `static/sounds/grand-prix/*.m4a` (AAC mono 64 kbit/s, 490 Ko en tout), chargés à
  l'ouverture du tableau ; sources, auteurs et licence CC0 dans `CREDITS.txt` du même dossier.
- **Déblocage** : un navigateur ne joue rien avant un geste. Le clic sur « Donner le départ », le
  bouton « Son » ou n'importe quel clic ou touche de la page débloque le son (utile après un
  rechargement en pleine course).
- **Onglet caché** : silence, et rien ne s'accumule pour être joué au retour.
- **Réglage** : clé `grand-prix-son` du `localStorage` (`on`/`off`), actif sans réglage ; stockage
  refusé : actif, et rien ne casse. La bataille contre le Czar lit et écrit la même clé : un seul
  réglage pour les deux jeux ([bataille-czar.md](bataille-czar.md#ambiance-sonore-et-effets)).
- Sans Web Audio, ou un fichier qui ne se décode pas : ce son manque, la course continue.

## Foule des tribunes

Phase 0 validée par David le 2026-12-18 (chantier `grand-prix-foule`, maquette « B + C »). Sur le
**tableau projeté seulement**, sans lien avec le son (elle réagit son coupé). Qui réagit et
comment : `src/lib/grand-prix/race-crowd.ts` (pur, testé) ; le dessin : `RaceCrowd.svelte`
(spectateurs en SVG, décoratifs, `aria-hidden`), dans la bande des tribunes de `RaceTrack` (26 % de
la hauteur, à la place de l'ancien ciel ; chrono et « Grand Prix » sur le toit).

| Moment                      | Par écuries (une tribune par écurie, fanion)                                                      | Individuelle (foule mêlée)                  |
| --------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| Avant et pendant la course  | ondule doucement                                                                                  | idem                                        |
| Compte à rebours            | toute la foule se penche puis se relève                                                           | idem                                        |
| Foulée                      | la tribune de l'écurie sautille, au plus une fois par `STAND_HOP_GAP_MS` (600 ms) **par tribune** | quelques spectateurs au hasard, même limite |
| Prise de tête               | ola de gauche à droite, la tribune du meneur rebondit ; au plus une ola par `OLA_GAP_MS` (2,5 s)  | ola                                         |
| Dernière ligne droite       | la tribune debout, l'ola tourne en boucle ailleurs                                                | ola en boucle                               |
| Arrivée avec un gagnant     | tribune gagnante en fête sous les confettis, les autres applaudissent, flashs                     | fête générale, confettis partout            |
| Course arrêtée sans gagnant | podium tout de suite                                                                              | idem                                        |

- **Pas de tribune par cavalier en individuelle** : un couloir y est un élève ; une tribune qui
  reste assise derrière un élève en difficulté le montrerait à toute la classe.
- **Aucune réaction aux mauvaises réponses** (le tableau ne les montre pas).
- **Bulles** (« Vas-y C ! », « Allez C, allez ! », « On a gagné ! ») : une à la fois, aux temps
  forts seulement, s'effacent après 3 s.
- **Arrivée vue en direct avec un gagnant** : la piste reste `CELEBRATION_MS` (4 s) avant la
  photo-finish. Page rechargée après l'arrivée : photo-finish directement.
- **Photo-finish** (`RacePodium`, V335 et V336, David, 2026-12-19 et 2026-12-20) : les deux
  premiers chevaux l'un au-dessus de l'autre dans leurs couloirs, tournés vers une ligne d'arrivée
  verticale ; le gagnant a le nez sur la ligne, le second recule selon l'écart. L'écart
  (`photoFinishGap`, `display.ts`) se compte en **foulées en individuelle** (la course s'arrête au
  premier arrivé : 1 foulée = « d'une encolure », 2 = « d'une longueur », 3 et plus = « de
  plusieurs longueurs ») et en **part de piste par écuries** (moins de 4 % = encolure, moins de
  10 % = longueur). Une course **arrêtée
  par le prof** a un gagnant dès qu'un cheval a avancé (celui qui a parcouru la plus grande part de
  sa piste) : elle se fête comme une arrivée, comme le podium et le son le font déjà (décision de
  David, 2026-12-18).
- **Une ola n'est pas coupée** par une foulée : sa tribune ne sautille qu'après `OLA_BUSY_MS`
  (2,5 s), `OLA_UP_BUSY_MS` (4,5 s) pour celle du meneur, qui rebondit après la vague. Chaque
  réaction finie, la foule se remet à onduler.
- **Moins de mouvement** demandé : foule immobile, sans flashs ni confettis ; une bulle reste
  affichée jusqu'à la suivante.

## Mise en scène du tableau

Commentaire du speaker, compte à rebours, galop des chevaux, foule, son et fête de l'arrivée
vivent dans **`src/lib/grand-prix/race-board-show.svelte.ts`** (classe `RaceBoardShow`, testée),
commun au vrai tableau et à la démonstration : les deux pages ne disent que ce qui arrive
(`start`, `stride`, `finish`) ; l'état de la course (écuries, foulées, statut) reste à elles.

## Démonstration sans élèves

Phase 0 validée par David le 2026-12-19 (chantier `grand-prix-demo`). **`/dev/grand-prix-demo`**
(mise au point : admin, ou prof en mode administration ; donc aussi en prod, pour essayer le vrai
projecteur) montre le vrai tableau (`RaceLobby`, `RaceTrack`, `RacePodium`, même mise en scène,
même bouton « Son »), piloté par des **élèves imaginaires**. **Rien en base**, aucun compte
d'élève, aucune requête vers l'API du Grand Prix, aucune question.

- **Réglages** : « Par écuries » (2 à 6 écuries, 4 par défaut ; 2 à 35 élèves, 25 par défaut) ou
  « Individuelle » (2 à 8 élèves, 8 par défaut, comme la vraie course) ; longueur (vraies lignes
  d'arrivée) ; issue « Au hasard », « Arrivée serrée », « Une écurie écrase la course ». Changer un
  réglage vide la salle d'attente.
- **Durée** : le gagnant franchit la ligne en 1 min 30, 2 min 30 ou 4 min (courte, normale,
  longue), quel que soit le nombre d'élèves : ce sont les élèves imaginaires qui répondent plus
  ou moins vite.
- **Déroulé** : « Faire entrer les élèves » (ils arrivent un par un en 6 s, dans l'écurie la moins
  remplie ou un couloir libre, comme `grand_prix_join` ; le clic débloque aussi le son) →
  « Donner le départ » → chacun répond à son rythme, avec des pauses → arrivée (fête,
  photo-finish, podium) → « Rejouer ». Pendant la course : « Accélérer ×4 » (après le 3-2-1 ; le
  chrono aussi) et « Arrêter la course » (sans confirmation ; le cheval en tête gagne, comme en
  vrai). Pas d'« Abandonner ». Le podium remplace les boutons des questions par « Rejouer »
  (`RacePodium`, prop `actions`).
- **Erreurs** : un élève imaginaire se trompe de temps en temps et perd le trébuchement
  (`STUMBLE_SECONDS`) ; le tableau ne le montre pas, son cheval avance seulement moins vite, comme
  au vrai tableau (une erreur n'est jamais annoncée).
- **Issues** : au hasard, l'écurie la plus rapide gagne et les autres finissent à la part de piste
  que leur rythme leur donne ; arrivée serrée, les deux plus rapides au coude à coude, le second
  à une foulée de la ligne ; écrasement, les autres n'ont pas fait les deux tiers.
- **Code affiché** : `DEMO`, qui ne peut pas être celui d'une vraie course (le « O » n'est pas
  dans l'alphabet des codes) ; le QR mène à un code refusé.
- **Simulateur** : `src/lib/grand-prix/demo.ts` (pur, testé).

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
écuries entière et une course individuelle, captures `.captures/verifs/grand-prix/` ; un espion
posé sur Web Audio y relève les sons joués, reconnus à la durée de leur fichier, et le bouton
« Son » retenu après rechargement) ; `e2e/verifs/grand-prix-b3.spec.ts` : un tableau de signes rempli
survit à une relecture de l'état, puis part juste (vrai modèle publié de la base locale) ;
`e2e/verifs/grand-prix-dashboard.spec.ts` : boutons du tableau de bord prof (séries récentes en
premier, recherche, classe déjà choisie, course ouverte rejointe, Czar bloqué par la course).
`e2e/verifs/grand-prix-demo.spec.ts` : la démonstration (écuries, individuelle serrée, arrêt,
sons, aucune requête vers l'API ; captures `.captures/verifs/grand-prix-demo/`) ; l'espion des
sons est commun (`e2e/verifs/helpers/sons-grand-prix.ts`).
Lancement du tableau de bord : `src/lib/class-game/__tests__/launcher.test.ts`,
`src/lib/server/class-game/__tests__/launch-context.test.ts`,
`src/routes/api/teacher/classes/[classId]/class-game/__tests__/server.test.ts`.
