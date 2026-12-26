# Plan des exercices (mathématiques fixées)

Chaque exercice a une version guidée et une version autonome. Résultats à vérifier par le calcul ; signaler toute erreur.

## Fiche « Grands classiques » → `classiques/`

Catégorie `application`. S1 « Calculer une aire » (C01, C02), S2 « L'intégrale en économie » (C03, C04).

### C01 « L'aire sous l'hyperbole »

Contexte (seuls faits) : en 1647, le jésuite Grégoire de Saint-Vincent publie une propriété étonnante des aires sous l'hyperbole y = 1/x ; peu après, on
comprend qu'elle cache les logarithmes. Pour 0 < a < b, A(a ; b) : aire sous la courbe de f(x) = 1/x entre a et b. Jusqu'à la question 4, ne pas se servir de ln.

1. Encadrer A(1 ; 2). f décroissante ; 4 rectangles de largeur 1/4 : somme basse 1/5 + 1/6 + 1/7 + 1/8 = 533/840 ≈ 0.635, somme haute 1/4 + 1/5 + 1/6 + 1/7 = 319/420 ≈ 0.760. Avec n
   rectangles : basse s_n = 1/(n + 1) + … + 1/(2n), haute S_n = 1/n + … + 1/(2n − 1), écart 1/(2n) ; n = 500 pour un écart de 0.001.
2. La propriété. k > 0. Un rectangle de base [x ; x + l] et de hauteur 1/x ; sa version « étirée » : base [kx ; kx + kl], hauteur 1/(kx) : même aire. Les rectangles qui encadrent
   A(ka ; kb) ont donc les mêmes aires que ceux qui encadrent A(a ; b), quel que soit leur nombre ; l'écart des deux sommes tend vers 0 (largeur × (1/a − 1/b)) : A(ka ; kb) = A(a ; b).
   Exemple : A(3 ; 6) = A(1 ; 2) = A(10 ; 20).
3. Des abscisses qui se multiplient, des aires qui s'ajoutent. Pour x ≥ 1, L(x) = A(1 ; x), L(1) = 0. Chasles et question 2 : L(xy) = L(x) + L(y) pour x, y ≥ 1. L(2ⁿ) = nL(2), de proche en
   proche ; L(2) ≥ 1/2 (un rectangle) : L(2ⁿ) ≥ n/2, donc l'aire dépasse tout nombre, bien que la courbe se rapproche de l'axe. Exemple : L(1024) ≥ 5.
4. Avec les outils d'aujourd'hui. A(a ; b) = ln b − ln a = ln(b/a) ; L(x) = ln x ; retrouver A(ka ; kb) = A(a ; b) en une ligne. Seule abscisse b > 1 telle que A(1 ; b) = 1 : le nombre e.
5. Partager. Couper la surface entre 1 et 16 en 4 parts d'aires égales : abscisses 2, 4, 8 (chaque part vaut ln 2). Entre a et b, la verticale qui coupe en deux parts égales
   est en √(ab), pas au milieu ; entre 1 et 100 : 10.
6. ln 2 par découpage (Brouncker, 1668). Remplir la surface entre 1 et 2 de rectangles : [1 ; 2] × [0 ; 1/2] : aire 1/2 = 1/(1 × 2) ; puis sur [1 ; 3/2], entre les hauteurs 1/2 et 2/3 : 1/12 = 1/(3 × 4) ; puis, en
   coupant encore chaque moitié : sur [1 ; 5/4], entre 2/3 et 4/5 : 1/30 = 1/(5 × 6) ; sur [3/2 ; 7/4], entre 1/2 et 4/7 : 1/56 = 1/(7 × 8). Somme des quatre : 533/840 = s_4. On admet que le procédé continue ainsi : ln 2
   est la limite de 1/(1 × 2) + 1/(3 × 4) + … + 1/((2n − 1) × 2n), et cette somme est égale à s_n. Programme : n = 1000 → 0.692897 ; erreur au plus 1/(2n) = 0.0005 (question 1) ; ln 2 ≈ 0.693147.

Figures : énoncé question 1 (courbe sur [1 ; 2] et rectangles, n = 4) ; énoncé question 6 (les quatre rectangles de Brouncker sous la courbe, sans leurs aires). Autonome : encadrement avec n rectangles, propriété
A(ka ; kb) = A(a ; b) et ses conséquences (L(xy), aire illimitée), lien avec ln et e, partage en parts égales. Lettres déclarées : A, L et f.

### C02 « Approcher π par des rectangles »

1. Quart de disque de rayon 1, centre O : points de [0 ; 1] × [0 ; 1] sous la courbe de f(x) = √(1 − x²) (de x² + y² = 1, y ≥ 0). I = ∫ de 0 à 1 de f = π/4. f décroissante sur [0 ; 1] (sans dériver : x² croît, 1 − x² décroît, la racine
   conserve l'ordre).
2. Cinq rectangles. Somme basse s_5 = (1/5)(f(0.2) + f(0.4) + f(0.6) + f(0.8) + f(1)), haute S_5 = (1/5)(f(0) + … + f(0.8)). 4s_5 ≈ 2.637, 4S_5 ≈ 3.437 : 2.63 < π < 3.44. Décevant.
3. n rectangles. S_n − s_n = (f(0) − f(1))/n = 1/n ; donc 4s_n ≤ π ≤ 4S_n, amplitude 4/n. Pour 0.01 : n = 400 ; pour 10⁻⁶ : 4 millions. Programme (à compléter en guidé, à écrire en autonome) : n = 10 : 2.9045 et 3.3045 ; n = 100 : 3.1204 et 3.1604 ;
   n = 1000 : 3.1396 et 3.1436.
4. Trapèzes. Aire du trapèze = moyenne des deux rectangles ; T_n = (s_n + S_n)/2. 4T_10 ≈ 3.1045, 4T_100 ≈ 3.1404, 4T_1000 ≈ 3.14156. L'arc de cercle est au-dessus de ses cordes : 4T_n ≤ π. Mieux que les rectangles ; près de x = 1 la
   courbe tombe à la verticale (la corde s'en éloigne le plus) : c'est là que l'erreur se fait.
5. L'idée de Newton : éviter le bord droit. J = ∫ de 0 à 1/2 de f. La surface se découpe en un secteur de disque d'angle 30° (aire π/12) et le triangle rectangle O(0 ; 0), H(1/2 ; 0), M(1/2 ; √3/2) (aire √3/8). cos de l'angle HOM = 1/2 donc 60°, et
   90° − 60° = 30°. J = π/12 + √3/8, donc π = 12J − 3√3/2. Rectangles sur [0 ; 1/2] : amplitude pour π : 12 × (1/(2n)) × (1 − √3/2) = (6 − 3√3)/n ≈ 0.804/n, environ cinq fois plus petite que 4/n.
6. Cordes et tangentes, sur [0 ; 1/2] avec n intervalles. Trapèzes T'_n par défaut. Par excès : sur chaque intervalle, la tangente au point d'abscisse le milieu m reste au-dessus de l'arc ; l'aire sous cette tangente est celle du rectangle de hauteur f(m)
   (trapèze dont la hauteur au milieu est f(m)). M_n : somme de ces aires. 12T'_n − 3√3/2 ≤ π ≤ 12M_n − 3√3/2. n = 10 : 3.14014 et 3.14232 ; n = 100 : 3.141578 et 3.141600 ; n = 1000 : 3.1415925 et 3.1415928. Avec n = 100 les deux
   bornes s'arrondissent à 3.1416. Bilan : pour la même précision (2 × 10⁻⁵ environ), les rectangles du début demanderaient à peu près 180 000 rectangles (4/n = 2.2 × 10⁻⁵) : à recalculer et arrondir honnêtement.

Figures : énoncé question 2 (quart de cercle et rectangles bas et hauts, n = 5) ; énoncé question 5 (quart de cercle, triangle OHM et secteur, sans l'angle). Notation : éviter de confondre le point M et la somme M_n : nommer le point P. Autonome : encadrement par n
rectangles et programme, trapèzes, idée de Newton (π = 12J − 3√3/2 à démontrer), cordes et tangentes pour quatre décimales sûres.

### C03 « L'indice de Gini »

Expliquer dans l'énoncé : courbe de Lorenz d'une population : L(x) est la part du revenu total que détient la part x la plus modeste ; L continue, croissante, convexe sur [0 ; 1], L(0) = 0, L(1) = 1. Indice de Gini (Corrado Gini, statisticien italien,
début du XXe siècle) : G = aire entre la droite y = x et la courbe / aire du triangle sous la droite y = x.

1. L(x) ≤ x (corde entre (0 ; 0) et (1 ; 1), fonction convexe). G = 2∫ de 0 à 1 de (x − L(x)) dx = 1 − 2∫ de 0 à 1 de L(x) dx. 0 ≤ G ≤ 1. Égalité parfaite : L(x) = x, G = 0. Plus la courbe est creusée, plus G est proche de 1.
2. Des modèles. L(x) = xⁿ, n entier ≥ 1 : G = 1 − 2/(n + 1) = (n − 1)/(n + 1) ; n = 2 : 1/3 ; n = 3 : 1/2 ; limite 1 quand n tend vers +∞ : une part infime de la population détient presque tout. Autre modèle, L(x) = x e^(x − 1) : vérifier que x ↦ (x − 1)e^(x − 1) en est
   une primitive ; ∫ = 1/e ; G = 1 − 2/e ≈ 0.264.
3. Des données réelles. France métropolitaine, 2024 (source : Insee, « Niveau de vie moyen par décile », enquête Revenus fiscaux et sociaux). Points : x = 0 ; 0.1 ; … ; 1, L = 0 ; 0.032 ; 0.084 ; 0.146 ; 0.219 ; 0.301 ; 0.393 ; 0.495 ; 0.612 ; 0.751 ; 1. Tableau vertical. Trapèzes (10) : aire
   sous la ligne polygonale 0.3533 ; G ≈ 0.293. Convexité : les cordes sont au-dessus de la courbe, donc l'aire sous la courbe est surestimée et l'indice sous-estimé. Contrôle avec 5 trapèzes seulement (x = 0 ; 0.2 ; 0.4…) : G ≈ 0.277, encore plus bas : cohérent. Le modèle x e^(x − 1) (0.264) est trop égalitaire.
4. Prélever et redistribuer. Chacun verse la même proportion t de son revenu (0 ≤ t ≤ 1), la somme est partagée également. Nouvelle courbe : K(x) = (1 − t)L(x) + tx (expliquer : le total est inchangé ; l'ordre des revenus aussi). Montrer que le nouvel indice est
   (1 − t)G. De 0.5 à 0.3 : t = 0.4. Un taux unique réduit donc les inégalités, dès que la somme est redistribuée également : l'indice baisse de t %, en proportion.
5. Un nombre ne dit pas tout. Pays B : M(x) = x² ; pays C : N(x) = (x + 2x³)/3. N(0) = 0, N(1) = 1, croissante, N″(x) = 4x ≥ 0. Même indice 1/3. N(x) − M(x) = x(2x − 1)(x − 1)/3 : positif sur [0 ; 1/2], négatif sur [1/2 ; 1]. Les 20 % les plus modestes : 4 % en B, 7.2 % en C ; les
   10 % les plus aisés : 19 % en B, 21.4 % en C ; la moitié la plus modeste : 25 % dans les deux. Même indice, sociétés différentes : en C, les deux extrémités ont plus, le milieu a moins.

Figures : énoncé (définition : droite y = x, une courbe de Lorenz sans nom de fonction ni valeur, surface entre les deux) ; corrigé 5 (y = x, M, N). Lettres déclarées : L, K, M, N. Autonome : formule, modèles xⁿ, données Insee et sens de l'erreur, redistribution, deux pays.

### C04 « Le surplus du consommateur »

Contexte : un marché de fraises. Deux phrases au plus.

1. Compter. Cinq clients veulent chacun une barquette, et accepteraient de payer au plus 10, 8, 6, 4 et 2 €. Le prix est 4 € : quatre achètent (le 4e hésite, il paie exactement son maximum : le compter comme acheteur) ; ils économisent 6 + 4 + 2 + 0 = 12 € par rapport à leur maximum : c'est le
   surplus des consommateurs. À 6 € : 3 acheteurs, surplus 6.
2. Beaucoup d'acheteurs. q : quantité en tonnes ; d(q) = 12/(q + 1) : prix (en €/kg) que paierait au plus l'acheteur du q-ième kilo quand on range les acheteurs du plus offrant au moins offrant ; o(q) = q : prix minimal auquel les producteurs acceptent de vendre le kilo de rang q ; 0 ≤ q ≤ 11. Prix
   d'équilibre : d(q) = o(q) : q(q + 1) = 12, q = 3 (et −4, refusé) : 3 tonnes à 3 €/kg. Unité d'aire : 1 €/kg × 1 tonne = 1 000 €.
3. Surplus des consommateurs : ∫ de 0 à 3 de d − 3 × 3 = 12 ln 4 − 9 ≈ 7.636, soit 7 636 € (7 635.53 : arrondir à l'euro). Surplus des producteurs : 9 − ∫ de 0 à 3 de q dq = 4.5, soit 4 500 €. Total 12 ln 4 − 4.5 ≈ 12.136 : aire entre les deux courbes de 0 à 3.
4. Pourquoi l'équilibre ? Si on échange q tonnes, surplus total W(q) = ∫ de 0 à q de (d(x) − x) dx. Dérivée d(q) − q (théorème du cours, fonction continue), positive avant 3, négative après : maximum en 3. Contrôle : W(q) = 12 ln(q + 1) − q²/2.
5. Un prix plafonné à 2 €/kg. Les producteurs n'offrent plus que 2 tonnes ; on suppose que ce sont les acheteurs les plus offrants qui les obtiennent. Consommateurs : 12 ln 3 − 4 ≈ 9.183 (+1.548) ; producteurs : 4 − 2 = 2 (−2.5) ; total 12 ln 3 − 2 ≈ 11.183, perte 12 ln(4/3) − 2.5 ≈ 0.952, soit
   environ 952 € : c'est l'aire entre les courbes de 2 à 3, les échanges qui n'ont plus lieu. Gagnants, perdants.
6. Une taxe de 2 € par kg. L'acheteur paie p, le producteur reçoit p − 2 : d(q) − q = 2 : 12/(q + 1) = q + 2 : q² + 3q − 10 = 0, q = 2 (et −5) : prix payé 4, reçu 2. Consommateurs : 12 ln 3 − 8 ≈ 5.183 ; producteurs 2 ; État 2 × 2 = 4 ; total 12 ln 3 − 2 : même perte qu'avec le
   plafond, mais partagée autrement. Une phrase de prudence : le modèle additionne des euros sans regarder à qui ils vont, ni à quoi sert la taxe.

Figures : énoncé question 2 (courbes de d et o sur [0 ; 6], sans point d'équilibre nommé) ; corrigé 3 (les deux surplus : `aire:` entre d et y = 3, entre y = 3 et o) ; corrigé 5 si la place le permet. Lettres déclarées : d, o, W. Autonome : modèle donné ; équilibre et
surplus ; maximum du surplus total ; plafond et taxe à comparer.

## Fiche « Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. S1 « Vers le supérieur » (« Towards higher education »).

### P01 « Les tonneaux de Kepler »

Contexte (seuls faits) : en 1613, pour son mariage, l'astronome Johannes Kepler achète du vin. Le marchand mesure chaque tonneau en y plongeant une simple règle par le trou de bonde. Intrigué, Kepler publie en 1615 un livre sur le volume des tonneaux. La
règle du milieu qu'on en tire porte aujourd'hui le nom de Thomas Simpson (XVIIIe siècle).

1. Un volume est une intégrale. Expliquer : couper le solide en tranches minces perpendiculaires à un axe ; une tranche d'épaisseur Δx a pour volume à peu près S(x) × Δx, où S(x) est l'aire de la section ; comme pour les rectangles sous une courbe, on admet V = ∫ de a à b de S(x) dx. Contrôle :
   cône de hauteur h et de rayon R, S(x) = π(Rx/h)², V = πR²h/3.
2. La règle des trois sections. K = (b − a)/6 × (S(a) + 4S(m) + S(b)), m milieu. La démontrer pour un intervalle centré [−r ; r] et S(x) = αx² + βx + γ (choisir des lettres latines si besoin) : les deux valent 2αr³/3 + 2γr. Ajouter un terme en x³ : les deux côtés inchangés : exacte jusqu'au degré 3. Fausse au degré 4 : x⁴ sur [−1 ; 1] :
   intégrale 2/5, règle 2/3. Tout intervalle : on translate la figure, les aires ne changent pas.
3. Le tonneau. Longueur 9 dm, rayon 2.5 dm aux deux bouts, 3 dm au milieu ; axe sur [−4.5 ; 4.5]. Règle : 9/6 × (6.25π + 36π + 6.25π) = 72.75π ≈ 228.6 L (1 dm³ = 1 L). Encadrement grossier : cylindres de rayon 2.5 (56.25π ≈ 176.7) et 3 (81π ≈ 254.5). Si le profil est une parabole : rayon
   3 − x²/40.5 = 3 − 2x²/81 (vérifier 2.5 en ±4.5), S(x) = π(9 − 4x²/27 + 4x⁴/6561), V = 72.45π ≈ 227.6 L : la règle se trompe de 0.4 %, avec trois mesures. Si le profil est un arc d'ellipse, S(x) = π(9 − 11x²/81) (vérifier 6.25π en ±4.5) est du second degré : la règle est exacte. (Une « pièce » de Bourgogne contient 228 litres.)
4. De la barrique à toute intégrale. f continue sur [a ; b], sans primitive connue ou non : on applique la règle sur [a ; b] coupé en n intervalles. Sur un intervalle : règle = (2M + T)/3, M rectangle du milieu, T trapèze (à démontrer). Test : ∫ de 1 à 2 de dx/x = ln 2 ≈ 0.693147 : n = 1 : T = 0.75, M = 2/3, règle 25/36 ≈ 0.6944 ; n = 2 : 0.693254 ;
   n = 10 : T ≈ 0.693771, M ≈ 0.692835, règle ≈ 0.69314737. Programme. Erreurs avec n = 5 puis 10 : trapèzes 2.5 × 10⁻³ et 6.2 × 10⁻⁴ (divisée par 4) ; règle 3.1 × 10⁻⁶ et 1.9 × 10⁻⁷ (divisée par 16 environ). Puis e^(−x²) sur [0 ; 1], dont aucune primitive ne s'écrit avec les fonctions usuelles (admis) : n = 10 : 0.746824.
5. Le marchand avait-il raison ? Un tonneau presque cylindrique, couché, de longueur h et de rayon r ; la règle va du trou de bonde (au milieu, en haut) jusqu'au point le plus éloigné d'un fond, en bas : longueur mouillée ℓ (noter w ou une autre lettre simple), ℓ² = (h/2)² + (2r)². Le prix ne dépend que de ℓ. Volume : V(h) = π(ℓ²h − h³/4)/4, 0 < h < 2ℓ. Maximum pour h = 2ℓ/√3,
   c'est-à-dire h = √2 × (2r) : longueur = √2 fois le diamètre. Si h = t × (longueur idéale), V/V_max = (3t − t³)/2 : t = 0.9 : 0.9855 ; t = 1.1 : 0.9845 : 10 % d'écart sur la longueur, moins de 2 % de perte. Près d'un maximum une fonction varie très peu (dérivée nulle) : si les tonneaux ont à peu près la bonne forme, une seule mesure suffit.

Figures : énoncé question 3 (coupe du tonneau : profil haut et bas, axe, les trois sections) ; énoncé question 5 (rectangle h × 2r, la règle en diagonale depuis le milieu du côté du haut). Autonome : outil 1 expliqué ; démontrer la règle au degré 3 ; le tonneau et ses deux profils ; programme et comparaison sur ln 2 et e^(−x²) ; le marchand.
