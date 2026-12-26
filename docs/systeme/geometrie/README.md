---
rubrique: outils
couvre:
  - 'src/lib/geometry-core/**'
  - 'src/lib/constructions-v2/**'
  - 'src/lib/components/geometry/**'
  - 'src/lib/components/markdown/nodes/FigureBlock*.svelte'
  - 'src/lib/ubumark/utils/figure-*.ts'
  - 'src/lib/ubumark/generators/figure-typst*.ts'
  - 'src/routes/(protected)/constructions/**'
  - 'src/routes/(public)/constructions/**'
  - 'src/routes/(public)/demo/constructions/**'
  - 'src/routes/(protected)/aide-ecriture/geometrie/**'
  - 'src/routes/api/constructions/**'
  - 'src/routes/api/construction-demo-scripts/**'
  - 'src/lib/server/geometry-figures.ts'
  - 'src/lib/server/validation/geometry-figures.ts'
  - 'src/lib/utils/geometry-figure-script.ts'
  - 'src/lib/utils/stored-figure-header.ts'
  - 'src/routes/(protected)/dashboard/teacher/figures/**'
  - 'src/routes/(public)/figures/**'
verifie: 2026-12-08
---

## En clair

### Ce que ça fait

Le **moteur de géométrie** de Chiphre dessine les figures à partir d'un petit **langage de
figures en français**. On écrit, une ligne par objet :

```
A = point(0, 0)
B = point(4, 1)
c = cercle(A, passant=B)
d = mediatrice(A, B)
```

et Chiphre dessine les points, le cercle et la médiatrice. Le langage connaît plus de 90
instructions : points, droites, cercles, polygones, transformations (symétrie, rotation…),
vecteurs, courbes de fonctions, tangentes, aires sous une courbe, curseurs.

Le même texte sert partout :

- **Dans un contenu** (énoncé, correction, cours, fiche) : le bloc `figure` d'ubumark donne une
  figure fixe à l'écran et la même dans le PDF.
- **Les figures dynamiques** : on attrape un point et la figure suit ; un curseur fait varier un
  nombre.
- **Les constructions animées** (`/constructions`, ouvertes à tous) : la règle, le compas,
  l'équerre et le rapporteur construisent la figure sous les yeux de l'élève, pas à pas (voir
  [Constructions animées](constructions.md)).
- **La bibliothèque de figures du prof** : il enregistre une figure, la garde pour lui ou la
  rend publique : elle a alors sa page, lisible même sans compte.
- **La vue Géométrie de l'Atelier** s'appuie sur le même moteur.

Le moteur calcule en **valeur exacte** quand il le peut (un point en (√2 ; 1/3) reste exact),
grâce au moteur de calcul [mathAST](../mathast/README.md), et en valeur approchée pendant
qu'on déplace un point.

<!-- capture: /demo/geometrie format=ordi -->

![La vitrine « Figures de géométrie » : la droite d'Euler d'un triangle dont on déplace les sommets, un segment et un cercle avec leurs images par une rotation et deux symétries ; « Voir le script » montre le texte de chaque figure](../images/geometrie-vitrine.webp)

### Comment s'en servir

**L'élève** voit les figures des énoncés et des cours, déplace les points d'une figure
dynamique, regarde une construction animée (lecture, pause, vitesse). Il n'écrit pas le
langage.

**Le prof** :

- écrit une figure dans un énoncé ou un cours (bloc `figure`) ; la page « Aide à l'écriture »,
  rubrique géométrie (une vingtaine de pages), montre les instructions sur des exemples, avec
  une figure qu'on peut manipuler ;
- enregistre ses figures dans « Figures » (menu du prof), avec un aperçu qui se redessine pendant qu'il
  tape, et règle l'affichage (fenêtre, axes, grille, figure déplaçable ou non) ;
- crée ou modifie une construction animée, la range dans la bibliothèque par niveau, et
  l'ajoute au cahier de texte.

**David** : rien à faire au quotidien.

### Les décisions et pourquoi

- **Un langage écrit plutôt qu'un logiciel de dessin** : une figure se relit, se corrige, se
  copie d'un exercice à l'autre, et Claude sait l'écrire. Le même texte donne l'écran, le PDF et
  l'animation.
- **Le dessin en SVG** : une figure de classe a moins de 500 objets ; le SVG s'exporte et
  s'imprime simplement.
- **Exact d'abord, approché ensuite** : les coordonnées définies par le script restent exactes ;
  le calcul approché ne sert qu'aux mouvements et aux courbes.
- **L'animation à part du moteur** : le moteur ne connaît pas le temps ; les constructions
  animées le pilotent pas à pas.
- **Les figures enregistrées ont leur propre bibliothèque** (ADR 0027, 2026-10-13) : une figure
  publique se lit par tous, même sans compte ; une privée, par son auteur seul.
- **Le PDF par Typst** (ADR 0004) : la figure imprimée vient du même texte que celle de l'écran.

### Ce qu'on pourrait améliorer

- **Pas de création d'objet à la souris** dans l'éditeur de figures : on écrit le script (jamais
  fait ; seule la vue Géométrie de l'Atelier a sa barre d'outils).
- **Aucune vérification de figure branchée sur les exercices** dans ce moteur : les figures
  faites par l'élève sont jugées par les questions (case « figure »).
- **Deux fichiers énormes** (la figure, environ 5 000 lignes, et les instructions du langage,
  plus de 7 000) : difficiles à relire et à modifier.
- **Aucun écart ouvert** au registre pour la géométrie au 2026-12-20.

# Le moteur de géométrie

Vue d'ensemble du moteur de géométrie de Chiphre. Référence du langage :
[dsl-builtins.md](dsl-builtins.md). Règles courtes pour un agent qui code dans le module :
[`src/lib/geometry-core/CLAUDE.md`](../../../src/lib/geometry-core/CLAUDE.md).

> Revérifiée en entier le 2026-12-08 (`verifie:`). Chaque fichier, fonction et builtin cité existe à cette
> date (`git ls-files`, `git grep -w`). Ce qui n'est pas dans cette page ni dans
> `dsl-builtins.md` n'est pas garanti : lire le code.

---

## 1. À quoi ça sert

Un **langage de figures en français** (le « DSL ») et son moteur :

```
A = point(0, 0)
B = point(4, 1)
c = cercle(A, passant=B)
d = mediatrice(A, B) @euclide
f = courbe("y = sin(x)")
I = integrale(f, 0, \pi)
```

Le même script sert à quatre usages :

| Usage                                         | Où                                                                                                                                                                   | Interactif ? |
| --------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| Figure dans un contenu (énoncé, cours, chat)  | bloc ubumark ` ```figure ` → écran (SVG) + PDF (Typst)                                                                                                               | non          |
| Figure dynamique (démos, éditeur)             | `GeometryCanvas.svelte` : glisser les points, curseurs                                                                                                               | oui          |
| Construction animée (règle, compas, équerre…) | `constructions-v2` : lecteur pas à pas, routes `/constructions/*` ; bibliothèque `/constructions` rangée par niveau, groupe, rang (`src/lib/constructions-library/`) | lecture      |
| Pages de démonstration                        | `/aide-ecriture/geometrie/*` (30 pages, prof), `/constructions/essais` (prof), vitrines `/demo/geometrie`, `/demo/constructions`                                     | oui          |

Le moteur calcule en **exact** quand il peut (coordonnées `MathNode` de mathAST) et en flottant
sinon (déplacement à la souris, transcendantes, échantillonnage), avec des solveurs numériques
(Newton, Simpson, marching squares) pour les courbes.

_Vérifié le 2026-12-08._

## 2. Carte du code

### `src/lib/geometry-core/` (~37 000 lignes hors tests)

| Dossier        | Rôle                                                | Fichiers clés                                                                                                                                                                                 |
| -------------- | --------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `dsl/`         | Lire et exécuter un script                          | `tokenizer.ts`, `parser.ts`, `interpreter.ts`, `builtins.ts` (7 700 lignes, les 93 builtins), `transform-apply.ts`, `serializer.ts`, `errors.ts`                                              |
| `graph/`       | La figure : objets, dépendances, recalcul, solveurs | `figure.ts` (classe `Figure`, ~5 100 lignes), `dependency-graph.ts`, `compute-position.ts`, `compute-locus.ts`, `parametric-*.ts`, `undo-redo.ts`                                             |
| `types/`       | Les ~90 types `Geo*` et leurs gardes `isXxx`        | `elements.ts`, `geo-value.ts` (`GeoValue` exact/numérique), `primitives.ts`, `schemas.ts` (Zod)                                                                                               |
| `compute/`     | Arithmétique sur `GeoValue`                         | `geo-arithmetic.ts`, `to-number.ts` (`geoToNumber`), `compare.ts`                                                                                                                             |
| `geometry/`    | Formules analytiques                                | `intersections.ts`, `transformations.ts`, `affine-transform.ts`, `conic-classify.ts`, `conic-properties.ts`, `circumcircle.ts`, `curve-nature.ts`                                             |
| `rendering/`   | Dessin et exports                                   | `svg-primitives.ts`, `export-svg.ts`, `export-typst.ts`, `export-tikz.ts`, `marching-squares.ts`, `bezier.ts`, `rough-geometry.ts`, `colors.ts`, `label-placement.ts`, `viewport-clipping.ts` |
| `viewport/`    | Repère écran ↔ maths, grille, échantillonnage       | `viewport.ts` (`panViewport`, `zoomViewport`), `grid.ts` (`computeGridStep`), `sampler.ts`                                                                                                    |
| `interaction/` | Souris                                              | `hit-testing.ts` (`findPointNear`, `findElementNear`, `findElementsNear` : tous les éléments proches, le plus proche d’abord), `snap.ts` (`snapToGrid`)                                       |

Point d'entrée : `index.ts` (barrel). API du DSL : `dsl/index.ts` → `parseDsl`, `interpretDsl`,
`runDsl`, `serializeDsl`, `createStepper`.

### `src/lib/constructions-v2/` (animation de constructions)

Doc détaillée : [constructions.md](constructions.md) (parcours, directives, chorégraphies, instruments, API, reste à faire).

| Partie                                       | Rôle                                                                                                                             |
| -------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `core/executor.ts`                           | `ConstructionExecutor` : exécute le script pas à pas (`createStepper`), gère directives et instruments                           |
| `core/timeline.svelte.ts`                    | `Timeline` : lecture, pause, vitesse (classe JS, `requestAnimationFrame`)                                                        |
| `core/choreographies/`                       | Chorégraphies `@euclide` / `@equerre` / `@mesure` : `registry.ts`, `resolve.ts`, une par builtin, `reveal-points.ts`, `names.ts` |
| `core/animator.ts`, `core/render-helpers.ts` | Tracé partiel (`partialSegment`, `partialArc`, `partialSegmentSVG`…)                                                             |
| `instruments/`                               | `Ruler`, `Compass`, `CompassRaised`, `Protractor`, `SetSquare`, `Pencil` (.svelte) + `positioning.ts`                            |
| `components/`                                | `ConstructionPlayer`, `ConstructionCanvas` (sur `GeometryCanvas`), `ScriptEditor`, contrôles                                     |
| `constants.ts`                               | Durées (`MS_PER_PIXEL`, `MS_PER_DEGREE`, `DEFAULT_PAUSE_DURATION`…)                                                              |

Les scripts sont stockés en base dans `constructions.dsl_script`. Routes :
`src/routes/(public)/constructions/` (liste et `[id]`, ouvertes sans compte aux constructions
publiées depuis le 2026-12-09), `src/routes/(protected)/constructions/` (`[id]/edit`, `new`,
`essais`, prof) et la vitrine `src/routes/(public)/demo/constructions/`.

L'ancien module src/lib/constructions (sans « -v2 ») (JSON, avant le DSL) est retiré ; ses instruments vivent dans `src/lib/whiteboard/components/instruments/`.

### Composants et consommateurs

| Fichier                                                                     | Rôle                                                                                                                                                                                                                                                                                                                                                                                                          |
| --------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/lib/components/geometry/GeometryCanvas.svelte`                         | Toile interactive : SVG, rough.js (main levée), MathLive (`mtexte`), drag, curseurs                                                                                                                                                                                                                                                                                                                           |
| `src/lib/components/geometry/ElementPopover.svelte`, `SliderControl.svelte` | Panneau d'un objet, curseur                                                                                                                                                                                                                                                                                                                                                                                   |
| `src/lib/ubumark/utils/figure-scene.ts`                                     | Bloc ` ```figure ` : interprète, refuse ce que le PDF ne sait pas dessiner, budget                                                                                                                                                                                                                                                                                                                            |
| `src/lib/ubumark/utils/figure-svg.ts`                                       | Bloc ` ```figure ` à l'écran : SVG statique (`figureToSvg`), sans `GeometryCanvas` ; noms et textes à 13 px, graduations à 10 px à l'écran même figure réduite (outil n° 37 : `figureLabelScale`, `--figure-zoom` de `FigureBlockView`, au plus × 2,5 ; marge des axes et écarts à l'axe agrandis d'autant, repère recalculé par `withScreenScale` : un nombre sur deux, ou moins, quand ils se toucheraient) |
| `src/lib/ubumark/utils/figure-moves.ts`                                     | Bloc ` ```figure ` : `deplacer(…)` (outil n° 70) réécrit en deux polygones (départ en tirets, pièce à l'arrivée) avant l'exécution ; `resolveMoves` (translation + rotation), `moveTransform` rejoue le déplacement à l'écran (`FigureBlockView`)                                                                                                                                                             |
| `src/lib/ubumark/generators/figure-typst.ts`                                | Bloc ` ```figure ` au PDF : `exportToTypst` ; `mesure AB` : à 1 cm si ça tient (`atRealScale`) ; `outils: noms` (outil n° 86) : noms des points cachés (`hidePointLabels`) ; `verifier: codes` sans `noms` : noms hors des coins (`withCodesNames`)                                                                                                                                                           |
| `src/lib/components/markdown/nodes/FigureBlock*.svelte`                     | Composants du bloc (chargement à la demande)                                                                                                                                                                                                                                                                                                                                                                  |

### La vue Géométrie de l'atelier

L'atelier (`src/lib/atelier/figure-sync.ts`, géométrie v2) alimente une `Figure` par l'**API
`create*`**, sans le DSL : points (exacts sans curseur, `createComputedPoint` sinon), droites,
courbes y = f(x), coniques, courbes implicites, 𝒞f d'une fonction (`createFunction`, une par
morceau de son ensemble, `domain` à bornes infinies permises), et un curseur **caché** par valeur citée
(`createSlider({ visible: false })`, réglé par `moveSlider`). Deux ajouts de `Figure` pour lui :
`createQuadraticCurve(…, { parameterRecipe })` (six coefficients compilés, réévalués et la
conique reclassée à chaque recalcul) et `createImplicitCurve(…, { parameters })` (F liée aux
valeurs courantes des curseurs par une nouvelle fermeture à chaque recalcul : le cache de
`marchingSquares`, par fonction, ne rend jamais un ancien tracé). Ni l'un ni l'autre n'est un
nouveau type : les quatre surfaces de rendu lisent les mêmes champs. À l'écran, une couleur de
courbe du grapheur (`curve-1`…`curve-4`) posée en `style.color` se peint de son jeton
`var(--color-curve-N)` (`screenColor` de `svg-primitives.ts`) : 𝒞f de l'atelier prend ainsi la
couleur de sa carte (K4). Une fonction par morceaux (`functionToSVG`) : coupures lues sur l'arbre
(`extractPiecewiseCuts`, `x = a` et `x ≠ a` compris, curseurs par leurs valeurs), tracé coupé là où
il saute et jamais échantillonné pile sur une coupure (`avoidingCuts`), ronds de `cutMarkers`
(mathAST, règle commune avec le Graphe : plein là où la valeur est prise, vide sinon, point plein
isolé) ; le détecteur de sauts à 5 % de la hauteur reste en secours. Les exports TikZ et Typst ne la connaissent pas (couleur par défaut),
l'atelier n'exporte pas ses figures. Les **constructions** de l'atelier (lot 2 : `milieu(A, B)`,
`(AB)`, `[AB]`, `[AB)`, `parallele(P, d)`, `cercle(O, r)`…) sont **calculées par l'atelier**
(`atelier/construction.ts`, fonctions pures et exactes de `compute/geo-arithmetic.ts` et
`projectOnLine`), jamais par la `Figure` : elle ne reçoit que des points (cachés, appuis) et des
éléments existants — `createLine`, `createSegment`, `createRay`, `createCircleByRadius` (rayon
`scalarRef` : un curseur cité suit sans reconstruire). Aucun type nouveau. Aucune surface n'écrit le
nom d'un cercle : l'atelier le porte par un texte (`createText`) de la couleur du cercle, accroché
à un point caché posé sur le cercle.
Les **intersections** et **points sur un objet** de l'atelier (lot 2, PR 3 : `intersection(d, c, k)`,
`point_sur(s, t)`) passent par les fonctions pures de `geometry/intersections.ts`
(`atelier/construction-intersect.ts`), exactes quand leurs données le sont, avec la
numérotation `k` du DSL ; `intersectLQExact` (droite × conique en `GeoValue`, MÊME formule et
MÊME ordre qu'`intersectLQ`) a été ajoutée pour elles. Une intersection qui cite un curseur est
posée par deux `createScalarExpression` dont le calcul est celui de l'atelier ; une position
écrite de `point_sur` est un curseur caché : ni l'un ni l'autre ne refait la figure.
L'atelier lit ces lignes avec son propre lecteur (`atelier/construction-read.ts`) : celui du DSL
refuse ses nombres (`2a`, `√2`, `\frac{1}{2}`, `parallèle`). `GeometryCanvas` n'affiche
plus de réglette pour un curseur invisible (y compris après `masque(s)`). Doc :
[atelier.md](../atelier.md#vues).

**Classification d'une courbe** (`geometry/curve-nature.ts`, pure, sans `Figure`) :
`curveShapeOf(F)` donne la forme dans l'ordre de `courbe()` (droite, y = f(x), conique,
implicite) — `courbe()` l'appelle — ; `curveNatureOf(équation)` la nature (`line`, `circle`,
`ellipse`, `parabola`, `hyperbola`, `point`, `lines`, `empty`, `curve`) sur l'équation développée
(`expandedEquation`), `null` si une lettre autre que x, y reste ; `degenerateConic`
(`conic-classify.ts`, et sa sorte seule `degenerateConicKind`) sépare vide, point isolé (son
centre), droite double (son équation) et deux droites, que `classifyConic` disait seulement
`degenerate`.

### Frontière avec le grapheur

Le **grapheur** (`src/lib/grapheur/`, `components/grapheur/`) et le bloc ` ```courbe `
(`ubumark/utils/courbe-scene.ts`) n'utilisent **ni le DSL ni `Figure`**. Ils empruntent seulement
des briques de `geometry-core` : `viewport/` (repère, grille, `sampler.ts`), `rendering/bezier.ts`,
`rendering/colors.ts` (`CURVE_COLORS`, 4 couleurs × 2 styles de trait) et
`graph/parametric-calculus.ts`. Toucher à ces fichiers, c'est toucher au grapheur : lancer aussi
`src/lib/grapheur/__tests__/`. En sens inverse, `extrema(f)` du DSL et les extremums de la vue
Graphe partagent une méthode de mathAST (`extremaBetween` / `.variations f dans I`, PR C10b-2 de
`registre-reference`).

_Vérifié le 2026-12-08._

## 3. Le DSL

Chaîne : `tokenizer.ts` → `parser.ts` (AST `DslProgram`, types dans `dsl/types.ts`) →
`interpreter.ts` (classe `Interpreter`) → appels à `executeBuiltin` (`builtins.ts`) → méthodes
`figure.createXxx(...)`.

- **Dispatch** : `interpreter.ts` (`evaluateCall`) traite d'abord `unite_angle`, puis les fonctions
  mathématiques (`MATH_FUNCTIONS`), puis les macros utilisateur (prioritaires), puis les builtins
  (`BUILTIN_NAMES.has(name)` → `executeBuiltin` → `HANDLERS.get(name)`). Plus de grand `switch` :
  une fonction `handleXxx(ctx: BuiltinCtx)` par builtin, enregistrée par `HANDLERS.set`.
- **Retours** : `BuiltinResult` (un objet), `BuiltinMultiResult` (plusieurs), `BuiltinScalarResult`
  (nombre) ; `styleTargetId` envoie les arguments de style vers un objet compagnon (zone d'une
  intégrale).
- **Exact d'abord** : une expression mathématique pure va à mathAST (`math-pure-expr.ts`) et donne
  une valeur exacte ; mêlée à un curseur, elle devient un scalaire réactif.
- **Erreurs** : `DslParseError` (syntaxe, ligne et colonne), `DslRuntimeError` (exécution). La forme
  structurée `new DslRuntimeError({ summary, hint?, forms? }, line)` alimente le panneau d'erreur
  (liste des formes acceptées) ; la forme chaîne existe encore sur des sites anciens.
- **Directives et décorateurs** : `@pause(500)` est une instruction (`DslDirective`, transmise au
  `onDirective` de l'appelant) ; `@euclide` après une affectation est un décorateur
  (`parseTrailingDecorators`), lu par `constructions-v2`. Hors construction, ils sont ignorés
  (les directives sont refusées par le bloc ` ```figure `, les décorateurs y sont ignorés).
- **Virgule décimale des chaînes** : le parseur maison ne lit que le point décimal ; le DSL, langue d'auteur, garde la lecture d'avant dans ses
  chaînes en les passant par `legacyDecimalCommas` (`mathAST/parser/custom/legacy-decimal-commas.ts`) :
  équations de `courbe` (cartésienne, paramétrique, polaire, `builtins.ts`), morceaux
  (`piecewise-parser.ts`), bornes de `sur` et `avec` (`domain-parser.ts`, `parseBound`) —
  `courbe("y = 0,5x")`, `avec x > 1,5`, `sur ]0,5 ; 1,5[` (avec « ; », la virgule est décimale ;
  `sur ]0, 5[` sépare). Tests : `dsl/__tests__/virgule-decimale.test.ts`.
- **Aller-retour** : `serializeDsl(figure, symbols, { angleMode })` régénère un script.
- **Limites** : 100 000 caractères, 1 000 tours par boucle, macros imbriquées ≤ 10,
  `InterpretOptions.maxSteps`, `Figure.setElementLimit` (bloc ` ```figure `).

Liste complète des builtins, arguments communs, angles, intégrales : [dsl-builtins.md](dsl-builtins.md).

**Nom d'un appel imbriqué** : dans `p = perpendiculaire(A, droite(O, A))`, l'étiquette `p` est posée sur la
droite extérieure ET sur l'intérieure. Pour retrouver l'objet que vaut un nom, lire la table des symboles
(`FigureScene.elementIdOf` d'une scène ` ```figure `), pas l'étiquette.

_Vérifié le 2026-12-08._

## 4. Le runtime réactif

`Figure` (`graph/figure.ts`) est une classe TypeScript **sans runes** : elle tient les objets
(`elements`), leurs positions calculées et un `DependencyGraph`.

1. Chaque `createXxx` ajoute un objet et ses parents au graphe (`addNode` : parent inconnu,
   auto-référence ou doublon = erreur ; un nouvel objet n'a pas d'enfant, donc pas de cycle).
2. Déplacer un point (`movePoint`) ou un curseur marque ses descendants « sales » (`markDirty`).
3. `recompute()` recalcule les objets sales dans l'ordre topologique (Kahn) ; la formule de chaque
   type est dans `compute-position.ts` (`computeElementPosition`, une branche par type).
4. Supprimer un objet supprime ses descendants.
5. Annuler / rétablir : `beginTransaction` / `commit` / `undo` / `redo` (deltas, `undo-redo.ts`).

**Côté Svelte**, la réactivité est un compteur : `GeometryCanvas` incrémente `version = $state(0)`
après chaque mutation, et ses `{#each}` sont indexés par `${el.id}_${version}` — tout est redessiné.
Grossier mais suffisant : les calculs coûteux sont mis en cache en amont (§ invariants).

**Valeurs** : `GeoValue = GeoExact (MathNode) | GeoNumeric (number)` ; un paramètre peut aussi
être une référence à un scalaire (`ScalarRef`) ou un infini (`InfinityParam`). Opérer sur des
`GeoValue` : `compute/geo-arithmetic.ts` ; convertir pour dessiner : `geoToNumber`, le plus tard
possible.

**Solveurs** (`graph/`) :

| Besoin                                                        | Fonction                                                                                                              |
| ------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| Point glissant sur une courbe paramétrique                    | `findClosestParameterOnCurve` (Newton multi-départs, `warmStartT` en drag) via `movePointOnParametricCurveFromCursor` |
| Paramétrique × paramétrique                                   | `findParametricIntersections` (Newton 2D)                                                                             |
| Paramétrique × droite, cercle, segment, demi-droite, fonction | `findParametric{Line,Circle,Segment,Ray,Function}Intersections` (Newton 1D)                                           |
| Longueur, courbure, cercle osculateur                         | `computeArcLength` (Simpson), `computeCurvature`, `computeOsculatingCircle`                                           |
| Lieu                                                          | `computeLocusCurve`                                                                                                   |
| Courbe implicite                                              | `marchingSquares` (`rendering/`)                                                                                      |

### Invariants (à ne pas casser)

- **Pas d'`eval` ni de `new Function`** dans le pipeline : les expressions passent par `compile()`
  de `#lib/mathAST/eval/compile.ts`.
- **`graph/` n'importe jamais `dsl/` en valeur** (aucune occurrence aujourd'hui). Un helper partagé
  va dans `#lib/mathAST/analysis/` ou un dossier commun.
- **Gardes de type** : `types/elements.ts` exporte 86 fonctions `isXxx` ; tout code nouveau les
  utilise au lieu de `as GeoXxx` (42 casts historiques subsistent, ne pas en ajouter).
- **Caches — ne jamais muter un résultat** : `PARSE_CACHE` et `PARSE_FAILURE_CACHE` plafonnés à
  5 000 entrées (`clear()` aux sites d'insertion, `interpreter.ts`) ; `marchingSquares` (WeakMap
  par fonction compilée) ; `computeLocusCurve` (WeakMap par lieu, clé = valeurs de
  `locus.dependsOn` — `createLocus` doit y mettre TOUTE la fermeture transitive) ;
  `computeParametricCurveSampling` (clé `buildParametricSamplingKey` : tout nouveau paramètre
  d'échantillonnage doit y entrer) ; dérivées secondes pré-compilées `compiledXSecond` /
  `compiledYSecond` sur `GeoParametricCurve` (sinon `courbure` et `cercle_osculateur` rendent
  `null` en silence).
- **Boucles chaudes : un seul `env` mutable** (`env[param] = t`), jamais `{ ...bindings, [param]: t }`
  dans une boucle (`parametric-newton.ts`, `computeParametricCurveSampling`).
- **Un type visible = quatre surfaces** : `GeometryCanvas.svelte`, `svg-primitives.ts` (+
  `export-svg.ts`), `export-tikz.ts`, `export-typst.ts`. Aucun contrôle de type ne le rappelle.
- **Prolonger une droite à la fenêtre** : `extendLineToViewport` / `extendRayToViewport`
  (`rendering/viewport-clipping.ts`, coordonnées maths, pour TikZ et Typst) ; la variante pixels de
  `svg-primitives.ts` (`extendLineToBounds`) reste séparée.

_Vérifié le 2026-12-08._

## 5. Le rendu

| Surface            | Code                                                     | Utilisé par                                   |
| ------------------ | -------------------------------------------------------- | --------------------------------------------- |
| Toile interactive  | `GeometryCanvas.svelte` + `svg-primitives.ts` + rough.js | démos, éditeur, `ConstructionCanvas`          |
| SVG statique       | `figure-svg.ts` (bloc), `exportToSVG` (`export-svg.ts`)  | bloc ` ```figure ` à l'écran                  |
| PDF (Typst / cetz) | `exportToTypst` (`export-typst.ts`)                      | bloc ` ```figure ` au PDF (`figure-typst.ts`) |
| TikZ               | `exportToTikZ` (`export-tikz.ts`)                        | **aucun appelant dans l'application** (tests) |

- **Courbes** : échantillonnage (`viewport/sampler.ts`, `computeParametricCurveSampling`) puis
  lissage (`bezier.ts`) ; courbes implicites par `marchingSquares`.
- **Ordre et remplissages au PDF** (V393, 2026-12-25) : cercles, arcs et polygones sont dessinés en
  une seule passe, dans l'ordre du script, comme dans `figure-svg.ts` ; `remplissage=` et
  `opacite_fond=` valent pour les cercles comme pour les polygones (`fillExpr`).
- **PDF découpé** : `exportToTypst({ clipToViewport: true, underlay })` met traits et remplissages
  dans une boîte découpée à la fenêtre ; noms et textes restent au-dessus, jamais coupés.
  `overlay` : lignes cetz dessinées après tout (rapporteur posé d'une figure à compléter,
  `ubumark/generators/protractor-typst.ts`). `clippedOverlay` : au-dessus des objets mais
  découpées avec eux, textes entiers (corrigé d'une figure à compléter, outil 112,
  `ubumark/generators/figure-correction-typst.ts`).
- **Noms de points** : `etiquette=` → `rendering/label-placement.ts` (bloc ` ```figure `, écran et
  PDF) ; `GeometryCanvas` et les exports SVG/TikZ écrivent toujours en haut à droite. Le nom
  masqué (`etiquette="aucune"`, `labelHidden`, `Figure.setLabelHidden`) est respecté pour les
  POINTS sur les quatre surfaces (écran, SVG, TikZ, Typst — croix comprise) ; droites, segments et cercles l'ignorent encore à l'écran.
  Un point dont le nom commence par `_` (`_p4 = point(3, 0)`) est créé nom masqué
  (`hideUnderscoreLabel` de `dsl/interpreter.ts`, écart V139) ; un `etiquette=` explicite l'emporte.
  Figure à coder (`verifier: codes`, sans l'outil Noms) : un nom sans `etiquette=` prend le côté du
  plus grand vide entre les côtés du sommet (`codesNamePositions` de `questions/construction/codes.ts`,
  posé par `withLabelPositions` de `ubumark/utils/figure-scene.ts` ; écran par la prop
  `labelPositions` de `FigureBlockView`, PDF par `figure-typst.ts`), chantier `etiquettes-codes`.
- **Noms sans chevauchement (écran, constructions seulement)** : `rendering/label-avoidance.ts`
  `placeLabels(figure, transformer, dims)` choisit pour chaque nom de point, segment, demi-droite et
  droite la première place libre parmi quelques candidates (la place habituelle d'abord) : pas sur
  un autre nom, un point, un codage d'angle ou de longueur, un arc, ni hors du cadre. Points
  d'abord, puis segments et demi-droites, puis droites ; un `labelOffset` ne bouge pas. Activé par
  la prop `avoidLabelOverlap` de `GeometryCanvas` (défaut false), que seule `ConstructionCanvas`
  passe ; les exports SVG/TikZ/Typst gardent les places habituelles (E4).
- **Primes** (`M'`, `d''`, `A″`) : le nom s'écrit avec l'apostrophe droite, que KaTeX_Main dessine
  comme une apostrophe. À l'écran (`GeometryCanvas`, `ConstructionCanvas`) et dans l'export SVG,
  les primes de **fin** de nom deviennent de vrais « ′ », 0,8 em, remontés de 35 %
  (`rendering/label-primes.ts` `splitPrimes`, `components/geometry/PrimedLabel.svelte`) ; apostrophe
  au milieu du nom, nom fait de primes seules ou plus de 4 primes : inchangé. TikZ et Typst
  inchangés. Le nom stocké ne change pas (2026-12-10).

_Vérifié le 2026-12-10._

### Thème clair / sombre

- **Couleurs d'auteur** : un NOM (`couleur="rouge"`, 12 noms, synonymes anglais) est gardé tel quel
  jusqu'au rendu (`resolveColorName` → `#lib/theme/named-colors.ts`), puis devient
  `var(--color-fig-<nom>)` à l'écran (`noir` et `blanc` : `var(--color-foreground)` et
  `var(--color-background)`) (défini en `light-dark()` dans `src/app.css`) et sa variante
  claire au PDF (`NAMED_COLOR_PRINT`, `colorForPrint`). Un hexadécimal reste fixe.
- **Habillage** de `GeometryCanvas` (fond, grille, halos, survol) : tokens `var(--color-*)`
  (`docs/pratiques/css-color-tokens.md`). Couverture :
  `components/geometry/__tests__/GeometryCanvas.theme.svelte.test.ts` (y compris les traits noirs
  des instruments).
- **Grapheur** : couleurs par identité (`curve-1`…`curve-4`, `rendering/colors.ts`), pas par nom.

_Vérifié le 2026-12-08._

## 6. Instruments et animations de construction

```
@instrument("regle")
@instruction("Trace la médiatrice de [AB]")
d = mediatrice(A, B) @euclide @arcs_egaux @complet -arcs
@pause(800)
```

- **Directives** (`ConstructionExecutor.handleDirective`) : `@instrument(nom, x=, y=, rotation=)`,
  `@montrer(nom)`, `@cacher([nom])`, `@instruction("texte")`, `@vitesse(facteur)`, `@pause([ms])`, `@repere` (grille, axes et
  projections sur la page de lecture, absents sans elle).
  Noms d'instruments : `regle`, `compas`, `rapporteur`, `equerre`, `crayon`.
- **Sans décorateur** (mode `direct`), l'exécuteur déduit l'animation des objets créés : règle pour
  un segment, compas pour un cercle ou un arc, durées proportionnelles
  (`MS_PER_PIXEL`, `MS_PER_DEGREE`, bornées par `MIN_STEP_DURATION` / `MAX_STEP_DURATION`).
  Un polygone se trace côté par côté à la règle (côté déjà tracé sauté), un vecteur comme un
  segment, pointe à l'arrivée (`buildImplicitTrace` de `executor.ts`, `polygon-sides.ts`).
- **Chorégraphies** : un décorateur choisit `contrainte` (`direct`, `euclide`, `equerre`, `mesure`),
  `methode` (une « voie » du registre) et `visibilite` (`epure`, `squelette` par défaut, `complet`) ;
  `+arcs` / `-arcs`, `traces`, `marqueurs`, `points_aux` ajustent ce qui reste visible (le dernier
  l'emporte). Validation stricte : `resolveDecorators` lève `DecoratorResolveError` avec indice.
- **Registre** (`core/choreographies/registry.ts`) :

| Builtin                | `@euclide`                                  | `@equerre`                               | `@mesure`       |
| ---------------------- | ------------------------------------------- | ---------------------------------------- | --------------- |
| `mediatrice`           | `arcs_egaux`, `cercles_rayon_ab`            | —                                        | `regle_equerre` |
| `bissectrice`          | `arcs_egaux`, `arc_milieu`                  | —                                        | `rapporteur`    |
| `perpendiculaire`      | `rayon_libre`, `arcs_egaux`                 | `pose_equerre`                           | —               |
| `parallele`            | `parallelogramme`, `double_perpendiculaire` | `pose_equerre`, `double_perpendiculaire` | —               |
| `cercle_circonscrit`   | `mediatrices`                               | —                                        | —               |
| `transporte`           | `compas_report`                             | —                                        | —               |
| `milieu`               | —                                           | —                                        | `regle_graduee` |
| `triangle_equilateral` | `deux_arcs`                                 | —                                        | —               |
| `point`                | `report_compas`                             | —                                        | `regle_graduee` |
| `segment`              | —                                           | —                                        | `regle_graduee` |
| `cercle`, `arc`        | —                                           | —                                        | `compas_regle`  |
| `demidroite`           | —                                           | —                                        | `rapporteur`    |

Ces cinq voies ne jouent que sur la forme qui les porte : `point(A, longueur=…, direction=…)`
(`@mesure`, ou `longueur=distance(B, C)` en `@euclide`), `segment(A, longueur=…, …)`, `cercle(O, rayon=r)` /
`arc(O, rayon=r, …)` à rayon numérique, `demidroite(O, A, angle=a)`. Une autre forme du même builtin
se trace comme sans décorateur, sans erreur (`noChoreography` de `regle-graduee.ts`). Lectures au
millimètre et au degré : `graduations.ts`. Détail : [constructions.md](constructions.md).

- **Erreurs** : `ConstructionExecutor.load()` ne lève que les erreurs de syntaxe ; une erreur
  d'exécution est rangée dans `executor.loadError` (le lecteur garde la figure partielle et affiche
  le panneau, et la ligne « ⚠ Arrêt à la ligne N » sous les consignes au dernier pas).
  `ConstructionPlayer` lit `loadError` après `load()`.
- **Rendu animé** : `ConstructionCanvas` masque dans `GeometryCanvas` les objets en cours de tracé et
  les dessine partiellement (`render-helpers.ts`) sous l'instrument.

_Vérifié le 2026-12-08._

## 7. Figures stockées (ADR 0027)

Le prof (ou l'admin) enregistre une figure — un script du DSL — dans la table
`geometry_figures` ([ADR 0027](../../adr/0027-figures-geometriques-stockees.md)) : titre (1-200),
description (≤ 2 000, facultative), script (1-100 000 caractères : le flocon de Koch en fait
77 000), niveaux (codes des exercices), case publique, tags (`resource_tags`, type
`geometry_figure`).

**Qui fait quoi** (tenu par la RLS, pas par les pages) : une figure publique se lit par tous, même
sans compte ; une privée, par son auteur seul ; seuls prof et admin créent ; chacun ne modifie et
ne supprime que SES figures. Une écriture refusée rend zéro ligne : modification et suppression
relisent leurs lignes et tiennent « zéro ligne » pour un 404, jamais pour un succès ; une création
refusée rend 403, une création sans ligne relue rend 500.

| Fichier                                                  | Rôle                                                                                                                                                                                                                                                                                                                     |
| -------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `src/lib/server/validation/geometry-figures.ts`          | Zod : `figureInputSchema` (bornes de la table, niveaux par `gradeCodeSchema`, 20 tags au plus), `parseFigureFormData`, `parseFigureListFilters` (`?grade=&tag=&tag=&q=&scope=mine\|public`)                                                                                                                              |
| `src/lib/server/geometry-figures.ts`                     | `listGeometryFigures` (filtres combinés en ET, tags « au moins un », texte `ilike` échappé sur titre et description, les plus récemment modifiées d'abord, 200 au plus, sans le script), `getOwnGeometryFigure`, `getPublicGeometryFigure`, `create/update/deleteGeometryFigure`                                         |
| `src/lib/utils/geometry-figure-script.ts`                | `evaluateFigureScript` : exécute le script sans jamais lever ; une erreur rend son message « Ligne N… » et sa ligne ; budget de 200 000 pas (boucles imbriquées démesurées). `evaluateStoredFigure` : texte complet (en-tête éventuel + script), erreur d'en-tête ou de script, lignes comptées depuis le début du texte |
| `src/lib/utils/stored-figure-header.ts`                  | Lecture et écriture de la valeur brute d'une clé de l'en-tête, ligne par ligne (les champs du formulaire) ; le reste du texte est rendu tel quel                                                                                                                                                                         |
| `src/lib/components/geometry/StoredFigureForm.svelte`    | Formulaire : champs, champs « Affichage » liés à l'en-tête, texte à gauche, aperçu à droite redessiné 400 ms après la frappe, bouton « Prendre le cadrage actuel » ; un texte en erreur ne s'enregistre pas (bouton désactivé, réexécution à l'envoi) ; suppression avec confirmation                                    |
| `src/lib/components/geometry/StoredFigurePreview.svelte` | `GeometryCanvas` (curseurs compris) réglée par l'en-tête, ou l'erreur                                                                                                                                                                                                                                                    |
| `src/lib/components/geometry/FigureFrameLayer.svelte`    | Repère de l'en-tête (grille, ou points du papier pointé, triangulaire ou hexagonal, axes fléchés, graduations) sous les objets, recalculé sur la vue courante (`buildFigureFrame` + `frameToSvg` du bloc ```figure) ; disparaît au-delà de 200 lignes par axe (40 points par axe pour un papier pointé)                  |
| `src/lib/ubumark/utils/figure-view.ts`                   | `figureViewFromWindow` (fenêtre + taille → centre, px par unité, taille de toile, marge des axes ; bornée par le conteneur) et `windowFromCanvasView` (vue courante → fenêtre arrondie à 3 chiffres significatifs)                                                                                                       |

**Réglages d'affichage.** Le texte enregistré (`dsl_script`) est exactement le contenu d'un bloc
` ```figure ` : en-tête, `---`, script. **Sans `---`, script nu** : affichage historique (toile
520 × 520, 640 × 560 sur la page publique, 40 px par unité, origine au centre, grille et
graduations de la toile, objets déplaçables). Régler un premier champ du formulaire fait naître
l'en-tête qui garde cet affichage (`withBareScriptHeader` : `fenetre: -6.5 ; 6.5 ; -6.5 ; 6.5`,
`taille: grande`, `axes: oui`, `grille: 1 ; 1`, `deplacable: oui`), puis écrit le champ. Avec un en-tête, `parseFigureContent(texte,
{ interactive: true })` (le parseur du bloc, sans doublon) lit `fenetre:` (facultative ici : sans
elle, origine au centre et 40 px par unité), `taille:`, `axes:`, `grille:`, `graduations:`,
`description:`, et les deux clés des figures interactives (admises aussi dans un bloc ```figure
d'un texte, cf. [ubumark](../ubumark.md)) : `deplacable: oui|non`
(défaut non : points, vecteurs, textes et étiquettes figés, double-clic coupé ; les curseurs, le
zoom et le déplacement de la vue restent actifs — prop `objectsMovable` de `GeometryCanvas` ; la
prop `pointDrag` (`components/geometry/point-drag.ts`, vue Géométrie de l'atelier) passe avant :
la toile ne modifie plus la figure, elle transmet le point saisi et ses positions, une fois par
image, à qui la possède, après un seuil de 4 px et avec l'écart de la saisie ; un seul pointeur par
geste ; `holds` dit quel élément porte la classe `dragging` ; la prop `canvasTool`
(`components/geometry/canvas-tool.ts`, barre d'outils de l'atelier) passe avant tout : un appui
relâché sans bouger de 4 px est un clic transmis avec le point visé — 8 px à la souris, 20 px au
doigt —, rien ne se glisse, le survol met ce point en évidence et va à `hover` ; le calque
`overlay`, au-dessus des objets, porte le fantôme d'une construction ; la prop `neutralLabels`
(vue Géométrie de l'atelier, défaut false) écrit les noms — étiquettes `.label` et textes
`.geo-text` — en `var(--color-foreground)` au lieu de la couleur de l'objet (`labelFill`) ; la prop `viewGestures`
(vue Géométrie de l'atelier, défaut false) ajoute les gestes de la vue : deux doigts la déplacent
(leur milieu) et la zooment (leur écart), quel que soit l'outil — un appui d'outil en cours ne
clique plus, un glisser délégué en cours ignore le second doigt ; sans outil, un glisser sur le
fond, souris ou doigt, la déplace ; le déplacement suit `clientX`/`clientY`, pas `movementX`,
absent au doigt sur certains navigateurs ; `setPointerCapture` passe par `capture`, qui tolère un
pointeur déjà levé) et
`rendu: normal|croquis|mixte` (`renderMode` normal / rough / mixed). Mêmes mesures que le bloc
statique : largeur de la fenêtre selon la taille (280 / 400 / 560 px), hauteur isotrope, marge de
26 px pour les axes ; sur un écran plus étroit, la toile se réduit et garde la fenêtre entière.
Les champs « Affichage » écrivent la ligne de leur clé (ajoutée avant `---` si absente, retirée
si vidée) et se relisent dans le texte : l'en-tête modifié à la main met les champs à jour ; le
script n'est jamais réécrit. « Prendre le cadrage actuel » écrit en `fenetre:` la vue de
l'aperçu (zoom à la molette, déplacement barre d'espace enfoncée), marge des axes retirée. Le zoom de la toile
est borné à [min(5, échelle initiale / 4) ; max(200, échelle initiale × 4)] px par unité : une
fenêtre de 100 unités dézoome encore.

**Pages.** `/dashboard/teacher/figures` : liste filtrable (filtres dans l'adresse), lien
« Figures » de la barre latérale du prof ; `…/new` et `…/[id]/edit` (l'auteur seul : la figure
publique d'un autre rend 404). `/figures/[id]` : page publique, sans compte, `noindex`, hors
sitemap, sans tags (`anon` ne lit pas `resource_tags`) et sans bouton retour (aucune page
parente) ; le filtre `is_public` y est explicite, si bien qu'une figure privée rend la même 404
qu'une figure inexistante, même pour son auteur. Le script ne s'exécute que dans le navigateur.

**Limites connues.** Le serveur n'exécute pas le script : le refus d'un script en erreur est un
contrôle du formulaire, pas une garantie (en-tête compris). La `description:` de l'en-tête n'est
pas encore lue par la toile (son `aria-label` reste générique). La garde du layout prof
(`dashboard/teacher/+layout.server.ts`) n'admet que le rôle `teacher` : un admin n'atteint pas
ces pages. La citation d'une figure dans le cahier et le cours est le lot 2.

_Vérifié le 2026-12-08._

## 8. Comment étendre

### Nouveau builtin

1. Écrire les comportements attendus en français (TDD collaboratif, CLAUDE.md § Planning) ; regarder
   d'abord le handler le plus proche.
2. `function handleX(ctx: BuiltinCtx)` dans `dsl/builtins.ts`, puis `HANDLERS.set('x', handleX)`.
3. **Ajouter `'x'` à `BUILTIN_NAMES`** : sans lui, l'interpréteur ne l'appelle jamais.
4. La création passe par une méthode `figure.createXxx` (`graph/figure.ts`).
5. Erreurs structurées `{ summary, hint, forms }` ; une direction se lit par `resolveDirection`,
   un nombre de points par `requireNPoints`.
6. Un objet principal retourné ; les intermédiaires créés `{ visible: false }`, accessibles par un
   accesseur.
7. Tests dans `dsl/__tests__/`, une ligne dans [dsl-builtins.md](dsl-builtins.md).
8. Bloc ` ```figure ` : si le PDF ne sait pas le dessiner ou si le calcul est coûteux, l'ajouter à
   `REFUSED_CALLS` (`ubumark/utils/figure-scene.ts`).
9. Animation : nouvelle voie dans `core/choreographies/` + une ligne dans `registry.ts`.

### Nouveau type d'objet `Geo*`

Interface + garde `isXxx` + union `GeoElement` dans `types/elements.ts` · branche dans
`compute-position.ts` · les quatre surfaces de rendu (§ invariants) · `serializer.ts` si le script
doit faire l'aller-retour · `interaction/` s'il se manipule · `DRAWABLE_TYPES` de `figure-scene.ts`
s'il doit passer au bloc ` ```figure `.

_Vérifié le 2026-12-08._

## 9. Tests

| Où                                        | Fichiers                                               | Cas (`it`/`test`)                                            |
| ----------------------------------------- | ------------------------------------------------------ | ------------------------------------------------------------ |
| `src/lib/geometry-core/**/__tests__/`     | 174                                                    | ~3 560                                                       |
| `src/lib/constructions-v2/**/__tests__/`  | 29                                                     | ~470                                                         |
| `components/geometry/__tests__/` (client) | 3 + harnais `InstrumentHarness.svelte`                 | thème, instruments, aperçu de figure stockée, flocon de Koch |
| `ubumark/__tests__/figure/`               | bloc ` ```figure ` (parseur, scène, Typst, étiquettes) |                                                              |

`dsl/__tests__/` porte plus de la moitié des fichiers (98). Lancer un fichier ciblé :

```bash
pnpm test:server src/lib/geometry-core/graph/__tests__/parametric-newton.test.ts
pnpm test:client src/lib/components/geometry/__tests__/GeometryCanvas.theme.svelte.test.ts
```

Angles morts connus : `compute-position.ts` n'est testé qu'à travers le DSL ; `rendering/bezier.ts`
n'a qu'un fichier de test dans le module (`bezier-monotone.test.ts`), plus le bloc `bezier` de
`src/lib/grapheur/__tests__/evaluator.test.ts`.

_Vérifié le 2026-12-08._

## 10. Décisions

Pas d'ADR propre à la géométrie ; le PDF suit [ADR 0004](../../adr/0004-pdf-typst-et-jspdf.md)
(Typst). Décisions de conception encore vraies (avril–mai 2026) :

- **SVG plutôt que Canvas** : < 500 objets en contexte scolaire, export et texte LaTeX simples,
  inspection au DOM.
- **Cœur fonctionnel + graphe de dépendances + Svelte en surface** : formules pures, recalcul
  topologique des seuls objets sales, pas de machine à états XState ni de classes profondes.
- **Deux régimes de calcul** : exact (`MathNode`) pour ce qui est défini par le script, flottant
  pendant le drag et pour l'échantillonnage ; pour comparer, préférer les égalités polynomiales
  (AB² = 25 plutôt que AB = 5).
- **Annuler par deltas**, pas par instantanés.
- **Repère partagé avec le grapheur** : `viewport/`, `bezier.ts`, `colors.ts` vivent dans
  `geometry-core`.
- **Un builtin = un objet** (2026-05) : plus de tuples sauf pluriel intrinsèque ; `montre` /
  `masque` pour la visibilité ; anciennes macros de `stdlib.ts` devenues builtins (le mot-clé
  `macro` reste aux auteurs). `polygone_regulier` et `etoile` rendent un polygone.
- **Animation séparée du moteur** : `geometry-core` ignore le temps ; `constructions-v2` pilote un
  stepper et des directives. (La décision d'avril de laisser l'ancien `constructions/` hors du
  moteur a été dépassée : `constructions-v2` est construit SUR le DSL.)

Abandonné ou jamais fait : machine à états d'outils (création d'objets à la souris), index spatial
RBush, prédicats de vérification branchés sur des exercices (le module `validation/`, sans
appelant, a été retiré, M70). Les figures faites par l'élève sont jugées ailleurs : case « figure » des questions, `src/lib/questions/construction/`
([questions](../questions.md)).

_Vérifié le 2026-12-08._

## 11. Points ouverts

- `src/lib/utils/game/challenge-variables.ts` évalue encore par `new Function` une expression
  venue de `game_challenges` (hors module ; à remplacer par `compile()`). Seule l'arithmétique y arrive (liste blanche `ARITHMETIC_ONLY` : chiffres, `.`,
  `e`, opérateurs, parenthèses, `Math.sqrt`) ; tout autre texte rend `NaN`. En prod, aucun des
  464 défis n'a de variable ou de réponse de type `expression` (non vérifié le 2026-12-08), et seul le prof peut écrire la
  table.
- La CSP autorise `unsafe-eval` pour Typst (`src/hooks.server.ts`).
- `figure.ts` (~5 000 lignes) et `builtins.ts` (~7 400 lignes) sont les deux plus gros fichiers.

_Vérifié le 2026-12-08._

Historique (audits de mai 2026, journaux de chantier) : `docs/archive/` — ne décrit pas le code actuel.
