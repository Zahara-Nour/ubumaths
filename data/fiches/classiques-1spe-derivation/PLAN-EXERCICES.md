# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats contrôlés par sympy le 2026-12-24 ; à revérifier dans
`assert_all.py` ; signaler toute erreur.

## Fiche « Dérivation · Grands classiques » → `classiques/`

Catégorie `application`. S1 « Approcher un nombre » (C06, C01), S2 « Tangentes et courbes » (C02, C03, C05), S3 « Un
problème de maximum » (C04).

- **C06 « Calculer sans machine »** (A) — f(x) = √x : f(1 + h) ≈ f(1) + f′(1)h donne √(1 + h) ≈ 1 + h/2 pour h proche de 0.
  √1.02 ≈ 1.01 ; √0.98 ≈ 0.99. Erreur, pour h ≥ 0 : 1 + h/2 − √(1 + h) = (h²/4)/(1 + h/2 + √(1 + h)) (partir de
  (1 + h/2)² = 1 + h + h²/4 et de la quantité conjuguée), donc 0 ≤ erreur ≤ h²/8. Pour √1.02 : erreur ≤ 0.00005.
  √50 = 7√(1 + 1/49) ≈ 7 + 1/14 ≈ 7.0714, erreur ≤ 7 × (1/49)²/8 = 1/2744 < 0.0004. √26 = 5√1.04 ≈ 5.1, erreur ≤ 0.001.
  Même méthode : (1 + h)³ ≈ 1 + 3h (écart exact 3h² + h³ ; 1.01³ = 1.030301, trois hausses de 1 % font à peu près 3 %) ;
  1/(1 + h) ≈ 1 − h (écart exact h²/(1 + h) ; 1/1.02 ≈ 0.98). Taux moyen : deux hausses égales de taux t donnant +4 % en
  tout : t ≈ 2 %, valeur exacte √1.04 − 1 ≈ 1.98 %. Piège à montrer : h = 3 donne 2.5 au lieu de 2 (h doit être petit).
- **C01 « La méthode de Newton »** (A) — Légende de la duplication du cube (doubler un autel cubique) : arête ∛2 pour un cube
  de volume 2. f(x) = x³ − 2 sur ]0 ; +∞[, croissante ; la solution α de f(x) = 0 est ∛2, et 1 < α < 2. Tangente au point
  d'abscisse a > 0 : y = 3a²x − 2a³ − 2 ; elle coupe l'axe des abscisses en a − f(a)/f′(a) = (2a³ + 2)/(3a²). x_0 = 2 ;
  x_1 = 3/2 ; x_2 = 35/27 ≈ 1.2963 ; x_3 ≈ 1.260932 ; x_4 ≈ 1.259922 ; x_5 ≈ 1.25992105. Courbe au-dessus de la
  tangente : f(x) − (3a²x − 2a³ − 2) = (x − a)²(x + 2a) ≥ 0. Donc f(x_{n+1}) ≥ 0, donc x_n ≥ α pour tout n ; et
  x_{n+1} − x_n = −f(x_n)/f′(x_n) ≤ 0 : décroissante. Python : `newton(n)` à compléter. Contrôle : 1.25992³ < 2 < 1.25993³ donc
  1.25992 < α < 1.25993. Figure (`courbe`) : la courbe et la tangente au point d'abscisse 2, sans donner x_1 en chiffres.
- **C02 « Le miroir parabolique »** (A) — Parabole y = x²/4, F(0 ; 1), M d'abscisse a ≠ 0. D'abord a = 4 : M(4 ; 4),
  tangente y = 2x − 4, T(0 ; −4) sur l'axe des ordonnées, FM = FT = 5. Puis a quelconque : tangente y = (a/2)x − a²/4,
  T(0 ; −a²/4), FT = 1 + a²/4, FM² = a² + (a²/4 − 1)² = (a²/4 + 1)² : FMT isocèle en F. Loi de la réflexion (énoncé) : le
  rayon qui arrive et le rayon réfléchi font le même angle avec la tangente. Rayon arrivant parallèle à l'axe : angles
  correspondants (l'axe et le rayon sont parallèles, la tangente les coupe), puis triangle isocèle : le rayon réfléchi
  passe par F, quel que soit M. Cas a = 0 : le rayon arrive selon l'axe et repart sur lui-même. Généraliser à y = kx², k > 0 :
  foyer F(0 ; 1/(4k)), T(0 ; −ka²), FM = FT = ka² + 1/(4k). Antenne de 80 cm de diamètre et 10 cm de profondeur :
  k = 1/160, tête de réception à 40 cm du fond. Figure : parabole, tangente en M, F, T, rayon vertical, avec angles à comparer.
- **C03 « Les tangentes à l'hyperbole »** (A) — f(x) = 1/x sur ]0 ; +∞[, tangente au point M d'abscisse a : y = −x/a² + 2/a ;
  coupe les axes en A(2a ; 0) et B(0 ; 2/a). Aire de OAB = 2, la même pour tout a. M est le milieu de [AB] : construction de la
  tangente à la règle sans calculer de pente. Courbe au-dessus : 1/x − (2/a − x/a²) = (x − a)²/(a²x) ≥ 0. Segment [AB] le plus
  court : AB² = 4a² + 4/a² = 4(a − 1/a)² + 8, minimum 2√2 pour a = 1. Prolongement : y = k/x, k > 0 : aire 2k. Figure :
  hyperbole, deux tangentes et leurs triangles.
- **C05 « Le centre de symétrie d'une cubique »** (A) — f(x) = x³ − 3x² + 1. f′(x) = 3x² − 6x, tableau de variations : maximum local
  1 en 0, minimum local −3 en 2. f′ est minimale en 1 (−3) : Ω(1 ; −1), là où la pente est la plus petite. f(1 + h) = h³ − 3h − 1,
  donc f(1 + h) + f(1 − h) = −2 = 2f(1) : Ω est le milieu des points d'abscisses 1 − h et 1 + h, d'où la symétrie (expliquer la
  traduction). g(h) = f(1 + h) − f(1) = h³ − 3h est impaire. Tangente en Ω : y = −3x + 2 ; f(x) − (−3x + 2) = (x − 1)³ : la
  courbe traverse sa tangente. Cas général f(x) = ax³ + bx² + cx + d, a ≠ 0 : x_0 = −b/(3a), f(x_0 + h) = ah³ + f′(x_0)h + f(x_0),
  donc toute cubique a un centre de symétrie. Dans la variante autonome, le cas général reste guidé d'une phrase. La figure
  ne nomme pas Ω dans l'énoncé.
- **C04 « Le plus grand cylindre dans une sphère »** (A) — Problème étudié par Kepler (tonneaux, 1615). Sphère de rayon 6 cm, cylindre
  inscrit de hauteur x (0 < x < 12), rayon de base r : r² = 36 − x²/4 (Pythagore dans la coupe). V(x) = π(36x − x³/4) ;
  V′(x) = π(36 − 3x²/4) ; maximum pour x = 4√3 ≈ 6.93, r = 2√6 ≈ 4.90, V = 96√3 π ≈ 522.4 cm³. Sphère : 288π ≈ 904.8 ; rapport √3/3 ≈
  57.7 %. Rapport diamètre/hauteur = √2. Rayon R quelconque : x = 2R/√3, toujours √3/3 et √2. Figure : coupe par un plan
  contenant l'axe (cercle et rectangle), triangle rectangle repéré.

## Fiche « Dérivation · Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. S1 « Vers la Terminale » (P01, P02), S2 « Au-delà du programme » (P03, P04).

- **S1 P01 « Le trajet du maître-nageur »** (A) — Outil expliqué : si u est dérivable et strictement positive, (√u)′ = u′/(2√u) ; le
  justifier par le taux de variation : (√u(x+h) − √u(x))/h = (u(x+h) − u(x))/h × 1/(√u(x+h) + √u(x)). Dire que c'est un cas
  de la dérivée d'une fonction composée, vue en Terminale. Entraînement : √(x² + 1) → x/√(x² + 1). Problème : rivage
  rectiligne, le maître-nageur M à 10 m du rivage sur le sable, la personne à secourir N à 36 m du rivage dans l'eau, décalage
  de 39 m le long du rivage ; il court à 4.8 m/s, nage à 2 m/s (avec des palmes). x = distance entre le pied de M et le point
  d'entrée, 0 ≤ x ≤ 39. t(x) = √(x² + 100)/4.8 + √((39 − x)² + 1296)/2. t′(x) = x/(4.8√(x² + 100)) − (39 − x)/(2√((39 − x)² + 1296)).
  Signe : pour x > 0, x/√(x² + 100) = 1/√(1 + 100/x²) croît ; de même (39 − x)/√(…) décroît ; donc t′ est
  croissante ; t′(24) = 0 (24/26 = 12/13, 15/39 = 5/13). Minimum en 24 m : 299/12 ≈ 24.92 s ; ligne droite (x = 390/46 ≈ 8.48) ≈
  26.33 s ; nage la plus courte (x = 39) ≈ 26.39 s. t′(x) = 0 équivaut à sin i/4.8 = sin r/2 (i et r : angles avec la
  perpendiculaire au rivage) : loi de Snell-Descartes, sin i/sin r = v₁/v₂. Lumière (principe de Fermat, admis) : air → eau,
  v₁/v₂ ≈ 1.33, i = 30° donne r ≈ 22°. Figure : vue de dessus, i et r repérés.
- **S1 P02 « Au-dessus de ses tangentes »** — Outils expliqués : dérivée seconde f″ (dérivée de f′) ; fonction **convexe** : courbe au-dessus
  de toutes ses tangentes (en Terminale, définition par les cordes, équivalence admise) ; concave. Entraînement : x² :
  x² − (2ax − a²) = (x − a)². Preuve : si f″ ≥ 0 sur I, g(x) = f(x) − f(a) − f′(a)(x − a), g′(x) = f′(x) − f′(a), f′ croissante,
  donc g décroît avant a, croît après, g(a) = 0, g ≥ 0. Applications : 1/x sur ]0 ; +∞[, f″ = 2/x³ > 0 ; x⁴ : x⁴ ≥ 4x − 3 pour tout réel x ;
  √x : f″ = −1/(4x√x) < 0 (dériver 1/(2√x) comme un inverse), concave : √x ≤ (x + 1)/2, puis x = a/b donne √(ab) ≤ (a + b)/2 (a, b > 0).
  Point d'inflexion : f(x) = x³ − 6x² + 9x, f″ = 6x − 12, change de signe en 2 ; tangente y = −3x + 8 ; f(x) − (−3x + 8) =
  (x − 2)³ : la courbe traverse.
- **S2 P03 « Le théorème de Rolle et les accroissements finis »** — Admis : la courbe d'une fonction dérivable sur [a ; b] se trace sans
  lever le crayon ; elle a un point le plus haut et un point le plus bas. Rolle (f(a) = f(b) ⇒ il existe c dans ]a ; b[ avec f′(c) = 0) :
  si le maximum ou le minimum est atteint entre a et b, nombre dérivé nul en un extremum ; sinon f est constante. Exemple :
  x(x − 4)² sur [0 ; 4], c = 4/3. Contre-exemple : |x| sur [−1 ; 1]. Accroissements finis : g(x) = f(x) − f(a) − p(x − a), p = pente de la
  sécante ; g(a) = g(b) = 0 ; il existe c avec f′(c) = p (tangente parallèle à la sécante). x² : c = (a + b)/2 ; 1/x sur [1 ; 4] : p = −1/4,
  c = 2. Applications : f′ > 0 sur I ⇒ f strictement croissante (théorème admis en 1re) ; radar-tronçon : 75 km en 30 min, limite
  130 km/h : vitesse instantanée de 150 km/h à un instant au moins ; 1/(2√(x + 1)) < √(x + 1) − √x < 1/(2√x), donc
  0.00499 < √10001 − 100 < 0.005. Figure : courbe, sécante et tangente parallèle.
- **S2 P04 « La règle de L'Hôpital »** — Nommée d'après le marquis de L'Hôpital, auteur du premier manuel de calcul différentiel (1696), qui la
  devait à Jean Bernoulli. Expliquer la notation de limite et la forme 0/0. Règle simple : f(a) = g(a) = 0, dérivables, g′(a) ≠ 0 :
  f(x)/g(x) se rapproche de f′(a)/g′(a) (diviser haut et bas par x − a). (x² + x − 6)/(x² − 4) en 2 : 5/4, contrôlé en factorisant
  ((x + 3)/(x + 2)) ; (√x − 1)/(x³ − 1) en 1 : 1/6 ; (xⁿ − 1)/(xᵐ − 1) en 1 : n/m. Piège : (x + 1)/(x + 2) en 1 vaut 2/3, la règle
  donnerait 1 : ce n'est pas 0/0. Règle générale (g′(a) = 0, g et g′ non nulles près de a) : rappeler le théorème de Rolle dans l'énoncé
  (admis), φ(t) = f(t)g(x) − g(t)f(x) (nommer cette fonction k, pas φ) s'annule en a et en x, donc f(x)/g(x) = f′(c)/g′(c) avec c entre a
  et x. (x³ − 3x + 2)/(x² − 2x + 1) en 1 : f′/g′ = 3(x + 1)/2, limite 3, contrôle par (x − 1)²(x + 2) ;
  (2√x − x − 1)/(x − 1)² en 1 : f′/g′ = (1/√x − 1)/(2(x − 1)) = −1/(2√x(1 + √x)), limite −1/4.
