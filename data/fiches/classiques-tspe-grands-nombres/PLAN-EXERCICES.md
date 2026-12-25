# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats vérifiés par le calcul ; signaler toute erreur. Six questions au plus par version guidée :
regrouper, et couper d'abord ce qui est marqué « facultatif ». Aucun énoncé ne renvoie à un autre.

## Fiche « Sommes et concentration · Grands classiques » → `classiques/`

Catégorie `application`. S1 « Additionner des variables aléatoires » (C01, C02, C03), S2 « Ce que dit la loi des grands nombres » (C04, C05).

- **C01 « Les lettres mal adressées »** (A) — n lettres (n ≥ 2), n enveloppes déjà écrites ; on glisse les lettres au hasard, une par enveloppe : n! rangements
  équiprobables. X = nombre de lettres dans la bonne enveloppe. Combien en moyenne ? Le deviner pour n = 3, puis pour n = 1 000. n = 3 : les 6 rangements ; X = 0, 1, 3
  avec 1/3, 1/2, 1/6 ; pourquoi X = 2 (et en général X = n − 1) est impossible ; E(X) = 1, V(X) = 1. Cas général : X_i vaut 1 si la lettre i est bien placée,
  0 sinon ; P(X_i = 1) = (n − 1)!/n! = 1/n ; X = X_1 + … + X_n ; E(X) = n × 1/n = 1 pour tout n. Insister : la linéarité n'a pas besoin de l'indépendance.
  Variance : V(X_i) = (1/n)(1 − 1/n) ; leur somme fait 1 − 1/n, or V(X) = 1 pour n = 3 : les X_i ne sont pas indépendantes, on n'a pas le droit d'additionner les
  variances. Le bon calcul : X_i² = X_i ; pour i ≠ j, X_iX_j vaut 1 si les deux lettres sont bien placées : E(X_iX_j) = (n − 2)!/n! = 1/(n(n − 1)) ;
  X² = somme des X_i² + somme des n(n − 1) produits X_iX_j avec i ≠ j ; E(X²) = 1 + 1 = 2 ; V(X) = 2 − 1 = 1 pour tout n ≥ 2 (développer d'abord (X_1 + X_2 + X_3)²
  pour voir la formule). Bienaymé-Tchebychev : {X ≥ 5} = {|X − 1| ≥ 4} (X ≥ 0, donc X − 1 ≥ −1) ; P(X ≥ 5) ≤ 1/16, quel que soit n : même avec 1 000 lettres, il est
  rare d'en bien placer 5 (valeur exacte pour n = 30 : ≈ 0.0037, donnée). Python : `shuffle` de `random`, moyenne de X sur 10 000 rangements, n = 10 et n = 100 : proche de 1 (test avec graine).
  Autonome : E(X) = 1, l'indépendance est fausse, V(X) = 1 (indication sur X_iX_j), majoration de P(X ≥ 5).
- **C02 « Les dés de Sicherman »** (A) — George Sicherman, 1978. Deux dés équilibrés : R (rouge) faces 1, 2, 2, 3, 3, 4 ; B (bleu) faces 1, 3, 4, 5, 6, 8. Lancés ensemble,
  indépendants. Tableau à double entrée de R + B ; loi : 2 à 12 avec 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1 sur 36 : la même que deux dés ordinaires. Contrôle : E(R) = 5/2, E(B) = 9/2, somme 7 ;
  V(R) = 11/12, V(B) = 59/12, somme 35/6 = 2 × 35/12 ; ce contrôle ne prouve pas l'égalité des lois (deux lois différentes peuvent avoir même espérance et même
  variance). Les doubles les distinguent : même numéro sur les deux dés : 4/36 = 1/9 (1 : 1, 3 : 2, 4 : 1) contre 1/6. Un joueur caché derrière un écran qui n'annonce que la
  somme : peut-on deviner ses dés, même après un million de lancers ? Non, les sommes ont la même loi. S'il annonce aussi les doubles : fréquence proche de 1/9 ou de 1/6 (loi des
  grands nombres). D'où viennent-ils ? Coder un dé par un polynôme : à chaque face k on associe xᵏ, on additionne : dé ordinaire d(x) = x + x² + … + x⁶ ;
  r(x) = x + 2x² + 2x³ + x⁴ ; b(x) = x + x³ + x⁴ + x⁵ + x⁶ + x⁸. Expliquer sur un exemple que le coefficient de xˢ dans r(x)b(x) compte les issues de somme s.
  Vérifier r(x) = x(1 + x)(1 + x + x²) ; d(x) = x(1 + x)(1 + x + x²)(1 − x + x²) ; b(x) = x(1 + x)(1 + x + x²)(1 − x + x²)² ; donc r(x)b(x) = d(x)² : on a déplacé un facteur. Y en
  a-t-il d'autres ? Faces entières ≥ 1 : la somme 2 n'arrive qu'une fois, donc chaque dé a exactement une face 1 ; un seul 12 donc chaque dé a un seul maximum, et les deux maximums font 12.
  Python : essai de tous les couples de dés (`combinations_with_replacement` donné) : seulement deux couples, les dés ordinaires et ceux de Sicherman (programme fourni à
  compléter ou à lire, exécution en quelques secondes au plus). Pas d'image des dés : un tableau suffit. Autonome : loi, doubles, factorisation.
- **C03 « Ne pas mettre tous ses œufs dans le même panier »** (A) — Partie 1, les œufs : 12 œufs, chaque panier tombe avec la probabilité 0.1, indépendamment, et tous ses
  œufs cassent. C_k = nombre d'œufs cassés avec k paniers de 12/k œufs. k = 1 : E = 1.2, V = 12² × 0.09 = 12.96, σ = 3.6. k = 2 : E = 1.2, V = 2 × 6² × 0.09 = 6.48, σ ≈ 2.55. k = 12 : V = 1.08,
  σ ≈ 1.04. Cas général : V = 12.96/k. La moyenne ne change pas. Ce qui change : tout perdre 0.1, puis 0.01, puis 10⁻¹² ; mais casser au moins un œuf : 0.1, 0.19, 1 − 0.9¹² ≈ 0.718 : partager ne
  supprime pas les petites pertes, il écarte les grosses. Partie 2, l'argent (modèle simplifié, dire que ce n'est pas un conseil) : 1 000 € ; un placement, au bout d'un an, rapporte 150 € avec la probabilité 1/2
  ou fait perdre 50 €, si on y met toute la somme ; gain X : E = 50, σ = 100. On partage en n placements indépendants de même loi : G_n = (X_1 + … + X_n)/n ; E = 50, V = 10 000/n,
  σ = 100/√n. Probabilité de perdre de l'argent (G_n < 0) : si K placements gagnent, G_n = 200K/n − 50, donc G_n < 0 ssi K < n/4 : n = 1 : 0.5 ; n = 2 : 0.25 ; n = 4 : 0.0625 (K = 1
  donne exactement 0) ; n = 20 : P(K ≤ 4) ≈ 0.0059. Bienaymé-Tchebychev sans calculer la loi : P(G_n ≤ 0) ≤ P(|G_n − 50| ≥ 50) ≤ 4/n ; ≤ 0.05 dès n = 80. Partie 3, deux placements inégaux : même espérance, écarts
  types 3 et 4 (en %), indépendants ; part t dans le premier, 1 − t dans le second (0 ≤ t ≤ 1) : V(t) = 9t² + 16(1 − t)² = 25t² − 32t + 16 ; minimum en t = 16/25 = 0.64, V = 5.76,
  σ = 2.4 : moins risqué que le plus sûr des deux ! (nommer la fonction v). ```courbe``` de v au corrigé. Limite : l'indépendance. Si tous les paniers sont dans la même charrette qui verse, ou si une crise touche tous les placements,
  X_1 = … = X_n et G_n = X_1 : la variance reste 10 000. Autonome : œufs (général k), n placements, mélange optimal.
- **C04 « Combien de personnes interroger pour un sondage ? »** (A) — Proportion p inconnue d'électeurs favorables à A dans une très grande population. On interroge n personnes au
  hasard ; population si grande qu'on assimile à n épreuves indépendantes. X_i vaut 1 si la personne i est favorable. F_n = moyenne. E(F_n) = p, V(F_n) = p(1 − p)/n. p(1 − p) ≤ 1/4 (étude de x − x²,
  ou 1/4 − p(1 − p) = (p − 1/2)²). Concentration : P(|F_n − p| ≥ 0.03) ≤ 1/(4n × 0.0009) ; risque 5 % : n ≥ 5 555.6, donc 5 556. Cas général : précision δ, risque α : n ≥ 1/(4αδ²) ; précision deux fois meilleure
  (0.015) : 22 223, quatre fois plus de monde ; risque divisé par deux : deux fois plus. La taille de la population n'apparaît pas : autant de monde pour une ville de 100 000 habitants que pour un pays (tant qu'elle est très grande devant n).
  Les instituts en interrogent environ 1 000 : sont-ils imprudents ? L'inégalité ne donne qu'une condition suffisante. Loi exacte, p = 0.5, 1 000 personnes : P(|F − 0.5| ≥ 0.03) = P(X ≤ 470) + P(X ≥ 530) ≈ 0.0620
  (l'inégalité dit 0.278) ; 1 100 personnes (X ≤ 517 ou X ≥ 583) : ≈ 0.04997 : environ 1 100 suffisent (dire « pour p = 0.5 », admettre que c'est le cas le plus défavorable). Python : fonction qui calcule
  cette probabilité avec `comb`, entiers exacts, condition écrite avec des entiers (`100 * abs(2 * k - n) >= 6 * n`) et non des décimaux. Question 6, la taille ne fait pas tout : en 1936, aux États-Unis, le magazine Literary Digest reçoit plus de deux millions
  de réponses et annonce la défaite de Roosevelt, qui est élu avec environ 61 % des voix ; les personnes interrogées étaient prises surtout dans des listes de propriétaires de voitures et d'abonnés au téléphone, plus aisés, et n'ont répondu que les volontaires. Modèle : si parmi ceux qui
  répondent la proportion est p' ≠ p, F_n se rapproche de p' (loi des grands nombres) : plus n est grand, plus on est sûr de se tromper. Avec p' = 0.43 et n = 2 000 000 : P(|F_n − 0.43| ≥ 0.01) ≤ 1/800 = 0.00125. Ne pas parler d'intervalle de confiance.
  Autonome : 5 556, effet de la précision, loi exacte pour 1 000, Literary Digest.
- **C05 « Le rouge est sorti dix fois : le noir va-t-il sortir ? »** (A) — Roulette : 37 cases, 18 rouges, 18 noires, 1 verte (le zéro) ; tirages indépendants ; p = 18/37 ≈ 0.4865. (1) Dix rouges de suite : p¹⁰ ≈ 0.00074. Sachant dix rouges, noir au onzième : 18/37 ; comparer
  P(10 rouges puis noir) = P(10 rouges puis rouge) = p¹¹ : la rareté est déjà payée. (2) Est-ce si rare dans une soirée ? 1 000 tirages ; pour i de 1 à 991, Y_i vaut 1 si les tirages i à i + 9 sont tous rouges ; E(nombre) = 991 p¹⁰ ≈ 0.74 par linéarité, alors que
  les Y_i ne sont pas indépendantes. Mais ce n'est pas la probabilité d'en voir une (11 rouges de suite comptent deux fois) : simulation Python : ≈ 0.32 (valeur exacte 0.31596, contrôle par récurrence dans verif ; aux élèves : la simulation). (3) « La loi des grands nombres dit que le noir doit rattraper son retard » : dix rouges sont sortis,
  on joue encore n coups, R_n rouges parmi eux. Fréquence totale T_n = (10 + R_n)/(n + 10) ; E(T_n) = (10 + 18n/37)/(n + 10) : n = 100 : 0.5332 ; n = 1 000 : 0.4916 ; n = 10 000 : 0.4870 ; limite 18/37. L'avance moyenne de 10 rouges n'est jamais
  rattrapée, elle est diluée. (4) Écart en nombre, écart en fréquence : S_n ~ B(n ; 18/37), σ(S_n) = √(npq) avec pq = 342/1369 ≈ 0.2498, tend vers +∞ ; σ(F_n) = √(pq/n) tend vers 0. Tableau (le programme calcule n = 100 et n = 1 000 ; la ligne n = 10 000 est
  donnée) : P(|S_n − np| ≤ 10) ≈ 0.955, 0.473, 0.159 ; P(|F_n − p| ≥ 0.01) ≈ 0.842, 0.527, 0.045. (5) Bienaymé-Tchebychev : P(|S_n − np| ≥ √n) ≤ pq < 1/4 (valeurs exactes pour > √n : ≈ 0.045, 0.043, 0.045 ; vérifier ≥ et >) ; P(|F_n − p| ≥ 0.01) ≤ 0.05 dès n = 49 964.
  (6) Et si l'on n'est pas sûr de la roulette ? Dix rouges de suite feraient plutôt soupçonner qu'elle favorise le rouge, pas le noir (une phrase). Autonome : dix rouges, l'argument du rattrapage, le tableau et sa lecture.

## Fiche « Sommes et concentration · Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. S1 « Vers le supérieur » (P01), S2 « Au-delà du programme » (P02).

- **P01 « Le théorème central limite : la courbe en cloche »** (A) — Question : Bienaymé-Tchebychev majore P(|S_n − E| ≥ kσ) par 1/k² pour toutes les lois ; peut-on dire presque exactement ce qu'elle vaut ? (1) Centrer et réduire : S_n de moyenne μ_n, d'écart type σ_n ;
  Z_n = (S_n − μ_n)/σ_n : E = 0, V = 1 (le démontrer avec E(aX + b), V(aX + b)). (2) D'où vient la courbe : 2m lancers d'une pièce, S ~ B(2m ; 1/2), μ = m, σ² = m/2 = donc m = 2σ². On trace des rectangles côte à côte de largeur 1/σ centrés sur les valeurs z = (k − m)/σ, d'aire P(S = k),
  donc de hauteur σP(S = k). Rapport P(S = m + j + 1)/P(S = m + j) = (m − j)/(m + j + 1) ; variation relative : (rapport − 1) = −(2j + 1)/(m + j + 1). Avec j = zσ et un pas h = 1/σ : variation relative divisée par le pas = −σ(2zσ + 1)/(2σ² + zσ + 1), de limite −z quand σ tend vers +∞ (z fixé).
  La courbe limite f vérifie donc, on l'admet, f'(z) = −z f(z). Résolution guidée : g(z) = f(z)e^(z²/2) est constante ; f(z) = Ce^(−z²/2). Les rectangles ont une aire totale 1 ; on admet que cela impose C = 1/√(2π) ≈ 0.3989. Contrôle, 100 lancers, σ = 5 :
  σP(S = 50) ≈ 0.3979 et f(0) ≈ 0.3989 ; σP(S = 55) ≈ 0.2424 et f(1) ≈ 0.2420 ; σP(S = 60) ≈ 0.0542 et f(2) ≈ 0.0540. Variations, parité, points d'inflexion en −1 et 1 (f''(z) = (z² − 1)f(z)) ; ```courbe``` de f au corrigé. (3) Le théorème (admis) : pour un échantillon de n'importe quelle loi
  d'écart type non nul, P(a ≤ Z_n ≤ b) tend vers l'intégrale de f de a à b. Surprise : la même courbe pour un dé, une pièce, un sondage. Pas de primitive avec les fonctions connues : méthode des rectangles ou calculatrice ; Python : aire entre −k et k : 0.6827, 0.9545, 0.9973 pour k = 1, 2, 3 ; 0.95 pour 1.96.
  Comparer avec Bienaymé-Tchebychev : au moins 0, 0.75, 0.889. (4) 100 dés : μ = 350, σ = √(100 × 35/12) ≈ 17.08. Probabilité que la somme s'écarte de 350 d'au moins 30 : Bienaymé-Tchebychev ≤ 0.324 ; théorème : 30/σ ≈ 1.757 ; aire hors de [−1.757 ; 1.757] ≈ 0.079 ; valeur exacte ≈ 0.084 (donnée). (5) Taille d'un sondage :
  précision δ, risque 5 % : 1.96√(p(1 − p)/n) ≤ δ, avec p(1 − p) ≤ 1/4 : n ≥ (0.98/δ)² ; δ = 0.03 : 1 067.1 donc 1 068, contre 5 556 avec Bienaymé-Tchebychev. Autonome : équation de la courbe (rapport donné), 100 dés, sondage.
- **P02 « L'aiguille de Buffon : trouver π en jetant des aiguilles »** (A) — Buffon, XVIIIe siècle (publié en 1777). Parquet de lames parallèles de largeur d ; aiguille de longueur a ≤ d. Probabilité de toucher une rainure ? Repérage : x = distance du milieu de l'aiguille à la rainure la plus proche, 0 ≤ x ≤ d/2 ;
  θ = angle de l'aiguille avec les rainures, 0 ≤ θ ≤ π. ```figure``` dans l'énoncé (deux rainures, une aiguille, x et θ). Elle touche ssi x ≤ (a/2) sin θ. Principe expliqué : (θ ; x) est un point pris au hasard dans un rectangle, « au hasard » voulant dire que la probabilité de tomber dans une partie est l'aire de cette partie divisée
  par l'aire du rectangle ; entraînement court (par exemple le triangle sous une diagonale : 1/2). Rectangle : πd/2 ; aire sous la courbe : intégrale de (a/2) sin θ de 0 à π = a ; p = 2a/(πd). a = d : 2/π ≈ 0.6366. ```courbe``` de (1/2) sin au corrigé (a = d = 1). Où sert a ≤ d ? (la courbe reste sous x = d/2.)
  Seconde preuve, sans intégrale, par la linéarité (l'idée de Joseph-Émile Barbier, 1860) : N(L) = nombre moyen de points de contact d'un fil de longueur L ; on admet que ce nombre moyen est proportionnel à L, même si le fil est courbé (couper le fil en petits morceaux droits et additionner les espérances, que les morceaux soient indépendants ou non) :
  N(L) = cL. Un cercle de diamètre d touche toujours exactement deux fois les rainures (deux points, ou deux fois tangent, cas de probabilité nulle) : longueur πd, donc c = 2/(πd). Une aiguille droite avec a ≤ d touche 0 ou 1 fois (deux fois : probabilité nulle) : p = N(a) = 2a/(πd). Estimer π : a = d, n lancers, fréquence F_n, π ≈ 2/F_n.
  Concentration avec p(1 − p) ≤ 1/4 : écart sur F_n inférieur à 0.01 avec un risque de 5 % au plus : 50 000 lancers ; π est alors annoncé entre 2/(2/π + 0.01) ≈ 3.093 et 2/(2/π − 0.01) ≈ 3.192 : à peine une décimale. Trop beau pour être vrai : en 1901, Mario Lazzarini annonce 1 808 contacts en 3 408 lancers avec a/d = 5/6 : π ≈ 2 × (5/6) × 3408/1808 = 355/113
  ≈ 3.1415929, six décimales justes. Un contact de plus (1 809) : 3.1399 ; un de moins (1 807) : 3.1433. Donc une seule valeur du nombre de contacts donne mieux que 0.001 d'écart avec π. S ~ B(3408 ; 5/(3π)) : P(S = 1808) ≈ 0.0137. Conclusion : le nombre de lancers a sans doute été choisi pour tomber sur 355/113 (rester prudent : « très suspect »).
  Python : simuler n lancers avec `random` et `sin` ; remarquer que le programme utilise π pour tirer θ : il vérifie la formule, il ne calcule pas π à partir de rien. Autonome : p par l'aire, 50 000 lancers, Lazzarini.
