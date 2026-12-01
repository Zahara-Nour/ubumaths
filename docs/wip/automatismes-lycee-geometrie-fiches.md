# Automatismes du lycée, géométrie : les fiches (phase 0)

> Copie des fiches de la page à cocher (lien dans le [journal](automatismes-lycee-geometrie-progress.md) § 4),
> générée par `questions/automatismes-lycee-geometrie-fiches.py`. Relevé :
> [automatismes-lycee-geometrie-releve.md](automatismes-lycee-geometrie-releve.md).
> Structure tranchée (§ 3) : renvois 2-249, 2-250 aux sept listes, aucun point ⚙, G03-2 hors programme.

Chaque variation : ses `testSpecs`, trois erreurs prévues par case (écriture ordinaire) et un coup de pouce.

## Modèle neuf (hors programme)

### N1 — Longueur exacte avec un angle de 30°, 45° ou 60°

- Proposé : Nouveau modèle de Seconde, hors programme, 3 variations.
- Modèle : Nouveau : « Longueur exacte avec un angle remarquable », hors programme (pour les meilleurs), rangé avec la trigonométrie de 3e · point : aucun (hors programme, S2).
- Chez eux : G03-2 : triangle rectangle, un angle de 30°, 45° ou 60° et une longueur (multiple de 6 cm) : l'autre côté en valeur exacte (6 × cos 60° = 3 ; 6 × sin 60° = 3√3), valeurs de cos, sin, tan connues de mémoire.
- Chez nous : 57c73be1 (3-061) ne donne que des arrondis au dixième, avec des angles quelconques ; aucun modèle n'utilise les valeurs exactes. Erreurs prévues : cos et sin échangés (3√3 au lieu de 3) ; rapport inversé (6 / cos 60° = 12) ; valeur approchée donnée au lieu de la valeur exacte.
- Variations :
  1. Angle de 60° ou 30°, hypoténuse donnée (multiple de 2) : le côté dont la valeur est entière (cos 60° = sin 30° = 1/2)
  2. Angle de 60° ou 30°, hypoténuse donnée : le côté qui demande √3 (a√3)
  3. Angle de 45° ou 60°, un côté de l'angle droit donné : l'autre par la tangente (a, ou a√3)
- Réponse : Case nombre exacte (racine acceptée, forme a√3 attendue).

## Variations de modèles publiés

### P1 — Abscisse en cinquièmes ; quarts positifs

- Proposé : 2 variations de a692569a.
- Modèle : a692569a Lire l'abscisse d'un point (7 var.) · point : 2-249 (inchangé ; ajouté aux sept listes, S1).
- Chez eux : G01-3 : unité partagée en 3, 4 ou 5, point entre −3 et 3 (signe tiré) : son abscisse en fraction irréductible.
- Chez nous : a692569a (2-249) : tiers de −2 à 2, quarts de −3 à 0 seulement. Erreurs prévues : dénominateur compté en traits (6 au lieu de 5) ; signe oublié à gauche de 0 ; 2/4 non simplifié.
- Variations :
  1. Unité partagée en 5, point de −3 à 3 (non entier, signe tiré)
  2. Unité partagée en 4, point de 0 à 3 (non entier)
- Réponse : Case nombre, fraction irréductible.

### P2 — Coordonnées fractionnaires, axes gradués différemment

- Proposé : 1 variation de d4f38d30.
- Modèle : d4f38d30 Lire les coordonnées d'un point (5 var.) · point : 5-047 (inchangé).
- Chez eux : G01-4 : repère de −3 à 3 ; abscisse en tiers, quarts ou cinquièmes, ordonnée avec un autre dénominateur. Piège : lire l'ordonnée avec le pas de l'abscisse.
- Chez nous : d4f38d30 (5-047) : v4 axes de pas différents mais réponses entières, v5 décimaux. Erreurs prévues : pas de l'abscisse appliqué à l'ordonnée ; coordonnées échangées ; signe perdu.
- Variations :
  1. Abscisse en tiers, quarts ou cinquièmes, ordonnée avec un autre de ces dénominateurs, de −3 à 3
- Réponse : Deux cases nombre, fractions irréductibles.

### P3 — Périmètre d'un quadrilatère, cm et mm

- Proposé : 1 variation de 11bce2bf.
- Modèle : 11bce2bf Périmètre d'un polygone (5 var.) · point : 2-401 (inchangé).
- Chez eux : G02-1 : quadrilatère à main levée, deux côtés en cm (2 à 9), deux en mm (20 à 90) : périmètre en cm.
- Chez nous : 11bce2bf (2-401) : v5 mélange les unités pour un triangle sans figure ; v2 est un quadrilatère figuré tout en cm. Erreurs prévues : somme sans conversion ; mm divisés par 100 ; réponse en mm.
- Variations :
  1. Quadrilatère figuré (non à l'échelle), deux côtés en cm, deux en mm : périmètre en cm
- Réponse : Case nombre (en cm, comme v5).

### P4 — Aire d'un rectangle : unités mélangées, rectangle reconnu par le codage

- Proposé : 3 variations de fdd849f5.
- Modèle : fdd849f5 Calcul de l'aire d'un rectangle (9 var.) · point : 6-201 (inchangé).
- Chez eux : G02-2 : quadrilatère codé (angle droit, côtés opposés égaux), longueur en cm, largeur en mm : aire en cm². G02-3 : même chose, rectangle reconnu par ses diagonales codées (même milieu, même longueur). G02-7 : terrain de 3 à 12 m sur 200 à 900 cm : aire en m².
- Chez nous : fdd849f5 (6-201) : 9 variations, une seule unité à chaque fois. Erreurs prévues : produit sans conversion ; conversion par 10 au lieu de 100 (m et cm) ; périmètre donné pour l'aire.
- Variations :
  1. Quadrilatère codé (angle droit, côtés opposés égaux), longueur en cm, largeur en mm : aire en cm²
  2. Quadrilatère dont les diagonales codées ont même milieu et même longueur, deux côtés donnés (cm et mm) : aire en cm²
  3. Terrain rectangulaire, longueur en m, largeur en cm (multiple de 100) : aire en m²
- Réponse : Case nombre (unité dans l'énoncé).

### P5 — Périmètre exact d'un cercle ; demi-disque avec des valeurs approchées

- Proposé : 2 variations de cfb4c692.
- Modèle : cfb4c692 Calculer le périmètre d'un disque (3 var.) · point : 6-147 (inchangé).
- Chez eux : G02-4 : rayon ou diamètre codé : périmètre exact (2πr = 8π cm). G02-15 : demi-disque, l'énoncé donne des valeurs approchées (π × 5 ≈ 15,71 ; π × 10 ≈ 31,42 ; π × 25 ≈ 78,54…), dont deux seulement servent : périmètre au dixième, sans calculatrice.
- Chez nous : cfb4c692 (6-147) : 3 variations, toutes avec π ≈ 3,14 ; jamais la valeur exacte, jamais le demi-disque. Erreurs prévues : diamètre pris pour le rayon (16π au lieu de 8π) ; πr² donné ; pour le demi-disque, le diamètre oublié (πR seul).
- Variations :
  1. Rayon ou diamètre donné (tiré), figure : périmètre exact, en fonction de π
  2. Demi-disque de rayon R, valeurs approchées de πR, πD, πR², πR/2 données : périmètre (πR + D) au dixième
- Réponse : v1 : case nombre exacte (kπ) ; v2 : case nombre au dixième.

### P6 — Aire d'un disque ou d'un demi-disque avec des valeurs approchées données

- Proposé : 2 variations de 28d7ad74.
- Modèle : 28d7ad74 Aire d'un disque avec π ≈ 3,14 (2 var.) · point : 5-052 (inchangé).
- Chez eux : G02-15 : disque ou demi-disque, valeurs approchées de πR, πR², πD² données (deux pièges) : aire au dixième, sans calculatrice.
- Chez nous : 28d7ad74 (5-052) : π ≈ 3,14, disque entier seulement. Erreurs prévues : πD² choisi au lieu de πR² ; aire du demi-disque non divisée par 2 ; πR (périmètre) pris pour l'aire.
- Variations :
  1. Disque de rayon ou de diamètre donné, valeurs approchées de πR, πR², πD² : aire au dixième
  2. Demi-disque, mêmes valeurs données : aire (πR²/2) au dixième
- Réponse : Case nombre au dixième.

### P7 — Volume d'un cylindre, diamètre en dm et hauteur en cm

- Proposé : 1 variation de 47971d3d.
- Modèle : 47971d3d Volume d'un cylindre : valeur exacte (2 var.) · point : 5-053 (inchangé).
- Chez eux : G02-9 : diamètre de 2 à 6 dm, hauteur de 20 à 80 cm : volume exact en cm³.
- Chez nous : 47971d3d (5-053) : v2 donne le diamètre, en cm seulement. Erreurs prévues : diamètre pris pour le rayon ; dm non convertis ; 2πrh au lieu de πr²h.
- Variations :
  1. Diamètre en dm, hauteur en cm (multiple de 10) : volume exact en cm³
- Réponse : Case nombre exacte (kπ).

### P8 — Volume d'un cône, deux unités différentes

- Proposé : 1 variation de 35002b15.
- Modèle : 35002b15 Volume d'un cône (6 var.) · point : 4-076 (inchangé).
- Chez eux : G02-11 : diamètre et hauteur dans deux unités (cm et dm, cm et mm, dm et mm) : volume exact en cm³.
- Chez nous : 35002b15 (4-076) : v6 ne convertit que la hauteur (dm vers cm), v4 donne le diamètre en cm. Erreurs prévues : unité non convertie ; diamètre pris pour le rayon ; /3 oublié.
- Variations :
  1. Diamètre et hauteur dans deux unités tirées parmi mm, cm, dm : volume exact en cm³
- Réponse : Case nombre exacte (kπ, fraction acceptée).

### P9 — Volume d'un prisme, hauteur en dm

- Proposé : 1 variation de 9dea9199.
- Modèle : 9dea9199 Volume d'un prisme droit (2 var.) · point : 5-108 (inchangé).
- Chez eux : G02-13 : prisme à base quelconque (pentagone), aire de base de 30 à 90 cm², hauteur de 2 à 6 dm : volume en cm³.
- Chez nous : 9dea9199 (5-108) : v0 aire de base en cm² et hauteur en cm, sans conversion. Erreurs prévues : dm non convertis ; volume divisé par 3 (pyramide) ; conversion par 100.
- Variations :
  1. Aire de base en cm², hauteur en dm : volume en cm³
- Réponse : Case nombre (en cm³).

### P10 — Pythagore : côté de l'angle droit exact ; deux triangles et une hypoténuse commune

- Proposé : 2 variations de 22d947f4.
- Modèle : 22d947f4 Calculer une longueur avec Pythagore (9 var.) · point : 4-034 (inchangé).
- Chez eux : G03-8 : hypoténuse et un côté donnés (2 à 10 cm) : l'autre côté en valeur exacte (√ ; entier écrit sans racine). G03-10 : ABC rectangle en B, AFC rectangle en F, AC commune ; AB, BC, AF donnés : FC exact.
- Chez nous : 22d947f4 (4-034) : valeur exacte pour l'hypoténuse seulement (v5) ; v6 (losange) et v7 (rectangle) n'ont qu'un triangle ; ed662be1 (accolés) ne calcule que des angles. Erreurs prévues : carrés additionnés au lieu de soustraits ; √64 laissé ; AC donné pour FC.
- Variations :
  1. Hypoténuse et un côté de l'angle droit (entiers de 2 à 10) : l'autre côté, valeur exacte (entier si carré parfait)
  2. Deux triangles rectangles qui partagent l'hypoténuse, figure : la longueur cherchée en deux Pythagore, valeur exacte
- Réponse : Case nombre exacte (racine acceptée, √n simplifiée si entier).

### P11 — Thalès : longueur donnée par différence ; papillon avec la diagonale entière

- Proposé : 2 variations de f55d07b0.
- Modèle : f55d07b0 Calculer une longueur avec Thalès (7 var.) · point : 3-060 (inchangé).
- Chez eux : G03-6 : (OR) // (CP), on donne OR, CP et OC (et non ZC) : ZO = ? (poser x, x / (x + OC) = OR / CP). G03-7 : papillon, une diagonale entière et une moitié données : la demi-diagonale manquante par différence, puis le côté parallèle.
- Chez nous : f55d07b0 (3-060) : longueurs toujours données depuis le sommet (v4 additionne AM + MB, jamais d'équation) ; en papillon (v2, v5, v6), les demi-diagonales sont données. Erreurs prévues : OC pris pour ZC ; rapport inversé ; diagonale entière prise pour la moitié.
- Variations :
  1. Triangles emboîtés, longueur donnée entre les deux parallèles : la longueur depuis le sommet (solution entière de 2 à 6)
  2. Papillon, diagonale entière et une moitié données : le côté parallèle cherché
- Réponse : Case nombre (décimal ou fraction).

### P12 — Cosinus, sinus, tangente en fraction d'après les mesures

- Proposé : 2 variations de dbd5debf.
- Modèle : dbd5debf Écrire cos, sin ou tan d'un angle (6 var.) · point : 3-023 (inchangé).
- Chez eux : G03-1 : triangle rectangle figuré, trois côtés mesurés (triplets 3-4-5, 5-12-13, 8-15-17…) : sin, cos ou tan de l'angle marqué en fraction. G03-3 : même chose, texte seul.
- Chez nous : dbd5debf (3-023) : 6 variations, toujours un quotient de segments écrit en lettres (AB/BC), jamais de nombres. Erreurs prévues : fraction inversée ; côté adjacent et côté opposé échangés ; hypoténuse au numérateur.
- Variations :
  1. Figure, trois longueurs entières (triplets) : cos, sin ou tan de l'angle marqué
  2. Texte seul (« ABC rectangle en A, AB = 5, AC = 12, BC = 13 ») : sin, cos ou tan d'un angle nommé
- Réponse : Case nombre, fraction irréductible.

## Idées laissées

### R — Déjà couvert, ou hors du bloc

- Proposé : Rien.
- Modèle : — · point : —.
- Chez eux : G01-1 : 3b0a04c0 v4 (2-250). G01-2 : d4f38d30 v1. G02-5 : 8db109a5 v2. G02-6 : 72ac333e. G02-8 : 47971d3d v1. G02-10 : 35002b15 v2. G02-12 : 9dea9199 v1. G02-14 : 87f79961 v0, v1. G03-4, G03-5 : f55d07b0. G03-9 : 22d947f4 v5.
- Chez nous : T_TECHNO n'a aucun point du bloc : à voir avec le bloc techno, en dernier. G03-5 : la longueur inutile donnée en plus n'est pas reprise (détail).
- Réponse : —.
