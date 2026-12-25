# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats contrôlés par sympy le 2026-12-25 ; à revérifier dans
`assert_all.py` ; signaler toute erreur. `·` entre deux vecteurs = produit scalaire.

## Fiche « Produit scalaire · Grands classiques » → `classiques/`

Catégorie `application`. S1 « Mesurer un triangle » (C01, C02), S2 « Des points remarquables » (C03, C04).

- **C01 « La formule de Héron »** (A) — Héron d'Alexandrie, Ier siècle : l'aire d'un triangle par ses trois côtés, sans hauteur ni
  angle. a = BC, b = CA, c = AB. D'abord 13, 14, 15 (a = 13, b = 14, c = 15) : Al-Kashi donne cos Ĉ = 140/364 = 5/13, sin Ĉ = 12/13, aire
  ½ × 13 × 14 × 12/13 = 84. Cas général : cos Ĉ = (a² + b² − c²)/(2ab) ; S = ½ ab sin Ĉ donne 16S² = 4a²b² − (a² + b² − c²)² ; deux
  différences de carrés : 16S² = ((a + b)² − c²)(c² − (a − b)²) = (a + b + c)(a + b − c)(c + a − b)(c − a + b). Avec p = (a + b + c)/2 :
  S = √(p(p − a)(p − b)(p − c)). Contrôle : p = 21, 84. Triangle 7, 8, 9 : 12√5 ≈ 26.83. Arpentage à la chaîne : champ ABCD,
  AB = 130 m, BC = 140 m, CD = 40 m, DA = 130 m, diagonale AC = 150 m : 8400 + 2400 = 10800 m² = 1.08 ha. Prolongement : triangles
  de base 6 et de périmètre 16 (p = 8, b + c = 10) : S² = 16(bc − 16) ; bc = b(10 − b) maximal pour b = c = 5 : S = 12, le triangle
  isocèle. Python (guidée seulement) : fonction `aire(a, b, c)` à compléter. Figure : le champ et sa diagonale, sans l'aire.
- **C02 « La loi des sinus »** (A) — Triangulation : Delambre et Méchain mesurent le méridien de Dunkerque à Barcelone (1792-1798) avec des
  chaînes de triangles : très peu de longueurs mesurées au sol, et des angles. Preuve : l'aire écrite de trois façons,
  ½ bc sin Â = ½ ca sin B̂ = ½ ab sin Ĉ, d'où a/sin Â = b/sin B̂ = c/sin Ĉ. Chaîne : AB = 10 km, Â = 58°, B̂ = 71° donc Ĉ = 51° ;
  BC ≈ 10.91 km, AC ≈ 12.17 km. Triangle BCD, D de l'autre côté de (BC) que A : angle CBD = 64°, angle BCD = 67°, donc angle
  BDC = 49°, BD ≈ 13.31 km. Angle ABD = 135°, Al-Kashi : AD ≈ 21.57 km. Piège des deux triangles : Â = 30°, AC = 8, BC = 5 :
  sin B̂ = 0.8, B̂ ≈ 53.1° ou 126.9° ; Al-Kashi avec x = AB : x² − 8√3 x + 39 = 0, x = 4√3 − 3 ≈ 3.93 ou 4√3 + 3 ≈ 9.93 ; deux triangles.
  Le rapport est le diamètre du cercle circonscrit : dans la guidée, repère d'origine B, C(a ; 0), A(c cos B̂ ; c sin B̂), O(a/2 ; y) ;
  OA² = OB² donne y = (c − a cos B̂)/(2 sin B̂) ; R² = a²/4 + y² = (a² + c² − 2ac cos B̂)/(4 sin² B̂) = b²/(4 sin² B̂) (Al-Kashi), donc
  b/sin B̂ = 2R. Figure : les deux triangles de la chaîne, angles mesurés marqués.
- **C03 « Le centre de gravité d'un triangle »** (A) — G défini par GA + GB + GC = 0 (vecteurs) ; existence et unicité : AG = ⅓(AB + AC). A′ milieu
  de [BC] : AG = ⅔ AA′ ; de même pour les autres sommets : les médianes concourent en G, aux deux tiers à partir du sommet. Puis pour tout M :
  MA² + MB² + MC² = 3MG² + GA² + GB² + GC² (développer MA = MG + GA…, la somme des doubles produits est nulle) : G est le point où la
  somme des carrés des distances aux sommets est minimale. Et GA² + GB² + GC² = ⅓(AB² + BC² + CA²) : AB² = GA² + GB² − 2 GA·GB et
  ‖GA + GB + GC‖² = 0. Exemple (repère, unité 1 km) : trois villages A(0 ; 0), B(6 ; 0), C(0 ; 9) ; G(2 ; 3) ; 13 + 25 + 40 = 78 =
  (36 + 81 + 117)/3. Points tels que MA² + MB² + MC² = 90 : MG² = 4, cercle de centre G et de rayon 2 ; = 78 : le point G ; = 60 : aucun.
  Dire que minimiser la somme des distances est un autre problème, sans plus. Figure : triangle et médianes (guidée) ;
  dans l'autonome, le triangle seul. Ne pas dire « barycentre ».
- **C04 « La droite d'Euler »** (A) — Leonhard Euler, XVIIIe siècle. D'abord A(0 ; 6), B(−3 ; 0), C(6 ; 0) : G(1 ; 2) ; H(0 ; 3) vérifié par
  produits scalaires nuls (BH·AC = 0, CH·AB = 0) ; O(3/2 ; 3/2), OA² = OB² = OC² = 45/2 ; OG(−1/2 ; 1/2), OH(−3/2 ; 3/2) : OH = 3 OG.
  Cas général : O centre du cercle circonscrit de rayon R, H défini par OH = OA + OB + OC (vecteurs). AH = OB + OC ; AH·BC =
  (OB + OC)·(OC − OB) = R² − R² = 0 ; de même pour les deux autres : H est sur les trois hauteurs, elles concourent, H est l'orthocentre.
  GA + GB + GC = 0 (rappeler la définition de G) donne OA + OB + OC = 3 OG : O, G, H alignés, OH = 3 OG. Conséquences : AH = 2 OA′ (A′ milieu
  de [BC]) ; triangle équilatéral : les trois points sont confondus, et réciproquement si O = G alors le triangle est équilatéral (O = H : AH = AO et
  AH ⊥ BC, donc (AO) est hauteur et médiatrice… ou, plus simple : OA + OB + OC = 0 donne ‖OA + OB‖² = R², OA·OB = −R²/2, AB² = 3R², de
  même pour les autres côtés). Formule d'Euler : OH² = 9R² − (a² + b² + c²), avec OA·OB = R² − c²/2 ; contrôle : 202.5 − 198 = 4.5.
  Triangle rectangle en A : O milieu de [BC], H = A (question courte). Figure : le triangle de l'exemple, sans O, G, H dans l'énoncé ; figure complète avec la droite au corrigé.

## Fiche « Produit scalaire · Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. S1 « Vers la Terminale » (P01), S2 « Au-delà du programme » (P02, P03, P04).

- **S1 P01 « L'angle du méthane »** — Outil expliqué : dans l'espace, un troisième axe, coordonnées (x ; y ; z) ; deux vecteurs de même origine
  sont dans un même plan, donc u·v = ‖u‖‖v‖cos garde son sens et ses règles (admis) ; en repère orthonormé u·v = xx′ + yy′ + zz′,
  ‖u‖² = x² + y² + z². Entraînement : u(1 ; 2 ; 2), v(2 ; 1 ; −2) : produit 0, normes 3. Échauffement dans le plan : trois vecteurs de même
  norme 1, de somme nulle, faisant deux à deux le même angle : 1 + 2 cos θ = 0, θ = 120°. Méthane CH₄ : l'atome de carbone O au centre,
  quatre atomes d'hydrogène aux sommets d'un tétraèdre régulier. Quatre sommets du cube de centre O et d'arête 2 : A(1 ; 1 ; 1), B(1 ; −1 ; −1),
  C(−1 ; 1 ; −1), D(−1 ; −1 ; 1). Six arêtes 2√2 ; OA = OB = OC = OD = √3 ; OA·OB = −1 ; cos = −1/3 ; angle ≈ 109.5°. Sans coordonnées :
  OA + OB + OC + OD = 0 et le même angle entre deux quelconques : multiplier par OA : 1 + 3 cos θ = 0. Distance entre deux hydrogènes,
  liaison C–H de 109 pm : Al-Kashi, d² = 2 × 109²(1 + 1/3), d = 109√(8/3) ≈ 178 pm. Arêtes opposées orthogonales : AB·CD = 0. Figure : le cube en
  perspective et le tétraèdre (sommets nommés, O).
- **S2 P02 « La puissance d'un point »** (A) — Cercle C de centre O et de rayon R ; M un point ; une droite passant par M coupe le cercle en A et B. E point
  diamétralement opposé à A : (BE) ⊥ (AB) si B ≠ A et B ≠ E (cercle de diamètre [AE]), donc MA·MB = MA·ME (projection), ME = MO − OA,
  MA = MO + OA : MA·MB = MO² − R², qui ne dépend pas de la droite : la **puissance** de M. (Traiter le cas B = E ; exclure la tangente à ce stade.)
  Signe : positive dehors, nulle sur le cercle, négative dedans. Deux sécantes : MA × MB = MC × MD (longueurs), dehors comme dedans.
  Tangente en T, M dehors : MT² = MO² − R² (Pythagore), donc MT² = MA × MB. Calculs : R = 5, MO = 13 : puissance 144, MT = 12 ; sécante avec
  MA = 9 : MB = 16, corde 7, distance de O à la droite √(25 − 12.25) = √51/2 ≈ 3.57. Point à l'intérieur : R = 5, MO = 3 : −16 ; MA = 2 donne MB = 8, corde
  10 : un diamètre. Horizon : Terre de rayon 6370 km, œil à la hauteur h : MT = √(h(2R + h)) ; phare de 50 m : ≈ 25.2 km ; sommet de 3 000 m : ≈ 195.5 km
  (réfraction négligée). Figure : cercle, sécante, E.
- **S2 P03 « Le barycentre »** — Outil expliqué : G barycentre de (A, a), (B, b), a + b ≠ 0 : a GA + b GB = 0 (vecteurs), AG = b/(a + b) AB ; la balance
  d'Archimède : masses 2 kg en A, 3 kg en B, AB = 10 dm : AG = 6 dm. Réduction : a MA + b MB = (a + b) MG pour tout M. Trois points de même. Associativité à démontrer :
  (A, 1), (B, 1), (C, 2) : I milieu de [AB], 2GI + 2GC = 0 : G milieu de [IC]. Autres regroupements : K sur [AC] avec AK = ⅔ AC, BG = ¾ BK ;
  J sur [BC] avec BJ = ⅔ BC, AG = ¾ AJ : (CI), (BK), (AJ) concourent en G. Lignes de niveau (l'expliquer : l'ensemble des points où une expression
  prend une valeur donnée) : A(0 ; 0), B(8 ; 0), C(2 ; 6), G(3 ; 3) ; MA² + MB² + 2MC² = 4MG² + 72 ; niveau 108 : cercle de centre G et de rayon 3 ; niveau 72 : G ;
  niveau 60 : vide. Somme des coefficients nulle : MA² + MB² − 2MC² = 4 MC·CI + CA² + CB² = 4 MC·CI + 112 (CA² = 40, CB² = 72, CI² = 40) : niveau 112 :
  la perpendiculaire à (CI) en C ; niveau 32 : CM·CI = 20 = ½ CI² : la médiatrice de [CI]. Figure : le triangle et les trois droites, sans G nommé.
- **S2 P04 « Le point de Fermat »** — Fermat, XVIIe siècle, propose à Torricelli de trouver le point dont la somme des distances aux trois sommets est la
  plus petite. Outils expliqués : vecteur unitaire (norme 1) ; pour tout vecteur v et tout vecteur unitaire u, v·u ≤ ‖v‖. Lemme : u, v, w unitaires faisant deux à deux 120° :
  ‖u + v + w‖² = 3 + 6 × (−1/2) = 0, donc u + v + w = 0. F intérieur au triangle, d'où l'on voit les trois côtés sous 120° ; u, v, w unitaires de même
  direction et sens que FA, FB, FC : FA·u = FA. MA ≥ MA·u = MF·u + FA ; en ajoutant : MA + MB + MC ≥ FA + FB + FC pour tout M. Exemple, trois villes
  à relier par un réseau de routes le plus court possible passant par un carrefour (unité 1 km) : A(0 ; 4), B(−3 ; 0), C(3 ; 0) ; F(0 ; √3) : vérifier les cosinus −1/2
  (FB·FC = −6, FB = FC = 2√3 ; FA = 4 − √3) ; total 4 + 3√3 ≈ 9.20 km, contre AB + AC = 10 km et ≈ 9.23 km au centre de gravité (0 ; 4/3). Quand un angle du triangle
  atteint 120° (Â ≥ 120°) : v, w unitaires de AB, AC : ‖v + w‖² = 2 + 2 cos Â ≤ 1 ; MB·v = MA·v + AB, MC·w = MA·w + AC ; MA·(v + w) ≥ −MA‖v + w‖ ≥ −MA ; donc
  MA + MB + MC ≥ AB + AC : le meilleur point est A. Exemple A(0 ; 1), B(−3 ; 0), C(3 ; 0) : cos Â = −0.8 ; minimum 2√10 ≈ 6.32. On ne demande pas l'unicité, ni la construction de F
  (dire en une phrase qu'on admet que F existe si les trois angles sont inférieurs à 120°). Figure : le triangle, F et les trois angles de 120° marqués.
