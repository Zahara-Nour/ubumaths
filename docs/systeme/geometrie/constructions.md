---
couvre:
  - 'src/lib/constructions-v2/**'
  - 'src/routes/(protected)/constructions/**'
  - 'src/routes/(public)/constructions/**'
  - src/lib/server/sitemap-constructions.ts
  - 'src/routes/(public)/demo/constructions/**'
  - 'src/routes/api/constructions/**'
  - 'src/routes/api/construction-demo-scripts/**'
  - src/lib/server/constructions-access.ts
  - 'src/lib/constructions-library/**'
verifie: 2026-12-10
---

## En clair

Les **constructions animées** : une figure écrite dans le langage de figures, jouée pas à pas avec
des instruments à l'écran (règle, compas, équerre, rapporteur, crayon). L'élève voit **comment**
on construit une médiatrice ou un triangle, pas seulement le résultat ; il met en pause, revient
en arrière, change la vitesse. La bibliothèque (`/constructions`, entrée « Constructions » du
menu) est ouverte à tous, même sans compte, rangée par niveau, du CE à la Seconde, les différentes
manières d'une même construction côte à côte. Le prof écrit et modifie les constructions, les
range (niveau, groupe, ordre) et en ajoute une au cahier de texte. Vue d'ensemble du moteur :
[Géométrie](README.md).

<!-- capture: /constructions format=ordi -->

![La bibliothèque « Constructions géométriques » : le filtre des niveaux (Tous, CE–CM, 6e à 2de, Pour aller plus loin), puis les constructions, les manières d'un même tracé côte à côte (le milieu d'un segment à la règle graduée, au compas), chacune avec son niveau et un bouton « Visualiser »](../images/constructions-bibliotheque.webp)

# Constructions animées (`constructions-v2`)

Un script du DSL de géométrie, enrichi de **directives** `@…` et de **décorateurs** de chorégraphie,
joué pas à pas avec des instruments virtuels (règle, compas, équerre, rapporteur, crayon) : le
lecteur montre _comment_ on construit une figure, pas seulement la figure.

Vue d'ensemble du moteur : [README.md](README.md). Langage : [dsl-builtins.md](dsl-builtins.md).

> Revérifiée en entier le 2026-12-08 (`verifie:`). Chaque section porte sa propre date (« _Vérifié le AAAA-MM-JJ._ » en fin de section). Les numéros de ligne sont ceux de ce jour : relire le code
> avant de s'y fier. Les journaux `docs/archive/wip/constructions-v2/` et
> `docs/archive/wip/v1-choreographies*-progress.md` sont **périmés** sur plusieurs points (§ 9).

---

## 1. Le parcours d'un script

```
texte DSL ─parseDsl─▶ programme ─createStepper─▶ stepper (figure réelle)
                                      │
ConstructionExecutor.load ─▶ pré-simulation sur un stepper temporaire
   = plan (1 entrée par instruction, ou N sous-étapes par instruction chorégraphiée)
   + durées + phases (déplacement / tracé / pause)
                                      │
Timeline (requestAnimationFrame) ─onStepChange(i)─▶ ConstructionPlayer
   executor.seekTo(i)              ─▶ ConstructionCanvas (GeometryCanvas + calques animés + instruments)
```

| Étape                 | Où                                                                                                                                                                                               | Ce qui s'y passe                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Lecture               | `geometry-core/dsl/tokenizer.ts:181-190` (jeton `AT_DIRECTIVE`), `parser.ts:655` (`parseDirective`), `parser.ts:389` (`parseTrailingDecorators`)                                                 | Une ligne `@nom(args)` est une **directive** (`DslDirective`) ; des `@nom` / `+nom` / `-nom` après une affectation sont ses **décorateurs** (`DslAssignment.decorators`). Un décorateur avec parenthèses est une erreur de lecture (`parser.ts:395`).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| Exécution d'une ligne | `geometry-core/dsl/interpreter.ts:1233` (`createStepper`), `:487-493` (directive → `onDirective`)                                                                                                | Le stepper exécute une instruction de premier niveau par `step()`. Les directives n'ont d'effet que par le rappel fourni (ici `handleDirective`).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| Chargement            | `core/executor.ts:345` `load()`                                                                                                                                                                  | Crée le stepper réel, puis `calculateStepDurations()` (`:1362`) ; la refait si un point auxiliaire est renommé par le script (§ 4).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Pré-simulation        | `core/executor.ts:1362-1571`                                                                                                                                                                     | Joue tout le script sur un stepper temporaire. Directive → 1 entrée. Affectation décorée → `resolveDecorators` + `lookupVoie`, puis la chorégraphie (`invokeChoreographyOn`, `:618`) → N entrées (`computeSubStepTiming`, `:1581`). Polygone seul sans décorateur → un pas par côté (`buildImplicitTrace`, § 4). Sinon → 1 entrée (`computeLegacyStatementTiming`, `:1709`).                                                                                                                                                                                                                                                                                                                                                                                                     |
| Erreur à l'exécution  | `core/executor.ts:1544-1560`                                                                                                                                                                     | Les entrées de l'instruction fautive sont retirées, `loadError` = `{message, line, stepIndex, details}`, la boucle s'arrête : le lecteur garde la figure partielle.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Plan                  | `core/executor.ts:64` (`PlanEntry`)                                                                                                                                                              | `plan`, `stepDurations` et les phases sont trois tableaux parallèles ; **une entrée = une position du curseur**. `totalSteps = plan.length`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Pas                   | `core/executor.ts:392` `step()`                                                                                                                                                                  | Applique la visibilité en attente, laisse en place (pas de directive) ou cache (autre pas) les instruments du pas précédent, avance. En tête d'instruction : `stepper.step()` puis, si chorégraphiée, rejoue la chorégraphie sur la figure réelle (mêmes identifiants qu'à la pré-simulation : les compteurs de `Figure` sont déterministes).                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| Pas « hérité »        | `core/executor.ts:1019` `autoShowInstruments()`                                                                                                                                                  | Sans chorégraphie, l'animation est déduite des éléments créés (§ 4).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| Sous-étape            | `core/executor.ts:511` `applySubStepToAnimationState()`                                                                                                                                          | Révèle les éléments à animer, place l'instrument principal (`instrumentTarget`) et le secondaire.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| Visibilité finale     | `core/executor.ts:478-489`, `:494` ; `core/choreographies/visibility.ts:51`                                                                                                                      | La dernière sous-étape programme `applyFinalVisibility`, appliquée **au début du pas suivant** (ou par un `step()` de plus en fin de lecture).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Horloge               | `core/timeline.svelte.ts:50` `Timeline`                                                                                                                                                          | JS simple, **sans `$state`** (`:4`) : `load(durées)`, `play`, `pause`, `stepForward`, `playOneStep`, `stepBackward`, `seekToStep`, `scrubByProgress`, vitesse 0,25 à 4 (× ou ÷ 1,5).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| Lecteur               | `components/ConstructionPlayer.svelte` : exécuteur `:124`, `handleStepChange` `:182`, `handleTimelineUpdate` `:223`, `handleScrub` `:263`, `loadScript` `:288`, `$effect` de rechargement `:327` | À chaque changement de pas : `executor.seekTo(i)` (en avant, seulement les pas qui manquent ; en arrière, `reset()` puis relecture depuis le début, sans refaire la pré-simulation, gardée depuis `load()` ; aussi depuis le début quand la figure a changé hors de `step()`, point déplacé à la souris en mode `interactive` ; L56, 2026-11-28), copie de l'état d'animation dans des `$state`. Arrivée en fin de lecture → un `step()` de plus pour vider la visibilité en attente. Props `seekToEnd`, `autoPlay`, `interactive`. Commandes en `flex-wrap` : sur un écran étroit, la frise passe à la ligne. Le lecteur ne dépasse pas la largeur de sa figure (`max-width`, E3, 2026-11-23) : une longue consigne ou un message d'arrêt passe à la ligne au lieu de l'étirer. |
| Toile                 | `components/ConstructionCanvas.svelte` : `hiddenElementIds` `:94`, `GeometryCanvas` `:329`, tracés partiels `:342`, points `:398`, droites `:527`, instruments `:591`                            | Les éléments en cours d'animation sont masqués dans `GeometryCanvas` et redessinés partiellement au-dessus (`core/render-helpers.ts`). Noms placés sans chevauchement (`avoidLabelOverlap`, `placeLabels` de `geometry-core/rendering/label-avoidance.ts`) : les calques des points et des droites en fondu lisent les mêmes places (`labelPlacements`).                                                                                                                                                                                                                                                                                                                                                                                                                         |
| Éditeur               | `components/ScriptEditor.svelte`                                                                                                                                                                 | CodeMirror 6 chargé à la demande (repli `textarea`), validation `parseDsl` après 300 ms (`scheduleValidation`, `:97`), aperçu `ConstructionPlayer` placé à la fin.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

_Vérifié le 2026-12-08._

### Phases et durées d'une entrée

Une entrée se découpe en **déplacement → levée du compas → tracé → pose du compas → pause** ; les
bornes sont des fractions de la durée (`movePhaseEnd`, `drawPhaseStart`, `drawPhaseEnd`,
`pausePhaseStart`). Constantes : `constants.ts`.

| Quantité                        | Règle (code : `executor.ts:1581-1702` et `:1709-1897`)                                                                                                                                                                                                     |
| ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Échelle des durées              | `PIXELS_PER_UNIT = 40` px par unité (`constants.ts`), indépendant du zoom                                                                                                                                                                                  |
| Tracé                           | longueur (unités) × 40 × `MS_PER_PIXEL` (8) ÷ vitesse, borné à [`MIN_STEP_DURATION` 1000 (÷ vitesse si > 1), `MAX_STEP_DURATION` 5000] ms ; 0 pour `compass-measure` et `instrument-move`                                                                  |
| Déplacement d'instrument        | max(`MIN_MOVE_DURATION` 600 ÷ vitesse (si vitesse > 1), croisière (+ `INSTRUMENT_RAMP_MS` 300 si > 300)) ; croisière = max(distance (unités) × 40 × 8, rotation × `MS_PER_DEGREE` 20) ÷ (vitesse × `INSTRUMENT_MOVE_SPEED_FACTOR` 3)                       |
| Compas                          | + `COMPASS_RAISE_MS` 400 avant le tracé, + `COMPASS_LOWER_MS` 400 après, ÷ vitesse si > 1                                                                                                                                                                  |
| Pause automatique               | + `AUTO_PAUSE_BETWEEN_STEPS` 500 ms après tout tracé ou fondu ; sous-étape chorégraphiée : **pause de lecture** `readingPauseMs` = consigne × `READING_MS_PER_CHAR` 60 ms, bornée à [500, `MAX_READING_PAUSE` 4000], non divisée par la vitesse `@vitesse` |
| Fondu (points, droites)         | `DEFAULT_STEP_DURATION` 500 ÷ vitesse, borné à [100, 5000], + la pause ci-dessus ; en sous-étape, le fondu finit à `drawPhaseEnd` et l'élément reste immobile pendant la pause (`fadeInProgress`, `render-helpers.ts`)                                     |
| Directive                       | 0 ms, sauf `@pause(ms)` (défaut `DEFAULT_PAUSE_DURATION` 300)                                                                                                                                                                                              |
| `masque(…)` / `montre(…)`       | 0 ms (instruction seule, sans élément créé) : des effacements à la suite tombent au même instant (V76, 2026-11-28). Arrivée au bout de la frise → dernier pas, même de durée 0 (`findStepAt`, `timeline.svelte.ts`) : un `masque` final s'applique         |
| Position de départ d'instrument | coin (−8, 6) en unités math (`executor.ts:1010-1013`, `:1382-1385`)                                                                                                                                                                                        |

_Vérifié le 2026-12-08._

## 2. Directives `@…` (une ligne à elles seules)

Traitées par `handleDirective` (`core/executor.ts:921-988`).
Chaque directive occupe **une entrée du curseur** (0 ms sauf `@pause`).

| Directive                                    | Effet                                                                                                                                                                                                                                                                                               |
| -------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `@instrument("regle", x=…, y=…, rotation=…)` | Montre l'instrument et le place (unités math, rotation en degrés). Noms : `regle`, `compas`, `rapporteur`, `equerre`, `crayon` (`executor.ts:106-112`).                                                                                                                                             |
| `@instruction("texte")`                      | Consigne affichée sous la toile (`ConstructionPlayer.svelte:391-412`) jusqu'à la suivante. La consigne de la sous-étape en cours s'affiche dessous (§ 4).                                                                                                                                           |
| `@vitesse(f)`                                | Fixe le facteur de vitesse à `f > 0` à partir de cette ligne ; un second `@vitesse` remplace le premier (lue à la pré-simulation seulement, `executor.ts:1367-1372`).                                                                                                                               |
| `@pause(ms)`                                 | Entrée vide de `ms` millisecondes (300 par défaut).                                                                                                                                                                                                                                                 |
| `@cacher` / `@cacher("compas")`              | Cache tous les instruments / un instrument.                                                                                                                                                                                                                                                         |
| `@montrer("compas")`                         | Montre un instrument.                                                                                                                                                                                                                                                                               |
| `@repere`                                    | Au premier niveau du script (pas dans un corps de macro, boucle ou `if`, où elle est ignorée) : grille, axes et projections pointillées d'un point libre qui apparaît, sur la page de lecture (`core/repere.ts`, lu par `ConstructionPlayer.svelte`) ; sans effet à l'exécution. Voir § « Repère ». |

**Repère** (décision de David, 2026-12-09) : la page `/constructions/[id]` joue le lecteur avec
`showGrid={false}` ; une construction n'y montre ni grille, ni axes, ni les projections et
coordonnées d'un point libre qui apparaît (`ConstructionCanvas.svelte`, couche `points-overlay`),
sauf si son script écrit `@repere`. Repère affiché = `showGrid` du lecteur **ou** `@repere` :
l'éditeur (`ScriptEditor.svelte`) passe `showGrid={true}` et garde
toujours le leur ; la démo (`DemoConstructionCard.svelte`) passe `false`, donc plus de projections
sans `@repere`. Tests : `core/__tests__/repere.test.ts`,
`components/__tests__/ConstructionPlayer-repere.svelte.test.ts`.

Un nom de directive ou d'instrument inconnu est **ignoré sans message** (pas de `default` dans le
`switch`). Masquer un point se fait avec les builtins `masque(…)` / `montre(…)`, pas avec ces
directives.

_Vérifié le 2026-12-08._

## 3. Décorateurs de chorégraphie (suffixe d'affectation)

`d = mediatrice(A, B) @euclide @complet -arcs` — résolus par `resolveDecorators`
(`core/choreographies/resolve.ts:65`), voie choisie par `lookupVoie` (`resolve.ts:207`).

| Catégorie    | Valeurs                                                                                                           | Défaut                 | Règle                                                                                               |
| ------------ | ----------------------------------------------------------------------------------------------------------------- | ---------------------- | --------------------------------------------------------------------------------------------------- |
| Contrainte   | `@direct`, `@euclide`, `@equerre`, `@mesure` (`choreographies/types.ts:18-22`)                                    | `@direct`              | Une seule. Contrainte sans voie déclarée pour ce builtin → erreur. `@direct` = pas de chorégraphie. |
| Visibilité   | `@squelette`, `@epure`, `@complet`                                                                                | `@squelette`           | Une seule.                                                                                          |
| Méthode      | tout autre `@nom` : un `id` de voie (`@arcs_egaux`, `@rayon_libre`…)                                              | la voie `defaut: true` | Une seule ; doit exister pour (builtin, contrainte), sinon erreur avec la liste des méthodes.       |
| Modificateur | `+arcs`/`-arcs`, `+traces`/`-traces`, `+marqueurs`/`-marqueurs`, `+points_aux`/`-points_aux` (`resolve.ts:34-39`) | aucun                  | Étiquettes `arc`, `segment-trace`, `marker`, `auxiliary-point` ; le dernier l'emporte.              |

Erreurs (remontées en `DslRuntimeError` avec la ligne, `executor.ts:1398-1430`) : décorateur sur
une affectation qui n'est pas un appel ; builtin hors `CHOREOGRAPHED_BUILTINS`
(`registry.ts:80`) ; deux contraintes, deux visibilités ou deux méthodes ; modificateur inconnu.
Une visibilité **sans** contrainte (`d = mediatrice(A, B) @complet`) est acceptée mais reste sans
effet : contrainte `direct`, donc pas de voie, donc pas de passe de visibilité.

_Vérifié le 2026-12-08._

### Visibilité finale (`visibility.ts:51-97`)

Chaque chorégraphie classe ce qu'elle crée (`ChoreographyProduced`, `types.ts:138`) :
`principal`, `charnieres`, `traces` (+ `traceTags`), `hiddenSupport`, et `principalHidden` (principal
déclaré caché par le script et que la chorégraphie ne montre pas : il reste masqué, seul G3 s'en sert).

| Élément produit       | `@epure`                               | `@squelette` | `@complet`                       |
| --------------------- | -------------------------------------- | ------------ | -------------------------------- |
| principal             | visible (masqué si `principalHidden`)  | idem         | idem                             |
| charnières            | masquées                               | visibles     | visibles                         |
| traces étiquetées     | masquées                               | masquées     | visibles, pointillé, opacité 0,4 |
| traces sans étiquette | masquées                               | masquées     | visibles, pointillé, opacité 0,4 |
| `hiddenSupport`       | toujours masqué, quel que soit le mode |

Les modificateurs ajoutent ou retirent une étiquette à l'ensemble visible du mode de base
(`@squelette +marqueurs` montre les marqueurs d'angle droit).

_Vérifié le 2026-12-08._

## 4. Chorégraphies

Registre : `core/choreographies/registry.ts:28-77` (builtin → contrainte → liste de voies).
Sous-étapes (`SubStep`, `types.ts:80`), abrégées : **CM** `compass-measure` (le compas prend une mesure, sans
tracé), **IM** `instrument-move` (équerre, règle, rapporteur ou crayon qui se place, sans tracé), **CD** `compass-draw`, **RT** `ruler-trace`, **PF** `point-fade-in`, **LF** `line-fade-in`.
Chaque sous-étape peut porter une consigne (`SubStep.instruction`) : le lecteur l'affiche sous la
consigne `@instruction` de l'auteur, précédée de « ↳ », le temps de la sous-étape
(`ConstructionPlayer.svelte:166`, `:396-401`). Si l'exécution s'est arrêtée (`loadError`), le
**dernier pas** de la frise ajoute dessous la ligne « ⚠ Arrêt à la ligne N : <message> »
(`executionStop`, `:131-138`) : l'instruction fautive n'a aucune sous-étape, la consigne du dernier
pas joué reste ; curseur reculé → la ligne disparaît.
Les trois visibilités et les modificateurs valent pour **toutes** les voies (passe commune).
**Formes `parallele(P, d)` / `perpendiculaire(P, d)`** (d droite, segment ou demi-droite) :
l'exécuteur les ramène à `(P, A, B)` avec les deux points qui portent d (`expandLineArgument`,
`executor.ts`), dans l'ordre du langage ; toutes les voies jouent alors à l'identique. Un point de d
**caché** sur lequel la voie pose un instrument (compas en A et B de `parallelogramme`, |PA| de
`perpendiculaire @arcs_egaux`, coin de l'équerre de `perpendiculaire @pose_equerre`, donc aussi
`parallele @equerre @double_perpendiculaire`) apparaît d'abord en fondu (« On choisit un point de la
droite », `choreographies/reveal-points.ts`), classé `auxiliary-point` (visible en `@complet`
seulement). Les voies qui n'utilisent que la direction de d n'ajoutent rien. Le critère est la
visibilité : un point masqué par `masque(A)` dans la forme `(P, A, B)` est révélé de la même façon.
**Consignes de sous-étape : vrais noms** (`choreographies/names.ts`). Toute lettre qui désigne un
argument du script est remplacée par le nom affiché sur la figure : `parallele(M, C, D)` → « Compas
en C, on prend la mesure |CD| » ; forme `(P, d)` → « parallèle à d » (nom de d transmis par
`args.lineName`, rempli par `expandLineArgument`, qui suit `ctx.sub`). Argument caché, sans
étiquette ou au nom masqué → tournure neutre (« le point choisi », « le point de passage », « le
sommet », « la droite ») ; un angle n'est nommé que si son nom s'affiche (`showLabel`), sinon
« l'angle ». Les champs `description` des voies (doc) gardent A, B, P. Étiquettes écrites brutes
(`A_1` tel quel).
**Points auxiliaires nommés** (`ctx.auxLabel`, `createAuxLabeler` de `names.ts`). Chaque point
auxiliaire que cite une consigne (Q, R, C\*, D\*, A\*, B\*, A′, B′, A″, B″, M, O, le P de
`bissectrice @arcs_egaux`) et la droite `e` reçoivent cette lettre comme **étiquette provisoire**
(`Figure.setProvisionalLabel`) : elle s'affiche tant que l'élément est visible (charnières en
`@squelette`/`@complet`, autres points en `@complet`, rien en `@epure`). Ordre de choix du nom :
(1) le nom que le script donne lui-même à ce point plus loin — `O = centre(c)` (le O de
`cercle_circonscrit` est le centre du builtin), `D = cote(be, 2)` (A″, B″ de `transporte` sont les
points de β) : l'interpréteur remplace l'étiquette provisoire (`labelElement`), l'exécuteur le
détecte en fin de pré-passe (`_auxRenamed`) et refait la pré-passe avec ce nom (`_auxScriptNamed`) ;
(2) la lettre si elle est libre ; (3) sinon un prime de plus (Q → Q′ → Q″), la consigne écrivant la
même. Sont pris les étiquettes de la figure, les noms affectés par le script même plus loin
(`declaredNames` de `executor.ts`, boucles et `si` compris ; pas `Q[i]`, qui ne pose pas
d'étiquette) et les noms déjà rendus pendant l'instruction (sous-chorégraphies comprises). Primes
typographiques (′ ″ ‴), sur la figure comme dans les consignes. Paire C\*, D\* de la double
perpendiculaire au compas : si C ou D est un nom pris (`ctx.nameTaken`), elle passe aux deux
premières lettres consécutives libres à partir de C (E\*, F\*…), pour ne pas lire « MC\* » comme le
point C du script ; A\*, B\* de la perpendiculaire gardent leur lettre (posés sur (AB)). Auxiliaires qu'aucune consigne ne
nomme (pied F de l'équerre, croisements des médiatrices) : sans étiquette.
Nombres vérifiés par `core/__tests__/choreographies-integration.test.ts` (« int. ») et
`transporte-choreography.test.ts`.

| Builtin                | Contrainte | Voie (\* = défaut)          | Sous-étapes | Séquence                                                                                                                                               | Étiquettes de traces                             | État                                                                                                     |
| ---------------------- | ---------- | --------------------------- | ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------ | -------------------------------------------------------------------------------------------------------- |
| `mediatrice`           | `@euclide` | `arcs_egaux`\* (r = 0,7·AB) | 6           | CD ×4 (petits arcs), PF (I₁, I₂), RT                                                                                                                   | `arc`                                            | livrée (int. :141)                                                                                       |
| `mediatrice`           | `@euclide` | `cercles_rayon_ab` (r = AB) | 6           | idem                                                                                                                                                   | `arc`                                            | livrée (int. :225)                                                                                       |
| `bissectrice`          | `@euclide` | `arcs_egaux`\*              | 7           | CD ×2 en V, PF (A′, B′), CD ×2, PF (P), RT                                                                                                             | `arc`, `auxiliary-point`                         | livrée ; accepte `bissectrice(α)` (int. :1457)                                                           |
| `bissectrice`          | `@euclide` | `arc_milieu`                | 5           | CD ×2, PF (A′, B′), PF (M), RT                                                                                                                         | `arc`, `auxiliary-point`                         | livrée (int. :339)                                                                                       |
| `parallele`            | `@euclide` | `parallelogramme`\* (I.31)  | 6           | CM \|AB\|, CD en P, CM \|PA\|, CD en B, PF (Q), RT                                                                                                     | `arc`                                            | livrée (int. :382)                                                                                       |
| `parallele`            | `@euclide` | `double_perpendiculaire`    | 16          | perpendiculaire `rayon_libre` (7), LF (e), CD ×2 en P, PF (C\*, D\*), CM (ouverture plus grande), CD ×2, PF (R), RT                                    | `arc`, `auxiliary-point`                         | **livrée, par `ctx.sub`** (int. :916) ; `P ∈ (AB)` → erreur citant la méthode                            |
| `parallele`            | `@equerre` | `pose_equerre`\*            | 6           | pose équerre, pose règle-glissière, glissement, RT, échange équerre → règle, RT                                                                        | `segment-trace`, `marker`                        | livrée (int. :713)                                                                                       |
| `parallele`            | `@equerre` | `double_perpendiculaire`    | 10          | perpendiculaire `pose_equerre` (5), LF (e), pose équerre sur e (angle droit en P), RT, échange → règle, RT ; carré en P dans le coin de l'équerre      | `segment-trace`, `marker`, `auxiliary-point`     | **livrée, par `ctx.sub`** (int. :1009) ; `P ∈ (AB)` → erreur citant la méthode                           |
| `perpendiculaire`      | `@euclide` | `rayon_libre`\*             | 7           | CD ×2 en P, PF (A\*, B\*), CD ×2, PF (Q), RT                                                                                                           | `arc`, `auxiliary-point`                         | livrée (int. :583)                                                                                       |
| `perpendiculaire`      | `@euclide` | `arcs_egaux`                | 7           | CM \|PA\|, CD, PF (B′), CD ×2, PF (Q), RT                                                                                                              | idem                                             | livrée (int. :627)                                                                                       |
| `perpendiculaire`      | `@euclide` | P sur la droite (les deux)  | 8           | CD ×2 en P, PF (A\*, B\*), CM (ouverture plus grande), CD ×2, PF (Q), RT                                                                               | idem                                             | , CD, PF (B′), CD ×2, PF (Q), RT                                                                         | idem | livrée (int. :627) |
| `perpendiculaire`      | `@equerre` | `pose_equerre`\*            | 5           | pose équerre, glissement jusqu'au pied F, RT, échange → règle, RT                                                                                      | `segment-trace`                                  | livrée (int. :672)                                                                                       |
| `cercle_circonscrit`   | `@euclide` | `mediatrices`\*             | 17          | médiatrice(A,B) (6), LF, médiatrice(B,C) (6), LF, PF (O), CM \|OA\|, CD (cercle)                                                                       | reprises des médiatrices                         | **livrée, par `ctx.sub`** (int. :453)                                                                    |
| `transporte`           | `@euclide` | `compas_report`\* (I.23)    | 7           | CD ×2, PF (A′, B′, A″), CM \|A′B′\|, CD, PF (B″), RT                                                                                                   | `arc`                                            | livrée, 4 modes de direction (`transporte-choreography.test.ts`)                                         |
| `bissectrice`          | `@mesure`  | `rapporteur`\*              | 4           | IM rapporteur (centre en V, 0 sur [VA)), IM crayon en face de la moitié (rapporteur en second), PF (P), RT                                             | `marker` (deux angles égaux)                     | livrée (`bissectrice-mesure.test.ts`) ; côtés confondus → erreur                                         |
| `milieu`               | `@mesure`  | `regle_graduee`\*           | 3           | IM règle (0 sur l'extrémité de gauche), IM crayon à la graduation (règle en second), PF (I)                                                            | `marker` (codage AI = IB)                        | livrée (`milieu-mesure.test.ts`) ; > 15 cm ou confondus → erreur                                         |
| `triangle_equilateral` | `@euclide` | `deux_arcs`\* (I.1)         | 7 (6)       | CM \|AB\|, CD en A (arc de rayon AB vers C), CD en B (même écartement), PF (C), RT [AB] — sauté s'il est déjà tracé —, RT [AC], RT [BC]                | `arc`                                            | livrée (`triangle-equilateral-euclide.test.ts`, D27, 2026-12-05)                                         |
| `mediatrice`           | `@mesure`  | `regle_equerre`\*           | 7 (4)       | IM règle, IM crayon à la graduation, PF (I) — sautés si le milieu est déjà construit —, pose équerre (coin sur I), RT, échange → règle, RT             | `segment-trace`, `marker` (AI = IB, angle droit) | livrée (`mediatrice-mesure.test.ts`) ; > 15 cm ou confondus → erreur                                     |
| `segment`              | `@mesure`  | `regle_graduee`\*           | 4           | IM règle (0 sur A, le long de la direction), IM crayon à la graduation L (règle en second), PF (extrémité), RT                                         | —                                                | G1 (`regle-graduee-longueur.test.ts`) ; forme `longueur=` seule ; > 15 cm ou nulle → erreur              |
| `point`                | `@mesure`  | `regle_graduee`\*           | 3           | idem sans le trait : IM règle, IM crayon, PF (le point)                                                                                                | —                                                | G1, report d'une distance (symétrique à l'équerre) ; forme `longueur=` seule                             |
| `point`                | `@euclide` | `report_compas`\* (I.3)     | 3 (2)       | CM \|BC\| (pointe en B, mine en C), CD en A (arc de 30° centré sur le point), PF (le point) — sauté si le point est `visible=faux` (`principalHidden`) | `arc`                                            | G3 (`report-compas.test.ts`) ; forme `longueur=distance(B, C)` seule ; B ou C = A admis ; B = C → erreur |
| `cercle`               | `@mesure`  | `compas_regle`\*            | 3           | IM règle (à part, horizontale, 1 sous le cercle, 0 à r centrés sous O), CM sur la règle (pointe sur 0, mine sur r ; règle en second), CD en O          | —                                                | G2 (`compas-sur-regle.test.ts`) ; `rayon=` fixé seul ; > 15 cm → erreur                                  |
| `arc`                  | `@mesure`  | `compas_regle`\*            | 3           | idem, CD de l'angle de début à l'angle de fin                                                                                                          | —                                                | G2 ; `arc(O, rayon=r, debut=…, fin=…)` à rayon et angles fixés                                           |
| `demidroite`           | `@mesure`  | `rapporteur`\*              | 4           | IM rapporteur (centre en O, 0 sur [OA), retourné si angle < 0), IM crayon en face de la graduation, PF (repère P), RT depuis O                         | —                                                | G4 (`rapporteur-angle.test.ts`) ; forme `angle=` seule ; 0° ou \|angle\| > 180° → erreur                 |

**`ctx.sub` est implémenté** (`executor.ts:682-707`, `buildSubChoreographyFn`) : la chorégraphie
parente crée elle-même l'élément principal du sous-appel puis demande la voie ; une voie inconnue
rend un résultat vide. `cercle_circonscrit` (`cercle_circonscrit.ts:84-85`) et les deux voies
`parallele @double_perpendiculaire` (`parallele.ts:1033`, `:1264`) s'en servent ; ces dernières
reclassent la charnière de la sous-perpendiculaire en point auxiliaire et font de `e` leur charnière.
Une chorégraphie refuse un cas dégénéré en levant `ChoreographyError` (`choreographies/types.ts:177`) :
l'exécuteur la convertit en `DslRuntimeError` à la ligne de l'instruction (`executor.ts:652-661`),
donc en `loadError`, sans animation. Usages : `P ∈ (AB)` pour la double perpendiculaire
(`parallele.ts:923`), angle plat refusé par `bissectrice @arc_milieu` et côtés confondus de
`bissectrice @mesure` (`bissectrice.ts:788`, `:973`), longueur nulle ou > 15 cm de la mesure à la
règle (`milieu.ts:104`, `:109`, donc aussi `mediatrice @mesure`), triangle ou sommet introuvable de
`triangle_equilateral @euclide` (`triangle_equilateral.ts:41`, `:45`).

**Gestes du lot 2 (G1 à G4)** (`regle-graduee.ts`, `compas-regle.ts`, `report-compas.ts`,
`demidroite.ts`). Chaque voie ne s'applique qu'à la **forme** qu'elle sait animer : `longueur=`
(G1), `rayon=` fixé (G2), `longueur=distance(B, C)` (G3), `angle=` (G4). Sur une autre forme
(`segment(A, B) @mesure`, `cercle(O, passant=A) @mesure`, `point(A, longueur=5) @euclide`), elle
rend zéro sous-étape (`noChoreography`) : tracé ordinaire, **sans erreur**. Pour lire ces formes,
l'exécuteur passe les arguments nommés de l'appel (`ctx.args.named`, `NamedArgRef` : id d'un nom,
fonction et ids d'un appel comme `distance(B, C)`, `namedArgRefs` de `executor.ts`) ; les valeurs
(longueur, rayon, angle) se lisent sur la figure. Lectures et écritures partagées avec `milieu` et
`bissectrice` dans `graduations.ts` (`RULER_LENGTH` = 15, `readMm`, `formatCm`, `formatDeg`).
Consignes : G1 « On place le 0 de la règle sur A », « On marque la graduation 5 cm », « M est à 5 cm
de A » (« Ce point… » pour l'extrémité anonyme d'un segment), « On trace le segment à la règle » ;
G2 « On pose la règle graduée à côté de la figure », « On ouvre le compas : pointe sur le 0, mine
sur la graduation 3 cm », « Pointe en O, on trace le cercle de rayon 3 cm » ; G3 « On prend
l’écartement BC au compas », « Pointe en A, même écartement, on trace un arc qui coupe [AD) »,
« L’arc coupe [AD) en E » ; G4 « On place le centre du rapporteur sur O, le 0 sur [OA) », « On
repère la graduation 50° », « On marque un repère P en face de 50° », « Règle de O à P : on trace
la demi-droite ». Le repère P de G4 suit O et A (homothétique du point d'appui de la demi-droite).
Longueur non entière lue au millimètre (« 3,5 cm ») ; le point reste à la longueur exacte.

**`milieu @mesure`** (`choreographies/milieu.ts`) : `milieu(A, B)` ou `milieu(s)` (le segment est
ramené à ses extrémités par `expandSegmentArgument`, `executor.ts`). Consignes avec la valeur lue et
le calcul : « On place le 0 de la règle sur A et on lit AB = 6,4 cm », « 6,4 ÷ 2 = 3,2 : on repère
la graduation 3,2 », « On marque I à 3,2 cm de A ». Lecture arrondie au millimètre, moitié calculée
sur la valeur lue (6,3 ÷ 2 = 3,15), virgule décimale, pas de « ,0 » ; I est le milieu exact. Le 0 se
pose sur l'extrémité la plus à gauche (la plus basse si vertical). Lecture nulle → « A et B sont
confondus » ; lecture > 15 cm (longueur de la règle) → erreur. Codage AI = IB : deux `segmentMark`
étiquetés `marker`. Le codage n'est posé que si un segment visible joint A et B (`segment(A, B)` ou `segment(B, A)` tracé, ou `milieu(s)`) : sans segment, on ne code rien.

**`bissectrice @mesure`** (`choreographies/bissectrice.ts`, `buildRapporteur`) : `bissectrice(A, V, B)`
ou `bissectrice(α)`. Consignes : « On place le centre du rapporteur sur V, le 0 sur [VA), et on lit
l’angle AVB = 74° », « 74 ÷ 2 = 37 : on repère la graduation 37° », « On marque le repère P en face
de 37° », « Règle de V à P : on trace la bissectrice ». Lecture arrondie au degré, moitié sur la
valeur lue (75 ÷ 2 = 37,5) ; le repère P (point auxiliaire nommé, `labelAux`, charnière) est sur la
bissectrice exacte, à `REPERE_DISTANCE` de V (rayon du rapporteur + 0,3). Le corps du rapporteur
(`Protractor.svelte`) est du côté trigonométrique de sa base : si B est dans le sens horaire de A, la
base est retournée de 180° et le 0 de l’échelle intérieure tombe sur [VA). Même droite tracée qu’en
`@euclide` (`buildRulerTraceSubStep`). Codage : deux `angle` `arcs2` (AVP, PVB) étiquetés `marker`, posés seulement si les deux côtés sont tracés (`hasVisibleSide` : segment [VA] dans un sens ou l’autre, demi-droite d’origine V par A, ou droite (VA), visibles).
Lecture 0° → « Les deux côtés sont confondus » ; A ou B confondu avec V est refusé par le builtin
avant la chorégraphie. Angle plat : on lit 180°, « 180 ÷ 2 = 90 », le repère P est du côté de (VA)
tourné d’un quart de tour dans le sens trigonométrique (côté du corps du rapporteur, non retourné) ;
codage selon la même règle. Au compas (`@arcs_egaux`), les arcs se croisent du même côté
(`bisectorDirection`) ; `@arc_milieu` refuse l’angle plat (le milieu de [A′B′] est le sommet) et
renvoie vers `@arcs_egaux` ou `@mesure` (`bissectrice-angle-plat.test.ts`).

**`mediatrice @mesure`** (`choreographies/mediatrice.ts`, `buildRegleEquerre`) : `mediatrice(A, B)`.
Mesure de [AB] partagée avec `milieu @mesure` (`measureSegment`, `milieu.ts` : mêmes consignes, mêmes
erreurs), puis « On marque le milieu I à 3,2 cm de A » (point auxiliaire `labelAux`, charnière),
« On pose l'équerre avec son bord sur (AB), le coin sur I » (pas de glissement), « Le long du bord de
l'équerre, on trace la perpendiculaire à (AB) en I », « On retire l'équerre et on pose la règle le
long de la portion tracée », « On prolonge le tracé le long de la règle : c’est la médiatrice de
[AB] ». L'équerre est au-dessus de [AB] : à gauche du sens qui va de l'extrémité où se pose le 0 vers
l'autre ; le prolongement part de l'autre côté. **Milieu déjà construit** (point visible et nommé construit comme milieu de A et B, `existingMidpoint` ; un point au milieu par hasard ne compte pas) : pas de mesure, on part de l'équerre sur ce point, sous son nom
(ni erreur de longueur, ni charnière). Codage AI = IB (`segmentMark`) et angle droit en I (`angle`
`carre`), étiquetés `marker`, seulement si un segment visible joint A et B (`hasVisibleSegment`).

**`triangle_equilateral @euclide`** (`choreographies/triangle_equilateral.ts`, D27) : consignes « On prend
l'écartement AB au compas », « Pointe en A, on trace un arc de rayon AB », « Pointe en B, même
écartement, on trace un arc », « Les deux arcs se coupent en C », « On trace [AB] à la règle »…
C est le troisième sommet créé par le builtin (rotation de +60° de B autour de A) : même côté et
même polygone qu'en `@direct` (`sommet(t, 3)` inchangé) ; sa lettre est posée par `ctx.auxLabel`
(C′ si C est pris), charnière. Les deux petits arcs (30°) ont pour rayon la distance AB et sont
centrés sur la direction de C (scalaires réactifs) : ils passent exactement par C. Les côtés sont
tracés par `buildPolygonSideTraces` (`choreographies/polygon-sides.ts`, partagé avec le tracé des
polygones, ci-dessous) : segments d'appui en `hiddenSupport`, triangle caché jusqu'à la fin du
dernier côté. `cercle(O, r) @euclide` reste une erreur.

Aucune voie `@mesure` pour un autre builtin que `milieu`, `bissectrice` et `mediatrice`, ni de voie pour un builtin hors des huit ci-dessus.
Le repli « hérité » s'applique aussi quand une chorégraphie rend 0 sous-étape
(`executor.ts:1497-1499`, puis `:1530-1543`).

_Vérifié le 2026-12-08._

### Animation héritée (instruction sans chorégraphie)

| Élément créé                                                            | Animation                                                                                                                                                                                | Instrument                                         |
| ----------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| `segment`                                                               | tracé progressif depuis le 1ᵉʳ point                                                                                                                                                     | règle (au 1ᵉʳ point, orientée vers le 2ᵉ) + crayon |
| `vecteur(A, B)` (`vectorByPoints`)                                      | comme le segment [AB] ; la pointe apparaît à l'arrivée en B (le vecteur entier remplace le trait à la fin du tracé)                                                                      | règle + crayon                                     |
| polygone (`polygone`, `triangle_equilateral` sans décorateur, `carre`…) | **un pas de frise par côté** (AB, BC, …, dernier → premier), chacun à la vitesse d'un segment ; côté déjà tracé par un segment visible entre ces deux sommets (un sens ou l'autre) sauté | règle + crayon, à chaque côté                      |
| `circleByRadius`, `circleByPoint`, `arcByAngles`, `arcByPoints`         | tracé progressif                                                                                                                                                                         | compas (ouverture, levée, rotation)                |
| `line`, `ray`                                                           | fondu (droite infinie)                                                                                                                                                                   | aucun                                              |
| point                                                                   | fondu + rebond (+ projections sur les axes pour un point libre, repère affiché seulement)                                                                                                | aucun                                              |
| tout le reste (courbe, texte, angle…)                                   | apparaît d'un coup                                                                                                                                                                       | aucun                                              |

Liste des types tracés : `DRAWABLE_TYPES` (`types.ts`).

**Polygone côté par côté** (D28, 2026-12-05) : `buildImplicitTrace` (`executor.ts`) s'applique à une
instruction sans décorateur qui crée **un seul** polygone visible et aucun autre objet à tracer
(segment, cercle, arc, droite). Il crée un segment d'appui caché par côté à tracer (trait du
polygone : couleur, épaisseur, pointillé, opacité ; pas le remplissage) et rend des sous-étapes
`ruler-trace` sans consigne, jouées comme celles d'une chorégraphie (`PlanEntry.implicitTrace`,
mêmes ids à la pré-passe et à l'exécution, donc frise et `seekTo` cohérents). Le polygone est
caché pendant les premiers côtés ; la dernière sous-étape le met dans `animateDrawableIds` : la
toile le masque jusqu'à la fin du tracé du dernier côté, puis il apparaît entier, style inchangé.
Les segments d'appui sont cachés au pas suivant (visibilité finale `@squelette` : `hiddenSupport`).
Tous les côtés déjà tracés → le polygone apparaît d'un coup, comme avant.

**Points nommés `_…`** (V139, 2026-12-05) : un point dont le nom commence par `_` (`_p4 = point(3,
0)`) se dessine sans son nom, partout. L'interpréteur lui pose `labelHidden` à l'affectation
(`hideUnderscoreLabel`, `geometry-core/dsl/interpreter.ts`), comme `etiquette="aucune"` : écran,
exports SVG / TikZ / Typst, consignes des constructions et calque de fondu des points de
`ConstructionCanvas` (qui écrivait le nom pendant l'apparition, même avec `etiquette="aucune"`).
Le rond reste. Pas pour un alias (`_q = A` ne masque pas A) ni si `etiquette=` est donné à la
création. Le serializer n'écrit rien de plus : le nom `_…` suffit à l'aller-retour.

_Vérifié le 2026-12-08._

## 5. Instruments

Composants `instruments/components/*.svelte`, dessinés dans la toile (`ConstructionCanvas.svelte:591-693`).
L'état (`InstrumentState`, `types.ts:9`) est en **unités math** ; la toile convertit.

| Composant                                | Type         | Nom DSL      | Taille                                                                                                                                                                                                                                                                                                                                                                                               |
| ---------------------------------------- | ------------ | ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `Ruler.svelte`                           | `ruler`      | `regle`      | suit `pixelsPerUnit` : largeur `57/40` ≈ 1,425 u, longueur `length` = 15 u (1 graduation majeure = 1 u, 10 subdivisions) ; `mirrored` : corps de l’autre côté du bord gradué, chiffres lisibles (règle retournée de la figure à compléter, ADR 0036)                                                                                                                                                 |
| `SetSquare.svelte`                       | `setSquare`  | `equerre`    | suit `pixelsPerUnit` : côtés `131/40` ≈ 3,275 u et `223/40` ≈ 5,575 u                                                                                                                                                                                                                                                                                                                                |
| `Protractor.svelte`                      | `protractor` | `rapporteur` | suit `pixelsPerUnit` : rayon `156/40` = 3,9 u ; police des graduations fixe (10 et 9 px)                                                                                                                                                                                                                                                                                                             |
| `Compass.svelte`, `CompassRaised.svelte` | `compass`    | `compas`     | taille fixe en px (`LON = 185`) ; ouverture = `compassRadius × pixelsPerUnit`, interpolée pendant le déplacement par `compassOpening` (`render-helpers.ts`) : de l'écartement précédent au nouveau, et à la première utilisation depuis `COMPASS_CLOSED_OPENING` (0,5) pour qu'on le voie s'ouvrir ; pendant levée/pose, `Compass` s'incline (`rotateX`) et cède la place à `CompassRaised` en fondu |
| `Pencil.svelte`                          | `pencil`     | `crayon`     | taille fixe en px (`LON = 97`)                                                                                                                                                                                                                                                                                                                                                                       |

`pixelsPerUnit` de la toile part de `PIXELS_PER_UNIT` (40, `constants.ts`) et suit le
zoom de `GeometryCanvas`. Placement automatique : `instruments/positioning.ts`
(`rulerPosition`, `compassPosition`, `applyPosition`). Dans les voies `@equerre`, l'équerre et la
règle se déplacent par des sous-étapes `instrument-move` ; `secondaryInstrument` garde un second
instrument visible (crayon placé au début du segment, `executor.ts:585-605`). Le crayon reste caché
pendant le déplacement d'un autre instrument et n'apparaît qu'au début du tracé, sauf quand il est
lui-même l'instrument qui se déplace (`milieu @mesure`) : règle commune dans `visibleInstruments`
(`core/render-helpers.ts`), lue par `ConstructionCanvas.svelte`. Le rapporteur n'est jamais animé
par le repli hérité : seulement par `@instrument("rapporteur", …)` ou la voie `bissectrice @mesure`.

**Instruments automatiques à l'arrêt entre deux étapes.** Une fois le pas fini, ses instruments
restent affichés dans leur pose de fin de geste : règle posée, crayon au bout du trait (incliné
de 45°), compas à l'angle de fin de l'arc (`instrumentEndPoses` de l'exécuteur, lu par
`instrumentEndPose` dans la toile). Un pas de directive (`@pause`, `@instruction`, `@cacher`…)
les laisse en place, immobiles (`holdAutoInstruments`, `heldInstruments`) ; le premier pas qui
n'en est pas une les cache (`hideAutoInstruments`), et un instrument réutilisé glisse depuis sa
dernière position (`recordMove`). Une étape qui ne crée que des points les cache donc aussi. Une
directive d'instrument du script (`@instrument`, `@montrer`, `@cacher("regle")`) reprend la main
sur l'instrument nommé. Fin de toute la construction (`constructionFinished` : progression 1,
sans erreur d'exécution) : `visibleInstruments` cache les instruments automatiques et laissés
en place ; après un arrêt sur une erreur, ceux de la dernière étape jouée restent. Les
sous-étapes chorégraphiées cachent toujours, au début de chacune, les instruments de la
précédente.

Les instruments du tableau blanc (`src/lib/whiteboard/components/instruments/`, venus de
l'ancien module retiré le 2026-11-28) en sont une copie distincte.

_Vérifié le 2026-12-08._

## 6. Pages, API, stockage

### Tables

| Table                       | Colonnes utiles                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | RLS (migrations)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| --------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `constructions`             | `title`, `description`, `format` (`'dsl'` seul depuis M38, 2026-11-28 ; `'json'` hérité, plus aucune ligne en prod (non vérifié le 2026-12-08) ; défaut de la colonne `'json'`), `dsl_script`, `script` jsonb NOT NULL (toujours `{}` : ancien format), `is_public` (défaut `false`, `false` = brouillon), rangement dans la bibliothèque (`20261209171930`) : `grade` (premier niveau du programme, codes `CP`…`2`, contrainte `constructions_grade_check` ; NULL = hors programme), `group_label` (groupe des manières, ≤ 80 caractères), `rank` (ordre simple → complexe, 0–100 000 ; NULL = à la fin). Pas d'auteur : colonne `author_id` supprimée (`20261024183700`), la vue `resources` rend un propriétaire vide. Contrainte `constructions_dsl_check` : `dsl` ⇒ `dsl_script` non nul. Colonne `tags` supprimée (`20260908180000`) : étiquettes dans `resource_tags`. | lecture : toutes pour le **prof** (`is_teacher()`), `is_public` pour tout compte **connecté** (`20261015090600`) ; **visiteur sans compte** : rien dans la table, les publiées par `get_public_constructions()` (id, titre, description, niveau, groupe, rang, dates ; triées par rang puis titre, `20261209171930`) et `get_public_construction(p_id)` (+ `dsl_script`), `SECURITY DEFINER`, colonnes projetées (`20261209141211`) ; création, modification, suppression : **prof seul**, toutes constructions (`20261024120100`) |
| `construction_demo_scripts` | `author_id` (FK, `ON DELETE CASCADE`), `name`, `dsl_script` ; unique (`author_id`, `name`)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | tout : les siens, **prof seul** (`20261026120000`)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |

_Vérifié le 2026-12-08._

### Pages

| Route                      | Accès (garde)                                                                                                            | Contenu                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `/constructions`           | **tous, sans compte** (`(public)`, depuis le 2026-12-09)                                                                 | « Publiées » pour tous, lues par `get_public_constructions`, dans l'ordre du rang, avec un filtre par niveau (Tous, CE–CM, 6e…2de, « Pour aller plus loin » = sans niveau ; le niveau choisi seul) et les manières d'un même groupe côte à côte sous son titre (`src/lib/constructions-library/library.ts`) ; le prof saisit niveau, groupe et rang dans l'éditeur (`LibraryFields.svelte`, création et modification) ; le prof (compte approuvé, `canAuthorConstructionsFrom`) lit la table : « Brouillons », badges, liens « essais », « nouvelle », « conversion », « modifier », « supprimer ». Dans le plan du site |
| `/constructions/new`       | prof (`requireRoles`)                                                                                                    | `ScriptEditor` ; `POST /api/constructions` en `format: 'dsl'`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `/constructions/[id]`      | **tous, sans compte** : publiée ; prof : brouillon aussi ; sinon 404 (même 404 pour un identifiant inconnu ou mal formé) | `ConstructionPlayer` si `dsl_script`, puis « Voir le script » replié ; sinon message « ancien format JSON ». Non-prof : `get_public_construction`, jamais la table. Publiées dans le plan du site (`fetchPublicConstructionPages`, client anonyme) ; brouillon en `noindex` ; le prof y a aussi « Ajouter au cahier de texte » (`AddConstructionToJournalDialog`, API `add-construction`, mon-travail PR 11 ; brouillon : avertissement)                                                                                                                                                                                 |
| `/constructions/[id]/edit` | prof                                                                                                                     | édition DSL ; pas d'édition pour le format JSON                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `/constructions/essais`    | prof (`requireRoles`)                                                                                                    | `ScriptEditor` interactif ; scripts d'essai enregistrés via l'API. Ex-`/construction-demo`, publique jusqu'au 2026-10-25, redirigée en 308 (`MOVED_PAGES`)                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `/demo/constructions`      | tous (vitrine)                                                                                                           | 3 constructions écrites dans le code, `ConstructionPlayer` seul, sans base ni édition ([utilitaires-et-demos.md](../utilitaires-et-demos.md))                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |

**Toile à la largeur de l'écran** (2026-12-10) : `ConstructionPlayer` mesure sa largeur ; plus
étroite que `width` (800 par défaut, iPhone), la toile prend cette largeur et l'échelle de départ
baisse d'autant (`core/fit-canvas.ts` : ratio arrondi au centième vers le bas, hauteur et pixels
par unité multipliés par le même ratio). Même fenêtre mathématique, noms et traits à leur taille.
La toile est remontée (`{#key}`) quand le ratio change : `GeometryCanvas` ne lit son échelle
(`pixelsPerUnit`, prop `initialPixelsPerUnit` de `ConstructionCanvas`) qu'au montage. Avant la
mesure (et sous jsdom, qui mesure 0) : taille pleine. Page `/constructions/[id]` : carte
`w-fit max-w-full`.

On y arrive par l'entrée « Constructions » du menu (groupe des outils, après Chiffrement :
`PUBLIC_NAV_ITEMS`), visible de tous, visiteur compris (chantier `constructions-publiques`,
2026-12-09).

_Vérifié le 2026-12-09._

### API

| Point d'entrée                                       | Garde                            | Validation (Zod)                                                                                                                                               |
| ---------------------------------------------------- | -------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `GET /api/constructions`                             | `requireAuth` (tout rôle)        | `page`, `limit` ≤ 100 ; tout pour le prof, `is_public` pour les autres                                                                                         |
| `POST /api/constructions`                            | `requireRoles` prof              | `title` ≤ 200, `description` ≤ 2000, `format` = `'dsl'` seul (défaut ; `'json'` → 400 depuis M38), `dsl_script` requis ≤ 50 000, `is_public`, `tags` ≤ 10 × 50 |
| `GET /api/constructions/[id]`                        | `requireAuth` ; publiée, ou prof | UUID ; brouillon pour un autre que le prof → 404                                                                                                               |
| `PUT /api/constructions/[id]`                        | `requireRoles` prof              | `title`, `description`, `dsl_script`, `is_public` — **pas `format`**, pas `script`                                                                             |
| `DELETE /api/constructions/[id]`                     | `requireRoles` prof              | UUID ; `.select()` : zéro ligne → 404                                                                                                                          |
| `GET`/`POST`/`DELETE /api/construction-demo-scripts` | `requireRoles` prof seul         | `name` ≤ 100, `dsl_script` ≤ 100 000 ; `upsert` sur (`author_id`, `name`) ; `DELETE ?id=` UUID, `.select()` : zéro ligne → 404                                 |

**Pas d'auteur, un rôle** (décision de David, 2026-10-24) : mono-professeur, la propriété ne sert à rien.
Une construction n'a pas d'auteur ; les colonnes rendues au navigateur sont `CONSTRUCTION_COLUMNS`.

Qui écrit les constructions : `CONSTRUCTION_AUTHOR_ROLES` et `canAuthorConstructions`
(`src/lib/server/constructions-access.ts`), **prof seul** ; l'admin les lit comme un élève. Les scripts d'essai
(`construction_demo_scripts`) : page `/constructions/essais` et API au prof seul, chacun ses scripts
(`DEMO_SCRIPT_AUTHOR_ROLES`, décision du 2026-10-25 ; les 5 scripts de l'admin sont passés au prof). La base tient
les mêmes règles (migrations `20261024120100`, `20261026120000`) : les gardes de l'API et des pages ne font que
répondre 403 / 404 et masquer les boutons.

_Vérifié le 2026-12-08._

### Réécrire les constructions de la prod

`pnpm constructions:reecrire --lot <lot>` (`scripts/constructions-prod/appliquer.ts`) écrit un lot
de réécriture des constructions de la prod :

- `2026-10-23` (`contenu.ts`) : les constructions publiques réécrites le 2026-10-24 ;
- `v76` (`arcs-carre.ts`, 2026-11-28) : dans « Axes de symétrie et construction d'un carré », les
  44 arcs de compas reçoivent le nom de l'arc du JSON d'origine et `@cacher("arc_n")` devient
  `masque(_arcn)` (l'auteur les effaçait ; `@cacher` ne cache que des instruments). La migration
  vers le DSL avait aussi changé le signe des angles sans échanger début et fin : 13 arcs de 20°
  étaient devenus des arcs de 340°, rétablis. Chaque `masque` est un pas de 0 ms (§ 1).

**Simulation par défaut** : `--cible local` montre le rendu sans lire la prod ; `--cible prod`
affiche le diff et écrit la sauvegarde du lot (`scripts/constructions-prod/avant-<lot>.json`, à
commiter : c'est le retour arrière) ; `--cible prod --publier` écrit, lancé par David après relecture
du rendu. Gardes : sauvegarde complète exigée, titre d'avant (et, pour un lot qui ne change que le script, script, description et publication d'avant) vérifié ligne à ligne, écriture sous condition `updated_at` inchangé puis relue. Test :
`scripts/__tests__/constructions-prod.test.ts` (O milieu de [AC] et [BD], AM = MN = NB, arcs du carré
effacés…).

_Vérifié le 2026-12-08._

### Constructions classiques de la bibliothèque (contenu livré par migration)

Décisions de David (chantier `constructions-bibliotheque`, clos le 2026-12-10, journal et
inventaire numéroté A1…J8 dans `docs/archive/wip/constructions-bibliotheque-*.md`) : scripts
écrits de zéro, inspirés d'instrumenpoche sans rien convertir ni copier ; ordre simple → complexe
avec un filtre par niveau ; une page par manière, groupées côte à côte ; niveau = premier niveau
où le programme cite la construction, prolongements possibles compris (ogive, Reuleaux, droite
d'Euler en 5e). Écartées : J7 (trisection à la règle marquée, un instrument neuf pour une page) et
F1 (symétrique sur quadrillage, fond quadrillé). Rosaces, trilobe, Reuleaux, ogive et entrelacs
du lot 4 finissent **coloriés** (outil n° 120, `zone(…)`, `dsl-builtins.md` § 3 : chaque zone
apparaît d'un coup, en un pas sans instrument, sous les traits) : une dernière étape « On colorie … »,
après tous les gestes au compas, couleur par défaut, `@vitesse(5)` pour que les zones se suivent vite
(100 ms chacune ; le moteur n'a pas de geste qui groupe des zones en un pas, à ajouter seulement si d'autres pages en ont besoin) ; pétales et lobes seulement (trous de l'entrelacs et triangle du trilobe blancs).
Test : `classiques-lot4-zones.test.ts`. Le retrait du
convertisseur XML InstrumenPoche (`/constructions/conversion`, `converter.ts`) est fait le
2026-12-10 : toutes les pages sont écrites de zéro, il ne servait plus.

Les constructions classiques sont écrites dans le dépôt, identifiant fixe, titre, description,
niveau, groupe, rang et script : les 25 du lot 1 (milieu, perpendiculaires, parallèles,
médiatrices, bissectrices, report d'angle, triangle équilatéral, carré, rectangle, symétriques,
hauteur, médiane, cercles) dans `src/lib/constructions-library/classiques.ts`
(`LOT_1_CONSTRUCTIONS`), les 13 du lot 2 (segment et cercle de longueur donnée, reports au compas,
triangles, angle au rapporteur, symétrique à l'équerre, pentagone régulier, rotation) dans
`classiques-lot2.ts` (`LOT_2_CONSTRUCTIONS`), les 27 du lot 3 (programme de 6e à 3e : losanges,
parallélogramme et rectangle par leurs diagonales, polygones réguliers à la règle et au compas,
angles sans rapporteur, points et cercles remarquables, tangentes, translation et vecteurs,
agrandissement, Thalès, √5) dans `classiques-lot3.ts` (`LOT_3_CONSTRUCTIONS`), les 21 du lot 4
(art, curiosités, constructions rares : rosaces, ogive, Reuleaux, entrelacs, spirales, nombre
d'or, Dürer, Ptolémée, Euler, compas seul, arc capable, Apollonius, tangentes communes, Fermat)
dans `classiques-lot4.ts` (`LOT_4_CONSTRUCTIONS`) ; `CLASSIC_CONSTRUCTIONS` = les quatre, rangées
par rang (6e de 59 à 126, 5e de 130 à 259, 4e de 300 à 360, 3e de 400 à 470, hors programme à
partir de 500). Une construction hors programme a le niveau `null` : `/constructions` la range
sous « Pour aller plus loin » (14 pages du lot 4).
Un lot arrive en base par une **migration de contenu générée**, en **brouillon**, puis une
migration écrite à la main le **publie** d'un coup (`20261209211248`, `20261210054757`,
`20261210124536`, `20261210152540` ; décision de David, 2026-12-09 : pas de publication une à une dans l'éditeur).
La publication du lot 3 dépublie aussi les 3 anciennes constructions converties qu'il remplace et
passe la Rotation du rang 260 au rang 400 (garde `and rank = 260`).

- **Arrivée d'un lot** : `tsx scripts/constructions-bibliotheque/migration-contenu.ts lot2|lot3|lot4 <fichier.sql>`
  (`on conflict (id) do nothing`). L'arrivée du lot 1 (`20261209175744`) est en prod et figée ;
  celle du lot 2 se régénère avec la Rotation à son rang d'arrivée (`lot2AsArrived`).
- **Retouche d'un script déjà en prod** : `migration-contenu.ts retouches <fichier.sql>` écrit un
  `update` du seul script, gardé par `and dsl_script = <script d'avant>` (un script modifié par le
  prof dans l'éditeur n'est pas écrasé ; rejouée, la migration ne fait rien). Le script d'avant est
  lu dans les migrations commitées (`scriptsAfterMigrations`). Première retouche : `20261210054756`,
  5 pages du lot 1 refaites avec G1 et G3. Un script qui utilise un geste neuf ne se joue en prod
  qu'une fois le moteur livré par `deploy:prod`. Retouche du lot 4 (zones coloriées) :
  `migration-contenu.ts retouches-lot4 <fichier.sql>` (suffixe `_retouches_lot4.sql`, script d'avant
  = état après les arrivées et la retouche du lot 1 ; l'arrivée du lot 4 se régénère avec ses scripts
  d'origine, `lot4AsArrived`), `20261211154811`. Une retouche d'un autre lot = une commande et un
  suffixe à elle (`RetouchContext` pour l'en-tête).
- Tests : `src/lib/constructions-library/__tests__/classiques.test.ts` (chaque script joué
  jusqu'au bout, points finis, voies de chorégraphie attendues réellement jouées, rangs dans
  l'ordre des niveaux, hors programme en dernier) ; `classiques-lot3-geometrie.test.ts` et
  `classiques-lot4-geometrie.test.ts` (figures des lots 3 et 4 justes, lues sur les coordonnées :
  polygones réguliers, rapports de Thalès, angles, tangentes, largeur constante de Reuleaux,
  √k de Théodore, droite d'Euler, cercle des neuf points…) ;
  `scripts/__tests__/constructions-bibliotheque-migration.test.ts` (migrations = sortie du
  générateur ; jouées dans l'ordre, elles laissent en base les scripts et les rangs de la source ;
  publications des lots 3 et 4, niveau `null` du hors programme) ;
  `tests/integration/constructions-bibliotheque-classiques.test.ts` (publiées et rangées, toutes
  vues d'un visiteur, arrivées rejouées sans effet, retouche qui épargne un script du prof,
  publications).
- Écriture des scripts : une longueur se prend à la règle graduée (G1, `point(A, longueur=5,
direction=…) @mesure`) ou au compas (G3, `point(A, longueur=distance(B, C), direction=…)
@euclide`), jamais par l'ancien « arc de 1° » ; premier arc d'un croisement = G3 sur un point
  `visible=faux` avec `+arcs` (sans trace gardée, rien ne reste à l'écran) ; G1 ne lit pas
  `visible=faux` (le point est montré à la fin). Un appel décoré est toujours affecté (`_a1 = arc(…) @mesure`). Le nom `_…` ne
  masque l'étiquette que d'un point : une demi-droite prend un nom de cours (`d`, `d'`). Une
  demi-droite au rapporteur en `@epure` ne laisse pas son repère P. Rayons d'arc écrits en nombres
  (`arc(O, rayon=distance(…))` est refusé, contrairement à `cercle`) ; image d'un point nommée
  `_m` + `texte(…, "M′")` (un identifiant n'accepte que l'apostrophe droite). Perpendiculaire en
  un point P **d'une** droite : `perpendiculaire(P, …) @euclide` part du symétrique de P, confondu
  avec P (droite indéfinie) ; on trace au compas la médiatrice de deux points de la droite à égale
  distance de P (angles sans rapporteur), ou `@equerre`. Une mesure lue sans rien placer (distance
  d'un point à une droite) montre la règle par `@instrument("regle", x=…, y=…, rotation=…)` :
  0 en (x, y), rotation = angle de la mesure en degrés, puis `@cacher("regle")`.
  Aucun point sans nom ne flotte sur la figure finale (test de `classiques.test.ts`) : le mode
  par défaut `@squelette` garde les charnières (croisements d'arcs, pied de l'équerre) ; on met
  `+arcs` quand on garde la droite que l'arc explique, `@epure` quand la droite est masquée
  ensuite. Deux reports d'angle de suite (`transporte`) : nommer par le script le point de la
  direction (`U = cote(be, 1)`) évite des points auxiliaires A′′′′.
  Pièges vus au lot 4 (`perpendiculaire(A, t)` en l'origine de t et `@vitesse(f)` corrigés
  depuis, L185 et L186) : `perpendiculaire`/`parallele @equerre` en
  `@squelette` laissent une charnière sans nom quand le pied n'est pas nommé → `@epure`. Un arc
  par trois points `arc(début, centre, fin)` s'anime au compas.

_Vérifié le 2026-12-10._

## 7. Convertisseur XML InstrumenPoche (retiré)

Retiré le 2026-12-10 (`converter.ts`, sa page `/constructions/conversion`, `TagsInput`, le
script `import-fixtures-to-dsl.ts`, la dépendance `xml2js`) : les constructions sont écrites
de zéro dans le DSL (§ bibliothèque).

## 8. Tests

`pnpm test:server src/lib/constructions-v2/` le 2026-12-08 : **22 fichiers, 542 réussis,
21 ignorés (563)**, avant le retrait du convertisseur (−43 cas, dont les 21 ignorés).

| Fichier (sous `constructions-v2`)                     | Cas (≈) | Couvre                                                                                                                                                                                                                                                            |
| ----------------------------------------------------- | ------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `core/__tests__/choreographies-integration.test.ts`   | 186     | décorateurs dans l'exécuteur, nombre et suite des sous-étapes de chaque voie, étiquettes, `double_perpendiculaire` (géométrie, 3 visibilités, `P ∈ (AB)`), `bissectrice(α)`, `transporte`, formes `(P, d)`                                                        |
| `core/__tests__/choreographies-auxiliaires.test.ts`   | 35      | points auxiliaires : lettre de la consigne = étiquette de la figure (9 voies), visibilité selon le mode, primes en cas de collision (script avant / après, deux et trois constructions, sous-chorégraphies), nom donné par le script (`centre(c)`, `cote(be, 2)`) |
| `core/__tests__/labels-sans-chevauchement.test.ts`    | 7       | noms sans chevauchement à chaque pas (E4) : « e » et C\*, « s » et I (milieu, médiatrice mesurés), P et le carré d'angle droit, « d » et P (bissectrice mesurée) ; places habituelles gardées sans conflit                                                        |
| `core/__tests__/transporte-choreography.test.ts`      | 7       | 4 modes de direction, angle plat, angle aigu, mesure conservée                                                                                                                                                                                                    |
| `core/__tests__/choreographies-resolve.test.ts`       | 23      | `resolveDecorators` (nominal, erreurs, mode direct), `lookupVoie`                                                                                                                                                                                                 |
| `core/__tests__/visibility.test.ts`                   | 12      | `applyFinalVisibility` pure, branchement dans l'exécuteur, modificateurs, `masque` / `montre` à 0 ms                                                                                                                                                              |
| `core/__tests__/instruments-fin-etape.test.ts`        | 18      | instruments à l'arrêt entre deux étapes : pose de fin de geste, directive après un tracé, directives d'instrument du script, instruments de chaque sous-étape des chorégraphies                                                                                   |
| `core/__tests__/executor.test.ts`                     | 16      | chargement, directives, durées, déplacement depuis la dernière position, `reset`                                                                                                                                                                                  |
| `core/__tests__/timeline.test.ts`                     | 20      | navigation, défilement, vitesse, rappels, formatage                                                                                                                                                                                                               |
| `core/__tests__/animator.test.ts`                     | 23      | `partialSegment`, `partialCircle`, `partialArc`, assouplissements                                                                                                                                                                                                 |
| `core/__tests__/render-helpers.test.ts`               | 18      | tracés SVG partiels, pointe du crayon, ouverture du compas (`compassOpening`)                                                                                                                                                                                     |
| `core/__tests__/milieu-mesure.test.ts`                | 29      | `milieu @mesure` : déroulé, sens de lecture, lecture au millimètre, erreurs, codage                                                                                                                                                                               |
| `core/__tests__/mediatrice-mesure.test.ts`            | 30      | `mediatrice @mesure` : déroulé, orientation, noms, milieu déjà construit, visibilité finale, erreurs                                                                                                                                                              |
| `core/__tests__/bissectrice-mesure.test.ts`           | 29      | `bissectrice @mesure` : déroulé, côté du 0, lecture au degré, codage                                                                                                                                                                                              |
| `core/__tests__/regle-graduee-longueur.test.ts`       | 17      | G1 : `segment` / `point(A, longueur=…) @mesure`, règle sur A, graduation, trait, lecture au mm, > 15 cm, formes hors voie                                                                                                                                         |
| `core/__tests__/compas-sur-regle.test.ts`             | 11      | G2 : `cercle` / `arc(O, rayon=…) @mesure`, règle à part, compas sur la règle puis en O, rayon > 15 cm, formes hors voie                                                                                                                                           |
| `core/__tests__/report-compas.test.ts`                | 9       | G3 : `point(A, longueur=distance(B, C)) @euclide`, mesure sur [BC], arc en A, B = A (carré), B = C, forme hors voie                                                                                                                                               |
| `core/__tests__/rapporteur-angle.test.ts`             | 14      | G4 : `demidroite(O, A, angle=…) @mesure`, rapporteur, repère, trait, angle négatif, 0° et > 180°, forme hors voie                                                                                                                                                 |
| `core/__tests__/bissectrice-angle-plat.test.ts`       | 7       | angle plat : `@arcs_egaux`, refus de `@arc_milieu`, `@mesure`                                                                                                                                                                                                     |
| `core/__tests__/triangle-equilateral-euclide.test.ts` | 12      | `triangle_equilateral @euclide` : déroulé, [AB] déjà tracé, lettre de C, visibilité finale                                                                                                                                                                        |
| `core/__tests__/trace-polygone-vecteur.test.ts`       | 12      | polygone côté par côté (D28), vecteur à la règle, le reste inchangé                                                                                                                                                                                               |
| `core/__tests__/pause-lecture.test.ts`                | 10      | `readingPauseMs`, durées des sous-étapes, `fadeInProgress`                                                                                                                                                                                                        |
| `core/__tests__/seek.test.ts`                         | 6       | `seekTo` : en avant, en arrière, figure touchée à la souris, pas en échec                                                                                                                                                                                         |
| `core/__tests__/visible-instruments.test.ts`          | 12      | `visibleInstruments`, `instrumentEndPose`                                                                                                                                                                                                                         |
| `instruments/__tests__/positioning.test.ts`           | 8       | `rulerPosition`, `compassPosition`, `applyPosition`                                                                                                                                                                                                               |

Ailleurs : `geometry-core/dsl/__tests__/directives.test.ts` (21), `parser-decorators.test.ts` (22),
`stepper.test.ts` (19) ; `components/geometry/__tests__/GeometryCanvas.theme.svelte.test.ts`
(instruments en traits noirs, 2) ; `routes/(protected)/constructions/essais/__tests__/page.server.test.ts`
(prof seul, sans exemples XML, 4) ; `routes/(public)/demo/constructions/__tests__/` (les 3 constructions de la vitrine jouées jusqu'au bout, page) ; `tests/integration/lectures-ouvertes-fermees.test.ts` (lecture des constructions publiques).
Composant : `components/__tests__/ConstructionPlayer-consignes.svelte.test.ts` (consignes de
l'auteur et des sous-étapes, forme `parallele(P, d)`, 7, `pnpm test:client`) et
`ConstructionPlayer-double-perpendiculaire.svelte.test.ts` (les deux voies jouées jusqu'au bout,
`P ∈ (AB)` interrompu, 3) et `ConstructionPlayer-arret-execution.svelte.test.ts` (ligne
d'arrêt au dernier pas seulement, frise vide, script corrigé, 6) et
`ConstructionPlayer-points-auxiliaires.svelte.test.ts` (lettres Q, Q′, e et R écrites sur la figure, 3) et
`ConstructionPlayer-instruments-fin-etape.svelte.test.ts` (instruments à l'arrêt entre deux étapes,
pendant un `@pause`, à la fin de la construction et après une erreur, 6) et
`ConstructionPlayer-nom-masque.svelte.test.ts` (point au nom masqué : rond sans nom pendant le
fondu) et `ConstructionPlayer-gestes-mesure.svelte.test.ts` (G1, G2, G4 vus dans le lecteur :
instruments affichés et posés, consignes, arrêt sur un angle de 200°, 4) ; `instruments/__tests__/Ruler-bord.svelte.test.ts` (corps et graduations de la règle partent
du bord, 2).
**Aucun** test de composant pour
`ConstructionCanvas` ni `ScriptEditor`.

_Vérifié le 2026-12-08._

## 9. Écarts et reste à faire

Les écarts de cette zone sont au [registre des écarts](../../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

_Vérifié le 2026-12-08._

### À savoir (voulu)

- La visibilité finale d'une instruction chorégraphiée s'applique au pas suivant ; le lecteur ne la force qu'en fin de lecture (`executor.ts`, `ConstructionPlayer.svelte`). Choix assumé : on veut voir le résultat complet avant le nettoyage.
- Les marqueurs d'angle droit de la double perpendiculaire sont des traces de type `marker`, comme dans les autres chorégraphies : visibles par défaut en `@complet`, affichés en `@squelette +marqueurs` (`parallele.ts`, `visibility.ts`).
- `starPairStems` (`parallele.ts`) prend la première paire de lettres libres à partir de C (jusqu'à Y\*/Z\*) ; aucune paire libre → C\*, D\* départagés par des primes : cas théorique.
- Les journaux archivés `archive/wip/v1-choreographies-substeps-progress.md` (`ctx.sub` non implémenté, `cercle_circonscrit` en stub, `transporte` en 6 sous-étapes) et `archive/wip/constructions-v2/progress.md` (« les constructions JSON existantes fonctionnent toujours ») sont des historiques : aujourd'hui `ctx.sub` et `cercle_circonscrit` sont implémentés (§ 4), `transporte` a 7 sous-étapes, et `/constructions/[id]` affiche « n'est plus supporté ».

L'ancien module src/lib/constructions (sans « -v2 ») (format JSON, lecteur, convertisseur XML → JSON) est
retiré depuis M38 (2026-11-28) : la prod n'avait plus aucune construction JSON. Gardés et
déplacés : `JsonEditor` (`src/lib/components/JsonEditor.svelte`, formulaire de question) et les
instruments du tableau blanc (`src/lib/whiteboard/components/instruments/`).

L'API ne permet pas de changer `format` (`api/constructions/[id]/+server.ts:33-45`) ; la migration passe par `scripts/migrate-constructions-to-dsl.ts` (clé de service).

_Vérifié le 2026-12-08._
