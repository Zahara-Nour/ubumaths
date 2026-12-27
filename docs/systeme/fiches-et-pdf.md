---
rubrique: contenus
couvre:
  - 'src/lib/utils/datetime-local.ts'
  - 'src/lib/worksheets/**'
  - 'src/lib/typst/**'
  - 'scripts/typst-assets/**'
  - 'src/lib/server/worksheets/**'
  - src/lib/server/validation/worksheets.ts
  - src/lib/server/validation/worksheet-versions.ts
  - src/lib/server/validation/worksheet-tracks.ts
  - 'src/lib/components/worksheets/**'
  - 'src/lib/components/student/worksheets/**'
  - src/lib/types/worksheets.ts
  - src/lib/types/locale.ts
  - src/lib/utils/worksheet-type-labels.ts
  - 'src/lib/exercises/typst/**'
  - src/lib/ubumark/generators/typst-generator.ts
  - 'src/routes/(protected)/dashboard/teacher/contenu/worksheets/**'
  - 'src/routes/(protected)/dashboard/student/worksheets/**'
  - 'src/routes/(public)/cahier/*/fiche/**'
  - 'src/routes/api/worksheets/**'
  - 'src/routes/api/student/worksheets/**'
  - 'src/routes/api/student/reports/**'
  - 'src/routes/(protected)/dashboard/student/reports/**'
  - 'scripts/fiches/**'
verifie: 2026-12-08
---

# Les fiches d'exercices et leurs PDF

> Première doc de référence du module ; le savoir était dans les journaux de
> [`archive/wip/`](../archive/wip/) (cités pour le **pourquoi**, jamais pour le code).
> Revérifiée en entier le 2026-12-08 (`verifie:`). Depuis le 2026-12-01, chaque section porte sa propre date (« _Vérifié le AAAA-MM-JJ._ » en fin de section).

## En clair

### Ce que ça fait

**Une fiche** est une feuille d'exercices (des **Corvées**) que le prof compose, imprime et donne à
ses élèves. Elle est rangée en **sections** (« Échauffement », « Pour aller plus loin »…) et existe
sous quatre types, qui décident de ce que porte l'en-tête de la feuille :

| Type                  | Ce que l'en-tête imprime en plus du titre                                                                      |
| --------------------- | -------------------------------------------------------------------------------------------------------------- |
| **Fiche d'exercices** | Une ligne « Nom » à remplir, si le prof le demande.                                                            |
| **Évaluation écrite** | Nom, classe, date à remplir ; au choix les points de chaque exercice, la calculatrice, la place pour répondre. |
| **Devoir maison**     | Nom, classe et la date à laquelle le rendre.                                                                   |
| **Examen blanc**      | Nom, classe, date, la durée, les points et le total ; au choix la calculatrice et la place pour répondre.      |

Une fiche d'exercices a en plus une **catégorie** (Entraînement technique, Applications,
Grands classiques, Automatismes, Révisions, Pour aller plus loin) et des **notions** du programme (« Suites », « Dérivation »…). Sans titre
écrit à la main, c'est elles qui font le titre imprimé : « Suites · Dérivation » en grand, la
catégorie en petit dessous, le badge du niveau (« 1ère Spé ») à gauche.

Une fiche **Pour aller plus loin** dépasse le programme de la classe (préparer l'année suivante, aller
au-delà du programme). On peut l'ouvrir à toute la classe ; seule sa catégorie la distingue.

Une fiche **Grands classiques** réunit des problèmes célèbres, plus longs que ceux de la fiche
Applications, mais faisables avec le programme de la classe. On y pioche un exercice (devoir maison,
travail de groupe) ; la fiche Applications reste assez courte pour être distribuée sur papier.

**Le PDF** est fabriqué dans le navigateur, sans serveur d'impression. Une même fiche donne quatre
documents :

- **la fiche** : les énoncés, et pour une évaluation qui le demande, un **cadre de réponse** sous
  chaque question, à la hauteur de la réponse attendue ;
- **les réponses** : seulement les résultats, sans les énoncés ;
- **le corrigé** : les corrections détaillées, écrites dans une police manuscrite (Shantell) ;
- **la fiche + corrigé** : chaque correction sous son énoncé.

L'apparence vient d'un **style** : « Fiche élève » par défaut, d'autres fournis (dont « 2 colonnes -
paysage »), ou ceux que le prof écrit lui-même (page « Templates »). Avec « Fiche élève » et
« 2 colonnes - paysage », la page 1 porte un QR code vers chiph.re, et le bas de chaque page le
niveau, le titre et le numéro de page, pour retrouver la fiche d'une feuille imprimée. Le PDF ne coupe jamais un dessin, ne laisse jamais un titre d'exercice seul
en bas de colonne ni un cadre de réponse seul en haut.

**Une fiche peut s'imprimer en anglais** (sections euro) : énoncés, consignes, titres et habillage
passent en anglais ; ce qui n'est pas traduit reste en français, morceau par morceau, et l'écran
liste les exercices qui sortiraient en français.

**La copie de l'élève est calculée à chaque ouverture**, jamais rangée toute faite. Trois choses la
font varier, réglées par le prof quand il distribue :

- **le niveau de guidage** (Guidé, Intermédiaire, Autonome) : la rédaction de l'exercice qu'il
  reçoit, quand l'exercice en a plusieurs ;
- **les nombres** : un exercice à valeurs tirées donne les mêmes nombres à toute la classe, ou des
  nombres propres à chaque élève (« individualisée ») ;
- **l'ordre** : si la fiche mélange ses exercices, chacun dans sa section.

**Versions et déclinaisons.** Une fiche a des **versions** (v1, v2…) : le prof retouche la v2 pour
l'an prochain pendant que la classe de cette année garde la v1. Une version est « en préparation »
(aucun élève ne la voit) jusqu'à ce qu'il la marque « prête ». Une fiche a aussi des
**déclinaisons** : la même fiche avec plus ou moins d'exercices (une « Principale » et, par
exemple, « Soutien » ou « Autonomes »). Un exercice réservé à une déclinaison est numéroté « 3+ »
pour ne pas décaler les autres numéros. Chaque exercice de la fiche est aussi pris dans **une
version de l'exercice** : retoucher un exercice ne change pas les fiches déjà données, tant que le
prof ne les fait pas passer à la nouvelle rédaction.

<!-- capture: /cahier/DocCaptureSecondeLocale/fiche/d6c03510-8dbb-4500-9930-9efc67051bc1 format=ordi zone=".typst-page" -->

![La première page d'une fiche imprimée : badge du niveau, titre composé, QR code, deux colonnes](images/fiche-pdf.webp)

### Comment s'en servir

**Le prof — composer une fiche** (menu « Mes contenus », onglet « Fiches », page « Feuilles de
Corvées ») :

1. « Nouvelle feuille » : titre, type, style, durée estimée, niveaux, tags et options du type.
2. Sur la page de la fiche (onglets « Corvées », « Assignations », « Signalements », « PDF ») :
   pour une fiche d'exercices, choisir la catégorie et les notions (qui font le titre), et la
   langue. Ajouter des Corvées depuis la bibliothèque et les **glisser** dans les
   sections. La liste montre la fiche telle qu'elle sera imprimée, sections vides comprises.
3. Régler les options du type : « Nom de l'élève » (fiche d'exercices) ; « Points par Corvée et
   total », calculatrice, réponses sur le sujet et place des cadres (évaluation écrite) ; date de
   rendu (devoir maison) ; « Mélanger les Corvées ».
4. Onglet « PDF » : choisir le document (Fiche, Réponses, Corrigé, Fiche + corrigé), le niveau de
   guidage et la langue d'impression ; « Télécharger », ou tout d'un coup (« Tout télécharger
   (.zip) » : les quatre documents en français puis en anglais).
5. « Publier » : la rédaction est finie, et la fiche peut être distribuée. « Repasser en
   brouillon » la rouvre ; pour retoucher une fiche déjà donnée sans changer la copie des élèves,
   « Nouvelle version ». « Dupliquer » en fait une copie en brouillon.

<!-- capture: /dashboard/teacher/contenu/worksheets/d6c03510-8dbb-4500-9930-9efc67051bc1 compte=prof zone=".container.max-w-5xl .grid.gap-4" -->

![La page d'une fiche côté prof : catégorie, notions, titre composé, type, style, langue, options](images/fiche-prof.webp)

**Le prof — distribuer** (onglet « Assignations », « Nouvelle assignation », fenêtre « Distribuer
la fiche ») : deux façons, au choix.

- **« Ouvrir à un Bataillon »** : la fiche s'ouvre à toute la classe, sans arriver dans leur
  « Mon travail ». Pour qu'elle y arrive, le prof l'ajoute au cahier de texte (« Ajouter au cahier
  de texte », [cours-et-chapitres](cours-et-chapitres.md)).
- **« Donner à des élèves choisis »** : la fiche s'ouvre à ces élèves et arrive dans leur
  « Mon travail ».

Dans les deux cas : version de la fiche (seules les versions prêtes se distribuent), déclinaison,
niveau de guidage, « Disponible a partir de » et « Visible jusqu'au », un titre et une consigne
pour les élèves, et, à la création seulement, « Corvées individualisées » (des nombres propres à
chaque élève). Pour une seule classe, **« Différencier par groupes »** reprend les groupes
de la classe et donne à chacun sa déclinaison et son guidage, dans une seule distribution ; le nom
du groupe n'est jamais montré aux élèves.

**Le prof — suivre une distribution**, depuis sa carte sur la page de la fiche :

- **« Previsualiser comme eleve »** : la copie d'un élève choisi, ou celle d'un groupe ;
- **« Imprimer une copie par élève »** : un seul PDF, une copie par élève, son nom et sa classe
  déjà imprimés, sa taille de texte et sa lecture facilitée appliquées ;
- **« Voir l'avancement des élèves »** : exercice par exercice, ce que chaque élève dit avoir fait ;
- **« Voir les signalements »** : les erreurs signalées par les élèves, avec le numéro de
  l'exercice dans SA copie, « Voir la copie de… » et « Corriger l'exercice » ;
- **la correction** (« Mode correction », réglé après la création) : « Manuel » (cachée tant que
  le prof ne l'ouvre pas, le défaut), « Immediat » ou « Programme » (à une date) ; puis, exercice
  par exercice, visible ou masquée. Le corrigé de classe s'imprime ; si chaque élève a sa version,
  on choisit l'élève dont on imprime le corrigé.
- **« Modifier l'assignation »** : changer ses réglages, sa version ou sa déclinaison (les élèves
  voient la nouvelle composition à leur prochaine ouverture).

**L'élève — sa fiche.** Il la trouve dans « Mon travail », ou sous « Toutes mes fiches ». Il ouvre
chaque exercice à l'écran (énoncé, puis correction quand le prof l'a ouverte) et dit où il en est
par trois boutons : « Non fait », « OK », « À revoir ». Le bouton de téléchargement (« Télécharger
en PDF ») lui donne sa copie : « Sans corrections », « Avec réponses » ou « Avec corrigé », ces deux
derniers pour les exercices dont la correction est ouverte. À côté, deux réglages valables pour
toutes ses fiches : la **taille du texte** (Normale, Grande, Très grande ; « Fiche élève » passe
alors en paysage) et la **lecture facilitée** (police Luciole, lettres et mots espacés, pour les
élèves dys). « Signaler », dans un exercice, prévient le prof d'une erreur.

<!-- capture: /dashboard/student/worksheets/b94eac0e-ec1d-4653-857c-d427f1b8bb61 compte=eleve -->

![Une fiche sur le téléphone de l'élève : taille du texte, lecture facilitée, téléchargement, Corvées par section](images/fiche-eleve.webp)

**Le prof — une fiche d'automatismes** : une fiche dont chaque exercice est une série de questions
tirées une fois pour toutes, la même copie pour toute la classe. Elle est fabriquée par un script,
pas à l'écran.

**Sans compte** : une fiche citée dans une séance du cahier de texte partagé se lit par le lien du
cahier ; un sujet d'évaluation n'y apparaît qu'une fois l'évaluation passée, avec sa correction.

### Les décisions et pourquoi

- **PDF fabriqué dans le navigateur, avec Typst** (ADR 0004) : le lot d'une copie par élève et les
  numéros de page sont sûrs ; l'impression par la page web a été écartée.
- **Une seule fabrique pour tous les PDF** (2026-10-16, ADR 0028) : la différence entre deux PDF
  vient du document demandé, jamais de qui le télécharge ; avant, prof et élève avaient deux
  fabriques qui divergeaient sur cinq points.
- **Le type décide de l'en-tête** (2026-10-15, ADR 0030) : type, style et options d'affichage se
  recouvraient (on pouvait choisir une « Fiche d'exercices » au style « Examen »). Les options
  d'affichage ont disparu ; le corrigé imprimé est toujours détaillé.
- **Une copie recalculée à chaque ouverture, guidage choisi par le prof, jamais tiré au hasard**
  (2026-10-11, ADR 0023) : quatre calculs différents de « la copie » donnaient à l'élève et au prof
  des versions différentes de la même fiche.
- **Catégorie et notions plutôt qu'un titre libre** (2026-11-19, ADR 0041) : les titres écrits à
  la main ne se filtraient pas, et deux fiches sur le même sujet ne se ressemblaient pas.
- **Versions des exercices** (2026-11-25, ADR 0044) : David retouche un exercice après l'avoir
  testé en classe et veut garder l'ancienne rédaction là où elle sert.
- **Versions et déclinaisons de la fiche** (ADR 0050) : retoucher une fiche pour la classe suivante
  sans changer celle déjà distribuée ; donner plus d'exercices aux autonomes, moins pour une
  évaluation aménagée. Le nom d'une déclinaison n'est jamais montré aux élèves.
- **Une distribution vise une classe ou des élèves choisis, et se différencie par groupes**
  (2026-12-11, ADR 0054) : une seule distribution, donc une seule page d'avancement, pour une fiche
  différenciée.
- **Ouvrir n'est pas donner** (2026-12-10, ADR 0053) : ouvrir une fiche à la classe ne la met pas
  dans « Mon travail » ; c'est le cahier de texte qui dit le travail de la classe.
- **Fiche d'automatismes figée par une graine** (ADR 0011) : même copie pour toute la classe.
- **Taille du texte et lecture facilitée** : demandées pour des élèves malvoyants (2026-10-16) et
  dys (2026-11-19) ; c'est l'élève qui règle, et le prof peut le faire pour lui depuis l'aperçu
  « comme élève ». La mise en page garde ses colonnes : David n'a pas voulu passer à une colonne.
- **A4 partout, même en anglais.**

### Ce qu'on pourrait améliorer

- Libellés : la page s'appelle « Feuilles de Corvées » et dit « feuille » quand le menu dit
  « Fiches » ; « assignation » et « distribution » pour la même chose ; le bouton des
  styles s'appelle « Templates ».
- Le moment où la correction devient visible ne se règle pas en distribuant : il faut revenir sur
  la carte de la distribution.
- Quand le PDF ne se fabrique pas, le prof ne voit qu'un message général, pas l'erreur.
- Une consigne de distribution qui contient un crochet fermant `]` peut empêcher le PDF de se
  fabriquer.
- Libérer la correction peut annoncer un succès alors que rien n'a été enregistré (refus silencieux
  de la base).
- Le lot de copies par élève peut sortir incomplet sans le dire si la liste d'une classe ne se lit
  pas.
- À l'écran (pas sur le PDF), quelques blocs placés dans une liste numérotée ne s'affichent pas
  (citation, associer, trous, tortue, calcul, robot, labyrinthe, grille à rayer ou à traverser) ; aucune fiche n'en contient
  aujourd'hui.
- Une fiche d'automatismes ne suit plus ses modèles de questions : corriger un modèle ne corrige pas
  la fiche, il faut la refaire par le script.

## À quoi ça sert

Le professeur compose une **fiche** (`worksheets`) à partir d'**exercices** rédigés en ubumark
(`exercises`), rangés en **sections** ; il la **distribue** à des classes ou à des élèves
(**affectation**, `worksheet_assignments`) et règle quand la **correction** leur devient visible.
L'élève la lit à l'écran, la télécharge en PDF et peut **signaler une erreur** au professeur
(« Un souci ? », dans la fenêtre de l'exercice, signale un problème du site à l'admin). Le professeur
imprime la fiche, son corrigé, ou un lot de PDF par élève (ZIP). Tout PDF est compilé **dans le
navigateur** par Typst (WASM).

Termes ([CONTEXT.md](../../CONTEXT.md), « Le cours » et « Les questions ») : fiche, distribuer /
affectation, chapitre, cahier de texte, instance, correction, correction concise / détaillée,
série figée. ⚠️ « Publier » a trois sens : pour une fiche, `worksheets.status` = rédaction
**terminée** ; la mise à disposition dans un chapitre est `chapter_worksheets.published_at`.

Ailleurs : **écrire** une fiche (démarche, conventions, pièges de notation) →
[pratiques/fiches-exercices.md](../pratiques/fiches-exercices.md) ; la **notation** et le Typst de
chaque bloc (`courbe`, `figure`, tableaux de variation…) → [ubumark.md](ubumark.md) ; les modèles
de question (dont tirent les fiches d'automatismes) → [questions.md](questions.md) ; tables et
policies → [base-de-donnees.md](base-de-donnees.md) § Fiches, colonnes →
[base-de-donnees-tables.md](base-de-donnees-tables.md).

_Vérifié le 2026-12-19._

## Carte du code

### `src/lib/worksheets/` — règles propres aux fiches

- `src/lib/worksheets/worksheet-header.ts` — **Le type décide de l'en-tête** ([ADR 0030](../adr/0030-type-de-fiche-decide-la-forme.md)) : `worksheetHeader(type, options)` dit ce que l'en-tête imprime (nom, classe, date à remplir, date de rendu, points, calculatrice, durée, cadres) ; `TYPE_OPTION_KEYS` (options proposées par type), `configForType`. Lue par le PDF du prof et celui de l'élève.
- `src/lib/worksheets/worksheet-title.ts` — **Titre d'une fiche** ([ADR 0041](../adr/0041-categorie-et-notions-d-une-fiche.md)) : `WORKSHEET_CATEGORIES`, `CATEGORY_LABELS` (fr, en), `notionLabel` (majuscule en tête : une sous-notion « loi géométrique » s'imprime « Loi géométrique »), `composedTitle` (texte écrit dans `worksheets.title` sans titre libre : « Suites · Entraînement technique » ; plusieurs notions pour toute fiche depuis l'amendement du 2026-11-19), `printedTitle` (ce que le PDF imprime : `main` en grand, `notions` en moyen dessous quand le titre est la branche commune de deux notions ou plus, `sub` en petit dessous, `footer` au bas de page, `flat` le titre complet sur une ligne).
- `src/lib/worksheets/exercise-numbering.ts` — **La** règle du numéro affiché : `groupExercisesForDisplay`, `orderExercisesForDisplay`, `displayNumberOf`, `exerciseAtDisplayNumber`. Utilisée par la page élève, le générateur PDF et le serveur.
- `src/lib/worksheets/student-worksheet-typst.ts` — `generateStudentWorksheetTypst` : le PDF **élève** (et l'aperçu « vue élève » du prof), par `WorksheetGenerator` et le gabarit du style de la fiche (lot 4b).
- `src/lib/worksheets/batch-students.ts` — **Élèves de l'onglet « Lot »** de `PdfPreview` : `fetchBatchStudents` lit, pour chaque affectation de la fiche, `GET /api/worksheets/assignments/[id]/students` (membres actifs des classes visées et élèves visés nommément ; prof créateur et admin seulement ; membres d'une classe illisibles → 500, jamais une liste amputée), sans doublon, triés par `sortCopyRecipients` ; une affectation illisible est comptée (`failedAssignments`, message au prof). La page de la fiche les relit à chaque ouverture de l'onglet PDF ; fiche sans affectation : « Aucun élève disponible ».
- `src/lib/worksheets/student-copies.ts` — **Copies par élève, nom pré-imprimé** (ADR 0030, lot 5) : `sortCopyRecipients` (tri français, nom puis prénom, sans doublon), `fetchStudentCopyViews` (copie de chaque élève par l'aperçu, une seule demande si l'affectation est commune), `studentCopyTypst` (le PDF de l'élève, son nom et sa classe en plus), `assembleStudentCopies` (un document, voir § La copie d'un élève).
- `src/lib/worksheets/document/` — Le **document d'une fiche** ([ADR 0028](../adr/0028-pdf-de-fiche-un-generateur-des-styles-et-des-formes.md), lot 1) : `WorksheetDocument` (`types.ts`), rempli par `documentFromTeacherCopy` (copie du prof) ou `documentFromStudentView` (vue élève, correction non visible → `correction: null`) ; ordre et numéros (`numbering.ts`) ; **rendu d'exercice unique** `renderExercises` (`render-exercise.ts`) ; cadres de réponse (`answer-frames.ts`, lignes réglées : `answer-frame-lines.ts`) ; `MATH_LIMITS_SETUP`.
- `src/lib/worksheets/serie-automatismes.ts` — `buildSerie` : une **série figée** d'instances de modèles de question devient un exercice ordinaire ([ADR 0011](../adr/0011-fiche-d-automatismes-figee-par-graine.md)). Toute anomalie lève une exception. Consigne d'exercice du modèle (`exerciseInstruction`) : écrite une fois, en paragraphe au-dessus de chaque groupe de questions consécutives qui la partagent (même texte), aux mêmes places au corrigé ; la liste reprend ensuite à son numéro (« 3. », lu par l'écran et le PDF), et une question sans consigne coupe le groupe. Les formules maison sont figées avec les fonctions du modèle et le sens de `AB` de l'instance ; un modèle « Espaces dès 4 chiffres » reçoit ses espaces fines dans les formules (`withDigitGrouping`). Case choix : sa liste a) b) à la place du bloc ` ```choix ` (forme par défaut des QCM depuis le 2026-12-17, décision de David : une case à cocher `☐ …` par choix, la bonne `☑ **…**` au corrigé, sans ligne « Réponse » ; l'ancienne forme a) b) reste l'option `choix: 'lettres'` de `buildSerie` ; le PDF dessine une vraie case de 0,85 em à la place de ☐ / ☑, `escapeTypst`) ; un choix qui est un bloc (` ```horloge `, ` ```collection `, ` ```monnaie `) garde sa lettre seule sur sa ligne, et une horloge ou une collection sans `taille:` y est réduite à 3 cm, des pièces et billets à 10 cm (`withChoiceClockSize`, `withChoiceCollectionSize`, `withChoiceMonnaieSize`). Les choix suivent l'ordre affiché ; au corrigé, `Réponse : **b)** …` sous la liste, et le bloc compte pour une case. Tableau de signes à compléter (` ```variation ` à `?`) : une case par cellule cachée ; énoncé = bloc sans `case:` (cellules vides au PDF, marque cachée = trait nu), corrigé = bloc révélé (`revealVariationBody` : tableau rempli). Droite à tracer (` ```courbe ` à `tracer:`) : une case ; énoncé = repère vide (lignes `tracer:` et `case:` retirées), corrigé = la droite dessinée en vert (`f(x) = …` : membre de droite d'une équation réduite tel qu'écrit, sinon tiré de `ax + by + c = 0`, 12 chiffres significatifs) ; droite verticale, vecteur à tracer et courbe à tracer point par point (`tracer: courbe`, outil 60 : la courbe et ses nœuds d'abscisse entière) : le bloc dessine lui-même sa réponse (`solution: oui`, V108) ; escalier à construire (` ```courbe `, `construire N`) : de même, une case par terme, repère sans escalier à l'énoncé et escalier vert au corrigé. Refusés : droite ou vecteur masqués, repère en retrait ou cité. Horloge à régler (` ```horloge ` à `placer:`, une case) et barres à construire (` ```barres ` à `placer:`, une case par barre, plus une pour l'échelle à choisir) : énoncé = bloc sans `case:` (cadran sans aiguilles, axe sans ces barres), corrigé = bloc sans `case:` avec `solution: oui` (aiguilles, barres en vert ; échelle à choisir : l'axe juste) — `horlogesARegler`, `barresAConstruire` (V109) ; refusés : bloc en retrait, cité ou sans fin. Points à placer (` ```courbe ` ou ` ```line ` à `placer:`) : une case par point ; énoncé = bloc sans `placer:` ni `case:` (repère ou droite seuls), corrigé = les points attendus ajoutés aux `points:` du repère (`pointsDuRepere`), ou ligne `points: A=… vert` de la droite graduée (`droitesAPlacer` ; le parseur refuse `points:` avec `placer:`) ; un point sans nom prend la première lettre libre (au corrigé, le point de `placer: 13/10` s'appelle donc « A », nom que l'énoncé ne donne pas). Intervalle à représenter (` ```line ` à `representer:`, outil 24) : une case ; énoncé = la droite seule, corrigé = `representer: [-1, 3[` devenu `segments: [-1, 3[ vert` (crochets, demi-droite vers l'infini comprise). Point à placer sur le cercle trigonométrique (` ```trig ` à `placer:`, `cerclesAPlacer`) : une case par point ; énoncé = le cercle gradué sans `case:`, corrigé = `solution: oui` (points justes en vert). Vecteur à tracer dans un solide (` ```solide ` à `tracer:`, `solidesATracer`) : une case ; énoncé = le solide sans `case:`, corrigé = `solution: oui` (flèche juste en vert). Refusés : droite à graduer (`graduer:`), intervalle ou angle masqué, bloc en retrait ou cité (même une droite graduée dans un item de liste, que le parseur lit pourtant : aucun modèle ne l'écrit ainsi, le générateur refusant déjà un geste hors du premier niveau). Boîte à moustaches à construire (` ```boite-a-moustaches ` à `placer:`) : cinq cases par boîte à construire ; énoncé = bloc sans `case:`, `placer:` gardée (le PDF ne dessine que l'axe et le nom de la boîte), corrigé = bloc sans `placer:` (toutes les boîtes dessinées). Éléments à associer (` ```associer `, déjà sans liens) : une case par élément ; énoncé = bloc sans `case:` (deux colonnes à relier), corrigé = à la place du bloc la liste `- élément → bonne étiquette` (`associersAFiger`) ; refusés : bloc en retrait ou cité, illisible. Texte à trous (` ```trous `, déjà aux trous vides) : une case par trou ; énoncé = bloc sans `case:` (réserve encadrée, trous numérotés), corrigé = à la place du bloc la ligne `1 → étiquette ; 2 → étiquette` (`trousAFiger`) ; mêmes refus. Étiquettes à ranger (` ```ranger `, déjà mélangées, `rangersAFiger`, outil 24) : une case par étiquette ; démonstration (`signe: aucun`) : énoncé = à la place du bloc les étapes repérées par une lettre (`- **B.** …`) et `Ordre : …… → ……` (l'élève n'écrit que les lettres), corrigé = `Ordre : B → A → C` puis la démonstration dans l'ordre, numérotée, chaque étape avec sa lettre ; croissant ou décroissant : énoncé = bloc sans `case:` (étiquettes et places au PDF), corrigé = la suite rangée (`$2$ < $5$ < $9$`) ; refusés : bloc en retrait, cité ou sans fin, illisible, place dont la réponse attendue ne désigne aucune étiquette. Gestes d'école et de collège (outil 112, `blocsRemplaces` : le corrigé remplace le bloc entier) : opération posée (` ```operation `, `operationsAPoser`) — une case, deux pour une division euclidienne ; énoncé = bloc sans `case:` (carreaux du résultat vides ; nombres à placer, outil 119 : le calcul en ligne au-dessus d'un quadrillage vide), corrigé = `cases: aucune` (opération toute écrite, ligne `placer:` retirée) ; figure à colorier (` ```partage ` à `colorier:`, `partagesAColorier`) — une case ; énoncé = figure vide, corrigé = `colorier: 3/4` devenu `gris: N` ; collection et somme à construire (` ```collection `, ` ```monnaie ` à `construire:`, `collectionsAConstruire`, `monnaiesAConstruire`) — une case ; énoncé = réserve et plan vide, corrigé = « Une réponse possible : » puis un bloc d'affichage de la réponse au moins d'objets (`solutionBuild` : 34 → `dizaines: 3`, `unités: 4` ; 3,45 € → `pièces: 2 1 20c 20c 5c`, avec les seules coupures de `réserve:`) ; assemblage de cubes et patron à geste (` ```cubes ` à `dessiner:`/`retrouver:`, ` ```patron ` à `designer:`/`completer:`, `cubesAConstruire`, `patronsAConstruire`) — une case ; énoncé = bloc sans `case:`, corrigé = `solution: oui` ; figure à compléter (` ```figure-a-completer `, `figuresACompleter`, PR 2) — une case ; énoncé = la figure de départ sans `case:`, avec `vraie-grandeur: oui` (1 unité = 1 cm si elle tient, décision A), corrigé = `solution: oui` en plus (la construction attendue en vert, « une construction possible », décision B), réglages dans l'en-tête avant `---` ; figure de travail (` ```figure-de-travail `, `figuresDeTravail`) — une case, jamais notée ; imprimée seule, en vraie grandeur, à l'énoncé comme au corrigé. Refusés : bloc en retrait, cité ou sans fin, illisible ; région à colorier et codes à poser (corrigé non dessiné). Autres gestes figés : robot à produire (` ```robot ` à `produire: oui` : quadrillage et 15 cases vides à l'énoncé, « Un code juste : … » au corrigé) ou à exécuter (`executer:` devient `arrivée:`, « Code : …, le robot s'arrête sur la case verte »), labyrinthe à parcourir (` ```labyrinthe ` à `parcourir: oui` : grille à l'énoncé, `solution: oui` et « Sortie N : … » au corrigé), et les blocs dont le corrigé ajoute `solution: oui` — grille yohaku, formules de tableur (une case par cellule), échiquier à construire, motif à continuer, schéma en barres à compléter (une case par nombre caché). Refusés dans tous les cas : question à programme (tortue, calcul, Python), correction générée (mode B), deux questions identiques dans la série (« changer une graine »). Mesure des refus sur les modèles publiés de la base locale : `pnpm tsx scripts/series/mesurer-refus.ts <sortie.json>` (le 2026-12-01, après la PR 2 : 23 refus sur 2 676 — questions à programme, mode B ; chiffre non vérifié le 2026-12-08, la mesure demande la base locale remplie). Conversion des formules (`addImplicitMultiplicationSpaces`) : `\widehat{AOy}` → `hat(A O y)` (une majuscule devant « majuscule + minuscule » est un facteur à part). Expression nommée (`$$<<expr:NOM>>…$$`, modèles de calcul littéral sans case écrite) : comme à l'écran (`augmentASTForExpressions`), « = case » ajouté après l'expression (`answerFormat` de l'instance), sauf si elle porte déjà ses cases ; énoncé « (x+3)² = …… », corrigé « = **x² + 6x + 9** ».
- `src/lib/worksheets/exercise-anchor.ts` — Ancre d'un exercice de fiche (`#exercice-<worksheet_exercises.id>`, jamais le numéro) : `exerciseAnchorId`, `exerciseAnchorHash`, `worksheetExerciseIdFromHash`, `scrollToAnchoredExercise`. Notifications de signalement, fiche de l'élève, aperçu « vue élève ».
- `src/lib/worksheets/worksheet-tracks.ts` — **Déclinaisons côté éditeur** (ADR 0050, PR 2b-2), module pur : types `WorksheetTracksView` (déclinaisons, exclusions, numéros par déclinaison), `trackDisplayName` (« Principale »), `hasNamedTracks` (carte, pastilles et menu du PDF seulement avec une déclinaison nommée), `lineTrackIds` et `lineTrackBadge` (« Toutes » / « Réservé à : … »), `editorLineLabel` (numéro de la liste de l'éditeur : celui de la principale, sinon de la première déclinaison qui contient l'exercice), `linesOfTrack` et `sectionsOfTrack` (le PDF d'une déclinaison : ses lignes avec leur numéro, ses sections, une section vide gardée).
- `src/lib/worksheets/exercise-edit-link.ts` — `exerciseEditHref`, `worksheetReturnHref` : aller-retour fiche ↔ exercice par `?fiche=<uuid>` (Zod : UUID seulement).
- `src/lib/worksheets/student-copy.ts`, `src/lib/worksheets/worksheet-copy.ts` — **La copie d'un élève** (ADR 0023) : `resolveCopyExercise` (version d'après le niveau de guidage, valeurs d'après la graine), `buildWorksheetCopy` (la copie entière, recalculée, pour tous les chemins), `copyExerciseOrder` (ordre mélangé). Voir § La copie d'un élève.
- `src/lib/worksheets/worksheet-outline.ts` — Plan de l'éditeur : zones, et ce qu'une dépose enregistre (voir « Édition : une seule liste »).
- `src/lib/worksheets/assignment-version.ts`, `src/lib/worksheets/assignment-track.ts`, `src/lib/worksheets/line-version.ts`, `src/lib/worksheets/worksheet-version-url.ts` — Modules purs des versions et déclinaisons côté écran : menus et pastilles de l'affectation (version prête, déclinaison), version d'un exercice dans une ligne de fiche, `?version=<id>` des routes d'écriture de l'éditeur (`worksheetApiUrl`).
- `src/lib/worksheets/pdf-file-name.ts` — `sanitizeForFileName`, `worksheetPdfFileName`, `uniqueFileName` : un seul filtre pour les noms des PDF et ZIP.

### `src/lib/typst/` — de la fiche au PDF

- `src/lib/typst/index.ts` — Baril public (compilateur, service, générateurs, gabarits, ré-export du transpileur ubumark).
- `src/lib/typst/compiler/typst-compiler.ts` — Singleton du compilateur : charge `all-in-one-lite.bundle.js` de typst.ts, **servi par Chiphre** (`/typst/<version>/`, écart D59), avec les deux WASM et les polices par défaut de Typst (`defaultFontsProvider`, `static/typst/fonts/v0.13.1/`). `getTypstCompiler`, `compileToPdf`, `compileToSvg`.
- `src/lib/typst/compiler/typst-assets.ts` — Adresses de ces fichiers et **version épinglée** `TYPST_VERSION = '0.6.1-rc5'`. Le plugin Vite `scripts/typst-assets/plugin.ts` sert le bundle et les WASM depuis `node_modules` (serveur de dev) et les copie dans le build ; il refuse de démarrer si un paquet `@myriaddreamin/*` installé a une autre version. `vercel.json` fait garder `/typst/` un an (adresses versionnées : monter la version change l'adresse).
- `src/lib/typst/service/typst-service.ts` — `TypstService` / `getTypstService` : file à priorités (`PRIORITY` : `BATCH` < `NORMAL` < `PREVIEW` < `URGENT`), cache, délai maximal, état pour l'UI.
- `src/lib/typst/cache/typst-cache.ts` — `TypstCache` (LRU + TTL) du service.
- `src/lib/typst/generators/worksheet-generator.ts` — `WorksheetGenerator` (classe) : tous les PDF de fiche, prof et élève, depuis `WorksheetRow` + `InstanceData` ou un document déjà construit (`document`), avec le gabarit du style. Fonction héritée `generateWorksheetTypst` (marquée `@deprecated`, mais c'est elle qu'appellent les écrans).
- `src/lib/typst/generators/base-generator.ts` — `BaseTypstGenerator` : contexte (mode, nom d'élève, classe), config.
- `src/lib/typst/generators/notebook-generator.ts`, `src/lib/typst/notebook-pdf.ts` — Même chaîne pour les **carnets** Python (`generateNotebookPdf`) — hors fiches, voir [python/](python/).
- `src/lib/typst/templates/default-templates.ts` — 13 gabarits intégrés (ids `DEFAULT_TEMPLATE_IDS`), formes du style « Fiche élève » (`STUDENT_STYLE_FORMS`, `STUDENT_STYLE_COMMON`, et `STUDENT_LANDSCAPE_STYLE_COMMON` pour sa version paysage), `renderTemplate`.
- `src/lib/typst/templates/styles.ts` — Styles (`BUILT_IN_STYLES`, `BUILT_IN_STYLE_OPTIONS`, `DEFAULT_STYLE_ID`, `isBuiltInStyle`), style retenu (`styleIdOf`) et `resolveTemplate` : le gabarit d'une forme dans le style de la fiche.
- `src/lib/typst/text-size.ts` — **Taille du texte** (accessibilité) : `TEXT_SIZES` (`normal`, `large`, `x_large`), `TEXT_SIZE_OPTIONS` (menu), `textSizeOf` (inconnue → normale), `withTextSize` (gabarit transformé, voir « Taille du texte »).
- `src/lib/typst/easy-reading.ts` — **Lecture facilitée** (accessibilité, élèves dys) : `EASY_READING_FONT_FILES` (Luciole, Luciole Math), `EASY_READING_RULES`, `withEasyReading`, `hasEasyReading`, `withoutEasyReading` (voir « Lecture facilitée »).
- `src/lib/typst/labels.ts` — Habillage traduit : `documentLabels(locale)`, `labelPlaceholders(locale)`.
- `src/lib/typst/worksheet-palette.ts` — Charte commune prof / élève : `BADGE_FILL`, `SECTION_COLOR`, `exerciseBadge`.
- `src/lib/typst/image-loader.ts` — Le WASM ne lit pas d'URL : `fetchExternalImages`, `urlToVirtualPath` (→ `/virtual/images/…`, posé par `mapShadow`), conversion **WebP → PNG** par canvas. **Image introuvable** : cadre « Image indisponible » à sa place, au format de son chemin virtuel (`placeholderUrlFor` → `static/images/pdf/image-indisponible.{png,jpg,gif,svg}`, Typst décode d'après l'extension) — le PDF sort quand même (sans cela, une seule image manquante ferait échouer tout le PDF). Test : `typst/__tests__/image-indisponible.test.ts`.
- `src/lib/typst/pdf-generator.ts` — `generatePdfFromTypst`, `generateAndDownloadPdf` : images suivies → chargées → compilées via le service → téléchargement.
- `src/lib/typst/utils/typst-utils.ts` — `formatNumber`, `toRoman`, `formatDateFR`, `getTypeLabel`.

Le Markdown → Typst lui-même vit dans ubumark : `src/lib/ubumark/generators/typst-generator.ts`
(`generateTypst`, `escapeTypst`, `clearTrackedExternalImages` / `getTrackedExternalImages`) et
`src/lib/ubumark/generators/figure-typst-setup.ts` → [ubumark.md](ubumark.md) § Le pipeline.

### Serveur — `src/lib/server/worksheets/` et validation

- `src/lib/server/worksheets/assignment-access.ts` — `resolveAssignmentAccess` : RPC `can_access_assignment`, puis `can_read_assignment` (relecture d'un ancien membre).
- `src/lib/server/worksheets/assignment-classes.ts` — `fetchAssignmentClasses`, `fetchClassesByAssignment`, `formatClassNames` (jonction `worksheet_assignment_classes`).
- `src/lib/server/worksheets/correction-release.ts` — Libération de la correction : `canAccessCorrections`, `releaseCorrections` (relit la ligne écrite : zéro ligne = refus de la RLS → échec), `revokeCorrections`, `updateCorrectionSettings`, `getCorrectionReleaseStatus`.
- `src/lib/server/worksheets/correction-visibility.ts` — `isCorrectionVisible`, `getCorrectionVisibilityMap`, `getCorrectionContext` (cascade, voir plus bas). Ne vérifie **pas** l'autorisation : à l'appelant.
- `src/lib/server/worksheets/line-contents.ts` — `fetchLineContents`, `withLineContents` : le contenu (énoncé **et** correction) des lignes d'une fiche, lu avec le client service pour un élève ou un visiteur. À n'appeler qu'avec des lignes déjà obtenues sous les droits de la personne ; contenu manquant = erreur, jamais une fiche vide. L'appelant n'envoie la correction que si `correction-visibility.ts` l'autorise. `withLineCapitalPairs` : ajoute à chaque exercice le sens de `AB` (`capital_pairs`) d'après ses thèmes, pour une fiche rendue par la base sans eux (lien du cahier ou du cours, sujet d'évaluation passée ouvert par un élève) ; le sens seul part, jamais les thèmes.
- `src/lib/server/worksheets/shared-worksheet.ts` — `forVisitor` : la fiche d'un lien sans compte (cahier, cours) réduite à l'énoncé **rempli** : ni correction, ni formules des valeurs tirées (L237), ni indices, ni autres versions, sauf sujet d'évaluation passée (`correction_visible`), transmis entier. Le serveur calcule la copie du visiteur (niveau guidé, langue de la fiche) ; elle est la même que celle du prof hors affectation. Les cadres de réponse, mesurés sur la correction, sont résolus ici et partent dans `answer_frame_lines`.
- `src/lib/server/worksheets/display-number.ts` — `fetchCopyNumbering` : le numéro d'un exercice dans la copie de chaque élève (ordre mélangé compris, `copyDisplayNumbers`), pour les signalements ; `resolveExercisesAtDisplayNumbers` (`[[worksheet:…#3]]`).
- `src/lib/server/worksheets/assignment-target.ts` — **Ce que vise une distribution** (ADR 0054, points 4-5) : une classe **ou** des élèves choisis. `targetError` (validation précoce du PATCH), `isClassOrStudentsViolation` / `isOneClassViolation` (codes de la base `DG001` et index unique `worksheet_assignment_classes_une_classe`) et leurs messages. Lus par le POST et le PATCH des affectations et les deux routes d'ajout d'élèves (`…/students`, 400 sur une distribution à une classe).
- `src/lib/server/worksheets/assignment-recipients.ts` — `isStudentOfAssignment` : l'élève est-il destinataire (nommé ou membre actif d'une classe visée) ? Aperçu « vue élève » et corrigé d'après la copie d'un élève.
- `src/lib/server/worksheets/worksheet-classification.ts` — Catégorie, notions, titre (ADR 0041), client de l'appelant : `loadWorksheetClassifications` (notions nommées, ordre d'impression, sous la RLS de la fiche) ; `prepareClassification` (nœud = notion ou sous-notion, sans doublon, titre composé relu des noms en base ; refus = message 400, rien d'écrit) ; `applyClassification` (fonction SQL `save_worksheet_classification`, droits de l'appelant : notions retirées, PUIS fiche mise à jour, PUIS notions écrites, en UNE transaction — une coupure ne laisse plus une fiche sans ses notions, L86 ; chaque écriture vérifiée en base, un refus annule tout ; rend la fiche enregistrée).
- `src/lib/server/worksheets/citations.ts` — `fetchWorksheetCitations` : où la fiche est citée (cahier de texte, chapitres).
- `src/lib/server/worksheets/worksheet-styles.ts` — Styles d'une fiche (lot 3b), client du prof : `listWorksheetStyles` (menu « Style »), `loadStyleTemplate` (fiche d'un style du prof) ; gabarit et style liés (D10) : `insertTemplateWithStyle`, `syncTemplateStyle`, `countWorksheetsUsingTemplate`, `deleteTemplateWithStyle`.
- `src/lib/server/worksheets/print-settings.ts` — Réglages d'impression d'un élève (`student_print_settings` : taille du texte, lecture facilitée), client de l'appelant : `loadPrintSettings`, `loadPrintSettingsMany` (par paquets de 200 ; lecture en échec → par défaut, jamais une erreur), `savePrintSettings` (un réglage absent n'est pas réécrit ; relit la ligne écrite : zéro ligne = refus de la RLS → faux) ; `loadTextSize`, `loadTextSizes`, `saveTextSize` passent par elles.
- `src/lib/server/worksheets/worksheet-tracks.ts` — **Déclinaisons d'une fiche** (ADR 0050, PR 2b-2), client de l'appelant : `listWorksheetTracks` (principale d'abord, affectations nommées par déclinaison, exclusions et numéros d'une version, lus par `worksheet_track_line_labels`), `createWorksheetTrack`, `renameWorksheetTrack` (jamais la principale), `deleteWorksheetTrack` (refus nommant les affectations qui la désignent), `setLineTracks` (les déclinaisons cochées d'un exercice : exclusions retirées d'abord, puis posées — un refus en cours laisse l'exercice dans plus de déclinaisons, jamais moins) ; les codes de la base deviennent des refus lisibles (`trackRefusalMessage`) ; `isHeadNotMainError` et `HEAD_NOT_MAIN_MESSAGE` traduisent `VF013` (« + » en tête) dans toutes les routes qui déplacent ou retirent un exercice ou une section. Validation : `src/lib/server/validation/worksheet-tracks.ts` (nom de 1 à 60 caractères, au moins une déclinaison cochée).
- `src/lib/server/validation/worksheets.ts` — Zod des routes : `createWorksheetSchema`, `worksheetConfigSchema`, `createWorksheetExerciseSchema`, `reorderExercisesSchema`, `updateCorrectionSettingsSchema`…
- `src/lib/types/worksheets.ts` — Types de lignes et JSONB (`WorksheetConfig`, `VariantConfig`, `ResolvedExercise`, `InstanceData`), gardes `asWorksheetConfig`, `asInstanceData`, `toWorksheetRow`, langue `worksheetLocale`, `localizedText`.

### Routes

- Professeur : `src/routes/(protected)/dashboard/teacher/contenu/worksheets/` — liste, `new/`,
  `[id]/` (édition + `PdfPreview`), `templates/` (gabarits perso), `[id]/assignments/[assignmentId]/`
  (`preview/` vue élève, `copies/` une copie par élève à son nom, `progress/`, `reports/`
  signalements).
- Élève : `src/routes/(protected)/dashboard/student/worksheets/` (liste, `[assignmentId]/`). L'écran d'une fiche (`StudentWorksheetScreen.svelte`) et le calcul de ses exercices (`server/worksheets/student-sheet-content.ts`) servent aussi à l'aperçu d'un modèle de chapitre (`server/worksheets/preview-worksheet.ts` : sans affectation, guidage par défaut, sans date ni correction ; rien n'est enregistré). La liste
  s'ouvre depuis « Mon travail » (« Toutes mes fiches ») et y revient par « Retour à Mon travail ».
- Résolution de références, sans page propre (elles redirigent) : `exercice/[id]/` côté prof et côté
  élève (lien `[[worksheet_exercise:<id>|…]]`, identifiant de la jonction `worksheet_exercises`) et
  `fiche/[id]/` côté élève, qui trouvent la fiche, puis, pour l'élève, la distribution qui le concerne
  — faute de distribution, renvoi vers `cahier-texte/fiche/[id]/` (sujet d'évaluation passée, lu
  avec sa correction ; sinon « pas encore distribuée »,
  [cours-et-chapitres § Séance](cours-et-chapitres.md)).
- Public sans compte : `src/routes/(public)/cahier/[token]/fiche/[id]/` — une fiche **citée** dans
  une séance visible du cahier partagé (`resolveWorksheetByShareToken`, `security definer`) ; même
  404 pour tout refus, sujet d'évaluation encore caché compris ; avec sa correction pour un sujet
  passé (`correction_visible`).
- API : `src/routes/api/worksheets/` (CRUD, `sections/`, `exercises/`, `duplicate/`,
  `[id]/tracks/` et `[id]/tracks/[trackId]/` : déclinaisons, GET / POST / PATCH / DELETE ;
  `[id]/exercises/[exerciseId]/tracks/` : les déclinaisons d'un exercice, PUT ;
  `exercise-number/[number]/`, `assignments/`, `templates/`, `versions/`, `reports/`,
  `print-settings/` : taille du texte et lecture facilitée d'un élève, GET / PUT),
  `src/routes/api/student/worksheets/` (vue résolue, signalements). Une fiche s'attache à un
  chapitre par l'action `linkWorksheet` de la page du chapitre.

### Composants

`src/lib/components/worksheets/` : `PdfPreview.svelte` (aperçu, téléchargement, lot ZIP),
`PdfSvgView.svelte` (la vue SVG d'un PDF compilé, partagée par `PdfPreview` et les copies par élève),
`CorrectionManager.svelte` (libération par affectation),
`ExerciseList.svelte` (le plan de la fiche en édition, voir ci-dessous), `MetadataCards.svelte` (config, dont la langue),
`WorksheetTracksCard.svelte` (la carte « Déclinaisons » sous la barre des versions, voir ci-dessous),
`LineTracksControl.svelte` (la pastille d'un exercice et ses cases),
`WorksheetTypeOptions.svelte` (options du type choisi, à la création et sur la fiche, ADR 0030),
`WorksheetAssignmentForm.svelte`, `UntranslatedExercisesNotice.svelte`, `OffProgrammeNotice.svelte` (évaluation écrite seulement : nomme ses exercices hors programme, sans bloquer), `StyleSelector.svelte` (style à la création),
`WorksheetNotionsEditor.svelte` (notions de la fiche : la liste, une notion choisie au sélecteur en cascade puis « Ajouter la notion », un bouton pour retirer chacune) ; sous les notions d'une fiche anglaise au titre composé, `MetadataCards` signale les noms sans anglais (« Sans nom anglais : Loi géométrique — la version anglaise n'imprimera pas les notions »), `TypstEditor.svelte` ; côté élève `src/lib/components/student/worksheets/WorksheetHeader.svelte`
(bouton PDF ; en tête, « Quitter » vers la liste des fiches, ou « Retour aux fiches » quand la fiche
est en consultation seule, `read_only` — [composants-ui.md § BackLink](../pratiques/composants-ui.md#backlink--bouton-retour-obligatoire)).

`ExerciseSelector.svelte` (choisir les exercices d'une fiche, `GET /api/exercises` ; « Paramétrable » sur un exercice à valeurs tirées, `isParameterized`) et son aperçu
`ExercisePreview.svelte` montrent le **niveau calculé** de chaque exercice et « possible aussi
en… » (`displayedGrades`, ADR 0058 ; détail dans [exercices.md](exercices.md)). Ses
filtres sont ceux de la bibliothèque (`ExerciseFiltersPanel`, dont « Pas encore donné à » une classe,
qui cache ce qu'elle a déjà eu), gardés dans l'adresse de la fiche ;
leurs listes viennent du chargement de la page (`filterOptions`), dont l'arbre sert aussi aux notions.

_Vérifié le 2026-12-21._

## Le modèle d'une fiche

```
worksheets (type, status, config jsonb, translations, style_id, school_id,
 │           category, custom_title)                  ← ADR 0041
 ├── worksheet_classifications (node_id → classification_nodes, position)  ← notions, ADR 0041
 ├── worksheet_sections (title, instructions, position, translations)
 │   (ADR 0050 : sections et lignes appartiennent à une version, `worksheet_versions`, et portent
 │    une référence fixe `line_id` ; l'affectation désigne sa version, l'éditeur montre celle de
 │    `?version=` (sinon la dernière), le cahier de textes et les liens de partage la dernière prête :
 │    `server/worksheets/worksheet-version.ts` ; total fixé à la main sur la version ; déclinaisons,
 │    `worksheet_tracks` : une ligne est dans toutes sauf celles d'où elle est exclue, l'affectation
 │    désigne la sienne, la principale par défaut, `server/worksheets/worksheet-track.ts`)
 ├── worksheet_exercises (exercise_id → exercises, exercise_version_id → exercise_versions
 │                        (ADR 0044 : la version que la fiche utilise), section_id?, position, points,
 │                        custom_instructions, variation_index?, variant_mode/config (plus lus),
 │                        correction_visible, is_essential, translations)
 ├── worksheet_templates (template_content Typst, placeholders, style_id, form)   ← via le style
 ├── worksheet_styles (name, description, owner_id vide = Chiphre, common_typst) ← via style_id
 ├── worksheet_assignments (status, available_from, closes_at, show_corrections,
 │    │                     correction_release_mode / _at, individualized, guidance_level)
 │    ├── worksheet_assignment_classes (class_id)        ← une ligne par classe
 │    ├── worksheet_assignment_students (student_id)     ← élève désigné, sans condition de classe
 │    └── worksheet_assignment_exercise_settings (show_correction par exercice)
 ├── worksheet_instances (… instance_data jsonb) ← vide, sans écrivain (ADR 0023 : copie recalculée)
 └── worksheet_error_reports (signalement d'un élève sur un exercice → gidouille si validé)
```

- **Types** ([ADR 0030](../adr/0030-type-de-fiche-decide-la-forme.md)) : `worksheet` « Fiche
  d'exercices », `assessment` « Évaluation écrite », `homework` « Devoir maison », `exam` « Examen
  blanc » (`WORKSHEET_TYPES` ; anglais : Worksheet, Written test, Homework, Mock exam). `quiz` est
  retiré du code et refusé par Zod (la contrainte CHECK de la base l'accepte encore ; aucune
  ligne). Statut `draft` / `published` / `archived` (garde des libellés :
  `src/lib/utils/__tests__/type-de-fiche-controle.test.ts`).
- **Catégorie, notions, titre** ([ADR 0041](../adr/0041-categorie-et-notions-d-une-fiche.md)) :
  `category` (fiche d'exercices seulement : Entraînement technique, Applications, Grands
  classiques, Automatismes, Révisions, Pour aller plus loin), notions de l'arbre (`worksheet_classifications`, notion ou sous-notion, autant qu'on
  veut pour toute fiche depuis le 2026-11-19), `custom_title`. L'éditeur
  (`MetadataCards`) les règle et envoie `category`, `custom_title`, `notions` (identifiants, dans
  l'ordre) à `PUT /api/worksheets/[id]`, qui passe par `worksheet-classification.ts` : sans titre
  libre, `title` est réécrit avec le titre composé à chaque enregistrement (il suit une notion
  renommée) ; changer de type efface la catégorie ; refus (notion en double, nœud qui n'est pas
  une notion, ni notion ni catégorie sans titre libre) → 400 avec la raison. Tests :
  `worksheet-title.test.ts`, `WorksheetNotionsEditor.svelte.test.ts`,
  `tests/integration/enregistrer-categorie-notions-fiche.test.ts`.
- **Config** (`WorksheetConfig`, JSONB validé par `worksheetConfigSchema`) : `language`,
  `shuffle_exercises` et les **options du type** (`TYPE_OPTION_KEYS`) : fiche d'exercices →
  `show_student_name` ; évaluation écrite → `show_points`, `calculator` (`allowed` | `forbidden`),
  `answers_on_sheet` ; devoir maison → `due_date` (`AAAA-MM-JJ`, `isIsoDate`) ; examen blanc →
  `calculator`, `answers_on_sheet`. Avec `answers_on_sheet` : `answer_frames` (`question` par
  défaut | `exercise`, `ANSWER_FRAME_MODES`), placement des cadres de réponse ; gardé par
  `configForType` avec « réponses sur le sujet ». Absente = non (calculatrice absente : rien d'imprimé). Les
  anciennes clés d'affichage (`show_title`, `show_date`, `show_class`, `numbering_style`,
  `page_layout`, `font_size`, `margins`, `correction_detail`, et `shuffle_within_sections`, case retirée) restent acceptées par Zod pour ne pas
  être effacées au prochain envoi, mais **plus aucun code ne les lit** ; les retirer des données
  est une étape à part, avec l'accord de David.
- **Numéro affiché** ≠ `worksheet_exercises.position` : `position` redémarre à 1 dans chaque
  section ; le numéro est un ordinal continu calculé par `exercise-numbering.ts`. Dans une
  affectation, c'est le numéro de sa **déclinaison** (ADR 0050 point 10) : calculé en base,
  lu par `server/worksheets/track-labels.ts` (`fetchTrackLabels` pour le prof,
  `fetchStudentTrackLabels` pour l'élève), qui rend aussi les lignes de la déclinaison ; posé sur
  chaque ligne (`display_label`, « 3 », « 3+ », trous) et repris tel quel par
  `groupExercisesForDisplay` (`label`) et le PDF (`placeExercises`). Copie mélangée : aucun
  `display_label`, numérotation continue (Q18). Toute route qui montre une affectation (API élève,
  aperçu et copies, corrigé, progression, corrections visibles, numéros des signalements) ne garde
  que les lignes de sa déclinaison ; l'élève dans deux affectations de la même version ne voit sur
  chaque copie que celles de l'affectation ouverte. Liens `[[exos:fiche#N]]`, couverture du
  programme et `exercise-number/[N]` : numéros de la principale (Q21), un « 3+ » ne se cite pas.
- **Édition : une seule liste** (`ExerciseList.svelte`, 2026-10-16) — la fiche telle qu'imprimée :
  toutes les sections dans leur ordre, **vides comprises** (on y dépose), chacune avec titre,
  instructions et nombre de corvées, puis « Sans section », toujours dernier et sans en-tête
  quand la fiche n'a aucune section. Les sections s'y créent, se modifient, se suppriment (leurs
  corvées passent dans « Sans section », APRÈS celles qui y sont déjà : l'API `DELETE sections/[sectionId]` leur donne les rangs suivants, sinon l'index unique `worksheet_exercises_unique_position_in_version`, qui met tous les hors-section de la version dans un même groupe, refusait la suppression) et se déplacent avec leurs corvées ; il
  n'y a plus de carte « Sections » à part. Glisser-déposer `svelte-dnd-action` ; ce qu'une dépose
  enregistre (rien si l'ordre de la zone n'a pas changé, sinon la zone renumérotée 1..n, et celle qu'une corvée a quittée) est
  décidé par `worksheet-outline.ts`, qui compare aux **props** et jamais à l'état du geste (l'ombre
  de la bibliothèque y porte déjà l'identifiant de l'élément tiré). Fiche publiée : même liste,
  en lecture seule.
- **Exercice ↔ variation** : le contenu vient des `variations` de la **version** de la ligne de fiche
  (`exercise_versions`, ADR 0044 ; énoncé, solution, indices),
  via `getExerciseContentSafe` / `generateExerciseInstance` (`src/lib/exercises/`) ;
  `worksheet_exercises.variation_index` force une variation. Les **fonctions déclarées**
  (`generic_functions`) suivent l'exercice jusqu'au PDF. Le **sens de `AB`** (longueur ou produit,
  `capital_pairs`) aussi : résolu depuis les thèmes de l'exercice (`exerciseCapitalPairs`,
  groupe Matrices ou Graphes → produit, sinon longueur), à la génération de l'instance
  (`buildWorksheetCopy`) et par les API qui composent la vue élève
  (`StudentExerciseView.capital_pairs` : le sens, pas le thème). Fiche ouverte par un lien, ou sujet
  d'évaluation passée ouvert par un élève : le serveur l'ajoute (`withLineCapitalPairs`). Une instance stockée sans le
  champ s'imprime comme avant (produit).
- **Instance par élève** : à l'ouverture, l'API élève **recalcule** la copie (ADR 0023) ;
  `worksheet_instances` n'est plus lue par aucun code (table vide, suppression prévue : vide, non vérifié le 2026-12-08, la prod ne se lit pas ici).
  L'élève ne peut pas écrire d'instance (`tests/integration/worksheet-instance-not-writable-by-student.test.ts`).
- **Affectation** : l'accès est **hérité** à chaque lecture (`student_has_worksheet_access` →
  jonction des classes / élèves désignés → `class_members`), jamais matérialisé ; un ancien membre
  garde la relecture (`had_class_access_to_assignment`), à la version et à la déclinaison du jour de
  son départ (ADR 0050 Q30 : `student_assignment_view`, rendue aux routes élève par `student_assignment_views`
  au travers de `src/lib/server/worksheets/student-assignment-view.ts`, jamais par la colonne de l'affectation ; le
  lien élève vers un exercice, `dashboard/student/worksheets/exercice/[id]`, prend la distribution
  dont la copie contient la ligne). La colonne historique
  `worksheet_assignments.class_id` n'existe plus (« voie 1 » soldée,
  [journal](../archive/wip/voie1-affectations-fiches-progress.md)). Détails :
  [base-de-donnees.md](base-de-donnees.md) § Fiches.
- **Une classe ou des élèves choisis** ([ADR 0054](../adr/0054-groupes-d-eleves-et-distribution-par-groupe.md),
  points 4-5) : une distribution vise une classe **ou** des élèves choisis, jamais les deux (la base
  le refuse, `20261211111719`). Le formulaire (`WorksheetAssignmentForm`, deux modes « Ouvrir à un
  Bataillon » : la fiche s'ouvre sans arriver dans « Mon travail » / « Donner à des élèves
  choisis » : elle s'ouvre et arrive dans leur « Mon travail », [ADR 0053](../adr/0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md))
  coche plusieurs classes ; `POST
/api/worksheets/[id]/assignments` crée alors **une distribution par classe**, mêmes réglages,
  toutes en brouillon puis activées ensemble (un échec supprime les brouillons : la policy DELETE
  n'en laisse pas supprimer d'autres) ; réponse `assignments` (toutes) et `assignment` (la
  première). Le PATCH accepte une classe au plus et retire avant d'ajouter : passer d'une classe à
  des élèves choisis, ou l'inverse, est permis. Tests :
  `tests/integration/distribution-une-classe.test.ts`, `distribution-une-classe-api.test.ts`.
  Une fiche **sujet d'une évaluation pas encore passée** (encadré Évaluation du cahier) ne se
  distribue pas : le POST actif et le passage d'un brouillon à actif par le PATCH sont refusés
  (400, message montré au prof) ; le brouillon reste permis (L190, voir
  [cours-et-chapitres.md](cours-et-chapitres.md)).
- **Travail à faire de la classe** : le bouton « Ajouter au cahier de texte » de l'en-tête de la
  page d'une fiche publiée (ni sujet ni examen) écrit la ligne du cahier qui la cite, et peut
  l'ouvrir à la classe ; voir [cours-et-chapitres.md](cours-et-chapitres.md) § cahier de texte.
  _Vérifié le 2026-12-11._
- **Différencier par groupes** ([ADR 0054](../adr/0054-groupes-d-eleves-et-distribution-par-groupe.md),
  points 6-9) : une distribution à **une** classe n'a aucun groupe par défaut. Dans le formulaire,
  « Différencier par groupes » (`AssignmentGroupsEditor.svelte`, logique pure dans
  `src/lib/worksheets/assignment-groups-draft.ts`) recopie les groupes de la classe
  (`GET /api/classes/[classId]/groups`) au réglage du reste de la classe ; le prof les ajuste pour
  cette distribution seulement : nom, déclinaison, guidage, élèves (un élève coché dans un autre
  groupe en change), ajout, suppression, « Ne plus différencier ». Plusieurs classes cochées : pas de
  groupes ; une autre classe choisie en modification : groupes vidés. Création : `groups` dans le
  `POST` (une seule classe, sinon 400). Modification, si les groupes ont changé : d'abord
  `PUT /api/worksheets/assignments/[assignmentId]/groups` en `dry_run` (vérifie, n'écrit rien ;
  `rest_track_id` = déclinaison du reste après l'enregistrement ; `GET` pour relire), puis `PATCH`,
  puis le `PUT` réel. Des élèves qui ont commencé (auto-évaluation autre que « pas travaillé » sur
  un exercice de la version) et changent de déclinaison → 409 « N élèves ont commencé ; les
  exercices absents de leur nouvelle fiche disparaîtront pour eux », fenêtre de confirmation :
  « Renoncer » n'écrit rien, « Changer les groupes » enregistre tout (Q4). Groupes illisibles :
  le reste s'enregistre sans y toucher, bouton « Réessayer ». Serveur :
  `src/lib/server/worksheets/assignment-groups.ts`. L'élève lit la déclinaison et le guidage de son
  groupe par sa vue (`student-assignment-view.ts`) ; les routes élève (copie, signalement) ne lisent
  plus `worksheet_assignments.guidance_level`. Règles et accès :
  [base-de-donnees.md](base-de-donnees.md) § Fiches. Tests :
  `tests/integration/groupes-de-la-distribution.test.ts`, `assignment-groups*.test.ts`.
  _Vérifié le 2026-12-11._
- **Suivre et imprimer par groupe** (ADR 0054, Q5, Q6, Q9). Règle commune, côté prof :
  `groupOfStudent` / `findGroup` / `withGroupSetting` (`assignment-groups.ts`) remplacent la
  déclinaison et le guidage de la distribution par ceux du groupe, comme `student_assignment_view`
  pour l'élève. **Aperçu** (`GET …/assignments/[assignmentId]/preview`) : `studentId` = la fiche
  de SON groupe ; vue prof = le reste de la classe, ou le groupe `group` (UUID ; inconnu → 400).
  L'écran (`…/preview`) propose « Fiche de : » (reste de la classe, chaque groupe), dit « Fiche de
  son groupe : … » en vue élève, ajoute le groupe à la classe dans la liste des élèves, et prend la
  copie de référence (D6) parmi les élèves de la fiche montrée. **Impression** : case « Tous les
  groupes (un PDF par groupe) » de la fenêtre PDF en vue prof : un PDF par fiche qui a des élèves
  (reste de la classe, puis chaque groupe), le nom du groupe dans le **nom du fichier seulement**,
  jamais sur la feuille (Q9). Les copies par élève passent par l'aperçu, donc par le groupe de
  chacun. **Corrigé de classe** (`GET …/correction`) : `group`, sinon le groupe de `studentId`,
  sinon le reste ; nom du groupe dans `filename` ; dans `CorrectionManager.svelte`, choix « Corrigé
  de : » quand la distribution a des groupes. **Corrigés visibles par exercice** (`GET
/api/worksheets/[id]/assignments/[assignmentId]/corrections`) : `track_lines` = les lignes de
  toutes les déclinaisons employées (`fetchDistributionTrackLabels` puis `mergeTrackLabels` :
  l'ordre du reste, une ligne en plus insérée après sa voisine). **Avancement**
  (`…/progress`) : chaque élève compté sur les exercices de SA fiche (un exercice d'une autre
  fiche ne compte pas), colonne « Groupe » et filtre par groupe. **Carte « Déclinaisons »** et
  refus de suppression : une déclinaison employée par un groupe est nommée « 4eA (groupe
  Soutien) » (`assignmentsByTrackFrom`, `worksheet-tracks.ts`). Tests :
  `preview/__tests__/groupes.test.ts`, `correction/__tests__/groupes.test.ts`,
  `progress/__tests__/groupes.test.ts`, `worksheet-tracks-groupes.test.ts`,
  `tests/integration/versions-fiche-declinaisons-editeur.test.ts`.
  _Vérifié le 2026-12-11._
- **Correction visible** si, dans l'ordre : interrupteur global `show_corrections` de l'affectation,
  puis le moment (`correction_release_mode` : `manual`, `immediate`, `scheduled` ; `after_due` est
  déprécié et se comporte comme `manual` ; une affectation en brouillon ou annulée ne montre rien),
  puis la surcharge par exercice (`worksheet_assignment_exercise_settings`), à défaut le défaut de la
  fiche (`worksheet_exercises.correction_visible`). Une lecture en panne cache la correction, jamais
  ne l'ouvre. L'interrupteur n'a pas de case à lui (L241) : il suit le mode enregistré dans
  `CorrectionManager` (« Immédiat » et « Programmé » l'allument, « Manuel » l'éteint jusqu'à
  « Publier », `correctionSwitchFor`) ; le formulaire de distribution n'y touche pas. « Visibles »
  chez le prof (`getCorrectionReleaseStatus`) tient compte des deux. Les dates de ces écrans s'affichent
  à l'heure du lieu (`toDatetimeLocal`, `src/lib/utils/datetime-local.ts`), jamais en UTC. Le décompte des élèves touchés par une libération échoue (exception) plutôt que de
  compter un sous-ensemble silencieux d'élèves.
  Le badge « Corrections disponibles » de l'élève (carte et page) et les choix « Avec réponses » /
  « Avec corrigé » de son PDF suivent cette règle : ils apparaissent si au moins un exercice de SA
  copie a sa correction visible, pas sur l'interrupteur seul (`fetchAssignmentsWithCorrections`
  pour la liste ; lecture en panne : pas de badge). _Vérifié le 2026-12-23._
  Une correction cachée ne part jamais au navigateur : ni par la page de l'élève, ni par un lien sans
  compte. Un appel direct à la base ne la donne pas non plus (`20261222131834`) : `exercise_versions`
  est fermée à l'élève qui n'a l'exercice que par une fiche, et les deux fonctions de lien ne rendent
  de chaque exercice que `id`, `title` et `generic_functions` (`without_exercise_content`,
  `20261223083932`), sauf sujet d'évaluation passée par le lien du cahier. Donc pas non plus les
  **formules des valeurs tirées** (« aire = L × l » donne la réponse) : le serveur lit le contenu
  lui-même et la page d'un lien reçoit l'énoncé rempli, sans ses variables (L237). Un exercice
  **public** reste lisible par tous, correction comprise, même placé dans une fiche.
- **Fiche d'automatismes** : exercices ordinaires dont l'énoncé est une série figée (graine fixe,
  même copie pour la classe), créés par script (sur le modèle de `scripts/create-automatismes-droites-1spe.ts`) —
  [ADR 0011](../adr/0011-fiche-d-automatismes-figee-par-graine.md),
  [pratiques § 2 bis](../pratiques/fiches-exercices.md). Le script pose lui-même la catégorie
  « Automatismes » et les notions de la fiche (`NOTIONS`, vérifiées dans l'arbre avant toute
  écriture, posées dans le même `try` que la fiche : `scripts/fiches/automatismes-notions.ts`) ;
  le titre reste libre, son numéro « (1) » compte.
- **Déclinaisons dans l'éditeur** (ADR 0050, PR 2b-2, Q24 à Q26) : sous la barre des versions, un
  bouton « Ajouter une déclinaison » tant qu'il n'y en a pas, puis la carte « Déclinaisons »
  (Principale, déclinaisons nommées à renommer ou supprimer, affectations qui les désignent). Une
  déclinaison neuve contient tous les exercices. Dès qu'une déclinaison nommée existe, chaque
  exercice de la liste (toujours entière) porte une pastille « Toutes » / « Réservé à : … » dont
  les cases (Principale comprise) disent les déclinaisons qui le contiennent, et son numéro est
  celui de la base (« 2+ »). Les cases ne changent qu'au brouillon ou dans une version en
  préparation ; ailleurs la pastille se lit seulement. Onglet PDF : menu « Déclinaison à
  imprimer », la Principale par défaut (B6). Une fiche commence toujours par un exercice de la
  Principale : tout geste qui y mettrait un « + » (cocher, déplacer, supprimer un exercice ou une
  section) est refusé par la base (`VF013`) avec un message.

_Vérifié le 2026-12-08._

## La copie d'un élève

[ADR 0023](../adr/0023-copie-d-une-fiche-niveau-de-guidage-par-affectation.md) : **une seule
fonction** calcule la copie, pour tous les chemins — écran et PDF de l'élève
(`api/student/worksheets/[assignmentId]`), aperçu d'affectation (`.../preview`), corrigé du prof
(`.../correction`, `CorrectionManager.svelte`), aperçu, lot ZIP et correction générale
(`PdfPreview.svelte`), cahier de texte public.

- **Contenu** de chaque exercice : celui de la **version** que la ligne de fiche désigne
  (`worksheet_exercises.exercise_version_id`, ADR 0044), jamais la dernière ; lu par la jointure
  `WORKSHEET_LINE_VERSION` + `withLineVersion` (`src/lib/server/exercise-versions.ts`) ; les deux
  liens de partage (cahier de texte, cours) lisent la même version en SQL
  (`get_worksheet_by_share_token`, `get_course_worksheet_by_share_token`, jointure sur
  `exercise_versions`).
- **Choisir la version** (ADR 0044 points 5 et 6, PR 3 du chantier `versions-exercices`) : un
  exercice ajouté entre à sa **dernière** version (`POST /api/worksheets/[id]/exercises`). Dans
  `ExerciseList`, un exercice à **plusieurs** versions a sous son titre `LineVersionControl.svelte`
  (rien pour un exercice à une seule version) : menu de toutes les versions (numéro, note, date) et,
  s'il n'est pas à la dernière, « une version plus récente existe (v3) » + « Passer à la v3 ».
  Données : `loadWorksheetVersionChoices` (`exercise-versions.ts`), chargé par le `+page.server.ts`
  de la page d'édition, pas par l'API partagée ; libellés et confirmation :
  `src/lib/worksheets/line-version.ts`. Écriture : `PUT /api/worksheets/[id]/exercises/[exerciseId]/version`
  (`setLineVersion`) — brouillon **et** fiche publiée, pas archivée (400) ; version d'un autre
  exercice ou supprimée → 400. Fiche avec une affectation **en cours** (et non « publiée » : une
  fiche dépubliée peut en garder) → confirmation « N affectations en cours : les élèves verront la
  nouvelle rédaction à leur prochaine ouverture ». Aucune migration : la policy de
  `worksheet_exercises` laisse déjà l'auteur de la fiche écrire la ligne. Tests :
  `tests/integration/versions-exercices-fiche.test.ts`, `e2e/verifs/versions-exercices-fiche.spec.ts`.
- **Versions de la fiche** ([ADR 0050](../adr/0050-versions-et-declinaisons-d-une-fiche.md), PR 1b
  du chantier `versions-fiches`) : `WorksheetVersionsBar.svelte` en tête de l'éditeur. Une seule
  version : le bouton « Nouvelle version » seul, ni menu ni numéro (A8). À partir de deux : menu
  (numéro, « en préparation » / « prête », note, nombre d'affectations) qui change `?version=<numéro>`
  dans l'adresse, « Nouvelle version » (recopie de la dernière, en préparation ; grisé tant que la
  dernière est en préparation), « Marquer prête » / « En préparation » (grisé si une affectation
  l'utilise ou si une autre version est déjà en préparation), note, suppression (grisée si une
  affectation l'utilise, si c'est la seule ou si un élève a signalé une erreur dessus) ; bandeau : « En préparation : aucune classe ne la voit », ou les
  affectations qui l'utilisent. Le contenu d'une version (sections, exercices) se modifie dans un
  brouillon, **ou** quand la version est en préparation, fiche publiée comprise
  (`assertWorksheetVersionEditable`, réordonner compris). Une seule version, en préparation : la
  barre complète, pour pouvoir la marquer prête. Chaque écriture de l'éditeur vise la version affichée
  (`worksheetApiUrl`, `?version=<id>`) : une ligne ou une section d'une autre version est refusée
  (404). API : `/api/worksheets/[id]/versions` (GET, POST) et `/versions/[versionId]` (PATCH note et
  état, DELETE ; refus en 409), `server/worksheets/worksheet-versions.ts`. Le `CorrectionManager` d'une affectation
  lit les exercices de la version de l'affectation. Dupliquer une fiche recopie la version affichée
  (`POST /api/worksheets/[id]/duplicate?version=<id>`, sinon la dernière) : « Dupliquer cette
  version » de la barre (Q15) ; la liste des fiches duplique la dernière. Le **total fixé à la
  main** suit la règle du contenu : refusé (400) sur une version prête d'une fiche publiée (Q12).
- **Version d'une affectation** (ADR 0050, PR 1c) : `WorksheetAssignmentForm.svelte` a un menu
  « Version de la fiche » (versions **prêtes** seulement, la plus récente d'abord, à partir de deux :
  A8), à la création (défaut : la dernière prête) comme à la modification ; un changement de version
  se confirme (« N élèves verront la nouvelle composition à leur prochaine ouverture »). Dans la
  liste des affectations, une fiche à deux versions ou plus montre « v1 » sur chaque carte, et
  « Une version plus récente existe (v2) » + « Passer à la v2 » (même confirmation) quand une version
  prête plus récente existe. Calculs : `src/lib/worksheets/assignment-version.ts`. API :
  `worksheet_version_id` du POST `/api/worksheets/[id]/assignments` et du PATCH
  `/api/worksheets/assignments/[assignmentId]` (`assertAssignableWorksheetVersion` : version prête de
  la fiche, sinon 400). Test : `tests/integration/versions-fiche-affectations.test.ts`.
- **Déclinaison d'une affectation** (ADR 0050 point 11, PR 2c-2, Q31 à Q33) : dès qu'une
  déclinaison nommée existe, le formulaire a un menu « Déclinaison » sous la version (Principale
  d'abord, choisie par défaut) ; changer de version et / ou de déclinaison se confirme **une seule
  fois** (titre selon ce qui change). La carte d'affectation porte « v2 · Soutien », « Soutien »
  (fiche à une version) ou « v2 », rien de plus pour la Principale. Un **élève nommé** qu'une autre
  affectation **active** de la fiche sert déjà par sa classe est signalé dans le formulaire (« Élève 01
  reçoit déjà cette fiche par sa classe (2de 3) : les deux affectations s'afficheront… ») ; rien
  n'est refusé (il lit l'union, F2). Les élèves de ces classes sont lus à la demande
  (`/api/classes/[id]/students`) dès qu'un élève est nommé. Calculs :
  `src/lib/worksheets/assignment-track.ts`. API : `worksheet_track_id` du POST (défaut : la
  principale) et du PATCH (`assertAssignableWorksheetTrack`, `server/worksheets/worksheet-track.ts` :
  déclinaison de la fiche, sinon 400, vérifiée avant toute écriture). Tests :
  `tests/integration/versions-fiche-affectations-declinaison.test.ts`,
  `e2e/verifs/affectations-declinaison.spec.ts`.
- Le **niveau de guidage** d'un exercice, choisi à l'affectation
  (`worksheet_assignments.guidance_level`, guidé par défaut ; celui du groupe de l'élève si la
  distribution est différenciée, lu par `student_assignment_views`), **jamais tiré** :
  `guidanceVariationIndex` (`src/lib/worksheets/student-copy.ts`) prend le niveau demandé, sinon le
  plus proche du côté le plus guidé. `worksheet_exercises.variation_index`, s'il est posé, prime.
- **Valeurs tirées** (exercices à variables) : `copySeed` — affectation (fiche hors affectation), +
  élève si l'affectation est individualisée (`individualized`, NULL = oui), + `worksheet_exercises.line_id`,
  la **référence fixe** de la ligne d'une version de la fiche à l'autre ([ADR 0050](../adr/0050-versions-et-declinaisons-d-une-fiche.md) ;
  égale à l'id de toute ligne d'avant les versions : aucune copie n'a changé). Réordonner la fiche ne
  change rien, passer l'affectation à une autre version non plus pour un exercice présent dans les deux. Non individualisée : même copie pour toute la classe.
- **Ordre** (option de fiche « mélanger les exercices », `config.shuffle_exercises` ; décision de
  David du 2026-10-13) : `copyExerciseOrder` (`worksheet-copy.ts`), **seulement dans une
  affectation**. Même portée que les valeurs (la classe, ou l'élève si l'affectation est
  individualisée), mais une **graine dédiée par section** (sa référence fixe `line_id`), `copyOrderSeed` (`…:ordre:<section>`
  au lieu de `…:exercice:<id>`) : l'ordre ne se corrèle pas aux valeurs, mélanger ne change ni les
  valeurs ni les versions, et ajouter un exercice à une section ne rebat pas les autres. Mélange **à
  l'intérieur** de chaque groupe d'affichage (sections dans leur ordre, puis les exercices hors
  section, eux aussi mélangés entre eux, toujours après) ; numérotation continue dans l'ordre
  affiché. La copie du prof le porte dans `exercise_order` (indices dans `exercises`, absent sans
  mélange : empreinte identique) ; l'API élève et l'aperçu d'affectation servent `exercises` dans
  l'ordre de la copie avec `shuffled: true` (ordre tiré sur toutes les lignes de la fiche, AVANT
  d'écarter un exercice orphelin, comme la copie du prof ; sections illisibles sur une fiche mélangée
  → 500 plutôt qu'un ordre faux), que suivent l'écran de l'élève
  (`groupExercisesForDisplay(…, { preserveExerciseOrder })`) et son PDF (`documentFromStudentView`).
  Hors affectation (page de la fiche, aperçu, lot ZIP, cahier ou cours publics) : ordre des
  positions. Réaffecter → autre tirage. La case « Mélanger dans les sections »
  (`shuffle_within_sections`) est retirée de l'interface (D6) : `asWorksheetConfig` ne la lit plus,
  le schéma serveur l'accepte encore pour ne pas l'effacer des fiches qui l'ont en base.
- `resolveCopyExercise` produit l'exercice ; `src/lib/worksheets/worksheet-copy.ts` l'applique à la
  fiche entière et lit le niveau (inconnu → guidé). Génération en échec : le texte brut de la MÊME
  version.
- Hors affectation : guidé par défaut ; l'aperçu du prof a un choix « Niveau à imprimer » (absent du
  cahier public). Le lot ZIP de la page de la fiche donne donc la même copie à chaque élève, à son nom.
- Le corrigé du prof est la copie commune, sauf si chaque élève a sa version
  (`hasPerStudentCopies` : affectation individualisée ET valeurs tirées ou mélange ; décision D6).
  Alors `.../correction` sans `studentId` répond `needs_student` ; `CorrectionManager` ouvre la
  liste des élèves de l'affectation (triée sur « Prénom Nom », premier par défaut, `MySelect`) et redemande
  avec `studentId` (contrôlé par `isStudentOfAssignment`, sinon 400) : le corrigé est la copie de
  cet élève (valeurs et ordre), son nom n'est pas imprimé, et l'avertissement localisé
  `individualCopyNotice` (« Chaque élève a sa propre version : consulte ta correction
  personnelle. ») est imprimé en tête (`generateWorksheetTypst({ individualCopyNotice })`). Les
  exercices n'y ont ni numéro ni carré, le titre seul (`display.titleOnly`), « Exercice sans
  titre » s'il manque (`untitledExercise`) ; même règle pour le PDF de l'aperçu vue prof. La
  réponse porte `per_student_copies`.
- Titre d'exercice avec formule, à l'écran de l'élève : rendu en Markdown en ligne (`InlineMarkdown`) dans la liste (`ExerciseListItem`, `ExerciseDisplay`) et dans le titre de la fenêtre de l'exercice (`ExerciseModal`).
- Exercice à l'écran de l'élève (`student/worksheets/ExerciseDisplay`, `ExerciseModal`, et `exercises/ExerciseDisplay` de la page d'exercice) : pas de curseur sur une loi dessinée avec F (`provideLawCursorOff`, lois post-bac, PR L1f-b, Q-F-1) — il écrirait F(x) = P(X ⩽ x), la réponse ; les dessins restent.
- Signalement par l'élève (`api/student/worksheets/<affectation>/exercises/<exercice>/report`) :
  seulement sur un exercice de la version et de la déclinaison de CETTE affectation (policy INSERT,
  `student_can_report_worksheet_line`) ; sinon 404, comme un exercice absent.
- Signalements (D6) : la liste du prof (`api/worksheets/[id]/reports`, `.../assignments/[id]/reports`),
  la page du signalement et la notification de l'élève citent le numéro de l'exercice **dans la
  copie de l'élève** (`fetchCopyNumbering`, même calcul que la copie, « 3+ » dans une déclinaison :
  `exercise_position` est un texte ; inconnu → aucun numéro dans
  la notification, « — » côté prof). La notification mène à
  `/dashboard/student/worksheets/<affectation>#exercice-<id>` : la fiche défile jusqu'à l'exercice
  et le met en évidence. La page du signalement offre « Voir la copie de <prénom> » (aperçu
  `.../preview?studentId=<élève>&depuis=signalement&signalement=<id>#exercice-<id>`,
  `assignmentPreviewHref` dans `src/lib/navigation/return-links.ts` ; `studentId` retenu seulement
  pour un élève de l'affectation ; le bouton retour de l'aperçu revient alors au signalement,
  `assignmentPreviewReturn` ; lien proposé seulement si l'auteur est encore destinataire,
  `context.student_is_recipient`, sinon « Copie de <prénom> indisponible : n'est plus dans la
  classe », ou « … pour le moment » si la lecture échoue ; un `studentId` écarté est signalé dans
  l'aperçu, `discardedStudent`, jamais remplacé en silence) et « Corriger l'exercice » (`/dashboard/teacher/contenu/exercices/<id>`).
  Côté élève, ses signalements (onglet de la fiche `api/student/worksheets/[assignmentId]/reports`,
  `api/student/reports`, réponse de `.../exercises/[exerciseId]/report`) portent le numéro de SA
  copie (`fetchCopyNumbering` avec son identifiant), `null` si la fiche lui est illisible (ancien
  membre) : `StudentReportCard` et `CancelReportDialog` n'affichent alors aucun numéro. Aucune
  règle d'accès ne change : chacun ne reçoit que le numéro de sa propre copie (le prof, ceux de ses
  élèves).
- Aperçu « vue prof » d'une affectation où chaque élève a sa version (D6) : même règle que le
  corrigé de classe. `.../preview` accepte `copyOf=<élève>` (contrôlé par `isStudentOfAssignment`,
  sinon 400 ; ignoré si la copie est commune) et sert `per_student_copies` ; l'écran redemande
  avec le premier élève de la liste, propose « Copie de référence » (`MySelect`), avertit, et le
  PDF (`generateStudentWorksheetTypst(…, { individualCopyNotice })`) imprime l'avertissement en tête,
  sans nom d'élève (vue prof : corrections toutes visibles).
- Le signalement d'erreur d'un élève enregistre la version et la graine de SA copie
  (`worksheetExerciseSeed`, 31 bits, tient dans `worksheet_error_reports.seed`).
  Seuls le prof et l'admin traitent le signalement (statut, relu par, date, réponse) : la base le
  refuse à l'élève (`20261016101700`).
- Groupes de niveau : une seule distribution différenciée par groupes (voir « Différencier par
  groupes ») ; un élève ne lit ni le nom de son groupe ni le réglage d'un autre.
- Le réglage par exercice « Mode de variante » (`variant_mode`) est retiré de l'interface et n'est
  plus lu par les chemins vivants.

Tests : `src/lib/worksheets/__tests__/student-copy.test.ts`, `worksheet-copy.test.ts`,
`worksheet-copy-ordre.test.ts` (mélange), `worksheet-copy-numeros.test.ts` (numéro dans la copie,
`hasPerStudentCopies`), `exercise-anchor.test.ts`, `copie.test.ts` des trois routes, `ordre.test.ts` du
dossier de l'aperçu d'affectation (API élève et aperçu), `ordre-melange.svelte.test.ts` (écran de l'élève), `PdfPreview-copie.svelte.test.ts`, `tests/integration/worksheet-assignment-guidance-level.test.ts`.

_Vérifié le 2026-12-08._

### Copies par élève, nom pré-imprimé (ADR 0030, lot 5)

Depuis une affectation (bouton « Imprimer une copie par élève » sur la fiche et sur l'aperçu), la page
`[id]/assignments/[assignmentId]/copies/` fabrique **dans le navigateur du prof** un PDF d'une copie
par élève visé, jamais stocké :

- **Élèves** : la liste de l'affectation, `GET /api/worksheets/assignments/[id]/students` (membres
  actifs des classes visées, l'archivé exclu, plus les élèves visés nommément ; réservée au créateur
  et à l'admin), triée en français, nom puis prénom, chacun une fois.
- **Copie** : celle de l'aperçu « copie d'un élève » (`…/preview?studentId=&corrections=toutes`), au
  niveau de guidage de l'affectation, avec toutes ses corrections, même celles que l'élève ne voit pas
  encore (`corrections=toutes`, route réservée au créateur et à l'admin, qui les voient déjà dans
  l'aperçu sans élève) ; affectation commune (`per_student_copies` faux) : une seule demande, la
  même copie pour tous.
- **Forme** (V343, décision de David du 2026-12-21) : « Forme à imprimer », comme l'onglet PDF —
  Énoncés (par défaut), Réponses, Corrigé, Fiche + corrigé (`studentCopyTypst(…, form)`, option
  `form` de `generateStudentWorksheetTypst`). Chaque forme suit l'ordre mélangé et les valeurs de la
  copie de l'élève : c'est le corrigé à rendre avec SA copie. Réponses et corrigé d'une copie
  portent son nom (et sa classe si elle est connue) sous le titre (`namedCorrections` du
  générateur) ; le corrigé commun garde le titre seul. L'onglet Lot de la page de la fiche, hors
  affectation, donne à tous la même copie, sans mélange, et son corrigé général lui correspond.
- **Rendu** : exactement le PDF de l'élève (forme Énoncés : énoncés seuls, mêmes cadres, même `worksheetHeader`) ;
  le nom (« Nom Prénom », jamais saisi) remplit la ligne « Nom » **toujours**, même sur une fiche
  d'exercices sans « Nom de l'élève » (décision de David, 2026-10-15 : l'option ne règle que la
  ligne à remplir du PDF commun) ; la classe, si elle est connue, sinon ligne
  à remplir (jamais les classes de toute l'affectation). La taille du texte et la lecture
  facilitée de chaque élève (ses réglages d'accessibilité) s'appliquent à sa copie.
- **Nom et classe = texte, jamais code** : l'élève écrit lui-même son nom (profil). Le générateur
  les insère en chaîne Typst littérale (`typstTextLiteral` : `#"…";`, `\` et `"` échappés,
  caractères de contrôle remplacés), pour toutes les fiches. `escapeTypst` seul ne suffirait pas :
  il n'échappe pas `]` (c'est `escapeTypstBrackets` qui le fait) et un nom pouvait fermer un bloc du
  gabarit, faire évaluer la suite, ou casser tout le paquet.
- **Titre d'exercice et consigne d'affectation = texte du prof** : crochets échappés (L140), `#`
  d'une formule du titre imprimé, jamais évalué (T38) ; détail dans
  [ubumark.md](ubumark.md). Pour la consigne, les crochets ne sont échappés que dans l'encadré
  d'en-tête (`renderDocumentPreamble`) ; dans un gabarit qui a sa case `{{instructions}}`, le
  générateur n'applique que `escapeTypst`. Test compilé : `texte-du-prof-typst.test.ts`.
- **Compilations une à une** : elles partagent le compilateur et ses images (`resetShadow`) ;
  le dernier choix du sélecteur gagne (copie comme forme : une préparation de forme dépassée ne
  réécrit rien, `buildToken`). Retour : la fiche, ou l'aperçu si l'on en vient
  (`?depuis=apercu`, `assignmentCopiesReturn`) ; une affectation d'une autre fiche que celle de
  l'adresse est refusée.
- **Assemblage** (`assembleStudentCopies`) : un bloc `#[…]` par copie (ses réglages de page ne
  débordent pas), `#pagebreak(weak: true)` entre deux copies, `counter(page).update(1)` en tête ; le
  total « page / N » est lu à la fin de la copie : `counter(page).final()` et `display(…, both:
true)` sont réécrits en `counter(page).at(<chiphre-copie-fin-i>)`. Un gabarit du prof qui compte
  ses pages autrement afficherait le total du paquet.
- Mesure (2026-10-16, compilateur de prod) : 35 copies de 2 pages, 70 pages, compilées en moins
  d'une seconde (non vérifié le 2026-12-08 : mesure). Le style Examen (retiré du menu) n'a pas de
  `{{student_name}}` : nom non imprimé.

_Vérifié le 2026-12-08._

## La production PDF

```
exercise_versions.variations, version de la ligne de fiche (ubumark, FR + translations.en)
  → InstanceData / StudentWorksheetView (contenu résolu dans la langue de la fiche)
  → WorksheetGenerator (prof : le gabarit de la forme ; fiche | réponses | corrigé | fiche + corrections)
    (élève : generateStudentWorksheetTypst → le même WorksheetGenerator, document de la vue)
      → generateTypst (ubumark) par énoncé / solution ; blocs figure via figure-typst-setup
  → source Typst (une chaîne)
  → images externes : getTrackedExternalImages → fetchExternalImages (WebP → PNG)
                      → mapShadow('/virtual/images/…')
  → typst.ts 0.6.1-rc5 (WASM, navigateur) → Uint8Array → Blob / ZIP (JSZip)
```

Quatre chemins d'appel, qui n'empruntent pas le même compilateur :

| Écran                                                                          | Générateur                                                                  | Compilation                                                                                                                |
| ------------------------------------------------------------------------------ | --------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| Élève (`WorksheetHeader.svelte`), aperçu « vue élève » du prof                 | `generateStudentWorksheetTypst`                                             | `generateAndDownloadPdf` → `TypstService` (priorité `URGENT`) ; avec corrigé ou lecture facilitée : `compileTypstDocument` |
| Prof, fiche (`PdfPreview.svelte`, aussi pages publiques du cahier et du cours) | `generateWorksheetTypst`                                                    | `compileTypstDocument` ; lot : une compilation par élève + réponses ou corrigé général + `00_SOMMAIRE.txt` (ZIP)           |
| Prof, corrections (`CorrectionManager.svelte`)                                 | — (Typst rendu par l'API)                                                   | `compileTypstDocument` (compilateur du Corrigé, repli)                                                                     |
| Prof, copies nominatives (page `copies/`)                                      | `studentCopyTypst` (`student-copies.ts`, → `generateStudentWorksheetTypst`) | `compileTypstDocument` ; les copies d'une sélection dans un seul document (`assembleStudentCopies`)                        |

**Styles et gabarits** (ADR 0028, lot 2 ; `src/lib/typst/templates/styles.ts`) : une **forme** = un
gabarit. Chaque gabarit intégré est un **style** (`BUILT_IN_STYLES`) ; le style par défaut,
**« Fiche élève »** (`DEFAULT_STYLE_ID`, D7), a ses quatre formes (`STUDENT_STYLE_FORMS` : fiche,
réponses, corrigé, fiche + corrections) et un code commun (`STUDENT_STYLE_COMMON`, inséré à la
place de `{{style_common}}`). **« 2 colonnes - paysage »** (`studentStyleLandscape`, David,
2026-10-16) reprend ces quatre formes avec un autre code commun
(`STUDENT_LANDSCAPE_STYLE_COMMON` : la même page, `flipped: true`) : tout le document, corrigé
compris, est en A4 paysage. Le **pied de page** de ces deux styles porte, à gauche, le badge du niveau puis le titre du bas
de page (`{{footer_title}}`, sous `{{#if show_title}}`, pour retrouver la fiche d'une feuille
imprimée) et « n / N » au centre (David, 2026-11-19 ; `titre-pied-de-page.test.ts`). **Chiphre** sur ces deux styles, toutes
formes (fiche, réponses, corrigé) : QR code vers `https://www.chiph.re` (1,6 cm) à droite du titre
en tête de la page 1, « chiph.re » dessous ; gidouille orange + « chiph.re » à droite du pied de
page à partir de la page 2 (placeholders `{{site_qr}}`, `{{site_name}}`, `{{site_gidouille}}`,
`templates/site-mark.ts`, remplis par le générateur et par `SAMPLE_PREVIEW_DATA` pour l'aperçu des
styles ; `qr-chiphre-entete.test.ts`, positions lues dans le PDF rendu). **Titre et niveau**
([ADR 0041](../adr/0041-categorie-et-notions-d-une-fiche.md), `printedTitle`) : en tête de la
page 1, une grille badge(s) du niveau à gauche, titre au centre, et dessous en petit gris italique
(`{{title_sub}}`) ; fiche d'exercices sans titre libre (`custom_title` faux) → les notions en grand
(« Suites · Dérivation »), la catégorie en minuscules dessous, bas de page « Suites · Entraînement
technique » ; deux notions ou plus d'une même branche (`sharedBranch`, branche lue dans l'arbre
par `loadBranches` / `withBranches` de `worksheet-classification.ts`, liens de partage compris)
→ la branche en grand, les notions dessous (`{{title_notions}}`), la catégorie en petit, bas de
page et titre en base « Suites · Entraînement technique » (amendement du 2026-11-20) ; sans
notion → la catégorie seule ; ni l'une ni l'autre → `title`. Titre libre, ou
autres types → le titre seul, ni notions ni catégorie dessous. Chaque notion commence
par une majuscule (`notionLabel`). En anglais : catégorie traduite (Technical practice, Applications, Fluency, Review, Going further ; « Fluency » pour Automatismes, David, 2026-11-19), notions et branche sous leur
nom anglais (`translations.en.name` du nœud, ADR 0043 ; `englishName`, lu par `loadBranches`,
`loadWorksheetClassifications` et `withBranches` dans `name_en` / `branch_en`) : « Sequences » en
grand, « Arithmetic sequences · Geometric sequences » dessous. Il suffit qu'**un** nom à imprimer
(une notion, ou la branche commune quand elle sert de titre) n'ait pas d'anglais pour qu'aucune
notion ne s'imprime : la catégorie seule, jamais de mélange (`missingEnglishNames`, David,
2026-11-23) ; sans catégorie, le nom anglais de la branche de toutes les notions (une notion seule
comprise : `loadBranches` lit aussi sa branche), sinon « Worksheet », jamais le titre français (V111,
David, 2026-11-28) ; la branche commune se décide sur les noms français. Le **niveau**
(`worksheets.grades`) : un badge par niveau, forme courte (« 1ère Spé »), plein orange texte blanc
(`levelBadge`, `worksheet-palette.ts`), du plus petit au plus grand ; fiche en anglais → le même badge, nom
français du niveau (David, 2026-11-25) ; aucun niveau →
rien (`{{level_badges}}`, `levels()` du générateur ; `{{level}}` / `{{level_short}}` restent
remplis pour les gabarits des profs ; un gabarit sans `{{title_sub}}`, style d'un prof écrit avant, reçoit dans `{{title}}` le titre complet « notions · catégorie » ; un gabarit avec
`{{title_sub}}` mais sans `{{title_notions}}`, écrit avant le 2026-11-20, garde les notions en
grand au lieu de la branche, `PrintedTitle.flat` et `notions`). Ces données arrivent au PDF par chaque chemin : éditeur du
prof (`GET /api/worksheets/[id]`, `classifications`), vue de l'élève et aperçu d'affectation
(`grades`, `category`, `custom_title`, `classifications` de `StudentWorksheetView`), corrigé de
classe, liens de partage (fonctions SQL). Les onze autres styles de Chiphre n'ont que leur fiche et prennent les autres formes du
style par défaut. Le style ne décide plus des **points** : le type de la fiche s'en charge,
quel que soit le style (ADR 0030, qui remplace D8 : « Fiche élève » imprime les points d'une
évaluation écrite qui les demande). `resolveTemplate(style, forme, gabarit lu en base)` : le style
retenu est `styleIdOf(fiche)` = `style_id` (l'ancien `template_id` est retiré, #1529), inconnu
ou vide → « Fiche élève » ; le gabarit lu en base ne sert qu'à la forme « fiche » d'un style du
prof (ignoré pour un style de Chiphre : son Typst vient du code). **Plus de mise en page écrite dans le code** : une fiche sans
gabarit prend la fiche « Fiche élève ». Le bandeau vert des corrigés (« CORRECTION », « RÉPONSES »,
« SOLUTIONS » / « ANSWERS », placeholder `{{form_title}}`) et l'avertissement de la copie
individuelle (`{{individual_copy_notice}}`) sont **écrits dans le gabarit**, dans le bloc
d'en-tête pleine largeur, plus injectés. Fiche + corrections (`withCorrections: 'answers' |
'correction'`) : la fiche, puis `{{corrections}}` sur une nouvelle page, chaque correction dans
les polices du Corrigé (bandeau et titres dans la police du document ; `{{correction_fonts}}`, vide,
reste servi pour un gabarit enregistré qui le porterait). Les opérateurs à limites
(`MATH_LIMITS_SETUP`) sont posés en tête de tout document produit par un gabarit. Un gabarit qui
contient `{{exercises_badge}}` reçoit la numérotation en carré ambre (charte élève) ; sinon
`{{exercises}}` en titres gras. Format : A4 partout, même en anglais (ADR 0030).

**Taille du texte** (accessibilité, élèves malvoyants ; demande de David, 2026-10-16 ;
`src/lib/typst/text-size.ts`) : trois paliers, **Normale** (le gabarit tel quel, 10 pt pour « Fiche
élève »), **Grande** (× 1,4 : 14 pt) et **Très grande** (× 1,8 : 18 pt) — paliers confirmés par
David le 2026-10-19. Option `textSize` du
générateur (`WorksheetGeneratorOptions`, `GenerateTypstParams`, `StudentPdfOptions`). Le **gabarit**
est transformé avant d'y placer les exercices (`withTextSize`) : chaque `size: Npt` est multiplié
(titres, pied de page ; les tailles en `em` suivent seules). La **mise en page du style ne change
pas** : ses colonnes restent (David n'a pas voulu de passage à une colonne, 2026-10-16). Les exercices n'ont aucune taille fixe : ils
suivent le texte, maths comprises. Un gabarit écrit par un prof est transformé de la même façon.
**« Fiche élève » en Grande ou Très grande passe en paysage** (David, 2026-10-17), toutes formes
sauf Réponses (fiche, corrigé, fiche + réponses, fiche + corrigé) : `printedStyleId` (`styles.ts`)
imprime alors son jumeau « 2 colonnes - paysage » (mêmes gabarits, page retournée, deux colonnes).
Les autres styles, la taille normale et le style d'un prof ne changent pas d'orientation.
Où la taille est choisie :

- **réglage de l'élève** (`student_print_settings`, voir [base-de-donnees.md](base-de-donnees.md)) :
  son PDF (menu « Taille du texte » à côté du bouton PDF, qu'il peut changer : enregistré pour
  toutes ses fiches), sa copie nominative (`CopyRecipient.text_size`, lue par la page `copies/` ;
  un lot mélangé garde la taille de chacun), l'aperçu « vue élève » du prof (`preview/`, où changer
  la taille d'un élève prévisualisé **l'enregistre pour lui** ; c'est le seul endroit où le prof
  règle la taille d'un élève, choix confirmé par David le 2026-10-19) ;
- **au coup par coup** : `PdfPreview` (aperçu générique du prof, lecteur du cahier public compris)
  et l'aperçu `preview/` en vue prof — normale à chaque ouverture, jamais enregistrée.
  Tests : `typst/__tests__/text-size.test.ts`, `generators/__tests__/worksheet-generator.test.ts`
  (« taille du texte »), `worksheets/__tests__/copies-par-eleve.test.ts`,
  `server/worksheets/__tests__/print-settings.test.ts`, route `api/worksheets/print-settings/__tests__/`.

**Lecture facilitée** (accessibilité, élèves dys ; chantier `lecture-facilitee`, phase 0 validée par
David le 2026-11-19 ; `src/lib/typst/easy-reading.ts`) : le document **entier** en Luciole (bandeau,
titres, consignes, réponses, corrigé), les formules en Luciole Math (police de maths OpenType que
Typst lit telle quelle) ; lettres + 0,02 em, mots + 0,08 em, interligne 0,9 em, comme les écarts de
l'écran (formules non espacées) ; texte aligné à gauche, jamais justifié (David, 2026-11-19). Option `easyReading` du générateur (`WorksheetGeneratorOptions`,
`GenerateTypstParams`, `StudentPdfOptions`, `CopyRecipient.easy_reading`) : `withEasyReading` pose
les règles (encadrées de `// <lecture-facilitee>`) sur le **gabarit**, avant d'y placer les
exercices (un `#set` d'exercice ne peut pas les attirer dans son bloc), en tête et après le dernier
`#set text(…)` ou `#set par(…)` de premier niveau, gabarit d'un prof compris ; les corrections ne
prennent alors pas les polices du Corrigé. Se cumule avec la taille du texte. Les cinq fichiers
(`static/fonts/luciole/`, ≈ 810 ko) ne sont chargés que par un compilateur à part
(`getEasyReadingCompiler`), avec le même repli que le Corrigé. Dans un lot de copies, chaque copie
garde le réglage de son élève (bloc `#[ … ]` par copie). Où le réglage est choisi : comme la taille
du texte — **réglage de l'élève** (`student_print_settings.easy_reading`, case « Lecture
facilitée » à côté du menu « Taille du texte » sur sa fiche ; sa copie nominative ; l'aperçu « vue
élève » du prof, qui l'enregistre pour lui), **au coup par coup** dans `PdfPreview` et l'aperçu en
vue prof. Séparé de l'interrupteur « Lecture facilitée » de l'écran (ce navigateur ; D11).
Composant `EasyReadingPdfCheckbox.svelte`. Tests : `typst/__tests__/easy-reading.test.ts`,
`generators/__tests__/worksheet-generator.test.ts` (« lecture facilitée »),
`compiler/__tests__/correction-fonts-compiler.test.ts`, `copies-par-eleve.test.ts`,
`student/worksheets/__tests__/lecture-facilitee-pdf.svelte.test.ts`,
`tests/integration/lecture-facilitee-fiches-eleve.test.ts`.

**L'en-tête selon le type** (ADR 0030, lot 1) : le générateur appelle `worksheetHeader` et pose les
conditions des gabarits : `show_title` (toujours), `show_identity` (bloc nom / classe / date),
`show_student_name`, `show_class`, `show_date` (ligne **à remplir**, plus la date du jour),
`show_due_date` (`{{due_date}}` dans la langue du document, ligne si absente), `show_points` (points
par exercice), `show_total` (total : `total_points` de la fiche, sinon somme des points des
exercices), `show_calculator` (`{{calculator}}` : « La calculatrice est autorisée / interdite. »),
`show_duration` (examen blanc avec durée), `show_header_notes` (ligne durée / calculatrice / total,
`HEADER_NOTES`). Nom, classe et date inconnus deviennent des lignes à remplir (`fillLine`). Les
treize styles de Chiphre lisent ces conditions ; un gabarit du prof qui ne connaît que les anciennes
(`show_date`, `show_points`…) reste juste. Les formes Réponses et Corrigé n'impriment que le titre (`TITLE_ONLY_HEADER`, décision de David
du 2026-10-15) ; la fiche + corrections garde l'en-tête du sujet.
Tests : `typst/generators/__tests__/en-tete-par-type.test.ts` (chaque type, FR et EN, « Fiche
élève » et « Standard », prof et élève), `worksheets/__tests__/worksheet-header.test.ts`.

**Styles en base** (lot 3a, migration `20261016103200_worksheet_styles`) : table
`worksheet_styles`, une ligne par style de Chiphre (mêmes identifiants que leur gabarit, propriétaire
vide ; leur Typst reste dans le code, D9) et une par style d'un prof. `worksheet_templates` porte
`style_id` et `form` (un gabarit par couple) ; `worksheets.style_id` (vide = « Fiche élève » ;
style supprimé → vide). L'ancienne colonne `worksheets.template_id` a été recopiée dans `style_id`
(`20261017090300`, #1529), puis retirée (`20261019221542`). Accès (D9) : le prof et l'admin lisent les
styles de Chiphre et les leurs, ne modifient que les leurs (l'admin, tous) ; ni élève ni visiteur
n'y accède (`tests/integration/styles-de-fiche.test.ts`).

**Choisir le style** (lot 3b) : menu « Style » de la fiche (`MetadataCards`) et de la création
(`StyleSelector`, « Fiche élève » présélectionné, pas d'option « Aucun ») : les styles de Chiphre
(`BUILT_IN_STYLE_OPTIONS` : sans « Contrôle », « Examen », « Devoirs », « Quiz », qui imitaient
un type ; retirés du menu, toujours résolus pour une fiche qui en désigne un — ADR 0030, lot 2)
dans l'ordre du code, puis ceux du prof (`listWorksheetStyles`, client du prof). Fiche sans style
→ « Fiche élève (par défaut) » ; style illisible → idem. Choisir écrit `style_id` (Zod uuid), et
lui seul : `POST /api/worksheets` et `PUT /api/worksheets/[id]` refusent une clé `template_id` (400) ; un style d'un autre auteur est refusé par le trigger (`42501` → 403). Dupliquer recopie
le style (l'admin qui duplique la fiche d'un prof garde aussi le style du prof : le trigger le laisse passer). `GET /api/worksheets/[id]` rend dans `template`
la fiche d'un style du prof (`loadStyleTemplate`, avec son Typst) pour le PDF ; changer de style
relit la fiche après l'enregistrement (`refreshAll`). Le panneau « Options d'affichage » n'existe plus (ADR 0030) : la carte
« Options » (`WorksheetTypeOptions`) ne montre que les options du type choisi, plus « Mélanger
les exercices » ; à la création, seules les options du type choisi partent (`configForType`). **Gabarit et style liés** (D10) : la page « Gabarits » ne change pas à l'écran,
mais créer un gabarit (nouveau, depuis un gabarit de Chiphre, duplication, API) crée son style au
même identifiant et au même nom ; le renommer le renomme ; le supprimer supprime le style (cascade
vers le gabarit), refusé tant qu'une fiche désigne son style (`style_id`)
(`tests/integration/fiche-choix-du-style.test.ts`). Liens partagés
(lot 4a, D11, migration `20261016103500_style_fiche_liens_partages`) : `get_worksheet_by_share_token`
et `get_course_worksheet_by_share_token` rendent aussi `style_id` et `template`, la fiche du style retenu **seulement si ce style appartient à l'auteur de la fiche** (style de
Chiphre : `null`, Typst dans le code ; style d'un autre compte : jamais)
(`tests/integration/style-fiche-liens-partages.test.ts`). Les pages publiques les passent au PDF
(`PdfPreview` → `generateWorksheetTypst`, lot 4b).

**PDF de l'élève par le générateur unique** (lot 4b) : `generateStudentWorksheetTypst` construit le
document de la vue (`documentFromStudentView`) et le donne à `WorksheetGenerator` (entrée
`document`), avec le gabarit du style retenu (`styleIdOf`). L'API élève et l'aperçu « vue élève »
renvoient `style_id`, `template` (le Typst seul de la fiche d'un style de
l'**auteur** de la fiche, lu en service-role après le contrôle d'accès,
`loadAuthorStyleTemplate`), `total_points`, `estimated_duration_minutes` et les options du type
(`viewTypeOptions` : `show_student_name`, `show_points`, `calculator`, `answers_on_sheet`,
`answer_frames`, `due_date`), que `worksheetHeader` lit comme pour le prof. Avec « réponses sur le
sujet », chaque exercice de la vue porte `printed_frame_lines` (lignes des cadres **résolues** par le
serveur : réglage du prof lu avec la ligne `worksheet_exercises.answer_frame_lines`, sinon estimation
sur le corrigé de la copie de l'élève, **même si la correction est masquée** : seules les lignes
partent, jamais le texte ni la colonne brute), pour que l'élève ait les mêmes cadres que le prof.
Seulement ce que le PDF imprime (`resolveAnswerFrames`, audit S1) : les lignes par question en mode
question, le cadre unique en mode exercice ou sans question ; entiers 0..25, au plus 200 (tronqué,
jamais d'erreur ; schéma de réponse `.strict()`). Tests : `copie.test.ts` (API élève) et `preview/__tests__/cadres-de-reponse.test.ts`, correction masquée. Partie de fin (réponses ou corrigé) : forme « fiche + corrections » ; un style qui
n'a que sa fiche garde sa fiche et reçoit après elle `CORRECTIONS_PART` (nouvelle page, bandeau
vert, polices du corrigé sur chaque correction ; décision de David). Seules les corrections visibles sont imprimées
(`renderExercises` écarte `correction === null` hors fiche). Ce que seul l'élève reçoit
(`renderDocumentPreamble`) : avertissement de la copie individuelle, consignes de l'affectation
(dans la case `{{instructions}}` d'un gabarit qui en a une), légende ★ ; ★ et filet orange des
exercices indispensables dans les habillages `heading` et `badge`. Points : comme le prof, selon
le type (ADR 0030). La description de la fiche n'est plus imprimée
(décision de David). Tests : `worksheets/__tests__/pdf-eleve-style.test.ts`,
`tests/integration/pdf-eleve-style.test.ts`.

**Fiche + corrigé du prof** (demande de David, 2026-10-14, comme avant le lot 2) : choix
« Fiche + corrigé » de `PdfPreview` (`WorksheetPdfKind` `worksheet_correction`, fichier « … - Fiche et
corrigé.pdf ») → `generateWorksheetTypst({ mode: 'worksheet', inlineCorrections: true })` : la fiche
du style, « — Correction » après le titre, et sous chaque énoncé sa correction (fond gris, police du
corrigé bornée au bloc `#[ … ]`, « Correction non écrite. » si absente), sans cadre de réponse.
Toutes les corrections (copie du prof) ; ZIP par élève : la version de chaque élève, sans corrigé
général. Aperçu markdown : `renderMarkdownPreview(doc, 'worksheet', { inlineCorrections })`. Test :
`typst/generators/__tests__/fiche-et-corrige.test.ts`.

_Vérifié le 2026-12-08._

**Un document, un rendu d'exercice** (ADR 0028, lot 1) : les deux générateurs construisent un
`WorksheetDocument` puis appellent `renderExercises(doc, forme, habillage)`. Les habillages
(`heading` : `{{exercises}}` ; `badge` : `{{exercises_badge}}`) ne changent que la présentation. L'aperçu markdown à l'écran de `PdfPreview` passe par le
même document (`renderMarkdownPreview`) : mêmes ordre, numéros, sections et « correction non
écrite » que le PDF. Communs aux deux
PDF : titre d'exercice avec ses formules et son code en ligne (`processTableCellContent`), ordre et numérotation
(chiffres arabes, ADR 0030 ; `exercise_order` côté prof), points en « pt » / « pts » de
`documentLabels` (aussi en anglais) quand le type les imprime (`display.showPoints`), cadres de
réponse (ci-dessous), exercice hors section après des sections sous
« Autres exercices » ; **les Réponses n'impriment aucun titre de section** (forme seule et fin
de « fiche + réponses » de l'élève ; David, 2026-10-17 : de la place pour rien) — la fiche et le
corrigé les gardent ; correction non écrite → « Correction non écrite. » sous le numéro (Corrigé,
et Réponses quand il n'y a ni réponses ni corrigé), opérateurs à limites (`MATH_LIMITS_SETUP`). L'API élève (et celle d'aperçu de
l'affectation) transmet les options du type ; l'ordre de la copie de l'élève est celui des positions, sauf fiche
qui mélange ses exercices (voir « La copie d'un élève » : `shuffled`, suivi par
`documentFromStudentView`).

**Cadres de réponse** (ADR 0030, lot 3 ; `worksheets/document/answer-frames.ts`) : seulement avec
« réponses sur le sujet » (`display.answersOnSheet`), seulement sur la fiche (jamais en Réponses ni
en Corrigé, ni dans la partie de fin, ni avec les corrections en ligne). Une **question** = un
élément de premier niveau d'une liste numérotée de premier niveau de l'énoncé (`questionItems` ;
plusieurs listes séparées par des paragraphes comptent toutes ; les sous-questions restent dans le
cadre de leur question). Mode `question` (`display.answerFrames`, défaut) : un cadre à la fin de
chaque question, après ses sous-questions, posé par l'option `afterQuestion` du générateur Typst
(`typst-generator.ts`, aucun nouveau nœud d'AST) ; énoncé sans question : un seul cadre à la fin.
Mode `exercise` : un seul cadre à la fin de l'énoncé. **Hauteur** (`estimateAnswerFrames(énoncé,
corrigé)`, une seule fonction : adaptateur du prof, serveur pour l'élève) : le corrigé de la même
variante est découpé pareil ; autant d'éléments que de questions → taille de la réponse k pour la
question k, sinon (ou corrigé vide) moyen partout. Longueur d'une réponse (`answerLines`) : lignes
estimées — caractères visibles à 60 par ligne (formules sans leurs commandes LaTeX), une ligne par
ligne de formule centrée ou rangée de tableau, 6 par figure. ≤ 2 lignes : petit (2,5 cm) ; ≤ 5 :
moyen (4,5 cm) ; au-delà : grand (7 cm). Cadre unique : taille de tout le corrigé, puis 10 cm (≤ 14 lignes) et 14 cm au-delà — hauteurs fermées (`EXERCISE_FRAME_HEIGHTS_CM` : 2,5 / 4,5 / 7 / 10 / 14). Comptés aussi : le texte des mots-dièse, mentions et liens internes. **Un cadre n'est jamais seul en haut d'une
colonne** : question d'un seul bloc → insécable avec son cadre ; question à sous-questions → sa
dernière sous-question (ou son dernier bloc) est `sticky` ; cadre unique → le dernier bloc de
l'énoncé est `sticky` (option `keepEndWithNext` du générateur ; une liste : son dernier élément
seulement). Un énoncé long reste sécable.
Tests : `worksheets/document/__tests__/cadres-de-reponse.test.ts`,
`typst/generators/__tests__/cadres-de-reponse-pdf.test.ts` (prof et élève).

**Coupures de colonne et de page** (chantier coupures-pdf, David, 2026-11-09). Toujours
interdites : titre d'exercice ou de section seul en bas de colonne, numéro de question séparé de sa
première phrase, cadre seul en haut de colonne, dessin coupé. Interdite en fin de **page**
seulement : paragraphe d'introduction séparé du bloc qui le suit (en fin de colonne, les deux
morceaux restent sur la même feuille) — mécanisme dans [ubumark](ubumark.md) § Paragraphe collé.
`renderExercises` pose le marqueur de coupure (`TYPST_BREAK_MARKER`) avant la section ou le titre
de chaque exercice ; l'énoncé, et la correction juste sous le titre (Réponses, Corrigé), continuent
cette chaîne (`chainedStart`) ; la correction posée après l'énoncé (fiche + corrigé) a son propre
marqueur. Test : `worksheet-document.test.ts` (§ marqueur de coupure). Titre d'exercice seul en bas
de page quand l'énoncé commence par une question collée à un dessin, ou par un dessin : mécanisme
dans [ubumark](ubumark.md) § Titre d'exercice jamais seul. Mesures du 2026-11-09 sur les 48 fiches
en base d'alors (96 PDF : 455 → 451 puis 452 pages, trous de plus d'un quart de colonne 13 → 7) :
non vérifié le 2026-12-08 (mesure).

Écarté (David, 2026-11-09) : un **garde-fou** qui couperait quand même en fin de page quand garder
ensemble laisserait un trou de plus d'un tiers de colonne (mesuré alors : 1 page gagnée sur 104,
pour 4 introductions séparées de leur dessin ; non vérifié le 2026-12-08, mesure). Les gros trous
restants viennent des dessins insécables eux-mêmes, qu'aucune
règle de coupure ne résout. Pièges Typst vus à l'étude : un `sticky` posé dans `layout(…)` est
perdu (`layout` crée son propre bloc) ; un `metadata` seul part avec le bloc collé qui le suit.

**Cadres en lignes, réglés par le prof** (ADR 0030, lot 4 ;
`worksheets/document/answer-frame-lines.ts`) : unité = la **ligne** de 0,8 cm
(`ANSWER_FRAME_LINE_CM`). L'estimation ci-dessus devient le départ « auto » : petit 3 lignes,
moyen 5, grand 8 ; cadre unique, sa hauteur fermée convertie et arrondie (2,5 / 4,5 / 7 / 10 / 14 cm
→ 3 / 6 / 9 / 13 / 18 lignes). Réglage dans `worksheet_exercises.answer_frame_lines` (jsonb,
`{ questions: (int|null)[], exercise: int|null }`, `null` = auto, 0 = pas de cadre, 0..25
(20 cm ; `ANSWER_FRAME_MAX_LINES`, partagé par le Zod du PUT, les schémas de réponse, la lecture de
la colonne et le stepper), ≤ 200 ; contraintes CHECK et Zod `answerFrameLinesSchema` `.strict()`).
La **duplication** d'une fiche (`POST /api/worksheets/[id]/duplicate`) recopie le réglage de chaque
exercice (voir « Duplication d'une fiche » ci-dessous). Le **lien de partage** (cahier de texte, cours partagé) le reçoit des RPC
`get_worksheet_by_share_token` / `get_course_worksheet_by_share_token` (`20261016104000`) : les
exercices passent tels quels par `resolve…ByShareToken`, puis `PdfPreview` (`buildWorksheetCopy`,
`toAnswerFrameLines`) imprime les mêmes cadres que le prof (tests
`server/__tests__/cadres-lignes-lien-partage.test.ts`, intégration `cadres-lignes-duplication`). **Résolution**
(`resolveAnswerFrames`, une seule pour tous les PDF) : valeur du prof si non nulle, sinon
l'estimation ; si la longueur de `questions` n'est plus le nombre de questions de l'énoncé (exercice
modifié, ou variante qui n'en a pas autant), toutes les valeurs par question repassent en auto (le
cadre unique garde la sienne). Le PDF du prof la reçoit par la copie (`buildWorksheetCopy` →
`ResolvedExercise.answer_frame_lines` → `documentFromTeacherCopy`) ; celui de l'élève par
`printed_frame_lines`. **Écran** : `AnswerFrameLinesEditor.svelte`, sous chaque exercice de
`ExerciseList` si la fiche a « réponses sur le sujet » — une ligne par question (« Question 1 [−]
3 lignes [+] auto »), ou « Cadre » en mode exercice ; « modifié ↺ » (↺ remet en auto) ; 0 ligne =
« (pas de cadre) » ; avertissement « Les questions de l'exercice ont changé : cadres remis en
automatique ». Estimation de départ : copie guidée hors affectation (celle de l'aperçu PDF).
Sauvegarde optimiste regroupée (600 ms) et en série (une requête à la fois ; envoyée aussitôt, `keepalive`, si l'éditeur est démonté avant) par `PUT /api/worksheets/[id]/exercises/[exerciseId]`
(brouillon ou version en préparation, ADR 0050, comme les points ; écriture `.select()`, aucune ligne rendue → 404
explicite), retour arrière + `toaster.error` si elle échoue. Le schéma de mise à jour n'applique
plus les défauts de la création (`.partial()` seul remettait `is_essential` à faux). Nombre de
pages : `PdfPreview` affiche « Aperçu : N pages » (⚠ au-delà d'une) après compilation
(`typst/pdf-page-count.ts`, compte les objets `/Type /Page` du PDF de Typst).
Tests : `document/__tests__/cadres-lignes.test.ts`, `typst/generators/__tests__/cadres-lignes-pdf.test.ts`,
`validation/__tests__/cadres-lignes.test.ts`, `exercises/[exerciseId]/__tests__/cadres-lignes.test.ts`,
`components/worksheets/__tests__/cadres-lignes.svelte.test.ts`, `tests/integration/pdf-eleve-style.test.ts`
et `cadres-lignes-par-question.test.ts`.

**Duplication d'une fiche** (`POST /api/worksheets/[id]/duplicate`) : la copie reprend tout ce
qui définit le contenu — fiche (dont `translations`, `config`, `style_id`, `type`, durée, points,
niveaux), sections (dont `translations`) et exercices (dont `translations`, `is_essential`,
`variation_index`, `correction_visible`, `answer_frame_lines`), plus les étiquettes. Ne sont pas
recopiés : identifiants et horodatages, `status` (brouillon), `version` (1), `published_at`,
`archived_at`, `created_by` / `school_id` (qui duplique), le titre (suffixé « (copie) » ; un
titre composé se recompose au prochain enregistrement) ; catégorie, `custom_title` et notions
(dans leur ordre) suivent la copie ; la version recopiée est celle que montre l'éditeur
(`?version=`), sinon la dernière (ADR 0050) ;
`section_id` est remappé vers la section copiée. Tout est lu avant d'écrire ; chaque insertion
vérifie son erreur et ses lignes rendues (`.select`) ; au moindre échec la copie créée par la
requête est supprimée (nettoyage lui-même vérifié ; s'il échoue, il est journalisé et le message dit que la copie existe) et la route répond 500. Tests :
`duplicate/__tests__/echec-partiel.test.ts`, intégration `duplication-fiche-complete` (colonne par
colonne) et `cadres-lignes-duplication`.

**Trois PDF du prof** (`WorksheetPdfMode` = `DocumentForm` ; le choix de `PdfPreview` y ajoute
« Fiche + corrigé » (`WorksheetPdfKind`), la fiche avec chaque correction sous son énoncé ; la lecture
publique `variant="reader"` reste sur la fiche, sauf `withCorrection` — sujet d'évaluation passée,
décidé en base — qui la fixe sur « Fiche + corrigé », sans choix) :

- `worksheet` : les énoncés, consignes du prof et, avec « réponses sur le sujet », les cadres de
  réponse (après chaque question ou après l'exercice) ;
- `answers` : pour chaque exercice, numéro et titre puis `answers` (champ `answers_md` de la
  variation, `{{var}}` résolues comme dans la correction, traduction `translations.en.answers_md`
  avec repli français) ; vide : « Réponses non rédigées : voir le corrigé. » en italique. Police
  standard ;
- `correction` : numéro et titre puis la correction, toujours détaillée (`correctionForPrint`,
  ADR 0017 et 0030) ; **la correction seule** en **Shantell Sans** (Light, Bold pour le gras) et
  **Chiphre Math** pour les formules — bandeau, titres d'exercice, titres de section, pied de page
  dans la police du document (David, 2026-10-18).

Réponses et Corrigé ne répètent **jamais l'énoncé** (ni consigne d'exercice, ni consigne de
section, ni consignes d'épreuve). Noms de fichier distincts : `worksheetPdfFileName`
(« … - Réponses.pdf », « … - Corrigé.pdf »). Version anglaise dans l'aperçu PDF du prof : **même
titre français**, suivi de `_EN` (« … - Corrigé_EN.pdf », dossier du zip compris ; David,
2026-11-12). **« Tout télécharger (.zip) »** (aperçu du prof, pas le lecteur du cahier) : les 4 formes
(fiche, réponses, corrigé, fiche + corrigé) en français puis en anglais, 8 PDF de la **même copie**
(graine de la fiche, niveau et taille de l'aperçu, élève choisi), zip `Titre[_Élève].zip` ; un PDF
qui échoue : aucun zip, le message nomme la forme et la langue. Côté élève, la boîte de téléchargement propose « avec
réponses » (partie « Réponses ») ou « avec corrigé » (partie « Corrections », dont seules les corrections sont en
Shantell / Chiphre Math), pour les seuls exercices dont la correction est visible : l'API élève sert
`answers` **exactement** sous la condition de `correction` (`correction_visible`).

**Polices du Corrigé** (`src/lib/typst/correction-fonts.ts`) : des règles Typst encadrées de
`// <polices-du-corrige>`, posées en tête de chaque correction dans un bloc `#[ … ]` qui les borne
(`correctionInFonts` de `render-exercise.ts`, pour le Corrigé, la partie corrigé d'une fiche et la
fiche + corrigé) ; aucun gabarit n'est réécrit. `withoutCorrectionFonts` les retire.
`withCorrectionFonts` (tout le document) ne sert plus qu'à `/dev/polices` et, avec d'autres
règles (paramètre `rules`), à `/dev/polices/luciole`.
Les quatre fichiers (`static/fonts/chiphre-math-typst/`, environ 1,4 Mo) ne sont chargés que par un
compilateur à part (`src/lib/typst/compiler/correction-fonts-compiler.ts`, construit au premier
Corrigé, partagé avec `/dev/polices`) : la fiche et les Réponses ne les téléchargent pas.
`createFontsCompiler(fichiers)` construit un tel compilateur pour d'autres polices (essai Luciole).
`compileTypstDocument` choisit le compilateur d'après le document (`fontSetOf` : `standard`,
`correction`, `easy-reading`) et porte le **repli** : la compilation avec ces polices lève une
erreur → le même document recompilé sans elles, `console.error` du message Typst et
`toaster.warning` (« PDF imprimé dans la police standard : … »). `generateWorksheetTypst({ correctionFonts: false })` et
`generateStudentWorksheetTypst(…, { correctionFonts: false })` produisent ce corrigé sans polices.
Glyphes absents de Chiphre Math (`≠`, `·`, lettres calligraphiques, `″`, lettres accentuées en
mode math) et de Shantell Sans (grec en texte) : Typst prend une autre police pour ce glyphe, sans
erreur (inventaire du 2026-10-13 sur les 32 fiches en base).
Gras mathématique (`bold()` de Typst, `\mathbf` : réponses en gras d'une série figée) : chiffres
U+1D7CE…, lettres grasses U+1D400… et grasses italiques U+1D468…, tous dessinés avec Main-Bold
(manuscrit, droit, comme `\mathbf` à l'écran), depuis le 2026-11-03. Avant, la police ne les avait
pas et le PDF dessinait des **carrés vides**, sans erreur : Typst prend une autre police pour un
glyphe absent, sauf ici. `chiphre-math-gras.test.ts` lit la `cmap`. Le chemin de `ChiphreMath.ttf`
porte un `?v=` à changer à chaque reconstruction de la police (`/fonts/` est en cache 30 jours).
**Accents larges** (V380, 2026-12-26) : chapeau, tilde et flèche de vecteur ont des largeurs
successives (variantes horizontales de la table MATH, `wide_accents` dans
`build_typst_math_font.py`) : `\widehat{FMT}` et `\overrightarrow{AB}` couvrent toutes leurs lettres.
**Chiphre Math grasse** (`ChiphreMath-Bold.ttf`, graisse 700, V401, 2026-12-25) : pour une formule
écrite dans du gras ([ubumark](ubumark.md)), signes compris. Construite depuis `ChiphreMath.ttf` par
`tools/chiphre-math/src/build_typst_math_bold_font.py`, à relancer après chaque reconstruction de la
maigre : lettres et chiffres du vrai gras pris tels quels, tout le reste épaissi de 36 unités (choix
de David, parmi 24, 36 et 46). New Computer Modern a déjà sa grasse dans le compilateur.
Le `z` (et `𝑧`, `𝐳`) est dessiné à coins depuis le 2026-11-12 (`tools/chiphre-math/src/angular_z.py`) :
celui de Shantell avait l'épaule ronde du `2`, et « 2z » se lisait « 22 ».

**Noms de fichier** : tout PDF ou ZIP de fiche (fiche, corrigé, lot par élève, dossier et archive
du lot par classe) est nommé par `sanitizeForFileName` (`src/lib/worksheets/pdf-file-name.ts`) :
accents retirés (`NFKD`, « Équations » → `Equations`), tout autre caractère que lettres, chiffres,
`_` et `-` remplacé par `_`. Avant, `[^a-zA-Z0-9]` remplaçait chaque lettre accentuée
(`_quations.pdf`) et le nom de la classe entrait brut dans l'en-tête `Content-Disposition`.

**Polices** : les gabarits et le PDF élève demandent `"New Computer Modern"` ; aucun code
n'en charge côté navigateur — ce sont les polices fournies par le bundle typst.ts.
`scripts/fiches/compile-prod.mjs` charge les mêmes (les polices « text » de typst-assets, dont New
Computer Modern Math pour les formules), et rien d'autre (sa police STIX Two Math de macOS, qui
pouvait donner un glyphe absent de la prod, est retirée : L9) ; avec `--polices-corrige`, il
ajoute les trois polices du Corrigé (ci-dessus).
Une police sans un glyphe donne des carrés (cas de `n⃗`,
[journal figures-pdf](../archive/wip/figures-pdf-progress.md)).

**Figures** : courbes, figures géométriques et graphiques statistiques sont rendus en cetz depuis
la **même scène** que l'écran ; tout module qui appelle `generateTypst` pour un PDF importe
`src/lib/ubumark/generators/figure-typst-setup.ts` (c'est le cas des deux générateurs de fiche) →
[ubumark.md](ubumark.md) § Invariants. Une **ligne de code** plus large que la colonne est repliée en retrait, après une
flèche grise « ↪ » (`ubu-code`, V382 ; carnets Python compris) → [ubumark.md](ubumark.md). Un **QR code** placé par l'auteur (bloc ` ```qr `) est
dessiné par Typst lui-même, sans cetz ni registre, et compte pour une figure dans la hauteur des
cadres de réponse (`answer-frames.ts`) → [qr-codes.md](qr-codes.md). Une **horloge**
(` ```horloge `), une **opération posée** (` ```operation `, `table` Typst native, cases de
retenue non dessinées : l'élève écrit sur papier libre), une **collection** (` ```collection `),
des **pièces et billets** (` ```monnaie `) une **figure partagée en parts égales** (` ```partage `, parts coloriées grisées) un **schéma en barres** (` ```schema-barres `, traits noirs, pointillés pour la partie manquante) et un **assemblage de cubes** (` ```cubes `, faces en trois gris) sont aussi du Typst natif et comptent chacune pour une figure dans ces cadres → [ubumark.md](ubumark.md).
Des **étiquettes à ranger** (` ```ranger `) : étiquettes encadrées puis places en pointillés, Typst
natif, deux lignes dans les cadres de réponse ; en étapes (`signe: aucun`), étiquettes en colonne puis
places numérotées pleine largeur, une ligne par étiquette et une par place.
Des **éléments à associer** (` ```associer `) : deux colonnes à relier au crayon, éléments puis « • »
à gauche, « • » puis étiquettes (ordre affiché) à droite (`generateAssocierTypst`, grille Typst native) ;
une ligne par rangée dans les cadres de réponse (le plus grand des deux nombres). Un élément à bloc
d'affichage (courbe au lot 2 ; figure, tableau de variation, horloge, diagrammes… à l'outil 27) : éléments
numérotés « 1. », courbe en taille `petite`, chaque bloc ramené à 4,5 cm au plus, 7 cm pour un bloc large
(tableau de variation, droite graduée, arbre, schéma en barres) — `fitAssocierBlockTypst` : mesure à la
compilation, réduction sans jamais agrandir, boîte de la largeur maximale pour un bloc qui prend la
largeur donnée —, une figure (`FIGURE_LINES`) par rangée à bloc dans les cadres ; au corrigé d'une
série, « 1 → étiquette » (le bloc n'est pas redessiné).
Un **texte à trous** (` ```trous `) : la réserve encadrée (étiquettes dans l'ordre affiché), puis le
texte non justifié, chaque trou en pointillés de la largeur de la plus longue étiquette, numéroté en
petit devant (`generateTrousTypst`, Typst natif) ; jamais la réponse ; dans les cadres de réponse, une ligne par rangée de la réserve (6 étiquettes par
rangée, `TROUS_RESERVE_COLUMNS`) et une par ligne du texte. Au corrigé d'une série, « 1 → étiquette ; 2 → étiquette ».
Un **programme tortue** (` ```tortue `, chantier `blockly`) ne se fait pas sur papier : avec
`montrer: oui`, la figure à reproduire sur un quadrillage recadré (départ marqué d'un point), puis le
cadre « À faire sur Chiphre » ; sans, le cadre seul (`generateTortueTypst`, détail dans
[ubumark](ubumark.md)) ; une figure (`FIGURE_LINES`) dans les cadres de réponse. Un **programme de calcul**
(` ```calcul `) imprime le cadre « À faire sur Chiphre » seul (`generateCalculTypst`) et compte de même une
figure dans les cadres de réponse. Un **robot** (` ```robot `, chantier `suite-fleches`) compte une
figure dans les cadres de réponse ; le PDF dessine le quadrillage et, à produire, « Écris le code : »
et 15 cases vides (`generateRobotTypst`). Il se fait sur papier : dans une série d'automatismes
(`robotsAFiger`), l'énoncé garde le bloc sans `case:`, le corrigé le quadrillage seul (`produire:`
retirée) suivi de « Un code juste : **…** », le code de la réponse attendue sans sa scène ; une
case par robot ; bloc en retrait, cité, sans fin ou illisible → refus. Robot à exécuter
(`executer:`, outil n° 104) : le PDF écrit « Code : … » au-dessus du quadrillage et « Fais une croix
dans la case où le robot s'arrête. » dessous ; cases colorées (`couleurs:`) teintées avec leur
lettre ; au corrigé de série, `executer:` devient `arrivée:` (la case où il s'arrête, en vert, une
case colorée gardant sa teinte sous un bord vert épais) puis « Code : **…**, le robot s'arrête sur
la case verte. » ; robot ramené à son départ : pas d'`arrivée:` (refusée sur le départ), « … le
robot revient sur sa case de départ. ». Un **labyrinthe** (` ```labyrinthe `,
chantier `labyrinthe`) compte une figure dans les cadres de réponse ; le PDF dessine la grille, l'entrée
et les sorties numérotées (`generateLabyrintheTypst`), l'élève trace au crayon. Dans une série
d'automatismes (`labyrinthesAFiger`), l'énoncé garde le bloc sans `case:`, le corrigé le même bloc
(même graine) avec `solution: oui` à la place de `parcourir:` (chemin teinté) suivi de
« **Sortie N : … → …** » ; une case par labyrinthe ; mêmes refus que le robot. Une **grille à rayer**
(` ```rayer `, chantier `comptes-mere-ubu`) compte une figure ; le PDF dessine les nombres et leurs totaux en
gras (`generateRayerTypst`), l'élève barre au crayon ; `solution: oui` : les cases à rayer grisées et
barrées en diagonale (jamais un trait horizontal, confondu avec le signe moins). Série d'automatismes
(`grillesARayerAFiger`) : l'énoncé garde le bloc sans `case:`, le corrigé le même bloc (même graine) avec
`solution: oui` à la place de `rayer:` ; une case par grille ; mêmes refus. Une **grille à traverser** (` ```traverser `, chantier `peages`) compte une figure ; le PDF dessine le départ, les cases et la valeur demandée (`generateTraverserTypst`), l'élève trace au crayon. Série d'automatismes (`grillesATraverserAFiger`) : même principe, `solution: oui` à la place de `traverser:` (le bon chemin grisé, le nombre après chaque case) ; une case par grille ; mêmes refus. Des **engrenages** (` ```engrenages `, chantier `outil-engrenages`) comptent une figure ; le PDF les dessine à l'arrêt (`generateEngrenagesTypst`), sans animation ; le bloc n'a pas de case. Un **tri animé** (` ```tri `, outil n° 127) compte une figure ; le PDF dessine les barres dans l'ordre de départ (`generateTriTypst`), sans bouton ni compteur ; le bloc n'a pas de case. Une **grille yohaku** (` ```yohaku `, chantier `outil-yohaku`) compte une figure ; le PDF dessine la grille et ses totaux, cases à remplir vides (`generateYohakuTypst`). Dans une série d'automatismes (`yohakusARemplir`), l'énoncé garde le bloc sans `case:`, le corrigé le même bloc avec `solution: oui` (la solution de l'auteur ; d'autres remplissages sont justes) ; une case par grille ; mêmes refus que le robot. Une **formule de tableur** (` ```tableur `, chantier `outil-formule-tableur`) compte une figure ; le PDF dessine la feuille en `#table`, cellules `?` vides au trait épais (`generateTableurTypst`). Dans une série d'automatismes (`tableursARemplir`), l'énoncé garde le bloc sans `case:` (l'élève écrit la formule au crayon), le corrigé le même bloc avec `solution: oui` (les formules de l'auteur ; d'autres formules sont justes) ; une case par cellule `?` ; mêmes refus que le robot. Un **échiquier** (` ```echiquier `, chantier `outil-echiquier`) compte une figure ; le PDF dessine le tableau de l'auteur, ou, à construire, un tableau vide d'une ligne et d'une colonne de plus et les listes dessous (`generateEchiquierTypst`) ; avec `griser:`, la consigne « Puis hachure les lignes et les colonnes qui ne servent pas. » sous les listes, et le tableau de l'auteur hachuré sur les lignes et colonnes à griser. Dans une série d'automatismes (`echiquiersAConstruire`), l'énoncé garde le bloc sans `case:`, le corrigé le même bloc avec `solution: oui` (le tableau de l'auteur) ; une case par échiquier ; mêmes refus que le robot. Un **schéma en barres à compléter** (` ```schema-barres ` à nombres cachés `?12`, outil n° 32) : le PDF dessine un cadre vide à la place de chaque nombre caché, et les nombres avec `solution: oui` (`generateSchemaBarresTypst`) ; dans une série d'automatismes (`schemasACompleter`), l'énoncé garde le bloc sans `case:`, le corrigé le même bloc avec `solution: oui` ; une case par nombre caché ; mêmes refus que le robot. Un **motif à continuer** (` ```motif `, chantier `outil-motif-suivant`) compte une figure ; le PDF dessine les étapes données puis la grille vide de la dernière (quadrillage pour les jetons, grille de points pour les allumettes, `generateMotifTypst`). Dans une série d'automatismes (`motifsAConstruire`), l'énoncé garde le bloc sans `case:`, le corrigé le même bloc avec `solution: oui` (l'étape attendue dessinée dans la grille) ; une case par motif ; mêmes refus que le robot. Un **programme Python à écrire** (` ```python-a-ecrire `, outil 49) compte une figure ; le PDF imprime le départ en bloc de code, jamais la solution (`generatePythonAEcrireTypst`) ; une série d'automatismes le refuse comme les autres questions à programme (« question à programme (tortue, calcul, Python) »). Une
série d'automatismes refuse toute question à programme (tortue, calcul, Python), elle se fait à l'écran
(David, 2026-11-14) : « <id> : une question à programme (tortue, calcul, Python) ne peut pas entrer
dans une série d'automatismes » (`figer`, avant le compte des cases).
Un **programme Scratch** (` ```scratch `, palier 1) sort en texte brut monospace, clôture plus
longue que toute suite d'accents graves du programme (le dessin en blocs n'existe qu'à l'écran),
et compte une ligne par ligne du programme dans les cadres de réponse ; en erreur, « Programme
indisponible ».

**Version anglaise** ([journal](../archive/wip/worksheet-english-progress.md)) : la langue est
`worksheets.config.language` (`fr` par défaut), lue par `worksheetLocale`. Elle pilote **tout** le
document : contenu (`variation.translations.en` → `variation` → `shared.translations.en` →
`shared`), titre et consignes (`translations` des lignes `worksheets`, `worksheet_sections`,
`worksheet_exercises`, lus par `localizedText`), titre de chaque exercice (`exercises.translations`,
`{"en": {"title": …}}`, case « Titre en anglais » de l'éditeur, lu par `localizedExerciseTitle` :
PDF, écran de l'élève, aperçu d'affectation, corrigé), habillage (`documentLabels`), `lang` Typst
(césure, guillemets, point décimal) et date (`DATE_LOCALES`, `en-US`). Tout ce qui manque retombe
sur le français **champ par champ**. `UntranslatedExercisesNotice.svelte` liste les exercices qui
sortiraient en français (à côté de la liste des exercices, et dans l'aperçu PDF où il suit la langue
d'impression). Un titre d'exercice sans anglais n'y est **pas** compté : il retombe sur le
français, ce n'est pas un trou (David, 2026-11-25). Les écrans du prof (liste des exercices de la
fiche, gestion des corrections) et l'export d'un exercice gardent le titre français.

**Langue d'impression** (aperçu PDF du prof, `PdfPreview.svelte`) : part de la langue de la fiche et ne
change **que le PDF** — `worksheetForLocale` remplace `config.language` dans une copie de la fiche
passée au générateur ; la fiche, et ce que voient ses élèves affectés, gardent leur langue. Choix
non enregistré (David, 2026-11-12). Le lecteur du cahier public n'a pas le choix.

_Vérifié le 2026-12-19._

## `pnpm fiche:verifier`

`pnpm fiche:verifier <dossier> ["Titre"]` (`scripts/fiches/verifier-fiche.sh`) vérifie une fiche
**en rédaction** (dossier `md/`, `sol/`, `en/`, `sol-en/`, avant écriture en base) :

1. `scripts/fiches/rendu-fiche.ts` — Typst par le **vrai** `WorksheetGenerator` (gabarit
   `STUDENT_STYLE_TEMPLATE`), FR / EN × énoncé / corrigé ; signale les erreurs de formule rendues
   en texte et les mots découpés lettre par lettre (`mots-decoupes.ts` ; les chiffres d'un nombre
   surligné, `\overline{abcd}`, n'en sont pas) ;
2. `scripts/fiches/compile-prod.mjs` — compilation par le compilateur **exact** de la production
   (`@myriaddreamin/typst-ts-web-compiler` en devDependency, même version que `TYPST_VERSION`) ;
   le Typst CLI local n'est pas un témoin fiable ;
3. `scripts/fiches/debord.py` — débords de colonne (texte et tracés) ;
4. `scripts/fiches/pages-png.py` — pages en PNG, **à relire à l'œil**.

Prérequis : PyMuPDF dans un environnement Python local `.venv` sous scripts/fiches, hors dépôt (le script dit comment le créer). Outils voisins :
`scripts/fiches/regen-depuis-base.ts` (régénère des fiches **en base**, lecture seule, toutes
variantes) et `scripts/fiches/empreinte-typst.ts` (empreinte Typst de tous les textes en base, à
comparer avant / après un correctif du générateur). Mode d'emploi :
[pratiques/fiches-exercices.md § 2.4–2.7](../pratiques/fiches-exercices.md).

_Vérifié le 2026-12-08._

## Invariants

1. **Une seule erreur Typst fait échouer tout le PDF** de la fiche
   ([ADR 0004](../adr/0004-pdf-typst-et-jspdf.md)). Un générateur n'émet jamais de Typst invalide ;
   un correctif du générateur se mesure sur le contenu réel (`empreinte-typst.ts`).
2. **La version de typst.ts est une seule valeur** : `TYPST_VERSION` de `typst/compiler/typst-compiler.ts` (et, en dur, la page `dev/pdf-typst`), la
   devDependency `@myriaddreamin/typst-ts-web-compiler` et `@myriaddreamin/typst.ts` dans
   `package.json` (`0.6.1-rc5`). Changer l'une sans les autres rend `fiche:verifier` mensonger.
3. **Le numéro d'exercice** se calcule par `exercise-numbering.ts`, jamais depuis `position`.
   Un exercice imprimé se rend par `worksheets/document/render-exercise.ts`, jamais dans un
   générateur : une évolution du rendu d'un exercice ne s'écrit qu'une fois (ADR 0028).
4. **La langue est celle de la fiche** (ou la langue d'impression de l'aperçu, qui la remplace pour un PDF), pour le contenu comme pour l'habillage : pas d'exercice
   anglais sous des libellés français. Une config illisible retombe sur le français, elle génère
   quand même.
5. **Les images passent par le système de fichiers virtuel** (`/virtual/images/…`) : le WASM ne
   télécharge rien.
6. **L'accès élève est hérité, jamais distribué** (pas de ligne par élève à la publication).
7. **`server/worksheets/correction-visibility.ts` ne contrôle pas l'autorisation** : l'appelant passe d'abord par
   `resolveAssignmentAccess`.
8. **Une série figée ne suit plus son modèle** : corriger le modèle ne corrige pas la fiche ; la
   régénérer par le script.

9. **Le corrigé imprimé est toujours détaillé** ([ADR 0030](../adr/0030-type-de-fiche-decide-la-forme.md),
   qui retire le choix de la fiche de l'[ADR 0017](../adr/0017-correction-concise-et-detaillee.md),
   D11 ; `config.correction_detail` n'est plus lue). Les marqueurs de détail sont résolus **à
   l'impression**, juste avant Typst, par `correctionForPrint(…, 'detailed')`
   (`questions/correction-detail.ts`) : dans `printedCorrection` de `render-exercise.ts`, commun au
   PDF du prof, à celui de l'élève et à l'aperçu markdown de `PdfPreview.svelte`. Le PDF d'un
   exercice seul (`exercise-typst-generator.ts`, sans fiche) imprime la version détaillée, et sa
   catégorie par `exerciseCategoryLabel` (« Technique » pour l'ancien `automatisme`, ADR 0058 ;
   même libellé dans `ExercisePreview` et `ExerciseSelector`). Une série d'automatismes **garde** ses marqueurs de détail ; les
   écrans qui affichent un corrigé d'exercice montrent la version détaillée (`detailedCorrection`).
   Aucun marqueur brut n'atteint Typst. Encadrés et détails en ligne mis en forme au PDF : voir
   [ubumark.md](ubumark.md) (« Détails d'une correction au PDF »). Tests : `src/lib/worksheets/__tests__/correction-imprimee.test.ts`.
   Texte coloré `[texte]{.orange}` ([ADR 0042](../adr/0042-texte-colore-dans-la-prose.md)) : imprimé
   dans la variante claire du nom (celle des figures), paragraphes et cellules de tableau compris ;
   une classe inconnue donne du texte normal (détail dans [ubumark.md](ubumark.md), « Marquages »).
   (Ce texte coloré : non vérifié le 2026-12-08, relève d'ubumark.)

10. **Un type de fiche a un seul libellé**, en langage courant (« Fiche d'exercices »,
    « Évaluation écrite », « Devoir maison », « Examen blanc » ; décision de David du 2026-10-12,
    libellés de l'ADR 0030, pas de lore dans les étiquettes de type) : la table `WORKSHEET_TYPE_LABELS` de
    `src/lib/utils/worksheet-type-labels.ts`, lue par l'écran (prof et élève) et par le PDF
    français. Garde : `src/lib/utils/__tests__/type-de-fiche-controle.test.ts`, qui refuse aussi
    toute table recopiée.

_Vérifié le 2026-12-21._

## Comment étendre

- **Un bloc ubumark de plus dans le PDF** : son générateur Typst dans
  `src/lib/ubumark/generators/` → [ubumark.md](ubumark.md). Rien à faire côté fiche.
- **Un champ de config** : `WorksheetConfig` (`src/lib/types/worksheets.ts`), Zod
  (`worksheetConfigObjectSchema` dans `src/lib/server/validation/worksheets.ts`), `asWorksheetConfig`,
  puis le générateur (placeholder `{{#if show_x}}` pour les gabarits).
- **Un libellé d'habillage** : `DocumentLabels` dans `src/lib/typst/labels.ts`, **dans les deux
  langues** (`src/lib/typst/templates/__tests__/template-localisation.test.ts`).
- **Un gabarit intégré** : `src/lib/typst/templates/default-templates.ts` (id fixe dans
  `DEFAULT_TEMPLATE_IDS`, `{{lang}}` dans `#set text`), puis `DEFAULT_TEMPLATES`.
- **Une langue** : `CONTENT_LOCALES` (`src/lib/types/locale.ts`), `DATE_LOCALES`, `TYPST_LANGS`,
  `documentLabels`.
- **Toucher l'accès ou la correction** : migration + tests d'intégration
  (CLAUDE.md § Base de données) ; poser d'abord la question d'accès.

_Vérifié le 2026-12-08._

## Tests

- `src/lib/typst/` : générateur (`generators/__tests__/worksheet-generator.test.ts`,
  `base-generator.test.ts`), gabarits (`templates/__tests__/render-template.test.ts`,
  `template-localisation.test.ts`), `__tests__/labels.test.ts`,
  `service/__tests__/typst-service.test.ts`, `cache/__tests__/typst-cache.test.ts`,
  `utils/__tests__/typst-utils.test.ts`.
- `src/lib/worksheets/document/__tests__/` : `worksheet-document.test.ts` (deux adaptateurs, même
  document, même Typst d'exercice ; garde des corrections non visibles),
  `deux-pdf-meme-exercice.test.ts` (les écarts corrigés au lot 1, des deux côtés).
- Suites du mélange (D6) : `server/worksheets/__tests__/copy-numbering.test.ts`,
  `server/__tests__/auto-notifications-signalement.test.ts`, `numero-copie.test.ts` des deux
  routes de signalements, `ancre-exercice.svelte.test.ts` (fiche de l'élève),
  `eleve-depuis-adresse.svelte.test.ts` et `page-server-eleve.test.ts` (aperçu),
  `liens-copie.svelte.test.ts` (page du signalement), `CorrectionManager-copie-eleve.svelte.test.ts`,
  `numero-copie-eleve.test.ts` et `onglet-signalements-numero.svelte.test.ts` (côté élève),
  `vue-prof-individualisee.test.ts` / `.svelte.test.ts` (aperçu), `student-worksheet-typst-avertissement.test.ts`,
  `avertissement-copie-individuelle.test.ts` (Typst), `melanger-sections-retire.svelte.test.ts`.
- Copies par élève (lot 5) : `src/lib/worksheets/__tests__/copies-par-eleve.test.ts`, la page
  (`copies/__tests__/page-server.test.ts`, `copies-par-eleve.svelte.test.ts`), le bouton
  (`preview/__tests__/bouton-copies-par-eleve.svelte.test.ts`), intégration
  `copies-par-eleve-destinataires` (archivé exclu, élève refusé).
- `src/lib/worksheets/__tests__/` : `exercise-numbering.test.ts`, `student-worksheet-typst.test.ts`,
  `serie-automatismes.test.ts` (et `-choix`, `-tableau-signes`, `-tracer`, `-placer`, `-boite`, `-expression`, `-associer`, `-trous`, `-ranger`, `-gestes-ecole`), `exercise-edit-link.test.ts`.
- Serveur : `src/lib/server/worksheets/__tests__/assignment-access.test.ts` ; `src/lib/server/validation/__tests__/worksheet-language.test.ts` ;
  `src/lib/types/__tests__/worksheet-translations.test.ts` ;
  `src/routes/api/worksheets/[id]/assignments/__tests__/closed-class.test.ts`.
- Rendu Typst des blocs : `src/lib/ubumark/generators/__tests__/` et
  `src/lib/ubumark/__tests__/figure/` (voir [ubumark.md](ubumark.md)).
- Intégration (`tests/integration/`) : accès et distribution
  (`worksheet-access-distribution-paths`, `worksheet-assignment-voies`,
  `eleve-inscrit-apres-publication`, `archived-member-worksheet-access`,
  `archived-member-reads-past-worksheets`, `worksheet-seconde-classe`,
  `fiche-partagee-restreinte`), chapitres (`chapter-worksheets-rls`,
  `chapter-worksheet-publish-distributes`), cahier (`worksheet-by-share-token`), instances
  (`worksheet-instance-not-writable-by-student`), numéro (`worksheet-exercise-number`),
  signalements (`worksheet-report-bonus`).

Une trentaine de tests compilent du Typst par le compilateur de la production (typst.ts, hors réseau),
par exemple `worksheets/document/__tests__/texte-du-prof-typst.test.ts`,
`typst/generators/__tests__/titre-pied-de-page.test.ts` et les `*-typst-compilation.test.ts` de
ubumark ; la compilation d'une fiche réelle, elle, se vérifie par `pnpm fiche:verifier`.

_Vérifié le 2026-12-08._

## Décisions

- [ADR 0004](../adr/0004-pdf-typst-et-jspdf.md) — Typst WASM dans le navigateur pour fiches et
  carnets, jsPDF pour le tableau blanc (`src/lib/whiteboard/core/pdf-export.ts`) ; WeasyPrint et
  print-CSS écartés.
- [ADR 0011](../adr/0011-fiche-d-automatismes-figee-par-graine.md) — fiche d'automatismes :
  instances figées par une graine, créée par script.
- [ADR 0005](../adr/0005-publication-par-element-acces-herite-de-la-classe.md) — publication par
  élément, accès hérité de la classe (fiches dans un chapitre).
- [ADR 0002](../adr/0002-mono-professeur-ecole-frontiere-sociale.md) — mono-professeur.
- [ADR 0017](../adr/0017-correction-concise-et-detaillee.md) — correction concise / détaillée.
- [ADR 0030](../adr/0030-type-de-fiche-decide-la-forme.md) — le type de fiche décide de l'en-tête ;
  options d'affichage retirées, corrigé PDF toujours détaillé.

_Vérifié le 2026-12-08._

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

_Vérifié le 2026-12-08._
