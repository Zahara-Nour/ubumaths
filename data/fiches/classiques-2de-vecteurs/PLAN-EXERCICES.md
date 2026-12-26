# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats vérifiés par le calcul le 2026-12-25 ; à revérifier dans `assert_all.py` ; signaler toute erreur. « vect. » = égalité de vecteurs (mettre les flèches).

## Fiche « Vecteurs · Grands classiques » → `classiques/`

Catégorie `application`. S1 « Démontrer avec des vecteurs » (C01, C02, C03), S2 « Se déplacer » (C04, C05).

- **C01 « Le théorème de Varignon »** (A) — Contexte : Pierre Varignon, mathématicien français (1654-1722). Quadrilatère ABCD ; I, J, K, L milieux de [AB], [BC], [CD], [DA].
  (1) Un exemple, repère orthonormé : A(0 ; 0), B(8 ; 2), C(6 ; 8), D(2 ; 6). I(4 ; 1), J(7 ; 5), K(4 ; 7), L(1 ; 3). Vect. IJ(3 ; 4) = LK(3 ; 4) : IJKL est un parallélogramme. Figure d'énoncé : ABCD et les quatre milieux marqués, NON reliés, quadrillage léger.
  (2) Cas général, sans coordonnées : vect. IJ = IB + BJ = ½AB + ½BC = ½AC ; vect. LK = LD + DK = ½AD + ½DC = ½AC. Donc IJKL est un parallélogramme (éventuellement aplati : quand (AC) et (BD) sont parallèles, ce qui n'arrive jamais si le quadrilatère est convexe, car alors ses
  diagonales se coupent). Le raisonnement n'utilise pas la forme : quadrilatère avec un creux, ou croisé, marche aussi. Figure au corrigé : un quadrilatère à creux avec son parallélogramme.
  (3) Longueurs : IJ = ½AC, JK = ½BD, donc périmètre de IJKL = AC + BD ; exemple : AC = 10, BD = √52 = 2√13, périmètre 10 + 2√13 ≈ 17.2. Losange si et seulement si AC = BD ; rectangle si et seulement si (AC) et (BD) sont perpendiculaires (côtés parallèles aux diagonales) ; carré si les deux.
  (Exprimer « à quelle condition sur les diagonales ».) Un losange ABCD donne un rectangle, un rectangle ABCD donne un losange.
  (4) L'aire, ABCD convexe d'aire S. Triangle BIJ : côtés moitié de ceux de BAC, aire = ¼ de celle de ABC ; de même DKL et DCA (ACD) ; les deux ensemble : ¼S. De même AIL et CJK avec l'autre diagonale : ¼S. Reste ½S. Exemple : S = 36 (rectangle [0 ; 8] × [0 ; 8] moins quatre triangles :
  8, 6, 6, 8 → 64 − 28 = 36 ; vérifier ce découpage), aire de IJKL = 18.
  (5) Le problème à l'envers : IJKL est un parallélogramme donné, A un point quelconque. B symétrique de A par rapport à I, C de B par rapport à J, D de C par rapport à K. Montrer que L est le milieu de [DA]. Preuve : soit L′ le milieu de [DA] ; d'après (2) vect. L′K = IJ ; or IJ = LK ; donc L′ = L. Conclusion : une infinité de
  quadrilatères ont le même parallélogramme des milieux (un pour chaque choix de A). En guidée : le faire d'abord sur l'exemple avec A(1 ; 0) et les mêmes I, J, K, L : B(7 ; 2), C(7 ; 8), D(1 ; 6), milieu de [DA] : (1 ; 3) = L.
  Autonome : démontrer le théorème ; à quelle condition un losange, un rectangle, un carré ; l'aire (cas convexe) ; le problème à l'envers.
- **C02 « Thalès démontré par les vecteurs »** (A) — Triangle ABC (non aplati), M sur (AB), N sur (AC), distincts de A.
  (1) Un exemple : vect. AM = (2/3)AB, vect. AN = (2/3)AC. Montrer vect. MN = MA + AN = (2/3)BC. Conséquences : (MN) // (BC), et longueurs AM/AB = AN/AC = MN/BC = 2/3. Figure d'énoncé.
  (2) Un outil, démontré en guidée : si deux vecteurs u et v ne sont pas colinéaires et si pu = qv (vect.), alors p = q = 0. (Si p ≠ 0, u = (q/p)v serait colinéaire à v : contradiction ; donc p = 0, puis qv = 0 et v ≠ 0 donne q = 0.)
  (3) Le théorème : vect. AM = xAB, AN = yAC (x et y non nuls ; ils existent car les points sont alignés). Si (MN) // (BC), il existe k tel que vect. MN = kBC. Alors yAC − xAB = kAC − kAB, soit (y − k)AC = (x − k)AB ; AB et AC non colinéaires : x = k = y. Longueurs : AM = |x|AB, etc. (ne pas utiliser |x| s'il alourdit : dire « la distance
  de x à 0 » est inutile, la valeur absolue est connue depuis le premier chapitre) : AM/AB = AN/AC = MN/BC.
  (4) La réciproque : si x = y, vect. MN = xBC, donc (MN) // (BC).
  (5) Le signe de x : x > 0, triangles emboîtés ; x < 0, « papillon » (A entre M et B). Exemple x = y = −½ : vect. MN = −½BC. Le piège : AM = ½AB et AN = ½AC en LONGUEURS ne suffit pas : x = ½ et y = −½ : vect. MN = −½AB − ½AC, BC = AC − AB : si MN = kBC, alors (−½ − k)AC = (½ − k)AB, donc k = −½ et k = ½, impossible. (MN) et (BC)
  ne sont pas parallèles. C'est pourquoi la réciproque du collège demande des points « dans le même ordre » : les vecteurs le disent par le signe. Figure au corrigé (ou en énoncé, sans la réponse).
  (6) Application : couper un segment [AB] en trois parties égales sans mesurer. Demi-droite d'origine A, trois points C₁, C₂, C₃ régulièrement espacés au compas (vect. AC₁ = C₁C₂ = C₂C₃) ; la parallèle à (C₃B) passant par C₁ coupe [AB] en M. Vect. AC₁ = ⅓AC₃, donc AM = ⅓AB. Et la parallèle passant par C₂ donne ⅔. Construction puis justification. (Nommer
  les points autrement si les indices gênent : E, F, G.)
  Autonome : démontrer le théorème direct et sa réciproque par les vecteurs (indication de l'outil (2), à démontrer) ; le piège des longueurs ; le partage en cinq parties égales (AM = ⅕AB).
- **C03 « Le théorème du trapèze »** (A) — ABCD trapèze, (AB) // (CD), AB ≠ CD ; les côtés (AD) et (BC) se coupent en O, les diagonales [AC] et [BD] en P ; I milieu de [AB], J milieu de [CD]. Théorème : O, I, P, J sont alignés.
  (1) Un exemple : A(0 ; 0), B(12 ; 0), C(6 ; 6), D(2 ; 6). Vérifier que O(3 ; 9) est sur (AD) et (BC) : vect. AD(2 ; 6), AO(3 ; 9), BC(−6 ; 6), BO(−9 ; 9) ; que P(4.5 ; 4.5) est sur (AC) et (BD) : AC(6 ; 6), AP(4.5 ; 4.5), BD(−10 ; 6), BP(−7.5 ; 4.5). I(6 ; 0), J(4 ; 6). OI(3 ; −9), OJ(1 ; −3), OP(1.5 ; −4.5) : alignés.
  Figure d'énoncé : trapèze, côtés prolongés jusqu'à O, diagonales, P, I, J ; ne pas tracer (OI).
  (2) Cas général : vect. DC = kAB, avec k > 0 et k ≠ 1 (ABCD est un trapèze de ce sens). Le point O. **Aide** : si u et v (vect.) non colinéaires et pu = qv, alors p = q = 0 (rappelé, avec une phrase de preuve). OD = mOA et OC = nOB (vect.) ; DC = OC − OD = nOB − mOA et kAB = kOB − kOA ; donc (n − k)OB = (m − k)OA ; m = n = k. Alors OJ = ½(OC + OD) = ½k(OA + OB) = kOI.
  La formule OI = ½(OA + OB) (vect.) se démontre par Chasles : OA + OB = 2OI + IA + IB.
  (3) Le point P : de même PC = −kPA, PD = −kPB (vect.) : poser PC = mPA, PD = nPB ; DC = PC − PD = mPA − nPB ; kAB = kPB − kPA ; m = −k, n = −k. PJ = −kPI. (Lettres différentes de la question 2.)
  (4) Conclure : O, I, J alignés ; P, I, J alignés ; I ≠ J (les droites (AB) et (CD) sont parallèles et distinctes) : les quatre points sont sur (IJ). Et si k = 1 (parallélogramme) ? O n'existe plus ; P est le milieu de [IJ] ((IJ) est parallèle à (AD)).
  (5) Application, la règle seule : un segment [AB] et une droite d parallèle à (AB) sont déjà tracés ; trouver le milieu de [AB] avec une règle non graduée, sans compas. Prendre O hors de la bande (de l'autre côté de d par rapport à (AB)) ; (OA) et (OB) coupent d en D et C ; (AC) et (BD) se coupent en P ; (OP) coupe [AB] en son milieu. Justifier. Figure au corrigé.
  Autonome : démontrer le théorème (l'aide « si pu = qv… » est donnée) ; le cas du parallélogramme ; la construction à la règle seule.
- **C04 « Le trésor du pirate »** (A) — Problème raconté par le physicien George Gamow dans un livre de 1947. Sur une île, un vieux parchemin : « Partir du puits. Marcher jusqu'au chêne en comptant ses pas. Au chêne, tourner d'un quart de tour à droite, faire le même nombre de pas, planter un piquet. Revenir au puits. Marcher jusqu'au pin en comptant ses pas. Au pin, tourner d'un quart de tour à
  gauche, faire le même nombre de pas, planter un second piquet. Le trésor est au milieu des deux piquets. » (Rédaction libre, ce n'est pas une citation : ne pas mettre le nom de Gamow sur le texte du parchemin.) Sur l'île, le chêne et le pin sont là, mais le puits a disparu.
  Repère orthonormé, unité 10 pas : chêne A(0 ; 0), pin B(10 ; 0). Puits G(x ; y). Piquets M (au chêne) et N (au pin), trésor T.
  Outil expliqué dans l'énoncé, avec figure : quart de tour d'un vecteur. Vecteur (a ; b) → quart de tour à gauche : (−b ; a) ; à droite : (b ; −a). Exemple : (3 ; 1) → gauche (−1 ; 3), droite (1 ; −3). Justification courte (même norme : a² + b² ; deux triangles rectangles égaux).
  (1) Un essai : G(2 ; −4). Vect. GA(−2 ; 4), à droite : (4 ; 2), M(4 ; 2). GB(8 ; 4), à gauche : (−4 ; 8), N(6 ; 8). T(5 ; 5). Figure à faire.
  (2) Un autre puits : G(6 ; 2) : GA(−6 ; −2) → (−2 ; 6), M(−2 ; 6) ; GB(4 ; −2) → (2 ; 4), N(12 ; 4) ; T(5 ; 5). Conjecture.
  (3) Cas général : GA(−x ; −y) → droite (−y ; x), M(−y ; x) ; GB(10 − x ; −y) → gauche (y ; 10 − x), N(10 + y ; 10 − x) ; T(5 ; 5) : ne dépend pas du puits. Aller creuser : partir du chêne, 50 pas vers le pin, quart de tour à gauche, 50 pas.
  (4) Nature de ATB : AT² = BT² = 50, AB² = 100 : rectangle isocèle en T ; AT = 5√2 ≈ 7.07, soit environ 71 pas. Vérifier la règle des quarts de tour n'est pas nécessaire ici.
  (5) Les erreurs de lecture. Droite et gauche échangées : T′(5 ; −5) (M(y ; −x), N(10 − y ; x − 10)), fixe aussi : deux endroits à creuser au plus. Deux quarts de tour à droite : M(−y ; x), N(10 − y ; x − 10), milieu (5 − y ; x − 5) : dépend du puits, trésor perdu.
  Figure d'énoncé : les deux arbres et un puits, sans piquets. Figure au corrigé : l'essai (1) complet.
  Autonome : l'outil est expliqué de même ; trouver le trésor et le démontrer ; que se passe-t-il si on échange droite et gauche, ou si on tourne deux fois à droite ?
- **C05 « Traverser une rivière à la nage »** (A) — Rivière de 40 m de large, rives parallèles, courant 0.6 m/s partout ; dans l'eau calme on nage à 1 m/s. Repère orthonormé : départ O(0 ; 0), axe des abscisses le long de la rive, dans le sens du courant ; autre rive : points d'ordonnée 40 ; unité 1 m. Principe, dit dans l'énoncé : le vecteur vitesse
  par rapport à la rive est la somme du vecteur vitesse dans l'eau v(a ; b) et du vecteur courant c(0.6 ; 0) (deux déplacements qui s'enchaînent) ; a² + b² = 1, b > 0. Une phrase de prudence : modèle simplifié, une vraie rivière est dangereuse, ne pas essayer.
  (1) On nage droit vers l'autre rive : v(0 ; 1) ; vitesse par rapport à la rive w(0.6 ; 1), norme √1.36 ≈ 1.17 m/s ; durée 40 s (l'ordonnée augmente de 1 m par seconde, le courant n'y change rien) ; arrivée (24 ; 40), dérive 24 m ; distance parcourue √2176 ≈ 46.6 m. Construire la somme sur la figure.
  (2) Arriver juste en face : a = −0.6, b = 0.8 ; w(0 ; 0.8) ; durée 50 s. L'angle avec la perpendiculaire à la rive : sinus 0.6, environ 37° vers l'amont.
  (3) Cap quelconque : durée 40/b ; b ⩽ 1 (car b² = 1 − a²) ; la plus courte durée est 40 s, en nageant droit devant. Le chemin le plus court (en face) n'est pas le plus rapide.
  (4) Courant plus fort, 1.25 m/s : arriver en face est impossible (il faudrait a = −1.25, or a² ⩽ 1). Dérive d = 40(a + 1.25)/b. Essais : (0 ; 1) → 50 m ; (−0.6 ; 0.8) → 32.5 m ; (−0.8 ; 0.6) → 30 m ; (−0.96 ; 0.28) → environ 41.4 m. (−0.96² + 0.28² = 1.)
  (5) 30 m est la plus petite dérive. Montrer (1.25)²(a² + b²) − (0.75b − a)² = (0.75a + b)² ⩾ 0 ; comme a² + b² = 1, (0.75b − a)² ⩽ 1.25², donc 0.75b − a ⩽ 1.25, soit a + 1.25 ⩾ 0.75b, soit d ⩾ 30 ; égalité pour a = −0.8, b = 0.6. (Guidée : étapes données ; 1.25² = 1.5625, 0.75² = 0.5625.)
  Lettre c = vecteur courant, w = vecteur somme, d = dérive. Figure d'énoncé : rivière, O, courant, sans la somme. Corrigé : la somme pour (1) et (2).
  Autonome : temps et point d'arrivée en nageant droit ; cap pour arriver en face, durée ; quel cap est le plus rapide ; courant de 1.25 m/s : peut-on arriver en face ? comparer les dérives des quatre caps donnés. (La preuve du minimum : seulement en guidée, ou en question finale avec l'identité donnée.)

## Fiche « Vecteurs · Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. S1 « Au-delà du programme » (P01).

- **P01 « Les théorèmes de Ceva et de Ménélaüs »** (A) — Giovanni Ceva, mathématicien italien du XVIIᵉ siècle ; Ménélaüs d'Alexandrie, mathématicien grec, vers l'an 100. Trois points sur les trois côtés d'un triangle : quand les droites qui les joignent aux sommets sont-elles concourantes ? Quand les trois points sont-ils alignés ?
  Triangle ABC ; P sur (BC), Q sur (CA), R sur (AB), distincts des sommets.
  **Outil expliqué entièrement** : le nombre p tel que vect. BP = pPC ; q : CQ = qQA ; r : AR = rRB (on tourne toujours dans le sens A, B, C, A). p > 0 : P entre B et C, et p = BP/PC (longueurs) ; p < 0 : P en dehors du segment ; p n'est jamais −1. Exemples : milieu, p = 1 ; P aux deux tiers, p = 2 ; p = −½ : B est le milieu de [PC]
  (BP = −½PC ⇒ B milieu : à vérifier, vect. PB = ½PC, oui). Le nombre fixe le point : BP = p/(1 + p) BC (vect.), donc deux points de (BC) qui ont le même nombre sont confondus.
  (1) Un exemple : A(0 ; 0), B(12 ; 0), C(3 ; 9), p = 2, q = 1, r = ½ : P(6 ; 6), Q(1.5 ; 4.5), R(4 ; 0). Vérifier que O(3.6 ; 3.6) est sur (AP), (BQ) et (CR) ; pqr = 1. Avec r = −½ : R′(−12 ; 0) ; P, Q, R′ alignés (vect. R′Q(13.5 ; 4.5), R′P(18 ; 6)) ; pqr = −1.
  (2) Ceva, P, Q, R sur les côtés (p, q, r > 0), (AP), (BQ), (CR) concourantes en O, à l'intérieur du triangle. **Aide** : deux triangles de même hauteur ont des aires proportionnelles à leurs bases. aire(ABP)/aire(ACP) = p et aire(OBP)/aire(OCP) = p ; par différence aire(OAB)/aire(OCA) = p. De même q = aire(OBC)/aire(OAB), r = aire(OCA)/aire(OBC). Produit : pqr = 1.
  (3) Réciproque : si pqr = 1 (p, q, r > 0), (AP) et (BQ) se coupent en O à l'intérieur ; (CO) coupe [AB] en S, de nombre s ; pqs = 1 donc s = r, S = R. Concourantes.
  (4) Deux conséquences. Les médianes : p = q = r = 1. Le cercle inscrit touche les côtés en P, Q, R : les tangentes issues d'un même sommet ont la même longueur (triangles rectangles, Pythagore) : AR = AQ = x, BP = BR = y, CP = CQ = z (longueurs) ; p = y/z, q = z/x, r = x/y : produit 1. Les droites (AP), (BQ), (CR) sont concourantes (ce n'est pas le centre du cercle en général).
  (5) Ménélaüs : P, Q, R alignés sur une droite d (qui ne passe par aucun sommet). La parallèle à d passant par C coupe (AB) en D. **Thalès en vecteurs**, rappelé : si vect. BP = pPC, alors BR = pRD ; de même CQ = qQA donne DR = qRA. Donc BR = pRD = −pDR = −pqRA. Or AR = rRB donne BR = (1/r)RA. Donc 1/r = −pq, soit pqr = −1.
  (D existe : d coupe (AB) en R, donc d et sa parallèle ne sont pas parallèles à (AB).)
  (6) Réciproque : si pqr = −1. (PQ) n'est pas parallèle à (AB) : sinon, par Thalès, vect. CQ = qQA donnerait CP = qPB, donc BP = (1/q)PC, donc pq = 1 et r = −1, impossible. (PQ) coupe (AB) en S, de nombre s, pqs = −1, donc s = r et S = R. (S n'est pas un sommet, car P et Q ne sont pas des sommets : à dire.)
  Bilan : +1 concourantes, −1 alignés. Figures d'énoncé : une pour Ceva (sans donner les aires), une pour Ménélaüs avec d ; D au corrigé ou dans l'énoncé guidé.
  Autonome : l'outil est expliqué de même (nombre p, exemple, unicité) ; démontrer Ceva (aide des aires) et sa réciproque ; l'appliquer aux médianes et au cercle inscrit ; démontrer Ménélaüs (aide : la parallèle passant par C).
