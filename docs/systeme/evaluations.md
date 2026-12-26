---
rubrique: eleves
couvre:
  - 'src/lib/server/series-assignments.ts'
  - 'src/lib/types/series-assignment.ts'
  - 'src/routes/(protected)/dashboard/student/series/**'
  - 'src/routes/(protected)/dashboard/teacher/{assessments,evaluation-tasks,presques-evaluations}/**'
  - 'src/routes/(protected)/dashboard/student/{assessments,competences,work}/**'
  - 'src/routes/api/{evaluations,tests,test-mode,series}/**'
  - 'src/routes/(public)/presques-evaluations/**'
  - 'src/lib/components/{test,assessments,series}/**'
  - src/lib/components/teacher/TestModeToggle.svelte
  - src/lib/stores/classroomSettings.svelte.ts
  - src/lib/utils/chime.ts
  - 'src/lib/server/{evaluations,evaluation-attempts,evaluation-breakdown,evaluation-question-errors,evaluation-trace,series,series-lines,series-python-cases,chapter-series,test-mode}.ts'
  - 'src/lib/server/validation/{evaluations,tests,parody-evaluations,chapter-series}.ts'
  - 'src/lib/types/{evaluation,evaluation-attempt,evaluation-breakdown,duration-signals,test,skills}.ts'
  - src/lib/validation/series-type.ts
  - 'src/lib/utils/{test-launch,test-score,duration-signals,browser-fullscreen}.ts'
verifie: 2026-12-13
---

# Séries, contrôles et observations

> Première doc de référence de cette zone. Le **pourquoi** est dans les journaux archivés :
> [series-formes-progress.md](../archive/wip/series-formes-progress.md) (décisions Q18-Q59, chantiers
> 4 et 5), [series-de-questions-dans-un-chapitre-spec.md](../archive/wip/series-de-questions-dans-un-chapitre-spec.md)
> (Q124-Q129), [skills-referentiel-design.md](../archive/wip/skills-referentiel-design.md) (observations,
> alors « tâches d'évaluation », observables), [progression-eleve-progress.md](../archive/wip/progression-eleve-progress.md).
> Ils décrivent l'histoire, pas le code actuel.
> Revérifiée en entier le 2026-12-08 (`verifie:`).

## En clair

### Ce que ça fait

Cette partie de l'appli fait travailler les élèves sur des **séries de questions** et note les
**contrôles en ligne**. Elle tient aussi les **observations** de compétences et les **presques
évaluations**. Le mot « évaluation » seul n'est plus employé : il désignait quatre choses
différentes.

**Une série** est une liste de modèles de questions : tel modèle, tant de questions, tant de
secondes par question. Elle n'enregistre pas des questions toutes faites : à chaque lancement, les
nombres sont tirés à neuf. Dans une même série, une question ne revient jamais deux fois, et les
variations d'un modèle sont réparties à parts égales (10 questions sur 3 variations : 4 + 3 + 3).
Le prof peut choisir quelles variations entrent dans la série, et en faire poser certaines « en
QCM » : l'élève choisit alors parmi la bonne réponse et les erreurs prévues par l'auteur du modèle.

Une série se joue sous **cinq formes** :

| Forme                  | À quoi elle sert                                                                          | Ce qui est retenu                         |
| ---------------------- | ----------------------------------------------------------------------------------------- | ----------------------------------------- |
| **En classe**          | Projeter les questions une à une devant la classe, avec un chrono par question.           | Rien.                                     |
| **Flash-cards**        | L'élève retourne chaque carte et dit lui-même s'il avait trouvé. Sans chrono.             | Chaque réponse, pour ses révisions.       |
| **Saisie**             | L'élève tape sa réponse, la carte se retourne pour le corriger. Sans chrono.              | Chaque réponse ; points pour son Palotin. |
| **Contrôle blanc**     | Une question à la fois, chacune chronométrée ; score sur 10. Pour préparer un contrôle.   | Chaque réponse ; points pour son Palotin. |
| **Course aux nombres** | Toutes les questions à l'écran, un seul temps pour tout (5 min proposées) ; score sur 10. | Chaque réponse ; points pour son Palotin. |

« Retenu » veut dire : pour un élève connecté, chaque réponse nourrit ses révisions (la révision
espacée) et le suivi du prof. Un visiteur sans compte peut jouer une série : rien n'est gardé. Dans
ces formes libres, c'est le navigateur de l'élève qui corrige.

<!-- capture: /automaths/test?modeles=%255B%257B%2522templateId%2522%253A%25220e39dbfb-cd2c-4d78-b070-7bdc1d7a62cc%2522%252C%2522quantity%2522%253A10%252C%2522delay%2522%253A20%257D%255D&mode=display compte=prof zone=".series-fullscreen .max-w-2xl" -->

![La page d'attente d'une série « En classe » : réglages, touches du clavier, « C'est parti ! »](images/serie-en-classe.webp)

**Un contrôle** est une série donnée à des élèves et **noté sur 20 par le serveur**, jamais par le
navigateur : la bonne réponse ne quitte pas le serveur tant que l'élève compose. Il se passe sous
la forme Contrôle blanc ou Course aux nombres. Chaque question vaut 1 point, ½ point si la réponse
est juste mais pas sous la forme attendue, 0 sinon. Le prof en voit ensuite les résultats, question
par question et notion par notion, avec les erreurs des élèves regroupées.

**Une observation** est une séance où le prof coche, élève par élève, ce qu'il a vu réussir
(les **observables** d'une compétence mathématique : chercher, modéliser, représenter, raisonner,
calculer, communiquer). Un observable est acquis après au moins 2 réussites, et plus de réussites
que d'échecs. Le niveau de la compétence en découle (Insuffisante, Fragile, Satisfaisante, Très
bonne maîtrise) ; il reste « Insuffisante » tant que l'élève n'a pas été observé dans 2 séances, et
ne dépasse pas « Satisfaisante » avant 3.

**Les presques évaluations** sont des PDF parodiques déposés par le prof, que tout le monde peut
lire, même sans compte (entrée « Zygomatics » du menu du site).

### Comment s'en servir

**Le prof — préparer une série.** Remplir le panier (« Ma série ») depuis le catalogue des
questions, régler le nombre de questions et la durée de chacune, puis « Enregistrer comme série ».
On peut lui donner une notion et un type (Cours, Méthodes, Applications, Bilan…) : ils servent au
bloc « Je vérifie que j'ai compris » d'un chapitre. Sous la durée d'une question, deux aides
peuvent apparaître quand assez d'élèves l'ont faite :

- « Durée sans doute trop courte » : plus de la moitié des élèves (5 au moins) n'ont rien répondu
  dans le temps donné ;
- « Durée observée : 35 s » avec un bouton « Appliquer » : le temps dans lequel 80 % des élèves ont
  répondu. Rien ne change sans ce clic.

**Le prof — « Mes séries »** (entrée « Séries » du menu) : chercher une série, filtrer par niveau,
puis pour chacune :

- **« Lancer »** : choisir la forme. En classe, une page d'attente permet de régler le plein écran,
  la correction après chaque question, la **multivue** (2 ou 3 versions de la même question côte à
  côte, une par rangée d'élèves), la pause à la fin du temps et le son. Pendant la série : Espace
  met en pause, les flèches changent de question, −5 s / +5 s changent la durée des questions du
  modèle.
- **« Partager : lien et QR code »** : un lien vers la série, avec ou sans forme imposée. Avec une
  forme, la case « Mêmes nombres pour tous » donne à tous ceux qui ouvrent le lien les mêmes
  questions dans le même ordre.
- **« Créer un contrôle »**, **« Modifier »**, **« Dupliquer »**, **« Supprimer »**. Une série
  qu'un élève a commencée dans un contrôle est **verrouillée** : on ne peut plus la modifier, il
  faut la dupliquer.

**Le prof — un contrôle** (entrée « Contrôles en ligne », onglets « Brouillons », « Publiées »,
« Archivées ») :

1. Depuis « Mes séries », « Créer un contrôle » : choisir la forme (Contrôle blanc, ou Course aux
   nombres avec son temps limite, 7 min par défaut), une date limite et un nombre de tentatives
   (facultatifs), mélanger ou non l'ordre des questions ; « Suivant », puis « Enregistrer en
   brouillon » ou « Publier ». Les cartes de cours et les questions de programme Python n'entrent
   pas dans un contrôle (la page le dit).
2. Un brouillon se modifie ; un contrôle publié ne se modifie plus.
3. **« Assigner »** : des classes entières et/ou des élèves précis de ses classes. Un élève qui a
   déjà le contrôle n'est pas compté deux fois. Les élèves reçoivent une notification. On peut aussi
   le donner par le cahier de texte (« Ajouter au cahier de texte », puis « Le donner à la
   classe »).
4. **« Résultats »** : chaque élève avec sa meilleure note, ses tentatives et son statut ; la
   moyenne, la plus basse et la plus haute des meilleures notes ; le bilan par question et par
   notion (juste, partiel, faux, sans réponse). Une question se déplie sur ses erreurs : réponses
   identiques regroupées avec les noms des élèves, type d'erreur reconnu (« Erreur de signe »…) ou
   erreur prévue par l'auteur.
5. **« Archiver »** : les élèves gardent leur note mais ne peuvent plus composer.
   « Désarchiver » le remet parmi les publiés.

<!-- capture: /dashboard/teacher/assessments/new?series=e56e750e-5101-425d-a1be-1e5e0d99e939 compte=prof zone=".container.max-w-4xl" -->

![La création d'un contrôle depuis une série : forme, date limite, tentatives, ordre des questions](images/controle-nouveau.webp)

**Le prof — une observation** (entrée « Observations ») : « Nouvelle observation » (nom, niveau,
classe, date), « Créer et déclarer le périmètre », cocher les observables à observer, « Enregistrer
le périmètre ». En séance, « Saisir en séance » : une grille élèves × observables, cocher ce qui est
réussi, « Enregistrer la saisie ». Ce qui n'est pas coché compte comme un échec. Le prof lit ensuite
les niveaux dans son suivi des élèves, et peut les exporter vers l'ENT (« Export des compétences »).

**Le prof — le mode test.** L'interrupteur « Mode Test » en haut des pages du prof bascule entre les
vrais élèves et les élèves de test : classes, résultats des contrôles, énigmes, paquets de
révisions. Jamais les deux ensemble.

**L'élève — un contrôle.** Il le trouve dans « Mon travail » (et tous ses contrôles sous « Tous mes
contrôles », onglets « À faire », « Terminées », « Expirées »). Une page d'attente annonce le titre,
la forme, le nombre de questions et la durée ; rien ne démarre avant « C'est parti ! ». À l'envoi, il
reçoit aussitôt sa note et la correction. À savoir :

- une tentative compte **dès qu'elle commence**, même abandonnée ;
- une tentative commencée se **reprend** (« Reprendre »), mêmes questions, même après la date
  limite, sans compter une tentative de plus ; mais les réponses déjà tapées sont perdues ;
- en Course aux nombres, le temps continue de courir pendant qu'il est parti ; une copie envoyée
  plus de 30 s après la fin vaut 0.

**L'élève — en entraînement** : il joue les séries données par le prof (lien, QR code, chapitre de
son cours) ou celles du travail libre. Flash-cards et Saisie offrent un « Coup de pouce » quand la
question a un indice. Sa page de compétence lui montre son niveau, les observables validés et ce
qui manque pour le niveau suivant.

**Le prof — les presques évaluations** : page « Les presques évaluations » de son espace, « Ajouter
une parodie d'évaluation » (PDF de 10 Mo au plus, titre, niveaux, thèmes) ; il modifie et supprime
les siennes.

### Les décisions et pourquoi

- **Séries libres corrigées par le navigateur** (2026-09-28, ADR 0001) : leurs résultats sont un
  outil pour l'élève, jamais une note ; s'il fallait noter, il faudrait corriger sur le serveur.
- **Contrôle corrigé par le serveur** (2026-09-30, ADR 0015) : dès qu'il y a une note, la bonne
  réponse ne doit jamais arriver dans le navigateur de l'élève ; tout verdict envoyé par le
  navigateur est ignoré.
- **Une série enregistre des modèles, pas des questions** (2026-11-04, ADR 0035) : chaque passage
  donne de nouveaux nombres ; les anciennes séries par « catégorie » ont été converties.
- **Les questions d'une tentative sont figées à son démarrage** : un modèle modifié ensuite ne change
  ni la reprise ni la correction d'une copie.
- **Barème et tentatives** (2026-09-30) : 1, ½ ou 0 point par question, note sur 20 au demi-point ;
  une tentative compte dès son démarrage ; s'il y en a plusieurs, la **meilleure** note compte ; une
  tentative commencée avant la date limite peut finir après ; on reprend la même tentative, sans les
  réponses déjà tapées.
- **Série verrouillée** dès qu'un élève a commencé un contrôle qui l'utilise ; pour la changer, on
  la duplique. C'est la base de données qui tient le verrou, pas seulement l'écran.
- **Pas de cartes de cours dans une forme qui note** (contrôle, Contrôle blanc, Course ; précisé le
  2026-11-09) : une carte de cours ne se corrige pas.
- **Les compétences seulement** : le suivi par « capacités » (famille A) a été abandonné (ADR 0008).
- **Mode test** : un prof ne voit jamais vrais élèves et élèves de test mélangés.
- **Assigner à des élèves précis** et **archiver** un contrôle (décidés le 2026-11-24, faits le
  2026-12-05).
- **Une réponse perdue par une coupure réseau n'est pas renvoyée** (2026-11-11) : elle a pu être
  enregistrée quand même, et l'envoyer deux fois compterait deux révisions ; mieux vaut en perdre une.
- **Course aux nombres : 5 min proposées en entraînement, 7 min pour un contrôle** : voulu.

### Ce qu'on pourrait améliorer

- La page de dépôt des presques évaluations n'a **aucun lien** dans le menu du prof : on n'y arrive
  qu'en tapant son adresse.
- Le prof n'a pas de bouton pour **essayer son contrôle comme un élève** ; il peut lancer la série
  en Contrôle blanc depuis « Mes séries ».
- **Supprimer une assignation** se confirme par la fenêtre du navigateur, pas par une fenêtre de
  l'appli.
- Quelques libellés à reprendre : onglets « Publiées » / « Archivées » au féminin alors que la carte
  dit « Archivé » ; majuscules en trop (« Assignations Actuelles », « Détails des Résultats »,
  « En Attente »).
- Un élève **nommé** dans un contrôle le garde s'il quitte sa classe : le prof doit retirer
  l'assignation à la main.
- Les élèves **sans classe** ne peuvent pas recevoir de contrôle.
- La marque « Durée sans doute trop courte » ne se calcule pas pour une **Course aux nombres** (un
  seul chrono pour tout), ni pour un modèle présent deux fois avec deux durées différentes.
- Deux « Ajouter au cahier de texte » lancés en même temps sur la même séance : l'un des deux peut
  disparaître sans message.
- La page « Nouveau contrôle » écrit le niveau de la série en code (« T_SPE ») au lieu de son nom.
- La fenêtre de choix de la forme dépasse un écran bas (elle défile).
- Ni le formulaire de dépôt des presques évaluations ni le mode test n'ont de test automatique à eux.

## À quoi ça sert

Le code nomme `evaluation*` **quatre choses sans lien de code entre elles**, plus deux faux amis ;
le glossaire leur donne des noms distincts (« évaluation » seule est bannie). Vocabulaire :
[CONTEXT.md](../../CONTEXT.md) (série, en classe, flash-cards, contrôle blanc, course aux nombres,
contrôle, observation, presque évaluation, auto-évaluation, compétence mathématique, composante,
observable, mode test).

| Chose                               | Ce que c'est                                                                                                      | Tables                                                                  |
| ----------------------------------- | ----------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| **Série** passée sous une **forme** | Composition de questions lancée en classe, en flash-cards, en contrôle blanc ou en course aux nombres. Non notée. | `series` (si enregistrée), traces `skill_attempts` (ADR 0038)           |
| **Contrôle** (noté)                 | Une série + une forme (contrôle blanc ou course) + réglages, assignée ; **corrigée et notée par le serveur**.     | `evaluations`, `evaluation_assignments`, `evaluation_attempt_questions` |
| **Observation** (compétences)       | Séance où le prof coche, élève par élève, les **observables** réussis d'une compétence mathématique.              | `evaluation_tasks`, `evaluation_task_perimeter`, `skill_attempts`       |
| **Presque évaluation**              | PDF parodique déposé par le prof, lisible par tous, même sans compte.                                             | `parody_evaluations` + bucket Storage `parody-evaluations`              |
| _faux ami_ : **mode test** du prof  | Interrupteur « voir les élèves de test / les vrais ». Rien à voir avec `TestMode` (= forme de série).             | `user_preferences.test_mode_enabled`, `profiles.is_test`                |
| _faux ami_ : **reports** (élève)    | Signalements d'erreur sur un exercice de **fiche**, pas des bulletins.                                            | `worksheet_error_reports` → [fiches-et-pdf.md](fiches-et-pdf.md)        |

Dans le code et les URL, l'ancien nom subsiste : `assessments` et `evaluations` = contrôles, `evaluation_tasks` = observations, `test` = séance de série.
Le moteur de questions (génération, validation, barème) est décrit dans [questions.md](questions.md) ;
les tables dans [base-de-donnees.md](base-de-donnees.md) (domaine « Évaluations » du schéma) ; le SRS nourri
par les séances dans [srs.md](srs.md).

## Carte du code

| Fichier                                           | Rôle                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| ------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/lib/types/test.ts`                           | `TestMode` (`display` en classe, `flash`, `typing` saisie, `interactive` contrôle blanc, `course`), `ClassroomItem`, `TestResult`.                                                                                                                                                                                                                                                                                                                                                      |
| `src/lib/utils/test-launch.ts`                    | `resolveTestLaunch` : que faire d'une URL `/automaths/test?…` (assignation, panier, démarrage, erreur).                                                                                                                                                                                                                                                                                                                                                                                 |
| `src/lib/utils/test-score.ts`                     | `computeTestScore` : score sur 10 d'une séance libre, cartes de cours hors score.                                                                                                                                                                                                                                                                                                                                                                                                       |
| `src/lib/components/test/`                        | Une forme = un composant : `ClassroomSeries`, `FlashSeries`, `TypingSeries`, `TestInteractive`, `TestCourse` ; `TestResults`, `EvaluationResults`, `TestTimer`, `TestModeDialog` (sa carte « Grand Prix », prop `onGrandPrix`, n'apparaît que pour le prof, sur « Mes séries » et dans le panier, comme la carte « Bataille contre le Czar », prop `onCzar` ; `classGameDisabledReason` les rend indisponibles : [grand-prix.md](grand-prix.md), [bataille-czar.md](bataille-czar.md)). |
| `src/lib/components/series/`                      | `SaveSeriesDialog` (panier → série), `SeriesPlacementFields` (type de série, notion, nom du groupe et partie, dans `SaveSeriesDialog` et l'éditeur de série), `SeriesLinkShare` (lien de série, avec ou sans forme ; son QR par lien court, [qr-codes.md](qr-codes.md)), `MySeriesPreview` / `MySeriesDock` (aperçu du panier dans le catalogue, [questions.md](questions.md)). À l'écran, le panier s'appelle « Ma série » (« Retour à ma série »).                                    |
| `src/lib/types/evaluation.ts`                     | `EvaluationForm`, bornes de la course (`COURSE_TIME_LIMIT_*`), statuts, `getStudentStatus`, `formatGrade`.                                                                                                                                                                                                                                                                                                                                                                              |
| `src/lib/types/evaluation-attempt.ts`             | Ce qu'échangent navigateur et serveur : `EvaluationStartResponse`, `EvaluationSubmitResponse`, `CorrectedQuestion`.                                                                                                                                                                                                                                                                                                                                                                     |
| `src/lib/server/series.ts`                        | CRUD des séries, rangement (notion, type, groupe, partie) compris, `listPlacementNames` ; traduit le verrou de la base (`SERIES_LOCKED_SQLSTATE` = `UBS01`).                                                                                                                                                                                                                                                                                                                            |
| `src/lib/server/evaluations.ts`                   | Contrôles : création, réglages, statut, assignation, destinataires, résultats, statistiques.                                                                                                                                                                                                                                                                                                                                                                                            |
| `src/lib/server/evaluation-breakdown.ts`          | Bilan d'un contrôle par question et par notion (`getEvaluationBreakdown`, calcul pur `computeEvaluationBreakdown`) ; types dans `src/lib/types/evaluation-breakdown.ts`.                                                                                                                                                                                                                                                                                                                |
| `src/lib/server/evaluation-attempts.ts`           | `startEvaluationAttempt`, `readEvaluationOverview` (page d'attente), `submitEvaluationAttempt`, `readSubmittedCopy` (ADR 0015).                                                                                                                                                                                                                                                                                                                                                         |
| `src/lib/server/grading-budget.ts`                | Budget de temps de la correction d'un envoi → [questions.md](questions.md).                                                                                                                                                                                                                                                                                                                                                                                                             |
| `src/lib/server/chapter-series.ts`                | Série rattachée à un chapitre de « Mon cours » (forme Flash-cards, Saisie ou Contrôle blanc, sans note), avec son type et le nom de sa notion.                                                                                                                                                                                                                                                                                                                                          |
| `src/lib/server/validation/evaluations.ts`        | Zod : `createSeriesSchema`, `evaluationSettingsSchema`, `submitAttemptSchema`, `assignEvaluationSchema`, `assignTargetsFieldSchema`…                                                                                                                                                                                                                                                                                                                                                    |
| `src/lib/server/validation/tests.ts`              | `validateSaveTest` : corps de `POST /api/tests/save` (fin de série, gain du Palotin).                                                                                                                                                                                                                                                                                                                                                                                                   |
| `src/lib/types/skills.ts`                         | Types famille B : `MathCompetenceCode`, `SubdimensionLetter`, `SkillAttemptCode` (`plus`/`minus`), `isCompetenceObserved` ; aussi `notionLevel` (niveau d'une notion, progression élève).                                                                                                                                                                                                                                                                                               |
| `src/lib/server/test-mode.ts`                     | Mode test du prof : `getTeacherTestMode` / `setTeacherTestMode`. Enregistré sur le compte (`user_preferences`) ; l'interrupteur de l'en-tête (`TestModeToggle`) reçoit cette valeur du layout du tableau de bord, jamais du navigateur.                                                                                                                                                                                                                                                 |
| `src/lib/server/validation/parody-evaluations.ts` | Zod du dépôt de presques évaluations (PDF ≤ 10 Mo, `MAX_FILE_SIZE_BYTES`).                                                                                                                                                                                                                                                                                                                                                                                                              |

Hors sujet mais rangés ici par la couverture : `src/lib/types/grades.ts`, `src/lib/utils/grades.ts` et
`src/lib/server/validation/grades.ts` décrivent les **niveaux scolaires** (`GradeCode` : `6`, `1_SPE`…),
pas des notes.

### Routes

| Route                                                                                  | Qui           | Quoi                                                                                                                                                                                                                                                                   |
| -------------------------------------------------------------------------------------- | ------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `/automaths/test` (couverte par [questions.md](questions.md))                          | tous          | Page unique qui joue toutes les formes, libres ou contrôle.                                                                                                                                                                                                            |
| `POST /api/series`                                                                     | prof, admin   | Enregistrer le panier comme série. Liste et édition : `/dashboard/teacher/series`.                                                                                                                                                                                     |
| `GET /api/series/duration-signals?templates=<uuid,…>`                                  | prof, admin   | `{ signals, observed }` : durées sans doute trop courtes et durées observées des modèles du panier (1 à 100 UUID, Zod) ; des comptes, aucun nom.                                                                                                                       |
| `POST /api/tests/save`                                                                 | connecté      | Fin d'une série **libre** : gain du Palotin seulement, rien d'écrit. Refuse un contrôle.                                                                                                                                                                               |
| `/dashboard/teacher/assessments` (+ `new`, `[id]/edit`, `[id]/assign`, `[id]/results`) | prof, admin   | Créer depuis une série, régler (brouillon seulement), publier, assigner (classes et/ou élèves), archiver / désarchiver, résultats.                                                                                                                                     |
| `/dashboard/student/assessments` (+ `[id]/results`)                                    | élève         | Ses contrôles ; ses tentatives (`[id]` = identifiant de l'**assignation**). S'ouvre depuis « Mon travail » (« Tous mes contrôles »), y revient (`BackLink`).                                                                                                           |
| `GET /api/evaluations/assignments/[id]`                                                | élève, prof   | Page d'attente, lecture seule : titre, forme, questions, durée, reprise ; mêmes refus que `start`. 30 appels/min.                                                                                                                                                      |
| `POST /api/evaluations/assignments/[id]/start`                                         | élève, prof   | Démarrer / reprendre (élève) ou aperçu (propriétaire, admin). 20 appels/min.                                                                                                                                                                                           |
| `POST /api/evaluations/attempts/[id]/submit`                                           | élève         | Envoyer la copie, recevoir la note et la correction. 10 appels/min.                                                                                                                                                                                                    |
| `/dashboard/teacher/evaluation-tasks` (+ `new`, `[id]`, `[id]/saisie`)                 | prof          | Observations famille B : périmètre, saisie en séance.                                                                                                                                                                                                                  |
| `/dashboard/student/competences/[code]`                                                | élève         | Détail d'une compétence mathématique (la liste redirige vers `progression`).                                                                                                                                                                                           |
| `/presques-evaluations` · `/dashboard/teacher/presques-evaluations`                    | public · prof | Lecture publique · dépôt, édition, suppression.                                                                                                                                                                                                                        |
| `POST /api/test-mode`                                                                  | prof          | Basculer le mode test.                                                                                                                                                                                                                                                 |
| `/dashboard/student/work`                                                              | élève         | Boîte « travail à faire » (`getStudentWorkInbox`, quatre systèmes d'assignation), avec l'encadré « Aujourd'hui » en tête (`getStudentToday`) ; seule entrée vers les listes complètes des fiches et des contrôles ; écran vide : un seul bouton, les exercices Python. |
| `/dashboard/student/reports`, `GET /api/student/reports`                               | élève         | Ses signalements d'erreur de fiche (RPC `get_my_error_reports`) ; numéro de l'exercice dans sa copie, `null` si la fiche lui est illisible ([fiches-et-pdf.md](fiches-et-pdf.md)).                                                                                     |

## Les formes d'une série

Une série est une liste de lignes `{ templateId, quantity, delay, variations?, choiceVariations? }` : tel **modèle**,
tant de fois, tant de secondes ([ADR 0035](../adr/0035-une-serie-enregistre-des-modeles.md)),
dans les **variations choisies** par le prof (numéros rangés ; absent = toutes ; idée 2 du chantier
`idees-format`). Un numéro qui n'existe plus dans le modèle est ignoré ; s'il n'en reste aucun, la
ligne tire dans toutes (`allowedVariations`). La variation se lit dans la graine : une évaluation
régénérée retombe sur la même question sans rien enregistrer de plus. La révision espacée ne lit
que le modèle de la ligne (le choix ne la restreint pas). Variations **« en QCM »**
(`choiceVariations`, idée 4) : leur case se répond en choisissant parmi la bonne réponse et les
erreurs prévues ([questions.md](questions.md), `choice-from-errors.ts`), sur la même graine ; le
tirage le fait pour toutes les formes sauf les flash-cards (`choiceCases`), et pour l'évaluation,
dont l'instance figée au démarrage garde la forme QCM (la régénération depuis la graine seule, repli
des tentatives d'avant Q42, la redonnerait en saisie). Le prof les coche : dans le panier (Ma série),
sur la carte même (`TileCard`, case « En QCM » de la variation affichée, chantier `automaths`) ; dans
l'éditeur de série, dans la fenêtre des variations (`VariationPicker`, case sous chaque variation qui
le permet) ; prof seulement ; retirer une variation retire son QCM ; le panier garde
le choix à la fusion et par un lien, comme les variations choisies. Elle est tirée **à
neuf à chaque usage** : `drawSeriesQuestions` (`src/lib/questions/series-items.ts`) donne à
chaque ligne une graine neuve (sauf lien « Mêmes nombres pour tous », ci-dessous), d'où sortent les
graines de ses questions. Une ligne qui répète un modèle **répartit ses variations à parts égales**
(10 questions, 3 variations → 4 + 3 + 3, ordre mélangé) et **refuse les doublons** dans toute la
série (`src/lib/questions/series-draw.ts`, chantier `idees-format`) :

- **on choisit la graine, on n'impose pas la variation** : la variation est le premier tirage de
  l'instance, `variationOfSeed` la lit sans générer ; une graine redonne donc toujours la même
  question (copie d'évaluation, erreurs rejouées dans les statistiques), sans rien enregistrer de
  plus ;
- **doublon** = mêmes nombres tirés (variation + variables), **ou** même énoncé affiché (choix d'un
  QCM triés). Deux calculs de même réponse (« 12 × 5 », « 15 × 4 ») ne sont pas des doublons.
  L'empreinte des nombres n'est pas utilisée quand l'énoncé tire lui-même (`{{carré|rectangle}}`) ;
- **jamais de répétition** : un modèle qui n'a plus de question neuve (50 essais par variation)
  raccourcit sa ligne. `distinctQuestionCount` compte les questions différentes d'un modèle, pour
  que le panier propose d'abaisser une quantité trop élevée.

Un modèle retiré (plus
publié) est sauté, et signalé au prof dans le panier et l'éditeur de série (« Modèle retiré ») ;
chaque question porte la durée de **sa** ligne (`delay`, 20 s par défaut :
`DEFAULT_QUESTION_DELAY_SECONDS`). Bornes de la composition : 1 à 50 modèles, 99 répétitions, 600 s
(`src/lib/validation/series.ts`).

**Notion et type de série** (chantier `bilan-chapitre`, migration `20261201090117`) : deux champs
facultatifs de la série, `notion_node_id` (notion ou sous-notion de l'arbre, `on delete set null`)
et `series_type` (liste fermée `SERIES_TYPES` de `src/lib/validation/series-type.ts`, miroir de la
contrainte `series_series_type_check` : `course` Cours, `methods` Méthodes, `proofs`
Démonstrations, `algorithms` Algorithmes, `applications` Applications, `problems` Problèmes,
`review` Bilan). Ils se choisissent à l'enregistrement du panier et sur la page de modification
(`SeriesPlacementFields`) ; le titre est alors proposé, « niveau · notion · type »
(`suggestSeriesTitle`), tant que le prof ne l'a pas retouché. Ils ne servent qu'au bloc « Je
vérifie que j'ai compris » d'un chapitre ([cours-et-chapitres.md](cours-et-chapitres.md)). Le verrou
`series_lock_guard` ne les compare pas : ils se changent sur une série verrouillée, le titre et la
composition non. _Vérifié le 2026-12-01._

**Nom du groupe et partie** (PR 2 du chantier, migration `20261201105031`) : deux champs libres et
facultatifs, `group_name` et `part_name` (80 caractères au plus, `PLACEMENT_NAME_MAX` ; la base
refuse un nom vide ou plus long). `placementNameSchema` retire les espaces en trop ; vide = effacé.
À la saisie (`SeriesPlacementFields`), un `<datalist>` propose les noms déjà écrits par le prof
(`listPlacementNames` de `src/lib/server/series.ts`, sans doublon à la casse ou aux espaces près).
Le titre proposé devient « niveau · groupe · type » (le nom de groupe, sinon la notion) ; pour un
bilan, « niveau · partie · Bilan » (la partie, sinon la notion de niveau notion). Hors du verrou,
comme la notion et le type. _Vérifié le 2026-12-01._

**Ancienne forme** (avant l'ADR 0035 : une ligne désignait une catégorie, thème · domaine ·
sous-domaine · niveau) : **plus relue**. Les séries en base ont été converties (lot 2b) ; une
composition qui n'a pas la forme actuelle est illisible : `src/lib/server/series-lines.ts`
(`readStoredSeriesMany(rows)`, synchrone, rend une `Map` id → lignes ; l'illisible est absent et
tracé) la saute. Un ancien lien `?categories=…` (et son QR) est reconnu par `resolveTestLaunch` mais
non relu : le panier dit qu'il est d'une ancienne version ; un panier du navigateur qui porte des
catégories en est vidé de ces lignes au chargement, réécrit, avec un message. Les lignes vivent dans
`series.items` (et `test_sessions.items` pour une séance), ex-`categories`, renommées au lot 4b du
chantier `automaths-arbre`.

| Forme (`TestMode`)             | Composant         | Cartes de cours     | Chrono                                                                                                          | Correction et score                                                                                             | Enregistré                                |
| ------------------------------ | ----------------- | ------------------- | --------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| En classe (`display`)          | `ClassroomSeries` | oui                 | Par question ; ±5 s change tout le modèle (min. 5 s) ; Espace = pause ; page d'attente et réglages (ci-dessous) | Aucune note ; correction après chaque question en option ; grilles des questions puis des corrections           | **Rien** (réglages : navigateur)          |
| Flash-cards (`flash`)          | `FlashSeries`     | oui                 | Aucun                                                                                                           | « Pas réussi / Réussi » (auto-évaluation)                                                                       | Trace `student_self` par carte, pas d'XP  |
| Saisie (`typing`)              | `TypingSeries`    | oui (auto-évaluées) | Aucun                                                                                                           | Navigateur ; « Valider » retourne la carte (sa réponse face à la bonne, puis la correction) ; bilan « k sur n » | Trace `auto` par question, SRS, XP en fin |
| Contrôle blanc (`interactive`) | `TestInteractive` | **non**             | Par question ; à 0, ce qui est saisi est validé, rien = faux ; pas de chrono global                             | Navigateur (ADR 0001), score sur 10 (`computeTestScore`)                                                        | Trace `auto` par question, SRS, XP en fin |
| Course aux nombres (`course`)  | `TestCourse`      | **non**             | Global, toutes les questions à l'écran ; 1 à 60 min (5 min proposées)                                           | Navigateur, score sur 10                                                                                        | Comme le Contrôle blanc                   |

**Plein écran** (chantier `panier-test-ux`, décision 3) : la page `test` pose, pour toutes les formes
(contrôle compris), un calque fixe par-dessus l'en-tête et le menu du site (`.series-fullscreen`,
z-index 50 comme l'Atelier en plein écran ; la série défile dedans, marges de l'encoche respectées).
Le plein écran du navigateur (`src/lib/utils/browser-fullscreen.ts`) n'est demandé que dans un clic :
« Commencer » du panier (toutes les formes sauf En classe, qui a le sien), « C'est parti ! » du
Contrôle blanc, de la Course et d'un contrôle ; quitter la page en sort. Un lien ouvert directement
n'y entre pas tout seul ; sur iPhone (pas d'API pour une page), le calque seul. Les cases de réponse
sont centrées dans Contrôle blanc, Course aux nombres et Saisie (`centerBlanks`,
[questions.md](questions.md)). L'en-tête étant couvert, chaque forme offre son propre bouton
« Lecture facilitée » (`EasyReadingToggle`) à côté de « Quitter », écran de lancement compris
(écart E103), puis « Un souci ? » (`ReportProblemButton`, signaler un problème). Au téléphone, l'écusson du Palotin suit dans la même ligne (écart E122, voir
[buddy-palotins.md § Maison et passages](buddy-palotins.md#maison-et-passages-2026-11-11)). Clavier de maths ouvert : le calque réserve sa hauteur en bas et fait remonter la
carte de la case (voir [questions.md](questions.md), clavier de MathLive ; écart E102).
Sous chaque correction de fin de série ou de contrôle, « Un souci avec cette correction ? » signale
celle-là, réponse et verdict compris ; en contrôle, `reportSource` dit au serveur quelle question
c'était, sans donner le modèle au navigateur
([surveillance-des-erreurs.md](surveillance-des-erreurs.md)).
_Vérifié le 2026-12-09 ; bouton et clavier vérifiés au format iPhone 15 le 2026-12-13._

**Coup de pouce** (chantier `idees-format`, idée 5) : Flash-cards et Saisie montrent le bouton
« Coup de pouce » sous l'énoncé quand la variation a un indice (`FlashCard`, `showHint`) ; indice
ouvert → trace « avec indice » (`with_help`), réussite = « Difficile » pour la révision espacée
([srs.md](srs.md), [questions.md](questions.md)). Jamais en En classe, Contrôle blanc, Course aux
nombres ni en contrôle.

**En classe : page d'attente et réglages** (chantier `diaporama-reglages`). La forme s'ouvre sur une page d'attente (`SeriesStartScreen`, cadre commun prévu pour les autres formes) : résumé (« 10 questions · environ 4 min »), réglages, indications clavier, bouton « C'est parti ! » (geste qui débloque le son et le plein écran). Les réglages (`classroomSettings`, gardés dans le navigateur sous `classroomSettings`, rien en base) se changent aussi pendant la série (⚙, diaporama en pause tant que le panneau est ouvert) : plein écran au lancement (allumé par défaut), correction après chaque question (verso de la carte, 5 à 60 s, 10 s par défaut ; une diapositive de correction suit chaque question, cartes de cours comprises), pause à la fin du temps (`holdOnExpire` du Deck : Espace passe à la suite), son entre deux questions (`src/lib/utils/chime.ts`, Web Audio, pas pour une correction). Changer la correction en cours de route remonte le Deck sur la question affichée. Pièges : un `onkeydown` Svelte est délégué à la racine, donc pour arrêter une touche avant le `Deck` (panneau ⚙ ouvert), il faut un écouteur natif (action `settingsPanel`) ; `Slide` prend son index par ordre de montage (`claimNextH`), donc changer la liste des diapositives oblige à remonter le `Deck`.

**En classe : multivue** (chantier `multivue`, idée 2 du chantier `inspiration`, phase 0 validée le 2026-12-10). Réglage « Multivue : 1 / 2 / 3 » (`views` de `classroomSettings`, 1 par défaut) : chaque diapositive montre 2 ou 3 cases côte à côte, lettres A / B / C en tête (pas la couleur seule), la même question avec d'autres nombres, une version par rangée d'élèves. La page tire d'avance deux autres versions de chaque question en forme En classe (`otherViews` de `buildSeriesItems`, `drawOtherViews` de `src/lib/questions/series-views.ts` : même modèle, même variation, jamais un doublon, graines tirées de celle de la question A, donc « Mêmes nombres pour tous » redonne aussi B et C) ; le réglage change donc pendant la série sans retirage ni remontage du `Deck` (même nombre de diapositives). Question sans assez de versions (carte de cours, question sans tirage, modèle presque vide) : une seule fois, pleine largeur, sans lettre (= pour toute la classe). La correction après chaque question est coupée de la même façon ; grilles de fin : une ligne par question, ses versions côte à côte. Texte des cases : `--font-scale` 1,6 (2 vues) ou 1,3 (3 vues), au lieu de 2.

**Contrôle blanc et Course aux nombres : page d'attente** (même chantier, PR 2a). En entraînement libre, ces deux formes s'ouvrent aussi sur `SeriesStartScreen`, sans réglages ni indications : « 10 questions · environ 4 min » (somme des chronos, Contrôle blanc) ou « 20 questions · 5 min » (temps imparti exact, Course aux nombres ; il reste choisi dans la fenêtre de choix de la forme ou porté par le lien). Rien ne démarre avant « C'est parti ! » : chrono, durée tracée et temps passé partent du clic (le composant prévient la page par `onStart`, qui y remet `startTime` : la durée de série envoyée à `/api/tests/save` part aussi du clic). « Recommencer » ramène à la page d'attente (composant remonté, ou remise à zéro sur place pour une course sans `onRestart`). Résumé : `src/lib/components/test/series-summary.ts`, commun aux trois formes. Contrôle assigné (PR 2b) : la page `automaths/test` lit d'abord `GET /api/evaluations/assignments/[id]` (lecture seule, aucune séance créée) et affiche `SeriesStartScreen` : titre du contrôle, puis « Course aux nombres · 15 questions · 10 min » ou « Contrôle blanc · 10 questions · environ 4 min » (`evaluationSummary`) ; tentative déjà commencée → « Tu reprends ton contrôle : il te reste 6 min » (Course) ou « … : 10 questions, réponses à retaper » (Contrôle blanc), bouton « Reprendre ». Un refus (date limite, tentatives épuisées, non destinataire) s'affiche dès cette page. Le clic seul appelle `POST …/start` (bouton désactivé pendant l'appel : pas de double démarrage ; un échec revient à la page d'attente avec un message, le bouton réessaie) ; le chrono d'une Course part donc du clic. Les composants `TestInteractive` / `TestCourse` n'ont pas de page d'attente en contrôle. Flash-cards et Saisie, sans chrono : pas de page d'attente.

**Écran de départ avant le moteur** (chantier `automaths-test-lcp`, 2026-12-26). Le moteur de maths et
les formes pèsent environ 1,5 Mo : la page ne les importe jamais directement, elle les charge par
`import()` (`series-engine.ts`, `load-series-form.ts`, la forme demandée seulement), en même temps que
les modèles. En série libre, l'écran de départ d'En classe, du Contrôle blanc et de la Course vient de
la **page**, rendu dès le serveur : nombre de questions du lien, corrigé une fois la série tirée
(modèle retiré, carte de cours). Bouton grisé « Préparation… » tant que la page n'est pas branchée
(un appui serait perdu), puis « C'est parti ! ». Appui avant la fin du chargement : « Préparation… »,
et la série démarre seule (`autoStart`) ; son et plein écran sont demandés dans l'appui, les
navigateurs l'exigent. En classe,
le Deck reconnaît le plein écran de la page : la projection l'occupe, F et le bouton en sortent. « Recommencer » passe par l'écran de départ de la forme. Contrôle : le code est
chargé pendant la lecture de la page d'attente, et toujours **avant** `POST …/start`, dont le chrono part
sur le serveur. Flash-cards et Saisie, sans écran de départ, attendent encore le moteur. Garde :
`src/lib/utils/__tests__/socle-sans-moteur-de-maths.test.ts`. Un test de la page appelle
`preloadSeriesCode` (`tests/helpers/`) dans un `beforeAll`.

Lancement (`resolveTestLaunch`) : `?assignment=<id>` → contrôle (forme et temps viennent du serveur,
le `mode` de l'URL est ignoré) ; `?modeles=…` (ou un ancien `?categories=…`, signalé sans être relu) sans `mode` → le panier ;
`?modeles=…&mode=…[&time=…][&graine=…]` → démarrage direct. `SeriesLinkShare` fabrique ces liens. Visiteur non connecté : la série se joue,
rien n'est enregistré.

**Recommencer** (hors contrôle) : dans les cinq formes, la page tire de nouvelles questions (Course aux
nombres comprise depuis le 2026-11-20 : `onRestart` de `TestCourse`, composant remonté, chrono à neuf).

**« Mêmes nombres pour tous »** (chantier `memes-nombres`) : case de `SeriesLinkShare`, proposée avec une
forme seulement, décochée par défaut. Cochée, elle tire une graine de série (`graine=<n>`,
`SERIES_SEED_PARAM`), gardée par le lien court du QR ; décocher puis recocher en tire une autre. La page
de test en tire la suite des graines des lignes (`seriesSeedSequence`, `series-items.ts`) : tous
ceux qui ouvrent le lien ont les mêmes questions, dans le même ordre, et « Recommencer » les redonne
(libellé « Recommencer les mêmes questions », prop `sameQuestions`). Une graine abîmée est ignorée
sans message (nombres au hasard). Un modèle modifié entre l'envoi et l'ouverture peut changer ses nombres.

**Quitter** ([composants-ui.md § BackLink](../pratiques/composants-ui.md#backlink--bouton-retour-obligatoire)) : pendant la série, l'en-tête porte un lien « Quitter »
(`BackLink kind="quit"`). Contrôle blanc et course y mènent au panier, ou à « Mes contrôles »
(`/dashboard/student/assessments`) en contrôle : `automathsQuitLink` (`src/lib/navigation/return-links.ts`).
En contrôle **avec une tentative ouverte**, le lien demande confirmation : les réponses tapées seront
perdues (voir « Démarrer », étape 3) et, en course, le temps continue de courir (`remainingSeconds`).
Pas de confirmation en Contrôle blanc libre ni dans l'aperçu du prof. « En classe », les flash-cards et la Saisie (jamais
en contrôle) quittent vers le panier. Les boutons de l'écran de fin gardent `onBack`. Une série lancée par le
**travail libre** (`?depuis=travail-libre`, chantier `travail-libre`) : Saisie, Flash-cards et Contrôle blanc
quittent vers `/automaths`, et le bouton de fin dit « Choisir un autre thème » au lieu de « Retour à ma série »
(`practiceReturn`, prop `practice` des formes, `backLabel` de `TestResults`). Une série lancée depuis **« Mes séries »**
du prof (`?depuis=series`, chantier `series-tuiles`) : toutes les formes, « En classe » et Course aux nombres
comprises, quittent vers `/dashboard/teacher/series` et le bouton de fin dit « Retour à mes séries ».

**Traces d'une série libre** (ADR 0038, chantier `formes-de-serie`, PR 4) : chaque question laisse
sa trace **dès la réponse**, avec le **verdict du navigateur** : `buildSeriesTrace` et
`createTraceRecorder` (`src/lib/questions/series-trace.ts`) postent à `api/skill-attempts`
(voir [srs.md](srs.md#note--réussite)). Flash-cards : au clic « Réussi / Pas réussi »
(lieu `flash_cards`). Saisie (PR 5) : à « Valider » (lieu
`typing`, réponse et verdict par case, **aucune durée** : N11) ; carte de cours au clic « Réussi / Pas
réussi » (trace `student_self`, la route lit la nature « carte » en base). « Revoir » laisse ses traces comme le
premier tour ([ADR 0060](../adr/0060-reponses-comptees-partout-acquis-sur-deux-jours.md)), sans nouveau
gain du Palotin ; `onReviewed` laisse la page dire, en fin de tour, qu'une trace s'est perdue.
Visiteur non connecté (rien n'est enregistré) : la carte de cours retournée n'offre qu'un bouton
« Suivante », et elle ne revient pas dans « Revoir » (décision de David du 2026-12-15). La
carte ne se retourne qu'après « Valider » (`FlashCard` `flipOnSubmit`, `flippable` faux avant) : valider
à vide montre la réponse. `FlashCard` n'envoie plus de trace elle-même. Contrôle blanc : à « Valider » ou au chrono écoulé
(lieu `mock_test`, durée de réponse depuis l'affichage, plafonnée à la durée de la question, fin
`validated` / `timeout`, réponse et verdict par case — `computeBlankColors`, figure sans son tracé).
Course : à « Valider » (lieu `number_race`, durée depuis le début de la course, durée allouée = celle
de la course) ; en fin de course, une question jamais validée est ratée, fin `timeout` au chrono,
**sans durée ni fin** après « Terminer » (décision du 2026-11-11). Les traces partent **une à la fois, dans l'ordre** (deux révisions FSRS
parallèles sur un même modèle perdraient une mise à jour) ; une trace que le serveur dit en panne
(5xx, 429, 408) est réessayée deux fois en silence ; une coupure réseau ne l'est **pas** (la trace a pu
être écrite avant : la renvoyer ferait un doublon, deux révisions FSRS ; mieux vaut en perdre une,
décision du 2026-11-11), ni une trace refusée (400 : au-delà des bornes, L3) ; en fin
de série, la page attend les dernières (`settle`) et affiche au plus un message « Certaines réponses
n'ont pas été enregistrées ». Jamais en contrôle, ni pour un
visiteur (`traceRecorder` nul) ; un prof n'écrit rien (la route l'ignore).

**Fin de série** : `POST /api/tests/save` n'écrit **plus rien** — ni `test_sessions`, ni `test_answers`
(les séances libres anciennes restent lues par l'export RGPD), ni trace : il calcule seulement le gain
du Palotin (Contrôle blanc, Course, Saisie — décision de David du 2026-11-11 ; jamais pour les flash-cards, que la page n'envoie plus). Hors cartes de cours, chaque réponse rapporte au Palotin
(`addBuddyXpFromTest`, réponse `buddy_xp`) ; son thème, pour le bonus « nouveau thème », est la branche
de l'arbre des notions où se range le point que valide la question (`fetchTemplateThemeIds`,
`src/lib/server/buddy-themes.ts`, deux lectures pour la séance). Le corps porte aussi la durée de la
série (`seriesElapsedMs`, 0 à 24 h) : le serveur en tire le début de la série pour fêter une question
longtemps ratée enfin réussie (`buddy_xp.longStruggleWon`, voir `buddy-palotins.md`). Une fois le gain reçu (Contrôle blanc, Course, Saisie ; ni flash, ni
évaluation, ni aperçu du prof), la page demande les nouveautés de la Chatterie
(`fetchMathouNews`) et `TestResults` (`TypingSeries` en Saisie) les affiche sous le gain du Palotin (`MathouNewsCard`, jamais
en évaluation) : voir [mathoux.md](mathoux.md#annonce-des-nouveautés-en-fin-de-séance-v12).
Pendant un Contrôle blanc libre d'un élève connecté (jamais en contrôle), le Palotin peut réagir une
fois (5 réussites d'affilée, 3 erreurs sur une même notion) : `TestInteractive` reçoit
`palotinReactions` de la page, et la question suivante attend son départ. Voir
[buddy-palotins.md § Réactions en séance](buddy-palotins.md#reactions-en-seance-2026-11-11).

**Série de chapitre** (`chapter_series`, `chapter-series.ts`) : un chapitre de « Mon cours » pointe une
série du prof sous la forme `flash` (défaut) ou `interactive` ; l'élève la lance comme une séance libre.
`findOngoingEvaluation` prévient le prof quand la même série sert un contrôle non terminé (Q129).
`toChapterSeries` rend aussi les modèles de la série, chacun une fois (`templateIds`) : la page élève
en tire la maîtrise des séries du bloc « Je vérifie que j'ai compris »
([cours-et-chapitres.md](cours-et-chapitres.md)).

## Donner une série à des élèves

Bouton « Donner » de « Mes séries » (prof seulement), fenêtre `GiveSeriesDialog` : élèves cochés rangés
par classe, échéance et consigne facultatives ; la même fenêtre montre qui a la série, son résultat, et
« Retirer ». Toute une classe : cahier de texte (ADR 0053). Phase 0 validée par David le 2026-12-25.

- **L'élève** la trouve dans « Mon travail » : `/dashboard/student/series/<don>` relit la composition du
  moment et ouvre `/automaths/test` en Saisie, avec `don=<uuid>` et `depuis=mon-travail`.
- **« Fait » = toutes les questions répondues dans le même passage**, même avec des erreurs. Arrêt en
  route : rien n'est écrit, la série reste à faire. Le résultat vient du navigateur (ADR 0001) : **ce
  n'est pas une note**. Le prof lit le premier passage, le meilleur et les modèles ratés.
- **Un passage n'est jamais compté deux fois** : `runId` tiré par le navigateur, gardé au renvoi. Envoi
  en échec : les passages attendent « Réessayer », dans l'ordre. Série retirée entre-temps : c'est dit.
- **Redonner = retirer d'abord** ; l'avancement repart de zéro, les réponses (`skill_attempts`) restent.
  Une série donnée ne se supprime pas (`SERIES_GIVEN_MESSAGE`).
- **Échéance = une date**, lue sans heure ; passée, « en retard » 30 jours. Un élève d'une seule classe
  suit son emploi du temps pour l'encadré « Aujourd'hui ».
- Un élève qui quitte sa classe garde ses séries données : elles sont à son nom.

Code : `src/lib/server/series-assignments.ts`, `src/lib/types/series-assignment.ts`,
`src/lib/questions/series-run.ts`. Routes : `GET`/`POST /api/series/[id]/dons`,
`DELETE /api/series/[id]/dons/[donId]` (prof), `POST /api/series/dons/[donId]/passages` (élève, 20 par
minute, 100 passages gardés). Tests : `tests/integration/donner-serie.test.ts` (accès),
`e2e/verifs/donner-serie.spec.ts` (parcours à l'écran).

## Le contrôle (noté)

### Modèle

```
series (composition, du prof)
  └── evaluations         form 'interactive' | 'course', time_limit (s), max_attempts, deadline,
       │                  shuffle_questions, status 'draft' | 'published' | 'archived'
       ├── evaluation_assignments   une classe (class_id) OU un élève (student_id)
       └── test_sessions (evaluation_id)          = une TENTATIVE ; note sur 20, points
            ├── evaluation_attempt_questions      tirage figé : modèle, graine, instance — service_role seul
            └── test_answers                      réponses, statut, points (écrites à l'envoi)
```

Réglages (`evaluationSettingsSchema`) : course = temps limite obligatoire, 1 à 60 min, 7 par défaut
(`COURSE_TIME_LIMIT_DEFAULT_MINUTES`), saisi en minutes, stocké en secondes ; entraînement = pas de
temps limite global. `max_attempts` 1 à 10 ou illimité ; `deadline` facultative.

Cycle de vie (prof) : créer depuis une série (`/dashboard/teacher/assessments/new?series=<id>` ; la
page nomme les modèles à case Python de la série, qui n'entreront pas dans le contrôle :
`pythonTemplateTitles`, `server/series-python-cases.ts`) →
brouillon modifiable (`[id]/edit` refuse hors `draft`) → publier → assigner (`assignEvaluation`
refuse si non publiée) → archiver, et désarchiver au besoin.

**Assigner** (`[id]/assign`) : des classes entières et/ou des élèves précis (D23, 2026-12-05). Les
élèves proposés sont les membres **actifs** des classes du prof, rangés par classe, dans le mode test
du prof **propriétaire** du contrôle, même quand un admin assigne (`getAssignableClasses`). Un élève hors de ces classes est refusé (400 : l'action relit la liste, la
page n'est pas une garde). Un élève qui a déjà le contrôle (classe déjà destinataire, classe cochée en
même temps, ou déjà nommé) est marqué « L'a déjà » et n'est pas nommé une seconde fois
(`planStudentAssignments`) : l'écran dit combien ont été écartés. Notifications : une pour les
classes, une par élève nommé (aucun ne lit qui d'autre a le contrôle). Les élèves sans classe ne sont pas proposés (la policy
d'insertion exige une inscription). Un élève **nommé** qui quitte ensuite sa classe garde le contrôle
(l'assignation le nomme, elle ne passe pas par la classe), publié comme archivé ; le prof retire
l'assignation s'il ne doit plus l'avoir.

**Cahier de texte** (mon-travail PR 6, ADR 0053) : un contrôle se cite dans une séance par
`[[assessment:<id de l'évaluation>|titre]]`. Le bouton « Ajouter au cahier de texte » de sa carte
(`EvaluationCard`, contrôle **publié** seulement) écrit la ligne (séance, échéance, « Le donner à la
classe » : `assignEvaluation` en dernier, tout ou rien) ; l'éditeur de séance propose « Le donner à
la classe » sous la ligne d'un contrôle publié pas encore donné (`give-assessment`, idempotent, prévient
les élèves comme `[id]/assign`). Un contrôle donné à la classe **reste** dans « Mon travail » ; la ligne
qui ne fait que le citer n'y a pas de carte à part, sauf si le contrôle n'a pas de date limite (la ligne
garde alors sa carte et sa date). **Unicité** (`20261213203607`) : un contrôle ne se donne qu'une fois à
une classe et qu'une fois à un élève (index uniques partiels) ; un doublon → `assignEvaluation` lève 409
« déjà donné », que « Le donner à la classe » et le raccourci lisent comme « déjà donné ». Détail : [cours-et-chapitres.md](cours-et-chapitres.md).

**Archiver** (D22, 2026-12-05) : bouton « Archiver » sur un contrôle **publié** seulement
(`setEvaluationStatus(…, 'archived', 'published')`), « Désarchiver » le remet parmi les publiés ;
« Publier » ne vaut que pour un brouillon (`from: 'draft'`). Statut changé entre-temps (deux
onglets) : déjà celui voulu → succès sans rien écrire, autre → 409 « recharge la page » ; contrôle
invisible → 404. Le prof garde « Résultats ». L'élève destinataire garde le contrôle et sa
note (la RLS lui laisse lire un contrôle `published` ou `archived`, migration
`20261205072436`) mais ne compose plus : `resolveAssignmentAccess` répond 403 « Ce contrôle est
archivé », même pour reprendre une tentative ouverte. Dans sa liste, un contrôle archivé composé est
« terminé », sinon « Archivé » (bouton grisé). La boîte « Mon travail » n'affiche que les contrôles
publiés. Une **série** est verrouillée par la base dès qu'une séance est
rattachée à un contrôle qui l'utilise (trigger `series_lock_guard`, SQLSTATE `UBS01`) : il faut la
dupliquer (`duplicateSeries`). Même verrou sur le `series_id` d'un contrôle commencé
(`evaluation_series_lock_guard`).

### Démarrer (`startEvaluationAttempt`)

Les étapes 1 à 4 (droits, refus, tentative ouverte) sont communes avec la page d'attente
(`resolveAssignmentAccess`) : `readEvaluationOverview` les joue sans rien écrire, puis compte les
questions (tentative ouverte : ses lignes de `evaluation_attempt_questions`, lues en service_role, durées
seules ; sinon : un tirage À BLANC par `drawSeriesQuestions`, mêmes options qu'à l'étape 5, rien n'est
gardé : un modèle aux questions épuisées en rend moins que demandé ; aucune question → 409 dès la page
d'attente).

1. L'assignation est lue **sous RLS** avec le client de l'élève. Destinataire = élève nommé ou membre
   **actif** de la classe (`isAssignmentRecipient`). Sinon : propriétaire ou admin → **aperçu**
   (lignes de la série renvoyées, le navigateur génère comme une séance libre, rien n'est rattaché) ; autre → 404.
2. Contrôle archivé → 403 « Ce contrôle est archivé » ; brouillon → 404.
3. **Tentative ouverte** (commencée, non envoyée) → reprise telle quelle, mêmes questions, même ordre,
   sans compter de tentative, **même après la date limite** ; les réponses tapées sont perdues (Q34).
4. Date limite passée → 403 ; tentatives épuisées → 403. Toute séance compte dès sa création,
   abandonnée comprise (Q33).
5. Tirage par `drawSeriesQuestions` avec `excludeCourseCards` et `excludePythonCases` (une case
   « programme Python » se juge dans le navigateur seulement, outil 49 ; l'aperçu prof de
   `/automaths/test` les retire aussi), hasard `crypto`. Chaque instance
   **complète** est figée dans `evaluation_attempt_questions` (Q42) : un modèle modifié ensuite ne
   change ni la reprise ni la correction. Une question impossible à générer, ou dont l'énoncé masqué
   dirait encore la réponse d'un bloc à geste (`gestureAnswerLeaks`, chantier `fuite-enonce`), est
   écartée et journalisée AVANT d'enregistrer la tentative ; toutes écartées → 409, aucune tentative
   comptée.
6. Le navigateur ne reçoit que `toPublicQuestion` : ni attendu, ni correction, ni graine
   ([questions.md](questions.md), invariant 8). Course : `remainingSeconds` calculé par le serveur.
7. Double démarrage (deux onglets) : la tentative la plus ancienne gagne, la nouvelle est supprimée.

### Envoyer (`submitEvaluationAttempt`)

1. Séance relue sous RLS ; déjà close → 409 `AttemptAlreadySubmittedError` qui **porte la copie déjà
   notée** (`readSubmittedCopy`), pour l'élève dont la réponse s'est perdue. Statut du contrôle relu
   sous RLS (`assertStillPublished`) : archivé depuis l'ouverture de la copie → 403 « Ce contrôle est
   archivé », rien d'écrit, la copie reste ouverte (elle s'envoie de nouveau si le prof désarchive).
2. Course reçue après temps limite + 30 s (`COURSE_GRACE_SECONDS`) → `late` : note 0, rien dans
   `test_answers`, aucun verdict montré. Une fois la séance close, les réponses **réellement données**
   partent aux révisions et aux acquis (`lateReviewsOf`, ADR 0060, lieu `evaluation`) ; question vide,
   case choix illisible ou budget épuisé → aucune trace. Pas d'XP.
3. Case « choix » : les positions AFFICHÉES reçues sont ramenées aux indices d'origine
   (`toOriginalChoiceValues`) avant la correction et l'enregistrement (`test_answers.user_answer`
   en indices d'origine, « 0;2 ») ; une valeur illisible, hors bornes ou répétée → **400**, rien
   d'écrit, la tentative reste ouverte (garde : `evaluation-notee-serveur.test.ts`).
   Correction par le serveur (`gradeWithinBudget` → `gradeQuestion`) : 1, ½ ou 0 par question, note
   sur 20 au demi-point (`gradeOutOf20`). Budget total 5 s ; au-delà, les questions restantes valent 0.
   Tout verdict envoyé par le navigateur est ignoré (le schéma Zod le retire), comme les positions
   cochées d'un ancien QCM (`choices`, retiré le 2026-10-28 : le QCM est une case choix, ADR 0033).
4. Écritures par le client **service_role** (la base refuse à un compte connecté d'écrire une séance
   de contrôle, policies restrictives `test_sessions_insert_not_evaluation` et
   `test_answers_insert_not_evaluation`) : réponses d'abord, puis clôture `completed_at` conditionnelle
   (`is('completed_at', null)`) — un envoi concurrent retire ses réponses et rend la copie existante.
5. Durée mesurée par le serveur (démarrage → envoi). `score` = note / 2 pour les anciens écrans.
6. Si pas en retard : SRS nourri par le **verdict serveur** (`srsReviewsOf`, « su » = juste ou forme
   non optimale non partielle, Q40 ; question posée en QCM depuis ses erreurs prévues, lue sur la copie
   figée par `isAnsweredAsChoice` : réussite = demi-réussite, trace « en QCM », idée 4), puis XP du compagnon (non bloquant). Une trace `auto` par
   question, **lieu `evaluation`**, écrite au client **service** (la policy élève refuse ce lieu) ;
   FSRS et paquet Programme au client de l'élève. Colonnes (`evaluationTraceOf`,
   `src/lib/server/evaluation-trace.ts`) : durée allouée = délai de la question (Contrôle blanc) ou
   durée de la course (Course) ; fin `validated` / `timeout` et durée de réponse (plafonnée ; temps
   écoulé → la durée allouée) **déclarées par la page** (`endReason`, `timeSpent`, envoyés même pour
   une question vide) ; fin absente (laissée par « Terminer », ancien onglet) → ni durée ni fin. Ni
   graine (D18), ni réponse ni verdict par case (dans `test_answers`). Copie en retard : aucune trace.
   Le type commun `ServerTraceColumns` sert aussi au Grand Prix (lieu `grand_prix`) et à la Bataille
   contre le Czar (lieu `czar`), sans durée.

`EvaluationResults` affiche la réponse telle quelle : rien n'est recalculé dans le navigateur.

### Résultats

Élève : `getStudentAssignments` (statut calculé par `getStudentStatus` : non commencé, en cours,
terminé, expiré ; contrôle archivé : terminé s'il a composé, sinon expiré, jamais « Reprendre » ;
meilleure note `bestGrade`, Q36) ; la même fonction, appelée avec le client du prof,
nourrit le bloc « Contrôles » du suivi d'un élève ([analytique-prof.md](analytique-prof.md#suivi-dun-élève-page-à-part)).
La page des résultats a deux parents : la liste des contrôles, ou ce suivi (`?depuis=suivi&eleve=<uuid>`,
`evaluationResultsReturn`). Prof : `getEvaluationResults` (un élève par ligne
même s'il est assigné deux fois, toutes ses tentatives) et `computeEvaluationStatistics` (moyenne,
min, max sur la meilleure note de chaque élève). Les résultats suivent le **mode test** : vrais
élèves ou élèves de test, jamais les deux.

**Bilan par question et par notion** (`getEvaluationBreakdown`, `EvaluationBreakdown.svelte`, sous
les cartes de la page résultats) :

- **Copie comptée** : la meilleure de chaque élève du tableau (même règle que `bestGrade` ; à note
  égale, une copie avec réponses puis la plus récente), copies rendues seulement. Le mode test vient
  des élèves passés par le loader (ceux de `getEvaluationResults`).
- **Par question** : une ligne par modèle, dans l'ordre de la composition ; les tirages d'un même
  modèle s'additionnent. Taux de réussite = points obtenus / réponses (1, ½ ou 0 par réponse) ;
  répartition juste (1) / partiel (forme non optimale, ½) / faux (mauvaise forme comprise, 0) / sans réponse. Une
  réponse d'un modèle sorti de la série reste comptée sous son modèle, en fin de liste.
- **Par notion** : modèle → `question_template_points` → `curriculum_points.node_id`, remonté
  jusqu'au nœud `notion` (branche › notion). Un modèle à plusieurs notions compte dans **chacune** ;
  sans point (ou point posé sur une branche) → « Sans notion », en dernier. Tri du taux le plus
  faible au plus fort.
- **Copie en retard** (note 0, aucune réponse écrite) : hors du bilan, dite à part.
- **Durée sans doute trop courte** (chantier `durees-trop-courtes`, besoin P7 ; `timingsOf`, champ
  `timing` de chaque question) : sur les mêmes copies, un élève « n'a rien répondu dans le temps
  imparti » quand sa réponse est « sans réponse » (règle `columnOf`) **et** que son `time_spent`
  atteint la durée − 1 s (secondes entières déclarées ; un vide validé tôt ou sans durée déclarée ne
  compte pas). Tiré plusieurs fois, il compte une fois, seulement s'il a manqué tous ses
  tirages. La question porte la marque « Durée sans doute trop courte » et la phrase « 7 élèves sur
  10 n'ont rien répondu dans les 20 s » à partir de **5 élèves**, **plus de la moitié** ; aucun nom.
  Durée = celle de la ligne dans la composition (0 → 20 s, comme au tirage ; la série est verrouillée
  dès la première séance). `timing` nul : Course aux nombres (chrono global), modèle hors de la série
  ou supprimé, modèle sur **deux lignes à durées différentes** (durée de chaque élève non lisible
  ici).
- **En QCM** (chantier `idees-format`, idée 4, PR 3 ; champ `choiceAnswers`) : réponses comptées dont la
  copie figée porte le repère « posée en QCM » (`fromExpectedErrors` de la case, lu seul par PostgREST :
  `question_instance->blanks->0->>fromExpectedErrors`, jamais l'énoncé entier). La ligne dit « en QCM »
  quand toutes l'ont été, « dont 2 en QCM » sinon (`choiceAnswersLabel`) : le taux n'est pas celui d'une
  saisie. Dans les erreurs de la question, chaque groupe posé en QCM porte la mention « en QCM »
  (`QuestionErrorGroup.asChoice`).
- **Lecture** : client du prof, RLS existante (`test_answers_select_teacher`), réponses par pages de
  1 000 (`max_rows`). Une lecture en échec rend `{ status: 'error' }` : la section le dit, la page
  garde cartes et tableau.

**Durée trop courte dans le panier et l'éditeur de série** (chantier `durees-trop-courtes`, PR 2 ;
`getDurationSignals` dans `src/lib/server/stats/duration-signals.ts`) : même marque, posée par
**modèle × durée**. Elle apparaît dans le panier (sous la durée d'une tuile, pour un prof ou un
admin, lue par `GET /api/series/duration-signals` quand les modèles du panier changent) et dans
l'éditeur de série (`/dashboard/teacher/series/[id]/edit`), qui affiche la durée de chaque ligne en
lecture (elle se règle dans le panier, ou par la durée observée ci-dessous). Le composant est commun : `TooShortMark.svelte`
(`src/lib/components/series/`), utilisé aussi par le bilan. Deux sources fusionnées par élève :

- les **traces de Contrôle blanc** (`skill_attempts`, lieu `mock_test`), avec durée =
  `allotted_ms` ; une trace est manquée si `end_reason = 'timeout'` et `part_verdicts` est nul (un
  choix coché est une case) ; fin inconnue (« Terminer ») écartée ;
- les **réponses des contrôles** de forme `interactive`, avec la règle du bilan.

Un élève compte une fois par modèle × durée, et seulement s'il a manqué **tous** ses tirages. Seuils
du bilan. Ne comptent que les traces et les copies **postérieures à la dernière modification du
modèle** (`question_templates.updated_at`). Carte de cours écartée. Mode test du prof respecté
(`profiles.is_test`). Lecture : client du prof, RLS existante (`skill_attempts_select_teacher`, aucun
accès nouveau). Un échec ne retire que la marque.

**Durée observée** (chantier `durees-ajustees`, besoin A1 ; `observedDurationsOf`, même lecture que la
marque) : sous la durée d'une ligne, dans le panier et l'éditeur de série, « Durée observée : 35 s »
et un bouton « Appliquer » (`ObservedDelayHint.svelte`, `src/lib/components/series/`). Rien ne change
sans ce geste ; dans l'éditeur, la durée appliquée s'écrit à l'enregistrement (une série verrouillée
n'y arrive pas : « Modifier » est masqué et la base refuse, UBS01). Règle, sur les mêmes tirages que
la marque (élèves du prof, mode test, postérieurs à la modification du modèle, carte écartée), chaque
tirage comptant, **durées allouées confondues** :

- un tirage validé avant la fin **avec une réponse** (juste ou fausse) donne sa durée de réponse
  (`response_ms` du Contrôle blanc, `time_spent` d'un contrôle) ; arrivé au bout du chrono (contrôle :
  à la dernière seconde près ; Contrôle blanc : `end_reason = 'timeout'`), réponse commencée ou non,
  il compte « au-delà » ; **passé à vide avant la fin** (passer ≠ avoir eu le temps) ou durée
  inconnue : écarté ;
- durée observée = la durée dans laquelle **80 %** des tirages ont été validés, **arrondie aux 5 s
  supérieures**, bornée à 5-300 s (`OBSERVED_MAX_SECONDS` ; le panier, lui, va jusqu'à 600 s) ; si les temps écoulés dépassent 20 %, le
  chiffre n'est pas calculable (la marque « trop courte » prend le relais) ; au moins **5 élèves** ;
- affichée seulement si elle s'écarte de la durée de la ligne (0 → 20 s) d'au moins **5 s et 25 %**,
  dans un sens ou l'autre (`observedSuggestion`, `src/lib/types/duration-signals.ts`).

**Erreurs d'une question** (chantier `erreurs-frequentes`, besoin P4 ; `getEvaluationQuestionErrors` dans
`evaluation-question-errors.ts`, route `…/assessments/[id]/results/question-errors?template=<uuid>`) :
chaque ligne « par question » du bilan se déplie ; les erreurs sont lues au premier dépliage. Le panneau est `QuestionErrorsPanel.svelte`, partagé avec l'onglet « Erreurs » du widget E de
l'analytique ([analytique-prof.md](analytique-prof.md)), qui y fait passer aussi les traces de séries
(verdict par case fourni : `computeQuestionErrors` ne recalcule que les réponses sans verdict). En mode
projection de l'analytique, le panneau reçoit `hideNames` : chaque groupe dit combien d'élèves ont
répondu ainsi, sans les nommer.

- **Mêmes copies que le bilan** (`bestCopies`, copies avec réponses tous modèles confondus), mêmes gardes
  que la page (rôle, auteur du contrôle, mode test), client du prof sous la RLS existante.
- **Réponses listées** : fausses, mauvaise forme, forme non optimale (une réponse fausse sans valeur
  enregistrée comprise) ; justes jamais listées ; sans réponse comptées à part, **selon le statut seul**,
  comme le bilan. Question non corrigée faute de temps : détail indisponible, jamais recalculé. Chacune rendue par `CorrectionCard` avec le verdict par case recalculé par le serveur
  (`detailsWithinBudget`, détail « indisponible » possible), énoncé tiré lu dans
  `test_answers.question_instance`, nom de l'élève en texte.
- **Regroupement** : même énoncé tiré (sans position ni `generatedAt` / `seed`) **et** même réponse → un
  groupe, avec les noms. Les tirages étant aléatoires, aucun regroupement entre énoncés différents.
- **Erreurs par case** : question à au moins deux cases jugées, hors QCM, sur les réponses au détail
  disponible (justes au dénominateur).
- **Types d'erreur** (chantier `type-erreur`, PR 2 ; `answerErrorKinds` dans
  `src/lib/questions/error-kinds.ts`, moteur `guessErrorKind` de mathAST) : chaque case **fausse** d'un
  groupe porte son type quand il est reconnu (erreur de signe, puissance de 10 avec son facteur, inverse,
  double, moitié, carré oublié, carré en trop ; sur une expression, moteur `guessExpressionErrorKind`,
  chantier `erreurs-expressions` : terme oublié, signe d'un terme, signe dans une parenthèse, nombre en
  facteur, exposant, quotient renversé, et la réponse opposée qui compte avec « Erreur de signe »), étiquette sous la liste des noms (« Case 2 : … » sur une
  question à plusieurs cases). La question compte les cases fausses par type, chaque élève d'un groupe
  compté une fois, d'un énoncé tiré à l'autre : « Types d'erreur : Erreur de signe : 4 · Non reconnue : 6 »,
  ligne montrée seulement si un type au moins est reconnu. Pas de type : mauvaise forme (bonne valeur),
  case déjà nommée par une remarque (%, unité, arrondi… ; le message global, agrégat ou phrase
  générique, n'est pas lu), case hors écriture
  mathématique (choix, geste, tableau de signes, figure), question à cases appariées librement
  (`orderIndependent`), case jugée par ses règles seules (`rulesSuffice` : l'attendu n'est qu'un
  exemple), ambiguïté ou attendu 0 / ±1 (règles du moteur). Côté élève (PR 3), le même
  type se dit en phrase sous la réponse, à la correction ([questions.md](questions.md), résultat
  attendu). Détail indisponible : seule une
  question à une case se lit, d'après la valeur saisie. Traces de séries : leur verdict par case
  (`part_verdicts`) ne garde aucune remarque, la règle « la remarque prime » n'y agit donc pas ; le
  % et l'unité restent écartés par le moteur lui-même (attendu en pourcentage ou non numérique). Calculé à la lecture, jamais stocké ; la note ne
  change pas.
- **Erreurs prévues** (chantier `idees-format`, idée 3, PR 7) : une case fausse qui fait une erreur
  prévue par l'auteur (`expectedErrorOf`, [questions.md](questions.md)) compte sous le **nom** de cette
  erreur, à la place du type deviné et même quand la case a une remarque : son nom court (`label`),
  sinon le message de l'élève (« Types d'erreur : Soustraction au lieu d'addition : 3 · Erreur de
  signe : 2 »). Les comptes se font par nom (`ErrorKindCount.label`) : deux tirages de la même erreur
  prévue nommée comptent ensemble ; une case choix à plusieurs réponses compte chaque mauvaise option
  cochée qui a un message, un même nom une seule fois par case ; sans nom court, un message qui dit les nombres du tirage fait un
  compte par tirage ; une erreur prévue nommée comme un type deviné partage son compte. À égalité,
  les erreurs prévues d'abord, puis les types devinés dans leur ordre. Formules `$…$` du nom rendues
  comme dans la remarque de l'élève (`remarkSegments`).
- **Lecture des erreurs par l'admin, hors du site** (chantier `erreurs-expressions`, lot 1) :
  `pnpm tsx scripts/erreurs-expressions/lire-erreurs-des-traces.ts --out <fichier.json> [--expressions]`,
  en lecture seule, écrit par modèle les cases fausses des séries ratées (`skill_attempts`, énoncé
  rejoué de la graine, verdict par case stocké) et des réponses fausses de contrôle (`test_answers`,
  énoncé figé, verdict recalculé) : attendu du tirage, réponse tapée, mois, type déjà reconnu. Aucun
  identifiant d'élève, de trace ni de copie n'est lu. Illisibles : trace sans graine, en QCM ou
  antérieure à la modification du modèle ; ancienne réponse de série libre, dont l'énoncé stocké n'a
  pas ses cases. Une trace ne garde que juste ou faux par case : une mauvaise forme y compte fausse.
  En contrôle, seules les cases au statut « faux » comptent, et toute réponse tapée est lue (copie
  refaite ou non comptée au bilan comprise : un relevé d'erreurs, pas une note).
  Le fichier porte des réponses d'élèves : le script refuse un `--out` dans le dépôt.

## Les observations (compétences, famille B)

Le prof évalue les six **compétences mathématiques** par leurs **observables** (table `observables`,
rattachés à une composante `math_competence_subdimensions`, lettres A à D). La famille A (capacités)
est abandonnée : [ADR 0008](../adr/0008-referentiel-famille-a-abandonne.md).

1. **Créer** une tâche (`evaluation-tasks/new`) : nom, niveau, classe, date.
2. **Périmètre** (`evaluation-tasks/[id]`) : cocher les observables à observer →
   `evaluation_task_perimeter`.
3. **Saisie en séance** (`evaluation-tasks/[id]/saisie`, action `save`) : grille élèves × observables
   du périmètre (élèves **actifs** de la classe). Coché → `plus`, non coché → `minus`, hors
   périmètre → rien. L'enregistrement passe par `save_evaluation_task_grid` (L39) : en une
   transaction, il efface les `skill_attempts` de la tâche des élèves de la grille, puis réinsère
   la grille (`source: 'teacher'`). Un élève archivé depuis garde ses observations. Une ligne non
   effacée fait échouer l'enregistrement (« La saisie n'a pas été enregistrée »), jamais de grille
   doublée.
4. Le trigger `trg_skill_attempts_after_insert` recalcule les caches (et
   `trg_skill_attempts_after_delete` ceux des cases effacées) : `student_observable_state`
   (acquis ssi au moins 2 `plus` et plus de `plus` que de `minus`), puis `student_competence_level`
   via `compute_competence_level` — niveau `insuffisante` sous 2 tâches
   (`MIN_TASKS_FOR_COMPETENCE_LEVEL`), « très bonne » plafonnée à « satisfaisante » sous 3.
5. L'élève lit son niveau, les observables validés et ce qui manque pour le niveau suivant sur
   `/dashboard/student/competences/[code]`. Le prof : [analytique-prof.md](analytique-prof.md) ;
   l'export vers l'ENT : [export-competences.md](export-competences.md).

## Les presques évaluations

PDF parodiques : le prof dépose (PDF seul, 10 Mo, titre, niveaux, thèmes via `resource_tags`) dans le
bucket public `parody-evaluations` et la table `parody_evaluations`. La page publique
`/presques-evaluations` est lisible **sans compte** ; elle ne joint pas `profiles` (fermée à `anon` :
la jointure faisait échouer toute la requête) et **échoue en
500** plutôt que d'afficher une liste vide. Édition et suppression : propriétaire seulement (RLS +
vérification explicite). Règles du stockage (`20261224181132`, celles de la prod) : tout le monde lit,
le prof dépose, le propriétaire du fichier le remplace et le retire ; ni l'admin ni un élève
n'écrivent. Le bucket lui-même est créé par `supabase/seed.sql`.

## Le mode test du prof

Un prof `is_test` est toujours en mode test ; un autre bascule `user_preferences.test_mode_enabled`
par `TestModeToggle` (tableau de bord) → `POST /api/test-mode` → rechargement complet de la page.
`getTeacherTestMode` filtre ensuite élèves de classe, résultats de contrôle, énigmes, paquets SRS
assignés (`src/lib/server/students.ts` et les pages et routes prof qui appellent `getTeacherTestMode`).

## Invariants

1. **Un contrôle n'est corrigé que par le serveur** ; `/api/tests/save` refuse un
   `assignmentId` (400). Les séries libres restent corrigées par le navigateur (ADR 0001).
2. **La graine et l'attendu ne quittent jamais le serveur** pendant une tentative : seules les
   questions publiques partent ; la correction arrive avec la note.
3. **Une tentative compte dès son démarrage** ; une tentative ouverte se reprend sans en coûter une.
4. **Le verrou de série est tenu par la base**, pas par l'application : le drapeau `locked` de
   `getTeacherSeries` sert à l'affichage seulement.
5. **Pas de carte de cours** (non évaluable) dans une forme qui corrige : contrôle, course aux
   nombres, contrôle blanc (`seriesFormExcludesCourseCards`, ADR 0009 précisée le 2026-11-09). Une
   série faite seulement de cartes, lancée sous l'une de ces formes, s'arrête sur un message. Une
   question de cours évaluable (QCM, vrai/faux…) n'est jamais retirée.
6. **Lire avec le client de l'utilisateur, écrire avec service_role** dans `evaluation-attempts.ts`,
   après vérification explicite de l'identité et des droits.
7. **Le mode test sépare** : un prof ne voit jamais vrais élèves et élèves de test ensemble.

## Comment étendre

- **Nouvelle forme de série** : ajouter la valeur à `TestMode` et à `TEST_MODES` (`test-launch.ts`),
  un composant dans `src/lib/components/test/`, le choix dans `TestModeDialog` et `SeriesLinkShare`,
  la contrainte `mode` de `test_sessions`. Pour qu'elle soit **notée**, il faut aussi
  `EvaluationForm`, `evaluationFormSchema` et la contrainte de `evaluations.form`.
- **Nouveau réglage de contrôle** : colonne (migration additive), `evaluationSettingsSchema`,
  `EvaluationConfigForm`, `createEvaluation`/`updateEvaluation`, et **le lire** dans
  `startEvaluationAttempt` (comme `shuffle_questions`, lu par `attemptOrder` : ordre tiré une fois au
  démarrage, rangé dans les positions, donc gardé à la reprise ; V72).
- **Toucher à la correction** : c'est [questions.md](questions.md) (`grading.ts`). La note d'une copie
  est stockée, mais le statut **par case** d'une copie relue est recalculé (`readSubmittedCopy`) : un
  validateur modifié change ce détail, pas la note.

## Tests

- Unitaires serveur : `src/lib/server/__tests__/` (`evaluations`, `evaluation-breakdown`, `series`, `chapter-series`,
  `grading-budget`, `evaluation-attempts-srs`, `evaluation-curriculum-points`) ;
  `src/lib/server/validation/__tests__/evaluations.test.ts`.
- Routes : `src/routes/api/evaluations/assignments/[id]/start/__tests__/start.test.ts`,
  `src/routes/api/evaluations/assignments/[id]/__tests__/overview.test.ts` (page d'attente),
  `src/routes/api/evaluations/attempts/[id]/submit/__tests__/submit.test.ts`,
  `src/routes/api/tests/save/__tests__/`, `src/routes/api/series/__tests__/series-route.test.ts`,
  `src/routes/(protected)/dashboard/teacher/assessments/[id]/results/__tests__/page.server.test.ts`,
  `src/routes/(protected)/dashboard/teacher/assessments/__tests__/archive-actions.test.ts`,
  `src/routes/(protected)/dashboard/teacher/assessments/[id]/assign/__tests__/assign-students.test.ts`,
  `src/routes/(public)/automaths/test/__tests__/evaluation-notee.svelte.test.ts`.
- Composants : `src/lib/components/test/__tests__/`, `src/lib/components/assessments/__tests__/` ;
  utilitaires : `src/lib/utils/__tests__/test-launch.test.ts`, `test-score.test.ts`.
- Intégration (Supabase local) : `tests/integration/evaluation-notee-serveur.test.ts`,
  `evaluation-tentatives.test.ts`, `series-evaluations.test.ts`, `series-evaluations-code.test.ts`,
  `acces-evaluation-eleve-archive.test.ts`, `evaluation-archivee-eleve.test.ts`, `series-de-chapitre.test.ts`,
  `presques-evaluations-visiteur.test.ts`, `presques-evaluations-stockage.test.ts`, `test-sessions-mode-flash.test.ts`,
  `competence-referentiel.test.ts`, `bilan-controle.test.ts`.
- La saisie des observations (`save_evaluation_task_grid`) a son test d'intégration
  (`saisie-observations-reecriture.test.ts`). **Sans test dédié** : le formulaire de dépôt des
  presques évaluations (la lecture publique et les règles du stockage sont testées) et le basculement du mode test (les tests des pages prof
  s'en servent comme décor).

## Décisions (ADR)

[0001](../adr/0001-correction-cote-client.md) correction dans le navigateur (séances libres) ·
[0008](../adr/0008-referentiel-famille-a-abandonne.md) famille A abandonnée ·
[0009](../adr/0009-carte-de-cours-type-explicite.md) carte de cours ·
[0011](../adr/0011-fiche-d-automatismes-figee-par-graine.md) série figée par graine (fiches) ·
[0015](../adr/0015-evaluation-notee-correction-serveur.md) contrôle (évaluation notée) corrigé par le serveur ·
[0060](../adr/0060-reponses-comptees-partout-acquis-sur-deux-jours.md) chaque réponse compte, un acquis se prouve sur deux jours.

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

### À savoir (voulu)

- **Temps de course par défaut** : 5 min dans `TestModeDialog` (séance libre), 7 min pour un
  contrôle.
- **Le code garde les anciens noms** : les écrans disent **contrôle** et **observation** depuis le
  2026-10-11, mais les URL (`/assessments`, `/evaluation-tasks`), les tables et les identifiants
  (`evaluations`, `EvaluationCard`…) n'ont pas été renommés. Les notifications déjà envoyées
  gardent « évaluation ».

### Points non vérifiés

- **Fenêtre de choix du panier** (`TestModeDialog`) : un clic sur une carte lance la série ; seule la
  Course aux nombres affiche d'abord le temps imparti, puis « Commencer le test ». La fenêtre défile
  (`max-h-[90vh]`) : avec quatre cartes, elle dépasse un écran bas.
