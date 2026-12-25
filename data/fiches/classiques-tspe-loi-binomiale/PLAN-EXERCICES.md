# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats vérifiés par le calcul ; signaler toute erreur.

C02, C04 et C06 reposent tous sur « le succès l'emporte à la majorité ». Chacun garde son angle : C02 compare deux polynômes et
étudie leur différence ; C04 démontre une relation entre n et n + 2 jurés ; C06 compare des coûts et des probabilités très petites. Aucun
énoncé ne renvoie à un autre.

## Fiche « Loi binomiale · Grands classiques » → `classiques/`

Catégorie `application`. S1 « Des jeux et des paris » (C01, C02, C03), S2 « Décider sans trop se tromper » (C04, C05, C06).

- **C01 « La question de Pepys à Newton »** (A) — En 1693, Samuel Pepys demande à Isaac Newton lequel de trois paris est le plus sûr : (I) au
  moins un 6 avec 6 dés, (II) au moins deux 6 avec 12 dés, (III) au moins trois 6 avec 18 dés. Dés équilibrés. Raisonnement tentant : « deux fois
  plus de dés, deux fois plus de 6 demandés, donc mêmes chances ». Lois B(6 ; 1/6), B(12 ; 1/6), B(18 ; 1/6). P(I) = 1 − (5/6)⁶ = 31 031/46 656 ≈ 0.6651 ;
  P(II) = 1 − (5/6)¹² − 12 × (1/6)(5/6)¹¹ ≈ 0.6187 ; P(III) ≈ 0.5973 (P(X = 0), P(X = 1), P(X = 2) ≈ 0.0376, 0.1352, 0.2299). Le pari I est le plus sûr.
  Obtenir exactement un, deux, trois 6 : 0.4019, 0.2961, 0.2452 : la probabilité de tomber juste sur la proportion attendue baisse aussi. Combien
  de dés pour que « au moins deux 6 » vaille au moins le pari I ? 13 dés : 0.6635, pas assez ; 14 dés : 0.7040, donc 14.
  Python : fonction `proba(n, k)` = P(X ≥ k) pour X ~ B(n ; 1/6), avec `comb` de `math`, et boucle sur N : au moins N six avec 6N dés, N = 1 à 5 : 0.6651,
  0.6187, 0.5973, 0.5845, 0.5757 ; N = 10 : 0.5536 ; N = 100 : 0.5170. Conjecture : la suite décroît et semble s'approcher de 0.5 (ne pas démontrer). Autonome :
  classer les trois paris, les 14 dés, la conjecture au programme.
- **C02 « Gagner en trois sets ou en cinq ? »** (A) — A gagne chaque set avec la probabilité p (0 < p < 1), indépendamment ; q = 1 − p. Match en 2 sets gagnants (3 sets au plus)
  ou 3 sets gagnants (5 au plus). Idée : imaginer que tous les sets sont joués même si le match est fini ; expliquer pourquoi le vainqueur ne
  change pas. Alors X ~ B(3 ; p), Y ~ B(5 ; p). T(p) = P(X ≥ 2) = 3p² − 2p³ ; C(p) = P(Y ≥ 3) = 10p³ − 15p⁴ + 6p⁵ (choisir des noms de fonctions f et g). p = 0.6 : 0.648 et
  0.68256. p = 1/2 : 1/2 et 1/2. Différence d(p) = g(p) − f(p) = 3p²(1 − p)²(2p − 1) (à vérifier par développement) : signe de 2p − 1 : le format long
  avantage le meilleur. Le gain maximal : d'(p) = 6p(1 − p)(−5p² + 5p − 1) ; sur ]1/2 ; 1[ maximum en p = (5 + √5)/10 ≈ 0.724, où p(1 − p) = 1/5, d = 3√5/125 ≈ 0.0537 :
  moins de 5.4 points de plus, au mieux. (Vérifier la dérivée.) Durée, p = 0.6 : en 2 sets gagnants : 2 sets 0.52 ; 3 sets 0.48 ; moyenne 2.48. En 3 sets gagnants : 3 sets : p³ + q³ = 0.28 ;
  4 sets : 3pq(p² + q²) = 0.3744 (le vainqueur gagne le 4e set et deux des trois premiers) ; 5 sets : 6p²q² = 0.3456 ; moyenne 4.0656.
  Python : plus petit nombre m de sets gagnants pour que A gagne le match avec une probabilité d'au moins 0.95 ; p = 0.6 : m = 34 (67 sets
  au plus, ≈ 0.9515 ; m = 33 : ≈ 0.9490) ; p = 0.55 : m = 135 (269 sets au plus, ≈ 0.9501). ```courbe``` de f et g au corrigé. Pas d'espérance de la loi binomiale. Autonome :
  f et g, comparaison, gain maximal.
- **C03 « Les boîtes d'allumettes de Banach »** (A) — Problème proposé par Hugo Steinhaus en hommage à Stefan Banach. Deux boîtes de n allumettes, une dans chaque poche ; chaque fois on
  choisit une poche au hasard (1/2), indépendamment, et on prend une allumette. Un jour on ouvre une boîte et on la trouve vide. K = nombre d'allumettes
  restant alors dans l'autre. Bien préciser : on s'arrête quand on OUVRE une boîte vide, pas quand on prend la dernière. Entraînement n = 2 : P(K = 0) = 3/8, P(K = 1) = 3/8, P(K = 2) = 1/4
  (chemins : K = 2 : GGG ou DDD, 2 × 1/8). Cas général : on trouve vide la boîte de gauche avec k à droite : parmi les 2n − k premiers choix, n
  à gauche et n − k à droite, puis encore à gauche. P(K = k) = 2 × binom(2n − k ; n)(1/2)^(2n−k) × 1/2 = binom(2n − k ; n)/2^(2n−k), 0 ≤ k ≤ n. n = 4 :
  35/128, 35/128, 15/64, 5/32, 1/16 (en 256e : 70, 70, 60, 40, 16 ; total 256). E(K) = 374/256 = 187/128 ≈ 1.46. Rapport P(K = k + 1)/P(K = k) = 2(n − k)/(2n − k) pour 0 ≤ k ≤ n − 1 : égal
  à 1 pour k = 0, < 1 ensuite : les valeurs les plus probables sont toujours 0 et 1, à égalité. n = 50, Python : P(K = 0) ≈ 0.0796 ; P(K ≤ 5) ≈ 0.4616 et
  P(K ≤ 6) ≈ 0.5295 : une fois sur deux il reste au plus 6 allumettes ; P(K ≤ 16) ≈ 0.9370, P(K ≤ 17) ≈ 0.9525 ; E(K) ≈ 7.04. ```barres``` au corrigé (n = 4). Autonome :
  loi générale, valeurs les plus probables, n = 50 par programme.
- **C04 « Le théorème du jury de Condorcet »** (A) — Condorcet, 1785. n jurés, n impair ; chacun trouve la bonne réponse avec la probabilité p, indépendamment ; décision à la
  majorité ; M_n probabilité que la décision soit bonne. p = 0.6 : M_1 = 0.6, M_3 = 0.648, M_5 = 0.68256. Relation : n = 2m + 1 jurés, on en ajoute
  deux. La décision ne change de sens que si l'avance était d'une seule voix : d'erronée à juste : m votes justes sur n, puis deux justes ; de juste à erronée : m + 1 justes, puis deux faux.
  M_(2m+3) − M_(2m+1) = binom(2m+1 ; m) p^(m+1) q^(m+1) (2p − 1) (utiliser binom(2m+1 ; m) = binom(2m+1 ; m+1)). Contrôle p = 0.6 : 0.03456 (m = 1), puis M_7 = 0.68256 + 0.027648 = 0.710208.
  Conclusion : p > 1/2 : ajouter des jurés améliore toujours la décision ; p < 1/2 : l'aggrave (p = 0.4 : 0.4 ; 0.352 ; 0.31744 ; M_51 ≈ 0.0735) ; p = 1/2 : 1/2 toujours. On admet la limite
  1 si p > 1/2, 0 si p < 1/2. Python à la calculatrice ou programme : p = 0.6 : au moins 0.95 à partir de 67 jurés (M_65 ≈ 0.9490, M_67 ≈ 0.9515) ; p = 0.51 : 6 763 jurés
  (donné, le programme doit utiliser la relation, sinon nombres trop petits). Limites du théorème : (1) trois personnes inégales, 0.9, 0.6, 0.6, majorité : 0.9 × (1 − 0.4²) + 0.1 × 0.6² = 0.756 + 0.036 = 0.792 < 0.9 : l'expert
  seul fait mieux. (2) Tous copient le premier : M_n = p, l'indépendance est essentielle. Autonome : relation, conséquence, l'expert.
- **C05 « La dame qui goûte le thé »** (A) — Ronald Fisher, 1935. Une dame affirme reconnaître, au goût, si le lait a été versé avant ou après le thé. Règle : on la croit si le
  hasard seul aurait donné un aussi bon résultat (ou meilleur) avec une probabilité d'au plus 5 %. Protocole 1 : 8 tasses, chacune préparée à pile ou face ; si elle répond au hasard,
  X ~ B(8 ; 1/2) : P(X = 8) = 1/256 ≈ 0.0039 ; P(X ≥ 7) = 9/256 ≈ 0.0352 ; P(X ≥ 6) = 37/256 ≈ 0.1445 : il faut au moins 7 bonnes réponses. Si elle a vraiment un
  talent, 0.8 par tasse : P(X ≥ 7) ≈ 0.5033 pour B(8 ; 0.8) : on la rate une fois sur deux. 20 tasses : seuil 15 (P(X ≥ 15) ≈ 0.0207, P(X ≥ 14) ≈ 0.0577) ; talent 0.8 reconnu : ≈ 0.8042.
  Protocole 2 (celui de Fisher) : 4 tasses de chaque sorte, elle le sait et en désigne 4 : binom(8 ; 4) = 70 choix ; tout juste : 1/70 ≈ 0.0143 ; exactement 3 bonnes sur les 4 désignées : 4 × 4/70 = 16/70 ; au moins 3 : 17/70 ≈ 0.243 :
  une seule erreur (donc deux tasses mal classées) et on ne la croit pas. Avec 6 tasses (3 et 3) : 1/20 = 0.05, tout juste au seuil ; 4 tasses : 1/6. Interprétation à ne pas
  rater : 0.0143 n'est pas la probabilité qu'elle réponde au hasard. Autonome : deux protocoles, talent 0.8 et 20 tasses.
- **C06 « Corriger les erreurs en répétant le message »** (A) — Un message de bits (0 ou 1) passe par un canal qui inverse chaque bit avec la probabilité p, indépendamment. On envoie chaque bit r fois (r impair),
  le récepteur garde la valeur majoritaire. p = 0.1, r = 3 : bit faux avec P(X ≥ 2) = 0.028, X ~ B(3 ; p). Cas général r = 3 : e(p) = 3p² − 2p³ ; e(p) − p = −p(1 − p)(1 − 2p) :
  répéter aide ssi p < 1/2. Répéter 2 fois : une inversion se détecte (deux bits différents : 2p(1 − p)) mais ne se corrige pas ; une double inversion passe inaperçue (p²). p = 0.01, message de 1 000
  bits : sans répétition 0.99¹⁰⁰⁰ ≈ 0.000043 ; r = 3 : e = 0.000298, message intact (1 − e)¹⁰⁰⁰ ≈ 0.7423 ; r = 5 : e ≈ 9.85 × 10⁻⁶, ≈ 0.9902 ; r = 7 : e ≈ 3.42 × 10⁻⁷, ≈ 0.99966. Python : plus petit r
  impair pour au moins 0.999 : r = 7, soit 7 000 bits envoyés. Mieux que répéter : on admet qu'un code de Richard Hamming (1950) transforme 4 bits en 7 et corrige toute erreur unique dans le bloc : bloc juste si au plus une
  inversion sur 7 : 0.99⁷ + 7 × 0.01 × 0.99⁶ ≈ 0.99797 (au-delà, on le compte faux) ; 250 blocs : ≈ 0.6015 pour 1 750 bits envoyés, contre 0.7423 pour 3 000. Tableau coût/fiabilité au corrigé. Autonome : condition p < 1/2, choix de r, Hamming.

## Fiche « Loi binomiale · Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. Une seule section, S1 « Vers le supérieur ».

- **P01 « La loi de Poisson : compter des évènements rares »** (A) — Exemple d'ouverture : X_n ~ B(n ; 2/n), P(X_n = k) pour k = 0 à 4 : n = 10 : 0.1074, 0.2684, 0.3020, 0.2013, 0.0881 ; n = 100 : 0.1326, 0.2707, 0.2734, 0.1823, 0.0902 ; n = 1 000 :
  0.1351, 0.2707, 0.2709, 0.1806, 0.0902 : les lignes se stabilisent. λ > 0, n > λ, X_n ~ B(n ; λ/n). (1) Limite en 0 de ln(1 + h)/h = 1 (taux de variation) ; d'où
  P(X_n = 0) = (1 − λ/n)ⁿ → e^(−λ). (2) k fixé, k < n : P(X_n = k + 1)/P(X_n = k) = (n − k)/(k + 1) × λ/(n − λ) → λ/(k + 1). (3) Récurrence sur k : P(X_n = k) → e^(−λ) λᵏ/k!.
  Définition : loi de Poisson de paramètre λ, P(Y = k) = e^(−λ) λᵏ/k! pour tout entier naturel k (Y peut prendre une infinité de valeurs ; on admet que la somme de toutes ces probabilités vaut 1 et que λ est la valeur moyenne).
  λ = 2 : 0.1353, 0.2707, 0.2707, 0.1804, 0.0902. (4) Relevé publié par Bortkiewicz en 1898 : morts par coup de pied de cheval dans des corps d'armée prussiens, 200 relevés annuels : 0 mort : 109 ;
  1 : 65 ; 2 : 22 ; 3 : 3 ; 4 : 1. Moyenne 122/200 = 0.61. Effectifs théoriques 200 P(Y = k) : 108.7, 66.3, 20.2, 4.1, 0.6. Accord remarquable ; pourquoi : beaucoup de
  soldats, risque très faible pour chacun. (5) Un livre de 300 pages, 300 coquilles placées au hasard, indépendamment : page donnée : B(300 ; 1/300), λ = 1. Sans coquille : exact 0.3673, Poisson 0.3679 ; au moins 3 : exact 0.0801 (B),
  Poisson 1 − 2.5/e ≈ 0.0803. Environ 110 pages sans coquille. ```barres``` au corrigé (relevé et théorie). Autonome : limites, relevé, livre.
- **P02 « La loi hypergéométrique : tirer sans remise »** (A) — Urne de N boules dont R rouges ; on en tire n d'un coup (ou une à une sans remise : dire que cela revient au même). X nombre de rouges : ce n'est pas une loi
  binomiale (épreuves non indépendantes) : le montrer sur l'exemple. N = 10, R = 4, n = 3 : 1/6, 1/2, 3/10, 1/30. Formule : P(X = k) = binom(R ; k) binom(N − R ; n − k)/binom(N ; n), avec la convention binom(a ; b) = 0 si b > a.
  Comparaison avec remise B(3 ; 0.4) : 0.216, 0.432, 0.288, 0.064 ; N = 1 000, R = 400 : 0.2156, 0.4326, 0.2881, 0.0637 : dans une grande population, avec ou sans remise, c'est presque pareil (sondages).
  Loto : 5 numéros sur 49 (sans le numéro chance) : 1 906 884 grilles ; 5 bons : ≈ 5.2 × 10⁻⁷ ; 3 bons : 9 460/1 906 884 ≈ 0.0050 ; aucun bon : ≈ 0.5695. Espérance : k binom(R ; k) = R binom(R − 1 ; k − 1) (k ≥ 1), de même binom(N ; n) = (N/n) binom(N − 1 ; n − 1) ;
  reconnaître la somme des probabilités d'une loi (N − 1, R − 1, n − 1), égale à 1 : E(X) = nR/N (le dire en mots : la même moyenne qu'avec remise ; donner np comme un fait connu plus tard, pas comme acquis). 1 ≤ n ≤ N, R ≥ 1 ; écrire les sommes avec des
  points de suspension. Capture et recapture : N poissons, inconnu ; 50 marqués puis relâchés ; on en repêche 40, dont 7 marqués. L(N) = P(X = 7), N ≥ 83. L(N)/L(N − 1) = (N − 50)(N − 40)/(N(N − 83)) ; ≥ 1 ssi 7N ≤ 2 000, N ≤ 285.7 : L maximale en N = 285 seul
  (≈ 0.177) : l'estimation la plus vraisemblable ; retrouver l'idée de proportion 40 × 50/7 ≈ 286. L(200) ≈ 0.0807, L(400) ≈ 0.1107 : l'estimation reste imprécise. Le poisson se dit « truite » ou « poisson », jamais avec une loi de Poisson dans le même exercice. Autonome : formule, espérance, lac.
