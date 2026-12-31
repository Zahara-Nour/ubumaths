---
rubrique: eleves
couvre:
  - 'src/lib/whiteboard/**'
  - 'src/lib/slides/**'
  - 'src/lib/components/google/**'
  - 'src/lib/server/google/**'
  - src/lib/server/kanban.ts
  - 'src/lib/server/validation/{kanban,google,whiteboard-drive,whiteboard-templates}.ts'
  - src/lib/types/google.ts
  - src/lib/utils/google-oauth-error.ts
  - 'src/routes/(protected)/whiteboard/**'
  - 'src/routes/(protected)/organisation/kanban/**'
  - 'src/routes/(protected)/dev/diaporama/**'
  - 'src/routes/(protected)/dashboard/teacher/google/**'
  - 'src/routes/(protected)/dashboard/teacher/settings/google/**'
  - 'src/routes/(protected)/dashboard/student/{classroom,devoirs,materials}/**'
  - 'src/routes/api/whiteboard/**'
  - 'src/routes/api/organisation/kanban/**'
  - 'src/routes/api/google/**'
  - 'src/routes/api/constructions/**'
  - 'src/routes/api/student/{shared-coursework,shared-materials}/**'
  - 'src/routes/api/teacher/categories/**'
verifie: 2026-12-08
---

# Les outils de classe du prof : tableau blanc, diaporamas…

> Six outils périphériques, sans doc jusqu'ici. Écrit depuis le code, le schéma
> (`supabase/migrations/20260616220000_baseline_schema.sql` et suivantes) et un comptage
> en lecture seule de la prod (2026-10-10, non revérifié). Revérifiée en entier le 2026-12-08 (`verifie:`).

## En clair

### Ce que ça fait

Cette page regroupe des outils qui ne sont ni des exercices ni du suivi d'élèves. Deux servent en
classe, le **tableau blanc** et le **moteur des diaporamas** ; un sert à l'admin, le **kanban** ;
trois ne sont plus là, ou plus allumés : **Google Classroom**, l'**ancien tableur** et l'**ancien
moteur de constructions**.

**Le tableau blanc** (lien « Tableau blanc » du menu, prof seulement) est une feuille à projeter pour
écrire un cours, sur plusieurs pages. À l'ouverture, s'il n'y a rien à reprendre, une fenêtre
« Choisir un modèle » propose un fond de page : quadrillage, papier ligné ou pointé, repère, grilles
de géométrie… Le prof peut marquer ses modèles favoris (étoile) et en créer d'autres (« Créer »).

<!-- capture: /whiteboard compte=prof -->

![Le tableau blanc à l'ouverture : la fenêtre « Choisir un modèle », avec les fonds de page proposés](images/outils-prof-tableau-blanc.webp)

La barre d'outils, en bas, propose de quoi écrire et dessiner :

- **stylo, feutre, surligneur, gomme**, trois couleurs à portée de main et une couleur au choix ;
- **formes** (ligne, rectangle, cercle, flèche, polygones, étoile) : une flèche accrochée à une
  forme la suit quand on la déplace ;
- **texte**, où l'on peut écrire des formules ;
- **instruments** à poser sur la page : règle, rapporteur, équerre ;
- **pointeur laser**, en point fixe ou avec une traînée qui s'efface ;
- **sélection** (déplacer, grouper, aligner) et **main** pour déplacer la vue ;
- **annuler / rétablir**, et le réglage de la **page** (format A4, A4 paysage, A3…, fond, grille).

En haut : le panneau « Fichiers », l'ajout d'une page, le zoom, la page précédente et suivante, les
miniatures des pages et le plein écran. Le panneau « Fichiers » importe une **image** (ou on la colle)
et un **PDF**, qui devient le fond des pages : un énoncé à annoter, avec ou sans marge pour écrire
(« PDF » ou « PDF+ »).

**Où vont les tableaux** : nulle part sur le site. Le tableau en cours est gardé **dans le
navigateur** de l'ordinateur, une minute après la dernière modification et à la fermeture de la
page. Au retour, le dernier tableau se rouvre tout seul ; les neuf précédents se retrouvent dans
« Fichiers ». Pour le garder vraiment, « Local » télécharge un fichier (un tableau sans titre
demande d'abord son nom, dans une fenêtre du site) que « Ouvrir » recharge ; « Export » en fait une image PNG ou un PDF, de la page en cours, de toutes ou de certaines (une
image SVG : la page en cours seulement), avec ou sans les instruments et les annotations. Seuls les **modèles de page** sont
enregistrés sur le site, et donc les mêmes d'un ordinateur à l'autre.

**Le moteur des diaporamas** n'a pas de page à lui : il fait défiler, une à une, les questions d'une
série projetée « En classe » (voir la doc des évaluations) et les cellules d'un carnet Python en
mode « Présentation ». On avance aux flèches du clavier, à la barre d'espace ou d'un balayage du
doigt.

**Le kanban** (« Suivi du site » dans le menu de l'admin) : des tableaux de cartes rangées en
colonnes, que l'on fait glisser d'une colonne à l'autre, avec des étiquettes, une échéance et des
personnes assignées. Un tableau est personnel, ou partagé avec une classe (le prof le crée, les
élèves de la classe le voient). Un minuteur **Pomodoro** (temps de travail, pauses courtes et
longues) est rangé à côté. Seul l'admin a un lien : un prof ou un élève n'y arrive qu'en tapant
l'adresse.

**Google Classroom** est éteint : ni le prof ni l'élève n'en voient plus rien (partage de devoirs et
de documents, envoi d'un tableau blanc vers Classroom, enregistrement sur Google Drive).

### Comment s'en servir

- **Le prof, en classe** : « Tableau blanc » dans le menu, choisir un fond, écrire. Le tableau se
  retrouve tel quel en revenant sur la page **depuis le même ordinateur et le même navigateur**.
  Pour le garder ou le rouvrir ailleurs : « Fichiers », puis « Local » (un fichier sur l'ordinateur)
  ou « Export » (PDF, à distribuer aux élèves par exemple).
- **Le prof, avec un énoncé** : « Fichiers », puis « PDF+ », et il annote l'énoncé page par page.
- **Le prof, une série au tableau** : la forme « En classe » d'une série (doc des évaluations) ; le
  diaporama s'y règle tout seul.
- **L'élève** : le tableau blanc lui est refusé. Du kanban, il ne voit que les tableaux partagés
  avec sa classe, et seulement s'il en tape l'adresse : aucun lien n'y mène.
- **L'admin** : « Suivi du site » pour ses tableaux de suivi ; le tableau blanc s'ouvre aussi pour
  lui, mais seulement par son adresse (`/whiteboard`).

### Les décisions et pourquoi

- **Le tableau blanc est réservé au prof** (2026-10-11) : c'est un outil de projection, pour une
  personne à la fois. Un tableau partagé en direct avec les élèves serait une autre fonctionnalité,
  à penser avec un projet de visio.
- **Google Classroom est éteint, pas supprimé** (2026-08-27) : l'école a quitté Google. Tout ce qu'il
  faut est gardé, et le rallumer est un seul réglage.
- **Google Drive suit le même sort, sans faire partie de Classroom** (2026-10-11) : Drive est un
  outil à part, mais la connexion à Google passait par Classroom ; Classroom éteint, Drive est
  devenu inatteignable, et son bouton est masqué.
- **L'ancien tableur est retiré** (2026-10-24) : la grille de la vue Données de l'Atelier le
  remplace (formules, import et export de tableaux, mise en forme). Ses données ont été supprimées
  le lendemain : un seul tableur d'élève, de 2025.
- **L'ancien moteur de constructions est retiré** (2026-11-28) : plus aucune construction n'était
  écrite avec lui. Ses instruments (règle, rapporteur, équerre) vivent désormais dans le tableau
  blanc.
- **L'annotation des diapositives est gardée** (2026-10-11) : dessiner par-dessus une diapositive
  marche, mais seulement sur les pages de démonstration ; la brancher sur les séries en classe ou
  les carnets serait un choix à faire.

### Ce qu'on pourrait améliorer

- **Un tableau ne suit pas le prof d'un ordinateur à l'autre** : seul le fichier téléchargé le
  permet. Un enregistrement sur le site, ou le retour de Drive, serait à décider.
- **Annoter une série projetée « En classe »** : le moteur le sait déjà faire (voir plus haut).
- **Le kanban n'a de lien que pour l'admin**, et son lien dit « Suivi du site » quand la page dit
  « Mes tableaux Kanban ».

## État d'un coup d'œil

| Outil                  | Route                                  | Lien dans l'interface                       | Données en prod (2026-10-10)                 | État                         |
| ---------------------- | -------------------------------------- | ------------------------------------------- | -------------------------------------------- | ---------------------------- |
| Tableau blanc          | `/whiteboard`                          | « Tableau blanc » (Header, Sidebar), prof   | 11 modèles ; documents hors base             | **vivant**                   |
| Diaporamas (UbuSlides) | aucune propre (bibliothèque)           | via le notebook Python et `ClassroomSeries` | aucune table                                 | **vivant** (bibliothèque)    |
| Tableur (V4)           | `/spreadsheet` → `/atelier` (308)      | aucun                                       | table supprimée le 2026-10-25                | **retiré** le 2026-10-24     |
| Kanban                 | `/organisation/kanban`                 | « Suivi du site », menu **admin** seul      | 2 tableaux, 3 cartes (mai 2026)              | vivant, usage interne        |
| Google Classroom       | `/dashboard/teacher/settings/google` … | masqués (`GOOGLE_CLASSROOM_ENABLED`)        | 1 intégration, 3 cours (derniers en 2025-12) | **éteint**, plomberie gardée |

---

## 1. Tableau blanc (`src/lib/whiteboard/`)

### À quoi ça sert

Un tableau interactif multipage pour écrire un cours : stylo, surligneur, gomme, formes
(style « dessiné main » via roughjs), flèches liées aux formes, blocs de texte avec LaTeX,
images, fond PDF importé, instruments (règle, rapporteur, équerre), pointeur laser,
annotations, export PNG / SVG / PDF, modèles de page.

### Carte du code

| Fichier                                                | Rôle                                                                                                                                                                                                                                                            |
| ------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/routes/(protected)/whiteboard/+page.svelte`       | Page : monte `<Whiteboard />` ; le `+page.server.ts` admet le prof et l'admin (élève refusé, D5)                                                                                                                                                                |
| `src/lib/whiteboard/index.ts`                          | Point d'entrée public du module                                                                                                                                                                                                                                 |
| `src/lib/whiteboard/components/Whiteboard.svelte`      | Composant racine (outils, calques, panneaux)                                                                                                                                                                                                                    |
| `src/lib/whiteboard/stores/whiteboard.svelte.ts`       | `whiteboardStore` (≈ 5 700 lignes, runes) : document, outils, sélection, historique, autosave                                                                                                                                                                   |
| `src/lib/whiteboard/types/document.ts`                 | Modèle : `WhiteboardDocument`, `Page`, `WhiteboardElement`, `UBW_FILE_VERSION`                                                                                                                                                                                  |
| `src/lib/whiteboard/types/file-format.ts`              | Schémas Zod du fichier (`whiteboardDocumentSchema`, `validateDocument`)                                                                                                                                                                                         |
| `src/lib/whiteboard/core/`                             | Géométrie pure : `hit-testing.ts`, `snapping.ts`, `binding*.ts`, `elbow-routing.ts`, `curved-path.ts`, `history.svelte.ts` (`createHistoryManager`, 50 pas), `stroke-smoothing.ts` (perfect-freehand), `rough-renderer.ts`, `pdf-export.ts`, `serialization.ts` |
| `src/lib/whiteboard/utils/`                            | `file-operations.ts` (`.ubw`), `pdf-loader.ts`, `image-loader.ts`, `sync-state.ts` (état Drive)                                                                                                                                                                 |
| `src/lib/whiteboard/services/`                         | `template-service.ts` (modèles), `drive-sync.ts` (Google Drive)                                                                                                                                                                                                 |
| `src/lib/whiteboard/components/InstrumentLayer.svelte` | Instruments `Ruler`, `Protractor`, `SetSquare` de `components/instruments/` (venus de l'ancien moteur de constructions, §5)                                                                                                                                     |
| `src/lib/whiteboard/components/FileDrawer.svelte`      | Tiroir de fichiers : local, Drive et export Classroom (tous deux masqués par le drapeau, sans appel aux routes Google). Drive et export présélectionnent la classe en cours, cours particulier d'abord (`findCurrentClass`)                                     |
| `src/routes/api/whiteboard/`                           | `templates/` (modèles, favoris), `drive/` (list, load, save, folder, autosave, thumbnail), `classes-for-drawer`, `classes-with-course`, `export-to-classroom`                                                                                                   |

### Modèle et persistance

- Un **document** = `pages[]` + `currentPageIndex` + état des instruments + modèle par défaut.
  Une **page** porte ses `elements` (union `StrokeElement | ShapeElement | TextBlockElement |
ImageElement | GroupElement`), un fond uni, une surcouche optionnelle (image ou PDF) et ses
  `annotations`.
- **Aucune table ne stocke les documents.** Trois lieux :
  1. fichier local `.ubw` (JSON versionné, `UBW_FILE_VERSION = 1`) ;
  2. **autosave en localStorage** (clés `chiphre-whiteboard-autosave-<id>`, 60 s après la
     dernière modification, 10 documents au plus) ;
  3. Google Drive (`/api/whiteboard/drive/*`, prof seulement) — **inatteignable aujourd'hui** :
     la connexion passe par `/dashboard/teacher/settings/google`, qui redirige tant que
     `GOOGLE_CLASSROOM_ENABLED` est `false` (§6).
- Tables : `whiteboard_templates` (modèles de page, 11 en prod ; écriture prof/admin),
  `user_whiteboard_template_favorites`, `whiteboard_export_counters` (numéro du jour par
  classe, via la RPC `get_next_export_counter`, appelée seulement par `export-to-classroom`).

### Invariants

- Tout fichier lu (local ou Drive) passe par `validateDocument` / le schéma Zod avant d'entrer
  dans le store.
- Le document est immuable (`readonly`) : chaque geste produit un nouvel état, empilé dans
  l'historique (annuler / refaire).
- Les routes Drive et Classroom exigent `requireRole(locals, 'teacher')`.

### Tests

28 fichiers unitaires : `src/lib/whiteboard/__tests__/` (store, sélection, historique,
sérialisation, import PDF / image, export, formes, lissage…), `src/lib/whiteboard/core/__tests__/`
(liaisons, routage coudé, extension de page), `src/lib/whiteboard/types/__tests__/binding-schema.test.ts`.
Pas de test d'intégration (aucune RLS propre en jeu hors modèles).

---

## 2. Diaporamas — UbuSlides (`src/lib/slides/`)

### À quoi ça sert

Un moteur de présentation à la reveal.js, en Svelte 5 : diapositives en grille 2D
(horizontal / vertical), fragments, transitions, navigation clavier / balayage / ancre d'URL,
défilement automatique. ≠ le **Deck** de révision SRS (voir CONTEXT.md).

### Carte du code

| Fichier                                          | Rôle                                                                                                                                                                                                                                          |
| ------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/lib/slides/index.ts`                        | Exports : `Deck`, `Slide`, `UbuMarkSlide`, `AnnotatableSlide`, `WhiteboardSlide`…                                                                                                                                                             |
| `src/lib/slides/core/Deck.svelte`                | Conteneur : contexte, clavier, mise à l'échelle, transitions ; `holdOnExpire` : à la fin du compte d'une diapositive, pause au lieu d'avancer ; `isFullscreen` / `toggleFullscreen` (F) valent aussi quand la page entière est en plein écran |
| `src/lib/slides/stores/deckStore.svelte.ts`      | `createDeckStore` : position `{ h, v, f }`, navigation ; `right()` / `left()` (→, ←, boutons, balayage) : un fragment d'abord, puis l'horizontale                                                                                             |
| `src/lib/slides/stores/autoSlideTimer.svelte.ts` | `createAutoSlideTimer` : défilement automatique                                                                                                                                                                                               |
| `src/lib/slides/navigation/hash.ts`              | `parseHash` / `formatHash` / `syncHashEffect` : position dans l'URL                                                                                                                                                                           |
| `src/lib/slides/actions/`                        | `keyboard.ts`, `swipe.ts`, `editableTarget.ts` (`isFromEditableField`)                                                                                                                                                                        |
| `src/lib/slides/core/config.ts`                  | `defaultConfig`, `mergeConfig`                                                                                                                                                                                                                |
| `src/lib/slides/core/slide-theme.ts`             | `slideColorScheme` : thème du contenu d'une diapositive d'après son fond (ou sa prop `theme`)                                                                                                                                                 |
| `src/lib/slides/transitions/`                    | slide, fade, zoom, convex, concave                                                                                                                                                                                                            |

### Consommateurs (seuls points d'entrée)

- `src/lib/components/notebook/presentation/NotebookPresentation.svelte` — mode présentation
  du notebook Python (`/python-notebook/[id]/present`) : `Deck`, `Slide`, `UbuMarkSlide`.
- `src/lib/components/test/ClassroomSeries.svelte` — série de questions projetée en classe,
  montée par `QuestionPreviewTabs.svelte` et `/automaths/test` ; se sert de `holdOnExpire` pour
  « Pause à la fin du temps » (cf. `docs/systeme/evaluations.md`).
- `/dev/diaporama` (`src/routes/(protected)/dev/diaporama/`, admin seul, ex-`/slides/demo`,
  `/slides/demo-embedded` et `/slides/test-transitions`) — `DemoDeck.svelte` démontre tout le
  moteur (transitions, fragments, arrière-plans, code, UbuMark, case choix en `FlashCard`, annotation,
  tableau blanc), affiché en plein écran (conteneur fixe) ou dans un cadre de 4 tailles
  (`fullscreen: false`, `minScale: 0.5`) ; `TransitionsDeck.svelte`, une diapositive par
  transition. Pas de `+layout@` : il sauterait le `+layout.server.ts` de `/dev`, donc la garde en
  navigation côté client.
- `/demo/diaporama` (`src/routes/(public)/demo/diaporama/`, vitrine publique, PR 6i-c du chantier
  demo-debug) — 13 diapositives dans un cadre : voir
  [utilitaires-et-demos.md](utilitaires-et-demos.md).

**Annotation des diapositives.** `AnnotatableSlide` (couche de dessin sur n'importe quelle
diapositive) et `WhiteboardSlide` (une page du tableau blanc en diapositive, annotable) sont les
**seuls** à allumer la barre d'annotation (`slideAnnotationStore.setAvailable(true)`) ;
`Deck.svelte` ne l'affiche que si elle est allumée. Seules les deux démos les montent : ni les
carnets ni les séries en classe ne proposent l'annotation. Ce n'est **pas du code mort** (décision
de David, 2026-10-11) : les retirer couperait l'unique point d'entrée de la barre, du store et de
`SlideAnnotationLayer`.

### Invariants

- Une touche tapée dans un champ éditable ne déplace jamais le diaporama
  (`isFromEditableField`, testé par `inputFilter.svelte.test.ts`).
- Les flèches de navigation du `Deck` suivent le thème : flèche `--color-foreground` sur une
  pastille `--color-background`, visibles sur le fond du thème (carnets, séries en classe) comme
  sur une diapositive sombre (testé par `Deck.fleches.svelte.test.ts`).
- **La couleur du contenu suit le fond de la diapositive** (`slideColorScheme`, PR 6i-b du
  chantier demo-debug) : un fond de couleur unie lisible (`#rgb`, `#rrggbb`, `rgb()`, `white`,
  `black`) donne son thème par sa luminance ; la prop `theme="clair" | "sombre"` l'impose (utile sous
  un dégradé ou une image). La diapositive pose alors `color-scheme`, et les couleurs `light-dark()`
  du site basculent pour tout son contenu (texte, tableaux, blocs ubumark), quel que soit le thème
  du site. Sans fond, elle suit le site (couleur `--color-foreground`) ; sous un dégradé, une image,
  une vidéo ou une page sans `theme`, le texte reste blanc, comme avant. `AnnotatableSlide` et
  `WhiteboardSlide` relaient `theme`. Un `theme` sans fond s'applique aussi : il doit accompagner
  un fond peint par le parent. Bordures de tableau et fond des blocs de code d'une `UbuMarkSlide`
  sont tirés de `--color-foreground` (`color-mix`), lisibles dans les deux thèmes. Testé par `slide-theme.test.ts` et
  `UbuMarkSlide.theme.svelte.test.ts` ; `UbuMarkSlide.couleur.svelte.test.ts` garde la formule en
  bloc de la couleur du texte sur le fond du thème (carnets).
- **Une `UbuMarkSlide` trop grande se réduit pour tenir**, sans jamais grossir : contenu à largeur
  fixe (celle de la diapositive), échelle `min(1, hauteur dispo / hauteur, largeur dispo / largeur)`
  remesurée par `ResizeObserver` (formules et figures se rendent après coup). Plancher
  `MIN_FIT_SCALE` = 0,5 : au-delà, la diapositive défile (le haut reste visible, `safe center`).
  Concerne aussi les cellules longues de la présentation des carnets, avant coupées. Un tableau
  trop large défile dans son propre cadre (`TableNode`), sans être coupé. Sous la réduction, un
  cercle trigo interactif lit la souris en unités de son dessin (voir `ubumark.md`).
- Quand la barre d'annotation disparaît (on quitte la diapositive annotable), le focus revient au
  deck si le dernier focus était dans la barre et qu'il n'est allé nulle part ailleurs (`<body>`) :
  le clavier pilote toujours le diaporama, et un champ focalisé hors de la barre garde son focus
  (`returnFocusOnRemove`, testé par `Deck.annotation.svelte.test.ts`).
- **Marqueur de fragment d'une `UbuMarkSlide`** : une ligne (paragraphe, élément de liste, titre)
  terminée par ` ->` devient un fragment, le marqueur disparaît. Une ligne qui finit par une
  formule rend `->` dans un nœud de texte à part, sans espace devant : reconnu aussi, à condition
  qu'il termine la ligne (une flèche au milieu reste une flèche). Testé par
  `UbuMarkSlide.fragments.svelte.test.ts`.
- Pas de persistance : la position vit dans le store et l'URL.

### Tests

`src/lib/slides/stores/__tests__/` (`deckStore`, `autoSlideTimer`),
`src/lib/slides/core/__tests__/Deck.autoSlide.svelte.test.ts`,
`src/lib/slides/core/__tests__/Deck.annotation.svelte.test.ts`,
`src/lib/slides/core/__tests__/UbuMarkSlide.couleur.svelte.test.ts`,
`src/lib/slides/core/__tests__/UbuMarkSlide.theme.svelte.test.ts`,
`src/lib/slides/core/__tests__/UbuMarkSlide.fragments.svelte.test.ts`,
`src/lib/slides/core/__tests__/slide-theme.test.ts`,
`src/lib/slides/core/__tests__/Deck.fleches.svelte.test.ts`,
`src/lib/slides/actions/__tests__/inputFilter.svelte.test.ts`,
`src/lib/slides/actions/__tests__/keyboard.svelte.test.ts`.

---

## 3. Tableur V4 — retiré le 2026-10-24

Le tableur 20 × 20 à moteur de formules dédié (module `spreadsheet` de `src/lib`, page `/spreadsheet`,
API `/api/spreadsheets`) est **retiré** sur décision de David : la grille de la vue Données de
l'atelier le remplace (formules calculées par mathAST, CSV, mise en forme ; voir
[atelier.md](atelier.md)). `/spreadsheet` et `/spreadsheet/<id>` mènent à `/atelier` en 308
(`src/lib/server/redirectHandle.ts`). Ce que l'atelier ne reprend pas (NON, SIERREUR, fonctions
de texte, VAR, MODE…) : [atelier-tableur-progress.md](../archive/wip/atelier-tableur-progress.md).

**Table supprimée** le 2026-10-25, après le `deploy:prod` v0.47.0 qui livre ce retrait, sur
décision de David : migration `20261025230000_drop_spreadsheets.sql` (la table et sa fonction de
trigger ; 1 ligne perdue, le tableur d'un élève modifié le 2025-12-05). Test :
`tests/integration/drop-spreadsheets.test.ts`. Le code retiré se relit dans l'historique git
(commit parent du retrait).

---

## 4. Kanban (`kanban_*`)

### À quoi ça sert

Des tableaux de cartes en colonnes. Deux sortes : **personnel** (`class_id` nul) ou **de
classe** (visible des membres actifs de la classe). Lien « Suivi du site » dans le menu
**admin** seulement (`src/lib/config/dashboard-nav.ts`) ; un prof ou un élève n'y arrive que
par l'URL. `/organisation` redirige vers `/organisation/kanban` (même section : pomodoro).

### Carte du code

| Fichier                                                 | Rôle                                                                                                                         |
| ------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `src/routes/(protected)/organisation/kanban/`           | Liste des tableaux, `CreateBoardDialog.svelte`                                                                               |
| `src/routes/(protected)/organisation/kanban/[boardId]/` | Tableau : colonnes, cartes (glisser-déposer), édition, étiquettes, assignés ; `api.ts` client                                |
| `src/lib/server/kanban.ts`                              | `getAccessibleBoards`, `getBoardWithContent`, `assertBoardOwner`, `assertBoardAccess`, `isClassTeacher`, `rateLimitResponse` |
| `src/lib/server/validation/kanban.ts`                   | Schémas Zod (`createBoardSchema`, `createCardSchema`, `tagColorSchema`…)                                                     |
| `src/routes/api/organisation/kanban/`                   | `boards`, `columns`, `cards`, `tags` (REST)                                                                                  |

### Modèle

`kanban_boards` (`owner_id`, `class_id`) → `kanban_columns` → `kanban_cards` (description en
ubumark ≤ 50 000 caractères, `due_date`) ; `kanban_tags` par tableau, jonctions
`kanban_card_tags` et `kanban_card_assignees`. `position` est un `double precision`
(indexation fractionnaire : déplacer une carte ne réécrit qu'une ligne).

### Invariants

- **RLS** : le propriétaire gère son tableau ; un tableau de classe est lisible par le prof et
  les **membres actifs** (leurs noms viennent de `fetchPeerProfiles` ; `is_class_member`, actif seulement depuis
  `supabase/migrations/20260915400000_is_class_member_actif_seulement.sql`) ; on n'assigne
  qu'un membre actif (`supabase/migrations/20260915420000_assignation_kanban_membre_actif.sql`).
- La RLS échoue en silence : les routes appellent `assertBoardOwner` / `assertBoardAccess`
  d'abord pour rendre un 403 / 404 explicite.
- Mono-prof : `isClassTeacher` est un test de rôle (prof ou admin), plus d'appartenance.

### Tests

Intégration : `tests/integration/kanban-rls.test.ts`, `tests/integration/kanban-membre-archive.test.ts`,
`tests/integration/assignation-kanban-membre-actif.test.ts`. Unitaires :
`src/routes/api/organisation/kanban/__tests__/api-routes.test.ts`, glisser-déposer
`kanban-dnd.svelte.test.ts` (sous `[boardId]/__tests__/`).

---

## 5. Ancien moteur de constructions (retiré)

Le moteur **d'avant le DSL** (src/lib/constructions (sans « -v2 »), scripts en JSON plat, convertisseur XML
→ JSON) est retiré depuis le 2026-11-28 (écart M38) : la prod n'avait plus aucune construction
au format JSON. Le système actuel est `constructions-v2` + `geometry-core`
([geometrie/README.md](geometrie/README.md)) ; son convertisseur XML InstrumenPoche → DSL
(`/constructions/conversion`) est retiré depuis le 2026-12-10. `src/routes/api/constructions/` (liste, création, `[id]`) est l'API de ce système actuel, pas de
l'ancien ; création et modification y refusent un script DSL vide ou fait d'espaces (400, L165). Deux morceaux gardés, déplacés :

| Morceau                                        | Nouvelle place                               | Utilisé par                                            |
| ---------------------------------------------- | -------------------------------------------- | ------------------------------------------------------ |
| Instruments `Ruler`, `Protractor`, `SetSquare` | `src/lib/whiteboard/components/instruments/` | `InstrumentLayer.svelte`                               |
| `JsonEditor.svelte` (éditeur JSON générique)   | `src/lib/components/JsonEditor.svelte`       | `QuestionTemplateForm.svelte` (formulaire de question) |

---

## 6. Google Classroom (`src/lib/server/google/`)

### État : éteint

`GOOGLE_CLASSROOM_ENABLED = false` (`src/lib/config/google-classroom.ts`) depuis que l'école
a quitté le domaine Google Workspace. Le drapeau masque les entrées de l'interface
(bouton de `/dashboard/teacher/classes`, export Classroom du `FileDrawer`) et fait
rediriger vers `/dashboard` les pages `dashboard/teacher/settings/google`,
`dashboard/student/classroom`, `dashboard/student/devoirs`, `dashboard/student/materials`.
`/dashboard/teacher/google` redirige vers les réglages (`src/hooks.server.ts`). Les routes
`/api/google/**` et `api/whiteboard/export-to-classroom` répondent 403
(`assertGoogleClassroomEnabled()`), sauf `auth/disconnect` et
`auth/status` (B8 ; une intégration reste enregistrée en prod). **Drive n'en fait pas partie**
(décision de David, 2026-10-11) : les routes `api/whiteboard/drive/*` ne sont pas gardées par
l'interrupteur. Le bouton Drive du `FileDrawer`, lui, est masqué tant que le drapeau est à
`false` (V5) : sans connexion Google possible, Drive est inatteignable (§ 1). Tables, routes et dialogues
`src/lib/components/google/` sont conservés : remettre le drapeau à `true` rallume tout. La connexion Google (`GOOGLE_LOGIN_ENABLED`, autre drapeau)
est décrite dans [auth.md](auth.md).

Retour de la connexion OAuth : le callback renvoie vers les réglages avec `?connected=true`
ou `?error=…`. La page affiche l'un ou l'autre en toast puis nettoie l'adresse ; le texte
de l'erreur vient de `googleOAuthErrorMessage` (`src/lib/utils/google-oauth-error.ts` :
« Connexion à Google annulée » pour `access_denied`, sinon l'erreur citée, tronquée à 200
caractères).

### Carte du code

| Fichier                                                     | Rôle                                                                                                                                                                                                                               |
| ----------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/lib/server/google/oauth.ts`                            | OAuth 2.0 + PKCE : `getAuthUrl`, `exchangeCodeForTokens`, `refreshAccessToken`, `revokeAccess`, `GOOGLE_CLASSROOM_SCOPES`                                                                                                          |
| `src/lib/server/google/encryption.ts`                       | `encryptToken` / `decryptToken` (AES-256-GCM, clé `GOOGLE_TOKEN_ENCRYPTION_KEY`)                                                                                                                                                   |
| `src/lib/server/google/sync.ts`                             | `getTeacherAccessToken`, `fullSync`, `syncTeacherCourses`, `syncTopics`, `syncCoursework`, `syncCourseWorkMaterials`                                                                                                               |
| `src/lib/server/google/classroom-api.ts`                    | `GoogleClassroomClient`                                                                                                                                                                                                            |
| `src/lib/server/google/drive-api.ts`                        | `GoogleDriveClient` (aussi utilisé par le Drive du tableau blanc)                                                                                                                                                                  |
| `src/lib/server/google/schemas.ts`, `errors.ts`, `utils.ts` | Zod des réponses Google, erreurs typées, dates, backoff                                                                                                                                                                            |
| `src/routes/api/google/`                                    | `auth/` (connect, callback, status, disconnect), `courses`, `topics`, `sync`, partage de devoirs et de supports                                                                                                                    |
| `src/routes/api/teacher/categories/[classId]/`              | `GET` : `coursework_categories` d'une classe (rubriques de partage), lu par les dialogues de partage de `components/google/` ; prof seul, `classId` validé (UUID), **hors** `assertGoogleClassroomEnabled` (vérifié le 2026-10-13) |

### Modèle

`google_integrations` (jetons chiffrés du prof), `google_classroom_courses`, `_topics`,
`_coursework`, `_materials`, `_material_attachments` (miroir synchronisé). En prod :
1 intégration, 3 cours, synchronisés pour la dernière fois en décembre 2025.

### Invariants

- Les jetons ne sont jamais stockés en clair (`encryptToken` avant écriture).
- Le `callback` vérifie le `state` et le vérificateur PKCE (cookies `httpOnly`) ; il ne crée
  **aucune session** — voir [auth.md](auth.md), « l'autorisation Google Classroom ».

### Tests

`src/lib/server/google/__tests__/` (drive-api, google-sync) ; routes :
`src/routes/api/google/topics/__tests__/google-topics.test.ts`,
`src/routes/api/google/shared-materials/__tests__/google-shared-materials.test.ts`, et les
dossiers `__tests__` de `coursework/bulk-share`, `materials/[id]/share`,
`shared-coursework` et `shared-coursework/[id]`.

---

## Comment étendre

- **Tableau blanc** : un nouvel élément = un membre de l'union `WhiteboardElement`
  (`types/document.ts`) **et** son schéma dans `types/file-format.ts` (sinon le fichier
  `.ubw` est refusé au rechargement), plus son rendu export (`core/pdf-export.ts`).
- **Diaporama** : un nouveau consommateur importe depuis `src/lib/slides/index.ts`.
- **Constructions** : jamais dans l'ancien module — voir [geometrie/README.md](geometrie/README.md).

## Décisions

Aucun ADR propre à ces outils. Google Classroom : drapeau décrit dans
`src/lib/config/google-classroom.ts`.

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

### Points non vérifiés

1. **Tableur V4** : retiré le 2026-10-24 (§ 3) ; ses deux écarts (accès du prof, alias sans
   fonction) sont sans objet.
2. **Table `spreadsheets`** : supprimée le 2026-10-25 (§ 3).
3. **Tableau blanc** : réservé au prof et à l'admin depuis le 2026-10-11 (D5, décision de David :
   outil de projection mono-utilisateur ; test `src/routes/(protected)/whiteboard/__tests__/page.server.test.ts`).
   Le panneau de fichiers ne propose plus rien de Google quand le drapeau est éteint (V5, test
   `src/lib/whiteboard/__tests__/panneau-sans-google.svelte.test.ts`). Un tableau partagé en direct
   pour les élèves (chat, visio) serait une autre fonctionnalité, à penser avec le projet visio.
4. **Google** : `class_google_classroom_links` (lue nulle part, 0 ligne) est supprimée (M11,
   2026-11-03, décision de David). Le drapeau, lui, est testé par toutes les routes `/api/google/**` (B8,
   `src/routes/api/google/__tests__/interrupteur-google.test.ts` : 403 pour chaque méthode, sauf
   `auth/disconnect` et `auth/status`).
5. **Diaporamas** : l'annotation (`AnnotatableSlide`, `WhiteboardSlide`, `slideAnnotationStore`)
   n'est montée que par les deux démos, `/dev/diaporama` et `/demo/diaporama` ;
   la brancher dans les carnets ou les séries en classe serait un choix de produit.
