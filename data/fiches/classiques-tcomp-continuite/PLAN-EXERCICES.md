# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats à vérifier par le calcul ; signaler toute erreur.

## Fiche « Grands classiques » → `classiques/`

Catégorie `application`. Une section : S1 « Résoudre sans formule » (C01, C02).

- **C01 « Jusqu'où s'enfonce une boule de bois dans l'eau ? »** (A) — Boule de rayon 1 dm (10 cm), en pin : 0.6 kg par dm³. L'eau :
  1 kg par dm³. h : hauteur (dm) de la partie sous l'eau, 0 ≤ h ≤ 2. Volume de la partie immergée (admis) : V(h) = πh²(3 − h)/3 dm³.
  Principe d'Archimède (énoncé dans le texte) : un objet qui flotte déplace une masse d'eau égale à sa propre masse.
  1. Vérifier la formule pour h = 1 (demi-boule, 2π/3) et h = 2 (boule entière, 4π/3). Masse de la boule : 0.8π kg. Donc h²(3 − h) = 2.4 (E).
  2. f(h) = h²(3 − h) = 3h² − h³ sur [0 ; 2] ; f'(h) = 3h(2 − h) ; strictement croissante de 0 à 4 ; unique solution α. f(1) = 2 < 2.4 donc
     α > 1 : plus de la moitié est sous l'eau.
  3. Balayage : f(1.1) = 2.299, f(1.2) = 2.592 ; f(1.13) ≈ 2.388, f(1.14) ≈ 2.417 ; f(1.135) ≈ 2.4025 donc 1.13 < α < 1.135 : environ 11.3 cm
     sous l'eau sur 20 cm (α ≈ 1.1341).
  4. Autres densités : une matière de masse volumique d kg/dm³ (d > 0) donne f(h) = 4d. 0 < d < 1 : unique solution dans ]0 ; 2[ ; d = 1 : h = 2 ;
     d > 1 : aucune solution, la boule coule (ébène, d = 1.1 : 4.4 > 4). Identité f(2 − h) = 4 − f(h) (développer) ; donc la boule de densité
     1 − d s'enfonce de 2 − (enfoncement pour d) : pour d = 0.4, 2 − α ≈ 0.87 dm. Ce qui dépasse de l'une est ce qui plonge de l'autre.
  5. Fonction réciproque : k(h) = f(h)/4, continue strictement croissante de [0 ; 2] sur [0 ; 1] ; g sa réciproque : à la densité d, elle associe
     l'enfoncement g(d). g(0) = 0, g(1/2) = 1, g(1) = 2 ; g croissante. Courbe de k donnée dans l'énoncé (` ```courbe `, quadrillage) ; faire
     obtenir celle de g par symétrie d'axe y = x (corrigé : les deux courbes et la droite y = x ; pour tracer g :
     g(d) = 1 + 2 sin(arcsin(2d − 1)/3), si le bloc `courbe` accepte arcsin, sans jamais écrire cette formule à l'élève ; sinon décrire en mots
     et donner le tableau de points). Surprise : polystyrène, d = 0.01, f(h) = 0.04 : f(0.11) = 0.034969, f(0.12) = 0.041472, donc 0.11 < h < 0.12 :
     la boule cent fois moins dense que l'eau s'enfonce d'environ 6 % de son diamètre (α ≈ 0.1178), pas de 1 %.
  6. Rayon R (dm) quelconque : volume immergé πh²(3R − h)/3, en posant h = xR on retrouve x²(3 − x) = 4d : la proportion enfoncée ne
     dépend pas du rayon. Une boule de pin de 50 cm de rayon s'enfonce d'environ 57 cm (50 × 1.134 = 56.7).
  Figure d'énoncé : ` ```figure `, vue de côté, cercle, ligne d'eau, hauteur h ; ne pas la dessiner à l'échelle de la solution (h = 1.5 par
  exemple). Autonome : modélisation avec d quelconque, étude complète (nombre de solutions selon d), pin à 1 mm près,
  symétrie d ↔ 1 − d, rayon quelconque.

- **C02 « Le vrai taux d'un crédit »** (A) — Un ordinateur à 1200 €, payable en 12 mensualités de 110 €, la première dans un mois. Le
  vendeur : « Vous payez 1320 € au lieu de 1200 € : c'est un crédit à 10 %. » Le vrai taux mensuel t (nombre positif) est celui
  pour lequel la dette, augmentée chaque mois de t fois elle-même puis diminuée de 110 €, est nulle après la 12e mensualité. q = 1 + t.
  1. Dette D_0 = 1200, D_{n+1} = qD_n − 110. D_1 = 1200q − 110, D_2 = 1200q² − 110q − 110, D_3. On admet que les calculs continuent de la même
     façon : D_12 = 1200q¹² − 110(q¹¹ + q¹⁰ + … + q + 1). D_12 = 0, on divise par q¹² et on pose v = 1/q, 0 < v ≤ 1 : 1200 = 110(v + v² + … + v¹²), soit
     S(v) = 120/11 (≈ 10.909), S(v) = v + v² + … + v¹². Interprétation : 1 € versé dans n mois ne vaut aujourd'hui que vⁿ €.
  2. S dérivable, S'(v) = 1 + 2v + … + 12v¹¹ > 0 sur [0 ; 1] ; S(0) = 0, S(1) = 12 ; unique solution α dans ]0 ; 1[. Sens de t : v plus petit, t plus grand.
  3. S(0.98) ≈ 10.549, S(0.99) ≈ 11.248. Dichotomie en Python à partir de [0.9 ; 1] (S(0.9) ≈ 6.458), jusqu'à une amplitude ≤ 10⁻⁶ : 17 étapes
     (0.1/2¹⁷ < 10⁻⁶ < 0.1/2¹⁶), intervalle ≈ [0.98524399 ; 0.98524475]. Programme à compléter (guidée), à écrire (autonome). t = 1/v − 1 : entre
     0.014976 et 0.014978, soit environ 1.50 % par mois.
  4. Taux annuel : en un an une dette sans versement est multipliée par q¹² : T = q¹² − 1 ≈ 0.195, soit 19.5 % ; presque le double des 10 % annoncés
     (c'est ainsi que se calcule le taux affiché dans un contrat de crédit, le TAEG). Où est l'erreur du vendeur ? 10 % supposerait qu'on
     doive 1200 € pendant un an entier, alors que la dette diminue chaque mois : elle vaut en moyenne 120/(12t) ≈ 668 € (les intérêts, 120 €
     en tout, sont t fois la somme des dettes D_0 + … + D_11).
  5. Paiement « en 4 fois » d'un achat de 400 € : 108 € aujourd'hui (100 € et 8 € de frais), puis 100 € dans 1, 2 et 3 mois. « Seulement 2 % de frais. »
     Ce jour-là on n'avance donc à l'acheteur que 400 − 108 = 292 € : v + v² + v³ = 2.92, unique solution dans ]0 ; 1[ ; balayage :
     0.986 → 2.91678, 0.987 → 2.92267 ; v ≈ 0.98655 ; t ≈ 1.36 % par mois, T ≈ 17.6 % par an. L'encadrement 0.986 < v < 0.987 seul donne
     1.31 % < t < 1.42 % : demander un encadrement à 10⁻⁴ (0.9865 < v < 0.9866), soit t entre 1.35 % et 1.37 %, T entre 17.5 % et 17.8 % (à vérifier).
  Autonome : somme M, n mensualités m (n ≥ 1, m > 0, M > 0) : établir v + … + vⁿ = M/m, montrer qu'il y a une unique solution dans ]0 ; 1[ si et
  seulement si nm > M ; programme donnant le taux mensuel et annuel ; « 10 % de plus » sur 6, 12, 24 mois (mensualités de 220 €, 110 €, 55 €
  pour 1200 €) : 2.79 %, 1.50 %, 0.78 % par mois, soit 39.2 %, 19.5 %, 9.7 % par an ; puis le « 4 fois » : 17.6 %. Que conclure ?

## Fiche « Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. S1 « Vers le supérieur » (« Towards higher education »).

- **S1 P01 « La méthode de la sécante »** (A) — Contexte : en 1225, Fibonacci donne une solution de x³ + 2x² + 10x = 20 avec neuf décimales
  exactes, sans dire comment il l'a trouvée. La dichotomie demande beaucoup d'étapes : elle ne regarde que le SIGNE de f au milieu. La
  méthode de la sécante se sert des VALEURS.
  1. f(x) = x³ + 2x² + 10x − 20 ; f'(x) = 3x² + 4x + 10, discriminant −104 < 0, f' > 0 ; f(1) = −7, f(2) = 16 : unique solution α dans [1 ; 2] (unique sur ℝ).
     Dichotomie à 10⁻⁹ : 30 étapes (2³⁰ > 10⁹ > 2²⁹).
  2. Outil expliqué : on remplace la courbe entre A(a ; f(a)) et B(b ; f(b)), f(a) ≠ f(b), par la droite (AB) ; elle coupe l'axe des abscisses
     en c = b − f(b)(b − a)/(f(b) − f(a)) (à démontrer avec le coefficient directeur). a = 1, b = 2 : c = 30/23 ≈ 1.304 ; f(c) ≈ −1.335.
     Figure d'énoncé ` ```courbe ` : courbe de f sur [1 ; 2], droite (AB), point c.
  3. Suite : x_0 = 1, x_1 = 2, x_{n+1} = x_n − f(x_n)(x_n − x_{n−1})/(f(x_n) − f(x_{n−1})). x_2 ≈ 1.3043478261, x_3 ≈ 1.3579123047, x_4 ≈ 1.3690133260,
     x_5 ≈ 1.3688074597, x_6 ≈ 1.3688081078 (α ≈ 1.3688081078214 ; écarts : 6.4e−2, 1.1e−2, 2.1e−4, 6.5e−7, 3.8e−11). Programme. Cinq calculs au lieu de 30.
     Preuve de la précision de x_6 : signes de f(x_6 − 10⁻⁹) et f(x_6 + 10⁻⁹).
  4. Pourquoi si vite ? Cas démontrable : f(x) = x² − 5, r = √5. Pour x, y > 0, x ≠ y, la sécante donne z = (xy + 5)/(x + y), et
     z − r = (x − r)(y − r)/(x + y) (à démontrer). Si x ≥ 2 et y ≥ 2 : z − 2 = ((x − 2)(y − 2) + 1)/(x + y) > 0, donc tous les termes restent ≥ 2 de
     proche en proche et |z − r| ≤ |x − r||y − r|/4 : si les écarts sont inférieurs à 10⁻ᵖ et 10⁻ᵐ, le suivant est inférieur à 10⁻⁽ᵖ⁺ᵐ⁾ : les nombres
     de décimales s'ajoutent. x_0 = 2, x_1 = 3 : 11/5, 29/13, 161/72, 9349/4181 ; écarts à √5 : 3.6e−2, 5.3e−3, 4.3e−5, 5.1e−8. Remarque : chaque
     nombre de décimales est à peu près la somme des deux précédents, comme dans la suite… de Fibonacci. (Remarquer que x_n = r exactement est impossible :
     les termes sont rationnels, √5 ne l'est pas, admis ; donc deux termes consécutifs restent distincts et la suite est bien définie : le dire en une
     phrase, z = y équivaut à y² = 5.)
  5. Précautions. f(x) = x³ − 4x + 1, x_0 = 0, x_1 = 2 : f(0) = f(2) = 1, sécante horizontale, division par zéro ; pourtant f(1) = −2, il y a des
     solutions dans [0 ; 2] (deux). Remède, la fausse position : à chaque étape garder, entre [a ; c] et [c ; b], celui où f change de signe.
     Pour l'équation de Fibonacci : f(a) < 0 < f(b) entraîne a < c < b (c = a + (b − a) × (−f(a))/(f(b) − f(a)), rapport strictement entre 0 et 1).
     Programme : on trouve 1.30435, 1.35791, 1.36698, 1.36850… la borne 2 ne bouge jamais ; plus sûre, plus lente : 11 calculs pour un écart
     sous 2 × 10⁻⁹ et 12 pour 10⁻⁹ environ (compter précisément et l'écrire à partir du programme exécuté, α connu).
  Autonome : outil expliqué, puis équation de Fibonacci par programme, comparaison à la dichotomie, preuve pour x² = 5, cas de la sécante
  horizontale et remède.
