# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats contrôlés par le calcul le 2026-12-25 ; à revérifier dans
`assert_all.py` ; signaler toute erreur.

## Fiche « Ensembles de nombres · Grands classiques » → `classiques/`

Catégorie `application`. S1 « Fractions et irrationnels » (C01, C02), S2 « Des racines carrées en longueurs » (C03, C04, C05).

- **C01 « √2 n'est pas une fraction »** (A) — Contexte : la diagonale d'un carré de côté 1 mesure √2 (Pythagore) ; la calculatrice affiche 1.414213562 ; est-ce une fraction ?
  Guidée. 1) Parité : si n est impair, n = 2k + 1, n² = 2(2k² + 2k) + 1 est impair ; donc si n² est pair, n est pair (par l'absurde). 2) Supposer √2 = p/q, fraction irréductible d'entiers
  strictement positifs : p² = 2q² ; p² pair, p pair ; p = 2k ; q² = 2k², q pair ; p/q se simplifie par 2, contradiction. Conclure. 3) Conséquences, par l'absurde : 1 + √2 irrationnel ; si r est
  rationnel, r + √2 est irrationnel ((somme) − r serait rationnel). « La somme de deux irrationnels est toujours irrationnelle » : faux, (3 − √2) + √2 = 3, avec
  3 − √2 irrationnel (sinon √2 = 3 − (3 − √2) serait rationnel). 4) √3 : un entier non multiple de 3 s'écrit 3k + 1 ou 3k + 2 ; carrés 3(3k² + 2k) + 1 et 3(3k² + 4k + 1) + 1 ; donc si 3 divise n²,
  3 divise n ; même raisonnement : p² = 3q², p = 3k, q² = 3k². 5) Où la preuve échoue-t-elle pour √4 = 2 ? p² = 4q² : p² multiple de 4 n'entraîne pas p multiple de 4 (p = 2 : 4 est multiple de 4, 2 non).
  Figure d'énoncé : carré de côté 1 et sa diagonale, longueur de la diagonale non écrite ou marquée « ? ».
  Autonome : autre preuve, par le dernier chiffre. 1) Chiffres des unités possibles d'un carré : 0, 1, 4, 5, 6, 9 ; du double d'un carré : 0, 2, 8. 2) Si p² = 2q², le dernier chiffre commun est 0 : p finit par 0, et q² finit par 0 ou 5, donc
  q finit par 0 ou 5 ; p et q sont multiples de 5 ; conclure que √2 est irrationnel. 3) a, b rationnels tels que a + b√2 = 0 : montrer a = b = 0 (si b ≠ 0, √2 = −a/b). En déduire tous les rationnels
  a, b tels que a + b√2 = 5 − 3√2 : a = 5, b = −3 seulement.
- **C02 « 0,999… = 1 »** (A) — Dire dans l'énoncé ce que veut dire l'écriture : 0.999… a une infinité de 9 ; on admet qu'on peut la multiplier par 10 (décaler la virgule) et soustraire deux telles écritures.
  Guidée. 1) 1/3 = 0.333… (poser la division : le reste est toujours 1) ; multiplier par 3 : conjecture. 2) Preuve par la distance : pour n chiffres 9, 1 − 0.99…9 = 10^(−n) (vérifier n = 1, 2, 3) ;
  0.99…9 ⩽ 0.999… ⩽ 1 ; donc d = 1 − 0.999… vérifie 0 ⩽ d ⩽ 10^(−n) pour tout n ; si d > 0, une puissance 10^(−n) serait plus petite que d : contradiction ; d = 0. 3) Méthode : x = 0.2727…, 100x = 27 + x, x = 27/99 = 3/11.
  Refaire avec 0.777… = 7/9 et 0.123123… = 123/999 = 41/333. Retrouver 0.999… = 1 (10x = 9 + x). 4) y = 1.2343434… : 10y = 12.3434…, 1000y = 1234.3434…, 990y = 1222, y = 611/495 (irréductible : 611 = 13 × 47,
  495 = 3² × 5 × 11). 5) Dans l'autre sens : division de 3 par 7 : restes 3, 2, 6, 4, 5, 1, puis 3 ; 3/7 = 0.428571 428571… Expliquer pourquoi le développement d'une fraction de dénominateur 7 se répète toujours (les restes
  possibles sont 0 à 6 ; un reste nul arrête la division ; un reste déjà vu fait tout recommencer). 6) Le nombre 0.101001000100001… (un zéro de plus à chaque fois) est-il rationnel ? Admettre : tout rationnel a un développement qui finit par se
  répéter. Non : s'il se répétait avec une période de L chiffres, un groupe d'au moins 2L zéros contiendrait une période entière, faite de zéros seulement, et il n'y aurait plus de 1 ensuite. Donc irrationnel.
  Autonome : 1) deux explications différentes de 0.999… = 1. 2) 2.0454545… en fraction : 990z = 2025, z = 45/22 ; 0.24999… = 1/4 (deux écritures d'un même décimal). 3) Développement de 1/13 = 0.076923 076923… (restes 1, 10, 9, 12, 3, 4, puis 1) ; expliquer
  pourquoi, pour une fraction p/q, la période a au plus q − 1 chiffres. 4) 0.1010010001… irrationnel.
- **C03 « Pourquoi une feuille A4 mesure 21 sur 29,7 »** (A) — Format A : en coupant la feuille en deux dans la longueur, on obtient une feuille de même forme (même quotient longueur sur largeur). Feuille de longueur L et de largeur ℓ
  (`$\ell$`). 1) La moitié a pour longueur ℓ et largeur L/2 (admettre L/2 < ℓ) ; L/ℓ = ℓ/(L/2) = 2ℓ/L ; (L/ℓ)² = 2 ; L/ℓ = √2. Pourquoi aucune feuille aux dimensions entières (en mm) n'a exactement cette forme : √2 irrationnel (résultat rappelé dans l'énoncé).
  2) A0 : aire 1 m² ; ℓ²√2 = 1. Chaque découpe divise l'aire par 2 ; A4 : 1/16 m² = 625 cm² ; ℓ² = 625/√2 ≈ 441.94 ; ℓ ≈ 21.02 cm ; L = ℓ√2 ≈ 29.73 cm. Norme : 21 cm sur 29.7 cm. 3) 297/210 = 99/70 ≈ 1.41429 ; écart avec √2 inférieur à
  10^(−4) (≈ 7.2 × 10^(−5)). 4) Papier de 80 g/m² : une A4 pèse 5 g ; une lettre de 20 g avec une enveloppe de 5 g : 3 feuilles au plus. 5) Photocopieur : de A4 à A3 les longueurs sont multipliées par √2, soit 141 % ; de A4 à A5 par 1/√2 = √2/2, soit 71 %
  (l'aire double, ou est divisée par 2). 6) Pliage : replier la largeur sur la longueur donne un carré de côté ℓ ; sa diagonale (le pli) mesure ℓ√2 = L : elle se superpose à la longueur. Comparer avec le format américain Letter, 8.5 pouces sur 11 : quotient ≈ 1.29,
  et ≈ 1.55 pour la moitié (8.5/5.5) : la forme change.
  Figure d'énoncé : rectangle de rapport √2, coupé en deux par un trait pointillé, L et ℓ indiqués ; au corrigé, le carré et sa diagonale.
  Autonome : 1) trouver le quotient. 2) dimensions de A4 au mm près à partir de A0 = 1 m². 3) agrandissements A4 → A3 et A4 → A5 en pourcentage ; masse d'une A4 de 80 g/m². 4) une affiche de format B garde la même forme ; B0 a une largeur de 1 m : longueur √2 ≈ 1.414 m,
  dimensions de B4 : 25 cm sur 35.4 cm (250 × 353.6 mm ; quatre découpes divisent les longueurs par 4).
- **C04 « La spirale de Théodore »** (A) — Platon raconte que Théodore de Cyrène a étudié les racines carrées des entiers et s'est arrêté à √17. Construction : OA₁ = 1 ; triangle OA₁A₂ rectangle en A₁ avec A₁A₂ = 1 ; puis OA₂A₃ rectangle en A₂ avec A₂A₃ = 1, et ainsi de suite,
  en tournant toujours dans le même sens. 1) OA₂ = √2, OA₃ = √3, OA₄ = 2. 2) Si OA_n = √n alors OA_{n+1} = √(n + 1) : expliquer pourquoi OA_n = √n pour tout n (de proche en proche). Parmi OA₁ à OA₁₇, longueurs entières : n = 1, 4, 9, 16. 3) OA₈ = 2√2, OA₁₂ = 2√3, OA₁₈ = 3√2 : lesquelles sont des multiples entiers de OA₂ ou de
  OA₃ ? 4) Angle en O du triangle OA_nA_{n+1} : tangente = 1/√n. Premier : 45°, deuxième ≈ 35.3°, troisième 30°. Programme Python qui ajoute les angles (`from math import atan, sqrt, degrees`, `atan` expliqué : l'angle dont la tangente est donnée) avec une boucle `while total + … <= 360` : le nombre de triangles avant
  de se recouvrir est 16 (somme ≈ 351.2° ; avec le 17e ≈ 364.8°). Le dernier côté est OA₁₇ = √17 : là où Théodore s'est arrêté. Ne pas affirmer que c'est la raison historique : « une coïncidence amusante ». 5) Les spires se resserrent : (√(n+1) − √n)(√(n+1) + √n) = 1, donc √(n+1) − √n = 1/(√(n+1) + √n) ;
  montrer que l'écart est inférieur à 0.01 dès que n ⩾ 2500 (√2500 = 50 et √2501 > 50). 6) Raccourci : construire √7 en un seul triangle rectangle : hypoténuse 4, côté 3 (16 − 9 = 7) ; √13 : côtés 2 et 3.
  Figure d'énoncé : les quatre premiers triangles (O, A₁ … A₅), longueurs 1 marquées, sans les longueurs OA_n ; au corrigé, la spirale complète de 16 triangles.
  Autonome : 1) montrer OA_n = √n. 2) écrire le programme et trouver le nombre de triangles avant recouvrement. 3) à partir de quel entier n l'allongement OA_{n+1} − OA_n est-il inférieur à 0.01 ? Réponse exacte : n = 2500 (pour n ⩽ 2499, √(n+1) + √n ⩽ 50 + √2499 < 100, donc
  l'écart dépasse 0.01). 4) construire √7 puis √13 avec un seul triangle rectangle.
- **C05 « Construire √a à la règle et au compas »** (A) — a > 0. Tracer [BC] de longueur 1 + a, H sur [BC] avec BH = 1, HC = a ; le milieu I de [BC], le demi-cercle de diamètre [BC], la perpendiculaire à (BC) en H, qui coupe le demi-cercle en A. 1) Faire la construction pour a = 3 (unité 2 cm) : mesurer AH ≈ 3.5 cm, soit ≈ 1.73.
  2) Preuve : ABC rectangle en A (inscrit dans un demi-cercle) ; Pythagore dans ABH, ACH et ABC : (1 + h²) + (a² + h²) = (1 + a)², donc h² = a, h = √a. 3) Autre preuve sans l'angle droit en A : IA = (a + 1)/2, IH = |a − 1|/2 ; h² = ((a + 1)/2)² − ((a − 1)/2)² = a (si a = 1, H = I et h = IA = 1).
  4) Essayer a = 1/4 : √a = 1/2. Pourquoi la racine d'un nombre entre 0 et 1 est-elle plus grande que lui ? (a = √a × √a et √a < 1.) 5) Quarrer un rectangle : BH = p et HC = q donnent AH² = pq (même preuve) ; le carré de côté [AH] a la même aire que le rectangle de côtés p et q ; 2 sur 8 : côté 4 ; 3 sur 5 : côté √15.
  6) Construire la racine quatrième de 2 (√(√2)) : recommencer la construction avec la longueur √2 ; nombre dont la puissance 4 vaut 2 ; ≈ 1.19. Puis la longueur (1 + √5)/2 : construire √5, ajouter 1, prendre le milieu.
  Rappeler dans l'énoncé comment tracer une perpendiculaire et un milieu à la règle et au compas. Figure d'énoncé : la construction, longueurs 1 et a marquées, AH non donnée ; au corrigé, le triangle ABC et le rayon [IA]. Ne pas parler de moyenne géométrique ni comparer avec la moyenne.
  Autonome : 1) construire et prouver AH = √a. 2) carré de même aire qu'un rectangle de 2 cm sur 6 cm : côté √12 = 2√3 ≈ 3.46 cm. 3) construire (1 + √5)/2 et √(√2), expliquer. 4) À partir d'un segment de longueur 1, quelles longueurs parmi √2, 1/3 et √(1 + √3) sait-on construire ? Toutes (1/3 par le théorème de Thalès).

## Fiche « Ensembles de nombres · Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. S1 « Au-delà du programme » (P01).

- **P01 « Les fractions continues : approcher √2 »** (A) — Expliquer d'abord sur 30/13 : partie entière 2, reste 4/13, dont l'inverse est 13/4 = 3 + 1/4 ; 30/13 = 2 + 1/(3 + 1/4), noté (2 ; 3 ; 4). 1) S'entraîner : 43/19 = 2 + 1/(3 + 1/(1 + 1/4)), soit (2 ; 3 ; 1 ; 4) (43/19 = 2 + 5/19, 19/5 = 3 + 4/5, 5/4 = 1 + 1/4) ;
  recalculer (1 ; 2 ; 2) = 7/5. Pourquoi le procédé s'arrête pour toute fraction : les dénominateurs successifs sont des entiers strictement positifs de plus en plus petits. 2) (√2 − 1)(√2 + 1) = 1, donc √2 = 1 + 1/(1 + √2) ; et 1 + √2 = 2 + 1/(1 + √2) : le procédé donne 1, puis 2, 2, 2… sans fin. En déduire une preuve que √2 est irrationnel.
  3) Couper la fraction : 1, 3/2, 7/5, 17/12, 41/29, 99/70. Règle : 1 + 1/(1 + p/q) = (p + 2q)/(p + q). 4) p² − 2q² vaut −1, 1, −1, 1… : (p + 2q)² − 2(p + q)² = −(p² − 2q²) ; les fractions sont tour à tour trop petites et trop grandes. 5) Précision : |p/q − √2| = |p² − 2q²|/(q²(p/q + √2)) < 1/(2q²) (car p/q ⩾ 1, donc
  p/q + √2 > 2). 99/70 : erreur < 1/9800 ; comparer à 141/100, dont le dénominateur est plus grand et l'erreur ≈ 0.0042, contre ≈ 0.00007 ; 99/70 = 297/210, le quotient des dimensions en mm d'une feuille A4. 6) Python à compléter : fonction donnant la première fraction dont l'erreur garantie 1/(2q²) est inférieure à 10^(−6) : 1393/985
  (la précédente, 577/408, ne suffit pas : erreur ≈ 2.1 × 10^(−6)).
  Autonome : même explication sur 30/13. 1) développer √2 et prouver l'irrationalité. 2) fractions jusqu'à 99/70, et prouver l'erreur < 1/(2q²). 3) √5 : √5 = 2 + 1/(2 + √5), développement (2 ; 4 ; 4 ; 4…) ; règle (2p + 5q)/(p + 2q) ; 2, 9/4, 38/17, 161/72 ; vérifier 161² − 5 × 72² = 1. 4) Avec π ≈ 3.14159265 et la calculatrice : 3, 7, 15, 1 ; fractions
  3, 22/7, 333/106, 355/113 ; 355/113 donne π à moins de 10^(−6) (erreur ≈ 2.7 × 10^(−7)).
  Écrire les fractions étagées en `$$…$$` avec `\cfrac` ou `\dfrac` si le PDF les rend bien, sinon par étapes. Ne pas employer de crochets pour la notation.
