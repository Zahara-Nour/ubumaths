---
rubrique: outils
couvre:
  - 'src/lib/grapheur/**'
  - 'src/lib/components/grapheur/**'
  - 'src/lib/stores/grapheur*.ts'
  - 'src/lib/geometry-core/viewport/**'
  - src/lib/geometry-core/rendering/bezier.ts
  - src/lib/geometry-core/rendering/colors.ts
  - src/lib/geometry-core/graph/parametric-calculus.ts
  - src/lib/ubumark/parser/courbe-parser.ts
  - src/lib/ubumark/utils/courbe-scene.ts
  - src/lib/atelier/plot-sync.ts
  - src/lib/atelier/display.ts
  - 'src/routes/(public)/grapheur/**'
  - 'src/routes/(protected)/dev/banc-trace/**'
  - scripts/banc-trace-numworks.ts
verifie: 2026-12-08
---

# Le grapheur

> Synthèse des journaux archivés `docs/archive/wip/grapheur-*`, `suites-grapheur-progress.md`,
> `dissoudre-doublons-grapheur-progress.md` et des chantiers couleurs. Revérifiée en entier le
> 2026-12-08 (`verifie:`).

## En clair

### Ce que ça fait

Le grapheur est **le dessin des courbes** de Chiphre. Ce n'est plus une page à lui : c'est la vue
**Graphe** de l'Atelier (l'adresse `/grapheur` ouvre l'Atelier sur cette vue, voir
[atelier.md](atelier.md)), et le même dessin sert la calculatrice (applications Fonctions et
Suites). Les blocs « courbe » des exercices et les courbes des figures de géométrie partagent sa
façon de tracer.

Il dessine trois sortes d'objets sur un repère :

- des **fonctions** `y = f(x)`, avec un **curseur** pour chaque lettre libre (`a x² + 1`) ;
- des **suites**, en nuage de points (n ; uₙ) ou, pour une suite récurrente, en **escalier** ;
- des **nuages de points** tirés de deux listes.

Sans qu'on demande rien, il **marque** sur chaque fonction ses zéros, son minimum et son maximum,
ses asymptotes (en pointillés, avec leur équation : `x = 1`, `y = e`, `x = π/2`) et les points où
deux courbes se coupent. Ces valeurs sont **exactes quand c'est possible** (au survol : `x = √3`),
sinon approchées, jamais une approchée présentée comme exacte. Elles viennent du même moteur de
calcul que la console de l'Atelier, qui donne donc la même réponse que le dessin.

Le menu de la carte d'une fonction coche en plus la **« Tangente »** en un point, l'**« Aire sous
la courbe »** entre deux bornes et la **« Lecture graphique »** (un point qui glisse sur la courbe
avec son étiquette, et ses pointillés vers les axes). Tangente ou aire cochée, un panneau de
réglages s'ouvre sous la carte : l'abscisse du point de tangence, les bornes de l'aire, et deux
cases de plus, « cercle osculateur » et « longueur » de la courbe. L'action « Dériver » crée une
carte f′ qui suit f, tracée de la couleur de f.

Le tracé est soigné : il ne relie jamais les deux branches d'une courbe de part et d'autre d'une
valeur interdite (1/x), il affine là où la courbe tourne vite, et une fonction définie sur un
intervalle ou par morceaux montre ses bornes par un rond plein (valeur prise) ou creux (non
prise).

**Couleurs** : quatre couleurs et deux styles de trait, soit huit courbes distinctes ; au-delà de
quatre couleurs, un élève daltonien ne les distinguerait plus. Les couleurs suivent le mode clair ou
sombre de l'écran. La tangente et f′ sont en tirets, f″ en pointillés, de la couleur de f.

**Gestes** : glisser déplace la vue ; glisser le long d'un axe étire cet axe seul ; à deux doigts,
on zoome et on déplace ; la molette zoome. Les boutons, en haut à droite : « Zoom avant », « Zoom
arrière », la maison (« Réinitialiser la vue »), **« Ajuster »** (cadre la hauteur sur les courbes
visibles, sans se laisser écraser par une valeur interdite comme celle de 1/x en 0), la grille
(touche G), l'export, « Agrandir le graphe » (Échap pour en sortir) et la flèche qui replie ces
outils. « Ajuster » prévient s'il n'y a aucune courbe à cadrer.

**Export** (« Exporter le graphique ») : « SVG (vectoriel) », un dessin à agrandir sans perte,
« PNG » ou « PNG HD (2x) », toujours aux couleurs
du mode clair, pour une fiche ou un diaporama.

Le grapheur **ne garde rien** : c'est l'Atelier (ou la calculatrice) qui garde les objets, et le
dessin les montre. Déplacer la vue ou toucher une courbe ne modifie aucun objet.

<!-- capture: /grapheur?f=(x%2B1)/(x-1)&f=x^2/4-2 format=ordi zone=".graph-frame" -->

![La vue Graphe sur ordinateur : une fonction rationnelle avec ses deux asymptotes en pointillés et leurs équations, une parabole, leurs zéros et leurs points d'intersection marqués](images/grapheur-asymptotes.webp)

### Comment s'en servir

**Le prof et l'élève** — dans l'Atelier, vue Graphe :

1. Créer une fonction (« + Fonction », ou `f(x) = x^2 − 3x` dans la console) : elle est tracée,
   avec ses points marqués. L'œil de la carte la cache ou la montre.
2. Survoler un point marqué donne ses coordonnées ; cliquer sur un terme de suite épingle son
   étiquette (décimale, puis exacte, puis cachée).
3. Le menu de la carte coche la tangente, l'aire, la lecture graphique ; leurs abscisses et
   bornes se règlent dans le panneau qui s'ouvre sous la carte.
4. « Ajuster » quand la courbe sort du cadre ; la maison pour revenir à la vue de départ.
5. « Exporter le graphique » pour en faire une image.

**En classe**, un lien `/grapheur?f=x^3-3x&f=x^2` trace directement jusqu'à huit fonctions à
projeter, sans toucher l'atelier de l'ordinateur.

Dans la **calculatrice**, le même dessin n'a pas de marques d'office : elles ne viennent que des
outils que l'élève demande (« Sur la courbe de f »), et le point de lecture n'apparaît qu'au
toucher de la courbe ([calculatrice.md](calculatrice.md)).

### Les décisions et pourquoi

- **Un seul grapheur, dans l'Atelier** (2026-09, puis 2026-10-25 avec le retrait de l'ancienne
  calculatrice `/calc`) : l'ancien Grapheur autonome et son panneau de saisie sont devenus la vue
  Graphe. `/grapheur` reste comme adresse, pour les favoris et la projection.
- **L'Atelier tient les objets, le dessin les reflète** (2026-09-16) : rien ne remonte du dessin,
  pour qu'il n'y ait qu'un seul endroit où une fonction est définie.
- **Les marques sont des réponses du moteur de calcul** (ADR 0049, décembre 2026) : zéros,
  extremums, intersections, tangente, aire et asymptotes sont demandés au même moteur que la
  console ; avant, le dessin les cherchait par un balayage à lui, qui ratait une tangence entre deux
  courbes ou inventait une asymptote.
- **Exact d'abord, approché en repli, sans le dire** quand l'exact manque ; jamais l'inverse.
- **À un saut, le rond plein peut être un extremum** (David, 2026-12-26) : pour `x + 1 si x < 0,
x − 3 sinon`, le point (0 ; −3) est marqué minimum, puisque f(0) est plus petit que toutes les
  valeurs voisines. Un rond vide n'est jamais marqué, et un saut par-dessus l'axe n'est pas un zéro.
- **Quatre couleurs × deux traits** (chantier couleurs) : au-delà, des couleurs ne restent pas
  distinctes pour un daltonien avec un contraste suffisant. Une courbe retient une couleur « de la
  palette », pas un code de couleur, pour suivre le mode sombre.
- **L'export toujours en clair** : une image exportée en sombre serait illisible imprimée.
- **Une asymptote d'un seul côté n'est tracée que de ce côté** (David, 2026-09-15).
- **Nuage ou escalier, pas les deux** pour une suite : leurs abscisses ne mesurent pas la même
  chose (le rang, ou la valeur du terme).
- **Le tracé amélioré pour l'Atelier et la calculatrice ensemble** (chantier calculatrice,
  décision 26) : zoom à deux doigts, zoom sur un axe, « Ajuster », et un banc de courbes difficiles
  (sin(1/x), ln près de 0, tan x…) comparées à la NumWorks ; un défaut vu sur le banc va au registre
  des écarts. Pas de second moteur de tracé.
- **Trop de marques, plus de marques** (David, 2026-12-02) : au-delà de 3 étiquettes d'asymptotes
  dans la fenêtre, seule celle qu'on survole montre son équation (tan x en posait six) ; au-delà
  de 12 zéros et extremums sur une courbe (x sin x), aucune marque au repos, mais le survol les
  trouve.
- **Pendant un geste**, le dessin se simplifie et les marques disparaissent, puis reviennent au
  relâchement : sinon chaque cran de molette recalculait tout.

### Ce qu'on pourrait améliorer

- Au **doigt**, pas de survol : au-delà de 3 asymptotes dans la fenêtre, leurs équations ne se
  voient pas.
- Pour un lecteur d'écran, la description du dessin est **sans accents** (« Graphique
  mathematique », V267).
- Sur un nuage de points, les **huit places** (couleur et trait) n'ont pas chacune leur forme de
  point (D6, reporté le 2026-11-03).
- Laissés de côté : l'escalier n'est pas cadré par « Ajuster » ; les suites d'ordre 2 et les sommes
  ne se tracent pas.

## À quoi ça sert

Le **moteur de tracé** de fonctions sur un repère : courbes `y = f(x)`, suites (rangs ou
escalier), nuages de points, avec curseurs de paramètres, points remarquables (zéros, extremums,
intersections), asymptotes, tangente, aire sous la courbe, cercle osculateur et export SVG/PNG.

Le grapheur n'est **plus une page autonome** : c'est la vue **Graphe** de l'atelier
([atelier.md](atelier.md)). Le conteneur complet (`GrapheurContainer`) n'a qu'un hôte ; d'autres
montent `GraphSVG` seul, chacun avec son propre `GrapheurStore` :

| Hôte                                                    | Instance                                           | Panneau de saisie           |
| ------------------------------------------------------- | -------------------------------------------------- | --------------------------- |
| `/atelier` et `/grapheur`                               | `new GrapheurStore()` par atelier, sans sauvegarde | « Mes objets » de l'atelier |
| Calculatrice, applis Fonctions et Suites (`GraphSVG`)   | `new GrapheurStore()` par appli                    | celui de l'appli            |
| `/dev/banc-trace` (`BancTraceGraph.svelte`, `GraphSVG`) | `new GrapheurStore()` par cas                      | aucun                       |

Il n'y a plus de singleton `grapheurStore`, de sauvegarde propre au grapheur ni de panneau de
saisie propre (ils ont disparu avec l'ancien `/calc`). La clé `chiphre-grapheur-state` reste dans
`WORK_DATA_KEYS` (`work-data.ts`) : les anciennes données sont effacées à la déconnexion.

`/grapheur` (`src/routes/(public)/grapheur/+page.svelte`) **ouvre l'atelier** sur la vue Graphe ;
ce qu'elle fait des liens `?f=` et `?a=` est décrit dans [atelier.md](atelier.md), pas ici.

**Vocabulaire du code** (CONTEXT.md ne définit pas ces termes) : un **traçable** (`Plottable`)
est une fonction explicite, une suite ou un nuage ; une **place** (`CurveSlot`) est un couple
couleur + style de trait ; la **fenêtre** (`Viewport`) est le rectangle `xMin…yMax` affiché.

_Vérifié le 2026-12-08._

---

## Carte du code

### Modèle — `src/lib/grapheur/`

| Fichier                                                                                    | Rôle                                                                                                                                                                                                         |
| ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `src/lib/grapheur/types.ts`                                                                | Union `Plottable`, `Parameter`, types d'analyse, `COORDINATE_LIMIT`                                                                                                                                          |
| `src/lib/grapheur/evaluator.ts`                                                            | Saisie LaTeX → AST mathAST (`parseFunction`), évaluation (`evaluateAt`, `createEvaluator`), variables libres                                                                                                 |
| `src/lib/grapheur/analysis.ts`                                                             | Zéros, extremums, asymptotes (`analyzeFunction`, `analyzeAllFunctions`), dérivée, tangente, intégrale, courbure, caches (`sampleCached`)                                                                     |
| `src/lib/grapheur/asymptote-labels.ts`                                                     | Placement des étiquettes d'asymptotes dans le cadre (`placeAsymptoteLabels`)                                                                                                                                 |
| `src/lib/grapheur/intersections.ts`                                                        | Intersections entre courbes visibles (`findAllIntersections`), demandées au registre (`registry-questions.ts`)                                                                                               |
| `src/lib/grapheur/registry-questions.ts`                                                   | Questions posées au registre des commandes : `.solve f = 0` / `f = g` `dans ]xMin ; xMax[`, lecture des points rangés (`solvedPoints`) ; `.variations`, `.tangent`, `.integrate`, `.asymptotes` (C10b-2 à 4) |
| `src/lib/grapheur/piecewise-points.ts`                                                     | Zéros, extremums et intersections, fonction par morceaux comprise (`zerosOf`, `extremaOf`, `crossingsOf`)                                                                                                    |
| `src/lib/grapheur/restriction.ts`                                                          | Courbe restreinte à un ensemble : morceaux à tracer (`pieceViewports`, `cutViewports`), points de bord (`curveMarkers`), analyses filtrées                                                                   |
| `src/lib/grapheur/image-reading.ts`                                                        | Lecture graphique de l'image : point lu (`readingAt`), pointillés (`readingGeometry`), nombres écrits, aimantation, phrase lue                                                                               |
| `src/lib/grapheur/sequence.ts`                                                             | Suites explicites et récurrentes (`parseSequence`, `computeSequenceTerms`, `computeCobwebPath`)                                                                                                              |
| `src/lib/grapheur/exact.ts`                                                                | Valeur exacte d'un terme de suite (`exactTermValue`), ou `null`                                                                                                                                              |
| `src/lib/grapheur/pinned-labels.ts`                                                        | Étiquettes figées par un clic (`cyclePinnedLabels`) — non persistées                                                                                                                                         |
| `src/lib/grapheur/format.ts`                                                               | Forme décimale unique d'une valeur affichée (`formatGraphValue`), à la française : `0,375`, et `(1,5 ; 2,25)` pour un point                                                                                  |
| `src/lib/grapheur/slider.ts`                                                               | Curseur piloté par entiers (`toSliderIndex`, `fromSliderIndex`, `SLIDER_STEPS`)                                                                                                                              |
| `src/lib/grapheur/export.ts`                                                               | Export SVG / PNG (`prepareSvgForExport`, `exportSvg`, `exportPng`)                                                                                                                                           |
| `src/lib/grapheur/gestes-fenetre.ts`                                                       | Zoom à deux doigts (`pinchViewport`) et touche « Ajuster » (`fitToCurves`), sans DOM                                                                                                                         |
| `src/lib/grapheur/banc-trace.ts`                                                           | Banc des courbes difficiles (`BENCH_CASES`), comparé au simulateur NumWorks sur `/dev/banc-trace`                                                                                                            |
| `src/lib/grapheur/viewport.ts`, `src/lib/grapheur/bezier.ts`, `src/lib/grapheur/colors.ts` | **Ré-exports** de `geometry-core` (voir plus bas)                                                                                                                                                            |

### État — `src/lib/stores/`

| Fichier                              | Rôle                                                                                                                                     |
| ------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------- |
| `src/lib/stores/grapheur.svelte.ts`  | Classe `GrapheurStore` (runes) : traçables, paramètres, fenêtre, curseur ; en mémoire seulement                                          |
| `src/lib/stores/grapheur-context.ts` | `provideGrapheurStore` / `useGrapheurStore` : l'instance passée par contexte, erreur sans fournisseur ; `grapheurContext` pour les tests |

### Composants — `src/lib/components/grapheur/`

| Composant                                                                                               | Rôle                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `GrapheurContainer.svelte`                                                                              | Conteneur ; props `store` (fournie par l'appelant, mise en contexte), `expanded`, `onToggleExpanded`, `class`                                                                                                                                                                                                                                                                                                                                                |
| `GraphSVG.svelte`                                                                                       | Le SVG : taille, glisser (`pan`, `scale-x`, `scale-y`), deux doigts, couches, survol et clics                                                                                                                                                                                                                                                                                                                                                                |
| `GridLines.svelte`, `AxisLines.svelte`                                                                  | Grille et axes gradués, pas tiré de `computeGridStep` (geometry-core)                                                                                                                                                                                                                                                                                                                                                                                        |
| `FunctionCurve.svelte`, `IntegralArea.svelte`                                                           | Courbe d'une fonction (300 points, 100 pendant un geste) ; aire sous la courbe                                                                                                                                                                                                                                                                                                                                                                               |
| `SequencePlot.svelte`, `ScatterPlot.svelte`                                                             | Suite (rangs ou escalier) ; nuage de points                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `AsymptoteLines.svelte`, `SpecialPoints.svelte`, `IntersectionPoints.svelte`                            | Couches d'analyse                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `CurveHover.svelte`, `GraphLabel.svelte`                                                                | Survol aimanté et étiquettes (exacte au survol, cycle au clic)                                                                                                                                                                                                                                                                                                                                                                                               |
| `ImageReadings.svelte`, `ReadingSliders.svelte`                                                         | Lecture graphique de l'image : pointillés (couche SVG) ; point glissant (curseur ARIA en HTML, hors de l'image)                                                                                                                                                                                                                                                                                                                                              |
| `ColorPicker.svelte`, `LineWidthPicker.svelte`, `LineStylePicker.svelte`                                | Réglages de trait, réutilisés par une carte de l'atelier (`CurveSettings`)                                                                                                                                                                                                                                                                                                                                                                                   |
| `ViewportControls.svelte`, `ExportButton.svelte`, `CoordinatesDisplay.svelte`, `KeyboardHandler.svelte` | Zoom, vue de départ (icône maison), « Ajuster », export, « Agrandir le graphe » (⤢, seulement si l'appelant donne `onToggleExpanded`) ; ces icônes se replient derrière un bouton ‹ / › (dépliées par défaut, choix gardé en `localStorage`, clé `grapheur-outils-replies`, lu au montage), « Réduire » restant visible si le graphe est agrandi ; coordonnées, raccourcis clavier (`+ - flèches Échap g 0`), sauf touche déjà prise ou zone `data-own-keys` |

`GraphSVG` a quatre réglages pour qui l'embarque : `readingOnTouch` pose le point glissant au
toucher d'une courbe seulement (la calculatrice ; voir « Lecture graphique de l'image ») ;
`analysisMarks={false}` éteint les trois couches
d'analyse (asymptotes, points remarquables, intersections : la calculatrice, K8, ne marque que
ce que ses outils demandent) ; `overlay` est un snippet `(transformer, width, height)` dessiné
par-dessus les courbes ; `xName` nomme l'axe horizontal (`n` pour le nuage des termes de Suites,
K10a ; `x` par défaut, transmis à `AxisLines`). `outwardBounds` de `registry-questions.ts` est exporté : la calculatrice
pose la même fenêtre arrondie vers l'extérieur.

Branchement avec l'atelier : `src/lib/atelier/plot-sync.ts` (`syncPlots`) et
`src/lib/components/atelier/AtelierContainer.svelte` — décrits dans [atelier.md](atelier.md).
`syncPlots` transmet chaque définition en **LaTeX** (`graphLatexOf`), pas en notation maison :
le grapheur parse du LaTeX, et `\pi x` collé en `\pix` lui était illisible.
Il pose aussi une courbe qui n'est pas un objet : la droite y = x (`latex: 'x'`, couleur
`var(--color-muted-foreground)` hors palette, tirets `dashed`, épaisseur 1) quand f et sa carte `f⁻¹`
sont tracées — le grapheur de l'atelier n'est pas sauvegardé (`GrapheurStore` ne range rien).
Un nuage de deux listes reçoit les points des lignes où les deux colonnes de la grille ont un
nombre (`commonRows`, `src/lib/atelier/pairs.ts`, décision P1 du tableur intégré) : par rang, une
case vide décalait toutes les paires suivantes.

_Vérifié le 2026-12-08._

---

## Le modèle

### Traçables

`Plottable = ExplicitFunction | SequencePlottable | ScatterPlottable`, discriminé par `type`
(`'explicit' | 'sequence' | 'scatter'`), gardes `isExplicitFunction`, `isSequence`, `isScatter`.
Le store garde **un seul tableau** `functions` pour les trois (décision 1 des suites, 2026-09-04).
Une fonction porte en plus `showDerivative`, `tangentAt`, `integral` et le cercle osculateur, qui
partage l'abscisse de la tangente. La tangente est tracée en tirets (`dashed`) de la couleur de
sa courbe, la dérivée en pointillé fin (`dotted`) : les deux restent distinctes de f et entre elles.

**Restriction** (optionnelle, `ExplicitFunction.restriction`, lot 3 de
[atelier-intervalle-phase0.md](../archive/wip/atelier-intervalle-phase0.md)) : des morceaux NUMÉRIQUES
(`CurvePiece` : bornes réelles, ±∞ permis, ouvertes ou fermées). `FunctionCurve` échantillonne
chaque morceau à part (un sous-chemin `M…` par morceau) et marque chaque borne finie visible d'un
cercle : plein (`endpoint-closed`, couleur de la courbe) si fermée, creux (`endpoint-open`,
contour de la couleur de la courbe, intérieur `--color-graph-bg`) si ouverte — comme
`functionToSVG` de geometry-core. Pas de point là où la fonction n'a pas de valeur (`1/x` sur
`]0;5]` en 0). Zéros, extremums (`restrictAnalysis`), intersections et survol hors de l'ensemble
sont écartés ; une asymptote verticale au bord reste, une horizontale ne garde que le côté infini
atteint. La dérivée du grapheur hérite de la restriction, la tangente non. Seul l'atelier la pose ;
jamais sérialisée (il la repose à chaque synchronisation). Sans restriction, rien ne change.

**Fonction par morceaux** (chantier `fonctions-par-morceaux`, PR 3) : `FunctionCurve` coupe aussi
le tracé à chaque coupure de l'arbre (`piecewiseCutsOf`, `cutViewports` : un écart de `CUT_PROBE` = 10⁻⁶ × max(1, |a|) de part
et d'autre, le tracé ne prend jamais la valeur pile à la coupure — un point isolé y ferait une
pointe). Ses ronds viennent de `curveMarkers` : bornes de l'ensemble (`endpointMarkers`) et
coupures (`piecewiseMarkers`, règle `cutMarkers` de mathAST, commune avec `functionToSVG`) — plein
là où la valeur est prise, vide sinon, point plein isolé ; une borne qui est aussi une coupure ne
garde que les ronds de la coupure (jamais deux cercles au même endroit).
Le grapheur ne juge pas la tangente ni l'aire : c'est l'atelier qui ne les lui passe pas quand
elles sortent de l'ensemble (`allowedDisplay`, décision f du 2026-10-13, voir [atelier.md](atelier.md)).

_Vérifié le 2026-12-08._

### Lecture graphique de l'image

**Lecture** (optionnelle, `ExplicitFunction.reading`, lot 3 bis de
[atelier-refonte-interface-phase0.md](../archive/wip/atelier-refonte-interface-phase0.md)) : présente =
option allumée. `reading.at` porte les abscisses lues dans la console de l'atelier (3 au plus),
`reading.name` le nom écrit dans les phrases (`f`, `f′`). L'atelier la pose, et la calculatrice
(appli Fonctions : la courbe en cours, sans abscisse lue, `FonctionsApp.svelte`) ; comme la
restriction, elle n'est jamais sérialisée. Pour chaque abscisse, et pour le point glissant de la
courbe, `ImageReadings` (au-dessus des courbes, sous les points remarquables) dessine en
pointillés de la couleur de la courbe le trait de `(a ; 0)` au point puis du point à `(0 ; f(a))`
— un axe hors de la fenêtre se lit sur le bord —, le point, et **une seule étiquette collée au
point**, `f(2) = 4` ou `f(1,41) ≈ 1,99` (`GraphLabel` ; chaque nombre exact s'il tient en deux
décimales, sinon arrondi au centième, et `≈` dès que l'un l'est ; à partir de 10¹⁵, écriture
scientifique, `1 × 10²¹`, les centièmes n'y étant plus sûrs). Rien hors de l'ensemble de
définition ni hors de la restriction (`readingAt`). Une seule étiquette, au point : deux boîtes
posées sur les axes, loin du point, se chevauchaient (E28).

**Le point glissant au toucher** (`GraphSVG` `readingOnTouch`, la calculatrice) : pas de point
d'office ; un toucher (appui sans glisser) à moins de 24 px d'une courbe lue y pose son point,
aimanté au demi (sauf si le demi sort de la restriction) et retire les autres ; un toucher
ailleurs les retire tous ; une courbe cachée ou supprimée perd le sien. Sans le réglage (l'Atelier), le point est posé
au milieu de la fenêtre.

Le point glissant (`ReadingSliders`) est un `role="slider"` en **HTML, à côté du SVG** : le SVG est
`aria-hidden` et enveloppé dans `role="img"`, dont les enfants ne sont pas atteignables. `GraphSVG`
a donc un cadre (`.graph-frame`) autour de l'image. Sa position vit dans `GraphSVG`
(`SvelteMap`, non sauvegardée) : au milieu de la fenêtre, aimantée, jusqu'au premier geste. Glissé
(souris, doigt : `touch-action: none`, propagation arrêtée pour ne pas déplacer le graphe),
aimanté aux entiers et aux demis ; ← → ↑ ↓ par la sous-grille, Page ↑ / ↓ par la grille, Début /
Fin aux bornes de la fenêtre (aimantées vers l'intérieur), touches consommées (`preventDefault`)
pour que `KeyboardHandler` les laisse. Un geste interrompu (`pointercancel`, capture perdue) arrête
le glissé. Fenêtre déplacée : le losange reste au bord et `aria-valuemin` / `aria-valuemax`
s'élargissent pour contenir la vraie abscisse. `aria-valuetext` : « Lecture de f en x = 2 : f(2) =
4 » ; une région polie l'annonce au relâchement d'un glissé, une même annonce répétée étant relue
(espace insécable en alternance).

**Paramètres** : une lettre libre (`PARAMETER_NAMES`, hors `RESERVED_PARAMETER_NAMES` = `x n e
pi i`), une valeur et des bornes. `bindParameters` substitue les valeurs dans l'AST avant
échantillonnage et analyse ; un nœud distinct par jeu de valeurs sert de clé de cache.

_Vérifié le 2026-12-08._

### Suites

`src/lib/grapheur/sequence.ts` existe parce que `compile()` refuse les indices (`u_n` est réécrit
en variable) et que `createEvaluator` ne lie que `x`. Deux modes (`SequenceMode`) : explicite
`u_n = f(n)` et récurrence d'ordre 1 `u_{n+1} = f(u_n)` (ordre 2 et sommes : hors périmètre).

Deux **représentations exclusives** (`SequenceRepresentation = 'ranks' | 'cobweb'`) : superposer
le nuage `(n, u_n)` et l'escalier n'a pas de sens, l'abscisse ne porte pas la même grandeur. Une
suite dont l'expression dépend de `n` ne peut pas être en escalier (`supportsCobweb`) et retombe
sur les rangs. Plafond : `MAX_SEQUENCE_TERMS = 1000`.

Lecture d'un terme : le survol montre la **valeur exacte** (`exact.ts`, plafonds `MAX_EXACT_RANK
= 300` et `MAX_EXACT_LATEX_LENGTH = 2000`, sinon décimale) ; un clic fige une étiquette, cycle
`décimale → exacte → disparue`. Les étiquettes figées ne sont **jamais sérialisées**.

Le moteur de suites sert aussi le bloc ubumark ` ```courbe ` (`src/lib/ubumark/parser/courbe-parser.ts`,
`src/lib/ubumark/utils/courbe-scene.ts`) : le modifier, c'est modifier ce bloc. Ce bloc a aussi son
geste « placer des points », son geste « tracer une droite » (`tracer:`), son geste « tracer un vecteur » (`tracer: vecteur`, combinaison `u + v` comprise, origine imposée `depuis A` ou extrémité imposée `vers B`, outil 93), son geste « tracer une courbe point par point » (`tracer: courbe`, outil 60), son geste « construire l'escalier » d'une suite récurrente (`construire N`, à la place d'`escalier`, `scene.start`, u₀ sur l'axe), ses vecteurs donnés (`vecteurs:`, flèches de la scène, `scene.vectors`), sa courbe de données (`données:`, ligne brisée de la scène, `scene.data` ; nombres des abscisses sous le cadre quand l'axe le coupe, `scene.axes.xLabelsY`, outil 116), son second axe vertical (`droite:` et `données droite:`, outil 115, `scene.rightAxis` : graduations en face de celles de gauche, série ramenée à l'échelle de gauche, `rightAxisTicks` / `rightAxisProblem`), son corrigé dessiné (`solution: oui`, réponse du geste en vert, `solvedOverlay`) et ses titres d'axes, décrits dans [ubumark](ubumark.md) (Repère à placer) :
le pas de grille automatique (`courbeGridSteps`) y est partagé par la scène, le parseur et l'écran ;
il dépend de la forme de la figure (4:3, ou celle de la fenêtre avec `repere: orthonormé`).
En évaluation notée, `placer: A=? ; B=?` (coordonnées masquées) se lit aussi : point de remplacement,
ni nœud ni fenêtre vérifiés ([ubumark](ubumark.md), invariant 12).

_Vérifié le 2026-12-25._

### Échantillonnage et fidélité du tracé

L'échantillonnage vit dans `src/lib/geometry-core/viewport/sampler.ts` (`sampleFunction`), partagé
avec le bloc ` ```courbe ` (`courbe-scene.ts`) et avec `courbe()` du DSL de géométrie
(`sampleWithDerivative`, abscisses non uniformes, qui aboutit au même `buildCurve`). Trois corrections de septembre 2026, toutes **mesurées** :

- **Pôles** (`buildCurve`, `marchToward`) : la singularité est localisée par dichotomie, les
  branches prolongées jusqu'à sortir du cadre, les ordonnées écrêtées à ± une hauteur de fenêtre.
  Plus de pont entre deux branches, plus de branche tronquée.
- **Fidélité** (`refineByLevels`, `smoothCurve`) : subdivision tant que le milieu s'écarte de la
  corde de plus de 1/400 de la hauteur (≈ 1 px), profondeur ≤ 6, budget de deux fois le nombre
  d'échantillons. Le critère est l'écart **vertical**, pas perpendiculaire (ce dernier ne se
  déclenchait jamais).
- **Spline** (`src/lib/geometry-core/rendering/bezier.ts`, `monotoneSlopes`) : limiteur de pente
  de Fritsch-Carlson pour un graphe de fonction (abscisses strictement monotones) — Catmull-Rom
  faisait des crochets à côté des valeurs écrêtées.

Pendant un geste (`isInteracting`), `FunctionCurve` passe à 100 points et à une polyligne, et les
couches d'analyse (zéros, extremums, asymptotes, intersections, survol) dorment : elles ne tournent
qu'une fois, à la fin du geste. Glisser marque le geste de l'appui au relâchement. Les **gestes
brefs** — cran de molette, boutons « Zoom avant/arrière », touches `+` `=` `-` et flèches — le
marquent jusqu'à 150 ms après le dernier (`briefGesture()` du magasin, `BRIEF_GESTURE_DELAY`) :
une touche tenue ou des clics enchaînés n'analysent qu'une fois. Un geste bref ne clôt pas un
glisser en cours (`setInteracting` le tient) ; un démontage du graphe clôt le geste bref en cours
(`endBriefGesture()`). Comme pendant un glisser,
les points remarquables et les étiquettes épinglées disparaissent le temps du geste (choix assumé :
les garder imposerait l'analyse à chaque cran). Sans cela, chaque cran ou appui relançait toutes les analyses : ~150 ms par cran avec dix
courbes sur un processeur bridé ×6 (mesures du 2026-11-11).

_Vérifié le 2026-12-08._

### Gestes : deux doigts, axes, « Ajuster »

Chantier calculatrice, K5 (décision 26), dans le graphe commun à l'atelier et à la calculatrice :

- **Un doigt ou la souris** : glisser déplace la vue ; glisser le long d'un axe (à 20 px près)
  zoome sur cet axe seul (`scale-x`, `scale-y`).
- **Deux doigts** : `GraphSVG` suit les pointeurs posés (`activePointers`). Le second ouvre le
  geste ; `pinchViewport` calcule toute la fenêtre depuis son départ : l'écart des doigts fixe le
  zoom (même rapport sur les deux axes), le point du repère sous le milieu des doigts y reste,
  glisser à deux doigts déplace. Le doigt qui reste reprend le déplacement sans saut ; un
  troisième ne change rien, ni en se posant ni en se levant ; `pointercancel` clôt le geste sans
  rien épingler ; le premier doigt d'un nouveau geste (`isPrimary`, par type de pointeur : la
  souris n'efface pas les doigts) oublie un doigt dont la levée s'est perdue. Les analyses
  dorment pendant le geste, comme pendant un glisser.
- **« Ajuster »** (bouton après la maison, `GrapheurStore.fitViewport`, `fitToCurves`) : les
  abscisses restent, les ordonnées montrent ce qui est visible (comme ZoomFit), avec 10 % de
  marge. Chaque courbe est lue en 401 abscisses, restriction comprise ; parmi ces ordonnées, les
  2 % extrêmes sortent du cadre seulement quand elles étirent la fenêtre plus de 4 fois (un
  pôle) : x² − 40 et eˣ sont montrés en entier, 1/x reste lisible. Prix assumé : un pic plus
  étroit que 4 % de la fenêtre (e^(−x²) entre −100 et 100) sort aussi. Les points des nuages et
  les termes des suites en rangs sont **tous** montrés ; l'escalier n'est pas cadré (ses abscisses
  ne sont pas des rangs). Courbe plate : une unité de part et d'autre. Rien de visible entre ces
  abscisses : message, vue inchangée. `fitViewport` de `geometry-core` (cadre sur des points) n'y
  sert pas : il ne sait pas écarter un pôle.
- La barre des boutons resserre ses espaces sous 640 px : ses huit boutons tiennent sur un
  téléphone de 375 px.

_Vérifié le 2026-12-08._

### Banc des courbes difficiles

`/dev/banc-trace` montre chaque cas de `banc-trace.ts` (sin(1/x), ln x près de 0, √x au bord,
x sin x sur [−100 ; 100], tan x, une fonction par morceaux) tracé en direct par `GraphSVG`, à côté
de la capture du simulateur NumWorks sur la même fenêtre (`static/dev/banc-trace/<id>.png`).
Les captures se refont par `pnpm exec tsx scripts/banc-trace-numworks.ts [<id>…]` : le script
ouvre le Grapheur du simulateur (compilé dans `extern/numworks-epsilon` du dépôt principal),
écrit l'expression, impose la fenêtre par le menu Axes (parcouru depuis « Valider », sa première
ligne variant), trace et garde la zone du graphe. Un défaut vu sur la page devient un écart du
registre, pas un correctif sans cas réel.

`sampleCached`, le cache d'analyse (`analyzeAllFunctions`) et celui des intersections
(`findIntersections`, par paire d'expressions et par fenêtre) évitent de tout recalculer à chaque
mouvement du curseur de tangente ; deux couches (`IntersectionPoints`, `CurveHover`) lisent les mêmes
intersections, et une courbe ajoutée ne calcule que ses paires nouvelles. Chaque cache se vide
au-delà de 200 fenêtres par expression (par paire pour les intersections).

_Vérifié le 2026-12-08._

### Analyse : zéros, extremums, asymptotes

**Zéros et intersections : une question au registre** (PR C10b-1 de `registre-reference`, ADR
0049, complément du 2026-12-03 : une seule réponse par question). La vue Graphe tape la même
ligne qu'un élève, en langue interne, avec l'expression déjà substituée : `.solve <f> = 0 dans
]xMin ; xMax[` (zéros), `.solve <f> = <g> dans …` (intersections), bornes arrondies **vers
l'extérieur** à un millième de la largeur de la fenêtre (deux fenêtres voisines posent la même
ligne ; un pas de plus, pour qu'un zéro sur le bord reste dans l'intervalle ouvert ; un nombre en
notation scientifique, `1e-7` d'un paramètre lié, est écrit en décimal plein, sinon relu avec e
d'Euler). Elle lit les **points rangés** de la réponse (`result.points` : abscisse et ordonnée,
exactes quand elles existent — `exactX`, `exactY` d'une intersection, montrés au survol) et
écarte ceux hors de la fenêtre. Un `WebReplEngine` partagé, sans contexte ; les réponses sont
gardées par ligne (500 au plus, puis vidées). Le registre refuse : aucun point. Le registre
cherche exactement, et son balayage (`findNumericRoots`) complète toujours l'exact : e^x − x − 2
a ses deux zéros, sin(x²) ses 63 zéros sur [−10 ; 10].

**Extremums : la même question au registre** (PR C10b-2) : `.variations <f> dans ]xMin ; xMax[`
(`variationsLine`, `extremaPoints` de `registry-questions.ts`, mêmes bornes et même cache). Le
registre range chaque extremum en point avec sa nature (`extremum` : minimum ou maximum, local ou
global), abscisse et ordonnée exactes quand l'étude les a (`exactX`, `exactY`, ordonnée réduite :
`1 + 4∜125/25`, `2√6/5`). L'étude exacte y est contrôlée par un balayage de f, repliée quand la
dérivée ne se calcule pas (√|x − 2| a son minimum en 2 ; |x − 2| s'étudie exactement, V194) ou que f'(x) = 0 n'est pas résolue
(détail dans [mathast/README.md](mathast/README.md)) : sin(x²) a ses 65 extremums sur
]−10 ; 10[ (l'ancien chemin en marquait 63). Au-delà de 40 extremums dans la fenêtre, l'étude
exacte n'est pas lancée (`1/cos(x)` dézoomé : 6 s auparavant). Fenêtre si dézoomée que le balayage
dépend de son pas (sin(100x) sur ]0 ; 1000[) : le registre refuse, et aucun extremum n'est marqué.

**Fonction par morceaux** (V313, `piecewise-points.ts`) : le registre ne relit pas `{ … si … }`.
`zerosOf`, `extremaOf` et `crossingsOf` découpent la fenêtre aux coupures (`exactPiecewiseCuts`,
celles des deux courbes pour une intersection) et posent la question de chaque morceau, sa formule
seule ; une expression sans morceaux passe telle quelle. Chaque coupure est jugée à part, sur la
valeur prise f(a) : zéro si elle est nulle, extremum si la courbe est du même côté à gauche et à
droite (`senseBeside`), rien quand f n'est définie que d'un côté. `2f(x) + 1` suit ; une condition
qui ne compare pas x seul à un nombre (`2x < 3`) ne donne aucun point. Avec un nombre à rallonge
(curseur), le balayage numérique est fait morceau par morceau aussi. À une coupure (`onCut`), la
marque n'a pas de contour blanc : il trouerait le rond plein, qui se lirait vide. Tests :
`morceaux-points-remarquables.test.ts`.

**Tangente et aire : au registre aussi** (PR C10b-3) : `.tangent <f> en x₀` et
`.integrate <f> de a à b` (`tangentLine`, `integralLine`, réponse entière gardée par ligne :
`askRegistryAnswer`). `tangentQuestion` (`analysis.ts`) rend une droite (pente exacte, ou mesurée
quand le registre ne sait pas dériver f ; |x − 2| en 3 a sa pente exacte, y = x − 2, V208), une tangente verticale (√x en 0 :
dite, pas tracée) ou le refus du registre (angle de |x − 2| en 2) ; `tangentAt` n'en garde que la
droite, tracée depuis l'arbre de la réponse. `integralUnder` prend la valeur du registre (exacte,
ou approchée sans primitive connue : e^(−x²) sur [0 ; 1] ≈ 0,7468, la même que `.intégrer`) et
garde son contour ; `integralRefusal` rend la phrase du registre, mot pour mot.

`analyzeFunction` est **hybride** : quand l'AST est disponible (`buildAnalysisAST`), zéros,
extremums et asymptotes viennent du registre (ci-dessus et ci-dessous) ; sinon balayage numérique
(`findRoots`, `findExtrema`, `find*Asymptotes`). Un nombre de plus de 10 chiffres significatifs (`0.3333333333333333`) coupe tout
le chemin exact, asymptotes comprises (`hasUnwieldyNumber`) : l'arithmétique exacte y prenait
plusieurs secondes, dans l'interface (2026-10-15). Un échantillon presque nul n'est une racine que si |f| y est un **minimum local**
(`touchesZero`, mathAST) : un seuil absolu donnait à e^(−x) une racine par échantillon au-delà de
x ≈ 28 (2026-10-15).

**Asymptotes : au registre** (PR C10b-4, 2026-12-04) : `.asymptotes <f> dans ]xMin ; xMax[`
(`asymptotesLine`, `registryAsymptotes` de `registry-questions.ts`, réponse entière gardée par
ligne ; l'intervalle ne borne que les verticales). Le registre range chaque asymptote
(`result.asymptotes` : genre, côté, coefficients à pleine précision, équation LaTeX, `approached`) ;
`asymptotesFromRegistry` (`analysis.ts`) les range dans les quatre familles du tracé : une
asymptote exacte porte son équation (`exactLatex`, verticales comprises : `x = \dfrac{\pi}{2}`),
une approchée aucune (l'étiquette écrit la valeur mesurée) ; une famille de verticales rangée
seule (trop serrées dans la fenêtre) n'est pas tracée ; les verticales hors de la fenêtre sont
écartées. Refus du registre : aucune asymptote. Ligne que le registre ne relit pas
(`PARSE_ERROR` : une fonction par morceaux s'écrit `{ … si … }`, qu'il ne lit pas) : la question
n'a pas été posée, `registryAsymptotes` rend `null` et le sondage d'avant reprend (revue de C10b-4). Le calcul (division euclidienne d'une fraction
rationnelle, limites L, m, p, discontinuités de `getAllDiscontinuities`, repli approché par
sondage quand le moteur de limites ne conclut pas : arctan, 1/(1 + e^(−x)) en +∞) est décrit dans
[mathast/README.md](mathast/README.md). Une courbe qui **se confond** avec une droite n'a pas
cette droite pour asymptote : |x − 2| n'a plus de fausse oblique y = x − 2 (V195).

Le **sondage numérique** est descendu dans `mathAST/analysis/asymptotes-numeric.ts` ;
`findVerticalAsymptotes`, `findHorizontalAsymptotes`, `findObliqueAsymptotes`,
`findPolynomialAsymptotes` d'`analysis.ts` en sont des enveloppes (identifiant de la courbe
ajouté), pour le chemin sans AST. Ce sondage ajuste un polynôme sur des abscisses lointaines
(`fitPolynomialBranch`, extrapolation de Richardson). Une limite ou un coefficient plus petit que
son incertitude vaut **0** (`snapToZero`) : ln(x)/x recevait `y = 0,0000862`. Les abscisses de
sondage (`LARGE_X_VALUES`) ne sont volontairement **pas** des puissances de 10 (elles tombaient
sur la période de `cos(πx/50)`) ; des sondes **très lointaines** (`HUGE_X_VALUES`, 1e3 à 1e96)
prennent le relais d'une convergence lente ((ln x)²/√x, L61). Verticales : intervalles où le
domaine change ou dont le saut dépasse la fenêtre, confirmés par `divergesAt` (|f| croît d'au
moins ×1,2 à **chaque** sonde fine, 1e-7, 1e-11, 1e-15 × |x| : eˣ en x = 164 passait sinon pour
divergente). `differsFromPolynomial` refuse une courbe qui rejoint son polynôme d'un coup
(écart net juste avant le point où il disparaît : |x − 2|) et garde celle qui s'en approche
(écart au niveau du bruit : tanh, eˣ).

Une asymptote unilatérale (`direction: 'left' | 'right'`) n'est tracée **que de son côté**
(décision de David, 2026-09-15). Les intersections sont une question au registre (exact, puis
méthode approchée) : une tangence est trouvée, ce que l'ancien balayage par changement de signe
ratait.

Les **étiquettes** (`asymptote-labels.ts`) : une asymptote garde son écriture exacte quand le
registre la fournit (`exactLatex`, « y = e », « x = √2 », verticales comprises depuis C10b-4) ;
sinon `valueLatex` écrit l'abscisse ou l'ordonnée calculée comme en classe — `e`, un
multiple simple de π (`x = \frac{\pi}{2}`, dénominateurs 1, 2, 3, 4, 6), un entier, sinon
4 chiffres significatifs avec la **virgule** décimale (`2{,}5`), jamais `x=2.718`.
L'anti-chevauchement compare les boîtes **affichées** (`label-box.ts`, partagé avec
`GraphLabel.svelte`) : largeur, hauteur d'une fraction, bascule à gauche près du bord droit et
passage sous le point près du bord haut (E6 : une boîte supposée à droite du point faisait poser
`x = 5π/2` retournée sur `x = 3π/2`).

**Plafonds** (V178, tranchés par David le 2026-12-02) : au-delà de **3 étiquettes** d'asymptotes
dans la fenêtre (toutes courbes comptées, `LABEL_LIMIT`), les pointillés restent seuls et seule
l'asymptote survolée (12 px, d'après `cursor` du magasin) montre la sienne — tan x sur
[−10 ; 10] en posait six ; au doigt, pas de survol, donc pas d'étiquette. Au-delà de **12 zéros et
extremums sur une courbe** (`MARKER_LIMIT` de `SpecialPoints.svelte`), aucune marque au repos
pour cette courbe (x sin x, sin(1/x)) : l'aimant du survol (`CurveHover`) et le clic les
trouvent toujours.

_Vérifié le 2026-12-08._

### Styles et couleurs du thème

Une courbe stocke une **identité** (`curve-1`…`curve-4`), jamais un hexadécimal
(`src/lib/geometry-core/rendering/colors.ts`). La teinte vit dans `src/app.css`
(`--color-curve-N`, `--color-graph-*`, en `light-dark()`) et suit le mode clair / sombre.
`curveColorValue` la traduit au moment de peindre, en `style:stroke` (une `var()` n'est pas
garantie dans un attribut de présentation SVG).

**4 couleurs × 2 styles = 8 places** (`CURVE_SLOTS`, `getNextSlot`) : au-delà de quatre, des
couleurs ne restent plus distinctes pour un élève daltonien sous la contrainte de contraste
≥ 4,5. La dérivée est en `dotted` (en `dashed`, elle imitait la 5ᵉ courbe). Les points et les
courbes de la vue Géométrie de l'atelier n'y puisent pas : leur premier réglage garde la couleur
de la figure (`newPointDisplay`, `newStrokeDisplay` sans couleur). Règles générales des
tokens : [css-color-tokens.md](../pratiques/css-color-tokens.md).

_Vérifié le 2026-12-08._

### Persistance

Aucune : `GrapheurStore` vit en mémoire. L'atelier persiste ses objets lui-même et les reporte
dans le grapheur par `syncPlots` (sauvegarde, schéma et migration des couleurs du grapheur
retirés avec `/calc`, le 2026-10-25).

_Vérifié le 2026-12-08._

### Export

`ExportButton` (dans `ViewportControls`) → `exportSvg` / `exportPng` (échelle 1, 2 ou 3).
L'export est **toujours en clair** (décision 1b) : la copie est rendue hors écran sous
`color-scheme: light` et chaque élément reçoit ses couleurs **calculées**, figées dans le
fichier — une `var()` laissée dedans se peindrait en noir chez celui qui l'ouvre.

_Vérifié le 2026-12-08._

---

## Relations

### Avec l'atelier

L'atelier **détient l'état**, le grapheur le **reflète** : `syncPlots` reporte les objets tracés
vers un `GrapheurStore` propre à l'atelier, à sens unique (option B, 2026-09-16). Rien de ce qui
se passe dans le graphique ne remonte. Tout réglage passe par les cartes ; le grapheur n'y monte
aucune saisie propre. Détail : [atelier.md](atelier.md).

Chaque composant lit son instance par contexte (`useGrapheurStore`) ; sans fournisseur, il lève
une erreur. Un test monte un composant seul avec
`render(Comp, { props, context: grapheurContext(store) })`.

_Vérifié le 2026-12-08._

### Avec `geometry-core`

Le grapheur n'utilise **ni le DSL ni `Figure`** ; il emprunte des briques
(voir [geometrie/README.md](geometrie/README.md), « Frontière avec le grapheur ») :
`src/lib/geometry-core/viewport/` (fenêtre, `createTransformer`, grille, sampler),
`src/lib/geometry-core/rendering/bezier.ts`, `src/lib/geometry-core/rendering/colors.ts` et
`src/lib/geometry-core/graph/parametric-calculus.ts` (longueur d'arc, courbure, cercle
osculateur).

Les **doublons ont été dissous** (chantier de septembre 2026) : le sampler du grapheur est parti
dans `geometry-core`, les intersections sont demandées au registre, et grille comme
graduations utilisent `computeGridStep` (pas en **pixels**, par axe). Reste une différence
structurelle **voulue** : le repère du grapheur est **anisotrope** (`scaleX ≠ scaleY`, on étire
un seul axe en le tirant), celui de `GeometryCanvas` isotrope.

_Vérifié le 2026-12-08._

---

## Invariants

- **Une couleur est une identité**, jamais une valeur : pas de hex écrit dans un traçable neuf.
- **L'atelier fait foi** : rien ne remonte du grapheur vers l'atelier.
- **`COORDINATE_LIMIT`** (`grapheur/types.ts`) est partagé avec l'atelier (`atelier/display.ts`,
  `persistence.ts`) : si l'un acceptait ce que l'autre refuse, un réglage passé de l'un à l'autre
  ferait échouer la relecture.
- **Symbolique d'abord, numérique en repli, en silence** — jamais une valeur approchée affichée
  comme exacte (`exact.ts` rejette ce qui n'est pas `exact`).
- **Étiquettes figées** : jamais sérialisées ; seuls les clics sont gardés en mémoire, les textes
  sont recalculés au rendu (un curseur qui bouge les met à jour).
- **Export toujours en clair**, couleurs calculées figées.
- **Ajouter un membre à `Plottable` casse les `else` implicites** : tester chaque type
  explicitement.

_Vérifié le 2026-12-08._

## Comment étendre

- **Nouveau type de traçable** : membre de l'union et garde dans `types.ts`, méthode `add…`
  dans le store, rendu dans
  `GraphSVG.svelte` ; si l'atelier doit le tracer, `plot-sync.ts`.
- **Nouvelle analyse sur une fonction** : `analysis.ts`, en passant par le cache
  (`analyzeAllFunctions`) ; préférer un calcul symbolique mathAST avec repli numérique.
- **Changer l'échantillonnage, les splines, la grille ou les couleurs** : c'est `geometry-core`,
  donc aussi la géométrie et le bloc ` ```courbe ` — lancer les deux suites de tests.

_Vérifié le 2026-12-08._

## Tests

| Où                                                                                                               | Quoi                                                                                                                                            |
| ---------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/lib/grapheur/__tests__/`                                                                                    | Modèle : analyse, asymptotes, intersections, suites, exact, export, palette (`curve-palette.test.ts` lit `src/app.css` et vérifie le contraste) |
| `src/lib/components/grapheur/__tests__/`                                                                         | Composants (`*.svelte.test.ts`), montés seuls par `grapheurContext(store)` ; contexte (`store-context.svelte.test.ts`)                          |
| `src/lib/stores/__tests__/grapheur-*.svelte.test.ts`                                                             | Store : nuages, places, geste bref                                                                                                              |
| `src/lib/atelier/__tests__/plot-sync.test.ts`, `src/lib/atelier/__tests__/lien-grapheur.test.ts`                 | Branchement atelier, liens `/grapheur`                                                                                                          |
| `src/lib/geometry-core/viewport/__tests__/`, `src/lib/geometry-core/rendering/__tests__/bezier-monotone.test.ts` | Sampler, grille, spline partagés                                                                                                                |

Commandes : `pnpm test:server src/lib/grapheur` pour les `.test.ts`, `pnpm test:client
src/lib/components/grapheur` pour les `.svelte.test.ts` (et `pnpm test:client src/lib/grapheur` pour
`export-theme.svelte.test.ts`).

_Vérifié le 2026-12-08._

## Décisions

Aucun ADR propre au grapheur (l'[ADR 0049](../adr/0049-memoire-six-genres-calcul-trois-calculateurs.md)
fonde ses questions au registre, voir « Analyse »). Les décisions de David sont dans les journaux archivés :

- hôte des suites, modes, représentations exclusives, valeur exacte au survol, étiquettes non
  persistées : [suites-grapheur-progress.md](../archive/wip/suites-grapheur-progress.md) ;
- 4 couleurs × 2 traits, identité plutôt que hex, export en clair, migration par rang :
  [grapheur-couleurs-theme-progress.md](../archive/wip/grapheur-couleurs-theme-progress.md) ;
- pôles, fidélité, spline (dans `geometry-core`, partagés) :
  [grapheur-poles-progress.md](../archive/wip/grapheur-poles-progress.md),
  [grapheur-fidelite-progress.md](../archive/wip/grapheur-fidelite-progress.md),
  [grapheur-spline-progress.md](../archive/wip/grapheur-spline-progress.md) ;
- asymptotes unilatérales et courbes :
  [grapheur-asymptotes-progress.md](../archive/wip/grapheur-asymptotes-progress.md) ;
- doublons : [grapheur-vs-geometry-core.md](../archive/wip/grapheur-vs-geometry-core.md),
  [dissoudre-doublons-grapheur-progress.md](../archive/wip/dissoudre-doublons-grapheur-progress.md) ;
- instance par contexte : [grapheur-store-contexte-progress.md](../archive/wip/grapheur-store-contexte-progress.md) ;
- grapheur = vue de l'atelier (G1 à G3) :
  [atelier-grapheur-phase0.md](../archive/wip/atelier-grapheur-phase0.md).

_Vérifié le 2026-12-08._

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

### À savoir (voulu)

- Avec un curseur, chaque valeur rebâtit l'AST et refait l'analyse (cache par expression et
  valeurs) : mesuré le 2026-10-15 avec des valeurs arrondies au pas, 0,4 à 2,5 ms par cran sur
  les fonctions courantes, 22 ms sur une fraction de degré 3 multipliée par e⁻ˣ et ln x.

_Vérifié le 2026-12-08._

### Ré-exports

- Les ré-exports `viewport.ts`, `bezier.ts`, `colors.ts` de `src/lib/grapheur/` sont des
  survivances « rétrocompatibilité » ; le code importe tantôt eux, tantôt `geometry-core`.

_Vérifié le 2026-12-08._
