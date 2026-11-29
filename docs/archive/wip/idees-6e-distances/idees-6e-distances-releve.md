# Relevé « Distances » de 6e (2026-11-29)

Chantier [`idees-6e-distances`](idees-6e-distances-progress.md). J'ai lu le code des 6 exercices 6G1 de l'autre
plateforme, dans la copie locale (les `Old` sont ignorés), et je les ai comparés à nos modèles de prod (MCP,
lecture seule). Points de 6e : 6-160 (distance entre deux points), 6-161 (milieu), 6-173 (construire des
triangles ; bornes : « trois longueurs (si possible) »). BO : `src/lib/server/programmes/transcriptions/cycle-3/6-espace.md`
(« Distances », « Triangles » : « l'élève remarque que la donnée de trois longueurs ne permet pas toujours de
construire un triangle »). L'inégalité triangulaire écrite comme une règle relève de la 5e.

Leur rubrique a un seul exercice sur les distances (6G1A-1). Les cinq « auto » sont des automatismes d'autres
thèmes : tracés et notations, nature d'un triangle, axes de symétrie, figures symétriques, codage. Leurs points
sont ceux du CM ou de la symétrie de 6e (rubriques 6G6 et 6G7, libres aujourd'hui).

## Nos modèles (prod, 2026-11-29)

| Point             | Modèle                                                                                               | Variations                                                                                                                                              |
| ----------------- | ---------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 6-160             | 4a86db27 Distance entre deux points                                                                  | 3 : C sur [AB] (somme) ; C hors de [AB] (triangle) ; C est-il sur [AB] (oui / non)                                                                      |
| 6-161             | 3ec74bbc Milieu d'un segment                                                                         | 3 : moitié, segment entier, I est-il le milieu                                                                                                          |
| 6-164             | 2f3da9ce Problèmes de distances à un point                                                           | 6, dont v3 : combien de points à a cm de A et à b cm de B (0, 1 ou 2, écarts fixes : a + b = n + 2, n ou n − 4)                                         |
| 6-173             | f06e45e8 Construire un triangle                                                                      | 6, dont v4 : « peut-on construire un triangle de côtés … ? », **quatre triplets écrits en dur**, oui / non ; v1 et v5 : construire avec trois longueurs |
| CM1-102 / CM2-092 | 273dce6f, 5f2c283f Nommer une figure (par ses codes, par sa définition)                              | 3 chacun : nom d'après les **codes** d'une figure, d'après une définition en mots, nombre de côtés                                                      |
| CM1-098 / CM2-088 | 6108cc4c Lire les codes ; 5834743b Codes : angles et longueurs égaux ; 464b1661 Symboles ⊥, //, ∈, ∉ | 3 chacun : lire un code ; écrire vrai avec ∈ / ∉ sur une **droite**                                                                                     |
| CE2-072 / CM1-106 | b307a9f9 Combien d'axes ; 79e8e279 Est-ce un axe ; f521ccf8 Axes des figures usuelles                | polygones seuls (carré, rectangle, losange, triangles, cerf-volant)                                                                                     |
| 6-179 / 6-180     | 9e83ea34 Le symétrique d'un point ; 59694d66 Construire le symétrique                                | définir, construire ; jamais reconnaître deux figures symétriques                                                                                       |
| CM1-105 / CM2-095 | aucun                                                                                                | —                                                                                                                                                       |

Ce qui manque en 6e et au CM : aucun modèle ne fait lire la notation **demi-droite** $[CD)$ face à $(CD)$ et
$[CD]$, ni distinguer un point de la droite d'un point du segment ; aucun ne fait trouver la nature d'un triangle
**d'après ses longueurs** (avec ou sans conversion) ; aucun ne compte les axes d'une **lettre** ou d'un
**chiffre** ; aucun ne fait reconnaître deux figures symétriques par rapport à une droite oblique ; aucun ne
fait **produire** un codage.

## Les exercices

| Id         | Ce qu'on demande (plages lues dans le code)                                                                                                                                                                                                                              | Forme chez eux                     | Nos modèles                            | Verdict                                                                                                                                   | Fiche  |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------- | -------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| 6G1A-1     | KL donné ; peut-on placer J avec KJ = a et LJ = b ? Possible : a, b de 3 à 9, KL entre max(a, b) et a + b − 2. Impossible : a, b de 2 à 7, KL = a + b + 2 à 4. KL toujours le plus grand ; jamais l'égalité. Correction : le segment et deux arcs, remarque sur la somme | QCM Oui / Non                      | f06e45e8 v4 (4 cas fixes), 2f3da9ce v3 | 🟡 valeurs tirées, plus grand côté qui n'est pas toujours KL, et une forme sans une chance sur deux                                       | F1     |
| 6G1autoA   | Quatre points sur quadrillage : tracer (AB), [AC], [CD) ; placer E = (AB) ∩ [CD) ; placer F ∈ (AB), F ∉ [AB]                                                                                                                                                             | figure interactive (outils libres) | 464b1661 (∈ / ∉ sur une droite)        | ❌ notation [CD), point de la droite hors du segment, intersection avec une demi-droite absents ; tracer une demi-droite : outil manquant | N2, O1 |
| 6G1autoB   | Nature d'un triangle d'après ses longueurs (6 à 15 cm, décimales en option) ou ses angles : quelconque, isocèle en …, équilatéral, rectangle en … ; niveau 2 : conversions mm, cm, dm (60 mm = 6 cm). Définitions de 6e affichées                                        | saisie de la nature et du sommet   | 5f2c283f, 273dce6f (d'après les codes) | 🟡 d'après les longueurs écrites, et avec conversions, absent                                                                             | F2     |
| 6G1autoC   | Combien d'axes de symétrie : panneaux, figures géométriques, Lego, lettres, chiffres (1 à 3 figures, tournées de −30° à 30°)                                                                                                                                             | saisie d'un nombre par figure      | b307a9f9, f521ccf8 (polygones)         | 🟡 lettres et chiffres absents ; panneaux et Lego : dessins trop lourds, laissés                                                          | F3     |
| 6G1autoC-1 | Deux figures et une droite (verticale, horizontale ou oblique, ±8°) : sont-elles symétriques ? Leurres : copie glissée, tournée, agrandie puis retournée                                                                                                                 | QCM Oui / Non                      | aucun                                  | ❌ reconnaître deux figures symétriques absent                                                                                            | N3     |
| 6G1autoD   | Nommer les sommets d'un polygone tracé et le coder d'après l'énoncé : triangle isocèle en A, équilatéral, rectangle en A, rectangle isocèle ; carré, rectangle, losange, trapèze rectangle                                                                               | papier seulement                   | 6108cc4c, 5834743b (lire les codes)    | ❌ produire un codage absent : outil manquant ; choisir la figure bien codée faisable                                                     | N1, O2 |

## Ce que leur format fait et pas le nôtre

- **O1** : tracer une demi-droite (et un segment) dans une même figure qu'une droite, et placer un point avec
  une condition (« sur la droite, hors du segment ») plutôt qu'une construction exacte. Notre figure à
  compléter trace `droite_par`, et `segment [AC]` seulement dans une figure composée, où la droite ne se mêle pas.
- **O2** : poser les codes (traits de longueurs égales, angle droit) et les noms des sommets sur une figure
  tracée. Nous savons lire un codage, pas le faire produire.

Panneaux de signalisation et pièces de Lego (6G1autoC) : je ne les propose pas, leurs dessins pèsent trop pour
ce qu'ils apportent face aux lettres et aux chiffres.
