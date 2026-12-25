# Plan des exercices (mathématiques fixées)

Une seule fiche, « Grands classiques » → `classiques/` (la liste validée n'a pas de « Pour aller plus loin » pour ce chapitre).
Catégorie `application`, une section : « La convexité en économie ». Chaque exercice a une version guidée et une version autonome.
Signaler toute erreur.

## C01 « La courbe de Lorenz : qui possède quoi ? »

Données réelles. France métropolitaine, 2024, niveau de vie annuel moyen de chaque dixième de la population, rangée du plus modeste
au plus aisé, en euros (source : Insee, « Niveau de vie moyen par décile », enquête Revenus fiscaux et sociaux ; la citer sous le
tableau) : 9 960, 15 890, 19 400, 22 430, 25 310, 28 290, 31 670, 36 040, 43 010, 76 970. Somme 308 970, moyenne 30 897.
Tableau vertical (dixième, niveau de vie moyen). Expliquer : 1er dixième = les 10 % les plus modestes.
Courbe de Lorenz : à une part x de la population (les plus modestes), elle associe la part y de la somme des niveaux de vie
qu'elle détient. x et y dans [0 ; 1].

1. Construire. Parts cumulées : x = 0.2 → 0.084 ; 0.4 → 0.219 ; 0.5 → 0.301 ; 0.6 → 0.393 ; 0.8 → 0.612 ; 0.9 → 0.751 (au millième), avec
   0 → 0 et 1 → 1. Phrases : la moitié la plus modeste détient 30.1 %, le dixième le plus aisé 24.9 %. Placer les points et tracer la ligne
   polygonale (figure au corrigé). Que serait la courbe si tous avaient le même niveau de vie ? La droite y = x.
2. Pourquoi cette forme ? Le segment tracé au-dessus du k-ième dixième a pour pente (part du dixième)/0.1 = niveau de vie moyen du dixième / niveau
   de vie moyen général. Exemples : 1er dixième 9 960/30 897 ≈ 0.32 ; 10e : ≈ 2.49. Les dixièmes sont rangés par ordre croissant : les
   pentes croissent, la ligne « s'incurve vers le haut ». Le premier segment de pente supérieure à 1 : 7e dixième (31 670 > 30 897) : c'est là que
   le niveau de vie dépasse la moyenne (6e : 28 290).
3. Un modèle. L(x) = x e^(x − 1) sur [0 ; 1]. a) L(0) = 0, L(1) = 1. b) L′(x) = (1 + x)e^(x − 1) > 0, L″(x) = (2 + x)e^(x − 1) > 0 : croissante,
   convexe. c) La corde entre O(0 ; 0) et A(1 ; 1) est portée par y = x : par convexité L(x) ≤ x ; en mots : les plus modestes
   détiennent toujours une part inférieure ou égale à leur poids dans la population. Vrai pour toute fonction convexe avec L(0) = 0 et L(1) = 1.
   d) Confronter : L(0.2) ≈ 0.090, L(0.5) ≈ 0.303, L(0.6) ≈ 0.402, L(0.8) ≈ 0.655, L(0.9) ≈ 0.814. Bon accord jusqu'à 0.6 ; le modèle donne 18.6 % au dixième le
   plus aisé au lieu de 24.9 % : il sous-estime la part des plus aisés.
4. Qui est au-dessus de la moyenne ? Admettre (question 2 prolongée) : L′(x) est le quotient du niveau de vie de la personne de rang x par le niveau
   de vie moyen. a) L′ continue et strictement croissante, L′(0) = 1/e ≈ 0.37 < 1, L′(1) = 2 > 1 : unique c avec L′(c) = 1. Balayage ou
   dichotomie à la calculatrice : 0.557 < c < 0.558 (L′(0.557) ≈ 0.9998, L′(0.558) ≈ 1.0014). Selon ce modèle, environ 56 % de la population a un niveau de vie
   inférieur à la moyenne. b) d(x) = x − L(x) : d′(x) = 1 − L′(x), croissante sur [0 ; c], décroissante sur [c ; 1] : écart maximal en c. De e^(c − 1) = 1/(c + 1) :
   d(c) = c²/(c + 1) ≈ 0.199. c) Sens : les plus aisés, une part 1 − c de la population, détiennent 1 − L(c) ; à égalité ils détiendraient 1 − c ;
   l'excédent est c − L(c) : il faudrait transférer environ 20 % du total des plus aisés vers les autres pour que tous aient le même niveau de vie.
5. Comparer deux pays. a) Pays B : M(x) = x². Montrer que la tangente en 1 à la courbe de l'exponentielle décalée h(x) = e^(x − 1) est y = x ; h convexe
   donc e^(x − 1) ≥ x ; puis L(x) ≥ M(x) sur [0 ; 1] : à chaque x, les plus modestes ont une part au moins aussi grande avec L ; la répartition B est plus
   inégalitaire. b) Pays C : N(x) = (x + x⁴)/2 : N(0) = 0, N(1) = 1, croissante, N″ = 6x² ≥ 0, convexe. N(x) − M(x) = (x/2)(x³ − 2x + 1) = (x/2)(x − 1)(x² + x − 1) (factorisation à
   vérifier en développant). Signe : positif sur [0 ; r], négatif sur [r ; 1], r = (√5 − 1)/2 ≈ 0.618. Les courbes se coupent : la moitié la plus modeste a 28.1 % en C, 25 % en B ;
   mais le dixième le plus aisé a 22.2 % en C, 19 % en B. On ne peut pas dire quel pays est le plus inégalitaire : il dépend de ce que l'on regarde.
   Figure au corrigé : y = x, M, N, le point d'intersection.

Figures : corrigé 1 (points et ligne polygonale : segments affines par morceaux, ou à défaut points seuls reliés selon ce que permet le
bloc `courbe`, avec y = x), corrigé 4 (L, y = x, tangente en c, de pente 1), corrigé 5. Lettres déclarées : L, M, N (et d si besoin).
Autonome : tableau Insee ; construire et interpréter la courbe, justifier sa forme ; étudier L (convexe, sous y = x, confrontation aux
données) ; trouver c et l'écart maximal, interpréter (la signification de L′ est donnée dans l'énoncé) ; comparer M et N.

## C02 « Pourquoi s'assurer ? »

Contexte (seuls faits à donner) : en 1738, Daniel Bernoulli étudie le cas d'un marchand de Saint-Pétersbourg qui fait venir des marchandises
d'Amsterdam par bateau ; sur cent navires, cinq se perdent. Les autres nombres sont simplifiés. Unité : millier de roubles.
Le marchand possède 36 ; sa cargaison en vaut 64. Fortune finale X sans assurance : 100 (probabilité 0.95) ou 36 (0.05).

1. En moyenne. E(X) = 96.8 ; perte moyenne 3.2. Un assureur demande 3.6 et rembourse toute la cargaison perdue. Assuré : fortune certaine 96.4 < 96.8. En moyenne,
   l'assurance fait perdre 0.4 : pourquoi l'accepter ?
2. La satisfaction. Idée de Bernoulli : ce qui compte est la satisfaction u(x) que donne une fortune x ; ici u(x) = √x sur ]0 ; +∞[. a) croissante, u″(x) = −1/(4x√x) < 0 :
   concave. b) Gagner 64 quand on a 36 : +4 ; quand on a 100 : √164 − 10 ≈ 2.81 : un même gain compte moins pour un plus riche. c) A(36 ; 6), B(100 ; 10) :
   (AB) : y = x/16 + 15/4. d) S = u(X) satisfaction finale : E(S) = 9.8 ; le point K(96.8 ; 9.8) est sur la corde [AB]. e) Par concavité, sans calculatrice :
   u(96.8) ≥ 9.8, soit u(E(X)) ≥ E(S) : à fortune moyenne égale, il préfère la certitude au risque.
3. Le prix acceptable. Assuré au prix z, il a la satisfaction certaine √(100 − z). Il s'assure si elle est au moins E(S) : z ≤ 100 − 9.8² = 3.96. Il accepte 3.6. Tout
   prix entre 3.2 et 3.96 arrange les deux : l'assureur gagne en moyenne, le marchand est plus satisfait.
4. Et si le risque change ? Probabilité de perte p dans [0 ; 1]. E(S) = 10 − 4p ; prix maximal m(p) = 100 − (10 − 4p)² = 80p − 16p² ; perte moyenne 64p ; marge
   m(p) − 64p = 16p(1 − p) : positive, nulle seulement en 0 et 1 (sans incertitude, rien à assurer), maximale en p = 1/2, où elle vaut 4.
5. Le riche marchand. Il possède 225, même cargaison 64, même risque. a) √225 = 15, √289 = 17 : E = 16.9, prix maximal 289 − 285.61 = 3.39 : il refuse 3.6. b) Il propose
   d'assurer lui-même le premier marchand à 3.6 (sa propre cargaison n'est pas en jeu : fortune 225) : fortune 228.6 (0.95) ou 164.6 (0.05) ; satisfaction moyenne ≈ 15.005 > 15 : il y gagne
   aussi. Tous deux sont plus satisfaits : c'est la raison d'être de l'assurance.
6. Deux navires. Le premier marchand (36) répartit sa cargaison à parts égales sur deux navires, pertes indépendantes. Fortune 100, 68 ou 36, probabilités 0.9025, 0.095,
   0.0025. Espérance toujours 96.8. Satisfaction moyenne ≈ 9.823 > 9.8 : partager réduit le risque sans rien coûter. Nouveau prix maximal ≈ 3.50 : il refuserait
   maintenant l'assurance à 3.6. « Ne pas mettre tous ses œufs dans le même panier ».

Figure : corrigé 2 seulement (courbe de u sur [0 ; 120], corde [AB], A, B, K ; fenêtre à choisir ; K est presque sur la courbe : le dire). Lettre déclarée : m.
Autonome : espérance et question posée ; concavité et corde ; prix maximal ; le riche marchand, qui refuse mais peut assurer ; les deux navires.
