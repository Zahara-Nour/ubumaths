# Bibliothèque de constructions — inventaire (proposition du 2026-12-09)

`/constructions` doit devenir une **bibliothèque de constructions classiques**, de la plus simple à la
plus complexe. Cet inventaire liste ce qu'elle doit contenir. **Rien n'est écrit ni validé** : c'est
la base de la phase 0, à trier par David (garder, retirer, ajouter, ordre).

Sources : programmes du dépôt (`src/lib/server/programmes/transcriptions/`, cycles 2 à 4 et
Seconde), constructions classiques (Euclide, art du Moyen Âge, constructions célèbres) ; moteur :
`docs/systeme/geometrie/constructions.md` § 4 (chorégraphies) et `dsl-builtins.md`.

## Légende

- **Niveau** : premier niveau où la construction apparaît (programme) ; « hors prog. » = culture,
  curiosité, élèves avancés.
- **Moteur** :
  - ✅ **chorégraphie existante** : une ligne du script suffit (`mediatrice(A, B) @euclide`), registre
    `core/choreographies/registry.ts` ;
  - 🧩 **composable** : s'écrit en enchaînant des chorégraphies existantes et des tracés simples
    (segments, cercles, arcs, consignes) ;
  - 🔧 **geste manquant** : demande une chorégraphie neuve (geste d'instrument que le moteur n'anime
    pas encore). Estimation à vérifier en phase 0, pas un constat.

## A. Premiers gestes (cycle 2 – CM)

| N°  | Construction                                                       | Niveau | Instruments    | Moteur                                                                     |
| --- | ------------------------------------------------------------------ | ------ | -------------- | -------------------------------------------------------------------------- |
| A1  | Tracer un segment de longueur donnée                               | CE1    | règle graduée  | 🔧 (règle posée au 0, crayon à la graduation : proche de `milieu @mesure`) |
| A2  | Placer le milieu d'un segment (en mesurant)                        | CE2–6e | règle graduée  | ✅ `milieu @mesure`                                                        |
| A3  | Tracer un cercle de centre donné, de rayon donné                   | CE2    | compas, règle  | 🔧 (prise du rayon sur la règle)                                           |
| A4  | Tracer le cercle de centre O passant par A                         | CM1    | compas         | 🧩                                                                         |
| A5  | Tracer un angle droit / une perpendiculaire à l'équerre            | CE1–CM | équerre, règle | ✅ `perpendiculaire @equerre`                                              |
| A6  | Reporter une longueur au compas sur une demi-droite                | CM1    | compas         | 🔧 (report de longueur ; `transporte` reporte un angle)                    |
| A7  | Reporter les côtés d'un polygone bout à bout (périmètre au compas) | CM     | compas, règle  | 🔧 (suite de A6)                                                           |

## B. Figures de base (CM – 6e)

| N°  | Construction                                                          | Niveau | Instruments             | Moteur                                                                    |
| --- | --------------------------------------------------------------------- | ------ | ----------------------- | ------------------------------------------------------------------------- |
| B1  | Carré de côté donné                                                   | CM1    | règle, équerre          | 🧩 (perpendiculaires à l'équerre + reports)                               |
| B2  | Rectangle de dimensions données                                       | CM1    | règle, équerre          | 🧩                                                                        |
| B3  | Triangle rectangle (deux côtés de l'angle droit donnés)               | CM1    | règle, équerre          | 🧩                                                                        |
| B4  | Triangle connaissant ses trois longueurs                              | 6e     | règle, compas           | 🔧 (deux arcs de rayons différents ; `triangle_equilateral` = même rayon) |
| B5  | Triangle équilatéral de côté donné                                    | 6e     | compas, règle           | ✅ `triangle_equilateral @euclide` (Euclide I.1)                          |
| B6  | Triangle isocèle (base et côtés égaux donnés)                         | 6e     | compas, règle           | 🔧 (comme B4)                                                             |
| B7  | Triangle : un angle et deux côtés / un côté et deux angles            | 5e     | règle, rapporteur       | 🔧 (rapporteur pour un angle de mesure donnée, voir C1)                   |
| B8  | Losange (côté et diagonale, ou deux diagonales)                       | 6e–5e  | compas / équerre, règle | 🧩                                                                        |
| B9  | Parallélogramme par ses diagonales (milieu commun)                    | 5e     | règle graduée, compas   | 🧩 (existe dans la vitrine)                                               |
| B10 | Parallélogramme à partir de trois sommets (côtés parallèles et égaux) | 5e     | compas, règle           | ✅ `parallele @euclide` (voie parallélogramme)                            |
| B11 | Rectangle sans équerre (diagonales égales, même milieu)               | 5e     | compas, règle           | 🧩                                                                        |
| B12 | Hexagone régulier inscrit dans un cercle                              | 6e     | compas, règle           | 🧩 (six reports du rayon)                                                 |

## C. Angles

| N°  | Construction                                            | Niveau | Instruments         | Moteur                                                                        |
| --- | ------------------------------------------------------- | ------ | ------------------- | ----------------------------------------------------------------------------- |
| C1  | Angle de mesure donnée                                  | 6e     | rapporteur          | 🔧 (rapporteur à une graduation donnée ; `bissectrice @mesure` lit la moitié) |
| C2  | Bissectrice au rapporteur                               | 6e     | rapporteur          | ✅ `bissectrice @mesure`                                                      |
| C3  | Bissectrice au compas                                   | 5e     | compas, règle       | ✅ `bissectrice @euclide`                                                     |
| C4  | Reporter un angle au compas                             | 5e     | compas, règle       | ✅ `transporte @euclide` (Euclide I.23)                                       |
| C5  | Somme de deux angles, multiple d'un angle               | 6e     | compas / rapporteur | 🧩 (reports successifs, C4)                                                   |
| C6  | Angles de 60°, 30°, 90°, 45°, 120°, 15° sans rapporteur | 5e–4e  | compas, règle       | 🧩 (triangle équilatéral, bissectrices, perpendiculaire)                      |

## D. Droites remarquables, perpendiculaires, parallèles

| N°  | Construction                                                    | Niveau | Instruments       | Moteur                                     |
| --- | --------------------------------------------------------------- | ------ | ----------------- | ------------------------------------------ |
| D1  | Perpendiculaire passant par un point, à l'équerre               | CM–6e  | équerre, règle    | ✅ `perpendiculaire @equerre`              |
| D2  | Perpendiculaire passant par un point, au compas                 | 5e     | compas, règle     | ✅ `perpendiculaire @euclide` (deux voies) |
| D3  | Parallèle passant par un point, à l'équerre (glissement)        | 6e     | équerre, règle    | ✅ `parallele @equerre`                    |
| D4  | Parallèle par double perpendiculaire                            | 6e     | équerre ou compas | ✅ `parallele … @double_perpendiculaire`   |
| D5  | Médiatrice à la règle graduée et à l'équerre                    | 6e     | règle, équerre    | ✅ `mediatrice @mesure`                    |
| D6  | Médiatrice au compas                                            | 6e–5e  | compas, règle     | ✅ `mediatrice @euclide` (deux voies)      |
| D7  | Milieu d'un segment au compas (par la médiatrice)               | 5e     | compas, règle     | 🧩                                         |
| D8  | Hauteur d'un triangle (dont hauteur extérieure, triangle obtus) | 5e     | équerre ou compas | 🧩 (perpendiculaire + prolongement)        |
| D9  | Médiane d'un triangle                                           | 5e     | compas, règle     | 🧩 (milieu + segment)                      |
| D10 | Distance d'un point à une droite (pied de la perpendiculaire)   | 6e     | équerre           | 🧩                                         |

## E. Cercles et points remarquables

| N°  | Construction                                        | Niveau     | Instruments    | Moteur                                            |
| --- | --------------------------------------------------- | ---------- | -------------- | ------------------------------------------------- |
| E1  | Cercle circonscrit à un triangle                    | 5e         | compas, règle  | ✅ `cercle_circonscrit @euclide`                  |
| E2  | Retrouver le centre d'un cercle (ou d'un arc) donné | 5e–4e      | compas, règle  | 🧩 (deux médiatrices de cordes)                   |
| E3  | Cercle inscrit dans un triangle                     | 4e (anc.)  | compas, règle  | 🧩 (bissectrices + perpendiculaire pour le rayon) |
| E4  | Centre de gravité (concours des médianes)           | 4e         | compas, règle  | 🧩                                                |
| E5  | Orthocentre (concours des hauteurs)                 | 4e         | équerre/compas | 🧩                                                |
| E6  | Tangente à un cercle en un point                    | 4e         | équerre, règle | 🧩 (perpendiculaire au rayon)                     |
| E7  | Tangentes à un cercle depuis un point extérieur     | 2de        | compas, règle  | 🧩 (milieu, cercle de Thalès, intersections)      |
| E8  | Triangle rectangle inscrit dans un demi-cercle      | 4e         | compas, règle  | 🧩                                                |
| E9  | Droite d'Euler (O, G, H alignés)                    | hors prog. | compas, règle  | 🧩                                                |
| E10 | Cercle d'Euler (cercle des neuf points)             | hors prog. | compas, règle  | 🧩                                                |

## F. Transformations

| N°  | Construction                                                | Niveau | Instruments            | Moteur                                    |
| --- | ----------------------------------------------------------- | ------ | ---------------------- | ----------------------------------------- |
| F1  | Symétrique d'une figure sur quadrillage                     | CE2–CM | règle (quadrillage)    | 🔧 (fond quadrillé, comptage de carreaux) |
| F2  | Symétrique d'un point par rapport à une droite, à l'équerre | CM2–6e | équerre, règle graduée | 🧩 (perpendiculaire + report de distance) |
| F3  | Symétrique d'un point par rapport à une droite, au compas   | 6e     | compas                 | 🧩 (existe dans la vitrine)               |
| F4  | Symétrique d'une figure (segment, triangle, cercle)         | 6e     | compas, règle          | 🧩 (F3 répété)                            |
| F5  | Symétrique d'un point par rapport à un point (demi-tour)    | 5e     | règle, compas          | 🧩 (report de OA de l'autre côté)         |
| F6  | Image par une translation (parallélogramme)                 | 4e     | compas, règle          | 🧩 (B10)                                  |
| F7  | Somme de deux vecteurs (enchaînement de translations)       | 4e–2de | compas, règle          | 🧩                                        |
| F8  | Image par une rotation (centre, angle)                      | 3e     | compas, rapporteur     | 🔧 (rapporteur, C1)                       |
| F9  | Agrandissement / réduction, image par une homothétie        | 3e     | règle graduée          | 🧩                                        |

## G. Partages et longueurs construites (Thalès, racines)

| N°  | Construction                                                    | Niveau     | Instruments     | Moteur                 |
| --- | --------------------------------------------------------------- | ---------- | --------------- | ---------------------- |
| G1  | Partager un segment en n parts égales (Thalès)                  | 4e         | compas, règle   | 🧩 (existe pour n = 3) |
| G2  | Placer un point qui partage un segment dans un rapport donné    | 3e         | compas, règle   | 🧩                     |
| G3  | Quatrième proportionnelle                                       | 3e         | compas, règle   | 🧩                     |
| G4  | Segment de longueur √2, √3… (diagonale, Pythagore)              | 4e         | équerre, compas | 🧩                     |
| G5  | Spirale de Théodore (√1, √2, √3, …)                             | hors prog. | équerre, compas | 🧩                     |
| G6  | Racine carrée d'une longueur (moyenne géométrique, demi-cercle) | hors prog. | compas, règle   | 🧩                     |
| G7  | Section dorée d'un segment, rectangle d'or                      | hors prog. | compas, règle   | 🧩                     |

## H. Polygones réguliers

| N°  | Construction                                                         | Niveau     | Instruments        | Moteur                                            |
| --- | -------------------------------------------------------------------- | ---------- | ------------------ | ------------------------------------------------- |
| H1  | Carré inscrit dans un cercle (diamètres perpendiculaires)            | 5e–4e      | compas, règle      | 🧩                                                |
| H2  | Octogone régulier (bissectrices du carré inscrit)                    | 4e         | compas, règle      | 🧩                                                |
| H3  | Triangle équilatéral et dodécagone inscrits (à partir de l'hexagone) | 4e         | compas, règle      | 🧩                                                |
| H4  | Pentagone régulier à la règle et au compas                           | 3e (prog.) | compas, règle      | 🧩 (programme de construction du programme de 3e) |
| H5  | Polygone régulier à n côtés au rapporteur (angle 360°/n)             | 5e         | rapporteur, compas | 🔧 (rapporteur, C1)                               |
| H6  | Heptagone approché (construction de Dürer)                           | hors prog. | compas, règle      | 🧩                                                |

## I. Constructions d'art et curiosités

| N°  | Construction                                                        | Niveau     | Instruments     | Moteur              |
| --- | ------------------------------------------------------------------- | ---------- | --------------- | ------------------- |
| I1  | Rosace à six pétales (« fleur » au compas)                          | 6e         | compas          | 🧩 (arcs de cercle) |
| I2  | Triangle de Reuleaux                                                | 4e (prog.) | compas          | 🧩                  |
| I3  | Rosace trilobée                                                     | 4e (prog.) | compas, règle   | 🧩                  |
| I4  | Ogive (arc brisé, arc en tiers-point) de l'art gothique             | 4e (prog.) | compas, règle   | 🧩                  |
| I5  | Spirale à deux ou quatre centres (escargot), ovale à quatre centres | hors prog. | compas          | 🧩                  |
| I6  | Spirale d'or (quarts de cercle dans les carrés du rectangle d'or)   | hors prog. | compas, équerre | 🧩                  |
| I7  | Entrelacs, pavage à motifs (hexagones, triangles)                   | 5e–4e      | compas, règle   | 🧩 (long)           |

## J. Constructions rares (élèves avancés)

| N°  | Construction                                                        | Niveau     | Instruments           | Moteur                      |
| --- | ------------------------------------------------------------------- | ---------- | --------------------- | --------------------------- |
| J1  | Euclide I.2 : reporter une longueur avec un compas « qui se ferme » | hors prog. | compas, règle         | 🧩                          |
| J2  | Milieu d'un segment au compas seul (Mohr–Mascheroni)                | hors prog. | compas                | 🧩                          |
| J3  | Point de Fermat et triangles de Napoléon                            | hors prog. | compas, règle         | 🧩                          |
| J4  | Tangentes communes à deux cercles                                   | hors prog. | compas, règle         | 🧩                          |
| J5  | Arc capable (points d'où l'on voit [AB] sous un angle donné)        | hors prog. | compas, règle         | 🧩                          |
| J6  | Cercles d'Apollonius (rapport de distances donné)                   | hors prog. | compas, règle         | 🧩                          |
| J7  | Trisection de l'angle par la règle « marquée » (neusis d'Archimède) | hors prog. | règle marquée, compas | 🔧 (geste de règle marquée) |
| J8  | Pentagone régulier dans un cercle donné (construction de Ptolémée)  | hors prog. | compas, règle         | 🧩                          |

## Gestes manquants que l'inventaire fait apparaître

À verser, si David les retient, dans `docs/wip/outils-manquants.md` (liste unique des outils) :

1. **Report de longueur au compas** (A6, A7, B4, B6, F5) : prendre l'écartement d'un segment, piquer
   ailleurs, tracer l'arc. Le moteur sait faire chaque sous-étape (CM, CD) ; il manque le builtin et
   sa chorégraphie.
2. **Triangle par trois longueurs** (B4, B6) : deux arcs de rayons différents (généralisation de
   `triangle_equilateral`).
3. **Règle graduée pour une longueur donnée** (A1, A3) et **rapporteur à une graduation donnée** (C1,
   B7, F8, H5).
4. **Fond quadrillé** et comptage de carreaux (F1).
5. **Règle marquée** (J7), seulement si J7 est gardée.

## Questions pour la phase 0

1. Retirer, ajouter, réordonner des constructions ? Un « parcours » par niveau en plus de l'ordre
   simple → complexe ?
2. Une même construction en plusieurs manières (médiatrice à l'équerre **et** au compas) : une page
   par manière, ou une page avec un choix de manière ?
3. Les 8 constructions publiées aujourd'hui : réécrites dans la bibliothèque (parallélogramme,
   partage en trois, symétrie au compas, carré…), dépubliées, ou gardées à part (calcul mental,
   segment avec marque) ?
