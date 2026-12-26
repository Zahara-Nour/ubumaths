# Découpage et composition des séries de « Trouver une fonction à partir de sa vitesse de variation : primitives et
# équations différentielles » (Tle comp.).
# m = (id8, quantité) ou (id8, quantité, [variations retenues, numérotées depuis 0]) ;
# « ecrire » = modèles à écrire (W1…W14, décrits dans ECRIRE, une question chacun sauf mention « ×n ») ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# t = 'Bilan' : un exemplaire de chaque modèle évaluable des séries de la partie (ni carte, ni algorithme en Python,
# ni démonstration). Préparation : section « Préparation » (niveauxPreparation : ["1_SPE"]).
P1 = 'Primitives'
P2 = 'Équations différentielles'
S = [
 # --- Partie 1 : Primitives (y′ = f) ---
 dict(p=P1, g='Notion de primitive', r='primitives : notion', t='Cours',
  m=[], ecrire=['W1', ('W2', 4)],
  note="5 questions : la carte, puis F′ = f, F + C est aussi une primitive, deux primitives diffèrent d'une constante, une seule primitive prend une valeur donnée en un point (TCOMP-246, 247)."),
 dict(p=P1, g='Notion de primitive', r='primitives : notion', t='Applications',
  m=[('4329e837', 3), ('3dbc5a7b', 4)], ecrire=[],
  note="7 questions : F est-elle une primitive de f ? (exp, x ln x − x, ln(x² + c)) ; deux primitives diffèrent d'une constante (quatre calculs). ln est au ch. 4, avant."),
 dict(p=P1, g='Notion de primitive', r='primitives : notion', t='Démonstrations',
  m=[('eaf0f7f5', 4)], ecrire=[],
  note="4 questions (TCOMP-256, démonstration possible du BO) : H = F − G, H′ = 0, H constante, l'ordre à ranger."),
 dict(p=P1, g='Primitives des fonctions de référence', r='primitives des fonctions de référence', t='Cours',
  m=[('9f47bf89', 3), ('10c6d48e', 2), ('b46ed512', 2)], ecrire=['W3'],
  note="8 questions : la carte (tableau des primitives), puis des « à savoir » en choix : xⁿ, x³, 1/x², 1/√x dans les deux sens, eˣ et ses primitives. Choix ↔ formule : Cours, pas Applications."),
 dict(p=P1, g='Primitives des fonctions de référence', r='primitives des fonctions de référence', t='Applications',
  m=[('fe25be0a', 4, [0, 4, 5, 6]), ('d0930e8c', 4, [0, 1, 2, 7])], ecrire=[],
  note="8 questions (TCOMP-251) : primitive de xⁿ, d'un polynôme, avec ou sans condition ; de a/x, a eˣ, 1/x² avec condition, de 1/√x."),
 dict(p=P1, g="Formes 2uu′, u′eᵘ, u′/u", r='forme (v′∘u)×u′', t='Cours',
  m=[], ecrire=['W4'],
  note="1 question : la carte des trois formes (2uu′ → u², u′eᵘ → eᵘ, u′/u → ln u si u > 0). Seule : les « à savoir » sont dans les Méthodes."),
 dict(p=P1, g="Formes 2uu′, u′eᵘ, u′/u", r='forme (v′∘u)×u′', t='Méthodes',
  m=[], ecrire=[('W5', 5)],
  note="5 questions, sans calcul : quelle forme reconnaître (u′eᵘ, 2uu′, u′/u, fonction de référence après développement, forme à un facteur près)."),
 dict(p=P1, g="Formes 2uu′, u′eᵘ, u′/u", r='forme (v′∘u)×u′', t='Applications',
  m=[('5439aae4', 1), ('11eac96b', 1), ('f01270c2', 2), ('0cbbbe91', 1, [0]), ('2d480f3d', 2, [1, 3]), ('194a7c10', 2)],
  ecrire=[],
  note="9 questions (TCOMP-252, 350, 351) : le coefficient k (2uu′, u′/u, u′eᵘ ×2), puis la primitive elle-même (2uu′ avec condition, e^(ax) et e^(ax+b), u′/u ×2)."),
 dict(p=P1, g=None, r='y′ = f', t='Bilan',
  m=[('4329e837', 1), ('3dbc5a7b', 1), ('9f47bf89', 1), ('10c6d48e', 1), ('b46ed512', 1), ('fe25be0a', 1, [0, 4, 5, 6]),
     ('d0930e8c', 1, [0, 1, 2, 7]), ('5439aae4', 1), ('11eac96b', 1), ('f01270c2', 1), ('0cbbbe91', 1, [0]),
     ('2d480f3d', 1, [1, 3]), ('194a7c10', 1)],
  ecrire=['W2', 'W5'],
  note="15 questions : un exemplaire de chaque modèle évaluable de la partie. Ni carte, ni démonstration (eaf0f7f5)."),
 # --- Partie 2 : Équations différentielles ---
 dict(p=P2, g='Notion de solution', r='notion de solution', t='Cours',
  m=[('399689df', 5)], ecrire=['W6'],
  note="6 questions : la carte, puis le Cours de Tle comp. déjà publié (une solution est une fonction, une infinité de solutions, une seule avec f(0) donné, courbes de solutions, y′ = 0)."),
 dict(p=P2, g='Notion de solution', r='notion de solution', t='Applications',
  m=[('efb12f4b', 3)], ecrire=[('W7', 3)],
  note="6 questions (TCOMP-250) : reconnaître une solution parmi quatre (y′ = ay, y′ = ay + b, y′ = f) ; vérifier par le calcul et trouver le paramètre qui fait d'une fonction donnée une solution (×3)."),
 dict(p=P2, g='y′ = ay', r='y′ = ay', t='Cours',
  m=[], ecrire=['W8', ('W9', 3)],
  note="4 questions : la carte, puis les solutions de y′ = ay en choix (forme générale, y′ = −2y, 2y′ = y)."),
 dict(p=P2, g='y′ = ay', r='y′ = ay', t='Applications',
  m=[('968f4295', 4, [0, 1, 2, 4])], ecrire=[],
  note="4 questions (TCOMP-253) : solution avec f(0) donné (y′ = ay, y′ + ay = 0, py′ = qy), toutes les solutions."),
 dict(p=P2, g='y′ = ay', r='y′ = ay', t='Démonstrations',
  m=[('3885e298', 4)], ecrire=[],
  note="4 questions (TCOMP-257, démonstration possible du BO) : vérifier, z = y e^(−ax), z′ = 0, l'ordre à ranger."),
 dict(p=P2, g='y′ = ay + b', r='y′ = ay + b', t='Cours',
  m=[('c79a1c43', 3)], ecrire=['W10'],
  note="4 questions : la carte, puis la forme des solutions, la solution constante −b/a, un exemple (y′ = −y + 4)."),
 dict(p=P2, g='y′ = ay + b', r='y′ = ay + b', t='Méthodes',
  m=[], ecrire=[('W11', 2), ('W12', 4)],
  note="6 questions, sans calcul : ranger les étapes de la résolution avec condition initiale (×2) ; quel type d'équation et quelle démarche (y′ = f, y′ = ay, y′ = ay + b, y′ + ay = b à réécrire) (×4)."),
 dict(p=P2, g='y′ = ay + b', r='y′ = ay + b', t='Applications',
  m=[('32bb4b83', 3), ('2a1413ff', 4, [0, 1, 2, 3])], ecrire=[],
  note="7 questions (TCOMP-254, 255) : la solution constante (trois écritures), la solution avec f(0) donné (×3), toutes les solutions."),
 dict(p=P2, g='Allure des courbes', r='allure des courbes', t='Applications',
  m=[('16974687', 2), ('624bf511', 2)], ecrire=[],
  note="4 questions (TCOMP-249) : allure des solutions de y′ = ay puis de y′ = ay + b, sur une courbe et en phrases. Courte : rien d'autre à vérifier."),
 dict(p=P2, g="Méthode d'Euler", r="méthode d'Euler", t='Algorithmes',
  m=[('848e62ff', 3), ('5dfda1d8', 3)], ecrire=[('W13', 2)],
  note="8 questions, « Exemple d'algorithme » du BO (TCOMP-258) : deux pas d'Euler à la main (×2), puis lire un programme (que renvoie-t-il, la ligne qui manque, de quel nombre est-ce une valeur approchée), puis l'écrire (×3). Lire puis écrire : une progression, on garde les deux."),
 dict(p=P2, g='Modéliser une évolution', r='Équations différentielles', t='Problèmes',
  m=[], ecrire=[('W14', 4)],
  note="4 questions, thèmes d'étude « Modèles d'évolution » : refroidissement de Newton, charge d'un condensateur, médicament en perfusion, population de Malthus (y′ = ay ou y′ = ay + b, condition initiale, valeur, limite)."),
 dict(p=P2, g=None, r='Équations différentielles', t='Bilan',
  m=[('399689df', 1), ('efb12f4b', 1), ('968f4295', 1, [0, 1, 2, 4]), ('c79a1c43', 1), ('32bb4b83', 1),
     ('2a1413ff', 1, [0, 1, 2, 3]), ('16974687', 1), ('624bf511', 1)],
  ecrire=['W7', 'W9', 'W11', 'W12', 'W14'],
  note="13 questions : un exemplaire de chaque modèle évaluable de la partie. Ni carte, ni démonstration (3885e298), ni programme (848e62ff, 5dfda1d8) ; W13 (Euler à la main) retiré au fichier des séries : il est dans la série Algorithmes, que creer-series-chapitre refuse dans un bilan."),
]

# Préparation (section « Préparation » ; niveauxPreparation : ["1_SPE"]) : modèles publiés de 1re spé.
PREPARATION = [
 dict(titre='Dériver pour reconnaître une primitive (rappels de 1re)',
  m=[('f22234af', 1), ('0433a959', 1), ('6c51aaaa', 2, [0, 1]), ('1666b8e9', 2, [0, 3]), ('227f2c9c', 2, [0, 3]),
     ('75b2aa08', 2, [0, 2])],
  note="10 questions, Cours en tête : tableau des dérivées usuelles, dérivées de exp et de e^(at) (cartes), dérivée de e^(3t), de e^(−t) ; dériver un polynôme, e^(ax+b), a e^(kx) + b ; une fonction de dérivée nulle est constante (prépare « deux primitives diffèrent d'une constante »)."),
]

# Niveaux empruntés : aucun hors T_COMP dans les séries du bloc (tous les modèles retenus sont T_COMP ou T_SPE/T_COMP).
NIVEAUX_ACCEPTES = []

# Modèles retenus sans erreur prévue (question:specs, 2026-12-14) : à compléter dans le lot.
SANS_ERREUR = ['0cbbbe91', '11eac96b', '194a7c10', '2a1413ff', '2d480f3d', '32bb4b83', '3dbc5a7b', '5439aae4',
               '848e62ff', '968f4295', 'd0930e8c', 'f01270c2', 'fe25be0a', '3885e298', 'eaf0f7f5']

ECRIRE = {
 'W1': "Carte « primitive » : F primitive de f sur I ⇔ F′ = f sur I ; c'est une solution de y′ = f ; F + C aussi ; deux primitives diffèrent d'une constante ; une seule prend la valeur y₀ en x₀ — TCOMP-246",
 'W2': "Cours « primitive » (choix, 4 var.) : que veut dire « F primitive de f » ; F primitive ⇒ F + 5 primitive ; F et G primitives ⇒ G − F constante ; combien de primitives telles que F(1) = 2 — TCOMP-247",
 'W3': "Carte « primitives des fonctions de référence » : a, xⁿ (n ≠ −1), 1/x², 1/√x, 1/x, eˣ, et la linéarité — TCOMP-251",
 'W4': "Carte « formes 2uu′, u′eᵘ, u′/u » : primitives u², eᵘ, ln u (u > 0), et ajuster un facteur constant — TCOMP-252",
 'W5': "Méthode « quelle forme reconnaître ? » (choix simple, 5 var.) : 3x²e^(x³) → u′eᵘ ; 2x(x² + 1) → 2uu′ ; 2x/(x² + 1) → u′/u ; (x + 1)² → développer, fonction de référence ; x e^(x²) → u′eᵘ à un facteur ½ près — TCOMP-350",
 'W6': "Carte « équation différentielle » : l'inconnue est une fonction ; une solution est une fonction dérivable qui vérifie l'égalité pour tout x ; une infinité de solutions, une seule avec une condition initiale — TCOMP-245",
 'W7': "Vérifier qu'une fonction est solution (saisie, 3 var.) : f(x) = 3e^(2x) + k solution de y′ = 2y − 6 → k ; f(x) = C e^(ax) avec f(0) = y₀ → C ; f(x) = x² + kx solution de y′ = 2x + 3 → k ; erreurs : oublier la constante, signe de b/a, dériver C e^(ax) en C e^(ax) — TCOMP-250",
 'W8': "Carte « y′ = ay » : solutions x ↦ C e^(ax), C réel ; avec y(x₀) = y₀, une seule — TCOMP-253",
 'W9': "Cours « solutions de y′ = ay » (choix, 3 var.) : forme générale ; solutions de y′ = −2y ; de 2y′ = y (a = ½) — TCOMP-253",
 'W10': "Carte « y′ = ay + b » (a ≠ 0) : solution constante −b/a ; solutions x ↦ C e^(ax) − b/a ; avec une condition initiale, une seule ; limite selon le signe de a — TCOMP-248",
 'W11': "Méthode « résoudre y′ = ay + b avec f(0) = y₀ » (étapes à ranger, 2 var. : y′ = ay + b, y′ + ay = b à réécrire) : solution constante, solution générale, condition initiale, conclusion — TCOMP-255",
 'W12': "Méthode « quel type d'équation, quelle démarche ? » (choix simple, 4 var.) : y′ = 3x² + 1 → chercher une primitive ; y′ = −0,5y → C e^(−0,5x) ; y′ = 2y − 4 → solution constante puis C e^(2x) + 2 ; y′ + 3y = 6 → écrire y′ = −3y + 6 d'abord — TCOMP-248",
 'W13': "Méthode d'Euler à la main (saisie, 2 var.) : deux pas de h = 0,1 pour y′ = 2y − 1, y(0) = 1 ; pour y′ = x + 1, y(0) = 0 ; erreurs : h oublié (y + f), x et y échangés, un pas au lieu de deux — TCOMP-258",
 'W14': "Problème « modéliser une évolution » (plusieurs cases, 4 var.) : refroidissement de Newton θ′ = −k(θ − 20) ; charge d'un condensateur u′ = −u/τ + E/τ ; médicament en perfusion C′ = −kC + d ; population de Malthus N′ = aN ; cases : solution avec la condition initiale, une valeur, la limite ; erreurs : signe de k, −b/a mal pris, condition initiale mise dans C sans la constante — TCOMP-255",
}
