# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats à vérifier par le calcul ; signaler toute erreur.

## Fiche « Suites · Applications » → `applications/` — une section « Grands classiques » (en : « Great classics »)

Catégorie `application`.

- **C01 « Le flocon de Koch »** (A) — Triangle équilatéral de côté 1. Figure : étapes 0, 1, 2. c_n = 3 × 4ⁿ côtés ;
  l_n = (1/3)ⁿ ; p_n = 3 × (4/3)ⁿ, croissante, dépasse tout ; premier n avec p_n > 100 : 13 (programme ou essais).
  Aire, en notant A l'aire de départ : l'étape n+1 ajoute c_n triangles d'aire A/9ⁿ⁺¹, soit (A/3)(4/9)ⁿ ;
  a_n = A(8/5 − (3/5)(4/9)ⁿ) < 8A/5. Conclusion : périmètre aussi grand qu'on veut, aire bornée.
- **C02 « Les tours de Hanoï »** (A) — h_1 = 1, h_2 = 3, h_3 = 7. Expliquer h_{n+1} = 2h_n + 1 (y compris pourquoi on
  ne peut pas faire moins : pour bouger le grand disque, les n autres sont sur une seule tige). Suite auxiliaire
  h_n + 1 géométrique ; h_n = 2ⁿ − 1. Légende des 64 disques, un par seconde : environ 5.8 × 10¹¹ ans.
  Plus grand nombre de disques faisable en une heure : 11 (2 047 s ; 12 donne 4 095 s).
- **C03 « Les lapins de Fibonacci »** — f_1 = f_2 = 1, f_{n+2} = f_{n+1} + f_n, à justifier par le modèle (un couple
  adulte engendre un couple chaque mois, adulte au bout d'un mois, aucun décès). f_12 = 144. Ni arithmétique ni
  géométrique. Liste Python des premiers termes. Premier terme > 1 000 : f_17 = 1 597. Quotients
  f_{n+1}/f_n : semblent se rapprocher de 1.618. Somme f_1 + … + f_n = f_{n+2} − 1 par télescopage (f_k = f_{k+2} − f_{k+1}).
  Critique du modèle (une phrase).
- **C04 « La suite de Syracuse »** — n pair → n/2, impair → 3n + 1. Depuis 7 : 16 étapes pour atteindre 1, maximum 52.
  Après 1 : cycle 1, 4, 2 (absence de limite). 2ᵏ : k étapes. Fonction Python `temps_de_vol(n)` à compléter ; depuis 27 :
  111 étapes, altitude maximale 9 232. Si n = 4k + 1 avec k ≥ 1, au bout de 3 étapes on a 3k + 1 < n. Conjecture non
  démontrée à ce jour : une vérification sur des exemples n'est pas une preuve.
- **C05 « Sommes des carrés et des cubes »** (A) — (k+1)³ − k³ = 3k² + 3k + 1, sommer pour k de 1 à n (télescopage) :
  1² + … + n² = n(n+1)(2n+1)/6. Pile d'oranges à base carrée de 20 étages : 2 870. Puis (k+1)⁴ − k⁴ =
  4k³ + 6k² + 4k + 1 : 1³ + … + n³ = (n(n+1)/2)² = (1 + … + n)².
- **C06 « Rembourser un emprunt »** (A) — 12 000 € à 5 % par an, 5 annuités constantes a. Capital restant dû :
  u_0 = 12 000, u_{n+1} = 1.05u_n − a. Suite auxiliaire v_n = u_n − 20a. u_n = 1.05ⁿ(12 000 − 20a) + 20a.
  u_5 = 0 donne a ≈ 2 771.70 €. Total versé ≈ 13 858.5 €, coût ≈ 1 858.5 €. Tableau d'amortissement (Python) : la part des
  intérêts baisse chaque année. Attention aux arrondis au centime.
- **C07 « Achille et la tortue »** — Achille 10 m/s, tortue 1 m/s, 100 m d'avance. Étapes : d_n = 100 × 0.1ⁿ ;
  durée 10 × 0.1ⁿ s. Distance totale après n étapes : (1000/9)(1 − 0.1ⁿ) < 1000/9 ≈ 111.1 m ; durée totale < 100/9 s.
  Contrôle par l'équation 10t = 100 + t. Où est l'erreur du paradoxe : une infinité d'étapes, une durée bornée.
- **C08 « Le triangle de Sierpiński »** (A) — Figure : étapes 0, 1, 2. 3ⁿ triangles colorés, côté (1/2)ⁿ ; aire
  colorée A(3/4)ⁿ, première étape sous 1 % de A : 17 (16 donne 1.002 %). Périmètre total 3(3/2)ⁿ. Triangles
  retirés au total : 1 + 3 + … + 3ⁿ⁻¹ = (3ⁿ − 1)/2.
- **C09 « Des carrés emboîtés »** — Carré de côté 10 cm, on joint les milieux des côtés, etc. Figure : 4 premiers
  carrés. c_{n+1} = c_n/√2 (Pythagore) ; aire 100/2ⁿ. Somme des n premiers périmètres : 40(1 − qⁿ)/(1 − q), q = 1/√2,
  toujours < 40(2 + √2) ≈ 136.6 cm. Premier carré d'aire < 0.1 cm² : n = 10.
- **C10 « Les poignées de main »** — p_1 = 0, p_{n+1} = p_n + n ; p_n = n(n−1)/2, aussi par double comptage. 30 personnes :
  435. 190 poignées : 20 personnes (second degré). Diagonales d'un polygone à n côtés : n(n−3)/2 ; 35 diagonales : n = 10.
  n couples, personne ne serre la main de son conjoint : 2n(n−1).

## Fiche « Suites · Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. Sections : S1 « Vers la Terminale » (« Towards the final year »), S2 « Au-delà du programme »
(« Beyond the syllabus »).

- **S1 P01 « Une première récurrence »** — Expliquer le principe (initialisation, hérédité, image des dominos).
  1 + 3 + … + (2n − 1) = n². Puis u_0 = 1, u_{n+1} = 2u_n − n + 1 : u_n = 2ⁿ + n. Puis Bernoulli : (1 + x)ⁿ ≥ 1 + nx, x > 0.
  Piège : « 10ⁿ + 1 est divisible par 9 » est héréditaire (10ⁿ⁺¹ + 1 = 10(10ⁿ + 1) − 9), jamais vraie.
- **S1 P02 « La méthode de Héron »** (A) — √2 par des rectangles d'aire 2 : u_0 = 2, u_{n+1} = ½(u_n + 2/u_n) ; 3/2, 17/12,
  577/408. u_{n+1} − √2 = (u_n − √2)²/(2u_n) ; donc u_n > √2, suite décroissante. Écart e_{n+1} < e_n²/2 : le nombre
  de décimales exactes double à peu près à chaque étape. Écart de u_3 ≈ 2.1 × 10⁻⁶. Programme Python. Présenter
  « décroissante et minorée → converge » comme un théorème de Terminale, admis.
- **S1 P03 « La série harmonique »** (A) — H_n = 1 + 1/2 + … + 1/n. H_{2n} − H_n ≥ 1/2 ; de proche en proche
  H_{2^k} ≥ 1 + k/2, donc H_n dépasse tout nombre. Seuils par programme : H_n > 5 dès n = 83 ; H_n > 10 dès n = 12 367.
  Pile de livres identiques au bord d'une table, débord maximal admis H_n/2 (longueur du livre = 1) : 4 livres suffisent
  pour dépasser 1.
- **S1 P04 « Archimède encadre π »** — Cercle de rayon 1, demi-périmètres : b_n inscrit, a_n circonscrit, 6 × 2ⁿ côtés.
  a_0 = 2√3, b_0 = 3 (à calculer). Admis : a_{n+1} = 2a_n b_n/(a_n + b_n), b_{n+1} = √(a_{n+1} b_n), b_n < π < a_n.
  Montrer : (a_n) décroissante, (b_n) croissante ; a_{n+1} − b_{n+1} < a_{n+1} − b_n = b_n(a_n − b_n)/(a_n + b_n) < (a_n − b_n)/2 ;
  donc écart < (2√3 − 3)/2ⁿ pour n ≥ 1 ; n = 6 garantit 0.01. Calcul des 96 côtés (n = 4) : b ≈ 3.14103, a ≈ 3.14271. Nommer les
  suites adjacentes.
- **S2 P05 « La formule de Binet »** — φ et ψ solutions de x² = x + 1. Suites (φⁿ), (ψⁿ) et toute combinaison vérifient
  w_{n+2} = w_{n+1} + w_n. F_0 = 0, F_1 = 1 : F_n = (φⁿ − ψⁿ)/√5. F_n est l'entier le plus proche de φⁿ/√5 (|ψⁿ/√5| < 1/2) ;
  F_20 = 6 765, F_30 = 832 040. Quotients vers φ.
- **S2 P06 « Récurrences linéaires d'ordre 2 »** — u_{n+2} = 5u_{n+1} − 6u_n, u_0 = 1, u_1 = 4 : suites géométriques
  solutions (2 et 3), u_n = 2 × 3ⁿ − 2ⁿ. Racine double : u_{n+2} = 4u_{n+1} − 4u_n, u_0 = 1, u_1 = 6 : u_n = (1 + 2n)2ⁿ.
  Sans racine réelle : u_{n+2} = u_{n+1} − u_n, u_0 = u_1 = 1 : période 6. Dire pourquoi deux termes
  initiaux fixent toute la suite.
- **S2 P07 « Suites homographiques »** — u_0 = 3, u_{n+1} = (4u_n − 2)/(u_n + 1). u_n > 1 pour tout n (donc définie).
  Points fixes 1 et 2. v_n = (u_n − 2)/(u_n − 1) géométrique de raison 2/3, v_0 = 1/2 ; u_n = (2 − v_n)/(1 − v_n) ; u_1 = 5/2, u_2 = 16/7,
  se rapproche de 2. Second cas : w_0 = 1, w_{n+1} = w_n/(1 + w_n) ; un seul point fixe, 0 ; 1/w_n arithmétique, w_n = 1/(n + 1).
