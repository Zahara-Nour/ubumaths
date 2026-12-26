# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats à vérifier par le calcul ; signaler toute erreur.

## Fiche « Grands classiques » → `classiques/`

Catégorie `application`. S1 « Utiliser la convexité » (C01, C02), S2 « Dériver encore et encore » (C03).

- **C01 « Raccorder deux voies ferrées parallèles »** (A) — Deux voies parallèles distantes de 4 m : la voie 1 est la demi-droite y = 0,
  x ≤ 0 ; la voie 2 est y = 4, x ≥ 40 (mètres). Raccord : courbe d'une fonction f sur [0 ; 40], sans cassure ni angle : f(0) = 0,
  f′(0) = 0, f(40) = 4, f′(40) = 0. Figure d'énoncé : les deux voies seules, sans le raccord (repère non orthonormé : le dire).
  1) f(x) = ax³ + bx² + cx + d : c = d = 0, puis 1 600a + 40b = 4/40 après simplification (64 000a + 1 600b = 4 ; 4 800a + 80b = 0) ;
  b = −60a ; a = −1/8 000, b = 3/400 ; f(x) = x²(60 − x)/8 000. 2) f′(x) = 3x(40 − x)/8 000 ≥ 0 ; f″(x) = 3(20 − x)/4 000 ; convexe sur
  [0 ; 20], concave sur [20 ; 40], inflexion I(20 ; 2) ; pente maximale f′(20) = 0.15 (15 %), atteinte en I ; tangente y = 0.15x − 1 ;
  f(x) − (0.15x − 1) = −(x − 20)³/8 000 : la courbe traverse sa tangente. Tracer (corrigé : figure avec voies, raccord, I, tangente).
  3) Le confort. Le train avance de façon que x = vt, v constante (en m/s ; on néglige la différence entre x et la distance parcourue).
  Position latérale y(t) = f(vt) ; par composition y′(t) = v f′(vt), y″(t) = v² f″(vt) : l'accélération latérale. À v = 10 m/s : 1.5 m/s²
  à l'entrée, −1.5 à la sortie, alors qu'elle est nulle sur les voies : saut brusque, une secousse. Raccord de longueur L :
  f_L(x) = 12x²/L² − 8x³/L³, |f_L″| maximale aux extrémités, 24/L² ; à 10 m/s l'accélération vaut au plus 2 400/L² ; au plus 1 m/s² dès que
  L ≥ √2 400 ≈ 48.99, soit 49 m au mètre supérieur. 4) Supprimer la secousse : g(x) = 4(10s³ − 15s⁴ + 6s⁵) avec s = x/40 (donnée).
  g(0) = 0, g(40) = 4, g′(x) = 3s²(1 − s)², nulle aux deux bouts ; g″(x) = (3/20) s(1 − s)(1 − 2s), nulle aux deux bouts : plus de saut ;
  même point d'inflexion I(20 ; 2) ; maximum de |g″| en s = (3 ± √3)/6 (dérivée de s − 3s² + 2s³ : 1 − 6s + 6s²), valeur √3/120 ≈ 0.01443 < 0.015 :
  plus doux et sans accélération plus forte. Autonome : trouver le raccord de degré 3 ; inflexion et pente maximale ; secousse ;
  comparer avec g.
- **C02 « L'inégalité des moyennes pour n nombres »** (A) — Preuve de George Pólya. 1) f(x) = eˣ convexe sur ℝ, tangente en 0 : eˣ ≥ 1 + x ;
  égalité seulement en 0 (variations de eˣ − 1 − x). 2) a_1, …, a_n > 0, m leur moyenne arithmétique, P leur produit. x = a_i/m − 1 :
  e^(a_i/m − 1) ≥ a_i/m. Multiplier les n inégalités (membres positifs : le dire) : somme des exposants n − n = 0, donc 1 ≥ P/mⁿ, P ≤ mⁿ. Égalité si et
  seulement si tous les a_i valent m (si l'un diffère de m, une inégalité est stricte, et tous les membres sont strictement positifs).
  3) Moyenne géométrique : t ↦ tⁿ continue, strictement croissante sur [0 ; +∞[, nulle en 0, limite +∞ : unique g > 0 avec gⁿ = P. Alors
  g ≤ m (croissance). Exemple : 1, 4, 16 : P = 64, g = 4, m = 7. 4) Applications. a) Pavé droit d'arêtes a, b, c, somme des douze arêtes
  48 cm : a + b + c = 12, V ≤ 64 cm³, atteint seulement par le cube d'arête 4 cm. b) Pavé d'aire totale 24 cm² : ab + bc + ca = 12, V² = (ab)(bc)(ca) ≤ 4³,
  V ≤ 8 cm³, atteint seulement si ab = bc = ca = 4, donc le cube d'arête 2 cm. c) Trois évolutions successives +30 %, −10 %, −20 % : moyenne des
  taux nulle, produit 1.3 × 0.9 × 0.8 = 0.936 : baisse de 6.4 %. Général : des évolutions de taux non tous nuls, de moyenne nulle
  (coefficients strictement positifs), font toujours baisser. d) Sans dériver : x > 0, x² + 2/x = x² + 1/x + 1/x ≥ 3, minimum 3 atteint seulement en 1.
  Autonome : démontrer eˣ ≥ 1 + x, l'inégalité avec l'idée de poser x = a_i/m − 1, le cas d'égalité, puis le pavé d'aire fixée et x² + 2/x.
- **C03 « Conjecturer et démontrer une dérivée n-ième »** (A) — f⁽ⁿ⁾ : on dérive n fois ; f⁽⁰⁾ = f. 1) f(x) = x eˣ : f′ = (x + 1)eˣ, f″ = (x + 2)eˣ,
  f‴ = (x + 3)eˣ ; conjecture (x + n)eˣ ; récurrence. 2) C_n courbe de f⁽ⁿ⁾ : la dérivée de f⁽ⁿ⁾ est f⁽ⁿ⁺¹⁾ ; minimum en −(n + 1), valeur −e^(−(n + 1)) ; le
  point le plus bas M_n est sur la courbe y = −eˣ ; f⁽ⁿ⁺²⁾ change de signe en −(n + 2) : concave avant, convexe après ; inflexion
  I_n(−(n + 2) ; −2e^(−(n + 2))), sur la courbe y = −2eˣ. Figure au corrigé : C_0, C_1, C_2, les trois M_n et y = −eˣ (fenêtre environ
  [−5 ; 0.8] × [−0.6 ; 1] ; quatre courbes, distinguées aussi par une étiquette). 3) Factorielle expliquée : n! = 1 × 2 × … × n, 0! = 1. g(x) = 1/x sur ]0 ; +∞[ :
  g′ = −1/x², g″ = 2/x³, g‴ = −6/x⁴ ; g⁽ⁿ⁾(x) = (−1)ⁿ n!/xⁿ⁺¹ ; récurrence. 4) h(x) = 1/(x(x + 1)) = 1/x − 1/(x + 1) sur ]0 ; +∞[ ; dérivée n-ième de
  1/(x + 1) : même forme (composition avec x + 1) ; h⁽ⁿ⁾(x) = (−1)ⁿ n!(1/xⁿ⁺¹ − 1/(x + 1)ⁿ⁺¹) ; h⁽³⁾(1) = −45/8 ; h⁽ⁿ⁾ a le signe de (−1)ⁿ, donc h, h″, h⁽⁴⁾… sont convexes et
  h′, h‴… concaves. Autonome : 1) x eˣ et le lieu des M_n ; 2) k(x) = x² eˣ : k⁽ⁿ⁾(x) = (x² + 2nx + n(n − 1))eˣ ; pour n ≥ 1, discriminant 4n : la courbe de k⁽ⁿ⁾
  coupe l'axe des abscisses en deux points −n − √n et −n + √n ; 3) h⁽ⁿ⁾, factorielle expliquée.

## Fiche « Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`, une seule section, « Vers le supérieur » (« Towards higher education »).

- **P01 « L'inégalité de Jensen »** (A) — 1) Deux points. f convexe sur I, a < b dans I, t dans [0 ; 1] : le point d'abscisse (1 − t)a + tb de la corde a
  pour ordonnée (1 − t)f(a) + t f(b) ; donc f((1 − t)a + tb) ≤ (1 − t)f(a) + t f(b). Dire « moyenne pondérée » : poids positifs de somme 1.
  2) Trois points sur la parabole y = x² : A(−1 ; 1), B(1 ; 1), C(2 ; 4), poids 1/4, 1/4, 1/2 : moyenne des abscisses 1, des ordonnées 5/2 ; G(1 ; 5/2) est au-dessus
  du point (1 ; 1) de la courbe. Figure : parabole, triangle, G (au corrigé). 3) Le théorème, f deux fois dérivable, f″ ≥ 0, poids p_1, …, p_n positifs de somme 1,
  m = p_1x_1 + … + p_nx_n (m est dans I : entre le plus petit et le plus grand des x_i). Tangente en m : f(x_i) ≥ f(m) + f′(m)(x_i − m) ;
  multiplier par p_i ≥ 0, additionner : le terme en f′(m) s'annule. Donc f(m) ≤ p_1f(x_1) + … + p_nf(x_n). Concave : sens contraire. Avec une
  variable aléatoire X prenant les valeurs x_i avec les probabilités p_i : f(E(X)) ≤ E(f(X)) (l'expliquer : E(f(X)) est la somme des p_i f(x_i)).
  4) Applications. a) f(x) = x² : (E(X))² ≤ E(X²) ; l'écart est la variance (la formule V(X) = E(X²) − (E(X))² se retrouve). b) f(x) = 1/x sur ]0 ; +∞[ :
  vitesses. Trois étapes de 60 km à 60, 90 et 180 km/h : 1 h + 2/3 h + 1/3 h = 2 h, vitesse moyenne 90 km/h, moyenne des vitesses 110 km/h. Général, n étapes
  de même longueur : vitesse moyenne n/(1/v_1 + … + 1/v_n) ≤ (v_1 + … + v_n)/n. c) Une ficelle de longueur L coupée en n morceaux de longueurs l_i, chacun plié en
  carré : aire totale (l_1² + … + l_n²)/16 ≥ L²/(16n), atteint quand les morceaux sont égaux ; et seulement dans ce cas
  (x² − (2mx − m²) = (x − m)²). d) f(x) = √x, concave sur ]0 ; +∞[ : moyenne des racines ≤ racine de la moyenne. Autonome : théorème (définitions
  données), puis b) et c).
- **P02 « Pourquoi la méthode de Newton double les décimales exactes »** — Rappel complet de la méthode : x_{n+1} est l'abscisse du point où la tangente
  en x_n coupe l'axe ; x_{n+1} = x_n − f(x_n)/f′(x_n) (à démontrer). 1) Observer : f(x) = x² − 2, x_0 = 2, x_{n+1} = (x_n + 2/x_n)/2 ; écarts avec √2 (tableau donné ou programme, module
  `decimal`, 60 chiffres) : 5.9 × 10⁻¹, 8.6 × 10⁻², 2.5 × 10⁻³, 2.1 × 10⁻⁶, 1.6 × 10⁻¹², 9.0 × 10⁻²⁵, 2.9 × 10⁻⁴⁹. 2) Le théorème. f deux fois dérivable sur [α ; b],
  f(α) = 0, f′ ≥ r > 0, 0 ≤ f″ ≤ M, a dans [α ; b], a′ (à nommer c) l'abscisse où la tangente en a coupe l'axe. a) f convexe : 0 = f(α) ≥ f(a) + f′(a)(α − a), donc c ≥ α ;
  et f(a) ≥ 0, donc c ≤ a. b) g(x) = f(x) − (f(a) + f′(a)(x − a)) − (M/2)(x − a)² : g″ = f″ − M ≤ 0, g concave, g(a) = g′(a) = 0, donc g ≤ 0. c) En x = α, avec
  f(a) = f′(a)(a − c) : 0 ≤ f′(a)(α − c) + (M/2)(a − α)². d) Donc 0 ≤ c − α ≤ K(a − α)² avec K = M/(2r). Commentaire : si K ≤ 1 et si l'écart est inférieur à 10⁻ᵖ,
  le suivant est inférieur à 10⁻²ᵖ. 3) Application : f(x) = eˣ + x − 3 sur [0 ; 1] : strictement croissante, f(0) = −2, f(1) = e − 2 > 0, unique α ; f(0.7) < 0 donc
  0.7 < α < 1 ; sur [α ; 1], f′ ≥ 2, 0 ≤ f″ ≤ e, K = e/4 < 1. x_0 = 1, e_n = x_n − α : par récurrence x_n dans [α ; 1], e_{n+1} ≤ e_n², e_n ≤ 0.3^(2ⁿ) ; e_4 < 4.4 × 10⁻⁹,
  e_5 < 1.9 × 10⁻¹⁷. x_5 ≈ 0.79205996843067700. La dichotomie, partie de [0 ; 1], divise l'amplitude par 2 à chaque étape : 56 étapes pour passer sous
  1.9 × 10⁻¹⁷. 4) Quand l'hypothèse manque : f(x) = x², α = 0, x_0 = 1 : x_{n+1} = x_n/2, x_n = 1/2ⁿ : l'écart est seulement divisé par 2 ; f′(0) = 0, aucun r > 0 ne convient.
  Ne pas noter l'écart e_n (confusion avec le nombre e) : `d_n`. Figure d'énoncé : ` ```courbe ` de f(x) = eˣ + x − 3 ou d'une convexe, une tangente, son point sur l'axe.
