# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats vérifiés par sympy le 2026-12-24 ; signaler toute erreur.

## Fiche « Second degré · Grands classiques » → `classiques/` — catégorie `application`

### S1 « Des problèmes venus de loin »

- **C03 « Deux nombres de somme et de produit donnés »** (A) — Contexte : problèmes de champs rectangulaires des tablettes
  de Babylone, il y a environ 4 000 ans. (1) Champ de demi-périmètre 14 et d'aire 48. Méthode babylonienne guidée : écrire
  les côtés 7 + d et 7 − d ; produit 49 − d² = 48, d = 1 ; côtés 8 et 6. (2) Cas général : x et y de somme s et de
  produit p sont les solutions de t² − st + p = 0 (démontrer les deux sens : (t − x)(t − y) = t² − st + p ; et si
  l'équation a pour solutions t₁ et t₂, éventuellement égales, leur somme est s et leur produit p). Existence de deux réels
  si et seulement si s² ≥ 4p. (3) Rectangle de périmètre 34 et de diagonale 13 : s = 17, x² + y² = 169, donc
  p = (289 − 169)/2 = 60 ; côtés 12 et 5. (4) Aucun couple de réels de somme 10 et de produit 40 (Δ = −60). (5) À
  périmètre fixé (somme s fixée), p ≤ s²/4 : aire maximale pour le carré.
- **C02 « Al-Khwârizmî complète le carré »** — Savant du IXe siècle à Bagdad. Équation x² + 10x = 39. Figure : carré de
  côté x et deux rectangles x × 5, le coin manquant en pointillés, longueurs x et 5 notées (sans donner l'aire du coin).
  (1) Aire de la figure = 39 ; aire du coin 25 ; grand carré (x + 5)² = 64 ; x = 3. Il ne considérait que les solutions
  positives ; retrouver aussi −13 par le calcul. (2) Même méthode pour x² + 6x = 55 : x = 5 (l'autre : −11).
  (3) Cas général x² + bx = c, b > 0, c > 0 : (x + b/2)² = c + b²/4, une seule solution positive √(c + b²/4) − b/2 ; vérifier
  que c'est (−b + √Δ)/2, où Δ = b² + 4c est le discriminant de x² + bx − c. (4) Un autre type : x² + 21 = 10x, forme
  canonique (x − 5)² = 4 : deux solutions positives, 3 et 7.
- **C04 « L'essaim d'abeilles de Bhaskara »** — Mathématicien indien du XIIe siècle. D'un essaim, la racine carrée de la
  moitié des abeilles va vers un jasmin, les 8/9 de l'essaim restent en arrière, et 2 abeilles tournent autour d'un
  lotus. n le nombre d'abeilles : √(n/2) + (8/9)n + 2 = n. (1) Poser x = √(n/2), soit n = 2x² : 2x² − 9x − 18 = 0, Δ = 225, x = 6
  ou −3/2 ; x ≥ 0 donc n = 72 ; vérifier 6 + 64 + 2 = 72. (2) Autre méthode : √(n/2) = n/9 − 2, élever au carré :
  2n² − 153n + 648 = 0, Δ = 18 225 = 135², n = 72 ou 9/2. Pourquoi 9/2 ne convient pas (n/9 − 2 = −3/2 < 0) : élever au carré peut
  ajouter des solutions. (3) Autre problème de Bhaskara : le carré du huitième d'une troupe de singes joue dans la
  forêt, les 12 autres sont sur une colline. (n/8)² + 12 = n, n² − 64n + 768 = 0, Δ = 1 024 = 32², n = 16 ou 48 ;
  les deux conviennent (4 + 12 ; 36 + 12).
- **C01 « Le rectangle d'or »** (A) — Rectangle de longueur x > 1 et de largeur 1 ; on retire un carré de côté 1 ; il est « d'or »
  si le rectangle restant a la même forme (même rapport longueur/largeur). Figure : le rectangle et le carré, sans valeur de x.
  (1) x/1 = 1/(x − 1), x² − x − 1 = 0, φ = (1 + √5)/2 ≈ 1.618 (l'autre solution est négative). Dire pourquoi le petit côté du
  reste est x − 1 : ce suppose x < 2, vérifié à la fin. (2) Sans calculatrice : φ² = φ + 1, 1/φ = φ − 1, φ³ = 2φ + 1,
  φ⁴ = 3φ + 2. (3) Construction : carré ABCD de côté 1, M milieu de [AB], cercle de centre M passant par C, qui coupe la
  demi-droite [MB) en E : MC = √5/2, AE = φ (figure au corrigé, ou à l'énoncé sans valeur). (4) Une feuille A4 n'est pas un
  rectangle d'or : pliée en deux dans la longueur elle garde sa forme, x/1 = 1/(x/2), x² = 2, x = √2 ≈ 1.414.

### S2 « Se ramener au second degré »

- **C05 « Une équation bicarrée »** — (1) x⁴ − 13x² + 36 = 0, X = x² : X = 4 ou 9 ; solutions −3, −2, 2, 3. (2) x⁴ − x² − 12 = 0 :
  X = 4 ou −3 ; solutions −2 et 2. x⁴ + 5x² + 4 = 0 : X = −1 ou −4 ; aucune solution réelle. x⁴ − 4x² = 0 : −2, 0, 2.
  (3) Donner, selon les solutions X, le nombre de solutions de l'équation en x ; combien au plus ? (4) Factoriser x⁴ − 13x² + 36
  en quatre facteurs du premier degré ; résoudre x⁴ − 13x² + 36 ≤ 0 : 4 ≤ x² ≤ 9, réunion de [−3 ; −2] et de [2 ; 3].
  (5) x⁴ + 4 ne s'annule jamais, et pourtant se factorise : (x² + 2)² − (2x)² = (x² − 2x + 2)(x² + 2x + 2). Les deux
  trinômes ont un discriminant −4.
- **C06 « Une équation du troisième degré »** (A) — (1) P(x) = 2x³ − 3x² − 11x + 6. P(−2) = 0. Chercher
  P(x) = (x + 2)(ax² + bx + c) en développant et en identifiant les coefficients : a = 2, b = −7, c = 3 ; Δ = 25 ; solutions
  −2, 1/2, 3. (2) Pourquoi ça marche toujours : pour P(x) = αx³ + βx² + γx + δ et P(r) = 0, P(x) = P(x) − P(r), avec
  x³ − r³ = (x − r)(x² + rx + r²) à vérifier ; conclure que x − r est en facteur. (3) Un pavé a pour dimensions
  trois longueurs x, x + 1, x + 2 (en dm) et pour volume 60 dm³ : x³ + 3x² + 2x − 60 = 0, racine
  évidente 3, facteur x² + 6x + 20 sans racine (Δ = −44) : une seule solution, dimensions 3, 4, 5. (4) Position de la courbe
  y = x³ par rapport à la droite y = 3x − 2 : x³ − 3x + 2 = (x − 1)²(x + 2) ; la courbe est au-dessous avant −2, au-dessus
  après, et touche la droite sans la traverser en (1 ; 1) ; elle la coupe en (−2 ; −8). Figure au corrigé.

### S3 « Avec un paramètre »

- **C07 « Une famille de paraboles »** (A) — f_m(x) = x² − 2mx + m + 2, m réel, parabole P_m. Figure d'énoncé : quatre
  paraboles de la famille (m = −2, 0, 1, 3), légendées. (1) Conjecturer un point commun ; le démontrer : f_m(1/2) = 9/4 pour tout m ;
  et c'est le seul (comparer m = 0 et m = 1 : x² + 2 = x² − 2x + 3 donne x = 1/2). (2) Δ = 4(m² − m − 2) = 4(m + 1)(m − 2) :
  aucune racine si −1 < m < 2, une si m = −1 (racine −1) ou m = 2 (racine 2), deux sinon. (3) Somme 2m, produit
  m + 2 : deux racines distinctes strictement positives si et seulement si m > 2 ; de signes contraires si et seulement si
  m < −2. (4) Sommet S_m(m ; −m² + m + 2) : tous sur la parabole y = −x² + x + 2, et tout point de celle-ci est un sommet.
  Le plus haut sommet est pour m = 1/2 : (1/2 ; 9/4), c'est le point commun.

## Fiche « Second degré · Pour aller plus loin » → `plus-loin/` — catégorie `recherche`

Guidée seule pour les trois.

- **S1 « Vers la Terminale » — P01 « Bombelli et le nombre i »** — Énoncé : au XVIe siècle, Cardan cherche deux
  nombres de somme 10 et de produit 40 ; aucun réel ne convient (Δ = −60). L'algébriste italien Bombelli (son Algèbre paraît en
  1572) ose calculer avec un nombre dont le carré est −1, noté i aujourd'hui. Expliquer : on admet qu'il existe un ensemble de
  nombres, les nombres complexes, qui contient les réels et i, avec i² = −1 ; ils s'écrivent a + ib (a, b réels) ; on calcule
  avec les règles habituelles, et un produit est nul seulement si un facteur est nul ; un exemple traité.
  (1) (2 + i) + (3 − 4i) = 5 − 3i ; (2 + i)(3 − 4i) = 10 − 5i ; (1 + i)² = 2i ; (2 + 3i)(2 − 3i) = 13.
  (2) (i√60)² = −60 ; vérifier que 5 + i√15 et 5 − i√15 ont pour somme 10 et pour produit 40. (3) Cas général Δ < 0 : partir de la forme
  canonique a((x + b/(2a))² − Δ/(4a²)), écrire Δ = (i√(−Δ))², factoriser : solutions (−b ± i√(−Δ))/(2a). Appliquer à
  x² − 4x + 13 = 0 : 2 ± 3i. (4) x³ = 15x + 4 : 4 est solution ; une formule connue à l'époque donne pourtant
  ∛(2 + 11i) + ∛(2 − 11i) (l'expliquer en mots). Calculer (2 + i)³ = 2 + 11i et (2 − i)³ = 2 − 11i ; la somme
  (2 + i) + (2 − i) redonne 4 : un détour par i mène à un résultat réel. Autres solutions : x³ − 15x − 4 = (x − 4)(x² + 4x + 1), −2 ± √3.
- **S2 « Au-delà du programme » — P02 « La formule de Cardan »** — Rappeler : tout réel A a une unique racine cubique
  réelle ∛A, y compris A < 0 ; ∛(AB) = ∛A × ∛B ; équation aux deux nombres de somme S et de produit R : X² − SX + R = 0.
  Formule publiée par Cardan en 1545. (1) Vérifier (u + v)³ = u³ + v³ + 3uv(u + v). En déduire : si 3uv = −p et
  u³ + v³ = −q alors x = u + v est solution de x³ + px + q = 0. (2) x³ + 6x − 20 = 0 : u³ et v³ de somme 20 et de produit −8 ;
  X² − 20X − 8 = 0, X = 10 ± 6√3 ; x = ∛(10 + 6√3) + ∛(10 − 6√3) ; justifier uv = −2 par le produit des racines cubiques.
  (3) Calculer (1 + √3)³ = 10 + 6√3 et (1 − √3)³ = 10 − 6√3 : x = 2. Factoriser (x − 2)(x² + 2x + 10) : seule solution réelle.
  (4) x³ + 3x − 2 = 0 : X² − 2X − 1 = 0, x = ∛(1 + √2) + ∛(1 − √2) ≈ 0.596, aucune racine évidente ; contrôler à la calculatrice.
  (5) Se débarrasser du carré : x³ + 3x² + 9x − 13 = 0 avec x = y − 1 donne y³ + 6y − 20 = 0, donc x = 1. (6) Limite :
  x³ − 15x − 4 = 0 conduit à X² − 4X + 125 = 0, Δ = −484 < 0 ; pourtant 4 est solution ; renvoyer à « Bombelli et le nombre i ».
- **S2 — P03 « Coefficients et racines au degré 3 »** — Rappel au degré 2 (somme −b/a, produit c/a). (1) Développer
  (x − a)(x − b)(x − c) = x³ − (a + b + c)x² + (ab + bc + ca)x − abc. Expliquer dans l'énoncé (admis) que deux polynômes
  égaux pour tout réel x ont les mêmes coefficients, et que si un polynôme x³ + … a trois racines distinctes a, b, c, il
  s'écrit (x − a)(x − b)(x − c). (2) Trois nombres de somme 4, de somme des produits deux à deux 1, de produit −6 :
  x³ − 4x² + x + 6 = 0, racine évidente −1, puis x² − 5x + 6 : −1, 2, 3. (3) Pavé droit : somme des longueurs des 12
  arêtes 48 cm, aire totale 94 cm², volume 60 cm³ : somme 12, produits deux à deux 47, produit 60 ; x³ − 12x² + 47x − 60 ; dimensions 3, 4, 5
  (racine évidente 3, puis x² − 9x + 20). Diagonale sans connaître les dimensions : 144 − 94 = 50, soit 5√2 cm ≈ 7.07 cm.
  (4) x³ − 3x + 1 = 0 a trois solutions réelles distinctes a, b, c (admis ; tableau de valeurs en −2, −1, 1, 2 :
  −1, 3, −1, 3 qui le laisse voir). Sans les calculer : a² + b² + c² = 6 ; 1/a + 1/b + 1/c = 3 (0 n'est pas solution) ;
  a³ + b³ + c³ = −3 (utiliser a³ = 3a − 1). Valeurs approchées pour contrôle : −1.879, 0.347, 1.532.
