# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats à vérifier par le calcul ; signaler toute erreur.

## Fiche « Grands classiques » → `classiques/`

Catégorie `application`. S1 « Des limites en physique » (C01, C02), S2 « Tout près de 0 » (C03, C04).

- **C01 « La vitesse de la lumière, une limite infranchissable »** (A) — Électron de vitesse v ; x = v/c, 0 ≤ x < 1 ; c ≈ 3 × 10⁸ m/s.
  Énergie cinétique (Einstein), en MeV : E(x) = 0.511(1/√(1 − x²) − 1), 0.511 MeV étant l'énergie de masse de l'électron ;
  formule « classique » : C(x) = 0.511 x²/2. Tableau : x = 0.1 : 0.00257 et 0.00256 ; 0.5 : 0.079 et 0.064 ; 0.9 : 0.661 et
  0.207 ; 0.99 : 3.11 et 0.250 ; 0.999 : 10.9 et 0.255. E strictement croissante (comparer deux images, sans dériver). Limite en 1
  (x < 1) : +∞, asymptote verticale x = 1 : aucune énergie finie ne donne la vitesse c. Limite de C en 1 : 0.2555, le modèle
  classique ne voit pas l'obstacle. Accord aux petites vitesses : avec s = √(1 − x²), 1/s − 1 = (1 − s)/s = x²/(s(1 + s)), donc
  E(x)/x² = 0.511/(s(1 + s)) → 0.511/2 en 0, et E(x)/C(x) → 1. Dans l'autre sens : pour une énergie y ≥ 0, x = V(y) = √(1 − 1/(1 + y/0.511)²) ;
  limite 1 en +∞, asymptote horizontale. y = 0.511 : x = √3/2 ≈ 0.866, alors que C(x) = 0.511 donnerait √2 > 1. Au LEP (CERN, en 2000),
  des électrons de 104 500 MeV : g = 1 + y/0.511 ≈ 204 502 ; la calculatrice affiche x = 1 ou presque ; 1 − x = (1/g²)/(1 + x), donc
  1/(2g²) ≤ 1 − x ≤ 1/g² ; c − v entre 0.0035 et 0.0072 m/s (valeur ≈ 0.0036, car 1 + x est très proche de 2) : moins d'un centimètre
  par seconde. Figure ```courbe``` de E et C au corrigé (ou à l'énoncé si elle ne donne pas la limite). Guidée : le tableau est
  à compléter en partie. Autonome : limites de E et de V, interprétation ; montrer que E(x)/C(x) → 1 en 0 ; LEP.
- **C02 « La lentille convergente »** (A) — Distance focale f0 (en mm) ; objet à la distance x devant la lentille, image nette à la distance
  y derrière, 1/x + 1/y = 1/f0 (donnée). Appareil photo, f0 = 50, x > 50 : y = I(x) = 50x/(x − 50) = 50 + 2 500/(x − 50). Décroissante.
  Limite en +∞ : 50 (asymptote horizontale : les objets lointains se forment dans le plan focal) ; limite en 50 (x > 50) : +∞
  (asymptote verticale : l'image part à l'infini ; dans l'autre sens, une ampoule placée au foyer donne un faisceau parallèle :
  principe du phare). Un objet passe de 450 mm à l'infini : I(450) = 56.25, le capteur se déplace de 6.25 mm au plus.
  « À l'infini » en pratique : I(x) − 50 ≤ 0.1 dès que x ≥ 25 050 mm, soit environ 25 m. Distance objet-écran D(x) = x + I(x) = x²/(x − 50) :
  limites +∞ en 50 et en +∞ ; D(x) − 200 = (x − 100)²/(x − 50) ≥ 0, minimum 200 = 4 f0 pour x = 100, image alors à 100 mm, de la taille
  de l'objet (le rapport des tailles est I(x)/x) : si l'écran est à moins de 4 f0 de l'objet, pas d'image nette. Loupe, 0 < x < 50 : I(x) < 0,
  image virtuelle du côté de l'objet, à la distance L(x) = 50x/(50 − x) ; limite +∞ en 50 (x < 50), limite 0 en 0 ; grossissement
  L(x)/x = 50/(50 − x) : 2 pour x = 25, 5 pour x = 40, limite +∞ en 50. Figure ```figure``` à l'énoncé : objet, lentille, foyers, trois rayons,
  image (lettres, aucune valeur) ; courbe de I des deux côtés de 50 au corrigé. Autonome : f0 quelconque, limites de part et d'autre
  de f0, minimum 4 f0 de la distance objet-écran.
- **C03 « sin(1/x) n'a pas de limite en 0 »** (A) — f(x) = sin(1/x), x > 0. Piège : f(1/(10π)) = f(1/(100π)) = f(1/(1 000π)) = 0, on
  conjecture la limite 0. Mais f(1/(π/2 + 2kπ)) = 1 pour tout entier k ≥ 0. Zéros : 1/(kπ), k ≥ 1 ; 318 zéros dans [0.001 ; 1], une infinité dans
  ]0 ; 0.001[. Preuve par la définition : si f avait une limite finie ℓ, l'intervalle ]ℓ − 1/2 ; ℓ + 1/2[ contiendrait f(x) pour tout x
  assez proche de 0, donc à la fois 0 et 1, dont l'écart est 1 : impossible. Limite infinie exclue : −1 ≤ f(x) ≤ 1. En +∞ : pour t ≥ 0,
  t − t³/6 ≤ sin t ≤ t (admis) ; donc f(x) → 0 en +∞ et x f(x) → 1 (1 − 1/(6x²) ≤ x sin(1/x) ≤ 1). g(x) = x sin(1/x) : −x ≤ g(x) ≤ x, limite 0 en 0.
  On pose g(0) = 0 et h(0) = 0 avec h(x) = x² sin(1/x). Sur [0 ; +∞[ : taux de g entre 0 et x : sin(1/x), pas de limite, g non dérivable en 0 ; taux de h :
  x sin(1/x) → 0, h dérivable en 0 et h'(0) = 0, alors que la courbe oscille entre −x² et x². Énoncé : aucune courbe. Corrigé : courbe de f,
  et courbe de g entre les droites y = x et y = −x (tracer sur une fenêtre où le dessin reste juste). Autonome : limites en 0 et en
  +∞ de f, g ; dérivabilité en 0 de g et de h.
- **C04 « exp(−1/x), plus plate en 0 que toutes les puissances »** (A) — Pour x ≠ 0, u(x) = e^(−1/x) : limite 0 en 0 (x > 0), +∞ en 0 (x < 0),
  donc deux comportements ; limite 1 en +∞ et en −∞, asymptotes y = 1 et x = 0. Puis f(x) = e^(−1/x) si x > 0 et f(x) = 0 si x ≤ 0. f croissante sur
  ]0 ; +∞[ (comparer deux images), 0 < f(x) < 1. f(0.1) ≈ 4.5 × 10⁻⁵ ; f(x) < 10⁻⁶ sur ]0 ; 0.07]. Pour n ≥ 1, X = 1/x : f(x)/xⁿ = Xⁿ/e^X → 0
  en 0 (x > 0). Donc f(x) < xⁿ dès que x est assez proche de 0. Piège n = 10 : en x = 1/20, f ≈ 2.1 × 10⁻⁹ > x¹⁰ ≈ 9.8 × 10⁻¹⁴ ; en x = 1/50,
  f ≈ 1.9 × 10⁻²² < x¹⁰ ≈ 1.0 × 10⁻¹⁷. n = 1 : taux de variation en 0 des deux côtés, f'(0) = 0 : tangente horizontale. Contraste :
  x¹⁰/xⁿ ne tend vers 0 que pour n ≤ 9. Application, un fondu parfaitement doux : s(x) = f(x)/(f(x) + f(1 − x)) ; dénominateur > 0 pour tout x ;
  s(x) = 0 pour x ≤ 0, s(x) = 1 pour x ≥ 1 ; s(x) + s(1 − x) = 1, s(1/2) = 1/2 ; s(x)/xⁿ → 0 en 0 (x > 0) (le dénominateur tend vers e^(−1)) : aucune
  secousse au départ, ni à l'arrivée par symétrie. s(0.2) ≈ 0.023, s(0.3) ≈ 0.130. Courbes de f (avec x² et x³ près de 0) et de s au
  corrigé. Autonome : limites et asymptotes de u ; f(x)/xⁿ ; f'(0) ; s et sa douceur en 0.

## Fiche « Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. Une seule section, S1 « Vers le supérieur » (« Towards higher education »).

- **P01 « Les asymptotes obliques »** (A) — Définition : la droite y = ax + b est asymptote à la courbe de f en +∞ si f(x) − (ax + b) → 0 (de même en −∞) ;
  l'écart vertical entre courbe et droite tend vers 0. f(x) = (2x² + 3x − 1)/(x + 1) = 2x + 1 − 2/(x + 1), x ≠ −1 : asymptote y = 2x + 1 en +∞ et en −∞, courbe
  au-dessous si x > −1, au-dessus si x < −1 ; asymptote verticale x = −1 (−∞ à droite, +∞ à gauche). Trouver a et b sans les connaître :
  démontrer que y = ax + b est asymptote en +∞ si et seulement si f(x)/x → a et f(x) − ax → b (sens direct : f(x)/x = a + b/x + (f(x) − ax − b)/x).
  g(x) = √(x² + 4x + 5) (définie sur ℝ : (x + 2)² + 1) : en +∞, a = 1, forme indéterminée levée par l'expression conjuguée,
  g(x) − x = (4x + 5)/(g(x) + x) → 2, asymptote y = x + 2 ; en −∞, √(x²) = −x, a = −1, g(x) + x = (4x + 5)/(g(x) − x) → −2, asymptote y = −x − 2. Courbe au-dessus des
  deux : g(x)² − (x + 2)² = 1 > 0, donc g(x) > |x + 2|. Quand il n'y en a pas : x² (quotient +∞) ; h(x) = x + √x (h(x)/x → 1 mais h(x) − x → +∞) ;
  k(x) = x + sin x (quotient → 1, k(x) − x n'a pas de limite, preuve par les valeurs en nπ et π/2 + 2nπ). Bilan : « branches infinies ». Courbes au corrigé (f, g et leurs
  asymptotes). Autonome : définition et critère donnés (critère admis), les fonctions f, g, h.
- **P02 « La définition de la limite avec ε »** — Un défi à deux joueurs : le premier choisit une marge ε > 0, le second répond par une distance δ > 0. Définition :
  f a pour limite ℓ en a si, pour tout ε > 0, il existe δ > 0 tel que, pour tout x du domaine différent de a : |x − a| < δ entraîne |f(x) − ℓ| < ε. Lire |x − a| < δ comme
  une distance ; inégalité triangulaire rappelée ; δ dépend de ε. (1) 3x − 1 en 2, ℓ = 5 : ε = 0.01, puis δ = ε/3. (2) x² en 3, ℓ = 9 :
  |x² − 9| = |x − 3| |x + 3| ; si |x − 3| < 1 alors |x + 3| < 7 ; δ = le plus petit de 1 et ε/7. Usage : une plaque carrée de 9 dm² à 0.07 dm² près : côté 3 dm à
  0.01 dm près, soit 1 mm. (3) √x en 0 : δ = ε². (4) Une fonction en escalier, 0 si x < 0 et 1 si x ≥ 0 : pas de limite en 0 ; avec ε = 1/2, les
  points −δ/2 et δ/2 donnent |ℓ| < 1/2 et |1 − ℓ| < 1/2, donc 1 < 1. (5) Unicité : si ℓ < ℓ', prendre ε = (ℓ' − ℓ)/2 et le plus petit des deux δ :
  ℓ' − ℓ < 2ε = ℓ' − ℓ, absurde. (6) Limite d'une somme : ε/2 pour chacune. (7) En +∞ : pour tout ε > 0, il existe A tel que x > A entraîne |f(x) − ℓ| < ε ;
  (2x + 1)/(x + 3) − 2 = −5/(x + 3), pour x > 0 : A = 5/ε convient. Figure à l'énoncé : une courbe, la bande de largeur 2ε et la bande de largeur 2δ.
  Une phrase d'histoire : cette définition s'est fixée au XIXe siècle.
