# Plan des exercices (mathématiques fixées)

(A) = variante autonome demandée en plus de la guidée. Résultats à vérifier par le calcul ; signaler toute erreur.

## Fiche « Grands classiques » → `classiques/`

Catégorie `application`. S1 « Attendre un évènement » (C01, C02, C03), S2 « Des points au hasard » (C04, C05).

- **C01 « La désintégration radioactive et la demi-vie »** (A) — L'iode 131, utilisé en médecine pour soigner la thyroïde, est radioactif. Modèle : la durée de vie T d'un noyau,
  en jours, suit une loi exponentielle de paramètre λ. Sa demi-vie, environ 8 jours, est la durée h telle que P(T ⩽ h) = 1/2. On prend h = 8.
  1. Cas général : h = ln 2 / λ ; ici λ = ln 2 / 8 ≈ 0.0866 par jour. Donc P(T > t) = e^{−λt} = (1/2)^{t/8}.
  2. Durée de vie moyenne : 1/λ = 8 / ln 2 ≈ 11.5 jours, plus que la demi-vie. P(T > 1/λ) = e^{−1} ≈ 0.3679 : moins de la moitié des noyaux dépassent la moyenne ;
     quelques durées très longues tirent la moyenne vers le haut.
  3. P(T > 24) = 1/8. Un noyau est encore intact après 24 jours : probabilité qu'il le soit 8 jours de plus : 1/2 (absence de mémoire). Un noyau ne vieillit pas.
     « Après deux demi-vies, tout a disparu » est faux : il reste en moyenne un quart.
  4. Du hasard à la certitude : 1 000 000 de noyaux, indépendants. R = nombre de noyaux intacts après 8 jours : loi binomiale (1 000 000 ; 1/2), espérance 500 000, écart type 500, soit 0.1 % de
     l'espérance. On ne sait rien dire d'un noyau, presque tout d'un échantillon. Nombre moyen à l'instant t : N(t) = 1 000 000 e^{−λt}, solution de y′ = −λy : la loi de décroissance des physiciens.
  5. Combien de temps garder des déchets hospitaliers jusqu'à ce qu'il ne reste en moyenne qu'un millième des noyaux ? t = ln 1000 / λ = 8 ln 1000 / ln 2 ≈ 79.7 : 80 jours, dix demi-vies
     (2¹⁰ = 1024). D'où la règle des dix demi-vies, valable pour tout élément radioactif.
  6. Simulation jour par jour : un noyau intact le matin se désintègre dans la journée avec la probabilité p = 1 − e^{−λ} = 1 − 2^{−1/8} ≈ 0.0830. Le rang K du jour de désintégration suit la loi géométrique de
     paramètre p, et P(K > 8) = (1 − p)⁸ = 1/2. Fonction Python `demi_vie(n)` : part de n noyaux, compte les jours jusqu'à ce qu'il en reste au plus n/2. Avec n = 10 000 : 8 ou 9 (après 8 jours il en reste
     environ la moitié, parfois un peu plus : il faut alors un jour de plus).
- **C02 « Fabriquer une loi exponentielle avec random() »** (A) — En Python, `random()` imite une variable U de loi uniforme sur [0 ; 1[. Comment fabriquer d'autres hasards avec elle ?
  Contexte : durée X, en minutes, entre deux appels dans un standard, loi exponentielle de paramètre 0.2 (moyenne 5 min).
  1. Échauffement : P(U ⩽ 0.3) = 0.3 ; `random() < 0.3` imite une épreuve de Bernoulli de paramètre 0.3 ; `int(6 * random()) + 1` imite un dé (chaque face correspond à un intervalle de longueur 1/6).
  2. Répartition de X : F(t) = 1 − e^{−0.2t}. Courbe de F fournie (bloc `courbe`, sans lecture donnée). Idée : tirer une ordonnée u au hasard, prendre l'abscisse t telle que F(t) = u. Résoudre : t = −5 ln(1 − u).
     u = 0.5 → 5 ln 2 ≈ 3.47 ; u = 0.9 → 5 ln 10 ≈ 11.51.
  3. Preuve : Y = −5 ln(1 − U). Pour t ⩾ 0, Y ⩽ t équivaut à U ⩽ 1 − e^{−0.2t}, donc P(Y ⩽ t) = 1 − e^{−0.2t} : Y suit la loi voulue. `log(random())` à la place de `log(1 - random())` : 1 − U et U
     jouent le même rôle, mais `random()` peut renvoyer 0 et ln 0 n'existe pas ; jamais 1.
  4. Python : `duree()` ; moyenne de 10 000 durées, proche de 5 ; fréquence des durées de plus de 5 min, proche de e^{−1} ≈ 0.3679.
  5. `appels()` : nombre d'appels pendant une heure (additionner les durées tant que la somme ne dépasse pas 60) ; moyenne sur 10 000 heures, proche de 12 = 60/5.
  6. La méthode marche pour d'autres lois : f(t) = 2t sur [0 ; 1] est une densité ; F(t) = t² ; Y = √U. E(Y) = 2/3. Autre recette : le plus grand de deux `random()` indépendants a la même répartition,
     P(max ⩽ t) = t × t.
- **C03 « Le paradoxe du bus »** (A) — « Il passe un bus toutes les dix minutes en moyenne, donc j'attends cinq minutes en moyenne. » Vrai ? Le voyageur arrive sans regarder l'heure.
  1. Bus réguliers, toutes les 10 min : attente uniforme sur [0 ; 10], moyenne 5, P(attente > 7) = 0.3.
  2. Bus irréguliers : les intervalles valent tour à tour 5 min et 15 min (moyenne 10). L'instant d'arrivée, compté depuis le début d'un cycle de 20 min, est uniforme sur [0 ; 20]. Probabilité d'arriver pendant un
     intervalle long : 15/20 = 3/4. Attente moyenne : 1/4 × 2.5 + 3/4 × 7.5 = 6.25 min.
  3. Loi de l'attente W : P(W ⩽ t) = t/10 si 0 ⩽ t ⩽ 5, (5 + t)/20 si 5 ⩽ t ⩽ 15. Densité : 1/10 sur [0 ; 5], 1/20 sur ]5 ; 15]. Vérifier l'aire 1, retrouver 6.25 par l'intégrale. P(W > 10) = 1/4.
  4. Intervalles 10 − d et 10 + d, 0 ⩽ d ⩽ 10 : attente moyenne ((10 − d)² + (10 + d)²)/40 = 5 + d²/20. Minimale si les bus sont réguliers ; d = 5 : 6.25 ; d = 10 (les bus passent deux par deux) : 10.
     Longueur moyenne de l'intervalle où tombe le voyageur (d = 5) : 1/4 × 5 + 3/4 × 15 = 12.5 et non 10 : on tombe plus souvent dans un long intervalle. C'est tout le paradoxe.
  5. Bus tout à fait au hasard : la durée entre deux bus suit une loi exponentielle de moyenne 10. Absence de mémoire : quel que soit le temps écoulé depuis le dernier bus, l'attente suit la même loi, moyenne 10 : le double
     des bus réguliers. P(W > 10) = e^{−1} ≈ 0.3679 ; P(W > 15) = e^{−1.5} ≈ 0.2231.
  6. Même piège ailleurs : une école a deux classes, de 10 et de 30 élèves. Effectif moyen par classe : 20 ; en demandant à chaque élève l'effectif de sa classe, la moyenne est (10 × 10 + 30 × 30)/40 = 25.
- **C04 « Deux amis se donnent rendez-vous »** (A) — Ada et Basile se retrouvent entre 12 h et 13 h. Chacun arrive à un instant au hasard et attend l'autre 15 minutes, puis s'en va (à 13 h au plus tard, sans effet sur le
  calcul). X et Y : minutes après midi, indépendantes, uniformes sur [0 ; 60].
  1. Ada arrive à 12 h 20 : Basile doit arriver entre 12 h 05 et 12 h 35 : probabilité 1/2. Ada arrive à 12 h 05 : entre 12 h 00 et 12 h 20 : 1/3.
  2. Point M(X ; Y) dans un carré de côté 60 ; admis : probabilité = aire / 3600. Ils se rencontrent si et seulement si |X − Y| ⩽ 15, soit X − 15 ⩽ Y ⩽ X + 15. Dessiner la bande (figure au corrigé, carré vide dans l'énoncé).
  3. Les deux triangles à retirer sont rectangles isocèles de côté 45 : P = 1 − 45²/60² = 7/16 = 0.4375. Moins d'une chance sur deux.
  4. Attendre a minutes (0 ⩽ a ⩽ 60) : p(a) = 1 − (1 − a/60)². Une chance sur deux : a = 60(1 − √0.5) ≈ 17.6 min ; 90 % : a = 60(1 − √0.1) ≈ 41.0 min.
  5. D = |X − Y|, le temps qui sépare les deux arrivées : F(t) = 1 − (1 − t/60)² sur [0 ; 60] ; densité f(t) = (1/30)(1 − t/60). Espérance 20 min.
  6. Retrouver 7/16 par une intégrale : g(x) = probabilité de rencontre quand Ada arrive à x : (x + 15)/60 sur [0 ; 15], 1/2 sur [15 ; 45], (75 − x)/60 sur [45 ; 60]. Admis : la probabilité de rencontre est la valeur moyenne
     de g sur [0 ; 60]. (5.625 + 15 + 5.625)/60 = 26.25/60 = 7/16.
- **C05 « Le bâton brisé : peut-on faire un triangle ? »** (A) — Un bâton d'1 m est cassé en trois au hasard. Peut-on former un triangle avec les morceaux ?
  1. Cassures en 0.2 et 0.6 : 0.2 ; 0.4 ; 0.4 → oui. En 0.1 et 0.3 : 0.1 ; 0.2 ; 0.7 → non. Montrer : possible si et seulement si chaque morceau mesure moins de 0.5 (le plus grand doit être inférieur à la somme des deux autres,
     c'est-à-dire à 1 moins lui-même). Le cas d'égalité (triangle aplati) a une probabilité nulle.
  2. Deux cassures X et Y, indépendantes, uniformes sur [0 ; 1] ; M(X ; Y) dans un carré de côté 1, probabilité = aire. Si X < Y, morceaux X, Y − X, 1 − Y ; conditions X < 1/2, Y > 1/2, Y − X < 1/2 : triangle d'aire 1/8.
     Avec le cas Y < X par symétrie : 1/4. Figure au corrigé.
  3. Autre façon de casser : une première cassure X uniforme, puis on casse au hasard le plus long des deux morceaux. L = longueur du plus long. Pour 1/2 ⩽ t ⩽ 1 : L ⩽ t équivaut à 1 − t ⩽ X ⩽ t, P(L ⩽ t) = 2t − 1 : L uniforme sur
     [1/2 ; 1], moyenne 3/4.
  4. Le plus long mesure t ; la seconde cassure est à la distance C de son extrémité, C uniforme sur [0 ; t]. Triangle si et seulement si t − 1/2 < C < 1/2 : probabilité (1 − t)/t. Exemples t = 0.6 : 2/3 ; t = 0.9 : 1/9.
  5. Admis : la probabilité cherchée est l'intégrale de 1/2 à 1 de (1 − t)/t × 2 dt (chaque valeur de t pèse selon la densité de L) = 2 ln 2 − 1 ≈ 0.3863. Plus que 1/4 : casser le plus long évite de garder un morceau de plus de 0.5 m.
     « Au hasard » ne suffit pas : il faut dire comment.
  6. Deux fonctions Python `methode1()` et `methode2()` renvoyant True ou False, fréquences sur 100 000 essais, comparées à 0.25 et 0.3863.

## Fiche « Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. S1 « Vers le supérieur » (P01), S2 « Au-delà du programme » (P02).

- **P01 « La loi normale »** (A) — La courbe en cloche, étudiée par Moivre au XVIIIᵉ siècle, puis par Laplace et Gauss. L'énoncé définit tout : Z suit la loi normale centrée réduite si sa densité est
  f(x) = (1/√(2π)) e^{−x²/2} sur ℝ ; admis : aire totale 1, aucune primitive de f ne s'écrit avec les fonctions connues, d'où un tableau de valeurs de P(Z ⩽ z) :
  z = 1 → 0.84134 ; 1.1 → 0.86433 ; 1.96 → 0.97500 ; 2 → 0.97725 ; 3 → 0.99865.
  1. La courbe : f paire ; f′(x) = −x f(x) ; maximum f(0) ≈ 0.3989 ; limites 0 ; f″(x) = (x² − 1) f(x) : points d'inflexion en −1 et 1. (Bloc `courbe` au corrigé, ou dans l'énoncé après l'étude.)
  2. Symétrie : P(Z ⩽ 0) = 1/2 ; P(−a ⩽ Z ⩽ a) = 2P(Z ⩽ a) − 1 : pour 1 : 0.6827 ; 1.96 : 0.9500 ; 2 : 0.9545 ; 3 : 0.9973.
  3. Centrée réduite : l'espérance est la limite, quand a tend vers +∞, de l'intégrale de −a à a de x f(x) : elle est nulle (−f est une primitive de x f(x)). Variance : la dérivée de x f(x) est f(x) − x² f(x), donc l'intégrale
     de −a à a de x² f(x) vaut P(−a ⩽ Z ⩽ a) − 2a f(a) ; admis : a f(a) → 0 ; variance 1.
  4. Moyenne μ, écart type σ : X = μ + σZ (définition). P(μ − σ ⩽ X ⩽ μ + σ) ≈ 0.68, « 95 % à deux écarts types ». Médecine : glycémie à jeun d'une population en bonne santé, modèle μ = 0.90 g/L, σ = 0.08. Intervalle de
     référence (95 %) : μ ± 1.96σ, de 0.7432 à 1.0568, soit environ 0.74 à 1.06. Hors intervalle ne veut pas dire malade : 5 % des gens en bonne santé en sortent. Vingt analyses indépendantes chez une personne en bonne santé :
     au moins un résultat hors intervalle avec la probabilité 1 − 0.95²⁰ ≈ 0.6415.
  5. D'où vient la cloche : S = nombre de piles en 100 lancers, loi binomiale (100 ; 1/2), moyenne 50, écart type 5. Idée de Moivre : remplacer S par X = 50 + 5Z ; chaque entier k devient l'intervalle de k − 0.5 à k + 0.5.
     P(45 ⩽ S ⩽ 55) ≈ 0.7287 à la calculatrice ; P(44.5 ⩽ X ⩽ 55.5) = P(−1.1 ⩽ Z ⩽ 1.1) ≈ 0.7287. Phénomène général (théorème central limite, énoncé en mots) : une somme de nombreuses petites causes indépendantes suit à peu
     près une loi normale.
  Ne pas dire que « tout » est normal ; données fictives, annoncées comme un modèle.
- **P02 « Le paradoxe de la corde »** (A) — Joseph Bertrand, 1889 : on trace une corde « au hasard » dans un cercle de rayon 1. Quelle est la probabilité qu'elle soit plus longue que le côté du triangle équilatéral inscrit ?
  1. Côté du triangle : √3 ; distance du centre à ses côtés : 1/2. Longueur d'une corde à la distance d du centre : 2√(1 − d²). Donc : longue si et seulement si d < 1/2.
  2. Premier tirage : deux points au hasard sur le cercle. Le premier est placé en un sommet du triangle (le cercle peut tourner) ; le second doit tomber sur l'arc opposé, un tiers du cercle : 1/3.
  3. Deuxième tirage : une direction, puis le milieu au hasard sur un rayon : D uniforme sur [0 ; 1] : 1/2.
  4. Troisième tirage : le milieu au hasard dans le disque (probabilité = aire / π) : D ⩽ r avec probabilité r², densité 2r ; P(D < 1/2) = 1/4.
  5. Qui a raison ? Les trois : ce sont trois expériences, trois lois pour D. Distance moyenne au centre : 1/2 au deuxième tirage, 2/3 au troisième. Longueur moyenne au deuxième : intégrale de 0 à 1 de 2√(1 − x²), le double de l'aire
     d'un quart de disque : π/2 ≈ 1.5708.
  6. Même piège sans géométrie : une machine découpe des carrés de côté « au hasard » entre 0 et 2 cm ; probabilité que le côté soit au plus 1 : 1/2. On dit aussi : l'aire est « au hasard » entre 0 et 4 cm² ; probabilité qu'elle soit au
     plus 1 : 1/4. C'est pourtant le même évènement. Si le côté est uniforme sur [0 ; 2], P(aire ⩽ s) = √s/2 : l'aire n'est pas uniforme.
  Simulation Python des trois tirages (100 000 essais), dans la guidée ou l'autonome. Outil à expliquer : loi d'un point au hasard sur un cercle (probabilité = longueur d'arc / longueur du cercle) et dans un disque.
