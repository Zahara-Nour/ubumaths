# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats à vérifier par le calcul ; signaler toute erreur.

Partout : le logarithme décimal n'est pas un attendu du programme ; un énoncé qui s'en sert le définit, log x = ln x / ln 10 pour x > 0,
et fait démontrer (ou rappelle) log(ab) = log a + log b et log(10ⁿ) = n. De même a^b = e^(b ln a) pour a > 0 et b réel est posé
dans l'énoncé qui s'en sert.

## Fiche « Grands classiques » → `classiques/`

Catégorie `application`. S1 « Des échelles logarithmiques » (C01, C02, C03), S2 « Chiffres et puissances » (C04, C05, C06).

- **C01 « Décibels, séismes et pH »** (A) — Une idée commune : le log change « multiplier par 10 » en « ajouter 1 ».
  Sons : L = 10 log(I/I0), I0 = 10⁻¹² W/m². I = 10⁻² (concert) → 100 dB. Intensité doublée : + 10 log 2 ≈ +3.01 dB, quel que soit le départ ; deux
  machines de 80 dB ensemble (les intensités s'ajoutent) : ≈ 83 dB, pas 160. Combien de voix de 60 dB pour 80 dB : 100. Un bouchon
  qui enlève 30 dB divise l'intensité par 1 000. Séismes : log E = 4.8 + 1.5 M (E en joules, énergie rayonnée ; M magnitude). Exprimer M ;
  +1 de magnitude : énergie × 10^1.5 ≈ 31.6 ; +2 : × 1 000 ; M = 9 contre M = 6 : × 10^4.5 ≈ 31 600. M = 6 : E ≈ 6.3 × 10¹³ J.
  pH = −log c (c > 0 concentration en ions oxonium, en mol/L). pH 7 : 10⁻⁷ ; pH 2 contre 7 : 10⁵ fois plus. Diluer 10 fois un acide fort :
  pH + 1. Mélange à volumes égaux de deux solutions d'acide fort de pH 3 et 5 : c = (10⁻³ + 10⁻⁵)/2 = 5.05 × 10⁻⁴, pH ≈ 3.30, pas 4. Océans :
  de pH 8.2 environ à 8.1 environ depuis le début de l'ère industrielle : c × 10^0.1 ≈ 1.26, soit + 26 %. Autonome : les trois échelles, une
  question ouverte chacune, dont le piège des 160 dB et celui du pH 4.
- **C02 « La gamme tempérée »** (A) — Une octave double la fréquence ; elle est partagée en 12 demi-tons de même rapport q : q¹² = 2, q = 2^(1/12) =
  e^(ln 2/12) ≈ 1.0595. La = 440 Hz. Suite géométrique : f(n) = 440 qⁿ ; do (n = 3) ≈ 523.25 Hz ; mi (n = 7) ≈ 659.26 Hz ; n = −12 : 220 Hz.
  Nombre de demi-tons entre deux fréquences de rapport r : n = 12 ln r / ln 2. Quinte juste r = 3/2 : 7.0196 demi-tons ; q⁷ ≈ 1.4983.
  Tierce majeure r = 5/4 : 3.863 demi-tons, q⁴ ≈ 1.2599. Douze quintes justes contre sept octaves : (3/2)¹²/2⁷ = 3¹²/2¹⁹ = 531 441/524 288 ≈ 1.0136, soit
  0.2346 demi-ton : le cycle ne se referme pas. Il ne se refermera jamais : si (3/2)^a = 2^b avec a ≥ 1 et b entiers naturels, alors
  3^a = 2^(a+b), impair = pair, impossible. Donc aucune gamme à N degrés égaux ne contient de quinte exacte. Pourquoi 12 ? Avec N degrés
  égaux par octave, la quinte vaut N ln(3/2)/ln 2 ≈ 0.58496 N degrés ; k l'entier le plus proche ; écart en demi-tons 12 |k/N − 0.58496|. N = 5 (k = 3) : 0.180 ;
  7 (4) : 0.162 ; 12 (7) : 0.020 ; 19 (11) : 0.072 ; 41 (24) : 0.005 ; 53 (31) : 0.0007. Programme Python : pour N de 1 à 60, afficher ceux qui
  améliorent tous les précédents (à exécuter ; donner la liste exacte trouvée). Guitare : la fréquence est
  inversement proportionnelle à la longueur de corde ; L = 65 cm ; la frette n est à d(n) = 65(1 − 2^(−n/12)) du sillet : 3.65 ; 16.31
  (n = 5) ; 21.62 (n = 7) ; 32.5 (n = 12, le milieu). Les écarts entre frettes diminuent : suite géométrique de raison 2^(−1/12).
  Figure ```figure``` du manche au corrigé, facultative. Autonome : q, formule du nombre de demi-tons, non-fermeture, choix de 12.
- **C03 « La règle à calcul »** (A) — Avant les calculatrices, les ingénieurs multipliaient en faisant glisser deux règles. Sur une règle de
  25 cm, le nombre x (1 ≤ x ≤ 10) est gravé à la distance p(x) = 25 log x (cm) du trait 1. p(2) ≈ 7.53 ; p(3) ≈ 11.93 ; p(4) = 2 p(2) ≈ 15.05 ; p(5) ≈ 17.47 ;
  p(6) = p(2) + p(3) ≈ 19.45 ; p(8) = 3 p(2) ≈ 22.58 ; p(10) = 25. Seuls p(2), p(3), p(7) (≈ 21.13) sont utiles : les autres s'en déduisent
  (p(5) = 25 − p(2)). Principe : poser le 1 de la règle mobile en face de a ; en face de b on lit ab : 25 log a + 25 log b = 25 log(ab). Exemple 2 × 3.
  Sortie de règle : 4 × 5 = 20 dépasse ; on met le 10 en face de 4 et on lit ab/10 = 2 en face de 5. Division : 8 ÷ 5 = 1.6 : on met 5 en face de 8, on lit sous le 1.
  Échelle des carrés : une seconde règle porte deux décades de 1 à 100 sur la même longueur, x gravé à 12.5 log x : en face de x (première), x²
  (seconde) ; donc racines carrées. Précision : erreur de pose de 0.1 mm = 0.01 cm → nombre lu multiplié par 10^(0.0004) ≈ 1.00092 : erreur relative
  d'environ 0.09 %, la même partout sur la règle ; soit 0.0018 près de 2 et 0.0083 près de 9. p'(x) = 25/(x ln 10), décroissante : les traits se serrent.
  Figure à l'énoncé : les deux règles décalées pour un exemple qui n'est pas demandé (2 en face de 1, traits 1 à 10), dessinée en ```figure```
  (segments aux abscisses exactes) ou en droite graduée à échelle log ; les nombres lus demandés n'y sont pas donnés en légende. Autonome :
  principe, sortie de règle, échelle des carrés, précision constante.
- **C04 « Combien de chiffres a le plus grand nombre premier connu ? »** (A) — N = 2^136 279 841 − 1, découvert en octobre 2024, plus grand nombre premier connu
  en décembre 2026 (écrire « en décembre 2026 » : la phrase restera vraie). Un entier A ≥ 1 a n chiffres ssi 10^(n−1) ≤ A < 10ⁿ, ssi n − 1 ≤ log A < n : n = partie
  entière de log A, plus 1. Échauffement : 2¹⁰⁰ : 31 chiffres. 2^p et 2^p − 1 ont le même nombre de chiffres (p ≥ 1 : 2^p n'est pas
  une puissance de 10, son dernier chiffre n'est pas 0 ; donc 10^(n−1) < 2^p, d'où 10^(n−1) ≤ 2^p − 1). p log 2 ≈ 41 024 319.945 : 41 024 320 chiffres. À
  3 000 chiffres par page : 13 675 pages. Attention à la précision : avec log 2 ≈ 0.301 on trouve 41 020 233 chiffres (faux de plus de 4 000) ; il faut
  log 2 ≈ 0.30102999566. Premier chiffre : 10^0.9453 ≈ 8.82, donc 8. Dernier chiffre : ceux de 2^k se répètent de 4 en 4 (2, 4, 8, 6), p = 4 × 34 069 960 + 1, 2^p finit par 2,
  N finit par 1. Un prix attend le premier nombre premier d'au moins 100 millions de chiffres : 2^p − 1 convient si p log 2 ≥ 10⁸ − 1, p ≥ 332 192 807
  (99 999 999/log 2 ≈ 332 192 806.2 ; l'exposant premier convenable n'est pas demandé). Le géant 9^(9⁹) = 9^387 420 489 : 369 693 100 chiffres. Python :
  nombre de chiffres par divisions successives par 10 contre formule, sur 2¹⁰⁰. Autonome : N (nombre de chiffres, premier et dernier chiffre), le prix.
- **C05 « La loi de Benford : le premier chiffre »** (A) — Dans beaucoup de listes de nombres (populations, factures…), le premier chiffre est 1 près d'une fois
  sur trois. Loi : p(d) = log(1 + 1/d), d de 1 à 9. C'est une loi : p(d) > 0, somme télescopique log 10 = 1. Valeurs : 0.301, 0.176, 0.125, 0.097, 0.079, 0.067, 0.058,
  0.051, 0.046. D'où elle vient : un capital de 1 000 € augmente de façon continue, C(t) = 1 000 × 1.05^t (t en années). Durée pour que le premier chiffre passe de d
  à d + 1 : ln(1 + 1/d)/ln 1.05 : 14.2 ans pour d = 1, 2.2 ans pour d = 9 ; de 1 000 à 10 000 : 47.2 ans ; part du temps au chiffre d :
  log(1 + 1/d), quel que soit le taux. Puissances de 2 : pour chaque nombre de chiffres, une puissance de 2 et une seule commence par 1
  (la première à avoir ce nombre de chiffres : la précédente est < 10^(n−1), donc elle est < 2 × 10^(n−1) ; la suivante est ≥ 2 × 10^(n−1)). 2⁹⁹⁹ a
  301 chiffres : parmi 2⁰, …, 2⁹⁹⁹, 301 commencent par 1, soit 30.1 %. Python : compter les premiers chiffres de 2⁰ à 2⁹⁹⁹ :
  301, 176, 125, 97, 79, 69, 56, 52, 45. Détecter une fraude : une liste fictive de 1 000 montants où 5, 6, 7 dominent (tableau, total 1 000) : comparer ; un écart
  est un indice, pas une preuve ; et des tailles d'adultes en cm ne suivent pas la loi (presque toutes commencent par 1). Diagramme ```barres``` au corrigé.
  Autonome : loi, capital, puissances de 2.
- **C06 « e^π ou π^e ? Et l'équation a^b = b^a en entiers »** (A) — f(x) = ln x/x sur ]0 ; +∞[ : f'(x) = (1 − ln x)/x², croissante sur ]0 ; e], décroissante ensuite, maximum 1/e ;
  limites −∞ en 0 (x > 0) et 0 en +∞ (croissance comparée), asymptotes x = 0 et y = 0. a^b > b^a ⇔ f(a) > f(b) (a, b > 0). Donc e^π > π^e (f(e) > f(π)) : ≈ 23.14 et 22.46. Même
  x^e < e^x pour tout x > 0, x ≠ e. Pour e ≤ a < b : a^b > b^a ; 2026^2027 > 2027^2026. Entiers 1 ≤ a < b avec a^b = b^a : f(a) = f(b), donc a < e, a = 1 ou 2 ; a = 1 : f(1) = 0 et f(b) > 0,
  impossible ; a = 2 : f(4) = f(2), et f strictement décroissante sur [e ; +∞[ donc b = 4 seul. Unique couple (2, 4) : 2⁴ = 4² = 16. Plus grand des nombres n^(1/n), n ≥ 1 entier : ln = f(n), maximum pour
  n = 2 ou 3 ; 2³ < 3² donc f(2) < f(3) : ∛3 ≈ 1.442. Nombre de solutions de ln x/x = k : 1 si k ≤ 0, 2 si 0 < k < 1/e, 1 si k = 1/e, 0 si k > 1/e (théorème des valeurs intermédiaires
  sur chaque intervalle). Courbe de f au corrigé. Autonome : étude de f, e^π, les entiers.

## Fiche « Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. S1 « Vers le supérieur » (P01, P02), S2 « Au-delà du programme » (P03, P04). Pas de Σ ni d'intégrale.

- **P01 « La constante d'Euler »** (A) — H(n) = 1 + 1/2 + … + 1/n. (1) ln(1 + x) ≤ x pour x > −1 (étude ou concavité). (2) x = 1/n puis x = −1/(n + 1) :
  1/(n + 1) ≤ ln(n + 1) − ln n ≤ 1/n. (3) u_n = H(n) − ln n décroissante, v_n = H(n) − ln(n + 1) croissante, v_n ≤ u_n, v_1 = 1 − ln 2 ≈ 0.307, u_1 = 1 ;
  u_n − v_n = ln(1 + 1/n) → 0 : même limite γ (convergence monotone ; ne pas supposer connues les suites adjacentes). v_n ≤ γ ≤ u_n. (4) H(n) → +∞, H(n)/ln n → 1 : la somme
  diverge, très lentement. (5) Python : n = 1 000 : v ≈ 0.57672, u ≈ 0.57772 ; donc γ ≈ 0.577 à 10⁻³ près. (6) Combien de termes pour dépasser 100 ? ln(n + 1) ≤ H(n) ≤ 1 + ln n :
  si H(n) ≥ 100 alors n ≥ e⁹⁹ ≈ 9.9 × 10⁴² ; à un milliard d'additions par seconde, plus de 10³³ secondes (≈ 9.9 × 10³³), alors que l'univers a environ 4.4 × 10¹⁷ s ; et n ≥ e¹⁰⁰ − 1
  suffit. Une phrase : on ne sait pas si γ est rationnel. Autonome : inégalité donnée à démontrer, u et v, les 100.
- **P02 « La limite de (1 + x/n)ⁿ »** (A) — Piège : 1ⁿ = 1, donc « la limite est 1 » ? Tableau pour x = 1 : n = 1 : 2 ; 10 : 2.5937 ; 100 : 2.7048 ; 1 000 : 2.7169. (1) Limite en 0 de ln(1 + h)/h : taux de variation
  de ln en 1, 1. (2) x ≠ 0 fixé, n > −x (donc 1 + x/n > 0) : ln((1 + x/n)ⁿ) = x × ln(1 + h)/h avec h = x/n → x ; puis limite e^x ; cas x = 0. (3) Vitesse pour x = 1 : pour h ≥ 0, h − h²/2 ≤ ln(1 + h) ≤ h
  (deux études) ; donc e × e^(−1/(2n)) ≤ (1 + 1/n)ⁿ ≤ e ; avec e^(−t) ≥ 1 − t : 0 ≤ e − (1 + 1/n)ⁿ ≤ e/(2n) ; pour 10⁻⁶ il suffit que n ≥ 1 359 141. (4) La machine se trompe : en Python,
  (1 + 10**-15)**(10**15) donne environ 3.035 et avec 16 donne 1.0 : 1 + 10⁻¹⁶ est arrondi à 1. (5) Usage x = −1 : une chance sur n, n essais indépendants : probabilité de ne jamais gagner
  (1 − 1/n)ⁿ → 1/e ≈ 0.368 ; n = 100 : 0.366 ; donc environ 63 % de gagner au moins une fois, pas 100 %. Autonome : la limite, la vitesse, le jeu.
- **P03 « La formule de Stirling »** — n! = 1 × 2 × … × n (à expliquer). Énoncé : n! se comporte comme √(2πn)(n/e)ⁿ. (1) d_n = ln(n!) − (n + 1/2) ln n + n ; d_1 = 1.
  (2) d_n − d_(n+1) = (n + 1/2) ln(1 + 1/n) − 1. (3) g(x) = ln(1 + x) − 2x/(2 + x), x ≥ 0 : g'(x) = x²/((1 + x)(2 + x)²), 0 ≤ g'(x) ≤ x²/4, donc 0 ≤ g(x) ≤ x³/12 (étudier la différence).
  (4) x = 1/n : d_n − d_(n+1) = ((2 + x)/(2x)) g(x), entre 0 et (2 + x)x²/24 ≤ x²/8 = 1/(8n²) (x ≤ 1) ≤ 1/(4n(n + 1)) = (1/4)(1/n − 1/(n + 1)) (car n + 1 ≤ 2n).
  (5) d_n décroissante, d_n − 1/(4n) croissante, donc d_n ≥ 3/4 : d_n converge vers δ et d_n − 1/(4n) ≤ δ ≤ d_n ; n = 10 : 0.9022 ≤ δ ≤ 0.9273. (6) n! / (√n (n/e)ⁿ) → K = e^δ,
  2.465 ≤ K ≤ 2.528 ; on admet K = √(2π) ≈ 2.5066. (7) Erreur relative : le quotient n!/(√(2πn)(n/e)ⁿ) est entre 1 et e^(1/(4n)), donc moins de 0.26 % en n = 100. (8) Nombre de chiffres de
  1 000! par la formule : log ≈ 2 567.60, 2 568 chiffres (l'encadrement ne change pas l'entier) ; Python confirme.
- **P04 « L'entropie de Shannon : mesurer une information »** (A) — log₂ x = ln x/ln 2. Information d'un évènement de probabilité p > 0 : i(p) = −log₂ p, en bits : pile ou face 1 bit, une carte parmi 32 : 5 bits ; évènement certain : 0 ;
  deux évènements indépendants : les informations s'ajoutent. Entropie d'une variable aléatoire (moyenne de l'information, une espérance) : H = −(p_1 log₂ p_1 + … + p_n log₂ p_n), p_i > 0. Deux issues : h(p) = −p log₂ p − (1 − p) log₂(1 − p) sur
  ]0 ; 1[ : limites 0 en 0 et en 1 (x ln x → 0), h'(p) = log₂((1 − p)/p), maximum 1 en 1/2 ; h(0.1) ≈ 0.469. n issues : H ≤ log₂ n, avec ln x ≤ x − 1 appliqué à x = 1/(n p_i) :
  H − log₂ n = (p_1 log₂(1/(n p_1)) + …) ≤ 0 ; égalité pour l'équiprobabilité. Coder : quatre symboles A, B, C, D de probabilités 1/2, 1/4, 1/8, 1/8 ; code 0, 10, 110, 111 :
  longueur moyenne 1.75 bit = H, contre 2 bits pour un code de longueur fixe ; décoder 0100110111 → A B A A C D ; phrase admise : aucun code ne fait mieux que H en moyenne (Shannon, 1948).
  Questions par oui ou non : au plus 2^k réponses avec k questions ; 20 questions distinguent au plus 1 048 576 personnages ; pour un million, k ≥ log₂ 10⁶ ≈ 19.93.
  Balance : 9 pièces dont une plus lourde, chaque pesée a 3 issues, au plus log₂ 3 ≈ 1.585 bit ; log₂ 9 / log₂ 3 = 2 : au moins 2 pesées, et 2 suffisent (3 contre 3, puis 1 contre 1).
  Courbe de h au corrigé. Autonome : h, la borne log₂ n, le code.
