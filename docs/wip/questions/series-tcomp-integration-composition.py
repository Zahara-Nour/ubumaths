# Découpage et composition des séries de « Calculer une aire, une moyenne : l'intégration » (Tle comp.).
# m = (id8, quantité) ou (id8, quantité, [variations retenues, numérotées depuis 0]) ;
# « ecrire » = modèles à écrire (W1…W11, décrits dans ECRIRE, une question chacun sauf mention « ×n ») ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# t = 'Bilan' : un exemplaire de chaque modèle évaluable des séries de la partie (ni carte, ni algorithme en Python,
# ni démonstration). Préparation : section « Préparation » (niveauxPreparation : ["5", "1_SPE"]).
P1 = 'Intégrale et aire'
P2 = 'Calcul intégral'
P3 = 'Valeur moyenne'
S = [
 # --- Partie 1 : Intégrale et aire ---
 dict(p=P1, g="L'intégrale, une aire", r='aire algébrique', t='Cours',
  m=[], ecrire=['W1', ('W2', 4)],
  note="5 questions : la carte, puis en choix : ∫ d'une fonction positive = aire en u.a. ; u.a. d'un repère de 2 cm sur 1 cm ; f négative → intégrale négative ; variable muette (∫ f(x) dx = ∫ f(t) dt) (TCOMP-266, 271)."),
 dict(p=P1, g="L'intégrale, une aire", r='aire algébrique', t='Applications',
  m=[('6ed907d7', 4), ('a32e6d38', 3)], ecrire=[],
  note="7 questions (TCOMP-266, 271) : intégrale = aire d'un rectangle, d'un triangle, d'un trapèze, d'une figure composée ; aire algébrique d'une fonction qui change de signe, aire géométrique, fonction constante négative."),
 dict(p=P1, g='Relation de Chasles', r='relation de Chasles', t='Cours',
  m=[], ecrire=['W3'],
  note="1 question : la carte (∫ₐᶜ = ∫ₐᵇ + ∫ᵇᶜ, dessin des deux aires ; ∫ₐᵃ = 0, bornes inversées)."),
 dict(p=P1, g='Relation de Chasles', r='relation de Chasles', t='Applications',
  m=[('3b396d9c', 3)], ecrire=[],
  note="3 questions (TCOMP-267) : ajouter, retrancher, inverser les bornes. Courte : rien d'autre à vérifier."),
 dict(p=P1, g='Estimer et encadrer une intégrale', r='Intégration', t='Méthodes',
  m=[], ecrire=[('W4', 4)],
  note="4 questions, sans calcul : valeur exacte ou approchée, et par quel moyen (primitive connue → F(b) − F(a) ; pas de primitive connue → rectangles ou encadrement ; courbe seule → compter les carreaux ; f monotone → encadrer par f(a)(b − a) et f(b)(b − a))."),
 dict(p=P1, g='Estimer et encadrer une intégrale', r='Intégration', t='Applications',
  m=[('affbbde3', 2), ('dd0ee69a', 2)], ecrire=[],
  note="4 questions (TCOMP-274, 354) : compter les carreaux (deux graduations), encadrer par m(b − a) et M(b − a), sur une courbe décroissante. Rangement : la racine « Intégration » (un modèle sous « Intégrale et aire », l'autre sous « Calcul d'intégrales »)."),
 dict(p=P1, g='Méthode des rectangles', r='méthode des rectangles', t='Cours',
  m=[], ecrire=['W5'],
  note="1 question : la carte (h = (b − a)/n, somme des f(xₖ) h à gauche ou à droite, encadrement si f est monotone, trapèzes = moyenne des deux)."),
 dict(p=P1, g='Méthode des rectangles', r='méthode des rectangles', t='Applications',
  m=[('822d0318', 3)], ecrire=[],
  note="3 questions (TCOMP-270) : la somme des rectangles à la main, pour n petit (x², 1/x, fonction affine). En Applications et pas en Algorithmes : sans programme, elle peut aller au bilan."),
 dict(p=P1, g='Méthode des rectangles', r='méthode des rectangles', t='Algorithmes',
  m=[('894e6a02', 3), ('4625cdec', 3), ('6d82f15f', 3)], ecrire=[],
  note="9 questions, « Exemples d'algorithme » du BO (TCOMP-283, 356) : écrire les rectangles à gauche, à droite, l'encadrement ; faire tourner la fonction trapezes, compléter sa ligne, excès ou défaut ; puis l'écrire (×3). Lire puis écrire : une progression, on garde les deux."),
 dict(p=P1, g='Méthode de Monte-Carlo', r='Intégrale et aire', t='Algorithmes',
  m=[('4cf87b77', 3)], ecrire=[],
  note="3 questions (TCOMP-284) : valeur renvoyée pour un décompte donné, la condition y <= f(x), limite de c/N. Courte : le seul modèle de Tle comp. ; le Monte-Carlo de 1re spé est en Préparation."),
 dict(p=P1, g=None, r='Intégration', t='Bilan',
  m=[('6ed907d7', 1), ('a32e6d38', 1), ('3b396d9c', 1), ('affbbde3', 1), ('dd0ee69a', 1), ('822d0318', 1)],
  ecrire=['W2', 'W4'],
  note="8 questions : un exemplaire de chaque modèle évaluable de la partie. Ni carte, ni programme (894e6a02, 4625cdec, 6d82f15f, 4cf87b77)."),
 # --- Partie 2 : Calcul intégral ---
 dict(p=P2, g='Calculer avec une primitive', r='par une primitive', t='Cours',
  m=[('cbf68747', 2, [0, 4])], ecrire=['W6'],
  note="3 questions : la carte (∫ₐᵇ f = [F(x)]ₐᵇ = F(b) − F(a), n'importe quelle primitive), puis le Cours de Tle comp. déjà publié en choix : la formule, une autre primitive donne le même résultat (TCOMP-273)."),
 dict(p=P2, g='Calculer avec une primitive', r='par une primitive', t='Applications',
  m=[('cbf68747', 3, [1, 2, 3]), ('b52c53d8', 7)], ecrire=[],
  note="10 questions (TCOMP-273, 276) : intégrale à partir de F(a) et F(b), primitive donnée (x e⁻ˣ, ln) ; puis la primitive à trouver : affine, e^(ax), a/x, u′/u, 2uu′, polynôme de degré 2, c/(cx + p). Primitives et ln vus aux ch. 4 et 8."),
 dict(p=P2, g='Aire sous une courbe, entre deux courbes', r='Intégrale et aire', t='Méthodes',
  m=[], ecrire=[('W7', 4)],
  note="4 questions, sans calcul : quelle intégrale écrire pour l'aire (C_f au-dessus de C_g → ∫(f − g) ; f négative → −∫ f ; f change de signe en c → couper par Chasles ; repère de 2 cm sur 1 cm → multiplier par 2 cm²)."),
 dict(p=P2, g='Aire sous une courbe, entre deux courbes', r='Intégrale et aire', t='Applications',
  m=[('2c643669', 5), ('164edf6b', 3)], ecrire=[],
  note="8 questions (TCOMP-278, 279) : aire sous 3x² + 1, eˣ, 1/x, 2x + 1, puis x² en cm² ; aire entre une droite et une parabole, entre exp et y = x, entre deux paraboles."),
 dict(p=P2, g='Fonction intégrale', r="dérivée d'une fonction intégrale", t='Cours',
  m=[], ecrire=['W8', ('W9', 3)],
  note="4 questions : la carte (F(x) = ∫ₐˣ f(t) dt, F′ = f, F(a) = 0, la primitive de f qui s'annule en a), puis en choix : F′(x) = f(x) et non f′(x) ; F(a) = 0 ; f positive → F croissante (TCOMP-272)."),
 dict(p=P2, g='Fonction intégrale', r="dérivée d'une fonction intégrale", t='Applications',
  m=[('95ee8348', 2), ('5e702745', 2)], ecrire=[],
  note="4 questions (TCOMP-272) : F′(x) sans calculer l'intégrale, F′(2) ; intervalle où F est croissante, F(a). Courte : rien d'autre à vérifier."),
 dict(p=P2, g='Fonction intégrale', r="dérivée d'une fonction intégrale", t='Démonstrations',
  m=[('0b85dc50', 4)], ecrire=[],
  note="4 questions (TCOMP-282, démonstration possible du BO) : encadrement par croissance, limite du taux, F(a) = 0, l'ordre à ranger."),
 dict(p=P2, g=None, r='Intégration', t='Bilan',
  m=[('cbf68747', 1, [1, 2, 3]), ('b52c53d8', 1), ('2c643669', 1), ('164edf6b', 1), ('95ee8348', 1), ('5e702745', 1)],
  ecrire=['W7', 'W9'],
  note="8 questions : un exemplaire de chaque modèle évaluable de la partie. Ni carte, ni démonstration (0b85dc50)."),
 # --- Partie 3 : Valeur moyenne ---
 dict(p=P3, g='Valeur moyenne', r='Valeur moyenne', t='Cours',
  m=[('c537dba8', 4), ('3e7d47c6', 4)], ecrire=['W10'],
  note="9 questions : la carte, puis les deux Cours de Tle comp. déjà publiés : formule, hauteur du rectangle de même aire, approche numérique par cinq valeurs, moyenne des bornes ≠ valeur moyenne ; m ⩽ μ ⩽ M (valeur possible, lue sur une courbe, f ⩾ 0, f prend la valeur μ). Une question de moins si l'on ôte la carte, mais elle seule rassemble le cours."),
 dict(p=P3, g='Valeur moyenne', r='Valeur moyenne', t='Applications',
  m=[('76843d15', 4), ('b9d542d5', 1), ('7a0b795c', 1)], ecrire=[],
  note="6 questions (TCOMP-275, 277, 355) : valeur moyenne d'une fonction affine, de kx², de exp, de 1/x sur [1 ; e] ; l'estimer sur une courbe ; l'encadrer pour f croissante."),
 dict(p=P3, g='Interpréter en contexte', r='Intégration', t='Problèmes',
  m=[('f26151ff', 2), ('298e2335', 1)], ecrire=[('W11', 5)],
  note="8 questions, thèmes d'étude (TCOMP-280, 281) : distance parcourue, volume écoulé, vitesse moyenne ; puis W11 : coût marginal → coût total, concentration d'un médicament (concentration moyenne), puissance → énergie, température moyenne d'une journée, indice de Gini (aire entre la bissectrice et la courbe de Lorenz). Rangement : la racine (intégrale et valeur moyenne)."),
 dict(p=P3, g=None, r='Intégration', t='Bilan',
  m=[('c537dba8', 1), ('3e7d47c6', 1), ('76843d15', 1), ('b9d542d5', 1), ('7a0b795c', 1), ('f26151ff', 1), ('298e2335', 1)],
  ecrire=['W11'],
  note="8 questions : un exemplaire de chaque modèle évaluable de la partie. Ni carte."),
]

# Préparation (section « Préparation » ; niveauxPreparation : ["5", "1_SPE"]) : modèles publiés de 5e et de 1re spé.
# Le thème d'étude « Calculs d'aires » du BO demande de revoir les aires des figures usuelles.
PREPARATION = [
 dict(titre='Aires des figures usuelles (rappels)',
  m=[('f3ae46e9', 1), ('72ac333e', 1), ('dc220b3b', 3), ('e206964d', 3), ('e05ecec7', 2, [0, 2])],
  note="10 questions : aire d'un triangle rectangle, d'un triangle (5e) ; figures composées en ajoutant (rectangle + triangle, demi-disque, parallélogramme) et en retranchant (coin, disque, cadre) (5e) ; Monte-Carlo pour l'aire sous la parabole, valeur renvoyée et ce qu'elle estime (1re spé). Manque : aucun modèle publié d'aire du trapèze au collège."),
]

# Niveaux empruntés : aucun hors T_COMP dans les séries du bloc (tous les modèles retenus sont T_COMP ou T_SPE/T_COMP).
NIVEAUX_ACCEPTES = []

# Modèles retenus sans erreur prévue (question:specs, 2026-12-14) : à compléter dans le lot.
SANS_ERREUR = ['822d0318', '4625cdec', 'b52c53d8', 'dd0ee69a', '3b396d9c', '0b85dc50', '95ee8348', '5e702745',
               'f26151ff', 'a32e6d38', '6ed907d7', '4cf87b77', '164edf6b', '7a0b795c', '298e2335', '76843d15']
SANS_ERREUR_PREPARATION = ['dc220b3b', 'e206964d', '72ac333e', 'f3ae46e9', 'e05ecec7']

ECRIRE = {
 'W1': "Carte « intégrale et aire » : f continue et positive sur [a ; b] → ∫ₐᵇ f(x) dx = aire sous la courbe, en unités d'aire ; notation, variable muette ; f de signe quelconque : les aires sous l'axe comptent négativement — TCOMP-266",
 'W2': "Cours « intégrale et aire » (choix, 4 var.) : ∫ d'une fonction positive = aire du domaine sous la courbe ; une u.a. dans un repère de 2 cm sur 1 cm ; f négative sur [a ; b] → intégrale négative ; ∫ f(x) dx = ∫ f(t) dt — TCOMP-271",
 'W3': "Carte « relation de Chasles » : ∫ₐᶜ = ∫ₐᵇ + ∫ᵇᶜ (deux aires côte à côte) ; ∫ₐᵃ = 0 ; ∫ᵇᵃ = −∫ₐᵇ — TCOMP-267",
 'W4': "Méthode « valeur exacte ou estimation ? » (choix simple, 4 var.) : primitive connue → F(b) − F(a) ; e^(−x²), pas de primitive connue → rectangles ou encadrement ; courbe seule → compter les carreaux ; f croissante, on connaît f(a) et f(b) → encadrer — TCOMP-354",
 'W5': "Carte « méthode des rectangles » : h = (b − a)/n, xₖ = a + kh ; à gauche h(f(x₀) + … + f(xₙ₋₁)), à droite h(f(x₁) + … + f(xₙ)) ; f croissante : gauche ⩽ ∫ ⩽ droite ; trapèzes = moyenne des deux — TCOMP-270",
 'W6': "Carte « calculer une intégrale » : F primitive de f → ∫ₐᵇ f(x) dx = [F(x)]ₐᵇ = F(b) − F(a) ; toute primitive convient — TCOMP-273",
 'W7': "Méthode « l'aire : quelle intégrale écrire ? » (choix simple, 4 var.) : C_f au-dessus de C_g → ∫(f(x) − g(x)) dx ; f négative → −∫ f ; f change de signe en c → ∫ de a à c moins ∫ de c à b ; unités de 2 cm et 1 cm → aire × 2 cm² — TCOMP-279",
 'W8': "Carte « fonction intégrale » : f continue, F(x) = ∫ₐˣ f(t) dt est dérivable, F′ = f, F(a) = 0 : la primitive de f qui s'annule en a ; f positive → F croissante — TCOMP-272",
 'W9': "Cours « fonction intégrale » (choix, 3 var.) : F′(x) = ? (f(x), pas f′(x) ni f(x) − f(a)) ; F(a) = ? ; signe de f → sens de variation de F — TCOMP-272",
 'W10': "Carte « valeur moyenne » : μ = 1/(b − a) ∫ₐᵇ f(x) dx ; hauteur du rectangle de même aire ; m ⩽ f ⩽ M → m ⩽ μ ⩽ M — TCOMP-268",
 'W11': "Problème « interpréter en contexte » (une ou deux cases, 5 var.) : coût marginal C′(q) → coût de production supplémentaire de q₁ à q₂ ; concentration d'un médicament → concentration moyenne sur [0 ; T] ; puissance (kW) → énergie consommée (kWh) ; température → température moyenne sur 24 h ; courbe de Lorenz L(x) = x² ou xⁿ → indice de Gini 2∫₀¹ (x − L(x)) dx ; erreurs : oublier 1/(b − a), F(a) oublié, Gini sans le facteur 2 — TCOMP-280",
}
