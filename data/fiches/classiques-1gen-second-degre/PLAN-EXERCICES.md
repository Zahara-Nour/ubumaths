# Plan des exercices (mathématiques fixées)

Une seule fiche, « Second degré · Grands classiques » → `classiques/` (la liste validée n'a pas de « Pour aller plus loin » pour ce chapitre).
Catégorie `application`. S1 « Des paraboles autour de nous » (C01, C02), S2 « Chercher le meilleur prix, le meilleur taux » (C03, C04).
Chaque exercice a une version guidée et une version autonome. Résultats vérifiés par `Fraction` le 2026-12-26 ; signaler toute erreur.

## C01 « Le câble d'un pont suspendu »

Contexte (seuls faits à donner) : dans un pont suspendu, le tablier (la route) est accroché par des câbles verticaux, les suspentes, à un grand câble porteur tendu entre deux pylônes. Le tablier est bien plus lourd
que les câbles et son poids est réparti régulièrement : les physiciens montrent que le câble porteur a alors la forme d'une parabole. Pont **imaginaire**. Pylônes distants de 400 m ; en haut des pylônes le câble est à 45 m
au-dessus du tablier ; au milieu, son point le plus bas est à 5 m au-dessus du tablier.
Figure (énoncé) : tablier horizontal, deux pylônes, câble, quelques suspentes, cotes 400 m, 45 m, 5 m ; repère dessiné (origine O sur le tablier, sous le point le plus bas). Dire que les hauteurs sont agrandies.

1. Trouver la fonction. f(x) : hauteur du câble (m) au-dessus du tablier, à l'abscisse x, x dans [−200 ; 200]. a) Parmi ax², ax² + c et a(x − x₁)(x − x₂), quelle forme convient (axe de symétrie : axe des ordonnées, sommet
   (0 ; 5), aucune racine) ? ax² + c, c = 5. b) f(200) = 45 donne 40 000a = 40, a = 0.001 : f(x) = 0.001x² + 5. c) Tableau de variation sur [−200 ; 200].
2. Les suspentes. Une suspente tous les 50 m, de x = −150 à x = 150. a) f(0) = 5, f(50) = 7.5, f(100) = 15, f(150) = 27.5. b) Sans autre calcul, longueurs en −50, −100, −150 (symétrie). Longueur totale des 7 suspentes : 105 m.
   c) À mi-chemin entre le milieu du pont et un pylône, le câble est-il monté de la moitié des 40 m ? Non : de 10 m, le quart (moitié de la distance, au carré : le quart).
3. Un projecteur. On fixe des projecteurs sur le câble à 30 m au-dessus du tablier. f(x) = 30 : x² = 25 000, x ≈ −158 ou 158 (à 1 m près). À quelle distance du pylône le plus proche ? environ 42 m.
4. Un autre repère. Une ingénieure mesure la distance x depuis le pylône de gauche : la hauteur est g(x) = 0.001x² − 0.4x + 45, x dans [0 ; 400]. a) Résoudre g(x) = 45 : x(0.001x − 0.4) = 0, x = 0 ou 400. Que sont ces deux points ? les hauts des pylônes.
   b) En déduire l'axe de symétrie (x = 200) et le sommet (200 ; 5). Tableau de variation. c) Est-ce le même câble ? Développer f(x − 200) = 0.001(x − 200)² + 5 et retrouver g(x). (Expliquer dans l'énoncé : le point à x mètres du pylône de gauche a pour abscisse x − 200 dans le premier repère.)

Autonome : trouver f (sans que la forme soit donnée ; l'énoncé rappelle qu'on choisit un repère et donne O) ; longueur totale des 7 suspentes ; projecteurs à 30 m ; g donnée : retrouver le point le plus bas par le calcul.
Lettres déclarées : f, g.

## C02 « Le boulet de Galilée »

Contexte (seuls faits à donner) : on a longtemps cru qu'un boulet de canon filait en ligne droite avant de retomber. En 1638, Galilée montre que, si on néglige l'effet de l'air, sa trajectoire est une parabole. Son idée : séparer
deux mouvements ; à l'horizontale, le boulet avance toujours à la même vitesse ; à la verticale, il tombe comme une pierre qu'on lâche. Arrondi : au bout de t secondes, une pierre lâchée est tombée de 5t² mètres (dire que c'est une valeur arrondie).

1. Un tir à l'horizontale. Du haut d'une falaise de 45 m, un canon tire à l'horizontale un boulet à 20 m/s. Après t secondes : distance horizontale x = 20t, hauteur y = 45 − 5t². a) Tableau t = 0, 1, 2, 3 : x = 0, 20, 40, 60 ; y = 45, 40, 25, 0. Placer les points.
   b) Exprimer t en fonction de x ; montrer que y = 45 − 0.0125x². Pourquoi est-ce une parabole ? forme ax² + c. c) Au même instant, on lâche une pierre du haut de la falaise : quand touche-t-elle l'eau ? En même temps : 3 s. Étonnant, mais la vitesse horizontale ne change pas la chute.
2. Un tir vers le haut. Le canon est au sol, incliné. Hauteur du boulet à la distance horizontale x : f(x) = x − 0.005x². a) f(x) = x(1 − 0.005x), racines 0 et 200 : le boulet retombe à 200 m ; cette distance s'appelle la portée.
   b) Axe x = 100, sommet (100 ; 50) : hauteur maximale 50 m. Tableau de variation sur [0 ; 200]. c) Un rempart de 30 m de haut est à 160 m du canon : f(160) = 32 : le boulet passe 2 m au-dessus.
3. Au-dessus de 32 m. a) Vérifier que f(x) − 32 = −0.005(x − 40)(x − 160). b) Tableau de signes. c) Entre quelles distances le boulet est-il à plus de 32 m de haut ? entre 40 m et 160 m.
4. Quelle inclinaison ? Même vitesse de départ, deux autres inclinaisons : g(x) = 2x − 0.0125x² (canon plus relevé), h(x) = 0.5x − 0.003125x² (canon plus couché). a) Racines : 0 et 160 pour les deux : même portée, 160 m. b) Hauteurs maximales : en x = 80,
   g(80) = 80 m, h(80) = 20 m. c) Figure du corrigé : les trois trajectoires. Comparer avec 200 m : le tir de la question 2 va le plus loin. Fait à donner : c'est l'inclinaison à 45°, et Galilée montre qu'aucune autre ne va plus loin. Dire au corrigé : avec l'air, la vraie portée est plus courte et la courbe n'est plus symétrique.

Autonome : tir horizontal (tableau, équation, pierre lâchée) ; f : portée, hauteur maximale, rempart de 30 m à 160 m ; au-dessus de 32 m (forme factorisée donnée à vérifier) ; g et h : comparer portée et hauteur maximale.
Figure au corrigé 4 : bloc `courbe`, x de 0 à 200, y de 0 à 90. Lettres déclarées : f, g, h.

## C03 « Le prix qui rapporte le plus »

Contexte (seul fait à donner) : en 1838, le mathématicien français Augustin Cournot imagine le propriétaire d'une source d'eau minérale, seul à vendre cette eau. À quel prix la vendre pour gagner le plus possible ? Nombres inventés.
Prix d'une bonbonne : x euros, x dans [0 ; 12]. Nombre de bonbonnes vendues par jour : 1 200 − 100x.

1. Trop cher ou pas assez ? Au début, l'eau ne coûte rien : elle coule toute seule. La recette est R(x) = prix × quantité. a) R(1) = 1 100, R(4) = 3 200, R(8) = 3 200, R(10) = 2 000. b) Vendre le plus de bonbonnes possible, est-ce gagner le plus ? Non : à 1 €, 1 100 bonbonnes et 1 100 € seulement ; à 4 €, 800 bonbonnes et 3 200 €.
   c) Montrer que R(x) = −100x(x − 12). Racines 0 et 12 : interpréter chacune.
2. Le sommet. a) Allure (a = −100 < 0), axe x = 6. b) Tableau de variation sur [0 ; 12]. c) Prix idéal 6 €, 600 bonbonnes, recette 3 600 €.
3. Assez pour vivre. Il lui faut au moins 3 200 € par jour. a) Vérifier que R(x) − 3 200 = −100(x − 4)(x − 8). b) Tableau de signes ; prix entre 4 € et 8 €.
4. L'eau a un coût. Chaque bonbonne coûte maintenant 2 € (récipient, transport). Bénéfice B(x) = (x − 2)(1 200 − 100x) = −100(x − 2)(x − 12), pour x dans [2 ; 12]. a) L'expliquer. b) Racines 2 et 12, axe x = 7, B(7) = 2 500 €, 500 bonbonnes. c) Au prix de 6 €, celui de la plus grande recette, B(6) = 2 400 € : la plus grande recette n'est pas le plus grand bénéfice.
5. Les coûts augmentent. Le coût passe de 2 € à 4 €. a) Bénéfice C(x) = −100(x − 4)(x − 12), meilleur prix 8 €, bénéfice 1 600 €. b) Le coût a augmenté de 2 €, le prix idéal de 1 € seulement. Cas général : coût c (entre 0 et 12), racines c et 12, prix idéal (c + 12)/2 = 6 + c/2 : le vendeur ne répercute que la moitié de la hausse.
   (Coût c : lettre expliquée. Dans la guidée, le cas général est accompagné ; éviter toute confusion entre la fonction C et le coût c : nommer la fonction D.)

Autonome : recette, prix idéal sans coût ; prix qui rapportent au moins 3 200 € (forme donnée) ; bénéfice avec un coût de 2 €, comparaison ; coût c quelconque, prix idéal.
Figure au corrigé 4 : R (sur [0 ; 12]) et B (sur [2 ; 12]) avec leurs sommets. Lettres déclarées : R, B, D.

## C04 « La courbe de Laffer : un modèle et ses limites »

Contexte (seuls faits à donner) : « Trop d'impôt tue l'impôt » : cette idée est souvent illustrée par une courbe qui porte le nom de l'économiste américain Arthur Laffer. On raconte qu'il l'a dessinée sur une serviette de restaurant, en 1974. L'idée : si le taux est de 0 %, l'État ne reçoit rien ; s'il est
de 100 %, plus personne n'a intérêt à travailler ou à déclarer ses revenus, et l'État ne reçoit rien non plus. Pays **imaginaire**, impôt à taux unique x %, x dans [0 ; 100]. Ton neutre : ni pour ni contre l'impôt.

1. Un premier modèle. Revenus déclarés au taux x : 800 − 8x milliards d'euros. a) Au taux 0 : 800 ; au taux 50 : 400 ; au taux 100 : 0. Pourquoi baissent-ils quand x augmente ? b) Recette f(x) = (x/100)(800 − 8x) = 8x − 0.08x². c) Montrer f(x) = −0.08x(x − 100), racines 0 et 100, interpréter.
2. Le sommet. a) Axe x = 50, f(50) = 200 milliards. b) Tableau de variation sur [0 ; 100]. c) Le pays est à 70 % : f(70) = 168 ; passer à 60 % : f(60) = 192 : la recette augmente. Il est à 30 % : f(30) = 168 ; passer à 20 % : 128 : elle diminue. « Baisser les impôts rapporte plus » : vrai seulement à droite du sommet.
3. Obtenir au moins 168 milliards. a) Vérifier f(x) − 168 = −0.08(x − 30)(x − 70). b) Tableau de signes : entre 30 % et 70 %. c) Deux taux donnent exactement 168 ; lequel les habitants préfèrent-ils sans doute ? (30 % : même recette, moins d'impôt pour chacun.)
4. Et si les habitants réagissent autrement ? Personne ne connaît la vraie formule. Modèle g : revenus déclarés 800 − 10x (x dans [0 ; 80]) : g(x) = 8x − 0.1x² ; modèle h : 800 − 5x : h(x) = 8x − 0.05x² sur [0 ; 100]. a) g(x) = 0 : 0 et 80, sommet (40 ; 160). b) h(x) = 0 : 0 et 160 (hors de l'intervalle, mais utile pour l'axe), sommet (80 ; 320) ; h(100) = 300 : ce modèle
   ne respecte pas l'idée de départ (au taux 100 %, les gens déclareraient encore 300 milliards) : peu réaliste. c) Le pays est à 45 %. Un ministre dit : « Baissons le taux à 40 %, l'État recevra plus. » f : 198 → 192, faux ; g : 157.5 → 160, vrai ; h : 258.75 → 240, faux.
5. Conclure. a) Avec les trois modèles, le sommet est à 50 %, 40 %, 80 % : la forme en cloche ne suffit pas, il faut savoir où l'on est ; les économistes en discutent, et la réponse dépend de l'impôt et du pays. b) Le taux qui rapporte le plus à l'État est-il forcément le meilleur ? Question ouverte : le modèle ne le dit pas ; c'est un choix de société
   (à quoi sert l'argent, comment l'effort est partagé). Corrigé court et neutre.

Autonome : f, sommet, 70 → 60 et 30 → 20 ; au moins 168 (forme donnée) ; g et h, phrase du ministre ; que peut-on conclure de la courbe de Laffer ?
Figure au corrigé 4 : les trois courbes avec leurs sommets, x de 0 à 100, y de 0 à 350. Aucune figure dans l'énoncé. Lettres déclarées : f, g, h.
