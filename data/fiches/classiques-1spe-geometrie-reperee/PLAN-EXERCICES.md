# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats contrôlés par sympy le 2026-12-25 ; à revérifier dans
`assert_all.py` ; signaler toute erreur. Repère orthonormé partout.

## Fiche « Géométrie repérée · Grands classiques » → `classiques/`

Catégorie `application`. S1 « Des ensembles de points » (C01, C02), S2 « Droites et cercles » (C03, C04, C05).

- **C01 « Le cercle d'Apollonius »** (A) — Un bateau rapide part de A(0 ; 0), un bateau lent part de B(6 ; 0) au même instant ; ils vont en
  ligne droite, le premier deux fois plus vite. Unité : 1 mille. M est atteint en même temps par les deux si MA = 2MB.
  D'abord deux points de l'axe des abscisses : (4 ; 0) et (12 ; 0) ; et M(8 ; 4) : MA = √80 = 2√20 = 2MB. Puis MA = 2MB ⇔ MA² = 4MB² (longueurs positives)
  ⇔ x² + y² − 16x + 48 = 0 ⇔ (x − 8)² + y² = 16 : cercle de centre Ω(8 ; 0), rayon 4. Le bateau lent arrive le premier en M ⇔ MA > 2MB
  ⇔ M strictement à l'intérieur du cercle. Port P(9 ; 3) : ΩP = √10 < 4, il y est à l'abri ; port Q(6 ; 4) : ΩQ = √20 > 4, le rapide y est avant lui.
  Généraliser : MA = kMB, k > 0. k = 1 : médiatrice, x = 3. k ≠ 1 : centre (6k²/(k² − 1) ; 0), rayon 6k/|k² − 1| (contrôle avec k = 2).
  Figure d'énoncé : A, B et les deux points de l'axe au plus, sans le cercle ; la figure avec le cercle, P et Q va au corrigé.
- **C02 « L'échelle qui glisse »** (A) — Échelle [AB] de 5 m, pied A(a ; 0) au sol, sommet B(0 ; b) au mur, a ≥ 0, b ≥ 0, a² + b² = 25. Le pied passe
  de 3 m à 4 m du mur : le sommet descend de 4 m à 3 m. Un chat est assis au milieu M : M(a/2 ; b/2), OM = 5/2 ; donc M est sur le cercle de centre O
  et de rayon 5/2, dans le quart x ≥ 0, y ≥ 0. Réciproque : tout point (x ; y) de ce quart de cercle convient, avec A(2x ; 0),
  B(0 ; 2y), AB² = 4(x² + y²) = 25. Autre raison : milieu de l'hypoténuse du triangle rectangle OAB (OM = AB/2). Le chat s'assied
  ensuite en P, à 1 m du pied : vecteur AP = (1/5) vecteur AB, P(4a/5 ; b/5). Ses coordonnées vérifient x²/16 + y² = 1. Ce n'est pas un cercle de centre O :
  il passe par (4 ; 0) et (0 ; 1). Écrire (x/4)² + y² = 1 : (x/4 ; y) est sur le cercle de centre O, de rayon 1 ; la trajectoire est ce quart de cercle
  étiré 4 fois dans le sens horizontal. Dire que c'est un quart d'ellipse (le mot seulement). Figure d'énoncé : mur, sol, échelle dans deux ou trois
  positions, sans la trajectoire ; trajectoires au corrigé.
- **C03 « Des triplets pythagoriciens sur le cercle »** (A) — Triplet pythagoricien : entiers strictement positifs, a² + b² = c². Lien : (a/c ; b/c) est sur le cercle C de centre O et de
  rayon 1. A(−1 ; 0) ; droite d_t passant par A, de pente t : y = t(x + 1). Intersection : (x + 1)(x − 1 + t²(x + 1)) = 0 (factoriser, avec x² − 1 = (x − 1)(x + 1)) ; second point
  M_t((1 − t²)/(1 + t²) ; 2t/(1 + t²)). t = 1/2 : (3/5 ; 4/5), triplet (3 ; 4 ; 5) ; t = 2/3 : (5/13 ; 12/13) ; t = 1/4 : (15/17 ; 8/17). t = p/q, 0 < p < q entiers :
  (q² − p²)² + (2pq)² = (q² + p²)² : une infinité de triplets. Réciproque : tout point de C à coordonnées rationnelles, autre
  que A, est un M_t avec t = y/(x + 1) rationnel ; donc tout triplet est proportionnel à l'un de ceux de la formule. (21 ; 20 ; 29) :
  t = 2/5. Tablette babylonienne Plimpton 322 (vers 1800 avant notre ère), première ligne : (119 ; 120 ; 169), retrouvé avec t = 5/12 (p = 5, q = 12).
  Python : `triplets(n)` à compléter, liste des (q² − p², 2pq, q² + p²) pour 1 ≤ p < q ≤ n. Figure : cercle, A, une droite d_t et M_t, sans coordonnées de M_t.
- **C04 « La distance d'un point à une droite »** (A) — Exemple : d : 3x + 4y − 10 = 0, A(5 ; 5). H = projeté : H = (5 − 3k ; 5 − 4k), 25 − 25k = 0, k = 1, H(2 ; 1), AH = 5. Pourquoi AH est la
  plus courte : AM² = AH² + HM² pour M sur d. Cas général : d : ax + by + c = 0, (a ; b) ≠ (0 ; 0), A(x_0 ; y_0) ; H(x_0 − ka ; y_0 − kb),
  k = (ax_0 + by_0 + c)/(a² + b²) ; AH = |ax_0 + by_0 + c|/√(a² + b²). Contrôle sur l'exemple. Application 1 : droite tangente à un cercle ⇔ distance au centre
  = rayon (dire pourquoi : la distance du centre à la droite, comparée à R, donne 0, 1 ou 2 points). Tangentes issues de P(0 ; 5) au cercle de centre O, de rayon 3 : y = mx + 5, 5/√(m² + 1) = 3, m = 4/3 ou
  −4/3 ; la droite x = 0 passe par O, elle n'est pas tangente. Application 2 : points à égale distance de d et de l'axe des abscisses : |3x + 4y − 10| = 5|y| ⇔ 3x − y − 10 = 0 ou 3x + 9y − 10 = 0
  (|u| = |v| ⇔ u = v ou u = −v) ; deux droites, perpendiculaires (3 × 3 + (−1) × 9 = 0), sécantes en (10/3 ; 0) : les bissectrices des angles formés par d et l'axe. Figure d'énoncé :
  d, A, H, un point M de d.
- **C05 « Le cercle des neuf points »** (A) — A(0 ; 6), B(−2 ; 0), C(6 ; 0). Milieux A′(2 ; 0) de [BC], B′(3 ; 3) de [AC], C′(−1 ; 3) de [AB]. Cercle passant par ces trois points :
  x² + y² + αx + βy + γ = 0 donne α = −2, β = −4, γ = 0 (dans l'énoncé, préférer m, n, p) : (x − 1)² + (y − 2)² = 5, centre N(1 ; 2). Pieds des hauteurs : O(0 ; 0) issu de A ; (2 ; 4) issu de B
  (AC : x + y − 6 = 0 ; hauteur y = x + 2) ; (−6/5 ; 12/5) issu de C (AB : y = 3x + 6 ; hauteur x + 3y − 6 = 0) : les trois sont sur le cercle. Orthocentre H(0 ; 2) (les trois hauteurs y passent) ; milieux de
  [HA], [HB], [HC] : (0 ; 4), (−1 ; 1), (3 ; 1), sur le cercle aussi. Neuf points. Cercle circonscrit : centre (2 ; 2), rayon √20 = 2√5, le double de √5 ; N est le milieu de H et de ce centre.
  Cas général (dernière question de la guidée, demandée aussi dans l'autonome avec les indications utiles) : A(0 ; a), B(b ; 0), C(c ; 0), a ≠ 0, b ≠ c, triangle non rectangle, H(0 ; −bc/a) (à
  vérifier) ; le cercle E : x² + y² − ((b + c)/2)x − ((a² − bc)/(2a))y = 0 passe par les trois milieux des côtés, par O (pied issu de A) et par les milieux de [HA], [HB], [HC]. Pieds issus de B et de C :
  le milieu de [AC] et celui de [HB] sont diamétralement opposés sur E (leur milieu est le centre ((b + c)/4 ; (a² − bc)/(4a))), et le pied K issu de B voit ce diamètre sous un angle droit (ou est l'une de ses extrémités) ; de même pour C. Vérifier que E redonne
  le cercle de l'exemple. Figure d'énoncé : triangle et hauteurs, sans le cercle ; figure complète au corrigé.

## Fiche « Géométrie repérée · Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. S1 « Vers la Terminale » (P01), S2 « Au-delà du programme » (P02, P03).

- **S1 P01 « Le plan médiateur et la sphère »** (A) — Outils expliqués : repère orthonormé de l'espace, trois coordonnées ; distance AB = √((x_B − x_A)² + (y_B − y_A)² + (z_B − z_A)²), à justifier par
  Pythagore deux fois sur un pavé droit ; milieu ; équation ax + by + cz = d d'un plan (admis, vu en Terminale) ; sphère = ensemble des points à la distance R du centre. Plan médiateur de A(1 ; 2 ; 0) et
  B(3 ; 0 ; 4) : MA² = MB² ⇔ x − y + 2z − 5 = 0 ; contient le milieu (2 ; 1 ; 2). Comparer (1 ; −1 ; 2) au vecteur AB(2 ; −2 ; 4) : colinéaires, comme pour la droite et son vecteur normal dans
  le plan (remarque, pas de preuve demandée). Sphère de centre Ω(1 ; 2 ; 2) passant par O : R = 3, équation (x − 1)² + (y − 2)² + (z − 2)² = 9 ; forme développée x² + y² + z² − 2x − 4y − 4z = 0, à reconnaître dans l'autre sens par les
  formes canoniques. Coupe par le plan z = k : (x − 1)² + (y − 2)² = 9 − (k − 2)² ; z = 0 : cercle de rayon √5 ; z = 5 : un seul point (1 ; 2 ; 5) ; z = 6 : vide ; discuter selon k (−1 < k < 5 cercle). Final : points tels que
  MO = 2MC, avec C(0 ; 0 ; 3) : MO = 2MC ⇔ x² + y² + (z − 4)² = 4, sphère de centre (0 ; 0 ; 4), rayon 2. Figure : pavé droit en perspective pour la distance si elle se dessine bien, sinon aucune.
- **S2 P02 « L'ellipse du jardinier »** (A) — Tracé : deux piquets F(4 ; 0) et F′(−4 ; 0), corde de 10 (unité : 1 dm ou 1 m, à fixer), le crayon M tend la corde : MF + MF′ = 10. Définir ellipse, foyers. Sommets : (±5 ; 0), (0 ; ±3).
  MF′² − MF² = 16x, donc MF′ − MF = 8x/5, MF = 5 − 4x/5, MF′ = 5 + 4x/5 ; puis x²/25 + y²/9 = 1. Réciproque : si x²/25 + y²/9 = 1, alors −5 ≤ x ≤ 5, MF² = (5 − 4x/5)² et 5 − 4x/5 > 0, de même MF′ :
  somme 10. Cas général : F(c ; 0), F′(−c ; 0), MF + MF′ = 2a, 0 < c < a : x²/a² + y²/b² = 1, b² = a² − c² (même calcul ; MF = a − cx/a). Massif de 4 m sur 2.4 m : a = 2, b = 1.2, c = 1.6 : piquets à 3.2 m l'un de l'autre, corde
  tendue de 4 m entre les deux piquets. Cercle aplati : (x ; y) sur le cercle de rayon 5 ⇒ (x ; 3y/5) sur l'ellipse ; aire multipliée par 3/5 (admis, expliqué par des bandes rectangulaires) : 15π ≈ 47.1.
  Comète de Halley, le Soleil en un foyer : a ≈ 17.8 ua, c ≈ 17.2 ua : distance minimale a − c ≈ 0.6 ua, maximale a + c ≈ 35 ua (MF = a − cx/a, −a ≤ x ≤ a). Figure d'énoncé : piquets, corde et crayon ; ellipse au corrigé ou à
  peine amorcée.
- **S2 P03 « L'axe radical de deux cercles »** — Définir, pour un cercle C de centre Ω et de rayon R, p_C(M) = ΩM² − R² (« puissance de M »), positive dehors, nulle sur C, négative dedans ; avec une équation x² + y² + … = 0,
  p_C(M) est le premier membre. Hors du cercle, MT² = ΩM² − R² pour une tangente (MT) en T. Cercles sécants : C1 : x² + y² − 25 = 0 et C2 : centre (5 ; 5), rayon √5, x² + y² − 10x − 10y + 45 = 0 ; même
  puissance ⇔ x + y = 7 ; points communs (3 ; 4) et (4 ; 3) : l'axe radical est la droite qui les joint ; perpendiculaire à la droite des centres. Cercles sans point commun : C3 : x² + y² = 4 et C4 : centre (8 ; 0),
  rayon 4, x² + y² − 16x + 48 = 0 : axe x = 13/4 ; tangentes de même longueur. Cas général : deux centres distincts ⇒ même puissance = droite perpendiculaire à la droite des centres ; même centre et rayons
  différents ⇒ aucun point. Trois cercles : C3, C4 et C5 : centre (2 ; 6), rayon 1, x² + y² − 4x − 12y + 39 = 0 ; axe de C3 et C5 : 4x + 12y − 43 = 0 ; I(13/4 ; 5/2) ; les trois axes passent par I (p_3 = p_4 et p_3 = p_5 ⇒ p_4 = p_5) ; puissance
  commune 205/16, donc les points de contact des six tangentes issues de I sont sur un même cercle de centre I et de rayon √205/4 ≈ 3.58. Ne pas nommer cercle et puissance par la même lettre. Figure : C3, C4, C5 dans l'énoncé, sans les axes.
