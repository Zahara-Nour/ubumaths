# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats à vérifier par le calcul ; signaler toute erreur.

## Fiche « Grands classiques » → `classiques/`

Catégorie `application`. S1 « De l'équation à la courbe » (C01, C02), S2 « Histoires d'eau » (C03, C04, C05).

- **C01 « Le problème de De Beaune posé à Descartes »** (A) — Histoire admise : vers 1638, Florimond de Beaune propose à Descartes des
  problèmes « à l'envers » : retrouver une courbe quand on connaît ses tangentes ; Leibniz en publie une solution en 1684. Partie A,
  sous-tangente constante. f dérivable sur ℝ, f > 0, f′ > 0 ; M(x ; f(x)), H son projeté sur l'axe des abscisses, T le point où la tangente en M coupe
  l'axe : abscisse de T : x − f(x)/f′(x), donc TH = f(x)/f′(x) (la sous-tangente). On veut TH = 2 pour tout x : f′ = f/2, f(x) = C e^(x/2), C > 0 ; avec
  f(0) = 1, f(x) = e^(x/2). Tangente en 0 : passe par (−2 ; 0) ; en 2 : y = (e/2)x, passe par l'origine. Tracer la tangente en un point sans calculer de
  dérivée : reculer de 2 depuis H. Si f est décroissante (f′ < 0), T est de l'autre côté, TH = −f(x)/f′(x) = 2, f(x) = C e^(−x/2). Propriété : f(x + 2 ln 2) = 2 f(x).
  Partie B, un autre problème du même genre : la pente de la tangente en M(x ; y) vaut la moitié de x − y, soit y′ = −y/2 + x/2. Vérifier que
  g(x) = x − 2 est solution (donnée) ; toutes les solutions : x − 2 + C e^(−x/2). Par l'origine : C = 2, f(x) = x − 2 + 2e^(−x/2). f′(x) = 1 − e^(−x/2), minimum 0 en 0. L'écart avec
  la droite y = x − 2 tend vers 0 en +∞ (ne pas supposer « asymptote oblique » connue : dire « la courbe se rapproche de la droite »). Figure à l'énoncé
  (partie A) : une courbe croissante, M, H, T, la tangente, le segment TH marqué, aucune valeur ni nom de fonction. Corrigé : courbe de e^(x/2) avec les deux
  tangentes ; courbe de la partie B avec sa droite. Autonome : les deux problèmes, sans découpage.
- **C02 « L'équation y′ = y², qui explose en un temps fini »** (A) — y dérivable sur un intervalle I, y ≠ 0 sur I : z = 1/y vérifie z′ = −1, donc z(t) = −t + C et
  y(t) = 1/(C − t) ; réciproque vérifiée. y(0) = 1 : y(t) = 1/(1 − t) sur ]−∞ ; 1[ ; limite +∞ en 1 (t < 1), asymptote verticale t = 1. Aucune solution sur [0 ; +∞[ ne vaut 1 en 0 :
  si y en était une, y′ = y² ≥ 0, y croissante, y ≥ 1 donc ne s'annule pas, z(t) = 1 − t, et z(1) = 0, impossible pour z = 1/y. Comparer à y′ = y, y(0) = 1 : e^t, qui
  dépasse tout nombre mais existe à tout instant. y(0) = A > 0 : 1/A − t = 1/y, explosion à l'instant 1/A. y(0) = −1 : −1/(1 + t), définie sur [0 ; +∞[, limite 0, aucune explosion. La
  fonction nulle est solution. Méthode d'Euler expliquée en deux phrases (y(t + h) ≈ y(t) + h y(t)²), programme de 1 à N pas de 1/N depuis y(0) = 1 : valeur finale en t = 1 : ≈ 6.13 (N = 10), 30.4 (N = 100),
  193 (N = 1 000) : le programme rend toujours un nombre, mais il grandit sans limite quand N augmente : il ne « voit » pas l'explosion, il la trahit. Application : en 1960, trois
  chercheurs (von Foerster, Mora, Amiot) publient dans la revue Science un article qui place « la fin du monde » au 13 novembre 2026 : la population mondiale y
  suit presque l'équation N′ = k N². Modèle simplifié : N(t) = 200/(2027 − t), en milliards, t l'année ; N′ = N²/200. Valeurs : 1700 : 0.61 ; 1800 : 0.88 ; 1900 : 1.57 ; 1960 : 2.99 ;
  valeurs observées (ordre de grandeur, à donner) : 0.6 ; 1.0 ; 1.6 ; 3.0. Puis 2000 : 7.4 (observé 6.1), 2020 : 28.6 (observé 7.8) : le modèle est bon jusqu'en 1960, faux ensuite.
  Le temps de doublement à partir de l'année t est (2027 − t)/2 : 163.5 ans en 1700, 33.5 ans en 1960 ; pour l'exponentielle, il est constant. Aucune figure à l'énoncé ; courbes de 1/(1 − t), e^t et −1/(1 + t)
  au corrigé. Autonome : solutions non nulles, instant d'explosion selon y(0), impossibilité sur [0 ; +∞[, population (sans Python).
- **C03 « La cuve d'eau salée »** (A) — Cuve de 1 000 L d'eau pure ; entre 20 L/min d'eau salée à 5 g/L ; le mélange, supposé homogène, sort à 20 L/min. Q(t) : masse de sel en
  grammes, t en minutes. Bilan entre t et t + h : Q(t + h) − Q(t) ≈ 100h − 20h × Q(t)/1 000 ; en divisant par h et en faisant tendre h vers 0 : Q′ = 100 − Q/50. Solution constante 5 000 ; Q(t) = 5 000(1 − e^(−t/50)).
  Croissante, limite 5 000 g, soit 5 g/L. Concentration 4 g/L : t = 50 ln 5 ≈ 80.5 min. Rinçage : la cuve est à 5 g/L, on fait entrer 20 L/min d'eau pure : Q′ = −Q/50,
  Q(t) = 5 000 e^(−t/50) ; sous 0.1 g/L (Q ≤ 100) : t ≥ 50 ln 50 ≈ 195.6 min, soit environ 3 912 L d'eau pure, près de quatre fois le volume de la cuve. Dernière partie, sorties plus lentes : toujours 5 000 g
  au départ dans 1 000 L, 20 L/min d'eau pure entrent, 10 L/min sortent ; volume 1 000 + 10t ; Q′ = −10Q/(1 000 + 10t) = −Q/(100 + t). Poser P(t) = (100 + t)Q(t) : P′ = 0, P constante, Q(t) = 500 000/(100 + t). La cuve
  contient au plus 2 000 L : pleine à t = 100, Q = 2 500 g, concentration 1.25 g/L. Avec 20 L/min à la sortie, après 100 min : 5e^(−2) ≈ 0.68 g/L ; comparer (même volume d'eau pure
  utilisé : 2 000 L). Courbe de Q (et sa limite) au corrigé. Autonome : établir l'équation, les trois situations.
- **C04 « La goutte de pluie et sa vitesse limite »** (A) — Goutte qui tombe de 1 000 m, sans vitesse au départ ; v(t) en m/s, t en s, g = 9.8 m/s². Sans air : v′ = 9.8, v = 9.8t, distance 4.9t² ; au sol pour
  t = 100/7 ≈ 14.3 s, v = 140 m/s = 504 km/h. Or une grosse goutte arrive au sol à environ 7 m/s (≈ 25 km/h). Modèle 1, frottement proportionnel à la vitesse : v′ = 9.8 − 1.4v ; solution constante 7 ;
  v(t) = 7(1 − e^(−1.4t)) ; croissante, limite 7. Distance d(t) = 7t − 5(1 − e^(−1.4t)). 99 % de la vitesse limite (6.93 m/s) : t = ln(100)/1.4 ≈ 3.29 s, d ≈ 18.1 m. Modèle 2, plus fidèle pour une goutte de cette taille, frottement
  proportionnel au carré de la vitesse : v′ = 9.8 − 0.2v² ; la constante 7 est solution : c'est la même vitesse limite. Admettre 0 ≤ v < 7 ; poser u = (7 − v)/(7 + v) : u′ = −14v′/(7 + v)² = −2.8u, u(0) = 1, u = e^(−2.8t),
  v(t) = 7(1 − e^(−2.8t))/(1 + e^(−2.8t)). Limite 7. 99 % : u = 0.07/13.93 = 1/199, t = ln(199)/2.8 ≈ 1.89 s. Distance : d₂(t) = 7t + 5 ln(1 + e^(−2.8t)) − 5 ln 2 (à vérifier par dérivation, ou forme u′/u), ≈ 9.8 m à cet instant.
  Conclusion : après une dizaine ou une vingtaine de mètres, la goutte tombe à vitesse constante ; la hauteur du nuage n'y change rien. Courbes de v (deux modèles, limite 7, et 9.8t au début) au corrigé. Autonome : trois modèles, comparer.
- **C05 « La vidange d'un réservoir »** (A) — Loi de Torricelli (XVIIe siècle) : l'eau sort par un petit trou au fond à la vitesse √(2gh), h hauteur d'eau. Cylindre, h(0) = 2.5 m, section du réservoir 2 500 fois celle du trou
  (diamètres 1 m et 2 cm), g = 9.8 : vitesse de sortie au départ √49 = 7 m/s. Pendant une petite durée, le volume perdu par le réservoir est celui qui sort : h′ = −(1/2 500)√(19.6 h) (t en secondes). Tant que h > 0,
  z = √h vérifie z′ = h′/(2√h) = −√19.6/5 000 ; donc z(t) = √2.5 − (√19.6/5 000)t, h(t) = 2.5(1 − t/T)², T = 5 000√(2.5/19.6) = 5 000 × 5/14 = 12 500/7 ≈ 1 786 s, soit 29 min 46 s. Sur [0 ; T] seulement. Moitié de la hauteur : t = T(1 − 1/√2) ≈ 523 s, moins du tiers de T ; à T/2, il
  reste h = 0.625 m, le quart. Si le débit restait celui du départ, le réservoir serait vide en 2 500 × 2.5/7 ≈ 893 s = T/2 : deux fois plus vite. Un réservoir vide ne dit pas quand il s'est vidé : pour tout T₀ ≥ 0, la fonction égale à c(T₀ − t)² si t < T₀ et à 0 si t ≥ T₀,
  avec c = 2.5/T², est dérivable en T₀ (taux de variation des deux côtés) et vérifie l'équation sur [0 ; +∞[ : même état final (vide), passés différents. Dernière partie, la clepsydre : quelle forme pour que le niveau baisse à vitesse constante ? À la hauteur h, le rayon est r ;
  aire πr², trou d'aire s : πr² × w = s√(19.6h), w vitesse de baisse. r⁴ est donc proportionnel à h : h = c′r⁴ (noter la constante autrement). Avec r = 0.2 m pour h = 0.4 m : h = 250r⁴. Baisse de 10 cm par heure (w = 1/36 000 m/s) : √(19.6 × 0.4) = 2.8,
  s = π × 0.04/(36 000 × 2.8) ≈ 1.25 × 10⁻⁶ m², soit 1.25 mm² ; elle mesure 4 heures avec des graduations régulières. Rayon à mi-hauteur : 0.2 × (1/2)^(1/4) ≈ 0.168 m. Schéma du réservoir à l'énoncé (```figure```) : cylindre vu de face, niveau h, jet ; courbe de h et droite « débit constant » au corrigé, et
  profil de la clepsydre (h = 250r⁴). Autonome : temps de vidange, comparaison au débit constant, clepsydre.

## Fiche « Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. S1 « Vers le supérieur » (P01, P02), S2 « Au-delà du programme » (P03, P04).

- **P01 « Le ressort et l'équation y″ + ω²y = 0 »** (A) — Une masse m accrochée à un ressort de raideur k : m y″ = −k y (y écart à l'équilibre). m = 0.2 kg, k = 20 N/m : y″ + 100y = 0, ω = 10. Expliquer ce qu'est une équation du second ordre : l'inconnue est une
  fonction deux fois dérivable, et il faut deux données de départ, position et vitesse. (1) Vérifier que t ↦ cos(ωt), sin(ωt), puis A cos(ωt) + B sin(ωt) sont solutions. (2) Toutes les solutions : l'énergie E = y′² + ω²y² a pour dérivée 2y′(y″ + ω²y) = 0 ; elle est constante. Si y(0) = 0 et
  y′(0) = 0, alors E = 0, une somme de deux carrés nulle, y = 0. Pour y quelconque, w(t) = y(t) − y(0) cos(ωt) − (y′(0)/ω) sin(ωt) est solution avec w(0) = w′(0) = 0, donc nulle. (3) y(0) = 3 cm, y′(0) = 40 cm/s : y = 3 cos(10t) + 4 sin(10t). Énergie : y′² + 100y² = 2 500, donc −5 ≤ y ≤ 5.
  Formule rappelée dans l'énoncé : cos(a − b) = cos a cos b + sin a sin b. Il existe un réel c avec cos c = 3/5, sin c = 4/5 (c ≈ 0.927 rad) : y = 5 cos(10t − c), amplitude 5 atteinte, première fois à t = c/10 ≈ 0.093 s. (4) Période 2π/ω = π/5 ≈ 0.63 s ; elle ne dépend ni de la position ni de la vitesse
  de départ ; masse quatre fois plus grande : période doublée. Courbe au corrigé avec les droites y = 5 et y = −5. Autonome : même explication, puis résoudre et trouver amplitude et période.
- **P02 « La variation de la constante »** (A) — En Terminale, pour y′ = ay + f, une solution particulière est donnée ; ici, on la fabrique. Idée : toute fonction dérivable y s'écrit y(x) = C(x)e^(ax), avec C(x) = y(x)e^(−ax) ; alors y′ − ay = C′(x)e^(ax), donc y est solution si et seulement si C′(x) = f(x)e^(−ax) : la
  « constante » varie, et il reste une primitive à trouver. (1) y′ = 2y + e^(3x) : C′ = e^x, y = e^(3x) + Ke^(2x). (2) y′ = 2y + e^(2x) : C′ = 1, y = (x + K)e^(2x) (chercher une solution λe^(2x) échoue). (3) y′ = −y + 1/(1 + e^x) : C′ = e^x/(1 + e^x), C = ln(1 + e^x) + K,
  y = e^(−x)(ln(1 + e^x) + K) ; limite 0 en +∞ pour tout K (ln(1 + e^x) = x + ln(1 + e^(−x)), croissance comparée). (4) Médicament : un comprimé passe de l'estomac au sang ; q(t) en mg, t en heures : q′ = −2q + 6e^(−t), q(0) = 0 : q(t) = 6(e^(−t) − e^(−2t)) ; maximum quand e^(−t) = 1/2, t = ln 2 ≈ 0.69 h,
  q = 1.5 mg. Si l'élimination devient aussi rapide que l'absorption, q′ = −q + 6e^(−t) : q(t) = 6te^(−t), maximum 6/e ≈ 2.2 mg à t = 1 h. (5) La même idée quand a n'est plus constant : sur ]0 ; +∞[, y′ = −y/x + 4x² : les fonctions K/x résolvent y′ = −y/x ; y = C(x)/x donne C′ = 4x³,
  y = x³ + K/x ; une seule solution a une limite finie en 0 (K = 0). Courbes des deux cas du médicament au corrigé. Autonome : la méthode expliquée (démonstration demandée), équations (2), (3), médicament.
- **P03 « Proies et prédateurs »** — Histoire admise : dans les années 1920, le mathématicien Vito Volterra étudie les poissons de l'Adriatique : pendant la Première Guerre mondiale, on pêche moins, et la part des prédateurs (requins, raies) augmente dans les prises. Alfred Lotka avait écrit
  les mêmes équations. x(t) proies, y(t) prédateurs, en milliers de tonnes, t en années, x > 0 et y > 0 : x′ = x(2 − y), y′ = y(x − 3). Expliquer ce qu'est un système : deux fonctions inconnues liées. (1) Lire : sans prédateurs, x′ = 2x, Ce^(2t) ; sans proies, y′ = −3y, extinction.
  (2) Équilibre : x = 3, y = 2. (3) Sens de variation de x et y selon les quatre zones du plan (x comparé à 3, y à 2) : le cycle tourne toujours dans le même sens (proies abondantes, prédateurs montent, proies baissent, prédateurs baissent). (4) La quantité conservée : H = x − 3 ln x + y − 2 ln y, H′ = (x − 3)(2 − y) + (y − 2)(x − 3) = 0.
  (5) Aucune espèce ne disparaît : départ x = 3, y = 1 : H = 4 − 3 ln 3 ≈ 0.704. a(u) = u − 3 ln u a pour minimum 3 − 3 ln 3 en 3 ; donc y − 2 ln y ≤ 1 ; b(v) = v − 2 ln v décroît sur ]0 ; 2], croît ensuite, b(1) = 1, et b(v) = 1 a une seconde solution ≈ 3.513 (valeurs intermédiaires) : 1 ≤ y ≤ 3.52. De même x reste entre 1.72 et
  4.80 (solutions de u − 3 ln u = 2 + 2 ln 2 − 3 ln 3 ≈ 0.0905, soit ≈ 1.723 et 4.790 ; à donner ou à lire à la calculatrice). (6) Les moyennes. Admettre que les populations reviennent à leur départ au bout d'une durée T. Moyenne de y sur [0 ; T] : (Y(T) − Y(0))/T, où Y est une primitive de y (comme une vitesse moyenne est une distance
  divisée par une durée : l'expliquer). ln x a pour dérivée 2 − y, donc ln x(T) − ln x(0) = 2T − (Y(T) − Y(0)) = 0 : moyenne de y égale à 2 ; de même moyenne de x égale à 3 : les moyennes sont les valeurs d'équilibre. (7) La pêche retire à chaque espèce une part égale : x′ = x(2 − y) − px, y′ = y(x − 3) − py, 0 < p < 2 : système de même forme, moyennes
  3 + p pour les proies, 2 − p pour les prédateurs. Pour p = 1 : 4 et 1. Pêcher moins favorise les prédateurs : l'observation de l'Adriatique. Remarque utile : un insecticide qui tue les deux espèces peut augmenter les insectes nuisibles. Au corrigé, si le bloc ```figure``` le permet, la courbe fermée H = 0.704 dans le plan (x ; y) avec le
  point (3 ; 2) et le sens de parcours, tracée par des points calculés ; sinon, un schéma des quatre zones avec des flèches. Pas de variante autonome.
- **P04 « La courbe du chien »** — Histoire admise : Pierre Bouguer étudie en 1732 la route d'un navire qui en poursuit un autre. Le maître part de O(0 ; 0) et marche sur l'axe des ordonnées, vers le haut, à la vitesse constante v ; le chien part de A(1 ; 0) (unité : 100 m) et court à la vitesse constante w, toujours en direction de son
  maître. Chien en D(x ; y), 0 < x ≤ 1, maître en M(0 ; vt). p(t) : coefficient directeur de (DM) : p = (y − vt)/x, p(0) = 0. Expliquer dans l'énoncé : x, y, p sont des fonctions du temps ; la vitesse du chien a pour coordonnées x′ et y′ ; elle est dirigée vers M : y′ = p x′ ; sa norme vaut w : x′² + y′² = w², avec x′ < 0, donc x′ = −w/√(1 + p²).
  (1) En dérivant p x = y − vt : p′x + p x′ = p x′ − v, donc p′x = −v. (2) Poser q = p + √(1 + p²) (q > 0) : q′ = p′q/√(1 + p²), donc q′/q = −v/(x√(1 + p²)) = k x′/x avec k = v/w. (3) ln q − k ln x a une dérivée nulle, vaut 0 au départ : q = x^k (écrire q = √x pour k = 1/2, q = x pour k = 1 ; ne pas supposer connu x^k pour k réel).
  De p + √(1 + p²) = q on tire p = (q − 1/q)/2. Cas 1, chien deux fois plus rapide, k = 1/2 : p = (√x − 1/√x)/2. La route du chien est la courbe d'une fonction f avec f′(x) = p (y′ = f′(x) × x′), f(1) = 0 : f(x) = x√x/3 − √x + 2/3 (donnée à vérifier, ou primitive). Limite en 0 : 2/3 : il rejoint son maître à 67 m environ du départ ;
  le chien a parcouru le double. Distance chien-maître : x√(1 + p²) = (x√x + √x)/2, qui tend vers 0. Mieux : aller tout droit vers le point (0 ; d) où ils arrivent ensemble : √(1 + d²) = 2d, d = 1/√3 ≈ 0.577, plus court. Cas 2, même vitesse, k = 1 : p = (x − 1/x)/2, f(x) = x²/4 − (ln x)/2 − 1/4, limite +∞ en 0 : il ne le rattrape jamais ; distance
  (x² + 1)/2 > 1/2, qui tend vers 1/2 quand x tend vers 0 : il finit par trotter à 50 m derrière. Figure à l'énoncé : O, A, D, M, le segment DM et l'axe, sans la courbe ni aucune valeur calculée. Corrigé : les deux courbes, et le trajet en ligne droite. Pas de variante autonome.
