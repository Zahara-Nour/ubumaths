# Découpage et composition des séries de « Modéliser une durée aléatoire : les lois à densité » (Tle comp.).
# m = (id8, quantité) ou (id8, quantité, [variations retenues, numérotées depuis 0]) ;
# « ecrire » = modèles à écrire (W1…W13, décrits dans ECRIRE, une question chacun sauf mention « ×n ») ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# t = 'Bilan' : un exemplaire de chaque modèle évaluable des séries de la partie (ni carte, ni programme,
# ni démonstration). Préparation : section « Préparation » (niveauxPreparation : ["1_SPE"]).
P1 = 'Lois à densité'
P2 = 'Loi uniforme sur [a ; b]'
P3 = 'Loi exponentielle'
S = [
 # --- Partie 1 : Lois à densité ---
 dict(p=P1, g='Densité et probabilité', r='densité et aire', t='Cours',
  m=[('d0082259', 4)], ecrire=['W1'],
  note="5 questions : la carte (densité continue, positive, aire totale 1 ; probabilité = aire ; P(X = c) = 0), puis le Cours publié : quelle variable se modélise par une densité, définition, P(X = c) = 0, laquelle des trois courbes est une densité (TCOMP-308, 370)."),
 dict(p=P1, g='Densité et probabilité', r='densité et aire', t='Méthodes',
  m=[], ecrire=[('W2', 4)],
  note="4 questions, sans calcul : vérifier qu'une fonction est une densité (continue, positive, intégrale 1) ; trouver k (résoudre ∫ = 1) ; P(X ⩾ c) (∫ de c à b, ou 1 − P(X < c)) ; P(X = c) (0, sans calcul) (TCOMP-314)."),
 dict(p=P1, g='Densité et probabilité', r='densité et aire', t='Applications',
  m=[('3cfcc718', 2), ('6b26aba3', 1)], ecrire=[('W3', 4)],
  note="7 questions (TCOMP-314, 315, 370) : constante k d'une densité constante, puis de kx ; probabilité lue comme une aire (triangle) ; puis W3, la probabilité par une intégrale : 2x et 3x² sur [0 ; 1], 2/x² sur [1 ; 2], 6x(1 − x)."),
 dict(p=P1, g='Fonction de répartition', r='fonction de répartition', t='Cours',
  m=[('402235c3', 2, [0, 4])], ecrire=['W4'],
  note="3 questions : la carte (F(x) = P(X ⩽ x) = ∫ de a à x de f ; croissante de 0 à 1 ; P(c < X ⩽ d) = F(d) − F(c) ; P(X > c) = 1 − F(c)), puis la définition et les variations de F, en choix (TCOMP-309)."),
 dict(p=P1, g='Fonction de répartition', r='fonction de répartition', t='Applications',
  m=[('402235c3', 3, [1, 2, 3])], ecrire=[],
  note="3 questions (TCOMP-309) : F lue sur la densité 2x/a², P(s < X ⩽ t) = F(t) − F(s), P(X > t) = 1 − F(t). Courte : rien d'autre à vérifier ; la répartition des lois usuelles vient aux parties 2 et 3."),
 dict(p=P1, g='Espérance et variance', r='espérance et variance', t='Cours',
  m=[('00363538', 4), ('85cdeead', 4)], ecrire=['W5'],
  note="9 questions : la carte (E = ∫ x f(x) dx, V = ∫ (x − E)² f(x) dx, σ = √V, l'analogie avec Σ xᵢpᵢ), puis les deux Cours publiés : formule de E, l'écrire pour une densité donnée, analogie discrète, intervalle [0 ; +∞[ ; formule de V, l'écrire, σ = √V, analogie (TCOMP-310, 371). Plus long qu'une dizaine : deux formules, quatre questions chacune, et la carte qui les réunit."),
 dict(p=P1, g='Espérance et variance', r='espérance et variance', t='Applications',
  m=[('df88eea9', 3)], ecrire=[],
  note="3 questions (TCOMP-316) : espérance de 2x/a², de (k + 1)xᵏ, de 3x²/a³. Courte : le BO ne demande de calculer que l'espérance ; la variance s'écrit (Cours), elle ne se calcule que pour la loi uniforme (partie 2)."),
 dict(p=P1, g=None, r='Autres lois', t='Bilan',
  m=[('d0082259', 1), ('3cfcc718', 1), ('6b26aba3', 1), ('402235c3', 1, [1, 2, 3]), ('00363538', 1, [1]),
     ('85cdeead', 1, [1, 2]), ('df88eea9', 1)],
  ecrire=['W2', 'W3'],
  note="9 questions : un exemplaire de chaque modèle évaluable de la partie. Ni carte. Rangement : « Autres lois », nœud commun des trois groupes."),
 # --- Partie 2 : Loi uniforme sur [a ; b] ---
 dict(p=P2, g='Loi uniforme sur [a ; b]', r='loi uniforme continue', t='Cours',
  m=[('dcb2ce9c', 1, [3]), ('7e7533e9', 1, [0])], ecrire=['W6', ('W7', 3)],
  note="6 questions : la carte (densité 1/(b − a), P(c ⩽ X ⩽ d) = (d − c)/(b − a), F(x) = (x − a)/(b − a), E = (a + b)/2, V = (b − a)²/12), puis en choix : pourquoi 1/(b − a), la formule de V (publiés) ; E au milieu, probabilité = rapport de longueurs, F(x) (W7) (TCOMP-311, 372, 373, 374)."),
 dict(p=P2, g='Loi uniforme sur [a ; b]', r='loi uniforme continue', t='Applications',
  m=[('dcb2ce9c', 3, [0, 1, 2]), ('89e16891', 3), ('d9ac0141', 1), ('7e7533e9', 3, [1, 2, 3])], ecrire=[],
  note="10 questions (TCOMP-311, 315, 372, 374) : densité sur [0 ; 1], sur [a ; a + l], lue sur la courbe ; P(c ⩽ X ⩽ d), P(X ⩾ c), P(X = c) ; F lue sur la densité ; variance, écart type, variance de U[0 ; 1] par l'intégrale. Une de plus qu'une dizaine : cinq notions du BO (densité, probabilités, répartition, variance) en direct ; l'espérance est dans les Problèmes."),
 dict(p=P2, g='Loi uniforme sur [a ; b]', r='loi uniforme continue', t='Problèmes',
  m=[('441d7ed2', 1)], ecrire=[('W8', 4)],
  note="5 questions, thème d'étude « Temps d'attente » (TCOMP-315, 373) : attente moyenne d'un bus ; puis W8 : bus toutes les 15 min, P(attendre plus de 10 min) ; retard d'un train uniforme sur [0 ; 20], P(entre 5 et 10 min) ; arrivée au hasard entre 8 h et 8 h 30, P(avant 8 h 10) ; attente moyenne et P(attendre plus que la moyenne)."),
 dict(p=P2, g='Simuler une variable avec random()', r='loi uniforme continue', t='Algorithmes',
  m=[('2bf630e5', 3)], ecrire=[('W12', 3)],
  note="6 questions, « Exemples d'algorithme » du BO (TCOMP-317) : Bernoulli par random() < p (faire tourner, fréquence, ce que renvoie l'appel ; modèle de 1re spé et Tle comp.) ; puis W12 : un dé par int(6*random()) + 1 (faire tourner, valeurs possibles, compléter pour n faces). Rangement : la loi uniforme sur [0 ; 1], d'où vient random()."),
 dict(p=P2, g='Simuler une somme de variables', r='Autres lois', t='Algorithmes',
  m=[('b107cbf1', 3), ('c1e35c06', 3)], ecrire=[],
  note="6 questions, « Exemples d'algorithme » du BO (TCOMP-318) : faire tourner, compléter la fonction moyenne(n) d'un échantillon, ce qu'affiche moyenne(100000) ; puis l'écrire (×3 ; modèles T_SPE et Tle comp.). Lire puis écrire : une progression, on garde les deux. Rangement : « Autres lois » (les deux modèles sont rangés sous « échantillons », dans « Sommes et concentration », hors du chapitre)."),
 dict(p=P2, g=None, r='Autres lois', t='Bilan',
  m=[('dcb2ce9c', 1, [0, 1, 2]), ('89e16891', 2), ('d9ac0141', 1), ('7e7533e9', 1, [1, 2, 3]), ('441d7ed2', 1)],
  ecrire=['W7', 'W8'],
  note="8 questions : un exemplaire de chaque modèle évaluable de la partie (deux de 89e16891). Ni carte, ni programme (2bf630e5, W12, b107cbf1, c1e35c06). Rangement : « Autres lois », nœud commun de « loi uniforme continue » et du groupe « Simuler une somme de variables »."),
 # --- Partie 3 : Loi exponentielle ---
 dict(p=P3, g='Loi exponentielle', r='loi exponentielle', t='Cours',
  m=[('ee932813', 2, [0, 4]), ('970c2469', 1, [0])], ecrire=['W9', ('W10', 4)],
  note="8 questions : la carte (densité λe^(−λx) sur [0 ; +∞[, F(x) = 1 − e^(−λx), P(X > t) = e^(−λt), E = 1/λ, absence de mémoire), puis en choix : la densité, pourquoi c'est une densité, la répartition (publiés) ; E = 1/λ et non λ, l'énoncé de l'absence de mémoire, λ plus grand → durées plus courtes, P(X > t) = e^(−λt) (W10) (TCOMP-312, 375, 376, 313)."),
 dict(p=P3, g='Loi exponentielle', r='loi exponentielle', t='Applications',
  m=[('ee932813', 3, [1, 2, 3]), ('970c2469', 3, [1, 2, 3, 4]), ('c6b5894c', 3)], ecrire=[],
  note="9 questions (TCOMP-312, 315, 375) : λ lu sur la densité, f(0), λ lu sur la courbe ; F(x), une primitive de λe^(−λt), F(t), P(X > t) ; P(X ⩽ t), P(X ⩾ t) arrondie, P(s ⩽ X ⩽ t)."),
 dict(p=P3, g='Loi exponentielle', r='loi exponentielle', t='Problèmes',
  m=[('63ee5d66', 1), ('88202a40', 1)], ecrire=[('W11', 5)],
  note="7 questions, thème d'étude « Temps d'attente » (TCOMP-313, 315, 376) : durée moyenne d'une communication, absence de mémoire d'un composant ; puis W11 : λ d'après la durée moyenne, demi-vie d'un atome radioactif (ln 2/λ), λ d'après P(X > t), durée médiane, durée entre deux appels."),
 dict(p=P3, g='Loi exponentielle', r='loi exponentielle', t='Algorithmes',
  m=[], ecrire=[('W13', 3)],
  note="3 questions, « Exemples d'algorithme » du thème d'étude « Temps d'attente » (pas de la rubrique) : simuler une loi exponentielle par -log(1 - random())/lam (faire tourner pour u donné, pourquoi 1 − random(), compléter). Question 4 à David."),
 dict(p=P3, g=None, r='loi exponentielle', t='Bilan',
  m=[('ee932813', 1, [1, 2, 3]), ('970c2469', 2, [1, 2, 3, 4]), ('c6b5894c', 1), ('63ee5d66', 1), ('88202a40', 1)],
  ecrire=['W10', 'W11'],
  note="8 questions : un exemplaire de chaque modèle évaluable de la partie (deux de 970c2469). Ni carte, ni programme (W13)."),
]

# Préparation (section « Préparation » ; niveauxPreparation : ["1_SPE"]) : modèles publiés de 1re spé.
# L'espérance discrète est déjà en Préparation du ch. 3 ; ici la loi (somme 1, complémentaire) et la variance, que
# la densité reprend par analogie. Les intégrales (ch. 9) sont de la même année : reprises dans les séries.
PREPARATION = [
 dict(titre='Loi, variance et écart type (rappels de 1re)',
  m=[('6beba468', 2, [0, 1]), ('acc54a70', 2, [1, 2]), ('fba01378', 2), ('d5cf3378', 1, [0, 3, 4]),
     ('2af6296f', 2), ('bad86bec', 1)],
  note="10 questions : la somme des probabilités vaut 1 (vrai ou faux, compléter une loi) ; P(X > a) = 1 − P(X ⩽ a) ; formules de V et σ ; vrai ou faux (V ⩾ 0, V = 0, σ = √V) ; variance à partir de la loi ; écart type exact."),
]

# Niveaux empruntés : aucun hors T_COMP dans les séries du bloc (2bf630e5, b107cbf1, c1e35c06 portent aussi T_COMP).
NIVEAUX_ACCEPTES = []

# Modèles retenus sans erreur prévue (question:specs, 2026-12-15) : à compléter dans le lot.
SANS_ERREUR = ['3cfcc718', '6b26aba3', 'c6b5894c', '89e16891', 'df88eea9', '63ee5d66', '88202a40', 'd9ac0141',
               '441d7ed2', '2bf630e5']
SANS_ERREUR_PREPARATION = ['2af6296f', 'bad86bec']

ECRIRE = {
 'W1': "Carte « loi à densité » : f continue, positive sur I, aire totale sous la courbe = 1 ; P(a ⩽ X ⩽ b) = ∫ₐᵇ f(x) dx, une aire ; P(X = c) = 0, donc < ou ⩽ donnent la même probabilité — TCOMP-308",
 'W2': "Méthode « loi à densité : quelle démarche ? » (choix simple, 4 var.) : vérifier qu'une fonction est une densité → continue, positive, intégrale égale à 1 ; trouver k → résoudre ∫ = 1 ; P(X ⩾ c) → ∫ de c à b, ou 1 − P(X < c) ; P(X = c) → 0, sans calcul — TCOMP-314",
 'W3': "Application « une probabilité par une intégrale » (saisie, 4 var.) : f(x) = 2x sur [0 ; 1], P(X ⩽ t) ; f(x) = 3x², P(a ⩽ X ⩽ b) ; f(x) = 2/x² sur [1 ; 2], P(X ⩽ c) ; f(x) = 6x(1 − x), P(X ⩽ 1/3) ; erreurs : f(t) au lieu de l'intégrale, F(b) sans F(a), complémentaire — TCOMP-315",
 'W4': "Carte « fonction de répartition » : F(x) = P(X ⩽ x) = ∫ₐˣ f(t) dt ; croissante, de 0 à 1 ; P(c < X ⩽ d) = F(d) − F(c) ; P(X > c) = 1 − F(c) — TCOMP-309",
 'W5': "Carte « espérance et variance d'une loi à densité » : E(X) = ∫ x f(x) dx, V(X) = ∫ (x − E(X))² f(x) dx, σ = √V ; comme Σ xᵢpᵢ et Σ pᵢ(xᵢ − E)², la somme devient une intégrale — TCOMP-310",
 'W6': "Carte « loi uniforme sur [a ; b] » : densité 1/(b − a) ; P(c ⩽ X ⩽ d) = (d − c)/(b − a) ; F(x) = (x − a)/(b − a) ; E = (a + b)/2 ; V = (b − a)²/12 ; [0 ; 1] : densité 1, F(x) = x — TCOMP-311",
 'W7': "Cours « la loi uniforme sur [a ; b] » (choix, 3 var.) : E(X) = (a + b)/2, le milieu ; P(c ⩽ X ⩽ d) = rapport des longueurs ; F(x) = (x − a)/(b − a) — TCOMP-373",
 'W8': "Problème « temps d'attente uniforme » (saisie, 4 var.) : bus toutes les 15 min, P(attendre plus de 10 min) ; retard d'un train uniforme sur [0 ; 20], P(5 ⩽ X ⩽ 10) ; arrivée entre 8 h et 8 h 30, P(avant 8 h 10) ; attente moyenne, puis P(attendre plus que la moyenne) ; erreurs : P(X ⩽ 10) au lieu du complémentaire, d/b au lieu de (d − c)/(b − a), minutes et heures mélangées — TCOMP-315",
 'W9': "Carte « loi exponentielle » : densité λe^(−λx) sur [0 ; +∞[ ; F(x) = 1 − e^(−λx) ; P(X > t) = e^(−λt) ; E = 1/λ ; absence de mémoire P_(X>s)(X > s + t) = P(X > t) — TCOMP-312",
 'W10': "Cours « la loi exponentielle » (choix, 4 var.) : E(X) = 1/λ (pas λ) ; l'énoncé de l'absence de mémoire ; λ plus grand → durées plus courtes ; P(X > t) = e^(−λt) (pas 1 − e^(−λt)) — TCOMP-376",
 'W11': "Problème « durée de vie et loi exponentielle » (saisie, 5 var.) : λ d'après la durée moyenne (E = 2 000 h → λ = 0,0005) ; demi-vie d'un atome : t tel que P(X ⩽ t) = 1/2, ln 2/λ ; λ d'après P(X > t) = p, −ln(p)/t ; durée médiane d'un composant ; durée entre deux appels, P(X ⩽ 2) arrondie ; erreurs : λ = E, ln 2 × λ, ln(p)/t sans le signe, 1 − e^(−λt) au lieu de e^(−λt) — TCOMP-315",
 'W12': "Algorithme « simuler un dé avec random() » (saisie, 3 var.) : int(6*random()) + 1 pour u = 0,73 (→ 5) ; valeurs possibles (choix) ; compléter int(? * random()) + 1 pour une variable uniforme sur {1, …, n} ; erreurs : oubli du + 1, 6 × u sans int, int(u) — TCOMP-317",
 'W13': "Algorithme « simuler une loi exponentielle avec random() » (saisie, 3 var., question 4) : -log(1 - random())/lam pour u donné ; pourquoi 1 − random() (jamais 0) ; compléter la ligne ; erreurs : log(u)/lam sans le signe, oubli de /lam, lam × … — TCOMP-312",
}
