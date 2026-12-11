---
couvre:
  - 'src/lib/geometry-core/dsl/builtins*.ts'
  - scripts/lint-angle-builtins.ts
  - scripts/migrate-angle-builtins-supabase.ts
verifie: 2026-12-08
---

# DSL de géométrie — référence des builtins

Référence de ce qu'on peut écrire dans un script de figure (éditeur `GeometryCanvas`, bloc
ubumark ` ```figure `, constructions animées). Vue d'ensemble du système : [README.md](README.md).

> **Source de vérité** : `BUILTIN_NAMES` (92 noms) et la table `HANDLERS` (92 entrées, mêmes
> noms) dans `src/lib/geometry-core/dsl/builtins.ts`. Les formes acceptées par chaque builtin sont
> aussi celles que liste son message d'erreur (`DslRuntimeError` → champ `forms`) : en cas de
> doute, lire le handler `handleXxx`.
>
> Revérifiée en entier le 2026-12-08 (`verifie:`). `cercle(O, r)`, `parallele(P, d)` et
> `perpendiculaire(P, d)` n'entrent pas dans `REFUSED_CALLS` du bloc ` ```figure ` (des droites et
> des cercles statiques, qu'il dessine et exporte déjà).

---

## 1. Le langage en bref

| Construction              | Exemple                                                     | Code                                                                                                                                                                            |
| ------------------------- | ----------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Affectation, commentaire  | `A = point(0, 0)  # origine`                                | `parser.ts`                                                                                                                                                                     |
| Arguments nommés          | `cercle(O, rayon=2, couleur="rouge")`                       |                                                                                                                                                                                 |
| Tuple, déstructuration    | `(M, N) = extremites(s)`                                    | `destructuring`                                                                                                                                                                 |
| Nom indexé                | `P[i] = point(i, 0)`                                        | `indexedAssignment`                                                                                                                                                             |
| Boucles (1000 tours max)  | `pour i de 0 a n - 1:` · `pour x dans liste:`               | `forRange`, `forIn`                                                                                                                                                             |
| Condition                 | `si … :` / `sinon:`                                         | `if`                                                                                                                                                                            |
| Macro utilisateur         | `macro creer(x, y):` … `retourne P` (profondeur ≤ 10)       | `macro-registry.ts`                                                                                                                                                             |
| Coordonnée réactive       | `A.x`, `A.y` (seules propriétés acceptées)                  | `interpreter.ts` (`propertyAccess`)                                                                                                                                             |
| Fonctions mathématiques   | `sqrt abs sin cos tan asin acos atan`                       | `MATH_FUNCTIONS`                                                                                                                                                                |
| Constantes                | `\pi` (ou `π`), `e`, `inf` / `+inf` / `-inf`                | `interpreter.ts`                                                                                                                                                                |
| Unité d'angle             | `unite_angle("degres")` (défaut) / `unite_angle("radians")` | appel spécial, hors `BUILTIN_NAMES` ; vaut aussi pour les équations de `courbe()` (`y = sin(x)` presque plate en degrés), sauf les polaires `r = f(theta)`, toujours en radians |
| Calcul sur vecteurs       | `u + v`, `3*u`, `-u`                                        | `interpreter.ts` (`isVectorValue`)                                                                                                                                              |
| Directive (animation)     | `@pause(500)`, `@instrument("regle")`                       | `DslDirective` → `onDirective`                                                                                                                                                  |
| Décorateur (chorégraphie) | `d = mediatrice(A, B) @euclide @complet -arcs`              | `parseTrailingDecorators`                                                                                                                                                       |

- Mots réservés : `KEYWORDS` (`dsl/keywords.ts`). Identifiants : lettres latines, chiffres,
  lettres grecques Unicode (`Ω = point(0, 1)`), primes en fin de nom seulement (`M'`, `M''`) ; `α` et `alpha` sont deux noms différents ; `π` seul
  est la constante (même jeton que `\pi`) : `π = 3` est refusé, comme `e = …` (`RESERVED_NAMES`).
- Une expression « mathématique pure » (nombres, identifiants, opérateurs, fonctions non-builtins)
  est confiée à mathAST et reste **exacte** (`math-pure-expr.ts`) ; dès qu'un opérande est un
  curseur ou un scalaire, le résultat devient un scalaire réactif.
- Une macro utilisateur du même nom qu'un builtin le remplace. `dsl/stdlib.ts` est vide :
  toutes les anciennes macros sont devenues des builtins TypeScript.
- Limites : script ≤ 100 000 caractères (`MAX_DSL_SOURCE_LENGTH`), 1 000 tours par boucle, budget
  `maxSteps` optionnel (`InterpretOptions`, utilisé par le bloc ` ```figure `).

_Vérifié le 2026-12-08._

## 2. Arguments communs (style)

Acceptés par tout builtin qui crée un objet visible (`STYLE_ARGS`, appliqués par `applyInlineStyle`)
et par `style(X, …)` / `montre(X, …)` :

| Argument                                                 | Valeurs                                                                                                                         |
| -------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| `couleur`                                                | nom (`bleu rouge vert orange violet jaune cyan marron rose gris noir blanc`, synonymes anglais acceptés) ou hexadécimal         |
| `trait` (alias `style`)                                  | `"continu"`, `"tirets"`, `"pointilles"` (`"pointille"` accepté) ; valeur inconnue : erreur pour `style=`, ignorée pour `trait=` |
| `epaisseur`                                              | nombre                                                                                                                          |
| `remplissage`, `opacite_fond`                            | couleur de fond ; opacité 0..1 (défaut de rendu 0,3)                                                                            |
| `forme` (points)                                         | `point` (défaut), `cercle`, `croix`, `carre`/`carré` (+ `dot circle cross square`)                                              |
| `etiquette` (points)                                     | `haut bas gauche droite haut-gauche haut-droite bas-gauche bas-droite aucune`                                                   |
| `visible`                                                | `faux` : objet créé masqué (comme `masque(X)`)                                                                                  |
| `rendu`, `rugosite`, `courbure`, `motif`, `sommets_nets` | mode main levée (rough.js) : `rendu="croquis"`, `motif="hachure"\|"plein"\|"zigzag"\|"croise"\|"points"\|"tirets"`              |

Une couleur NOMMÉE suit le thème (variable `--color-fig-<nom>` à l'écran, `noir` et `blanc` suivent
la page ; variante claire au PDF) ; un hexadécimal reste fixe. Code : `src/lib/theme/named-colors.ts` (`resolveNamedColor`).

`etiquette=` est lue par le bloc ` ```figure ` (écran et PDF, table `rendering/label-placement.ts`) ;
`GeometryCanvas` et les exports SVG/TikZ écrivent toujours le nom en haut à droite.

_Vérifié le 2026-12-08._

## 3. Les 93 builtins par famille

Retour : **point**, **ligne** (droite/segment/demi-droite), **objet**, **scalaire** (valeur réactive,
invisible sauf `mesure`), **transf.** (objet transformation), **réf.** (référence à un objet
existant, rien n'est créé), **—** (effet seul).

### Points

| Builtin          | Formes                                                                                                                                                                                                         | Retour           |
| ---------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------- |
| `point`          | `point(x, y)` (libre, déplaçable) · `point(A, longueur=L, angle=θ \| direction=B \| vecteur=u)` (L nombre ou `distance(B, C)`, lue à la création)                                                              | point            |
| `milieu`         | `milieu(A, B)` · `milieu(s)`                                                                                                                                                                                   | point            |
| `point_sur`      | `point_sur(s)` (t = 0,5) · `point_sur(s, t)` · `point_sur(d, t)` · `point_sur(c, θ)` · `point_sur(f, x0)` · `point_sur(courbe_param, t0)`                                                                      | point (glissant) |
| `intersection`   | `intersection(d1, d2)` · `(d, c, k)` · `(c1, c2, k)` · `(d, q, k)` · `(q1, q2, k)` (k = 1..4) · `(d, f, k)` · `(f1, f2, k)` · courbes paramétriques × {param., droite, cercle, fonction, segment, demi-droite} | point            |
| `centre_gravite` | `centre_gravite(A, B, C)`                                                                                                                                                                                      | point            |
| `orthocentre`    | `orthocentre(A, B, C)`                                                                                                                                                                                         | point            |
| `zeros`          | `zeros(f)` (fonction ; aussi conique)                                                                                                                                                                          | points           |
| `extrema`        | `extrema(f)`                                                                                                                                                                                                   | points           |
| `inflections`    | `inflections(f)`                                                                                                                                                                                               | points           |
| `foyers`         | `foyers(c)` (conique) : crée des points libres (`createFreePoint`)                                                                                                                                             | points           |

`zeros`/`extrema`/`inflections` cherchent sur `[-10 ; 10]` (`FUNCTION_SEARCH_XMIN/XMAX`).
`extrema` passe par la même méthode que `.variations f dans ]-10 ; 10[` du registre
(`extremaBetween` de `mathAST/variations/extrema-on-interval.ts`, PR C10b-2) : étude exacte
contrôlée par un balayage, repliée quand f'(x) = 0 n'est pas résolue. ⚠️ `courbe` lit sin et cos
en degrés : `extrema` de `courbe("y = sin(x^2)")` trouve x² = 90 (non vérifié le 2026-12-08).
`point_sur` d'une courbe paramétrique se déplace par Newton (`findClosestParameterOnCurve`).

_Vérifié le 2026-12-08._

### Lignes

| Builtin           | Formes                                                                                                                                                                          | Retour   |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| `segment`         | `segment(A, B)` · `segment(A, longueur=L, angle=θ \| direction=B \| vecteur=u)` (L comme pour `point`)                                                                          | ligne    |
| `droite`          | `droite(A, B)`                                                                                                                                                                  | ligne    |
| `demidroite`      | `demidroite(O, A)` · `demidroite(O, A, angle=θ)` : fait θ avec `[OA)`, sens inverse des aiguilles d'une montre (θ < 0 : l'autre côté) ; nombre, curseur ou angle ; suit O, A, θ | ligne    |
| `mediatrice`      | `mediatrice(A, B)` · `mediatrice(s)` (segment `s`)                                                                                                                              | ligne    |
| `perpendiculaire` | `perpendiculaire(P, A, B)` : par `P`, ⟂ `(AB)` · `perpendiculaire(P, d)` : ⟂ `d` (droite, segment, demi-droite ; `P` doit être un point)                                        | ligne    |
| `parallele`       | `parallele(P, A, B)` : par `P`, ∥ `(AB)` · `parallele(P, d)` : ∥ `d` (droite, segment, demi-droite ; `P` doit être un point)                                                    | ligne    |
| `mediane`         | `mediane(A, B, C)` : issue de `A`                                                                                                                                               | ligne    |
| `hauteur`         | `hauteur(A, B, C)` : issue de `A`                                                                                                                                               | ligne    |
| `bissectrice`     | `bissectrice(A, V, B)` · `bissectrice(α)` ; angle plat : ⟂ `(AB)` en `V` ; erreur si `A` ou `B` = `V`                                                                           | ligne    |
| `droite_euler`    | `droite_euler(A, B, C)` (erreur si équilatéral)                                                                                                                                 | ligne    |
| `corde`           | `corde(c, d)` : segment entre les 2 intersections                                                                                                                               | ligne    |
| `tangente`        | `tangente(f, x0)` · `tangente(f, P)` · `tangente(courbe_param, t0)` (+ vecteur tangent)                                                                                         | ligne    |
| `asymptotes`      | `asymptotes(h)` (hyperbole)                                                                                                                                                     | 2 lignes |
| `axes`            | `axes(c)` (conique)                                                                                                                                                             | lignes   |
| `directrice`      | `directrice(p)` (parabole)                                                                                                                                                      | ligne    |
| `polaire`         | `polaire(M, c)`                                                                                                                                                                 | ligne    |

_Vérifié le 2026-12-08._

### Cercles, arcs, polygones

| Builtin                | Formes                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `cercle`               | `cercle(O, rayon=r)` · `cercle(O, r)` (nombre, valeur, curseur ; refusés : un point en second — `passant=` —, un centre qui n'est pas un point, un argument nommé en plus, un rayon fixé ≤ 0 ; `rayon=` accepte toujours 0, dont dépend `locus.test.ts`) ; l'argument nommé refusé vaut aussi pour le style : `cercle(O, 2, couleur="rouge")` lève une erreur, écrire `cercle(O, rayon=2, couleur="rouge")` · `cercle(O, passant=P)` · `cercle(A, B, C)` |
| `arc`                  | `arc(A, O, B)` (sens trigonométrique) · `arc(O, rayon=r, debut=0, fin=90)`                                                                                                                                                                                                                                                                                                                                                                               |
| `secteur`              | `secteur(O, A, B)` · `secteur(O, rayon=r, debut=0, fin=90)`                                                                                                                                                                                                                                                                                                                                                                                              |
| `couronne`             | `couronne(O, r1=2, r2=3)`                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `zone`                 | `zone(A, B, arc1, C, arc2)` : surface remplie, sans bord ; coins dans l'ordre, entre deux coins rien (tout droit) ou un arc / un cercle à suivre (voir plus bas)                                                                                                                                                                                                                                                                                         |
| `cercle_circonscrit`   | `cercle_circonscrit(A, B, C)`                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `cercle_inscrit`       | `cercle_inscrit(A, B, C)`                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `cercle_euler`         | `cercle_euler(A, B, C)` (cercle des neuf points)                                                                                                                                                                                                                                                                                                                                                                                                         |
| `cercle_osculateur`    | `cercle_osculateur(courbe_param, t0)`                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `polygone`             | `polygone(A, B, C, …)`                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `triangle`             | `triangle(A, B, C)`                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `triangle_equilateral` | `triangle_equilateral(A, B)`                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `triangle_isocele`     | `triangle_isocele(A, B, angle=40)` (défaut 40)                                                                                                                                                                                                                                                                                                                                                                                                           |
| `triangle_rectangle`   | `triangle_rectangle(A, B, angle=45)` : marque d'angle droit en `A`, mais `C` est l'image de `B` par la rotation de centre `A` et d'angle `angle` : l'angle en `A` vaut `angle`, rectangle seulement pour `angle=90`                                                                                                                                                                                                                                      |
| `parallelogramme`      | `parallelogramme(A, B, C)` : `D` calculé                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `rectangle`            | `rectangle(A, B, largeur=2)`                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `carre`                | `carre(A, B)`                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `losange`              | `losange(A, B, angle=60)`                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `polygone_regulier`    | `polygone_regulier(O, r, n)`                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `etoile`               | `etoile(O, r, n, saut=2)`                                                                                                                                                                                                                                                                                                                                                                                                                                |

Convention « un builtin = un objet principal » : les points intermédiaires sont créés masqués ;
on les récupère par les accesseurs (`centre(c)`, `sommet(p, i)`…) et on les montre par `montre()`.
`polygone_regulier` et `etoile` rendent un polygone seul (sommets par `sommet(p, i)`).

**`zone(…)`** (outil n° 120) : on fait le tour de la surface par ses **coins** (points), dans
l'ordre ; entre deux coins, rien (on va tout droit) ou un **arc** / un **cercle** qu'on suit de l'un
à l'autre ; le tour se referme seul (un arc après le dernier coin ramène au premier). Sur un arc,
la portion entre les deux coins est celle contenue dans l'arc (sens trigo ou horaire selon l'ordre
des coins) ; sur un cercle, le **petit** arc (demi-cercle exact : sens trigo). Exemples : ogive
`zone(A, B, gauche, C, adroite)`, Reuleaux `zone(A, arcC, B, arcA, C, arcB)`, pétale
`zone(O, arcA, B, arcC, remplissage="rose")`. Pas de bord (les arcs déjà tracés le dessinent) ;
sans `remplissage=`, la couleur de l'objet (bleu, comme les aires) à 30 % ; `remplissage=` seul
garde 30 %, `opacite_fond=` la change ; `motif=` avec `rendu="croquis"`. Erreurs à la ligne : moins
de deux coins, deux coins sans arc, tour qui commence par un arc, deux arcs de suite, deux coins consécutifs confondus (le dernier
suivi du premier compris), argument ni
point ni arc / cercle, coin hors de l'arc cité à côté de lui (« le point D n'est pas sur l'arc
gauche », tolérance 10⁻³ × rayon, plancher 10⁻⁹ ; pour `arc(A, O, B)` cité avec B comme
coin alors que OB ≠ OA, l'indice dit que l'arc s'arrête sur la demi-droite [OB), pas en B). Un coin qui quitte son arc en bougeant rend la zone
indéfinie (non dessinée). Élément `GeoZone` (`cornerIds`, `edgeCurveIds`), tour calculé par
`graph/zone-contour.ts` (`figure.getZoneContour`) ; écran et export SVG en `A` natif, TikZ en
`arc[…]`, Typst en polygone (arcs échantillonnés tous les 2°) ; toujours dessinée sous les traits.
Dans une construction animée : apparaît d'un coup, sans instrument. Acceptée dans un bloc
` ```figure ` (cours, fiches) : forme `zone` de `figure-svg.ts` (passe 0, avant les traits, par
`zoneToSVG`) et même passe de `exportToTypst` au PDF ; couleur par défaut le bleu, pas le noir du
bloc (`createZone` ignore la couleur par défaut de la figure). ⚠️ `droite` est un mot réservé
(builtin) : ne pas l'utiliser comme nom d'arc. Tests : `dsl/__tests__/zone.test.ts`,
`rendering/__tests__/zone-render.test.ts`, `constructions-v2/core/__tests__/zone-construction.test.ts`,
`ubumark/__tests__/figure/figure-zone.test.ts`, `FigureBlockZone.svelte.test.ts`.

_Vérifié le 2026-12-08._

### Courbes

| Builtin   | Formes                                                                                                                                                                                                                               | Retour |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------ |
| `courbe`  | `courbe("x^2 - 1")` (y = f(x)) · `courbe("x = cos(t)", "y = sin(t)", t_min=0, t_max=2*pi)` · `courbe("r = 1 + cos(theta)", theta_min=0, theta_max=2*pi)` · `courbe("x^2 + y^2 = 1")` (droite, conique ou implicite selon l'équation) | courbe |
| `derivee` | `derivee(f)`                                                                                                                                                                                                                         | courbe |
| `lieu`    | `lieu(M, P)` : trace de `M` quand `P` (un `point_sur`) parcourt son support                                                                                                                                                          | courbe |
| `trace`   | `trace(M)` : trace dynamique qui s'allonge quand `M` bouge                                                                                                                                                                           | objet  |

La forme d'une courbe cartésienne ou implicite se lit par `curveShapeOf`
(`geometry/curve-nature.ts`), partagée avec la vue Figure de l'atelier : affine en x et y →
droite ; affine en y → y = f(x) ; du second degré → conique ; sinon implicite. `courbe()` la
lit sur l'équation telle qu'écrite (`y = 3(x − 2) + 1` reste une courbe y = f(x),
`(x − 1)² + (y − 2)² = 4` une implicite) ; l'atelier sur l'équation développée. Sans y
(`x^2 = 4`) : courbe implicite, les droites verticales solutions (vide pour `x^2 = -1`, sans
erreur) ; sans `=` ni y (`x^2 - 1`), erreur « y absente ». Une conique qui cite un curseur par son nom (`a = slider(0, 5, 2)`,
`courbe("x^2 + y^2 = a^2")`) le suit (`parameterRecipe`) ; dégénérée (curseur à 0), rien n'est
dessiné.

Domaine et morceaux (cartésien) : `courbe("y = x^2 sur ]-1 ; 2]")`, `… avec 0 < x <= 2`
(`dsl/domain-parser.ts`) ; `courbe("y = { -x si x < 0, x^2 si x >= 0 }")` ou forme `sur` — on
ne mélange pas `si` et `sur` (`dsl/piecewise-parser.ts`). Bornes : nombres, curseurs, `±infini`.
Les formes polaires sont réécrites en paramétriques.

_Vérifié le 2026-12-08._

### Vecteurs

| Builtin            | Formes                                                                              | Retour   |
| ------------------ | ----------------------------------------------------------------------------------- | -------- |
| `vecteur`          | `vecteur(A, B)` (lié) · `vecteur(dx, dy)` · `vecteur(dx, dy, ancre=(x, y))` (libre) | objet    |
| `norme`            | `norme(u)`                                                                          | scalaire |
| `produit_scalaire` | `produit_scalaire(u, v)`                                                            | scalaire |

_Vérifié le 2026-12-08._

### Transformations

Sans objet en 1ᵉʳ argument, le builtin rend un **objet transformation** réutilisable ; avec un
objet, il rend son image (`dsl/transform-apply.ts` : points, segments, droites, demi-droites,
cercles, arcs, polygones, vecteurs, courbes, images ; l'inversion refuse segment, demi-droite, arc,
polygone et vecteur). `compose(t1, t2, …)` applique `t1`, puis `t2`…

| Builtin       | Formes                                                                                                                     |
| ------------- | -------------------------------------------------------------------------------------------------------------------------- |
| `symetrie`    | `symetrie(centre=O)` · `symetrie(axe=d)` · `symetrie(M, centre=O \| axe=d)`                                                |
| `rotation`    | `rotation(centre=O, angle=θ)` · `rotation(M, centre=O, angle=θ)` ; `angle=` accepte un nombre, un scalaire ou un angle `α` |
| `translation` | `translation(vecteur=u)` · `translation(vecteur=(A, B))` · `translation(M, vecteur=u)`                                     |
| `homothetie`  | `homothetie(centre=O, rapport=k)` · `homothetie(M, centre=O, rapport=k)`                                                   |
| `similitude`  | `similitude(M, centre=O, angle=θ, rapport=k)` (sans `M` : transf.)                                                         |
| `projection`  | `projection(axe=d)` · `projection(M, axe=d)`                                                                               |
| `affinite`    | `affinite(axe=d, rapport=k)` · `affinite(M, axe=d, rapport=k)`                                                             |
| `inversion`   | `inversion(centre=O, rayon=r)` · `inversion(M, centre=O, rayon=r)`                                                         |
| `transforme`  | `transforme(t, M)` : applique la transformation `t`                                                                        |
| `compose`     | `compose(t1, t2, …)`                                                                                                       |

_Vérifié le 2026-12-08._

### Mesures et calculs (scalaires)

| Builtin         | Formes                                                                                                                           |
| --------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `distance`      | `distance(A, B)` · `distance(A, d)` (d droite, segment ou demi-droite)                                                           |
| `longueur`      | `longueur(c)` · `longueur(c, t1, t2)` : longueur d'arc d'une courbe paramétrique (Simpson)                                       |
| `courbure`      | `courbure(c, t0)` : courbure signée                                                                                              |
| `perimetre`     | `perimetre(A, B, C, …)`                                                                                                          |
| `aire`          | `aire(A, B, C, …)` (polygone) · `aire(f, a, b)` (voir §5)                                                                        |
| `aire_entre`    | `aire_entre(f, g, a, b)` (voir §5)                                                                                               |
| `integrale`     | `integrale(f, a, b)` (voir §5)                                                                                                   |
| `pente`         | `pente(d)`                                                                                                                       |
| `rayon`         | `rayon(c)`                                                                                                                       |
| `puissance`     | `puissance(M, c)`                                                                                                                |
| `excentricite`  | `excentricite(c)`                                                                                                                |
| `angle_polaire` | `angle_polaire(O, P)` : angle de `OP` avec l'axe des abscisses, dans l'unité d'angle de la figure (`]-180 ; 180]` ou `]-π ; π]`) |
| `mesure`        | `mesure(α)` · `mesure(α, unite="deg")` · `mesure(A, V, B)` · `mesure(u, v)` : angles seulement (radians par défaut)              |
| `slider`        | `slider(min=0, max=10, valeur=…, pas=…)` ou positionnel `slider(0, 5, 2)` (défauts : 0, 10, milieu) : curseur                    |

_Vérifié le 2026-12-08._

### Angles et repères

| Builtin          | Formes (détail §4)                                                         | Retour |
| ---------------- | -------------------------------------------------------------------------- | ------ |
| `angle`          | `angle(A, V, B)` · `angle(u, v)` · `angle(s1, s2)` · `angle(d1, d2)`       | objet  |
| `transporte`     | `transporte(α, V')` · `(α, V', P)` · `(α, V', vec=v)` · `(α, V', angle=θ)` | objet  |
| `marque_segment` | `marque_segment(A, B)` · `marque_segment(A, B, traits=2)`                  | objet  |

_Vérifié le 2026-12-08._

### Accesseurs (réf. : rien n'est créé)

| Builtin      | Formes                                                                                                                                               |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `centre`     | `centre(c)` (cercle sauf par 3 points, arc, secteur, couronne, conique polaire ; erreur sur une conique `courbe("…")`) · `centre(quad)` (diagonales) |
| `extremite`  | `extremite(s, 1)` · `extremite(s, 2)`                                                                                                                |
| `extremites` | `extremites(s)` (tuple)                                                                                                                              |
| `sommet`     | `sommet(α)` · `sommet(p, i)` (i à partir de 1)                                                                                                       |
| `sommets`    | `sommets(p)` (tuple)                                                                                                                                 |
| `cote`       | `cote(α, 1)` · `cote(α, 2)`                                                                                                                          |

Un tuple n'est rendu que si le résultat est intrinsèquement pluriel (`sommets`, `extremites`, `foyers`,
`zeros`, `extrema`, `inflections`, `asymptotes`, `axes`, et `tangente` d'une courbe paramétrique :
droite et vecteur tangent).

_Vérifié le 2026-12-08._

### Textes, images, visibilité

| Builtin  | Formes                                                                                                  |
| -------- | ------------------------------------------------------------------------------------------------------- |
| `texte`  | `texte(x, y, "…")` · `texte(P, "…", dx=0.2, dy=-0.1)` · `ancre=` (§6) ; `{A:.2f}` interpole un scalaire |
| `mtexte` | `mtexte(x, y, "\\frac{a}{b}")` · `mtexte(P, "…")` : LaTeX (MathLive)                                    |
| `rtexte` | `rtexte(x, y, "**gras** _italique_")` · `rtexte(P, "…", dx=…, dy=…)`                                    |
| `image`  | `image("url", x, y, largeur=w)` · `image("url", A, largeur=w)` · `image("url", A, B, largeur=w)`        |
| `style`  | `style(X, …args de style)` : modifie un objet existant                                                  |
| `montre` | `montre(X, …args de style)` : rend visible et stylise                                                   |
| `masque` | `masque(X)`                                                                                             |

_Vérifié le 2026-12-08._

---

## 4. Angles (`GeoAngle`)

```
α = angle(A, V, B)            # 3 points : côté A, sommet V, côté B
α = angle(u, v)               # 2 vecteurs : angle non orienté dans [0 ; π]
α = angle(s1, s2)             # 2 segments : sommet = extrémité commune, sinon intersection
α = angle(d1, d2)             # 2 droites : convention angle aigu, [0 ; π/2]
```

Arguments nommés, sur toutes les formes : `marque` (`arc` défaut, `arcs2`, `arcs3`, `carre`,
`aucune`), `kind` (`saillant` défaut, `rentrant`), `orientation` (`auto`, `direct`, `indirect`),
`showLabel` (`aucun`, `nom`, `mesure`, `mesure+nom`), `unite` (`rad`, `deg`), `arcRadiusPx` (25),
`arcSpacingPx` (6, strictement positif), `remplissage=` (secteur rempli pour les marques en arc).

- Segments ou droites parallèles : erreur structurée. Pour `angle(d1, d2)`, la convention de l'angle
  aigu est réévaluée à chaque déplacement (`createVectorOrientedAlongLine`) : la mesure reste dans
  [0 ; π/2].
- Réactif au déplacement dans toutes les combinaisons (vecteurs liés ou libres, via
  `createTranslatedPointByVector` / `createFreeVectorPoint`).
- `mesure(α)` met le scalaire en cache sur l'angle (`measureScalarIds`) ; `mesure(A, V, B)` crée un
  angle masqué ; `mesure()` de tout autre objet (vecteur seul, segment, scalaire…) est une erreur.
  Pour afficher une valeur : `texte(P, "AB = {d:.2f}")` ou `mtexte(…)`.
- `rotation(M, centre=O, angle=α)` accepte un angle : la rotation suit ses points.
- `transporte(α, V', …)` : nouvel angle de même mesure au sommet `V'` ; les trois modes de direction
  (3ᵉ point, `vec=`, `angle=`) s'excluent ; le style de `α` est hérité. Avec `@euclide`, report
  au compas animé (chorégraphie `core/choreographies/transporte.ts`, voie `compas_report`).
- Builtins retirés (lèvent une erreur) : `marque_angle(P1, V, P2[, arcs=n])` → `angle(…, marque=
"arcs2")`, `angle_droit(…)` → `angle(…, marque="carre")`, `angle_vecteurs(u, v)` →
  `mesure(u, v)`, `angle(O, P)` → `angle_polaire(O, P)`. Scripts : `scripts/lint-angle-builtins.ts`
  (vérifie le code) et `scripts/migrate-angle-builtins-supabase.ts` (colonne
  `constructions.dsl_script`, à blanc par défaut, `--apply` pour écrire).

_Vérifié le 2026-12-08._

## 5. Intégrales et aires : `integrale`, `aire`, `aire_entre`

Trois builtins, une même mécanique (`dsl/area-builtin-helper.ts`, `interpretAreaBuiltin`) : ils
rendent un **scalaire** réactif ET dessinent une zone liée (les arguments de style vont à la zone,
`styleTargetId`). `f` et `g` doivent être des courbes cartésiennes `courbe("…")`.

| Builtin                  | Valeur                    | Zone fermée par     | Couleur par défaut       |
| ------------------------ | ------------------------- | ------------------- | ------------------------ |
| `integrale(f, a, b)`     | ∫ₐᵇ f, **signée**         | l'axe des abscisses | bleu (défaut de la zone) |
| `aire(f, a, b)`          | ∫ \|f\|, toujours ≥ 0     | l'axe des abscisses | vert `#22c55e`           |
| `aire_entre(f, g, a, b)` | ∫ \|f − g\|, toujours ≥ 0 | la courbe `g`       | orange `#fb923c`         |

- **Vocabulaire** : l'intégrale peut être négative ; l'aire est une grandeur géométrique. Elles ne
  coïncident que si f ≥ 0 sur [a ; b]. `integrale(x^3 - x, -1, 1)` = 0, `aire(…)` = 0,5.
- **Bornes** : nombres, curseurs ou scalaires (`distance(O, P)`…) ; elles suivent le mouvement.
  `integrale(f, b, a) = −integrale(f, a, b)` ; `aire` et `aire_entre` ignorent l'ordre. Bornes
  égales → 0 ; `aire_entre(f, f, a, b)` → 0 (« rien n'est dessiné » : non vérifié le 2026-12-08).
- **Bornes infinies** (intégrales impropres) : `inf`, `+inf`, `-inf`. Exemples testés :
  `integrale(exp(-x), 0, +inf)` ≈ 1, `integrale(exp(-x^2), -inf, +inf)` ≈ √π ; une intégrale
  divergente rend `NaN` (`figure.createImproperIntegralArea`).
- **Calcul** : primitive symbolique compilée et mise en cache si elle existe, sinon Simpson
  adaptatif (≈ 10⁻⁶). `aire`/`aire_entre` découpent sur les zéros de f (ou f − g) dans l'intervalle.
- **Singularités** : les discontinuités de l'intégrande sont analysées à la création ; un pôle ou une
  discontinuité essentielle DANS [a ; b] donne `NaN` (réactif : une borne qui franchit le pôle
  passe à `NaN` puis revient) ; une discontinuité éliminable ne gêne pas (`sin(x)/x` sur [-1 ; 1]).
  Un avertissement console est émis quand une singularité est soupçonnée.
- **Rendu** : la zone passe sous la courbe ; opacité de fond 0,3 par défaut. `integrale` éclaircit
  les sous-régions où f < 0 ; `aire` et `aire_entre` gardent une teinte uniforme.
- Hors périmètre : plus de deux courbes, détection automatique des intersections (donner [a ; b]).
- Démos : `/aide-ecriture/geometrie/sliders/integrale`, `…/aire`, `…/aire-entre`, `…/integrale-improper`.
  Tests : `dsl/__tests__/interpreter-integrale.test.ts`, `interpreter-aire-undercurve.test.ts`,
  `interpreter-aire-entre.test.ts`, `interpreter-improper.test.ts`,
  `interpreter-singularity-nan.test.ts`.

```
f = courbe("y = sin(x)")
a = slider(min=-3, max=0, valeur=-2)
b = slider(min=0, max=4, valeur=3)
A = aire(f, a, b, couleur="rouge", opacite_fond=0.4)
mtexte(2, 1.5, "\\int_{a}^{b} |\\sin(x)|\\, dx = {A:.3f}")
```

_Vérifié le 2026-12-08._

## 6. Textes : `ancre=`, flèche combinante

- `texte(x, y, "5 cm", ancre="bas-gauche")` : point de la boîte du texte posé sur la position
  (`centre` défaut, `haut`, `bas`, `gauche`, `droite`, et les 4 coins). Boîte = de la ligne de base
  à la hauteur des capitales. Bloc ` ```figure ` : identique à l'écran et au PDF ;
  `GeometryCanvas` garde son ancrage historique (début du texte, ligne de base).
- Flèche combinante dans `texte` : `"n⃗"` (n + U+20D7 ; aussi U+20D6, U+20E1, U+20D1) = lettre en
  italique surmontée de la flèche, à l'écran comme au PDF (`rendering/combining-accents.ts`).
  `texte` n'accepte pas de LaTeX : c'est le rôle de `mtexte`.

_Vérifié le 2026-12-08._

## 7. Bloc ubumark ` ```figure ` : ce qui change

Le bloc interprète le même DSL, sans interactivité (`ubumark/utils/figure-scene.ts`) :

- **En-tête** avant `---` : `fenetre: xmin ; xmax ; ymin ; ymax`, `axes: oui|non`,
  `grille: oui|non|pas|pas x ; pas y`, `papier: quadrillé|pointé|triangulaire|hexagonal` (points aux nœuds, exige `grille:` ; triangulaire et hexagonal : réseau en triangles d'un seul pas, `ubumark/utils/figure-lattice.ts`),
  `graduations: pas|pas x ; pas y|oui|non` (exige `axes: oui`).
  Erreurs situées (`Ligne N : …`) ; plus de 200 lignes de grille ou de graduations refusé. Code :
  `ubumark/parser/figure-parser.ts`, `buildFigureFrame`, `figure-svg.ts`, `frameToTypst`.
- **Refusés avant exécution** (`REFUSED_CALLS`) : courbes et analyse (`courbe tangente derivee
integrale zeros extrema inflections asymptotes courbure cercle_osculateur axes directrice foyers
excentricite polaire`), `aire`, `aire_entre`, `lieu`, `trace`, `image`, `slider`, `secteur`,
  `couronne`, `mtexte`, `rtexte`, et les directives d'animation. Le message renvoie au bloc
  ` ```courbe ` pour les fonctions.
- `;` séparateur et virgule décimale française sont normalisés (`normalizeFigureScript`).
- Budget : taille du script, nombre d'objets (`Figure.setElementLimit`), `maxSteps`.
- PDF : `exportToTypst({ clipToViewport: true, underlay })` — traits et remplissages découpés à la
  fenêtre, noms et textes jamais coupés.

_Vérifié le 2026-12-08._
