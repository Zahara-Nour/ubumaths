# Relevé — automatismes du lycée, bloc « géométrie »

> Chantier `automatismes-lycee-geometrie` ([journal](automatismes-lycee-geometrie-progress.md)). Relevé du
> 2026-12-01 : prod en lecture seule (MCP) et exercices `1A-G01` à `1A-G03` de l'autre plateforme (les 29,
> copie locale, lus par 2 agents ; verdicts décisifs relus en prod variation par variation ; idées seulement).

## Les lignes du BO

Le bloc n'existe qu'en 2de (`2.md` l. 221 à 227) ; ni la 1re ni la Tle n'ont de bloc « Géométrie » dans leurs
automatismes.

| Ligne | Texte                                                                                                                       |
| ----- | --------------------------------------------------------------------------------------------------------------------------- |
| L1    | Sur une droite graduée, repérer ou placer un point dont l'abscisse est un nombre relatif                                    |
| L2    | Dans un repère orthogonal, lire les coordonnées d'un point, placer un point de coordonnées données                          |
| L3    | Périmètres (polygone, cercle), aires (rectangle, triangle, disque), volumes (pavé, prisme, cylindre, pyramide, cône, boule) |
| L4    | Application simple du théorème de Pythagore, du théorème de Thalès                                                          |
| L5    | Connaître et utiliser cosinus, sinus, tangente dans le triangle rectangle                                                   |

## Renvois en prod (MCP, 2026-12-01)

Dans les listes 2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP (toutes six) :

- L1 : 5-016 (lire), 5-121 (placer) · L2 : 5-047 (lire), 5-128 (placer).
- L3 : 2-401, 6-144, 6-199, 6-147 (périmètres) ; 6-152, 6-201, 5-061, 5-052 (aires) ; 5-050, 5-108, 5-053,
  4-029, 4-076, 3-021 (volumes).
- L4 : 4-034 (Pythagore), 3-060 (Thalès) · L5 : 3-023 (écrire cos, sin, tan), 3-061 (calculer).

**Aucun renvoi ne manque** pour la 2de, la 1re et la Tle générales. T_TECHNO n'a aucun de ces points : à voir
avec le bloc techno, en dernier.

Dans aucune liste, mais proches du bloc : **2-249** (lire l'abscisse d'un réel, `a692569a`, 7 var. : tiers, quarts
négatifs…) et **2-250** (placer un réel, `3b0a04c0`, 4 var.), points de 2de ; 6-148 (périmètres composés),
5-073 (parallélogramme), 3-022 (reconnaître une configuration de Thalès).

Verdicts : ✅ couvert · 🟡 variation d'un modèle publié · ❌ modèle neuf · 🚀 hors programme.

## Ligne par ligne

### L1 — droite graduée

- G01-1 (placer au millième, graduations au centième) : ✅ `3b0a04c0` v4 (2-250).
- G01-3 (lire une abscisse en tiers, quarts, cinquièmes, de −3 à 3) : 🟡 `a692569a` (2-249) a les tiers et les
  quarts négatifs ; il manque les cinquièmes et les quarts positifs. 2-249 n'est dans aucune liste.

### L2 — repère

- G01-2 (coordonnées entières) : ✅ `d4f38d30` v1 (5-047).
- G01-4 (coordonnées fractionnaires, dénominateurs différents sur les deux axes) : 🟡 `d4f38d30` (v4 entiers sur
  axes différents, v5 décimaux).

### L3 — périmètres, aires, volumes

- G02-1 (périmètre d'un quadrilatère, cm et mm mélangés, figure) : 🟡 `11bce2bf` (2-401 ; v5 mélange les unités
  pour un triangle sans figure).
- G02-2 (aire d'un rectangle reconnu par son codage, cm × mm) et G02-7 (terrain, m × cm, aire en m²) : 🟡
  `fdd849f5` (6-201) : aucune variation ne mélange les unités.
- G02-3 (rectangle reconnu par ses diagonales codées, puis aire) : 🟡 même modèle, figure à diagonales codées.
- G02-4 (périmètre exact d'un cercle, 2πr) : 🟡 `cfb4c692` (6-147) : ses 3 variations prennent π ≈ 3,14.
- G02-5 (aire exacte d'un disque d'après son diamètre) : ✅ `8db109a5` v2 (5-052).
- G02-6 (aire d'un triangle, hauteur tracée) : ✅ `72ac333e` (5-061) ; 🟡 facultatif : figure avec côté oblique en
  piège.
- G02-8 (volume exact d'un cylindre) : ✅ `47971d3d` v1 (5-053).
- G02-9 (cylindre, diamètre en dm, hauteur en cm) : 🟡 `47971d3d` (v2 donne le diamètre, en cm seulement).
- G02-10 (volume exact d'un cône) : ✅ `35002b15` v2 (4-076).
- G02-11 (cône, diamètre et hauteur dans deux unités, mm et dm compris) : 🟡 `35002b15` (v6 ne convertit que la
  hauteur).
- G02-12 (prisme à base triangle rectangle) : ✅ `9dea9199` v1 (5-108).
- G02-13 (prisme, aire de base en cm², hauteur en dm) : 🟡 `9dea9199` (v0 sans conversion).
- G02-14 (volume exact d'une boule) : ✅ `87f79961` v0, v1 (3-021).
- G02-15 (périmètre et aire d'un disque ou d'un demi-disque, valeurs approchées de πR, πR²… données, sans
  calculatrice) : 🟡 `cfb4c692` (périmètre) et `28d7ad74` (aire, 5-052) : le demi-disque et le « choisir la bonne
  valeur approchée parmi plusieurs » n'y sont pas. (`8ac28cf5`, périmètre d'une portion de disque, a le
  demi-disque mais n'est sur aucun point des listes.)

### L4 — Pythagore, Thalès

- G03-9 (hypoténuse, valeur exacte) : ✅ `22d947f4` v5 (4-034).
- G03-8 (côté de l'angle droit, valeur exacte avec √, entier écrit sans racine) : 🟡 `22d947f4` (v2 entiers, v4
  arrondi, v5 exact pour l'hypoténuse seulement).
- G03-10 (deux triangles rectangles qui partagent l'hypoténuse : deux Pythagore de suite) : 🟡 `22d947f4`, comme
  ses v6 (losange) et v7 (rectangle) qui ajoutent déjà une figure ; `ed662be1` (accolés) ne calcule que des angles.
- G03-4 (Thalès, triangles emboîtés) et G03-5 (papillon) : ✅ `f55d07b0` (v0, v1, v3, v4 ; v2, v5, v6).
- G03-6 (longueur donnée par différence : poser x, résoudre x/(x + OC) = OR/CP) et G03-7 (papillon, diagonale
  entière donnée, demi-diagonale à déduire) : 🟡 `f55d07b0` (les longueurs y sont toujours données depuis le
  sommet).

### L5 — trigonométrie

- G03-1 (sin, cos ou tan en fraction d'après les trois côtés, figure) et G03-3 (même chose, texte seul) : 🟡
  `dbd5debf` (3-023) : ses variations écrivent des quotients de segments (lettres), jamais de nombres.
- G03-2 (longueur exacte avec un angle de 30°, 45° ou 60° : 3√3…) : 57c73be1 (3-061) n'a que des arrondis ; les
  valeurs exactes de cos, sin, tan à 30°, 45°, 60° ne sont **ni au programme de 3e ni dans la ligne L5** :
  🚀 hors programme (pour les meilleurs) ou variation, à trancher.

## Constat d'ensemble

1. **Les cinq lignes sont couvertes et renvoyées partout** (2de, 1re, Tle générales) ; aucun point ⚙ ne se
   présente : les exercices d'ailleurs sont des cas en plus (unités mélangées, valeurs exactes, figures codées,
   longueur par différence).
2. Onze exercices déjà couverts, dix-sept cas en plus (variations de 12 modèles publiés), un cas hors
   programme possible (G03-2). Aucun modèle neuf indispensable.
3. Seule question de renvoi : 2-249 / 2-250 (abscisse d'un réel), hors de toutes les listes ; la ligne L1 dit
   « nombre relatif », déjà portée par 5-016 / 5-121.
