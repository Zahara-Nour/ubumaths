# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats à vérifier par le calcul ; signaler toute erreur.

## Fiche « Fonction exponentielle · Grands classiques » → `classiques/`

Catégorie `application`. Sections et ordre : voir `plan.json`.

- **C02 « La méthode d'Euler construit l'exponentielle »** (A) — On cherche une fonction f avec f′ = f et f(0) = 1, sans
  formule. Approximation linéaire : f(x + h) ≈ f(x) + h f′(x) = (1 + h) f(x). Points (x_k ; y_k) : x_k = kh, y_0 = 1,
  y_{k+1} = (1 + h) y_k, donc suite géométrique, y_k = (1 + h)ᵏ. Pas 0.5 sur [0 ; 2] : 1 ; 1.5 ; 2.25 ; 3.375 ; 5.0625, à
  tracer (ligne brisée ; au corrigé, avec la courbe de l'exponentielle, e² ≈ 7.389). Pas h = 1/n : en x = 1 on obtient
  (1 + 1/n)ⁿ : 2.5937 (n = 10), 2.7048 (100), 2.7169 (1 000) ; l'écart à e est à peu près divisé par 10 quand n est
  multiplié par 10. Vers la gauche : f(x − h) ≈ (1 − h) f(x) ; en x = −1, (1 − 1/n)ⁿ ≈ 0.3660 pour n = 100, à comparer à
  1/e ≈ 0.3679. Produit des deux : (1 − 1/n²)ⁿ ≈ 0.990 pour n = 100, 0.999 pour n = 1 000, à rapprocher de
  exp(1) exp(−1) = 1. Fonction Python `euler(h, n)` qui renvoie les listes des abscisses et des ordonnées, à compléter.
  Pourquoi la ligne brisée reste sous la courbe : une phrase, graphique seulement.
- **C04 « Une seule fonction égale à sa dérivée »** (A) — On sait qu'il existe une fonction exp dérivable sur ℝ, exp′ = exp,
  exp(0) = 1 ; on n'utilise RIEN d'autre (ni signe, ni propriétés algébriques). Admis : x ↦ exp(−x) a pour dérivée
  −exp(−x) ; x ↦ exp(x + a) a pour dérivée exp(x + a) (translation de la courbe).
  1) h(x) = exp(x) exp(−x) : h′ = 0, h constante, h = 1 ; donc exp ne s'annule jamais et exp(−x) = 1/exp(x).
  2) f une autre fonction avec f′ = f, f(0) = 1 : q = f/exp, q′ = 0, q = 1, f = exp. Unicité.
  3) a fixé, g(x) = exp(x + a)/exp(a) : g′ = g, g(0) = 1, donc g = exp : exp(x + a) = exp(x) exp(a).
  4) f′ = −2f et f(0) = 5 : dériver f(x) e^(2x), trouver f(x) = 5e^(−2x) seule solution.
  Remarque finale : pourquoi « f(0) = 1 » est nécessaire (3 exp vérifie aussi f′ = f).
- **C03 « Les intérêts de Bernoulli et le nombre e »** — 1 € placé un an à 100 %. Intérêts versés en n fois : taux 1/n à
  chaque période, capital u_n = (1 + 1/n)ⁿ. u_1 = 2, u_2 = 2.25, u_12 ≈ 2.6130, u_365 ≈ 2.7146. Devient-on riche en
  versant à chaque seconde ?
  a) f(x) = eˣ − 1 − x : minimum 0 en 0 ; eˣ ⩾ 1 + x, égalité seulement en 0 (la courbe est au-dessus de sa tangente en 0).
  b) x = 1/n : u_n < e. c) x = −1/(n + 1) : e^(−1/(n+1)) > n/(n + 1), donc e < (1 + 1/n)^(n+1) = u_n (1 + 1/n).
  d) n = 5 : 1.2⁶ = 2.985984, donc e < 3 ; alors 0 < e − u_n < u_n/n < 3/n. n = 365 : écart < 0.0083 €, moins d'un centime.
  e) Python : u(10**k). Pour k = 15 l'ordinateur affiche environ 3.035, plus que e, ce que b) interdit ; pour k = 16 il
  affiche 1.0. Explication : 1 + 10⁻¹⁶ est arrondi à 1 (environ 16 chiffres gardés). Moralité : la preuve juge le calcul.
  f) Taux réel x (x > 0) : (1 + x/n)ⁿ < eˣ ; à 3 %, e^0.03 ≈ 1.03045 contre 1.03 : fractionner rapporte au plus 0.05 centime
  par euro.
- **C01 « La datation au carbone 14 »** (A) — Dans un organisme mort, la proportion restante de carbone 14 est
  p(t) = e^(−λt), t en années ; demi-vie 5 730 ans. a) λ vérifie e^(−5730λ) = 1/2 ; contrôler que λ = 1.21 × 10⁻⁴ convient
  (≈ 0.4999). b) p(t + 5730) = p(t)/2 (avec la relation exacte), donc p(5730n) = (1/2)ⁿ : suite géométrique.
  c) p′(t) = −λ p(t) : p strictement décroissante, la perte par an est proportionnelle à ce qui reste ; 1.2 % perdus par
  siècle. d) Momie trouvée dans les Alpes en 1991, on suppose qu'il reste 53 % : programme `age(p)`, au pas d'un an, plus
  petit entier t avec e^(−λt) ⩽ p : 5 247 ans. Unicité par la stricte monotonie. e) Mesure entre 52 % et 54 % : entre
  5 093 et 5 405 ans avec le programme (5 092.4 et 5 404.4) : environ 300 ans d'incertitude. f) Limites : à 50 000 ans il
  reste 0.24 % ; un fossile de dinosaure (66 millions d'années) ne peut pas être daté ainsi. Prendre λ = 1.21 × 10⁻⁴ partout
  dans les calculs.
- **C05 « La chaînette »** (A) — Câble suspendu entre deux poteaux distants de 20 m ; unité 10 m, poteaux en x = −1 et x = 1,
  sol y = 0, hauteur f(x) = (eˣ + e⁻ˣ)/2. a) f(−x) = f(x) : symétrie. b) f′(x) = (eˣ − e⁻ˣ)/2, signe, variations, minimum
  f(0) = 1 : 10 m du sol. Attaches f(1) ≈ 1.5431 : 15.43 m ; creux (flèche) 5.43 m. c) Est-ce une parabole ? Parabole de même
  sommet et mêmes attaches : p(x) = 1 + (f(1) − 1)x². En 0.5 : f ≈ 1.1276, p ≈ 1.1358 : 8 cm d'écart. L'œil ne voit rien, le
  calcul tranche. d) (f(x))² − (f′(x))² = 1. e) Longueur : on admet que la longueur du câble entre 0 et x (x ⩾ 0) vaut f′(x).
  Longueur totale 2f′(1) = e − 1/e ≈ 2.3504 : 23.50 m pour 20 m entre les poteaux. f) Pente en x = 1 : f′(1) ≈ 1.1752, soit un
  angle d'environ 50° avec l'horizontale (49.6°). Figure d'énoncé : le câble et les poteaux, sans valeur de hauteur.

## Fiche « Fonction exponentielle · Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. Sections S1 « Vers la Terminale », S2 « Au-delà du programme ».

- **S1 P01 « La courbe en cloche de Gauss »** — L'outil d'abord : pour u dérivable, x ↦ e^(u(x)) a pour dérivée u′(x) e^(u(x)).
  Raison donnée avec l'approximation linéaire : u(x + h) ≈ u(x) + h u′(x), donc e^(u(x+h)) ≈ e^(u(x)) e^(h u′(x)) ≈
  e^(u(x)) (1 + h u′(x)) ; règle admise. La contrôler sur e^(3x) et sur e^(2x+1) = e × e^(2x), puis dériver e^(x²).
  f(x) = e^(−x²/2) : paire, f′(x) = −x f(x), maximum 1 en 0, positive, proche de 0 loin de 0 (f(3) ≈ 0.011).
  Dérivée seconde : dérivée de f′, définie dans l'énoncé. f″(x) = (x² − 1) f(x). f′ croît sur ]−∞ ; −1], décroît sur [−1 ; 1],
  croît sur [1 ; +∞[. Point d'inflexion expliqué : la dérivée seconde s'y annule en changeant de signe, la courbe y traverse
  sa tangente. Deux points d'inflexion : (±1 ; e^(−1/2)), e^(−1/2) ≈ 0.607. Tangente en 1 : y = e^(−1/2)(2 − x), qui coupe
  l'axe en x = 2. Application : tailles d'une population (données inventées), courbe
  g(x) = e^(−(x − 170)²/98) : maximum en 170, inflexions en 163 et 177 ; 7 cm est l'écart type.
- **S1 P02 « L'exponentielle l'emporte sur les puissances »** (A) — Tableau : à x = 10, x¹⁰ = 10¹⁰ écrase e¹⁰ ≈ 22 026 ; à 36,
  e³⁶ ≈ 4.31 × 10¹⁵ dépasse 36¹⁰ ≈ 3.66 × 10¹⁵ ; à 35, pas encore (1.59 × 10¹⁵ contre 2.76 × 10¹⁵).
  a) Pour x ⩾ 0 : eˣ > x (eˣ − x a pour minimum 1), puis eˣ > x²/2 (dériver, valeur 1 en 0), puis eˣ > x³/6.
  b) Donc eˣ/x² > x/6 pour x > 0. Définition expliquée : « tend vers +∞ » = pour tout A > 0, dépasse A dès que x est assez
  grand ; ici x ⩾ 6A suffit. c) Pour tout entier n ⩾ 1 : e^(x/(n+1)) > x/(n + 1), on élève à la puissance n + 1 :
  eˣ/xⁿ > x/(n + 1)ⁿ⁺¹. Conclusion, et xⁿe⁻ˣ se rapproche de 0. d) Pour n = 10 : x ⩾ 11¹¹ ≈ 2.85 × 10¹¹ garantit eˣ > x¹⁰,
  alors que 36 suffit : garanti ne veut pas dire optimal.
- **S2 P03 « Le nombre e, somme d'inverses de factorielles »** (A) — n! définie, 0! = 1. S_n = 1 + 1/1! + … + 1/n! :
  S_4 = 65/24, S_5 = 163/60. Polynômes P_n(x) = 1 + x + x²/2! + … + xⁿ/n!, P_n′ = P_{n−1}. a) De proche en proche, pour x ⩾ 0 :
  eˣ ⩾ P_n(x). b) On admet 2 < e < 3. Sur [0 ; 1] : eˣ ⩽ 1 + 3x (dérivée eˣ − 3 < 0), puis de proche en proche
  eˣ ⩽ P_n(x) + 3xⁿ⁺¹/(n + 1)!. c) x = 1 : 0 < e − S_n ⩽ 3/(n + 1)! (strict à gauche car S_{n+1} > S_n). d) L'encadrement
  garantit 10⁻⁶ dès n = 9 (3/10! ≈ 8.3 × 10⁻⁷ ; 3/9! ≈ 8.3 × 10⁻⁶). S_10 ≈ 2.718281801. Python. Comparaison : (1 + 1/n)ⁿ demande
  n de l'ordre du million (écart ≈ 1.36 × 10⁻⁶ pour n = 10⁶).
- **S2 P04 « Le nombre e est irrationnel »** — Admis, rappelé dans l'énoncé avec la définition de n! :
  0 < e − S_n ⩽ 3/(n + 1)!. Irrationnel et raisonnement par l'absurde expliqués. a) n! S_n est un entier (4! S_4 = 65).
  b) n = 4 : 0 < 24e − 65 ⩽ 3/5 ; donc 24e n'est pas entier et e ne s'écrit avec aucun dénominateur diviseur de 24.
  c) Cas général : si e = p/q, choisir n ⩾ 3 et n ⩾ q ; n!e est entier ; 0 < n!e − n!S_n ⩽ 3/(n + 1) < 1 ; aucun entier
  strictement entre 0 et 1 : contradiction. d) En déduire que 1 + e, e/2 et 1/e sont irrationnels. e) 193/71 ≈ 2.71831 : très
  proche, pas égal.
