# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats à vérifier par le calcul ; signaler toute erreur.

## Fiche « Grands classiques » → `classiques/`

Catégorie `application`. S1 « Raisonner par récurrence » (C01, C02), S2 « Démontrer une convergence » (C04, C03, C05).

- **C01 « Tous les crayons sont de la même couleur »** (A) — P(n), n ≥ 1 : « dans tout groupe de n crayons, tous ont la même
  couleur ». Donner la « preuve » entière (P(1) vraie ; n + 1 crayons c_1 … c_{n+1} : sans le dernier, n crayons d'une même
  couleur ; sans le premier, de même ; donc tous). Guidée : P(1) vraie, P(2) fausse (contre-exemple) ; refaire l'argument de
  3 à 4 crayons : il est correct (P(3) ⇒ P(4) est vraie) ; nombre de crayons communs aux deux groupes : n − 1 ; l'argument
  exige n − 1 ≥ 1, donc n ≥ 2 ; il échoue seulement de 1 à 2. Conclusion : l'hérédité manque à un seul rang et tout s'écroule.
  Puis un contraste, Q(n) : 2ⁿ ≥ n². Vraie pour n = 0, 1, 2, fausse pour n = 3 (8 < 9), vraie pour n = 4 (16 ≥ 16). Hérédité
  pour n ≥ 3 : 2ⁿ⁺¹ ≥ 2n² et 2n² − (n + 1)² = n² − 2n − 1 = (n − 1)² − 2 ≥ 2 > 0. Donc Q(n) vraie pour tout n ≥ 4 et
  l'initialisation se fait à 4, pas à 0. Autonome : la « preuve », trouver l'erreur ; puis pour quels entiers 2ⁿ ≥ n² ?
- **C02 « L'inégalité de Bernoulli et la limite de qⁿ »** (A) — Par récurrence, x > −1 : (1 + x)ⁿ ≥ 1 + nx (où sert 1 + x > 0 :
  dire pourquoi). q > 1 : q = 1 + x, qⁿ ≥ 1 + nx, limite +∞ par comparaison. 0 < q < 1 : 1/q > 1, (1/q)ⁿ → +∞, donc qⁿ → 0.
  −1 < q < 0 : −|q|ⁿ ≤ qⁿ ≤ |q|ⁿ, gendarmes, limite 0. q = 0 et q = 1 à part. q = −1 : termes 1 et −1, pas de limite. q < −1 :
  termes de rang pair vers +∞, de rang impair vers −∞, pas de limite. Tableau récapitulatif. Application : 1.01ⁿ > 1 000.
  Bernoulli garantit le rang 99 901 ; un programme donne le premier rang 695. Commentaire : l'inégalité prouve la limite,
  elle ne donne pas la vitesse.
- **C04 « La somme des inverses des carrés »** (A) — S_n = 1 + 1/4 + … + 1/n², n ≥ 1. Croissante. Pour k ≥ 2 :
  1/k² ≤ 1/(k(k − 1)) = 1/(k − 1) − 1/k. S_n ≤ 2 − 1/n (par récurrence ou télescopage ; la guidée fait la récurrence :
  2 − 1/n + 1/(n + 1)² ≤ 2 − 1/(n + 1)). Donc converge vers ℓ ≤ 2. Encadrer ℓ : pour p > n,
  1/(n + 1) − 1/(p + 1) ≤ S_p − S_n ≤ 1/n − 1/p (télescopages), donc S_n + 1/(n + 1) ≤ ℓ ≤ S_n + 1/n. n = 10 : S_10 ≈ 1.549768,
  donc 1.640 < ℓ < 1.650, amplitude 1/110. Euler a démontré ℓ = π²/6 ≈ 1.6449 (admis). Comparer avec S_1000 ≈ 1.64393 : seule,
  la somme s'approche lentement ; l'encadrement à n = 10 fait mieux que S_100 ≈ 1.63498, et même que S_1000 (milieu de l'encadrement :
  ≈ 1.64522, à moins de 0.0003 de ℓ).
- **C03 « La moyenne arithmético-géométrique de Gauss »** (A) — a_0 = 2, b_0 = 1, a_{n+1} = (a_n + b_n)/2, b_{n+1} = √(a_n b_n).
  a_1 = 3/2, b_1 = √2. Par récurrence, termes strictement positifs ; a_{n+1} − b_{n+1} = (√a_n − √b_n)²/2 ≥ 0, donc a_n ≥ b_n pour tout
  n. (a_n) décroissante, (b_n) croissante ; 1 ≤ b_n ≤ a_n ≤ 2 ; chacune converge, vers ℓ et ℓ' ; à la limite dans
  a_{n+1} = (a_n + b_n)/2 : ℓ = (ℓ + ℓ')/2, donc ℓ = ℓ'. Vitesse : e_n = a_n − b_n ; (√a_n − √b_n) = e_n/(√a_n + √b_n) et
  (√a_n + √b_n)² ≥ 4 ; donc e_{n+1} ≤ e_n²/8. e_0 = 1, e_1 ≤ 1/8, e_2 ≤ 1/512, e_3 ≤ 1/2 097 152 < 5 × 10⁻⁷, e_4 ≤ 2⁻⁴⁵ < 3 × 10⁻¹⁴.
  Limite ≈ 1.4567910310. Programme Python. Aucune formule simple avec les opérations usuelles pour cette limite : une phrase.
  Ne pas citer le théorème des suites adjacentes.
- **C05 « Les quotients de Fibonacci et le nombre d'or »** (A) — F_1 = F_2 = 1, F_{n+2} = F_{n+1} + F_n ; q_n = F_{n+1}/F_n, n ≥ 1.
  Premiers quotients 1, 2, 3/2, 5/3, 8/5. F_n > 0 et (F_n) croissante, donc q_n ≥ 1. q_{n+1} = 1 + 1/q_n. Si (q_n) converge, sa limite
  vérifie x² = x + 1 : c'est le nombre d'or φ = (1 + √5)/2 — mais cela ne prouve pas la convergence. φ = 1 + 1/φ, donc
  q_{n+1} − φ = (φ − q_n)/(φ q_n) ; |q_{n+1} − φ| ≤ |q_n − φ|/φ ; |q_1 − φ| = φ − 1 = 1/φ ; par récurrence |q_n − φ| ≤ (1/φ)ⁿ ; limite φ.
  Le signe de q_n − φ alterne : φ est toujours entre deux quotients consécutifs : l'encadrer par q_9 = 55/34 et
  q_10 = 89/55 (89/55 = 1.6181818… et 55/34 = 1.6176470…, donc 55/34 < φ < 89/55). Précision 10⁻⁶ : la majoration garantit n = 29,
  le programme trouve n = 16.

## Fiche « Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. S1 « Vers le supérieur » (« Towards higher education »), S2 « Au-delà du programme »
(« Beyond the syllabus »).

- **S1 P01 « Les suites adjacentes »** (A) — Définition : (u_n) croissante, (v_n) décroissante, v_n − u_n → 0. Premier exemple :
  1 − 1/n et 1 + 1/n², n ≥ 1. Théorème à démontrer : d_n = v_n − u_n décroissante de limite 0, donc d_n ≥ 0 (sinon d_n ≤ d_p < 0 à
  partir du rang p, et la limite ne serait pas 0) ; donc u_0 ≤ u_n ≤ v_n ≤ v_0 ; chacune converge ; même limite ; u_n ≤ ℓ ≤ v_n.
  Application : S_n = 1 − 1/2 + 1/3 − … + (−1)ⁿ⁺¹/n. (S_{2n}) croissante : S_{2n+2} − S_{2n} = 1/(2n+1) − 1/(2n+2) ; (S_{2n+1}) décroissante :
  S_{2n+3} − S_{2n+1} = −1/(2n+2) + 1/(2n+3) ; S_{2n+1} − S_{2n} = 1/(2n+1) → 0. Donc S_n converge (admis dans l'énoncé : termes pairs et
  impairs de même limite ⇒ la suite converge). |S_n − ℓ| ≤ 1/(n+1). S_10 ≈ 0.6456, S_11 ≈ 0.7365 ; ℓ = ln 2 ≈ 0.6931 (admis, « une fonction
  vue plus tard dans l'année »). Généralisation : w_n > 0 décroissante vers 0, T_n = w_0 − w_1 + … + (−1)ⁿ w_n converge, écart
  ≤ w_{n+1}. Leibniz : 1 − 1/3 + 1/5 − … → π/4 (admis) ; 4 × écart ≤ 4/(2n + 3) ≤ 0.01 dès n = 199, soit 200 termes pour π à
  0.01 près. Programme.
- **S1 P02 « Le théorème de Cesàro »** — c_n = (u_1 + … + u_n)/n, n ≥ 1. Exemples : u_n = 1/n (c_1 à c_4 : 1, 3/4, 11/18, 25/48) ;
  u_n = (−1)ⁿ : c_n = 0 ou −1/n → 0 alors que (u_n) n'a pas de limite (réciproque fausse). Inégalité triangulaire pour n termes
  rappelée. Théorème, cas ℓ = 0 : pour e > 0, à partir d'un rang N, |u_n| < e/2 ; pour n > N,
  |c_n| ≤ (|u_1| + … + |u_N|)/n + e/2, et le premier terme passe sous e/2 à partir d'un rang ; donc |c_n| < e. Cas général : u_n − ℓ.
  Corollaire : si x_{n+1} − x_n → ℓ alors x_n/n → ℓ (télescopage). Application : y_0 = 1, y_{n+1} = y_n/(1 + y_n + y_n²). y_n > 0, décroissante,
  limite L vérifiant L(1 + L + L²) = L, donc L = 0 ; 1/y_{n+1} − 1/y_n = 1 + y_n → 1 ; donc 1/(n y_n) → 1 et n y_n → 1.
  Contrôle : n y_n ≈ 0.746, 0.948, 0.992 pour n = 10, 100, 1 000 (programme).
- **S2 P03 « La suite logistique et le chaos »** — u_{n+1} = r u_n(1 − u_n), 0 ≤ r ≤ 4, u_0 dans [0 ; 1] ; modèle de population (u : part de
  la population maximale). Termes dans [0 ; 1] (maximum de x(1 − x) : 1/4). r < 1 : u_n ≤ rⁿ u_0, extinction. Termes constants
  possibles : 0 et 1 − 1/r (r > 1). Programme, u_0 = 0.3 : r = 2.5 semble tendre vers 0.6 ; r = 3.2 : deux valeurs en alternance, 0.5130 et
  0.7995 ; r = 3.5 : quatre valeurs (0.3828, 0.8269, 0.5009, 0.8750) ; r = 3.9 : rien de régulier. Pour r = 3.2, vérifier que
  α = (4.2 − √0.84)/6.4 et β = (4.2 + √0.84)/6.4 s'échangent (somme 21/16, produit 105/256). Cas r = 4 : formule sin(2x) = 2 sin x cos x donnée
  (admise) ; si u_0 = sin²(t), alors u_n = sin²(2ⁿ t) par récurrence. L'écart sur t double à chaque étape : 2ⁿ. Calcul :
  u_0 = 0.3 et 0.3 + 10⁻⁶, l'écart dépasse 0.1 dès n = 18 ; 0.3 + 10⁻⁹ : n = 28 ; 0.3 + 10⁻¹² : n = 37. Mille fois plus précis : une dizaine
  d'étapes de plus (2¹⁰ = 1 024). Les écritures 4u(1 − u) et 4u − 4u² donnent en Python des valeurs différentes de plus de 0.1
  dès n = 52 (u_0 = 0.3) : arrondis. Conclusion : une règle simple, sans hasard, et pourtant imprévisible à long terme. Dire que
  le mot « chaos » désigne cette sensibilité. Prévenir que les valeurs du dernier calcul peuvent varier d'une machine à l'autre.
- **S2 P04 « Cantor : on ne peut pas numéroter tous les réels »** — « Numéroter » un ensemble : une suite (x_n), n ≥ 1, où chacun de
  ses éléments apparaît au moins une fois. Entiers relatifs : 0, 1, −1, 2, −2, … : x_{2k} = k, x_{2k+1} = −k. Fractions p/q
  (p, q ≥ 1) rangées par somme p + q, puis par p : s − 1 fractions de somme s ; p/q est au rang (s − 1)(s − 2)/2 + p ; 3/4 au rang 18 ;
  la 50e est 5/6. Donc les rationnels positifs se numérotent. Réels de [0 ; 1] : supposer une suite (x_n) qui les contient tous.
  I_0 = [0 ; 1] ; I_n coupé en trois parts égales : x_{n+1} n'est pas à la fois dans la première et la dernière ; I_{n+1} = la première
  si elle ne contient pas x_{n+1}, sinon la dernière. Exemple : x_1 = 0.5, x_2 = 0.2, x_3 = 0 : [0 ; 1/3], [0 ; 1/9], [2/27 ; 1/9]. Figure des trois
  étapes au corrigé. I_n = [a_n ; b_n], longueur 1/3ⁿ ; (a_n) croissante majorée par 1, converge vers ℓ ; pour p ≥ n, a_p ≤ b_n, donc a_n ≤ ℓ ≤ b_n ;
  ℓ dans tous les I_n, donc ℓ ≠ x_n pour tout n ≥ 1 : contradiction. Conséquence : si les irrationnels de [0 ; 1] se numérotaient,
  en alternant avec les rationnels on numéroterait [0 ; 1] ; donc non. Cantor, 1874 : première preuve par des intervalles
  emboîtés (une phrase).
