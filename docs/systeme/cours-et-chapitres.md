---
rubrique: contenus
couvre:
  - 'src/lib/server/{chapter*,chapters*,series-mastery,objective-mastery,content-owner,template-content,template-guard,template-preview,template-preview-access,class-sessions,course-share-tokens,curriculum*,journal*,programme-tree,programme-tags,school-year}.ts'
  - 'src/lib/server/validation/{chapter*,chapters,curriculum,journal,academic}.ts'
  - 'src/lib/server/progression/**'
  - 'src/lib/server/programmes/**'
  - 'src/lib/programmes/**'
  - 'static/programmes/**'
  - 'src/lib/components/{cours,journal,progression,programme}/**'
  - 'src/lib/journal/**'
  - 'src/lib/curriculum/**'
  - 'src/lib/components/templates/{Chapter,Template}*.svelte'
  - 'src/lib/components/templates/{index.ts,__tests__/**}'
  - 'src/lib/components/{ClassScheduleGrid,ScheduleEntryModal}.svelte'
  - 'src/lib/types/{chapter*,chapters,journal}.ts'
  - 'src/lib/utils/{academic-period,chapter-check-block,objective-progress,class-sessions,schedule,timetable,week-config,timeMatching,programme-tree,programme-map,template-select-items}.ts'
  - src/lib/utils/current-lesson.ts
  - 'src/routes/api/teacher/{chapter-templates,curriculum,periods,template-options}/**'
  - 'src/routes/api/teacher/journal/**'
  - src/routes/api/teacher/chapters/+server.ts
  - 'src/routes/api/teacher/chapters/*/+server.ts'
  - 'src/routes/api/teacher/chapters/*/{checklist,document-upload-url,documents,exercises,progress,reorder,sections}/**'
  - 'src/routes/(protected)/dashboard/teacher/{cours,cahier-texte,avancement,programme}/**'
  - 'src/routes/(protected)/dashboard/teacher/contenu/templates/**'
  - 'src/routes/(protected)/dashboard/student/{cours,cahier-texte,progression,notions}/**'
  - 'src/routes/(public)/cahier/*/+page.{server.ts,svelte}'
  - 'src/routes/api/student/journal-homework/**'
  - 'src/routes/(public)/cours/**'
  - 'src/lib/server/class-notes/**'
  - 'src/lib/{types,utils}/class-notes.ts'
  - 'src/routes/api/class-notes/**'
  - 'src/routes/api/teacher/class-notes/**'
verifie: 2026-12-08
---

# Le cours : chapitres, cahier de texte, programme

> Première doc de cette zone. Elle verse ce qui reste vrai des journaux archivés
> ([mon-cours-chapitres](../archive/wip/mon-cours-chapitres-progress.md),
> [chapitre-sections-spec](../archive/wip/chapitre-sections-spec.md),
> [séries dans un chapitre](../archive/wip/series-de-questions-dans-un-chapitre-spec.md),
> [cahier de texte, travaux multiples](../archive/wip/cahier-texte-travaux-multiples-progress.md),
> [activités écrites dans le texte de la séance](../archive/wip/cahier-de-texte-progress.md),
> [suivi du programme](../archive/wip/suivi-programme-progress.md),
> [progression élève](../archive/wip/progression-eleve-progress.md)) et du chantier clos
> [publication progressive](../wip/publication-progressive-progress.md).
> Revérifiée en entier le 2026-12-08 (`verifie:`). Chaque section porte sa propre date (« _Vérifié le AAAA-MM-JJ._ » en fin de section).

## En clair

### Ce que ça fait

Trois outils du prof qui fait cours à une classe, et ce que l'élève en voit.

**Mon cours** range le cours de chaque classe en **chapitres**. Un chapitre se découpe en
**sections** (par défaut : Préparation, Le cours, Les exercices, Méthodes, Résumé, Bilan), qui
reçoivent des objectifs, des exercices, des fiches, des documents (PDF, images, liens Google Drive),
des séries de questions et des exercices Blocs. Le prof prépare tout à l'avance, puis **publie au
fur et à mesure** : un chapitre devient visible des élèves, et chaque élément du chapitre se publie
à part. Publier une fiche la donne à toute la classe ; publier un exercice ou un exercice Blocs
l'ouvre à la classe.

En bas d'un chapitre, le bloc **« Je vérifie que j'ai compris »** rassemble les séries qui ont un
type (Cours, Méthodes, Applications, Problèmes, Bilan…), rangées par notion. Chaque série y est une
tuile avec un rond par modèle de questions : un modèle est réussi quand l'élève l'a eu juste deux
jours de suite où il y a répondu, où qu'il ait répondu (série, révision, contrôle). La tuile passe
du gris (rien fait) à l'orange (commencé) puis au vert (tout réussi). Le prof voit le même compte
pour toute la classe dans un tableau, un élève par ligne.

Un chapitre peut venir d'un **modèle de chapitre** : le prof le prépare une fois (« Mes contenus »,
onglet « Modèles de chapitres ») et s'en sert dans plusieurs classes. Le chapitre reste **lié** au
modèle : une correction du modèle arrive dans chaque classe, sans rien publier ni effacer ; chaque
classe garde son rythme de publication.

**Le cahier de textes** tient une **séance** par classe et par jour de cours : ce qui a été fait,
écrit en **encadrés** (Cours, Exercices, Évaluation, Automatismes, Correction), et les **travaux à
faire**, chacun avec sa date « À rendre pour ». Le texte peut citer des ressources (chapitre, fiche,
exercice, série, contrôle, exercice Blocs ou Python) : chez l'élève, elles deviennent des liens.
Citer une ressource **n'ouvre rien** : sous chaque travail, la page dit si la ressource est déjà
ouverte à la classe et propose « L'ouvrir à la classe » (« Le donner à la classe » pour un
contrôle).

<!-- capture: /dashboard/teacher/cahier-texte?class=44444444-4444-4444-8444-444444444444&week=2026-12-14 compte=prof zone="main [class*=grid-cols-7]" -->

![La semaine du cahier de textes d'une classe : une séance publiée le mardi, les jours de cours prévus](images/cahier-semaine.webp)

Une séance publiée se lit par les élèves. Les travaux à faire d'une séance **non publiée** arrivent
quand même dans « Mon travail » des élèves, sans le texte de la séance : le prof peut donner du
travail sans rédiger la séance.

<!-- capture: /dashboard/student/cahier-texte/c6fe8e9d-5dbb-4101-9609-af679924efee compte=eleve -->

![Une séance lue par l'élève : le chapitre cité, les encadrés Cours et Exercices, la série en lien](images/cahier-seance.webp)

Un travail est **fait** quand l'élève coche « Fait ». Un travail qui ne fait que citer des
ressources se coche tout seul quand l'élève les a finies : la fiche entière, l'exercice Blocs ou
Python réussi, le contrôle passé, l'exercice marqué « complété », chaque modèle de la série réussi
depuis la séance. Le prof voit, à côté de chaque travail enregistré, combien d'élèves l'ont fait
(« 18 / 27 »), jamais lesquels.

Une fiche citée dans un encadré **Évaluation** est un **sujet** : elle reste cachée aux élèves
(ni lien, ni nom, partout où elle est citée) jusqu'à la fin du cours de la dernière séance qui la
cite. Ensuite, l'élève la lit avec sa correction. Un sujet n'est jamais distribué, et le site refuse
de le distribuer avant l'heure, par toutes les voies (cahier, « Distribuer », chapitre).
En cours particulier, si le cours est annulé ou saute, le sujet attend la fin du prochain cours, même
si aucun n'est encore prévu ; pour le montrer avant, le prof retire l'encadré Évaluation de
chaque séance qui le cite.

**Notes de cours** montre à une classe les PDF d'un dossier du Google Drive du prof : par exemple ses
notes manuscrites prises pendant un cours particulier, que GoodNotes y sauvegarde tout seul. Les
fichiers restent dans Drive ; Chiphre les lit et les transmet, l'élève n'a pas besoin de compte
Google.

**Le programme** : le prof y lit les points du programme officiel de chaque niveau (page
« Programme », en liste, en carte ou en BO). Chaque séance compte les points qu'elle travaille :
ceux écrits en **pastille** dans le texte, et ceux qu'apportent les ressources citées (les points
d'un exercice, des modèles d'une série…). La page **« Avancement »** dit, point par point, combien
de séances de l'année l'ont travaillé, et ce qui n'a pas encore été vu.

### Comment s'en servir

**Le prof — le cahier de textes** (entrée « Cahier de texte ») :

1. Choisir la classe ; la semaine s'affiche, avec les jours où la classe a cours (« Cours prévu »)
   tirés de son emploi du temps, vacances exclues. Cliquer un jour ouvre sa séance.
2. Écrire ce qui a été fait. `[[` ouvre le choix des ressources à citer, en proposant d'abord
   celles des chapitres de la classe et des dernières séances ; `[[point:` cherche un point du
   programme pour le poser en pastille. Citer le chapitre en tête de séance fait remonter ses
   ressources en premier.
3. « Ajouter un travail » : le texte, puis « À rendre pour » ; la date proposée est le prochain
   cours. Sans emploi du temps, la date est libre et la page le dit (« Renseigner l'emploi du
   temps »).
4. Cocher « Publier immédiatement (visible par les élèves) », ou laisser la séance en brouillon ;
   « Enregistrer ». Le bouton « Publiée » / « Non publiée » en haut d'une séance change ce choix.
5. Sous la séance, le bilan **« Programme travaillé »** liste les points de la séance, chacun avec
   ce qui l'apporte ; il se met à jour pendant la frappe, mais rien n'est compté avant
   « Enregistrer ».

Raccourci : depuis la page d'une fiche, d'un exercice, d'un exercice Blocs ou Python, d'une
construction ou d'une série, et depuis la carte d'un contrôle, **« Ajouter au cahier de texte »** choisit la classe, propose la séance du jour
(ou le dernier cours) et l'échéance, et ajoute le travail à la fin de la séance.

**Le prof — Mon cours** (entrée « Mes cours ») :

1. Choisir la classe, puis « Nouveau chapitre », ou « Créer depuis un modèle » pour un chapitre
   lié à un modèle. Les chapitres se réordonnent en les faisant glisser.
2. Dans un chapitre, le **plan** : « Ajouter » (Objectif, Corvée — un exercice —, Fiche, Document,
   Série, Exercice Blocs) dans une section, glisser un élément d'une section à l'autre, renommer, masquer
   ou supprimer une section.
3. Publier chaque élément quand la classe en a besoin (« Publier », « Publier et distribuer » pour
   une fiche, « Publier et ouvrir » pour un exercice), et rendre le chapitre « Visible par les
   élèves ». « Tout publier (n) », en tête d'une section, de « Non classé », du bloc « Je vérifie
   que j'ai compris » et de chacun de ses groupes, publie d'un coup ce qui est encore préparé,
   après confirmation. Retirer la publication d'une fiche la retire du chapitre, pas de « Mon
   travail ».
4. Dans un chapitre lié, un élément du modèle ne se supprime pas : il se **masque**. « Détacher »
   copie tout le contenu du modèle dans le chapitre, qui ne suit plus le modèle.
5. « Faire un modèle de ce chapitre » crée un modèle à partir d'un chapitre réussi, pour d'autres
   classes ; « Voir comme un élève », sur la page du modèle, le montre tel que l'élève le lira.

<!-- capture: /dashboard/teacher/cours/44444444-4444-4444-8444-444444444444/e9e00000-0000-4000-8000-0000000000e8 compte=prof zone="main section [data-slot=card]" -->

![Une section du plan d'un chapitre côté prof : une série venue du modèle, sa forme, « Visible par les élèves », « Retirer », « Masquer »](images/cours-plan-chapitre.webp)

**Le prof — Notes de cours** : « Mes cours », bouton « Notes de cours » de la classe, puis dans la carte :

1. Dans Google Drive, partager le dossier de l'élève, en « Lecteur », avec l'adresse du compte robot
   (la carte rappelle ces étapes et donne l'adresse à copier). Le dossier peut mettre deux ou trois
   minutes à apparaître : « Actualiser la liste ». Jamais le dossier « Goodnotes » entier.
2. « Associer un dossier », choisir, vérifier le contenu affiché et le nombre d'élèves qui le verront, puis « Associer ce dossier ».
3. Une note est lisible par l'élève dès qu'elle arrive dans Drive. « Masquer » la lui retire,
   « Réafficher » la rend. « Dissocier le dossier » retire toute la rubrique ; rien n'est effacé dans
   Drive.

**Le prof — les liens sans compte.** Sur la page du cahier et sur la page Mon cours d'une classe,
« Créer le lien » donne un **lien de consultation** (et son QR code), pour les élèves sans compte et
leurs familles : il fait seulement **lire** les séances publiées (cahier) ou le cours publié (cours).
Ce sont deux liens distincts. Ils expirent à la fin de l'année scolaire ; « Renouveler » en donne un
nouveau et ferme l'ancien, « Révoquer » le ferme. Le texte des séances et du cours se lit par
quiconque a le lien : n'y nommer aucun élève.

**Le prof — programme et avancement.** Page « Programme » : choisir le niveau, lire les points ;
renommer un point ou l'archiver (il ne compte plus, et réapparaît seulement là où il a déjà servi).
Page « Avancement » : choisir la classe ; « Seulement les points non vus » montre ce qui reste à
faire.

**L'élève** :

- « Mes cours » : les « Notes de cours » de sa classe (la plus récente en haut, les sous-dossiers en
  titres), les chapitres visibles de ses classes, leurs éléments publiés, ses objectifs
  (« Objectifs du chapitre » : « M'entraîner » et « Me tester », un état gris, orange ou vert ; une
  case à cocher soi-même quand l'objectif n'a pas de question), « Réviser ce chapitre » quand des questions du chapitre sont
  à revoir (en flash-cards, en mode saisie ou en QCM, au choix), et ses tuiles « Je vérifie que j'ai compris ».
- « Cahier de texte » : les séances publiées de la semaine et les « Prochains travaux à rendre ».
- « Mon travail » : tous ses travaux, rangés par « En retard », « Cette semaine », « Plus tard »,
  « Sans échéance », « Fait cette semaine », avec la case « Fait » ou l'avancement (« 2 / 5 modèles
  faits »).
- « Ma progression » : « Ce que je sais faire » et « Ma façon de faire des maths ».

<!-- capture: /dashboard/student/cahier-texte?class=44444444-4444-4444-8444-444444444444&week=2026-12-14 compte=eleve -->

![Le cahier de textes vu par l'élève, sur téléphone](images/cahier-eleve.webp)

### Les décisions et pourquoi

- **Publication élément par élément** (ADR 0005) : le prof prépare tout un chapitre et le livre au
  rythme de la classe ; l'élève reçoit ce qui est publié dans les chapitres visibles de sa classe,
  et un élève qui quitte la classe garde ce qu'il a reçu, sans rien recevoir de plus.
- **Un titre de section ne fuit pas** : une section sans rien de publié n'apparaît pas chez
  l'élève (un titre comme « Contrôle vendredi » en dirait trop).
- **Le modèle possède son contenu, le chapitre le relie** (ADR 0029, 2026-10-14) : une correction du
  modèle arrive dans toutes les classes ; rien n'est effacé chez un élève qui l'avait reçu.
- **Le cours et le cahier se lisent par deux liens distincts** (ADR 0025) : l'un n'ouvre pas
  l'autre, et aucun n'inscrit dans la classe.
- **Le cahier de textes donne le travail de la classe** (ADR 0053) : « Mon travail » de l'élève se
  remplit depuis le cahier ; citer une ressource n'ouvre rien, l'ouvrir est un geste à part.
- **Le texte de la séance fait foi** pour le programme (2026-12-08) : plus de cases à cocher, les
  points viennent des pastilles et des ressources citées ; un point traité dans un exercice est
  vu, on ne l'écarte jamais.
- **Cinq encadrés, pas un de plus** (2026-12-08) : une activité de découverte s'écrit dans un
  encadré Cours ou Exercices ; un manuel se cite en texte libre.
- **Un sujet d'évaluation n'est jamais distribué** (2026-12-08) : plusieurs sujets sont possibles,
  contre la triche ; il reste caché jusqu'à la fin du cours de l'évaluation.
- **« Avancement » compte ce qui a été enregistré** (2026-12-09) : une séance dont les ressources
  reçoivent leurs points plus tard ne s'allume qu'une fois réenregistrée.
- **Une série citée est faite en une fois** : chaque modèle juste depuis la séance suffit, pour
  qu'une série donnée pour le lendemain puisse être faite le soir même (le bloc « Je vérifie que
  j'ai compris » demande, lui, deux jours).
- **Une échéance est un jour de cours** ; une échéance déjà enregistrée qui ne l'est plus (emploi
  du temps changé) est gardée et signalée, sans bloquer (2026-12-13).
- **Les notes de cours restent dans Drive** (ADR 0061, 2026-12-28) : rien n'est copié dans Supabase ;
  une note est visible aussitôt arrivée, sans geste de publication, et se masque.
- **Aucune vidéo ni image d'un autre site ne se charge au cahier** (2026-11-06 et 2026-11-09) :
  elles deviennent des liens, pour qu'aucun site tiers ne voie qui lit le cahier.

### Ce qu'on pourrait améliorer

- **Notes de cours** : dissocier un dossier oublie quelles notes étaient masquées (l'écran le dit).
- **Copier une séance vers une autre classe du même niveau** : voulu, pas encore fait.
- « Avancement » ne se met pas à jour quand une ressource déjà citée reçoit ses points ; il faut
  réenregistrer la séance.
- « Voir comme un élève » existe pour un modèle, pas pour le chapitre d'une classe.
- Les exercices Blocs n'apparaissent pas dans le lien du cours ; les exercices Python n'entrent
  pas dans les chapitres.
- Un élève qui lirait ses séances par l'API verrait encore le **nom** d'un sujet d'évaluation
  caché (pas la fiche).
- Au registre des écarts : formules d'un point en LaTeX brut dans les pastilles (V277), deux
  pastilles identiques une fois coupées (D52), pastille automatique absente d'une référence en
  partie en gras (V278), fiche déjà distribuée puis désignée comme sujet (D53), Entrée en fin de séance parfois sans effet (E107), deux « Ajouter au
  cahier de texte » simultanés sur la même séance (L192).
- Le tableau du bloc « Je vérifie que j'ai compris » n'est pas prévu au-delà de ~150 élèves dans
  une classe.

## À quoi ça sert

Trois surfaces du même métier, celui du professeur qui fait cours à une classe :

1. **Mon cours** : les **chapitres** de chaque classe, rangés en **sections**, avec leurs
   contenus (documents, exercices, fiches, objectifs à cocher, séries de questions de cours). Le
   prof prépare tout, puis **publie au fur et à mesure**. Un chapitre peut venir d'un **modèle de
   chapitre** et en recevoir les mises à jour.
2. **Le cahier de texte** : une **séance** par classe et par date, avec ce qui a été fait, écrit en
   **encadrés d'activité** (Cours, Exercices, Évaluation…), et ses **travaux à faire** (chacun avec son échéance). L'élève le lit dans son
   tableau de bord ; une famille sans compte le lit par un **lien de partage**.
3. **Le programme** : l'arbre `curriculum_*` d'un niveau, éditable par le prof (page
   **Programme**), sa **couverture** par les séances (page **Avancement**) et la **progression**
   de l'élève (page « Ma progression »).

Vocabulaire : [CONTEXT.md](../../CONTEXT.md) §« Le cours » (chapitre, modèle, instanciation,
fiche, cahier de texte, les **trois sens de « publier »**) et §« Le référentiel pédagogique »
(thème, objectif, point du programme). Ne pas confondre le **chapitre de Mon cours**
(`class_chapters`, propre à une classe) avec le **chapitre de classement** des exercices de
l'[ADR 0018](../adr/0018-chapitres-liste-tenue-par-le-prof.md), remplacé par la notion de
l'[ADR 0019](../adr/0019-classement-branche-notion-sous-notion.md).

Docs voisines, à lire plutôt que recopier :

- les tables, leurs policies et `published_at` : [base-de-donnees.md](base-de-donnees.md),
  domaine « Chapitres et cahier de texte » ;
- les fiches, leur distribution et la fiche ouverte depuis le cahier public :
  [fiches-et-pdf.md](fiches-et-pdf.md) ;
- les séries et l'entraînement libre : [questions.md](questions.md) ;
- le **paquet d'un chapitre** (révision espacée des questions de cours) et `chapter_decks` :
  [srs.md](srs.md) ;
- le contenu des programmes officiels : [programmes/](programmes/).

_Vérifié le 2026-12-08._

## Carte du code

### Mon cours — serveur (`src/lib/server/`)

| Fichier                        | Rôle                                                                                                                                                                                                                                                                                                                                                       |
| ------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `chapters.ts`                  | CRUD des chapitres et de leurs contenus (documents, objectifs, exercices, fiches) ; ordre des chapitres `nextChapterDisplayOrder`, `reorderChapters` ; lectures élève `getChapterWithContent`, `toggleChecklistItem`.                                                                                                                                      |
| `chapters-publication.ts`      | `setContentPublication` : écrit `published_at` sur un contenu, via la table de correspondance **fermée** `CHAPTER_CONTENT_TABLES` (type de contenu → table) ; `listDistributedWorksheetIds`.                                                                                                                                                               |
| `chapters-publication-bulk.ts` | « Tout publier » : `publishChapterContents` (publiés comptés, refusés avec leur raison), `publishManySchema`, `publicationErrorMessage` (message montré au prof, partagé avec `setPublication`).                                                                                                                                                           |
| `chapter-sections.ts`          | Sections : `listSections`, `createSection`, `renameSection`, `deleteSection`, `reorderSections`, `assignToSection`, `placeInSection`.                                                                                                                                                                                                                      |
| `chapter-series.ts`            | Séries rattachées : `linkSeries`, `setSeriesForm`, `unlinkSeries`, `listChapterSeries`, `listAvailableSeries` ; erreurs typées `ChapterSeriesError` (→ 404 / 409 / 500).                                                                                                                                                                                   |
| `chapter-blockly.ts`           | Exercices Blocs d'un chapitre ou d'un modèle : `linkBlocklyExercise` (ses exercices non archivés), `unlinkBlocklyExercise`, `openChapterBlocklyRow` (publier = ouvrir à la classe), `listTeacherChapterBlockly`, `listAvailableBlocklyExercises`, `listStudentChapterBlockly` (« Réussi ») ; erreurs typées `ChapterBlocklyError`.                         |
| `chapter-plan.ts`              | `buildChapterPlan` : le plan du chapitre **tel que l'élève le voit** (sections dans l'ordre, `UNASSIGNED_SECTION_ID` pour le non-classé).                                                                                                                                                                                                                  |
| `chapter-check-table.ts`       | Tableau du prof du bloc « Je vérifie que j'ai compris » : `publishedCheckSeries`, `buildCheckTable`, `loadCheckTable` (élèves × séries publiées, maîtrise par `readClassMastery`).                                                                                                                                                                         |
| `course-share-tokens.ts`       | Lien du cours (ADR 0025) : `getActiveCourseShareToken`, `rotateCourseShareToken`, `revokeCourseShareToken` (rend le nombre de lignes relues), `resolveCourse{ShareToken,WorksheetByShareToken,DocumentByShareToken}` (charges validées par Zod), `buildPublicCourseView`, `courseSeriesHref` et `findCourseSeriesLaunchHref` (adresse courte d'une série). |
| `chapter-templates.ts`         | Modèles : CRUD, `publishTemplate`, `archiveTemplate`, `instantiateTemplate` (lien), `detachChapterFromTemplate` (copie puis délie), `createTemplateFromChapter` (copie puis adoption), `deleteChapterTemplate` (refus si relié), `getInstantiationWithStatus` (rattachement affiché, `null` sans modèle).                                                  |
| `chapter-template-copy.ts`     | Aides de « Faire un modèle » : `readChapterContent`, `copyContentToTemplate` (lignes et fichiers copiés chez le modèle), `adoptMappedRows` (le chapitre adopte ses copies), `LINKED_TABLES_SECTIONS_LAST`. Sans module virtuel SvelteKit : importable par `tsx`.                                                                                           |
| `template-content.ts`          | Contenu POSSÉDÉ par un modèle (ADR 0029) : `listTemplateContent`, `templateHasContent`, `retireTemplateElement`, `copyStoredFile`, `removeStoredFiles`.                                                                                                                                                                                                    |
| `content-owner.ts`             | Propriétaire d'un contenu (`ContentOwner` : chapitre ou modèle) : colonne, insertion, dossier `chapters/<id>/` ou `templates/<id>/`, chemin neuf d'un fichier.                                                                                                                                                                                             |
| `template-preview.ts`          | Aperçu « Voir comme un élève » d'un modèle : `buildTemplatePreview` (pur : plan rangé comme `buildChapterPlan`, bloc « Je vérifie… », fiches en brouillon écartées, liens vers les pages de l'aperçu) et `loadTemplatePreview` (lit titres, fiches, séries, notions aux droits du professeur).                                                             |
| `template-preview-access.ts`   | `requireTemplatePreview` : garde des pages de l'aperçu (professeur propriétaire, sinon 404), rend le contenu non retiré.                                                                                                                                                                                                                                   |
| `template-guard.ts`            | `requireOwnedTemplate` : UUID valide, modèle existant, auteur = utilisateur (400 / 404 / 403 ; 500 si la lecture échoue), pour les routes et actions du contenu d'un modèle.                                                                                                                                                                               |
| `chapter-template-points.ts`   | Points du programme d'un modèle (ADR 0055) : `loadTemplateProgramme` (arbre des niveaux du modèle, ou de tous les niveaux s'il n'en a pas, archivés reliés gardés ; points reliés ; autres modèles du prof qui relient chaque point).                                                                                                                      |

Validation Zod : `src/lib/server/validation/{chapters,chapter-sections,chapter-series,chapter-templates,chapter-documents}.ts`
(`chapter-documents` : types MIME, plafond 25 Mo, `isPathInFolder` pour un dépôt de modèle).
Types : `src/lib/types/chapters.ts` (convertisseurs `dbChapterToApp`…, `ChapterContentType`) et
`src/lib/types/chapter-templates.ts` (`TemplateContent` et ses éléments `Template*`,
`ChapterTemplate`, `InstantiationWithStatus` ; aucune colonne de l'ancien système de versions
n'y est lue). Les éléments de chapitre portent `sourceId` (élément du
modèle relié, `null` si propre) et `hidden` (masqué dans ce chapitre).

_Vérifié le 2026-12-08._

### Mon cours — pages et API

- Prof : `src/routes/(protected)/dashboard/teacher/cours/` — liste par classe, puis
  `[classId]/` (chapitres de la classe : actions `create`, `update`, `delete`, `reorder`,
  `toggleVisibility`, `instantiateFromTemplate`, `shareCourseLink`, `revokeCourseLink`), puis `[classId]/[chapterId]/` (éditeur :
  actions `setPublication`, `publishMany`, `setHidden`, `setSectionHidden`, `linkExercise`, `linkWorksheet`, `linkSeries`, `setSeriesForm`,
  `createTemplate`, `detachFromTemplate`,
  objectifs…).
- Élève : `src/routes/(protected)/dashboard/student/cours/` et `cours/[chapterId]/` (plan du
  chapitre, action `toggleChecklist`).
- Sans compte (ADR 0025) : `src/routes/(public)/cours/[token]/` (tout le cours, chapitre par
  chapitre), `fiche/[id]/` (PDF en lecture), `document/[id]/+server.ts` (redirection 303) et
  `serie/[id]/+server.ts` (redirection 303 vers l'entraînement, voir plus bas).
- Composants : `src/lib/components/cours/` (`ChapterCard` (aussi dans la liste des chapitres du prof), `ChecklistSection`,
  `ChapterSeriesCard`, `ChapterCheckBlock` (bloc « Je vérifie que j'ai compris »), `ChapterRevisionButton` → `/dashboard/revisions/chapitres/[chapterId]`) et
  `cours/teacher/` (`ChapterSectionsEditor` + `section-dnd.ts`, `ChapterAddDialogs`,
  `DocumentUpload`, `PublicationToggle`, `StudentProgressTable`, `ChapterCheckTable`, `CourseShareLinkCard`).
  `ChapterSeriesCard` ne demande que titre, forme, nombre de questions et lien : la page publique
  la réutilise.
- **Rendu du plan côté élève** (lien de consultation et `dashboard/student/cours/[chapterId]`,
  même rendu depuis le 2026-11-23) : chapitre en bandeau (surtitre « Chapitre », titre, trait),
  section en petite étiquette en majuscules, documents (et fiches publiques, exercices) en
  lignes compactes `ResourceRow` (pastille du type, titre tel que saisi, bouton de
  téléchargement), regroupées dans un même cadre par `groupPlanItems` (`plan-groups.ts`) ;
  la ligne d'un exercice, côté élève connecté, mène à sa page avec `?depuis=cours&chapitre=<uuid>`
  (`studentExerciseHref`) : « Quitter » y ramène au chapitre ;
  objectifs, séries et fiches de l'élève connecté restent des blocs. ⚠️ Le titre d'un document
  n'est pas un titre HTML : la règle globale `main h3` de `app.css` (`!important`) lui donnerait
  la taille d'une section. `DocumentCard` ne sert plus qu'au prof. Modèles :
  `ChapterTemplateIndicator` dans `src/lib/components/templates/`.
- **Éditeur partagé chapitre / modèle** (ADR 0029, étape 3c) : `ChapterSectionsEditor`,
  `DocumentUpload` et `ChapterAddDialogs` (les boîtes d'ajout : objectif, exercice, fiche, série,
  document) prennent `chapterId` OU `templateId`. Le propriétaire choisit la base des routes
  d'API ; les actions de formulaire (`?/linkExercise`, `?/deleteDocument`…) portent les mêmes noms
  sur les deux pages. Côté modèle : ni publication ni distribution, la suppression s'appelle
  « Retirer du modèle ». Côté chapitre lié : un élément du modèle (`sourceId`) porte la marque
  « Modèle », ne se corrige ni ne se supprime (ni crayon d'objectif, ni forme de série, ni
  corbeille ; une section du modèle ne se renomme ni ne se supprime) — il se **masque**
  (`?/setHidden`). Un élément masqué quitte le plan ; l'interrupteur « Afficher ce qui est
  masqué (n) » (éléments et sections) le fait revenir, barré, sans publication, avec « Réafficher » ; il s'éteint de
  lui-même quand le dernier masqué est réaffiché (`$derived` écrasable). Le masquage et le lien
  (`sourceId`, éléments et sections) entrent dans l'empreinte d'affichage (`empreinteAffichage`) :
  sinon un élément masqué resterait à l'écran, et un chapitre détaché garderait ses marques
  « Modèle » et des « Masquer » en 404. Ranger une zone masqués cachés enregistre la zone
  ENTIÈRE : chaque masqué reprend sa place après l'élément qu'il suivait (`avecMasquesASaPlace`),
  jamais à égalité de rang avec un visible.
  `ChapterTemplateIndicator` dit « Chapitre lié au modèle « X » » (lien vers sa page) et
  « Détacher du modèle », que la page confirme (`ConfirmDialog`) avant `?/detachFromTemplate`.
- **Tout publier** (décision du 2026-12-29) : action `publishMany`, qui reçoit les éléments
  comptés par le bouton (`publish-batch.ts`, 300 au plus) et appelle `publishChapterContents`
  (`chapters-publication-bulk.ts`). Mêmes effets qu'un par un : fiche distribuée, exercice ouvert.
  Le serveur ne garde que les éléments de CE chapitre ; déjà publié = date gardée, masqué = refusé.
  Un refus n'arrête pas les autres : il revient en avertissement, nommé, avec sa raison (409 si rien
  n'a été publié). Pas de bouton sur une section masquée, dans un modèle, ni quand il ne reste rien.
  Pas de « Tout retirer » : « Masquer la section » dépublie déjà.
- **Section masquée** (décision du 2026-10-14, migration `20261016103600_section_masquee`) :
  dans un chapitre, chaque section — du modèle ou propre à la classe — porte « Masquer la
  section » (icône), après une confirmation qui dit que son contenu sera dépublié ; action
  `setSectionHidden` (`setChapterSectionHidden` dans `chapters-publication.ts` : filtre
  `chapter_id`, ligne écrite vérifiée, 404 sinon). La base masque et dépublie alors tout son
  contenu (`section_masquee_propage`), et la réafficher le fait revenir non publié. Dans le plan,
  une section masquée compte UNE fois dans l'interrupteur (son contenu n'est pas recompté),
  disparaît, et revient barrée (« Masquée », « Réafficher la section ») quand l'interrupteur est
  allumé — sans renommer, supprimer, ajouter, ni geste par élément. Rien ne s'y range : sa zone
  refuse le glisser-déposer dans les deux sens, et le menu « Ajouter » n'y est pas (un élément
  y naîtrait publiable ; sorti, il resterait masqué ailleurs). Réordonner les sections garde
  son rang à une section masquée cachée (`avecMasquesASaPlace`). Côté élève et lien de
  consultation, rien à filtrer : une section n'y paraît que si elle porte un contenu publié, et
  celui d'une section masquée ne l'est jamais. La page du modèle n'a pas ce bouton.
  **Le serveur le garde aussi** (2026-10-15) : `assignToSection` (donc `placeInSection` et les
  routes `sections/assign`) refuse de ranger un élément VISIBLE dans une section masquée
  (`hiddenSection`, 409) — réordonner son contenu déjà masqué reste permis ; `setLinkedElementHidden`
  refuse de réafficher seul un élément d'une section masquée (`sectionHidden`, 409 « réaffichez la
  section d'abord »). Test : `tests/integration/sections-masquees-serveur.test.ts`.
- **Points du programme d'un modèle** (ADR 0055) : bloc `TemplatePointsCard` de la page du modèle :
  les seuls points reliés, sous leur branche et leur notion (repliée, avec son nombre de points) ; « Modifier les points » (« Choisir les
  points » s'il n'y en a aucun) ouvre tout le programme des niveaux, arbre à cocher (compte « reliés / total » par branche et par notion,
  « Aussi dans : … » pour un point relié à un autre modèle du prof). Table `chapter_template_points`
  (auteur du modèle et admin seulement). Balisage : rien n'est coché dans le suivi du programme, et
  le chapitre de classe lié ne les affiche pas. Test :
  `tests/integration/chapter-template-points.test.ts`, `TemplatePointsCard.svelte.test.ts`.
- Un chapitre caché (`is_visible` faux) se dit « Invisible des élèves » ; « Masqué » est réservé
  à ce qu'une classe écarte de son plan.
- API appelées par l'interface : `api/teacher/chapters/[id]/sections/**` (éditeur de sections),
  `api/teacher/chapters/[id]/document-upload-url` et `…/documents` (dépôt d'un fichier), et leur
  miroir pour un modèle : `api/teacher/chapter-templates/[id]/sections/**`,
  `…/document-upload-url`, `…/documents`, plus `…/points` (GET, POST, DELETE : points du programme
  du modèle, ADR 0055) — seules routes restantes sous `api/teacher/chapter-templates/`. Ce sont aussi les seules sous `api/teacher/chapters/` :
  le reste du travail passe par les actions de formulaire des pages (les routes sans appelant ont
  été retirées le 2026-11-28).

_Vérifié le 2026-12-08._

### Cahier de texte

| Fichier (`src/lib/server/`)         | Rôle                                                                                                                                                                                                                                                                                                                                                                                               |
| ----------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `journal.ts`                        | Séances : `createJournalEntry`, `updateJournalEntry`, `deleteJournalEntry`, `getJournalEntriesForWeek` (vue semaine prof), `getUpcomingHomework` (élève).                                                                                                                                                                                                                                          |
| `journal-homework.ts`               | Travaux à faire : `resolveHomeworkItems` (règle des échéances), `prepareHomeworkForEntry`, `setHomeworkForEntry` (RPC `set_journal_entry_homework`), `setHomeworkForEntryChecked` (RPC `set_journal_entry_homework_checked` : refus `40001` si la liste a changé depuis sa lecture, L192).                                                                                                         |
| `journal-homework-worksheets.ts`    | Fiches citées par les travaux : `readClassDistributions`, `buildHomeworkWorksheets` (distribution retenue à l'enregistrement), `readStudentHomeworkWorksheets` (liens et avancement de l'élève), `countAutoDoneStudents` (compte du prof : fiches, exercices Blocs, contrôles, exercices, exercices Python et séries).                                                                             |
| `journal-homework-blockly.ts`       | Exercices Blocs cités par les travaux : `readStudentHomeworkBlocks` (ouverts, réussis, liens de l'élève), `readSolvedPairs`, `readClassBlocklyStates` (état par classe pour le prof), `openBlocklyToClass`.                                                                                                                                                                                        |
| `journal-add-blockly.ts`            | Raccourci « Ajouter au cahier de texte » d'un exercice Blocs : `readAddBlocklyForm`, `addBlocklyToJournal` (tout ou rien).                                                                                                                                                                                                                                                                         |
| `journal-homework-assessments.ts`   | Contrôles cités par les travaux (mon-travail PR 6) : `readStudentHomeworkAssessments` (donné, fait, lien de l'élève), `readCompletedAssessmentPairs` (compte du prof), `readClassAssessmentStates`, `giveAssessmentToClass` (`assignEvaluation`, idempotent, doublon refusé par la base lu comme « déjà donné » ; brouillon 400, archivé 409, autre prof 403).                                     |
| `journal-add-assessment.ts`         | Raccourci « Ajouter au cahier de texte » d'un contrôle : `readAddAssessmentForm`, `addAssessmentToJournal` (tout ou rien ; brouillon refusé).                                                                                                                                                                                                                                                      |
| `journal-homework-exercises.ts`     | Exercices cités par les travaux (mon-travail PR 8) : `readStudentHomeworkExercises` (ouvert selon `student_has_exercise_access`, « complété », lien de l'élève), `readCompletedExercisePairs` (compte du prof), `readClassExerciseStates` (ouvert / pas encore / public d'un autre / illisible), `openExerciseToClass` (son exercice seulement ; idempotent, réactive une affectation désactivée). |
| `journal-add-exercise.ts`           | Raccourci « Ajouter au cahier de texte » d'un exercice : `readAddExerciseForm`, `addExerciseToJournal` (tout ou rien ; exercice privé d'un autre refusé).                                                                                                                                                                                                                                          |
| `journal-homework-python.ts`        | Exercices Python cités par les travaux (mon-travail PR 9) : `readStudentHomeworkPython` (ouvert = lisible sous la RLS de l'élève, réussi = un essai `is_correct`, lien de l'élève), `readSolvedPythonPairs` (compte du prof). Pas d'« ouvrir à la classe » (Q40).                                                                                                                                  |
| `journal-add-python.ts`             | Raccourci « Ajouter au cahier de texte » d'un exercice Python : `readAddPythonExerciseForm` (dit si l'exercice est ouvert à la classe : public ou donné), `addPythonExerciseToJournal` (tout ou rien ; exercice privé d'un autre refusé ; aucune affectation écrite).                                                                                                                              |
| `journal-homework-series.ts`        | Séries citées par les travaux (mon-travail PR 10) : `readStudentHomeworkSeries` (modèles réussis depuis la séance, série introuvable), `readSeriesDoneStudents` (compte du prof), `seriesProgress` (règle pure), `readSeriesTemplates` (composition du jour par `get_series_items_for_launch`). Rien à ouvrir : une série se lance par son lien.                                                   |
| `journal-add-series.ts`             | Raccourci « Ajouter au cahier de texte » d'une série : `readAddSeriesForm`, `addSeriesToJournal` (tout ou rien ; sa propre série seulement, sinon 404).                                                                                                                                                                                                                                            |
| `journal-homework-constructions.ts` | Constructions citées par les travaux (mon-travail PR 11) : `readStudentHomeworkConstructions` (publiée = rendue par `get_public_constructions`, lien ; brouillon ou effacée = titre inerte, « Pas encore disponible »). Aucun suivi : la ligne garde la coche (`construction` hors de `TRACKED_KINDS`).                                                                                            |
| `journal-add-construction.ts`       | Raccourci « Ajouter au cahier de texte » d'une construction : `readAddConstructionForm` (dit si elle est publiée : brouillon permis, le dialogue prévient), `addConstructionToJournal` (tout ou rien ; construction illisible sous la RLS du prof : 404).                                                                                                                                          |
| `journal-share-tokens.ts`           | Lien de partage : `rotateShareToken`, `revokeShareToken`, `getActiveShareToken`, `resolveShareToken`, `resolveWorksheetByShareToken`.                                                                                                                                                                                                                                                              |
| `journal-resource-suggestions.ts`   | Sélecteur `[[` d'une séance : `loadJournalResourceSuggestions` (chapitres de la classe et leur contenu, références récentes), `buildChapterSuggestions`.                                                                                                                                                                                                                                           |
| `school-year.ts`                    | Année scolaire, **une règle** (L38) : `currentSchoolYear` (dates de l'école par la fonction SQL `current_school_year`, sinon 1er sept. → 31 août ; page Avancement), `schoolYearExpiry` / `classSchoolYearExpiry` (expiration des liens : dernier jour de cette même année, 23:59:59 UTC ; une fin d'année à plus de 18 mois du jour d'émission retombe sur le 31 août qui vient).                 |
| `class-sessions.ts`                 | `getClassSessionCalendar`, `getUpcomingSessionDates` : les jours où la classe a cours (emploi du temps moins vacances) ; `betweenSchoolYears` : le jour tombe entre deux années de l'école, moins de 100 jours après la fin de la précédente (`SUMMER_MAX_DAYS` ; l'été, pour « Aujourd'hui »).                                                                                                    |

Calcul pur : `src/lib/utils/class-sessions.ts` (`computeSessionDates`, `isSessionDate`,
`DEFAULT_SESSION_LIMIT`). Validation : `src/lib/server/validation/journal.ts`. Types :
`src/lib/types/journal.ts`.

Pages : `src/routes/(protected)/dashboard/teacher/cahier-texte/` (semaine ; actions `shareLink`,
`revokeShareLink`) et `cahier-texte/[classId]/[date]/` (éditeur de séance : `create`, `update`,
`delete`, `publish`) ; `src/routes/(protected)/dashboard/student/cahier-texte/` et
`[entryId]/` ; `src/routes/(public)/cahier/[token]/` (sans compte). Composants :
`src/lib/components/journal/` (`JournalWeekGrid`, `JournalEntryCard`, `HomeworkCard`,
`JournalDatePicker`, `JournalContent`, `CitedWorksheets`, `CitedBlocks`, `CitedAssessments`, `CitedExercises`). Format du texte : `src/lib/journal/content.ts`
(`journalContentPreview`) ; fiches, exercices Blocs, contrôles et exercices cités d'une ligne : `src/lib/journal/homework-citations.ts`
(`citedWorksheets`, `citedBlocklyExercises`, `citedAssessments`, `citedExercises`, `isCitationOnly`). API de l'éditeur (prof seul) :
`api/teacher/journal/cited-worksheets` (distributions des fiches citées) et
`api/teacher/journal/open-worksheet` (« L'ouvrir à la classe », `distributeWorksheetToClass` de
`chapters-publication.ts`) ; `api/teacher/journal/cited-blocks` (état des exercices Blocs cités
pour une classe) et `api/teacher/journal/open-blockly` (affectation à la classe) ; `api/teacher/journal/cited-assessments`
(état des contrôles cités : donné / pas encore donné / archivé / brouillon) et
`api/teacher/journal/give-assessment` (« Le donner à la classe » ; prévient les élèves) ;
`api/teacher/journal/cited-exercises` (état des exercices cités) et `api/teacher/journal/open-exercise`
(affectation à la classe, sans date). Raccourci depuis
la page d'une fiche : `api/teacher/journal/add-worksheet` (GET : formulaire ; POST : écriture),
`src/lib/server/journal-add-worksheet.ts`, dialogue `AddWorksheetToJournalDialog` ; depuis la page
d'un exercice Blocs : `api/teacher/journal/add-blockly` (GET, POST),
`src/lib/server/journal-add-blockly.ts`, dialogue `AddBlocklyToJournalDialog` ; d'un contrôle
(bouton sur sa carte de « Mes contrôles », publié seulement) : `api/teacher/journal/add-assessment`,
`src/lib/server/journal-add-assessment.ts`, dialogue `AddAssessmentToJournalDialog` ; d'un exercice
(page `contenu/exercices/[id]`) : `api/teacher/journal/add-exercise`, `src/lib/server/journal-add-exercise.ts`,
dialogue `AddExerciseToJournalDialog`. Texte de la ligne :
`src/lib/journal/worksheet-line.ts` (`blocklyLineContent`, `assessmentLineContent`, `exerciseLineContent`).

_Vérifié le 2026-12-13._

### Programme, couverture, progression

| Fichier                                                     | Rôle                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| ----------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/lib/server/curriculum.ts`                              | `curriculumDbError` (erreur Postgres → HTTP). L'ancien arbre (`getCurriculumTree`, thème → objectif → point) a disparu à l'étape 3 (B2).                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `src/lib/server/programme-tree.ts`                          | `getProgrammeTree` : points d'un niveau et leurs nœuds, lus explicitement (pas de `!inner`) ; `getProgrammeTreeKeeping` : le même, archivés masqués sauf ceux qu'on lui donne (déjà cochés ou tagués) ; `getAutomatismesTreeKeeping` : la liste d'automatismes d'un niveau, points d'autres niveaux compris, même règle des archivés ; `loadNodesWithAncestors`, `PROGRAMME_POINT_COLS` ; `getProgrammeMap` : l'arbre **complet** (nœuds actifs lus par pages de 1 000, plafond PostgREST) et les points actifs du niveau, plus les nœuds archivés qui portent encore un point. |
| `src/lib/utils/programme-tree.ts`                           | `buildProgrammeTree` (branche > notion > points ; ordre de l'arbre `position` puis nom, ordre du BO `display_order`), `filterTreePoints` (notions et branches vidées retirées), `hideArchivedPoints` (archivés gardés sur demande), `taggableNodeIds` (nœuds où un exercice peut prendre un point), `countArchivedPoints`, `placeOfNode` (notion et branche d'un nœud, `null` si un maillon manque).                                                                                                                                                                            |
| `src/lib/utils/programme-map.ts`                            | `buildProgrammeMap` : la carte, arbre complet branche > notion > sous-notion, points du niveau en feuilles (sur leur notion ou leur sous-notion), compteurs attendus / approfondissements descendants compris ; points archivés exclus, nœud archivé gardé seulement s'il porte un point ; nœud introuvable, point sur une branche, exigence ou type inconnus → erreur. `hideEmptyNodes`, `countsLabel`, `kindLabel` (type du point en français), `defaultOpenIds`, `pointHolderIds`, `branchColor` (palette du diagramme de l'arbre), `linkPath`.                              |
| `src/lib/components/programme/ProgrammeMap.svelte`          | La carte mentale d'un niveau, une par branche, de gauche à droite. Boîtes en HTML (les libellés portent des maths, rendues par `InlineMarkdown`) ; seules les courbes sont en SVG, recalculées depuis la position des boîtes (attachment : `ResizeObserver` + `MutationObserver` sur l'arbre, le SVG étant hors de l'élément observé).                                                                                                                                                                                                                                          |
| `src/lib/programmes/official-programmes.ts`                 | `OFFICIAL_PROGRAMMES` : le texte officiel (BO) de chaque niveau — titre, PDF de `static/programmes/`, morceaux de transcription ; `null` pour la terminale générale (pas de maths au tronc commun). Un cycle = un PDF pour ses trois niveaux ; `cycleTranscription` liste les morceaux d'un niveau de cycle (domaines de `CYCLE_DOMAINS`, dans l'ordre du BO).                                                                                                                                                                                                                  |
| `src/lib/server/programmes/transcriptions.ts`               | `getTranscription` : la transcription ubumark d'un niveau, morceaux de `transcriptions/**/*.md` mis bout à bout (un sous-dossier `cycle-N/` par cycle) ; `null` si un morceau manque. Tous les niveaux qui ont des maths sont transcrits. Texte du BO mot à mot ; prettier ignore le dossier (il abîme l'ubumark). Conventions : [transcriptions-du-bo.md](programmes/transcriptions-du-bo.md).                                                                                                                                                                                 |
| `src/lib/components/programme/OfficialProgrammeView.svelte` | Le BO d'un niveau : PDF dans le lecteur du navigateur (`<iframe>` : la CSP `object-src 'none'` bloque `<embed>`), liens « Ouvrir le PDF dans un onglet » et « Télécharger » ; ou la transcription rendue par `MarkdownRenderer` (mots du lexique désactivés), titres `##` et `###` dans une seule couleur d'accent (`--color-curve-1`, filet sous `##`), les autres en couleur du texte.                                                                                                                                                                                        |
| `src/lib/server/curriculum-coverage.ts`                     | `computeEntryCoverage` : points d'une séance avec leur **origine** (pastille ou ressource citée) et les points de **chaque référence** (`pointsByReference`) ; `previewCoverage` : le même calcul à blanc, sur un texte non enregistré ; `reconcileCoverage` : écrit la couverture d'après ce calcul ; `chapterCurriculumPoints` : points de chaque chapitre, déduits de son contenu ; `evaluationCurriculumPoints` (points des modèles publiés de la série du contrôle). Ne compte que les points **non archivés**.                                                            |
| `src/lib/server/curriculum-grade.ts`                        | `keepLinksOfGrade` : une carte rattachée à plusieurs niveaux ne compte que pour celui qu'on lit (une carte sans aucun point de ce niveau garde tous les siens).                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `src/lib/server/curriculum-point-status.ts`                 | `readPointStatus` et `keepCheckablePointIds` : le point est-il lisible et non archivé, demandé à la base avant d'écrire (un point archivé ne se coche ni ne se tague). Depuis l'étape 4 de la C5, tout point porte un nœud (`node_id` NOT NULL) — [ADR 0020](../adr/0020-arbre-central-programmes-pointeurs.md).                                                                                                                                                                                                                                                                |
| `src/lib/server/programme-tags.ts`                          | `loadTemplateProgrammeTags` : les choix de tags d'un modèle, un par programme, parmi les points de son nœud et de sa notion.                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `src/lib/server/progression/student-progression.ts`         | Source **unique** de la progression élève : `getNotionsProgression` (branche > notion), `getNotionDetail` (page d'une notion), `aggregateNotionStats`, `getCompetencesProgression`.                                                                                                                                                                                                                                                                                                                                                                                             |

- `dashboard/teacher/programme/` : **consultation** du programme d'un niveau dans la génération
  neuve (ADR 0020, C5 étape 3) — branche > notion > points du niveau, dans l'ordre du BO ; seules les
  branches et notions qui portent un point du niveau apparaissent (un point sur une sous-notion compte
  pour sa notion, dont il affiche le nom). Un point sans niveau n'y apparaît jamais. Quatre vues
  (`?vue=`, validé par Zod, liste par défaut ; seule la vue demandée est lue) : **BO (PDF)** et
  **BO (texte)** (`pdf`, `texte`) montrent le programme officiel du niveau (PDF du cycle pour les
  niveaux de cycle, ouvert au sommaire : le BO y est rangé par domaine puis par niveau ; transcription
  d'un niveau de cycle = `cycle-N/commun` (titre, Principes), puis pour chaque domaine son
  introduction commune `cycle-N/<domaine>` et la partie du niveau `cycle-N/<niveau>-<domaine>`) ; la **liste**
  (renommer, archiver) et la **carte** (lecture seule) — l'arbre complet, nœuds sans point du niveau
  grisés (case « Masquer les nœuds vides »), approfondissements en pointillé, type de chaque point nommé (connaissance, savoir-faire, démonstration, algorithme), compteurs
  « N att. · M approf. » ; ouverte jusqu'aux sous-notions, points repliés ; clic sur une branche ou
  une notion : plier ses enfants, sur une sous-notion ou « N points sur la notion » : ses points.
- `api/teacher/curriculum/points/[pointId]` : **PATCH** `{ name?, archived? }` seulement (objet
  strict : tout autre champ → 400 ; libellé 1 à 500 caractères). L'écriture vérifie la ligne rendue (point
  inconnu ou RLS silencieuse → 404). Créer, supprimer, déplacer ou réordonner un point passe par une migration (le
  BO fait foi) : les routes `themes/**`, `objectives/**`, `points` (GET/POST), `points/reorder` et le
  DELETE d'un point ont été retirés à l'étape 3.
- `api/teacher/curriculum/coverage` : **GET** seul, le bilan « Programme travaillé » (chaque point
  et ses origines). Plus de POST ni de DELETE : le texte fait foi.
  `api/teacher/curriculum/coverage/preview` : **POST**, le même bilan calculé **à blanc** sur le
  texte des éditeurs, pas encore enregistré, plus les points de chaque référence citée (PR 4) ;
  n'écrit rien. Classe illisible ou séance d'une autre classe → 404.
- `api/teacher/curriculum/exercise-tags` et `template-tags` : rattacher un exercice ou un modèle
  de questions à des points (pages d'édition d'exercice et de question). L'édition admin d'un
  modèle propose **un choix par programme** (MySelect), parmi les points du nœud du modèle et de sa
  notion (règles 1 et 2 posées en base) ; un modèle sans nœud se range d'abord. L'édition d'un
  exercice propose, pour chacun de **ses niveaux** (et ceux de ses points déjà tagués, pour
  pouvoir les retirer), les points posés sur l'un de ses nœuds de
  rangement ou sur leur notion (règle 1, en base aussi) ; un exercice non rangé n'en reçoit aucun :
  le prof le range d'abord, dans le bloc « Notions » de la même page ([exercices.md](exercices.md)).
- Écritures de points (POST `exercise-tags`) : un point archivé est refusé (**400** « Point
  archivé »), tout point l'est sur un exercice hors programme (**400**,
  [exercices.md](exercices.md)) ; dans une séance, une pastille d'un point archivé ne compte pas. Les DELETE de
  `exercise-tags` et `template-tags` relisent la ligne supprimée (zéro ligne → **404**, que
  l'écran traite comme « déjà retiré »).
- `dashboard/teacher/avancement/` : nombre de séances de l'année par point, en lecture seule, sur
  l'arbre branche > notion > points du niveau de la classe.
- `dashboard/student/progression/` : deux onglets, `src/lib/components/progression/`
  (`NotionsPanel`, `CompetencesPanel`) ; le tableau de bord lit la même source. « Ce que je sais
  faire » montre les points neufs actifs du niveau de l'élève, par branche > notion ; une notion
  est non commencée, en cours ou atteinte (tous ses points acquis, `notionLevel`), sans
  « maîtrisé » (aucun point neuf n'a de rang). Un point sans modèle tagué compte dans le total.
  Élève sans niveau, ou niveau sans point : message au lieu d'un « 0 sur 0 » (un niveau valide
  sans point est journalisé : RLS ou code de niveau décalé).
- `dashboard/student/notions/[id]` : les points d'une notion pour le niveau de l'élève (ordre du
  BO, sous-notion nommée, « Pas encore d'entraînement ici » sans modèle tagué) ; notion inconnue
  ou sans point de son niveau → **404**. L'ancienne page d'un objectif
  (`dashboard/student/objectifs/[id]`) redirige vers « Ma progression ».

_Vérifié le 2026-12-09._

### Calendrier scolaire et emploi du temps

- `src/lib/utils/week-config.ts` : jours ouvrés par école (`DEFAULT_WEEK_CONFIG`,
  `getOrderedSchoolDays`, `isValidWeekConfig`).
- `src/lib/utils/timetable.ts` : grille des heures de cours d'une école (`SchoolPeriod`,
  `validateTimetable`, `createDefaultTimetable`).
- `src/lib/utils/schedule.ts` : affichage des créneaux (`DAY_NAMES`, `formatTime`,
  `formatScheduleDisplay`).
- `src/lib/components/ClassScheduleGrid.svelte`, `ScheduleEntryModal.svelte` : emploi du temps
  d'une classe (`class_schedules`), édité depuis `dashboard/teacher/classes/`. Cours particuliers :
  `classes/ClassLessonsCard.svelte` (`class_lessons`), même page.
- `src/lib/utils/timeMatching.ts` : `findCurrentClass`, « la classe en cours maintenant »
  (tableau de bord prof, tiroir du tableau blanc, envoi vers Classroom). Le cours particulier qui a
  lieu maintenant passe d'abord, week-end compris ; sinon l'emploi du temps. Annulé ou sauté, un
  cours ne compte pas ; lecture en panne : rien n'est proposé. `GET /api/teacher/current-lesson` (`loadCurrentLesson`,
  `src/lib/server/class-lessons.ts`) le lit à l'heure de Paris, par `src/lib/utils/current-lesson.ts`. _Vérifié le 2026-12-31._
- `src/lib/utils/academic-period.ts` : `findCurrentPeriod`, `getPeriodName` (trimestres, tables
  `school_years`, `academic_periods`) ; `api/teacher/periods` les sert au tableau de bord.
- `src/lib/server/validation/academic.ts` : schémas de l'organisation d'une école (années,
  périodes, vacances), utilisés par l'administration des écoles.

_Vérifié le 2026-12-08._

## Le modèle

### Chapitre, sections, contenus

Un chapitre (`class_chapters`) appartient à **une** classe. `is_visible` l'ouvre aux élèves ;
chaque contenu (`chapter_documents`, `chapter_exercises`, `chapter_worksheets`,
`chapter_checklist_items`, `chapter_series`, `chapter_blockly_exercises`) a son propre `published_at`
([ADR 0005](../adr/0005-publication-par-element-acces-herite-de-la-classe.md)). Le **chapitre** est
publié par un booléen, ses **contenus** par une date.

**Ordre des chapitres** (`display_order`, chantier `ordre-chapitres`, 2026-12-05) : un chapitre
créé à la main ou ajouté depuis un modèle se range **en dernier** de sa classe
(`nextChapterDisplayOrder`). Le prof
réordonne par glisser-déposer dans `dashboard/teacher/cours/[classId]` (`svelte-dnd-action` ; au
doigt, appui long de 300 ms pour ne pas gêner le défilement) ; l'action `reorder` refuse le tout,
avant d'écrire, si la liste n'est pas exactement celle des chapitres de la classe (chapitre étranger, ajouté ou supprimé ailleurs : `ChapterListMismatchError`, 409), et la page relit la base après chaque enregistrement. À rang
égal, toutes les listes départagent par `id`, comme le lien du cours (`display_order, id`) : prof,
élève, lien et paquets de révision montrent le même ordre.

Une **section** (`chapter_sections`) range les contenus par **moment du cours** plutôt que par
type. Elle appartient à un seul chapitre ; un contenu sans section est « non classé ». Les six
tables rangeables sont listées deux fois : `CONTENT_TABLES` dans `chapter-sections.ts` et la
migration `supabase/migrations/20260915260000_chapter_sections.sql` (plus
`20261002100000_series_de_chapitre.sql` pour les séries et
`20261213135909_chapitre_exercices_blocs.sql` pour les exercices Blocs).

Un **objectif** porte un groupe facultatif et deux listes de modèles de questions, « m'entraîner »
et « me tester » (colonnes de `chapter_checklist_items`, migration `20261227124450`). Le prof les
remplit dans la boîte de l'objectif (`ChapterAddDialogs`, `ObjectiveTemplateList`), sur le modèle de
chapitre ou sur un objectif propre au chapitre : 50 modèles au plus par liste, sans doublon ; groupe
de 100 caractères au plus. Les modèles se cherchent par mots (titre, notion, classe) dans une liste
légère relue à chaque ouverture (`GET /api/teacher/template-options`, prof seulement, brouillons compris et
marqués) ; si elle ne se charge pas, les listes déjà saisies sont gardées. Un formulaire sans ces
champs les laisse inchangés (`objectiveFormFields`). Chantier `objectifs-chapitre`,
[journal](../wip/objectifs-chapitre-progress.md).

**État calculé, côté prof** (`src/lib/server/objective-mastery.ts`, `StudentProgressTable.svelte`) :
un objectif qui a au moins un modèle « me tester » **publié** n'a plus de case dans « Progression
des élèves », mais « 2/4 » en gris, orange ou vert. Même règle que les séries (deux derniers jours),
sauf que ne comptent que les réponses corrigées par l'application, sans coup de pouce (`provenOnly` :
`source = 'auto'`, `with_help` faux) : les flash-cards, en série ou en révision (`student_self`), sont ignorées, réussies ou ratées. Une carte de cours, toujours auto-évaluée, n'est pas proposée dans « me tester » et n'y compte pas. Sans modèle publié,
la case cochée par l'élève. Le tableau ne montre et ne compte que les objectifs **publiés** (ni préparés, ni
masqués) ; aucun publié → « Aucun objectif publié dans ce chapitre. ». Les pourcentages comptent les objectifs verts et les cases cochées ;
réponses ou modèles illisibles → « – » et « Progression indisponible », jamais 0 %.

**Côté élève** (`loadStudentObjectives`, même fichier ; `ChecklistSection.svelte`) : même état, même
règle, sur ses propres réponses. Un objectif calculé n'a plus de case, et une ancienne coche n'y
compte plus ; un objectif sans modèle « me tester » publié garde la sienne, « à cocher toi-même ».
« M'entraîner » lance ses modèles publiés en Saisie avec coup de pouce, au moins 5 questions en tout
(`MIN_PRACTICE_QUESTIONS`) ; « Me tester », une question par modèle, sans coup de pouce (`aide=non`
dans le lien, lu par `resolveTestLaunch`) ; « Quitter » ramène au chapitre (`fromStudentChapter`).
Liste vide ou toute en brouillon → pas de bouton. Les objectifs suivent l'ordre du plan ; un titre de groupe se replie et porte son
compte (« 4 / 4 »), seul le premier groupe inachevé est ouvert à l'arrivée. Avancement du
chapitre = objectifs verts + cases cochées (`utils/objective-progress.ts`) ; illisible →
« Progression indisponible », les boutons restent. La page ne reçoit ni brouillon ni disparu
(sauf statuts illisibles : les liens gardent alors tous les identifiants, jamais le contenu).
« Réviser ce chapitre » prend aussi les modèles des objectifs publiés ([srs.md](srs.md)).

Une **série** rattachée reste celle du prof : le lien la suit, son titre et sa composition sont
relus à chaque chargement (`readStoredSeriesMany` : des modèles, ADR
0035 ; de même pour le cours partagé, `resolveCourseShareToken`). L'élève la lance dans la **forme**
choisie au rattachement (`setSeriesForm`) — Flash-cards (`flash`, défaut), Saisie (`typing`) ou
Contrôle blanc (`interactive`), le bouton de l'éditeur passant de l'une à la suivante — sans note,
par le lien de l'entraînement libre (`?modeles=…&mode=…`, voir
[evaluations.md](evaluations.md#les-formes-dune-série)).

**Bloc « Je vérifie que j'ai compris »** (chantier `bilan-chapitre`, 2026-12-01). Une série qui a un
**type de série** (Cours, Méthodes, Démonstrations, Algorithmes, Applications, Problèmes, Bilan ;
colonnes `series.series_type` et `series.notion_node_id`, plus le nom de groupe et la partie,
`series.group_name` et `series.part_name`, voir [evaluations.md](evaluations.md)) quitte sa section
chez l'élève connecté et va dans ce bloc, en bas du chapitre (`splitCheckSeries`, puis
`buildCheckBlock`, PR 2 du 2026-12-01 ; fonction pure dans `src/lib/utils/chapter-check-block.ts`,
réexportée par `src/lib/server/chapter-check-block.ts`) :

- **partie** d'une série = sa partie écrite, sinon sa notion de niveau notion (elle-même, ou la
  notion au-dessus de sa sous-notion), sinon aucune ; **groupe** = son nom de groupe, sinon sa
  notion ou sous-notion, sinon « Plusieurs notions ». Deux noms identiques à la casse ou aux
  espaces près vont ensemble (`placementKey`) ;
- parties, puis groupes dans une partie, dans l'ordre où leur première série apparaît dans le
  plan ; dans un groupe, les types dans l'ordre de la liste ; « Plusieurs notions » en dernier
  groupe de sa partie ; un **Bilan** se range à la fin de sa partie (groupe « Bilan ») ;
- puis les séries sans partie, et tout au bout « Bilan du chapitre » (les bilans sans partie) ;
- les titres de partie ne s'affichent qu'à partir de deux parties (`CheckPart.title` à `null`
  sinon) ; le titre de la série est l'infobulle de sa tuile.

Les séries reliées par un modèle de chapitre se rangent pareil (vérifié à l'écran). La notion de
niveau notion est relue dans l'arbre (`readSeriesNotions` de `chapter-series.ts`, une lecture de plus
pour les parentes des sous-notions). Une section qui n'avait que des séries typées disparaît du
plan, comme toute section vide. Une série sans type reste à sa place.

**Dans l'éditeur du plan** (`ChapterSectionsEditor`, chapitre d'une classe ET modèle de chapitre,
2026-12-01) : une série typée n'est ni dans sa section ni dans « Non classé », mais dans une zone
« Je vérifie que j'ai compris » sous « Non classé », rangée par le même `buildCheckBlock` que chez
l'élève (parties, groupes, ordre des types). Pas de glisser-déposer dans cette zone : sa place
vient du type, de la partie et du groupe, qui se changent sur la page de la série (crayon). Chaque
ligne garde ses gestes : forme, publication, masquage ou retrait. Le modèle relit pour cela le type,
la notion, le groupe et la partie de ses séries (`enrichTemplateContent` de la page du modèle,
`readSeriesNotions`). Aucune série typée → pas de zone.

Le **lien de consultation sans compte** montre le même bloc (2026-12-01, migration
`20261201152640_lien_cours_bloc_du_chapitre.sql`) : `get_class_course_by_share_token` rend le type,
la notion, le nom de groupe et la partie de chaque série publiée ; `/cours/[token]/+page.server.ts`
relit les notions dans l'arbre (lisible par `anon`) ; `buildPublicCourseView` sort les séries typées
du plan et les range par le même `buildCheckBlock`. Le bloc y est **sans maîtrise** (pas d'élève),
son titre en h3 sous le chapitre (`headingLevel`). Le bloc lit une `CheckSeries` (sous-ensemble de
`ChapterSeries`), commune aux deux pages. ⚠️ Le nom de groupe et la partie, textes libres du prof, se lisent
donc par quiconque a le lien (et par appel direct de la fonction) : jamais de prénom d'élève dedans.

Dans le lien de consultation, **une série a une adresse courte** (2026-12-31, piste 6 de
`docs/wip/amelioration-progress.md`) : `/cours/<jeton>/serie/<id de la ligne chapter_series>`
(`courseSeriesHref`). Au clic, `serie/[id]/+server.ts` relit le cours par la même fonction SQL que
la page, retrouve la série (`findCourseSeriesLaunchHref`) et renvoie (303, `no-store`, `noindex`)
vers `/automaths/test?modeles=…` avec la composition **du moment**, dans la forme de cet
emplacement. Jeton retiré, série dépubliée ou absente, composition illisible : le même 404 que la
page. Pourquoi : la composition, encodée deux fois dans l'adresse (jusqu'à 3 400 caractères),
était écrite deux fois par série dans la page ; le cours de 58 séries pesait 209 Ko, moitié moins
sans elle. Écarté : les liens courts des QR (`/l/<code>`), réservés au prof à la création et
figés. L'élève connecté et le prof gardent le lien complet.

**Maîtrise de l'élève** (PR 3 du 2026-12-01, `src/lib/server/series-mastery.ts`). On juge chaque
**modèle** de la série, pas la série (tirée à neuf) : pour un modèle, on garde la dernière réponse
de chaque jour (heure de Paris, `schoolDay`) ; il est **réussi** si elle était juste sur les deux
derniers jours où l'élève y a répondu. Toutes les traces `skill_attempts` jugées comptent, d'où
qu'elles viennent (série, travail libre, révision, contrôle, « Réussi » des flash-cards) : un
modèle réussi ailleurs compte dans toutes les séries qui le contiennent. La page élève lit ses
traces sur les modèles du bloc (`readStudentMastery`, aux droits de l'élève, par lots et par
pages), puis `seriesMastery` donne à chaque rattachement « réussis / modèles », chaque modèle
compté une fois (`ChapterSeries.templateIds`). La tuile est grise (aucune réponse à ses modèles),
orange (commencée) ou verte (tous réussis), avec un rond par modèle, les pleins d'abord, et
« 4 / 6 » ; au-delà de 10 modèles, une barre (12 ronds débordaient d'une tuile sur iPhone SE).
Réponses illisibles → tuiles sans maîtrise et « Progression indisponible » sous le titre du bloc.
Les réponses d'un **contrôle** comptent aussi (validé par David le 2026-12-01) : aucun réglage ne
cache aujourd'hui les résultats d'un contrôle. Si un jour un contrôle les cache jusqu'à ce que le
prof les publie, il faudra écarter ses réponses ici, sinon la tuile qui passe au vert laisserait
deviner le verdict.

**Tableau du prof** (PR 4 du 2026-12-01, `src/lib/server/chapter-check-table.ts`,
`ChapterCheckTable.svelte`). Sur la page du chapitre côté prof, au-dessus de « Progression des
élèves » : une ligne par élève actif (ordre alphabétique), une colonne par série **publiée** du
bloc, dans l'ordre du bloc de l'élève. Le prof lit tous les rattachements : `publishedCheckSeries`
refait le filtre de la RLS élève (`published_at <= now()`, pas masquée), construit le même plan puis
le même `buildCheckBlock`. En-tête : partie (à partir de deux), groupe, type abrégé (C, M, D, Alg,
A, P, B), titre complet en infobulle. Case : couleur de l'élève et « 4/6 » ; dernière ligne : élèves
au vert. Les réponses de toute la classe se lisent d'un coup (`readClassMastery`, client du prof,
policy `skill_attempts_select_teacher`) : aucun accès nouveau. Aucune série publiée → pas de
tableau ; réponses illisibles → cases « – » et « Progression indisponible ». La liste des élèves de
la page (ce tableau et celui des objectifs) suit le **mode test** (`getTeacherTestMode`) : élèves
de test en mode test, vrais élèves sinon.

_Vérifié le 2026-12-08._

### Publier une fiche = la distribuer

Publier une fiche dans un chapitre la **distribue** immédiatement à la classe ; la dépublier la
retire du chapitre mais **garde l'affectation** (l'élève la retrouve dans « Mon travail »).
L'affectation créée désigne la **dernière version prête** de la fiche au moment de la publication
([ADR 0050](../adr/0050-versions-et-declinaisons-d-une-fiche.md), Q7), et sa **déclinaison principale**
(`mainWorksheetTrackId`). Une fiche **sujet d'une évaluation pas encore passée** ne se publie pas
(message montré au prof, `UnreleasedAssessmentError`) : la garde vit dans
`distributeWorksheetToClass`, par où passent aussi le cahier et le raccourci (L191).
Détails : [fiches-et-pdf.md](fiches-et-pdf.md) et le chantier
[publication progressive](../wip/publication-progressive-progress.md).

_Vérifié le 2026-12-08._

### Publier un exercice Blocs = l'ouvrir

Chantier `mon-travail`, PR 5 ([ADR 0053](../adr/0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md)).
Le prof range dans un chapitre (ou un modèle) **ses** exercices Blocs non archivés
(`chapter_blockly_exercises`, « Ajouter » → « Exercice Blocs »). Publier l'**ouvre** à la classe du
chapitre : `setContentPublication` appelle `openChapterBlocklyRow`, qui crée l'affectation à la
classe sans date ni nombre d'essais (`openBlocklyToClass`, comme « L'ouvrir à la classe » du cahier)
**avant** d'écrire `published_at` ; un échec ne publie rien. Elle refuse d'abord, sans rien
ouvrir, un exercice archivé (même déjà ouvert) et une ligne masquée ; ses erreurs
(`ChapterBlocklyError`) sont les seuls messages montrés au prof, jamais celui de Postgres. Rien n'arrive dans « Mon travail » (les
affectations Blocs à une classe n'y entrent pas). Dépublier retire la carte du chapitre et **garde**
l'affectation et les essais ; « Retirer » sur la page de l'exercice le ferme. Archivé et non ouvert,
il ne se publie plus ; déjà publié, il reste ouvert et se retire. Le badge « Archivé » est sur la
ligne dans les deux cas, et dans l'éditeur du modèle. « Faire un modèle » n'emporte pas un exercice
archivé ; un exercice Blocs du modèle compte dans ses compteurs et figure dans « Voir comme un
élève » (ligne « BLOCS », vers `/blocs/exercices/<id>`, retour à l'aperçu).

L'élève voit, dans un chapitre visible, les exercices publiés qu'il peut lire (par l'affectation),
en ligne compacte « BLOCS » avec « Réussi » (`listStudentChapterBlockly`). Absent du lien du cours
(Q26) : la RPC du lien ne lit pas cette table.

_Vérifié le 2026-12-13._

### Publier un exercice = l'ouvrir

Chantier `mon-travail`, PR 8 (Q37). Avant, un exercice publié dans un chapitre y avait un lien
pour l'élève, mais rien ne le lui ouvrait (`student_has_exercise_access` ignore les chapitres) :
« Accès refusé », sauf exercice public ou déjà donné. Désormais `setContentPublication` appelle
`openChapterExerciseRow`, qui donne l'exercice à la classe du chapitre (`openExerciseToClass`,
affectation sans date, comme « L'ouvrir à la classe » du cahier) **avant** d'écrire
`published_at` ; un échec ne publie rien. Ligne masquée : refus avant d'ouvrir. Exercice public
d'un autre : rien à ouvrir, il l'est pour tous ; exercice privé d'un autre : refus. Les refus
(`ChapterExerciseOpenError`) sont les seuls messages montrés au prof. Bouton « Publier et ouvrir »
(`PublicationToggle`). Rien n'arrive dans « Mon travail » (l'affectation à une classe n'y entre
pas). Dépublier **garde** l'affectation ; la page « Donner » de l'exercice la retire.

_Vérifié le 2026-12-14._

### Modèles de chapitre

`chapter_templates` (`status` : `draft` → `published` → `archived`) et
`chapter_template_instantiations` (quel chapitre est rattaché à quel modèle, `is_detached`). Seul
un modèle **publié** s'instancie.

Depuis l'[ADR 0029](../adr/0029-le-modele-possede-son-contenu-le-chapitre-le-relie.md)
([journal](../archive/wip/refonte-modeles-chapitre-progress.md)), le modèle **possède son contenu** (mêmes
six tables, colonne `template_id`) et le chapitre lié le **relie** (lignes de lien, `source_id`,
contenu recopié par la base — migration `20261016103300`, voir
[base-de-donnees.md](base-de-donnees.md)).

**L'ancien système « snapshot + versions » est supprimé** (étape 5B, migration
`20261016103800`, accord de David du 2026-10-14) : plus de table `chapter_template_versions`, ni
de `content_snapshot` / `current_version` sur le modèle, ni de numéros de version sur le chapitre
lié ; la règle de stockage élève de prod (`chapters/…`) est retirée — le serveur sert les fichiers
après la garde de publication.

- **Sections par défaut** : un chapitre créé à la main reçoit six sections (Préparation, Le cours,
  Les exercices, Méthodes, Résumé, Bilan) par le déclencheur `seed_default_chapter_sections`. Un
  modèle créé **de zéro** (`createChapterTemplate`, page « Nouveau modèle ») reçoit les mêmes,
  posées par le code (`DEFAULT_SECTION_TITLES` dans `chapter-sections.ts`, miroir du déclencheur ;
  test `tests/integration/modele-sections-par-defaut.test.ts`). Un modèle fait **depuis un
  chapitre** (`createTemplateFromChapter`) copie les sections du chapitre, sans les six en plus.
  Un chapitre créé depuis un modèle reçoit les sections du modèle et peut en ajouter de propres.
- **Contenu du modèle** : les fonctions du chapitre prennent un propriétaire `ContentOwner`
  (sections : `chapter-sections.ts` ; insertions : `insertDocument`, `insertChecklistItem`,
  `insertExercise`, `insertWorksheet` ; séries : `linkSeries`, `setSeriesForm`). Les fichiers d'un
  modèle vivent sous `templates/<template_id>/…` (mêmes types, même plafond de 25 Mo). La page
  `contenu/templates/[templateId]/` porte les MÊMES noms d'actions que la page du chapitre
  (`addChecklistItem`, `deleteDocument`, `unlinkSeries`…) pour l'éditeur partagé ; sa charge
  rend `content` (`listTemplateContent`). Publier exige un élément non retiré dans les tables
  (`templateHasContent`). ⚠️ Un élément de modèle ajouté DANS une section reçoit
  sa section **à l'insertion** (`nextSectionOrder` puis `insert*(…, placement)`) : la base crée ses
  lignes de lien à l'insertion même, et un rangement après coup les laisserait en « Non classé ».
- **Voir comme un élève** (`contenu/templates/[templateId]/apercu`, bouton sur la page du modèle) :
  le modèle rendu comme le chapitre d'une classe liée (aucune classe, aucun élève, aucune écriture).
  Garde : professeur propriétaire ; un modèle d'un autre professeur rend 404 (la page du modèle répond
  403), comme une ressource absente du contenu non retiré (`requireTemplatePreview`,
  `server/template-preview-access.ts`).
  C'est le chapitre tel qu'un élève le verra quand le professeur aura publié dans sa classe ce que le modèle y apporte (un ajout arrive dans le chapitre lié préparé, non publié ; une fiche publiée du modèle est montrée même si elle n'est pas encore distribuée).
  `loadTemplatePreview` relit le contenu NON RETIRÉ (`listTemplateContent`) et le range comme
  `buildChapterPlan` ; une fiche en brouillon ou sans version prête n'y figure pas. Tout s'ouvre
  comme chez l'élève (décision de David du 2026-12-27) :
  - **objectifs** : mêmes boutons, états et avancement (`ChecklistSection`, `ChapterProgressIndicator`),
    ceux d'un élève qui n'a rien fait ; les cases se cochent à l'écran seulement ;
  - **série** : lancée par le même lien, « Quitter » ramène à l'aperçu (`practiceReturn`) ; maîtrise
    d'un élève qui n'a rien fait (« 0 / 6 ») ;
  - **exercice** (`…/apercu/exercice/<id>`) : l'écran élève (`StudentExerciseScreen`), sans
    affectation ; « complété » ne change qu'à l'écran, ni « vu » ni « complété » ne partent ;
  - **fiche** : la carte de l'élève (`WorksheetCard`) puis `…/apercu/fiche/<id>`, l'écran élève
    (`StudentWorksheetScreen`) « comme distribuée sans rien régler » (`loadPreviewWorksheet`) :
    dernière version prête, déclinaison principale, guidage par défaut, sans date ni correction.
    Hors affectation : valeurs de la fiche et ordre des positions, même si la fiche mélange. La
    maîtrise bascule à l'écran, les signalements sont vides et rien ne part (ni réglage de PDF) ; le
    tuteur, qui écrit des conversations, est remplacé par une phrase ;
  - fichier (`/api/documents/<id>`, ou Drive en `https:`) ; exercice Blocs non archivé
    (`/blocs/exercices/<id>`, retour par `?depuis=apercu-modele&modele=<uuid>`).

  Pas de bouton de révision : son paquet n'existe que pour le chapitre d'une classe. Une partie
  illisible (fiches, exercices, séries, exercices Blocs) est nommée dans un message, le reste
  s'affiche ; sans rien à montrer : « Ce modèle est encore vide. ».

- **Tester une série** (prof) : bouton ▶ sur chaque ligne de série de l'éditeur
  (`ChapterSectionsEditor`, `launchHref`), dans un modèle comme dans le chapitre d'une classe ;
  « Quitter » ramène au modèle (`fromTemplateEditor`) ou au chapitre (`fromClassChapter`). Sur la page
  de la série (`series/<id>/edit`), « Tester » fait choisir la forme et joue la série telle qu'elle est
  à l'écran, dans un autre onglet. « Quitter » y mène à « Mes
  séries ». Rien n'est enregistré pour un prof.
- **Retirer un élément du modèle** (`retireTemplateElement`, ce que font les actions « supprimer »
  de la page du modèle) : `retired_at` posé, la base supprime les liens non publiés ; puis la ligne
  est supprimée si plus aucun chapitre ne la relie, sinon la base refuse (`RESTRICT`) et elle reste
  retirée. Le fichier n'est supprimé que si la ligne l'a été et qu'aucune autre ligne ne le désigne.
- **Instancier** (`instantiateTemplate`) = créer le chapitre puis `link_chapter_to_template` ; rien
  n'est copié ni publié. Les six sections semées par défaut sont retirées quand le modèle a son
  plan. Lien en échec → le chapitre créé est supprimé.
- **Détacher** (`detachChapterFromTemplate`) : chaque fichier relié est **copié** sous
  `chapters/<id>/…` (une copie en échec arrête tout avant de délier), puis les lignes se délient
  (`source_id` à vide, sections en dernier) avec leur publication, puis `is_detached`. Un élément
  masqué SEUL redevient visible (`hidden = false`), toujours non publié : sinon il resterait figé.
  Une section masquée le reste, et son contenu aussi (masqué, non publié) : la réafficher le fera
  revenir (décision du 2026-10-14).
- **Faire un modèle d'un chapitre** (`createTemplateFromChapter`) : copie du contenu chez le modèle
  (sections d'abord, fichiers copiés sous `templates/<id>/…`) AVANT de créer l'instanciation (sinon
  la base diffuserait des doublons), puis le chapitre **adopte** chaque élément (`source_id`) : mêmes
  identifiants, publications et cases cochées gardées. L'ancien fichier `chapters/…` reste (étape 5).
  Ce que le chapitre a masqué n'est pas copié. Un chapitre déjà rattaché garde son
  rattachement : copie sans adoption. Une adoption ratée n'est pas un succès silencieux : `warning` dans le résultat (action
  `createTemplate`).
- **Supprimer un modèle** (`deleteChapterTemplate`) : refusé s'il est archivé (on ne détruit pas
  une trace), puis refusé (`TemplateInUseError`, « archivez-le »,
  409 sur la page) tant qu'un chapitre non
  détaché le relie OU qu'une seule ligne de lien désigne un de ses éléments — vérifié avant de
  toucher au moindre fichier. Sinon la ligne du modèle est supprimée (vérifiée), puis ses fichiers
  `templates/<id>/` par le **client service** (la règle de stockage du professeur exige que le
  modèle existe), strictement dans ce dossier.
- **Dans le chapitre**, une ligne de lien ne se supprime pas (actions `deleteDocument`,
  `deleteChecklistItem`, `unlinkExercise`, `unlinkWorksheet`, `unlinkSeries` : 409
  « masquez-le ») — le refus vit dans les fonctions mêmes
  (`.is('source_id', null)`, `LinkedElementError`) — et son fichier n'est jamais touché ;
  `setHidden` la masque (et la dépublie) ou la démasque.
- **Servir un fichier** (`api/documents/[id]`) : la ligne est lue avec le client de l'utilisateur
  (garde RLS : élève = chapitre visible de sa classe, document publié), puis le fichier est
  téléchargé avec le **client service** — l'élève n'a aucune règle de stockage sur `templates/…`.
  Le chemin vient toujours de la ligne lue, borné à `chapters/` ou `templates/`.

- **Reprise des modèles à snapshot** (faite en prod le 2026-10-14) : plus aucun modèle à
  snapshot, l'outil de reprise est retiré. Historique :
  [journal](../archive/wip/refonte-modeles-chapitre-progress.md).

- **Refus d'un modèle inutilisable** : un brouillon ou un modèle archivé fait rendre à
  `instantiateTemplate` une `TemplateUnusableError`, dont le message est écrit pour le professeur
  (« publiez-le d'abord »). Les deux appelants (actions `instantiateFromTemplate` et
  `instantiate`) la rendent en **409**
  avec ce message ; toute autre erreur reste une panne (500, message générique, jamais le texte
  Postgres). Le dialogue « Créer depuis un modèle » de la page Cours **grise** ces modèles,
  statut dans le libellé (`src/lib/utils/template-select-items.ts`).

- **Choix du modèle par niveau** : ce dialogue s'ouvre sur le **niveau de la classe** et ne liste
  que ses modèles, dans l'ordre de leur création (celui de l'année). Un choix « Niveau » donne les
  autres niveaux qui ont un modèle, ou « Tous les niveaux » (regroupés, niveau devant le titre).
  Classe sans niveau, ou niveau sans modèle : « Tous les niveaux ». Un modèle sans niveau n'est que
  là. `listAllChapterTemplates` lit **toutes** les pages : une page de 100 en cachait.

- **Pages** (onglet « Templates » du hub Contenu) :
  `src/routes/(protected)/dashboard/teacher/contenu/templates/` — liste (`listChapterTemplates`,
  filtres validés par `listTemplatesQuerySchema`, valeurs par défaut si invalides ; la charge rend
  `filters`, et les champs de la page montrent ceux de l'adresse), `new/`
  (action `create`, `createChapterTemplateSchema`) et `[templateId]/` (plan du modèle dans
  l'éditeur partagé, chapitres liés ; actions `update` — bouton « Modifier », titre et
  description —, `publish`, `delete`, `archive`, `instantiate`, et les actions de contenu
  ci-dessus). Sa charge
  rend `content` et, pour l'éditeur, les titres des exercices, fiches et séries et les listes de
  rattachement (`enrichTemplateContent`). Plus d'historique des versions à l'écran. Prof seul
  (`requireRole`). Tests : `contenu/templates/__tests__/routes.test.ts`.
- **Compteurs** (documents, objectifs, corvées, fiches, séries, exercices Blocs ; liste des modèles, page du
  modèle, aperçu « Créer depuis un modèle » de la page Cours) : lus
  dans le contenu réel non retiré (`countTemplateContent`, appelé par `listChapterTemplates`).

_Vérifié le 2026-12-08._

### Séance et travaux à faire

Une séance (`class_journal_entries`) : une classe, une date, un texte, et `is_published`. Ses
**travaux** (`journal_entry_homework`) ont chacun une échéance, écrits en bloc par la RPC
`set_journal_entry_homework`. Règle de `resolveHomeworkItems` :

- un travail au texte vide est ignoré (avant tout contrôle de date) ;
- sans échéance → le **prochain cours** de la classe ;
- avec échéance, si la classe a un emploi du temps → elle doit être un **jour de cours**
  (`isSessionDate`) ; sinon elle est acceptée telle quelle ;
- une échéance **déjà enregistrée et inchangée** (même `id` de ligne de cette séance, même date)
  n'est pas rejugée : l'emploi du temps a pu changer depuis. Gardée, elle revient dans
  `keptOffSchedule` et la page la signale par un avertissement, sans bloquer (E105, David,
  2026-12-13) ; `prepareHomeworkForEntry` lit les échéances en base quand on lui passe la séance ;
- une seule échéance refusée → **rien n'est écrit**, l'appelant répond 400.

Chaque ligne envoyée porte son `id` quand elle existe : la RPC la **met à jour** au lieu de la
recréer, et les coches « Fait » des élèves restent ; une ligne effacée emporte ses coches. Le
prof voit « 18 / 27 » à côté de chaque ligne enregistrée (`getHomeworkCompletionCounts`, sans
noms). Côté élève, les travaux des séances **non publiées** du jour ou passées arrivent dans
« Mon travail » et dans l'encadré « Travail à faire » du cahier, **sans lien** vers la séance
(`getStudentJournalHomework` → RPC `get_my_journal_homework` ; [ADR 0053](../adr/0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md)).

**Fiche citée** (ADR 0053 § « Fiche citée », mon-travail PR 2). Citer une fiche n'ouvre rien.
Sous chaque travail, `CitedWorksheets` dit l'état de chaque fiche citée pour la classe : « Fiche pas
encore ouverte à la classe » et le bouton « L'ouvrir à la classe » (distribution à la classe,
dernière version prête, déclinaison principale, sans groupe ni chapitre) ; une distribution →
« Ouverte à la classe » ; plusieurs → menu, la plus récente proposée. À l'enregistrement,
`buildHomeworkWorksheets` retient le choix s'il est une distribution de la classe, sinon la plus
récente, et traduit `#3,5-7` en exercices (`resolveExercisesAtDisplayNumbers`). Côté élève, la fiche
mène à la distribution retenue (`worksheetLinks` du lecteur, voir [ubumark.md](ubumark.md)) ; sans
accès, pas de lien et « Pas encore ouverte par ton professeur ».

**Exercice Blocs cité** (`[[blockly_exercise:<id>|…]]`, mon-travail PR 4). Même principe : citer
n'ouvre rien. Sous la ligne, `CitedBlocks` dit « Ouvert » ou « Pas encore ouvert » (avec « L'ouvrir
à la classe » : affectation à la classe, sans date limite ni nombre d'essais, l'échéance étant
celle de la ligne) ou « Archivé » (non ouvrable). Côté élève, l'exercice est **ouvert** s'il est
affecté à la classe de la ligne ou à son nom (`readStudentHomeworkBlocks`, sous sa RLS) ; sinon la
référence est inerte, avec « Pas encore ouvert par ton professeur » (`blocklyLinks` du lecteur).

**Exercice cité** (`[[exercise:<id>|…]]`, mon-travail PR 8). Même principe. Sous la ligne,
`CitedExercises` dit « Ouvert à la classe », « Pas encore ouvert » (avec « L'ouvrir à la classe » :
affectation à la classe, sans date, même pour son exercice public, Q35) ou « Exercice public :
ouvert à tous » (public d'un autre, rien à faire). Côté élève, l'exercice est **ouvert** quand
`student_has_exercise_access(exercice, élève)` le dit (public, ou affectation active posée par
l'auteur, à lui ou à une de ses classes actives) : le lien ne mène jamais à « Accès refusé ».
Sinon la référence est inerte, avec « Pas encore ouvert par ton professeur » (`exerciseLinks` du
lecteur). « Fait » = l'élève l'a marqué « complété » sur sa page (Q34, déclaratif ; il peut le
défaire).

**Exercice Python cité** (`[[python_exercise:<id>|…]]`, mon-travail PR 9). Côté élève, l'exercice
est **ouvert** s'il le lit sous sa RLS (public, ou donné à lui ou à une de ses classes actives :
`readStudentHomeworkPython`) ; sinon la référence est inerte, avec « Pas encore ouvert par ton
professeur » (`pythonLinks` du lecteur). En prod, tous les exercices Python sont publics. « Fait » =
un essai **réussi** (`is_correct`, Q39), acquis pour de bon ; un élève rend un essai sur un exercice
public sans affectation, donc le « fait » marche sans rien ouvrir. Pas de composant sous la ligne
ni d'« ouvrir à la classe » (Q40 : un exercice privé cité reste du texte). Raccourci « Ajouter au
cahier de texte » sur la page `/python-exercises/<id>` du prof (`AddPythonExerciseToJournalDialog`,
`/api/teacher/journal/add-python-exercise`) ; « Donner à des élèves choisis » n'a toujours pas
d'écran et Python n'entre pas dans les chapitres (Q41).

**Série citée** (`[[series:<id>|…]]`, mon-travail PR 10). Toujours ouverte : le lien lance la
série pour tous (décision 17 de `cahier-de-texte`). « Fait » = chaque modèle de la série, dans sa
composition **du jour** (`get_series_items_for_launch`), a une réponse juste (`skill_attempts`)
donnée le jour de la séance ou après, jour de Paris (Q43) ; une réponse donnée ailleurs (révision,
autre série) compte (Q44). Ce n'est pas la règle du bloc « Je vérifie que j'ai compris » (deux
jours justes) : une série donnée pour le lendemain doit pouvoir être faite en une fois. Série
supprimée ou vide : « Série introuvable », la ligne rend sa case à l'élève et le prof voit les
coches. Badge « k / n modèles faits » ou « Série faite ». Raccourci « Ajouter au cahier de
texte » sur la page de modification de **sa** série (`AddSeriesToJournalDialog`,
`/api/teacher/journal/add-series`). Publier une série dans un chapitre ne change rien (ranger).

Une ligne qui **ne fait que citer** des fiches, des exercices Blocs, des contrôles, des
exercices, des exercices Python et/ou des séries (`isCitationOnly`) est
« faite » automatiquement : tous les exercices de **sa** copie de chaque fiche (version et
déclinaison de son groupe, restreints aux exercices désignés) sont positionnés **et** chaque
exercice Blocs a un essai réussi (un essai réussi suffit, pour de bon), chaque contrôle une
tentative terminée, chaque exercice est « complété », chaque exercice Python a un essai réussi, chaque modèle de chaque série est réussi depuis la séance. Pas de case ; le prof voit
ce compte à la place des coches (`countAutoDoneStudents`), et le nombre de réussites par ligne. Une
ligne mixte garde la case, avec l'avancement « 4 / 7 exercices » ou « k / n exercices Blocs
réussis » (badge « Réussi » quand tout l'est).

**« Ajouter au cahier de texte »** (ADR 0053 Q5 et Q5 bis, mon-travail PR 3 ; PR 4 pour Blocs).
Bouton de la page d'une fiche publiée (ni `assessment` ni `exam`) : le prof choisit la classe ; le serveur propose la
**séance** (ce jour s'il y a cours, sinon le dernier cours passé des 30 jours, `lastSessionOnOrBefore` ;
sans emploi du temps, ce jour ; modifiable), l'**échéance** (prochain cours, jours de cours
seulement ; obligatoire sans emploi du temps), les distributions de la fiche à la classe (une →
d'office, plusieurs → menu) et les lignes non échues qui la citent déjà (avertissement, l'ajout
reste possible). La ligne = `[[worksheet:<id>|<titre>]]` (« fait » automatique), plus le texte du
prof à la ligne (ligne mixte). Elle s'ajoute **à la fin** des travaux de la séance (créée non
publiée et vide si absente) par `set_journal_entry_homework_checked` : les autres lignes gardent
leur id et leurs coches, leur échéance n'est pas rejugée. Écriture **vérifiée** (L192, aides
`appendLine` / `removeLine` de `journal-add-worksheet.ts`, communes aux sept raccourcis) : la liste
n'est réécrite que si ses lignes sont encore celles lues ; sinon relecture et nouvel essai, trois au
plus, puis « La ligne n'a pas été ajoutée ». Deux ajouts simultanés écrivent donc tous les deux leur
ligne, et une séance créée par un raccourci qui échoue n'est effacée que si elle n'a reçu aucune
ligne entre-temps (`delete_journal_entry_if_empty`, même verrou). Entre deux essais, une pause
de 20 à 80 ms au hasard. Une fiche **sujet d'une évaluation pas encore
passée** (encadré Évaluation de n'importe quelle classe) est refusée (400), ici comme dans
`open-worksheet` : ses élèves la liraient avant l'évaluation (L188, RPC
`is_unreleased_assessment_worksheet`). « L'ouvrir à la classe » (fiche pas encore
distribuée) vient **en dernier**, une distribution activée ne s'effaçant plus : en cas d'échec, la
ligne neuve est retirée (les autres, même ajoutées entre-temps, restent) et la séance créée
effacée (tout ou rien). Même geste sur la page d'un
exercice Blocs (`/blocs/exercices/[id]`, prof) : la ligne = `[[blockly_exercise:<id>|<titre>]]` plus
le texte du prof, et « L'ouvrir à la classe » (affectation à la classe, sans date) vient en dernier,
avec le même retour en arrière. Même geste sur la page d'un exercice (`contenu/exercices/[id]`) :
`[[exercise:<id>|<titre>]]` ; la page « Donner » de l'exercice n'a plus d'onglet « Classes »
(élèves choisis seulement, Q36). Tests : `tests/integration/mon-travail-raccourci.test.ts`,
`tests/integration/mon-travail-exercices.test.ts`.

Les **jours de cours** = jours de `class_schedules` moins les `school_holidays` de l'année
scolaire de l'école (`getClassSessionCalendar`), plus les cours datés non annulés des cours
particuliers (`class_lessons`), que ni les vacances de l'école ni la fin de l'année ne retirent ;
ceux que sautent les vacances de leur classe (`skipped`) n'en sont pas. Sans créneau
ni cours daté à venir, l'échéance se choisit librement. Un cours daté le week-end ouvre ce jour
dans la semaine du cahier.

**Format du texte** (séance et travaux) : **ubumark**, depuis le chantier cahier-ubumark
(décision de David du 2026-10-25). L'éditeur de séance lit le markdown de chaque
`RichTextEditor` **au moment de l'envoi** (`getMarkdown`, dans le `use:enhance`), pas par une
liaison : la liaison markdown attend 150 ms après la dernière frappe. Tant qu'un éditeur n'est
pas créé (`isReady()` faux : import de MathLive en cours ou échoué), c'est le contenu chargé qui
part, inchangé — `getMarkdown()` rendrait `''` et effacerait la séance. Les champs cachés
`lessonContent` / `homeworkItems` portent ce même contenu chargé (repli sans JavaScript). La lecture passe par
`JournalContent` → `MarkdownRenderer` (jamais `{@html}`), avec le lecteur des références
(`internalLinks` : `student` sur la page élève, `public` + jeton sur `/cahier/[token]`). Les
aperçus (grille, cartes, liste élève) passent par `journalContentPreview` : texte brut, références
réduites à leur libellé, chevrons de citation retirés et marqueur d'encadré remplacé par son
étiquette (`> [!cours]` → « Cours : »).

**Encadrés d'activité** (chantier cahier-de-texte, PR 2) : le texte de la séance s'écrit avec des
encadrés Cours, Exercices, Évaluation, Automatismes, Correction (`> [!cours]`…, voir
[ubumark § Marques de bloc](ubumark.md) et [éditeur riche § Encadrés](editeur-riche.md)) ;
l'éditeur de la séance les active (`activityCallouts`), pas ceux des travaux à faire ; à la
lecture, `JournalContent` ne les lit que pour le texte de la séance (prop `activityCallouts`) : dans un
travail à faire, `> [!cours]` reste une citation ordinaire. Un encadré
ne porte rien d'autre que son texte : les points viennent des pastilles et des ressources citées
(§ Couverture du programme). Les trois menus « Activités » (exercice, série, contrôle) ont été
retirés en PR 6 : une activité s'écrit dans un encadré.

Décisions de David (2026-12-08) qui fixent ce découpage : **cinq types, pas de type « Activité »**
(une activité de découverte s'écrit dans un encadré Cours ou Exercices) ; un manuel se cite en
texte libre ; l'évaluation n'est **jamais distribuée** (plusieurs sujets possibles, contre la
triche) ; **on n'écarte jamais un point apporté par une ressource** (un point traité dans un
exercice est vu) ; le chapitre se cite en tête de séance et sert de contexte aux suggestions. Le
travail à faire reste hors du texte de la séance (échéances). Pas encore fait, voulu plus tard :
**copier une séance vers une autre classe du même niveau**.

**Sujets d'évaluation** (chantier cahier-de-texte, PR 5, décisions de David des 2026-12-08 et
2026-12-09) : une fiche citée dans un encadré Évaluation est un **sujet**. À l'enregistrement,
`createJournalEntry` / `updateJournalEntry` écrivent ses sujets (`assessmentWorksheetIds`,
`src/lib/resources/assessment-subjects.ts`, lu par le parser du cahier) dans
`class_journal_entries.assessment_worksheet_ids`, **dans le même enregistrement que le texte** ;
plus de 50 sujets → refus (`TooManyAssessmentWorksheetsError`, 400), jamais de troncature. Un
sujet s'ouvre à la **fin du cours de la dernière séance** (toutes classes, brouillons compris) dont
un encadré Évaluation le cite (`assessment_release_at`) ; fin du cours (`journal_session_end_at`,
fuseau de l'école) = dernier créneau de la classe ce jour-là, sinon fin de la dernière heure de
cours de l'école (`schools.timetable`), sinon le lendemain à 0 h. En **cours particulier** (cours datés,
`class_lessons`) : fin du dernier cours du jour ; annulé, sauté ou déplacé, fin du prochain cours prévu ;
aucun cours prévu ensuite, le sujet reste caché **sans limite**, jusqu'à la fin du prochain cours ajouté
(`infinity`, L281, phase 0 du 2026-12-28) ; pour l'ouvrir avant, le prof retire l'encadré Évaluation de
chaque séance qui le cite. Limite : s'il ne reste aucun cours créé au plus tard le jour de la séance (tous
effacés par « celui-ci et les suivants » ou « Effacer »), la règle d'origine s'applique. Une séance ajoutée
plus tard le re-cache. Avant : ni lien, ni nom, **partout** où la fiche est citée (texte, travaux à faire, autres
séances) — retirés pour l'élève par `assessmentMaskFor` (`src/lib/server/journal-assessments.ts`,
RPC `hidden_assessment_worksheets` ; lecture en échec → toutes les fiches retirées) passé à
`contentForReader` / `homeworkForReader` (pages élève, `getUpcomingHomework`), et **en base** pour
le lien public. Après : énoncé **et** correction, sans bouton, pour l'élève avec compte
(`/dashboard/student/cahier-texte/fiche/[id]`, RPC `get_assessment_worksheet_for_student` : séance
publiée et passée de sa classe qui cite la fiche ; un sujet n'est jamais distribué, la résolution
`worksheets/fiche/[id]` y renvoie faute de distribution) et sur le lien public. Dans les deux cas, le
serveur ajoute à chaque exercice le sens de `AB` (longueur ou produit) d'après ses thèmes, pour le PDF
(`withLineCapitalPairs`, [fiches-et-pdf.md](fiches-et-pdf.md)). Un élève qui lirait
ses séances par l'API, sous la RLS, verrait encore le nom d'un sujet caché (pas la fiche). Tests :
`tests/integration/cahier-sujets-evaluation.test.ts`, `assessment-subjects.test.ts`.

Une fiche **ordinaire** désignée comme sujet ne se distribue à personne avant son heure :
« L'ouvrir à la classe », le raccourci « Ajouter au cahier de texte », « Distribuer » (classe ou
élèves choisis, programmée comprise), l'activation d'un brouillon et la publication dans un
chapitre la refusent (400, message montré au prof) tant que `is_unreleased_assessment_worksheet`
(prof/admin, booléen seul) répond vrai ; lecture en échec → refus (500). Une distribution en
**brouillon** reste permise (elle n'atteint personne). Après l'évaluation, tout redevient possible
(L188, L190, L191 ; phase 0 du 2026-12-18). Tests :
`tests/integration/sujet-evaluation-pas-encore-passe.test.ts`,
`chapter-worksheet-publish-distributes.test.ts`, `sujet-evaluation.test.ts` des deux routes de
distribution.

_Vérifié le 2026-12-12._

**Suggestions du sélecteur `[[`** : la page de séance charge `loadJournalResourceSuggestions`
(`src/lib/server/journal-resource-suggestions.ts`, aux droits du prof) — chapitres de la classe
avec leurs fiches, exercices et séries rattachés (ni masqués ni retirés), et références des 10 dernières
séances de la classe (hors la séance ouverte), la plus récente d'abord. Lecture en échec → liste
vide et trace, jamais une page fermée. Les documents d'un chapitre ne sont pas proposés (pas un
type de ressource). Les éditeurs des travaux à faire lisent aussi le texte de la séance
(`resourceContext`) : le chapitre qui y est cité vaut pour eux. Ce que l'éditeur en montre :
[ubumark](ubumark.md).

Plus de lecture HTML : les 4 lignes écrites avant le chantier en HTML (TipTap) ont été
converties le 2026-11-08 (migration `20261106164230_cahier_texte_conversion_ubumark.sql`), puis
la branche HTML retirée (PR 3). Une balise saisie est du texte. Une vidéo dans une liste ou une
citation passe par `VideoDisplay` comme au premier niveau : au cahier, un lien hors de notre
stockage, jamais de lecteur tiers.

**Anciennes activités** : la table `journal_entry_activities` (une ligne par exercice, série ou
contrôle ajouté par les menus « Activités ») a été supprimée le 2026-12-09
(`20261209070619_drop_journal_entry_activities.sql`, 0 ligne en prod), après la mise en prod de la
PR 6 du chantier `cahier-de-texte` qui retirait ses menus et ses routes. Avec elle est parti le refus
de supprimer un exercice qu'elle citait (L113, `ExerciseCitedError`) : un exercice cité par
`[[exercise:…]]` dans le texte d'une séance n'a jamais eu ce refus.

_Vérifié le 2026-12-09._

### Couverture du programme

`journal_entry_points` relie une séance à des points, avec `source` `manual` ou `auto`. Le
**texte fait foi** (chantier `cahier-de-texte`, PR 3, 2026-12-08) : plus aucune case à cocher.
`computeEntryCoverage` calcule, pour une séance, chaque point et ses **origines** :

- une **pastille** `[[point:<uuid>|<repère>]]` écrite dans le texte de la séance ou d'un travail à
  faire (ubumark : [ubumark.md](ubumark.md)) → `manual` ;
- une **ressource citée** dans le texte ou les travaux (`[[exercise:…]]`, `[[question:…]]`,
  `[[assessment:…]]`, `[[series:…]]`, `[[worksheet_exercise:…]]`, une fiche citée avec sa sélection
  `[[worksheet:…#3,5-7]]`…) : exercice → ses points ; question → ceux du modèle ; série ou
  évaluation → ceux des modèles **publiés** de la série → `auto`.

Un point à la fois en pastille et apporté par une ressource n'a qu'une ligne (`manual`) et deux
origines. Une fiche citée sans sélection n'apporte rien ; un numéro absent de la fiche est rendu à
l'appelant, qui le signale au professeur. `reconcileCoverage` écrit ce calcul : une ligne par
point, tout le reste supprimé — anciennes cases cochées comprises — et chaque écriture relue (un
refus RLS rend zéro ligne). Quelle que soit l'origine, seuls les points **non archivés** comptent
(`keepCheckablePointIds`) : une pastille d'un point archivé ou disparu reste dans le texte mais ne
compte pas. Une pastille ne compte que pour un point du **programme de la classe** (son niveau) ou
de sa liste d'automatismes — ceux que le bilan sait montrer ; classe sans niveau : aucune.
Séance illisible pour l'appelant (RLS : zéro ligne) → `EntryNotReadableError`, jamais une
couverture vide que `reconcileCoverage` prendrait pour « plus aucun point » (le GET répond 404).
Les ressources sont lues **une fois par type** (exercices, modèles, évaluations, séries), puis
réparties origine par origine. Une suppression qui rend moins de lignes qu'attendu est relue : une
réconciliation concurrente a pu passer avant ; seule une ligne restante est une erreur.
Un modèle ou un exercice rattaché à plusieurs
niveaux ne garde que les points du niveau de la classe (`keepLinksOfGrade`), **sauf** un point de
la liste d'automatismes de ce niveau, gardé quel que soit son niveau (outil 108). Les modèles et
leurs liens se lisent par lots de 200 identifiants et par pages de 1 000 (plafond de PostgREST).
Une série citée que le prof ne peut pas lire n'apporte rien (lecture sous sa RLS).
Appelé à **chaque** enregistrement de séance ; un échec de
la réconciliation est journalisé, il n'annule pas l'enregistrement, et l'enregistrement le dit au
professeur (« le bilan du programme n'a pas pu être mis à jour »). Recalculé plutôt que figé : une séance de septembre
s'allume quand son contenu est tagué en juin.

Le bloc « Programme travaillé » de l'éditeur de séance est un **bilan en lecture seule** : les
points du texte, rangés branche › notion (niveau de la classe, puis liste d'automatismes), chacun
suivi de ses origines (« pastille » ou libellé de la ressource). Les pastilles
y entrent dès la frappe (relues dans les éditeurs) ; les points des ressources sont ceux du dernier
calcul du serveur : au chargement, puis **après une pause de frappe de 1,5 s quand les références
du texte ont changé** (PR 4, `previewCoverage`, calcul à blanc : rien n'est écrit avant
« Enregistrer ») et à l'enregistrement. Seule la réponse au
dernier calcul compte. Calcul en échec : la page s'ouvre, le bilan se dit « non à jour », et les
pastilles automatiques disparaissent. Séance sans point : « Aucun point du programme dans cette
séance ».

`computeEntryCoverage` rend aussi `pointsByReference` : pour chaque référence citée (clé
`referenceKey`, `series:<uuid>`, `worksheet:<uuid>#3`…), les points qu'elle apporte, non archivés.
Une ressource qui peut porter des points mais n'en apporte aucun (exercice non tagué, fiche sans
sélection) a une liste vide ; une ressource qui n'en porte jamais (chapitre, document) est absente.
Une fiche citée dont les numéros ne se lisent pas (déclinaison principale illisible…) est ignorée
seule, journalisée, et ne compte pas en « numéros introuvables » : le reste du bilan se calcule
(L183).
Avancement et « vu en classe » lisent `journal_entry_points`, donc ce qui a été **enregistré** : une
séance dont le contenu est tagué après coup ne s'y allume qu'une fois réenregistrée (choix de
David, 2026-12-09 ; la mise à jour au moment du tag est notée dans `docs/wip/outils-manquants.md`).

**Pastilles automatiques.** Après chaque référence, l'éditeur de la séance et des travaux montre ses
points en pastilles **pointillées** (`reference-points-extension.ts`, prop `referencePoints` de
`RichTextEditor`) : décorations, **non écrites dans le texte** ; on les retire en retirant la
référence. Deux pastilles dans l'ordre du programme, puis « +N » qui déplie le reste au survol ou
au toucher ; « aucun point » pour une liste vide ; seulement les points du catalogue de la séance,
non archivés. Invisibles hors de l'éditeur du prof.

**Pastilles dans l'éditeur.** `[[` propose « Point du programme » en tête des types, dans les
éditeurs de la séance seulement (prop `pointCatalog` de `RichTextEditor`). `[[point:tang` cherche
sans réseau (`pointSuggestions`, `src/lib/curriculum/point-catalog.ts`) : points des **chapitres
cités** dans la séance d'abord (`chapterCurriculumPoints`, recalculés à l'ouverture : exercices,
exercices des fiches, modèles publiés des séries du chapitre), puis ceux du niveau, puis la liste
d'automatismes ; un point déjà apporté par une ressource est marqué. La pastille
(`curriculum-point-extension.ts`, nœud atomique) montre l'intitulé **actuel** du point coupé à 40
caractères, complet au survol ; archivé : « · archivé » ; introuvable : barrée.

La **liste d'automatismes du niveau** (outil 108) : les points de `curriculum_point_automatismes` pour le niveau de la classe,
rangés de même (`getAutomatismesTreeKeeping`), chacun marqué de son niveau d'origine (« 2nde »,
« 3e ») — un automatisme vit dans l'arbre du niveau où il est introduit. Un point présent aux deux
endroits est le même point. C'est là que se voient les points de 2de apportés par une série
d'automatismes de 1re. Liste illisible : la page s'ouvre sans elle (trace dans les journaux).
Les modèles n'ont qu'un niveau : la liste fait le lien, jamais un niveau ajouté au modèle.

La page Avancement compte, par point, les séances de l'année scolaire (`currentSchoolYear` : dates de l'école, sinon 1ᵉʳ septembre → 31 août) qui
le couvrent, sur le même arbre. Ses « vus / total » et pourcentages ne comptent que les points
actifs (`coverageStats`) : un archivé travaillé est affiché mais n'y entre pas, et une notion qui
n'a que des archivés n'affiche pas de ratio.

Sur Avancement et les tags d'un exercice, un point **archivé** n'apparaît que s'il est déjà
travaillé ou tagué — marqué « archivé » (`ProgrammePointLabel`). Dans une séance, un archivé cité
en pastille reste dans l'arbre chargé pour que l'éditeur nomme sa pastille. L'API refuse de taguer
un archivé (400 « Point archivé ») ; retirer un tag reste permis.

_Vérifié le 2026-12-09._

### Notes de cours (Google Drive)

[ADR 0061](../adr/0061-notes-de-cours-dans-le-drive-du-prof.md). `class_note_folders` (une classe ↔ un
dossier Drive, unique dans les deux sens) et `class_note_hidden_files` (notes masquées, effacées avec
l'association). Les deux tables ne sont lisibles que par le prof et l'admin : l'élève passe par le
serveur.

- `src/lib/server/class-notes/drive.ts` : lecture seule de Drive par un **compte de service**
  (`GOOGLE_NOTES_SERVICE_ACCOUNT_KEY`, JSON ou base64), distinct du compte Google du prof
  (`server/google/`). `listSharedNoteFolders`, `getNoteFolder`, `listFolderNotes` (PDF seulement,
  quatre niveaux de sous-dossiers ; **jamais** le dossier associé à une autre classe, même rangé
  dedans), `openNoteContent` (au fil de l'eau).
- `src/lib/server/class-notes/notes.ts` : `studentNoteRubrics`, `teacherClassNotes`,
  `findReadableNote`. Toute panne donne `{ status: 'unavailable' }`, jamais une page cassée ; des
  masquages illisibles comptent comme une panne, pour ne pas montrer une note masquée.
- `GET /api/class-notes/[classId]/[fileId]` : inscription **active** vérifiée avec les droits de la
  personne, puis dossier **relu** dans Drive ; refus et note inconnue rendent le même 404. Réponse en
  `no-store`, sans longueur annoncée : Vercel refuse les réponses non diffusées de plus de 4,5 Mo.
- `GET /api/teacher/class-notes/folders` : dossiers partagés encore libres, ou contenu d'un dossier.
  30 ouvertures par minute et par personne (le quota Google est commun à toutes les classes).
- Écrans : `ClassNotesSection` (élève), `ClassNotesCard` et `ClassNotesFolderPicker` (prof),
  `ClassNotesList` (les deux).

Le lien du cours sans compte ne montre pas ces notes.

_Vérifié le 2026-12-28._

### Lien de partage du cahier

`class_journal_share_tokens` : un jeton **actif** par classe (`rotateShareToken` révoque l'ancien),
expirant à la fin de l'année scolaire de l'école de la classe (`classSchoolYearExpiry` de `school-year.ts` : ses dates saisies, sinon le 31 août ; jamais plus de 18 mois après l'émission ; lue avant la révocation, une lecture en panne laisse l'ancien lien ; un lien émis avant cette règle, le 2026-11-28, garde son 31 août : non vérifié le 2026-12-08, c'est une donnée de la base). La page publique passe par
les RPC `get_class_journal_by_share_token` et `get_worksheet_by_share_token` ; elle ne donne
que les séances publiées, et seulement les fiches **citées** dans une séance visible (imprimées
dans le style de la fiche, lot 4b). Jeton
invalide, expiré, révoqué ou d'une classe archivée → **même 404**. Un sujet d'évaluation encore
caché (§ Séance et travaux à faire) est retiré du texte et des travaux **en base**
(`strip_worksheet_references`) et sa fiche répond le même 404 ; passé, la fiche rend
`correction_visible` vrai et la page l'imprime avec sa correction (« Fiche + corrigé »).

_Vérifié le 2026-12-09._

### Lien du cours

[ADR 0025](../adr/0025-cours-lisible-par-lien-sans-compte.md). `class_course_share_tokens`, **calque
distinct** de la table du cahier : le jeton du cahier n'ouvre pas le cours, et inversement. Mêmes
règles de vie : un jeton actif par classe (`rotateCourseShareToken` révoque l'ancien), expiration
à la fin de l'année scolaire de l'école, révoquer = désactiver. Le professeur le gère sur la page Cours d'une classe
(`CourseShareLinkCard` : copier, renouveler, révoquer ; consultations et expiration affichées).
Révoquer relit ses lignes : zéro ligne désactivée → 404 « Aucun lien actif à révoquer », pas un faux succès.

Ce que lit un visiteur sans compte, par trois portes seulement :

- `/cours/[token]` — RPC `get_class_course_by_share_token` (anon) : chapitres **visibles** d'une
  classe **active**, et leurs contenus `published_at <= now()`. Le plan est rangé côté serveur par
  `buildPublicCourseView`, avec les règles de `buildChapterPlan` (sections dans l'ordre, objectifs
  groupés, « Non classé » à la fin sans titre). Objectifs en **texte seul**, séries vers
  l'entraînement libre (`buildSeriesLink`, forme du rattachement) ; les séries typées dans le bloc
  « Je vérifie que j'ai compris » (type, notion, groupe et partie de la série). Jamais : exercices
  notés, quiz, révisions, progression.
- `/cours/[token]/fiche/[id]` — RPC `get_course_worksheet_by_share_token` : fiche publiée dans un
  chapitre visible **et** distribuée à la classe ; PDF `reader`, sans correction ni formules des
  valeurs tirées (le serveur, `forVisitor`, n'envoie que l'énoncé rempli et le sens de `AB`), dans le style de
  la fiche (lot 4b : `style_id`, mise en page d'un style de l'auteur), avec son niveau, sa
  catégorie, sa case « titre libre » et ses notions (ADR 0041 : `publicWorksheetSchema` les garde,
  sinon le PDF du lien ne serait pas celui de la classe ; voir [fiches-et-pdf.md](fiches-et-pdf.md)).
  La branche de chaque notion est ajoutée après la RPC (`withBranches`, lecture publique de
  l'arbre ; en échec, les notions sans branche) : deux notions d'une même branche impriment la
  branche en titre, comme le PDF de la classe. `withBranches` y joint aussi les noms anglais de la
  notion et de sa branche (`name_en`, `branch_en`, ADR 0043) : le PDF anglais du lien a le même
  titre que celui de la classe. Même ajout pour la fiche du cahier de textes
  (`resolveWorksheetByShareToken`).
- `/cours/[token]/document/[id]` — RPC `get_course_document_by_share_token`, **réservée au service
  role** (le chemin de stockage ne sort jamais vers le navigateur) ; fichier → URL signée de
  **60 s** (téléchargement forcé hors PDF et images, ou avec `?download`), Drive → l'URL Drive si elle est en `https:`.
  Redirection 303, `noindex`, `no-store`. La route ne lit jamais `chapter_documents` : seule la fonction SQL la lit.

Jeton ou identifiant mal formé (Zod) → 404 **sans** appel à la base ; `null` de la base → le
**même** 404. Toutes les pages sont en `noindex` et exclues du plan du site.

_Vérifié le 2026-12-08._

## Invariants

1. **La garde d'accès élève est dans la policy**, pas dans le code : `chapters-publication.ts` ne
   fait qu'écrire une date (et, pour une fiche, la distribuer d'abord). Les policies testent `published_at <= now()`, jamais `is not null`
   ([base-de-donnees.md](base-de-donnees.md)).
2. **Le type de contenu venu du client ne choisit jamais une table** : il est cherché dans une
   table de correspondance fermée (`CHAPTER_CONTENT_TABLES`, `CONTENT_TABLES`) ; un type inconnu ne produit aucune
   requête.
3. **Écritures sous RLS, toujours relues** : sections et séries passent par `locals.supabase`
   (jamais le service role) et vérifient leurs lignes par `.select()`
   ([rls-echecs-silencieux.md](../pratiques/rls-echecs-silencieux.md)).
4. **Le plan élève masque les sections sans contenu publié**, côté serveur (`buildChapterPlan`) :
   le titre d'une section est lisible dès que le chapitre est visible, un titre comme « Contrôle
   vendredi » fuiterait sinon. Les objectifs d'une section forment **une** liste, à la position du
   premier.
5. **Une mise à jour de modèle n'efface rien** et ne touche ni l'ordre ni `published_at`.
   Retirer un élément du modèle le laisse chez les élèves qui l'avaient reçu (ADR 0029).
6. **Le fichier d'une ligne de lien appartient au modèle** : aucun geste du chapitre ne le
   supprime ; seul le retrait d'un élément du modèle, ligne supprimée et fichier désigné par
   aucune autre ligne, l'efface.
7. **Le client service ne sert un fichier qu'après la garde RLS** de sa ligne
   (`api/documents/[id]`), et seulement un chemin lu sur cette ligne.
8. **Une échéance est un jour de cours**, contrôlée à l'écriture (une requête forgée peut porter
   n'importe quelle date), pas seulement dans le sélecteur. Seule exception : une échéance déjà
   enregistrée et inchangée, gardée et signalée (E105).
9. **Le texte de la séance fait foi** pour la couverture : pastilles (`manual`) et ressources
   citées (`auto`), recalculées à chaque enregistrement ; aucune case cochée
   ne survit sans pastille.
10. **Les jetons du cahier et du cours ne font que lire.** Ils ne se confondent jamais avec
    `classes.join_code`, qui inscrit dans la classe, ni entre eux.
11. **Progression élève : une seule source**, `student-progression.ts`. Deux agrégations
    divergentes ont déjà affiché 0 sur le tableau de bord et 20/20 sur la page.
12. **Lecture d'un programme à un niveau** : tags dont le point est lisible (jointure non nulle), puis
    `keepLinksOfGrade` sur les liens carte → point, avec le niveau lu sur le point (`grade`).

_Vérifié le 2026-12-09._

## Comment étendre

- **Nouvelle garde côté élève** (policy d'un contenu de chapitre) : la reporter dans les trois
  fonctions du lien du cours, qui la refont à la main (ADR 0025).
- **Nouveau type de contenu de chapitre** : l'ajouter à `ChapterContentType`, à `CHAPTER_CONTENT_TABLES`
  (`chapters-publication.ts`, le `satisfies` casse sinon), à `CONTENT_TABLES`
  (`chapter-sections.ts`, indexée par `SectionContentKind` de `validation/chapter-sections.ts` :
  rien ne casse sinon, le type ne serait jamais rangeable), à
  `buildChapterPlan`, au lien du cours s'il doit y être lisible (fonction SQL, schéma Zod et
  `buildPublicCourseView` — sinon il n'y apparaît pas), à la migration (colonnes `published_at`, `section_id`, `section_order` et
  policy élève), et décider s'il entre dans les modèles (`LINKED_TABLES_SECTIONS_LAST`,
  déclencheurs du lien).
- **Toute nouvelle surface de progression élève** passe par `student-progression.ts`.
- Une route qui écrit dans ces tables valide son entrée avec les schémas de
  `src/lib/server/validation/` et lit `.select()` après écriture.

_Vérifié le 2026-12-09._

## Tests

- Unitaires serveur (`src/lib/server/__tests__/`) : `chapters`, `chapters-publication`,
  `chapter-plan`, `chapter-series`, `chapter-templates`, `modele-lien`
  (ordre des opérations du lien : détacher, faire un modèle, supprimer, instancier, retirer),
  `template-content-counts` (compteurs lus dans les tables, jamais des zéros sur panne), `journal`,
  `journal-homework`, `journal-weekend`, `curriculum-grade`,
  `curriculum-coverage-grade`, `evaluation-curriculum-points` ; `progression/__tests__/` ;
  chargements sur l'arbre neuf : `dashboard/teacher/{avancement,cahier-texte/[classId]/[date]}/__tests__/`
  et `api/teacher/curriculum/{coverage,exercise-tags}/__tests__/` (décor commun
  `src/lib/server/__tests__/helpers/fake-programme.ts`) ;
  validation `chapter-series`, `chapter-templates-grades`, `journal`, `academic`.
- Utilitaires : `src/lib/utils/__tests__/{class-sessions,academic-period,week-config,timeMatching}.test.ts`.
- Composants : `src/lib/components/cours/**/__tests__/` (dont
  `ChapterSectionsEditor-proprietaire` : plan d'un modèle, chapitre lié, masqués ;
  `ChapterSectionsEditor-blocs` : publier et ouvrir, archivé, retirer ; et
  `DocumentUpload-proprietaire` : routes du propriétaire), `templates/__tests__/`,
  `src/lib/components/__tests__/ClassScheduleGrid.svelte.test.ts` ; routes :
  `dashboard/teacher/cours/[classId]/[chapterId]/__tests__/series-actions.test.ts`,
  `api/teacher/chapters/[id]/sections/assign/__tests__/assign.test.ts`,
  `dashboard/teacher/cours/[classId]/__tests__/share-course-actions.test.ts`,
  `dashboard/teacher/contenu/templates/__tests__/{routes,identifiants,suppression-modele-relie}.test.ts`,
  `(public)/cours/[token]/__tests__/{page-server,page.svelte}.test.ts` ; serveur :
  `course-share-tokens.test.ts`.
- Intégration (`tests/integration/`, base locale) : `chapter-publication-rls`,
  `archived-member-chapter-access`, `chapter-sections`, `sections-crud`,
  `placer-dans-une-section`, `backfill-chapter-sections`, `chapter-documents-size-limit`,
  `chapter-template-instantiation-unique`, `chapter-decks`, `class-journal-share-token`,
  `class-course-share-token`,
  `security-share-tokens`, `journal-entry-homework`, `journal-create-coverage`,
  `curriculum-api`, `curriculum-coverage`, `curriculum-tracking-rls`, `template-tags`,
  `ordre-chapitres` (rang en dernier depuis un modèle, action `reorder`, départage par `id`),
  `modele-possede-son-contenu` (base du lien), `modele-adoption`, `modele-serveur` (ADR 0029 :
  éditer, instancier, retirer, servir à l'élève, masquer, détacher, supprimer, faire un modèle),
  `chapitre-exercices-blocs` (ranger, publier = ouvrir, dépublier garde l'affectation, lecture
  élève, modèles, sections masquées, « Faire un modèle »),
  `purge-tests-lignes-de-lien` (la purge des tests et `global-setup` passent malgré les
  lignes de lien : `tests/helpers/database/purge-modeles.ts` supprime les liens, puis les
  modèles).

_Vérifié le 2026-12-13._

## Décisions

- [ADR 0005](../adr/0005-publication-par-element-acces-herite-de-la-classe.md) — publication par
  élément ; accès élève hérité de la classe, résolu à la volée ; élève sorti de classe archivé
  (relit ce qu'il a reçu, ne reçoit plus rien) ; documents plafonnés à 25 Mo, téléversés
  directement du navigateur au storage (d'où `document-upload-url`).
- [ADR 0025](../adr/0025-cours-lisible-par-lien-sans-compte.md) — le cours d'une classe est lisible
  par un lien distinct de celui du cahier ; portes `SECURITY DEFINER` seulement, contenus réservés
  aux comptes masqués.
- [ADR 0002](../adr/0002-mono-professeur-ecole-frontiere-sociale.md) — mono-professeur : la policy
  prof est un rôle, pas un propriétaire (`_teacherId` inutilisé dans `journal.ts`).
- [ADR 0020](../adr/0020-arbre-central-programmes-pointeurs.md) — l'arbre des notions devient
  central ; les points du programme le pointent.
- Le détail des décisions du 2026-09-13 qui ont produit l'ADR 0005 :
  [publication progressive](../wip/publication-progressive-progress.md).

_Vérifié le 2026-12-08._

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

### À savoir (voulu)

- Au cahier, `JournalContent` passe `projectMediaOnly` (décision du 2026-11-06) : une vidéo hors de
  notre stockage, YouTube compris, devient un lien « Vidéo : … », sans requête tierce à l'affichage.
  Le reste de l'application est inchangé.
- Même traitement pour les formules (décision du 2026-11-08) : une formule qui porte une commande
  MathLive à attributs (`\htmlStyle`, `\href`, `\color`…) s'affiche en texte, et un bloc spécial qui
  en porte une devient un bloc de code. Prod au 2026-11-08 : aucune formule au cahier.
- Et pour les images (décision du 2026-11-09) : une image hors de notre stockage devient un lien
  « Image : … » (`ImageDisplay`). Un nom de fichier seul reste une image du stockage des questions.
  Prod au 2026-11-09 : aucune image au cahier.

### Points non vérifiés

- **`src/lib/components/templates/`** ne garde que `ChapterTemplateIndicator` pour les modèles de
  chapitre (les composants de l'ancien système ont été supprimés à l'étape 5A).
- **Tableau du prof du bloc « Je vérifie que j'ai compris »** (facultatifs de la revue, 2026-12-01,
  non faits) : aucun test d'intégration du contrat « le prof lit les réponses de sa classe » ;
  `readClassMastery` filtre `.in('student_id', …)` sans lots (adresse trop longue au-delà de ~150
  élèves) ; la maîtrise se lit réponse par réponse, sans agrégat SQL ni borne de date. Le filtre
  sans lots et l'absence d'agrégat sont revérifiés le 2026-12-08 (`series-mastery.ts`) ; l'absence de
  test d'intégration est non vérifiée le 2026-12-08.

_Vérifié le 2026-12-08._
