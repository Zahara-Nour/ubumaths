# Plan des exercices (mathématiques fixées)

(A) = variante autonome demandée en plus de la guidée. Résultats à vérifier par le calcul ; signaler toute erreur.

## Fiche « Loi géométrique · Grands classiques » → `classiques/`

Catégorie `application`. S1 « Attendre un succès » (C01, C02), S2 « Évaluer un risque » (C03).

- **C01 « Le collectionneur de vignettes »** (A) — Chaque paquet de céréales contient une figurine, choisie au hasard parmi 6 modèles, tous aussi
  probables, indépendamment des autres paquets. Combien de paquets, en moyenne, pour la collection complète ?
  1. Il a déjà 4 modèles différents. X = nombre de paquets jusqu'à un modèle nouveau : loi géométrique, p = 2/6 = 1/3. P(X = 2) = 2/9,
     P(X > 5) = (2/3)⁵ = 32/243 ≈ 0.1317, E(X) = 3.
  2. Il a i modèles différents, i de 0 à 5 : p = (6 − i)/6, nombre moyen de paquets pour un modèle nouveau 6/(6 − i).
  3. N = nombre total de paquets. On admet que l'espérance d'une somme est la somme des espérances :
     E(N) = 6/6 + 6/5 + 6/4 + 6/3 + 6/2 + 6/1 = 14.7. Les trois premiers modèles : 3.7 paquets ; les trois derniers : 11 ; le dernier seul : 6.
  4. Il manque un seul modèle ; 10 paquets déjà ouverts sans le trouver. Probabilité qu'il en faille plus de 6 encore : absence de mémoire,
     (5/6)⁶ ≈ 0.3349 ; nombre moyen de paquets encore à ouvrir : toujours 6. « Il finira bien par arriver bientôt » est faux.
  5. Album de n vignettes, achetées une par une : E = n(1 + 1/2 + … + 1/n). Fonction Python `moyenne(n)`. `moyenne(6)` = 14.7, n = 50 ≈ 225,
     n = 100 ≈ 518.7, n = 660 ≈ 4 666 (un album de 660 vignettes, nombre choisi pour l'exercice). Les 50 dernières vignettes de l'album
     de 660 : 660 × (1 + 1/2 + … + 1/50) ≈ 2 969 achats, plus de 60 % du total (≈ 63.6 %). La première moitié (330) : ≈ 457 achats.
     Conclusion : échanger avec des amis ou commander les dernières vignettes à l'unité. Pas de prix réel, pas de marque.
  6. Simulation Python `collection(n)` : renvoie le nombre de paquets d'une collection complète (`randint`, liste des modèles obtenus) ; moyenne de
     10 000 collections de 6, à comparer à 14.7. L'élève sans ordinateur doit pouvoir répondre au reste.
- **C02 « Des naissances jusqu'à la première fille »** (A) — Pays imaginaire : chaque couple a des enfants jusqu'à la première fille, puis s'arrête. Y aura-t-il
  plus de filles que de garçons ? Modèle : chaque naissance donne une fille avec la probabilité 1/2, indépendamment des autres.
  1. X = nombre d'enfants d'une famille : loi géométrique de paramètre 1/2. P(X = 1) = 1/2, P(X = 2) = 1/4, P(X = 3) = 1/8 ; P(X > 4) = 1/16.
     Diagramme en barres au corrigé (ou énoncé, sans rien donner).
  2. E(X) = 2. Chaque famille a exactement une fille ; G = X − 1 garçons, E(G) = 1. Autant de filles que de garçons en moyenne : la règle ne change rien.
     Explication sans calcul : à chaque naissance du pays, une chance sur deux, quelle que soit la règle d'arrêt.
  3. Plus réaliste : le couple s'arrête à la première fille, ou au quatrième enfant. Y = nombre d'enfants : P = 1/2, 1/4, 1/8, 1/8 ; E(Y) = 15/8.
     Nombre de filles : 1 avec probabilité 15/16, 0 avec probabilité 1/16, moyenne 15/16. Garçons : 0, 1, 2, 3, 4 avec probabilités
     1/2, 1/4, 1/8, 1/16, 1/16 ; moyenne 15/16. Encore l'égalité.
  4. D'où vient l'impression contraire ? Toujours avec quatre enfants au plus : part des filles dans chaque famille : 1, 1/2, 1/3, 1/4, 0 avec probabilités 1/2, 1/4, 1/8, 1/16, 1/16.
     Moyenne de ces parts : 131/192 ≈ 0.68, alors que la moitié des enfants du pays sont des filles. Moyenne des parts ≠ part de l'ensemble : les
     familles à beaucoup de garçons sont peu nombreuses mais comptent beaucoup d'enfants.
  5. En réalité naissent environ 105 garçons pour 100 filles : p = 100/205 = 20/41. E(X) = 2.05, 1.05 garçon par fille : le rapport des naissances, sans changement.
  6. Autre règle : jusqu'à avoir au moins une fille et au moins un garçon (p = 1/2). Z = 1 + W, W = attente, après le premier enfant, d'un enfant de l'autre
     sexe, loi géométrique de paramètre 1/2 ; E(Z) = 3 ; P(Z > 4) = P(W > 3) = 1/8.
  Ton neutre : aucun jugement, aucun pays réel, aucune raison donnée au choix des familles.
- **C03 « La crue centennale »** (A) — Une crue « centennale » a une chance sur cent d'être atteinte ou dépassée chaque année. À Paris, la crue de la Seine de
  janvier 1910 sert de référence. Modèle : une fois par an au plus, années indépendantes, p = 0.01. X = rang de la première année de crue.
  1. Loi géométrique, 0.01 ; E(X) = 100, d'où « période de retour » 100 ans. Quelqu'un en déduit : « Une crue tous les cent ans. »
  2. Au moins une crue : en 10 ans 1 − 0.99¹⁰ ≈ 0.0956 ; pendant un prêt de 30 ans 1 − 0.99³⁰ ≈ 0.2603 ; en 100 ans 1 − 0.99¹⁰⁰ ≈ 0.6340. Donc plus d'une chance
     sur trois (0.3660) qu'un siècle n'en voie aucune. Nombre de crues en 100 ans : loi binomiale (100 ; 0.01) ; P(exactement une) ≈ 0.3697 ;
     P(au moins deux) ≈ 0.2642.
  3. Durée à partir de laquelle la probabilité d'au moins une crue dépasse 0.9 : ln 0.1 / ln 0.99 ≈ 229.1, soit 230 ans (0.99²²⁹ ≈ 0.1001 ; 0.99²³⁰ ≈ 0.0991).
  4. Absence de mémoire : aucune crue depuis 110 ans : probabilité d'en voir une dans les 10 ans à venir : 1 − 0.99¹⁰, toujours ≈ 0.0956. Une crue l'an dernier : même
     réponse. Ni « on est tranquille pour cent ans », ni « elle est en retard ».
  5. Digue prévue pour 50 ans, dimensionnée pour une crue de période de retour T (p = 1/T). Avec T = 100 : 1 − 0.99⁵⁰ ≈ 0.3950. On veut un risque d'au
     plus 5 % sur 50 ans : (1 − p)⁵⁰ ≥ 0.95, p ≤ 1 − exp(ln 0.95 / 50) ≈ 0.001025, T ≥ 975.3 : crue presque millénale. Avec T = 1 000 : 1 − 0.999⁵⁰ ≈ 0.0488.
  6. Climat : si p passe à 0.02, la période de retour tombe à 50 ans et le risque sur 30 ans à 1 − 0.98³⁰ ≈ 0.4545. Limites du modèle : p constant, années indépendantes.
  Variante autonome : ajouter « la probabilité d'au moins une crue de période T en T années », 1 − (1 − 1/T)^T pour T = 10, 50, 100, 1 000 : ≈ 0.6513 ;
  0.6358 ; 0.6340 ; 0.6323 : elle change très peu, toujours au-dessus de 0.63 (conjecture par le calcul).

## Fiche « Loi géométrique · Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. S1 « Vers le supérieur » (P01), S2 « Au-delà du programme » (P02).

- **P01 « Démontrer que l'espérance vaut 1/p »** (A) — En cours, on admet E(X) = 1/p. X prend une infinité de valeurs : l'énoncé définit
  E(X) comme la limite, si elle existe et est finie, de S_n = 1 × P(X=1) + 2 × P(X=2) + … + n × P(X=n) (définition valable pour une variable à valeurs
  entières positives). Notation q = 1 − p, 0 < p < 1.
  1. Exemple p = 1/2 : S_1 = 1/2, S_2 = 1, S_3 = 11/8, S_4 = 13/8. Conjecture (programme `somme(n, p)`) : 2. S_10 ≈ 1.9883.
  2. Preuve. U_n = 1 + 2q + 3q² + … + n qⁿ⁻¹, S_n = pU_n. U_n − qU_n = 1 + q + … + qⁿ⁻¹ − n qⁿ. Donc S_n = (1 − qⁿ)/p − n qⁿ. Vérifier avec p = 1/2, n = 4 : 13/8.
  3. Limite de n qⁿ (forme indéterminée : n grandit, qⁿ tend vers 0). Poser r = √q, 0 < r < 1. Chacun des n nombres 1, r, …, rⁿ⁻¹ est supérieur à rⁿ, donc
     n rⁿ ≤ 1 + r + … + rⁿ⁻¹ ≤ 1/(1 − r). Donc 0 ≤ n qⁿ = (n rⁿ) rⁿ ≤ rⁿ/(1 − r) → 0, gendarmes. Conclusion S_n → 1/p.
  4. Seconde idée, courte : ce qui se passe après la première épreuve. Succès : une épreuve. Échec : une épreuve perdue, et tout recommence comme au début.
     Si m est l'espérance, m = p × 1 + q × (1 + m), donc m = 1/p. Ce raisonnement suppose que m existe : c'est pourquoi la question 3 était utile.
  5. Une attente sans moyenne. Urne : une boule rouge, une noire. On tire au hasard ; si la boule est noire, on la remet en ajoutant une noire de plus ; on s'arrête à la
     première rouge. Y = nombre de tirages. P(Y > k) = 1/2 × 2/3 × … × k/(k+1) = 1/(k+1) ; tend vers 0 : la rouge finit par sortir, avec probabilité aussi
     proche de 1 qu'on veut. P(Y = k) = 1/k − 1/(k+1) = 1/(k(k+1)). S_n = 1/2 + 1/3 + … + 1/(n+1). De k + 1 à 2k, k termes tous ≥ 1/(2k), leur somme vaut au
     moins 1/2 : donc S_n dépasse tout nombre (S_1 = 1/2, S_3 ≥ 1, S_7 ≥ 3/2, S_15 ≥ 2…). Pas d'espérance finie. Contraste : écrire « m = … » sans
     vérifier que m existe peut tromper.
- **P02 « Pile-face ou pile-pile : lequel arrive en premier ? »** (A) — Pièce équilibrée lancée jusqu'à voir une suite de deux résultats consécutifs. Écriture des lancers :
  P pour pile, F pour face, dans un texte comme FFPF ; une probabilité s'écrit toujours P(…) avec parenthèses (le dire). A = rang du lancer où « pile-face » est
  complété pour la première fois ; B = idem pour « pile-pile ». Exemple FFPPF : B = 4, A = 5. Notion à expliquer dans l'énoncé, sur un autre exemple (le premier 6 d'un dé :
  m = 1/6 × 1 + 5/6 × (1 + m), m = 6) : « moyenne en suivant la première étape » ; existence des moyennes admise.
  1. La course : même série de lancers, Ana mise sur pile-face, Bilal sur pile-pile. Dès le premier pile, le lancer suivant décide : 1/2 chacun. Jeu équitable.
     Conjecture spontanée : même attente moyenne.
  2. Attente de pile-face : attendre le premier pile (loi géométrique 1/2, moyenne 2), puis le premier face qui suit (moyenne 2) : E(A) = 4 (espérance d'une somme admise).
  3. Attente de pile-pile : premier pile, puis un lancer : gagné, ou tout recommence. m = 2 + 1 + (1/2) × m, m = 6. E(B) = 6.
  4. Comprendre : quand Bilal rate (pile puis face), il perd tout ; quand Ana rate (pile puis pile), elle garde un pile d'avance. La course finit en moyenne au bout de
     3 lancers ; ensuite le perdant attend encore 2 lancers en moyenne si c'est Ana, 6 si c'est Bilal : 3 + 1/2 × 2 = 4 et 3 + 1/2 × 6 = 6.
  5. Lois exactes : P(A = n) = (n − 1)/2ⁿ (les séries sans pile-face avant la fin : des F, puis des P, puis F). Séries de n lancers sans pile-pile : c_1 = 2, c_2 = 3,
     c_{n} = c_{n−1} + c_{n−2} (selon le dernier résultat) : 2, 3, 5, 8, 13 (Fibonacci). P(B > 4) = 8/16 = 1/2, P(A > 4) = 5/16.
  6. Le jeu de Penney (Walter Penney, 1969) : chacun choisit une suite, la première apparue gagne. Contre pile-pile, choisir face-pile : pile-pile ne gagne que si les deux premiers
     lancers sont pile (sinon, le premier « pile-pile » qui vient plus tard est précédé d'un face) : 1/4 contre 3/4. À trois : pile-pile-pile contre face-pile-pile : 1/8 contre 7/8.
     Programme de simulation `duel(a, b)` : fréquence de victoire de a sur 10 000 parties, à vérifier par le calcul.
