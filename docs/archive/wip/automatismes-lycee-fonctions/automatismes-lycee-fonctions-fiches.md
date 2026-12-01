# Automatismes du lycée, fonctions et représentations : les fiches (phase 0)

> Copie des fiches de la page à cocher (lien dans le [journal](automatismes-lycee-fonctions-progress.md) § 4),
> générée par `questions/automatismes-lycee-fonctions-fiches.py`. Relevé :
> [automatismes-lycee-fonctions-releve.md](automatismes-lycee-fonctions-releve.md).
> Structure tranchée (§ 3) : renvois 2-338, 2-453, 2-350, 2-473, 2-439, 2-442 aux six listes de 1re et Tle, aucun
> point ⚙.

Chaque variation : ses `testSpecs`, trois erreurs prévues par case (écriture ordinaire) et un coup de pouce.

## Modèles neufs

### N1 — Au-dessus, sur ou en dessous d'une courbe

- Proposé : Nouveau modèle de Seconde, 3 variations.
- Modèle : Nouveau : « Point au-dessus, sur ou en dessous d'une courbe », niveau suivant du nœud · point : 2-331 Exploiter l'équation y = f(x) d'une courbe : appartenance.
- Chez eux : F02-17 : une droite tracée dans une fenêtre de −5 à 5, et le point M(60 ; 118) : au-dessus, sur ou en dessous ? F02-18 : même question, la courbe donnée par son expression (x² − 3, 4/x).
- Chez nous : bcfbf5f8 (2-331) ne dit que « sur ou pas sur » ; aucun modèle ne fait comparer l'ordonnée du point à f(x). Erreurs prévues : réponse lue sur le dessin alors que le point est hors cadre ; x comparé à f(x) au lieu de y ; f(x) mal calculé pour x négatif.
- Variations :
  1. Droite y = mx + p tracée (m de −3 à 3, non nul ; p de −4 à 4), point d'abscisse 20 à 100 (signe tiré) et d'ordonnée f(x) − 1, f(x) ou f(x) + 1 : au-dessus, sur, en dessous
  2. Même chose, droite donnée par son équation seule (m décimal ou fractionnaire simple)
  3. Courbe y = ax² + c ou y = a/x + c donnée par son expression, point (x ; y), x entier ou demi-entier
- Réponse : Case choix (trois propositions, ordre fixe).

### N2 — Reconnaître la famille d'une courbe

- Proposé : Nouveau modèle de Seconde, 2 variations.
- Modèle : Nouveau : « Reconnaître la famille d'une courbe », niveau suivant du nœud · point : 2-327 Courbe représentative (le plus général ; 2-334 carré et 2-335 inverse n'en couvrent chacun qu'une famille, et un modèle porte un seul point par programme).
- Chez eux : F03-5 : une courbe tracée (droite, parabole, hyperbole, cubique) : choisir son expression parmi quatre.
- Chez nous : 0612be84 (3e) fait reconnaître une droite par l'origine ; aucun modèle ne fait reconnaître l'allure des courbes des fonctions de référence. Erreurs prévues : hyperbole prise pour une parabole ; cubique prise pour une parabole ; droite décroissante prise pour 1/x.
- Variations :
  1. Une courbe tracée (ax + b, a(x − h)² + k, a/x, ax³, placées dans la fenêtre) : son expression parmi quatre, une de chaque famille
  2. Une expression donnée : sa courbe parmi quatre tracés
- Réponse : Case choix (v2 : quatre courbes).

### N3 — Signes de m et p sur une droite sans graduation

- Proposé : Nouveau modèle de Seconde, 3 variations.
- Modèle : Nouveau : « Signes de m et p lus sur une droite », niveau suivant du nœud · point : 2-348 Variations d'une fonction affine selon le signe du coefficient directeur.
- Chez eux : F07-2 : quatre droites sans graduation : laquelle a m < 0 et p > 0 ? F07-6 : une droite sans graduation, son équation parmi quatre (y = 2x − 3, y = −2x + 3, y = 2x + 3, y = −2x − 3 ; p = 0 compris).
- Chez nous : f381c646 et f5585668 lisent des valeurs sur un repère gradué ; 7c0ee046 et 6670b161 relient m au sens de variation. Aucun ne fait lire les seuls signes. Erreurs prévues : signe de p lu là où la droite coupe l'axe des abscisses ; m pris positif pour une droite qui descend ; p = 0 oublié.
- Variations :
  1. Une droite sans graduation : ses signes de m et p parmi quatre (p = 0 une fois sur cinq)
  2. Signes de m et p donnés : la droite parmi quatre tracés
  3. Une droite sans graduation : son équation parmi quatre (mêmes nombres, signes changés)
- Réponse : Case choix (v2 : quatre courbes).

## Variations de modèles publiés

### P1 — Images sur une courbe quelconque, phrase juste, deux images combinées

- Proposé : 3 variations de cc88ebd3.
- Modèle : cc88ebd3 Déterminer graphiquement des images (2 var.) · point : 2-491 (inchangé).
- Chez eux : F01-1 : image lue sur une courbe quelconque. F01-3 : la phrase juste (« 2 est l'image de −1 », « −1 est un antécédent de 2 »…). F01-4 : f(1) + f(3), f(1) × f(3) lus sur la courbe.
- Chez nous : cc88ebd3 (2-491) ne trace que des paraboles et demande une seule image ; 6897aa8b fait la phrase juste à partir de « f(a) = b » écrit (3e). Erreurs prévues : antécédent donné pour l'image ; valeur lue sur le mauvais axe ; signe d'une image négative perdu dans le calcul.
- Variations :
  1. Courbe quelconque (cubique passant par des points entiers) : image d'un entier
  2. Un point A marqué sur la courbe : la phrase juste parmi quatre (image et antécédent échangés)
  3. f(a) + f(b), f(a) − f(b) ou f(a) × f(b), images lues sur la courbe
- Réponse : v1, v3 : case nombre ; v2 : case choix.

### P2 — Deux images par une formule affine ; b inconnu

- Proposé : 2 variations de 15ddcc75.
- Modèle : 15ddcc75 Déterminer une image par une fonction affine (4 var.) · point : 3-066 (inchangé).
- Chez eux : F02-6 : f(1) + f(−2) pour f(x) = 3x − 4. F02-10, F02-11 : f(x) = 2x + b passe par A(1 ; 5) : ordonnée du point d'abscisse 4.
- Chez nous : 15ddcc75 (3-066) calcule une seule image, b connu. Erreurs prévues : f(1 + (−2)) au lieu de f(1) + f(−2) ; b oublié ; b trouvé avec le mauvais signe.
- Variations :
  1. f(x) = ax + b : f(c) + f(d), f(c) − f(d) ou 2f(c)
  2. f(x) = ax + b, b inconnu, f(c) = y donné : f(d)
- Réponse : Case nombre.

### P3 — Droite et axe des abscisses ; abscisse fractionnaire sur un trinôme

- Proposé : 2 variations de ddc60d24.
- Modèle : ddc60d24 Coordonnées d'un point de la courbe (5 var.) · point : 2-447 (inchangé).
- Chez eux : F02-9 : point d'intersection de la droite y = −2x + 6 avec l'axe des abscisses. F02-5 : ordonnée du point d'abscisse −5/4 sur y = 2x² + 5x + 8.
- Chez nous : ddc60d24 (2-447) v1 calcule l'abscisse d'un point d'ordonnée donnée, jamais 0, jamais en coordonnées ; v3 a déjà une abscisse fractionnaire, mais sur a/x + b. Erreurs prévues : (0 ; 6) donné (axe des ordonnées) ; p/m au lieu de −p/m ; (−5/4)² négatif.
- Variations :
  1. y = mx + p : coordonnées du point où la droite coupe l'axe des abscisses (abscisse entière ou demi-entière)
  2. f(x) = ax² + bx + c, abscisse p/q (q = 2 ou 4, signe tiré) : ordonnée du point
- Réponse : v1 : deux cases (coordonnées) ; v2 : case nombre, fraction acceptée.

### P4 — Affine ou pas, après un développement ou avec une racine

- Proposé : 3 variations de 0d43f797.
- Modèle : 0d43f797 Reconnaître une fonction affine (9 var.) · point : 3-044 (inchangé).
- Chez eux : F03-1, F03-2, F03-9 : (x + 2)² − x² (affine), √3·x + 1 (affine), (2x + 1)/x (pas affine).
- Chez nous : 0d43f797 (3-044) a neuf écritures, toutes déjà réduites. Erreurs prévues : x² vu sans développer ; √3·x + 1 jugée non affine ; (2x + 1)/x jugée affine.
- Variations :
  1. f(x) = (x + a)² − x² ou (x + a)(x − a) − x² : affine après développement
  2. f(x) = √a·x + b ou x/√a : affine, coefficient irrationnel
  3. f(x) = (ax + b)/x : pas affine
- Réponse : Case choix oui / non (comme les neuf autres).

### P5 — Constante, linéaire ou affine parmi quatre tracés

- Proposé : 1 variation de 0612be84.
- Modèle : 0612be84 Reconnaître une fonction linéaire (3 var.) · point : 3-041 (inchangé).
- Chez eux : F03-7 : quatre tracés (droite oblique, horizontale, par l'origine, parabole) : lequel représente une fonction constante, linéaire, affine ?
- Chez nous : 0612be84 (3-041) v2 fait choisir la droite linéaire parmi des tracés ; jamais la constante. Erreurs prévues : droite horizontale jugée non affine ; droite par l'origine jugée constante.
- Variations :
  1. Quatre tracés : lequel représente une fonction constante (ou : affine non linéaire)
- Réponse : Case choix (quatre courbes).

### P6 — Expression d'une fonction affine par deux images

- Proposé : 1 variation de 6e074f0e.
- Modèle : 6e074f0e Équation d'une droite passant par deux points (4 var.) · point : 2-314 (inchangé).
- Chez eux : F03-6 : f affine passe par A(2 ; 5) et B(6 ; −3) : f(x) = ? F08-3 : « f(2) = 5 et f(6) = −3 ».
- Chez nous : 6e074f0e (2-314) demande une équation de droite (AB), jamais f(x). Erreurs prévues : Δx/Δy ; f(2) pris pour l'ordonnée à l'origine ; signe de m.
- Variations :
  1. f affine, f(a) = b et f(c) = d (pente entière) : expression de f(x)
- Réponse : Case expression, forme réduite exigée.

### P7 — f(x) < g(x) avec une cubique

- Proposé : 1 variation de 7efd2e76.
- Modèle : 7efd2e76 Résoudre graphiquement une inéquation f(x) < g(x) (3 var.) · point : 2-453 (inchangé).
- Chez eux : F04-5, F04-6 : une cubique et une droite qui se coupent trois fois ; solutions en réunion de deux intervalles.
- Chez nous : 7efd2e76 (2-453) : parabole et droite (deux sens), deux droites ; jamais trois intersections. Erreurs prévues : un des deux intervalles oublié ; bornes incluses ou exclues à tort ; intersection avec l'axe des abscisses prise pour celle des courbes.
- Variations :
  1. Cubique et droite, trois intersections entières : f(x) < g(x), ⩽, > ou ⩾
- Réponse : Case ensemble (intervalles, réunion).

### P8 — Signe d'un produit, facteurs lus sur deux droites

- Proposé : 1 variation de f0163416.
- Modèle : f0163416 Tableau de signes d'un produit (6 var.) · point : 2-330 (inchangé).
- Chez eux : F05-1 : deux droites tracées représentent g et h : tableau de signes de g(x) × h(x). F02-8 : x·f(x) > 0 lu sur la courbe.
- Chez nous : f0163416 (2-330) part toujours des expressions. Erreurs prévues : racine lue sur l'axe des ordonnées ; signe d'un facteur inversé ; racines dans le mauvais ordre.
- Variations :
  1. Deux droites tracées (racines entières distinctes) : compléter le tableau de signes de g(x) × h(x)
- Réponse : Tableau de signes à compléter (comme v1).

### P9 — Tableau de variations d'une cubique : la courbe

- Proposé : 1 variation de 3810a06c.
- Modèle : 3810a06c Relier courbe et tableau de variations (2 var.) · point : 2-349 (inchangé).
- Chez eux : F05-4 : un tableau de variations donné, choisir la courbe parmi quatre (cubique comprise).
- Chez nous : 3810a06c (2-349) ne trace que des paraboles. Erreurs prévues : sens d'une variation lu à l'envers ; extremums aux bonnes abscisses mais mauvaises valeurs.
- Variations :
  1. Tableau à deux extremums : la courbe parmi quatre cubiques
- Réponse : Case choix (quatre courbes).

### P10 — Tableau de signes d'une droite lu sur le graphique

- Proposé : 1 variation de 5397c20f.
- Modèle : 5397c20f Dresser le tableau de signes d'une fonction lu sur sa courbe (2 var.) · point : 1SPE-432 (inchangé).
- Chez eux : F05-5 : signe d'une fonction affine lu sur sa droite, en tableau.
- Chez nous : 5397c20f (1SPE-432) : cubique (v0), parabole (v1) ; pas de droite. Erreurs prévues : signe de m pris pour le signe de f ; racine lue sur l'axe des ordonnées.
- Variations :
  1. Droite tracée (racine entière, pente tirée) : tableau de signes
- Réponse : Tableau de signes à compléter.

### P11 — Tracer y = mx et y = p

- Proposé : 2 variations de 8d4bd94d.
- Modèle : 8d4bd94d Tracer une droite donnée par son équation réduite (2 var.) · point : 2-316 (inchangé).
- Chez eux : F06-1 : tracer y = mx + p, y compris p = 0 et la droite horizontale.
- Chez nous : 8d4bd94d (2-316) tire m et p non nuls. Erreurs prévues : y = 3 tracée verticale ; y = 2x tracée par (0 ; 2).
- Variations :
  1. y = mx (m de −3 à 3, non nul)
  2. y = p (p de −4 à 4)
- Réponse : Tracé (deux points placés).

### P12 — Pente d'une droite horizontale

- Proposé : 1 variation de f381c646.
- Modèle : f381c646 Lire la pente d'une droite sur un graphique (3 var.) · point : 2-315 (inchangé).
- Chez eux : F07-3 : lire m sur un graphique, droite horizontale comprise.
- Chez nous : f381c646 (2-315) tire m non nul. Erreurs prévues : « pas de pente » ; m = p.
- Variations :
  1. Droite horizontale y = p : sa pente
- Réponse : Case nombre.

### P13 — Droite horizontale ; ordonnée hors du cadre

- Proposé : 2 variations de f5585668.
- Modèle : f5585668 Lire l'équation réduite d'une droite sur un graphique (3 var.) · point : 2-314 (inchangé).
- Chez eux : F07-4 : équation réduite lue, droite horizontale comprise. F02-16 : droite tracée, ordonnée du point d'abscisse 50 (hors du dessin).
- Chez nous : f5585668 (2-314) : pentes entières, fractionnaires, droite verticale (v2) ; pas d'horizontale, rien hors du cadre. Erreurs prévues : x = p pour une horizontale ; ordonnée estimée sur le dessin ; m × 50 sans p.
- Variations :
  1. Droite horizontale : son équation réduite
  2. Droite tracée : son équation, puis l'ordonnée du point d'abscisse 50 à 100 (signe tiré)
- Réponse : v1 : case équation ; v2 : case équation et case nombre.

### P14 — Pente nulle, grandes coordonnées, énoncé par les images

- Proposé : 2 variations de 7d6cf480.
- Modèle : 7d6cf480 Pente d'une droite passant par deux points (3 var.) · point : 1SPE-434, 2-313 (inchangés).
- Chez eux : F08-2 : m par deux points, m = 0 compris, coordonnées jusqu'à ±10, fraction à simplifier. F08-3 : « f(2) = 5 et f(6) = −3 » : coefficient directeur.
- Chez nous : 7d6cf480 (1SPE-434, 2-313) : coordonnées de −5 à 5, yA ≠ yB. Erreurs prévues : Δx/Δy ; « pas de pente » pour m = 0 ; fraction non simplifiée.
- Variations :
  1. A et B de même ordonnée, ou coordonnées de −10 à 10, pente fractionnaire à simplifier
  2. f affine, f(a) = b et f(c) = d : son coefficient directeur
- Réponse : Case nombre, fraction irréductible acceptée.

## Idées laissées

### R — Déjà couvert, ou hors du bloc

- Proposé : Rien.
- Modèle : — · point : —.
- Chez eux : F01-2, F04-1, F04-2, F04-4 : 17809937 (deux, trois, un ou aucun antécédent, k au sommet, nombre de solutions). F02-1 à F02-4, F02-21 : 15ddcc75, 7c7b7593, ddc60d24 v0 (abscisses négatives). F02-7 : 2a98fb0b (2-280). F02-15 : 718b7183. F02-19 : 1b1a6d7b. F02-20 : bcfbf5f8 v3, ddc60d24 v3. F03-3, F03-4, F03-10 : f381c646 v2 (relier droites et équations). F03-8, F06-2 : 8d4bd94d, dc5d7cb6, 1354f768. F04-3 : 39154ac5 et 17809937. F05-2, F05-3, F05-6 : 5397c20f, 7f82d15a (v1 à compléter). F07-1 : 9414e0a3. F08-1 : 15ddcc75.
- Chez nous : F02-12 à F02-14 (lire l'expression d'une parabole) : second degré de 1re spé, hors des lignes du bloc. F07-5 (forme cartésienne) : hors du bloc.
- Réponse : —.
