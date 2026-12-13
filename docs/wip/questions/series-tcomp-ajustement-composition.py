# Découpage et composition des séries de « Chercher une loi dans un nuage de points : l'ajustement » (Tle comp.)
# m = (id8, quantité) ou (id8, quantité, [variations retenues, numérotées depuis 0]) ;
# « ecrire » = modèles à écrire (N1…, phase 0 du lot) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# t = 'Bilan' : un exemplaire de chaque modèle évaluable des séries de la partie (ni carte, ni démonstration),
# plus une question de chaque neuf évaluable. t = 'Préparation' : section « Préparation ».
P1, P2, P3 = 'Nuage de points et corrélation', 'Ajuster un nuage', 'Mesurer les inégalités'
S = [
 # --- Partie 1 : Nuage de points et corrélation ------------------------------------------------------------
 dict(p=P1, g='Nuage de points', r='nuage de points', t='Cours',
  m=[('7461bb44', 3, [1, 2, 3])], ecrire=[
  "N1 Carte : nuage de points — un point Mᵢ(xᵢ ; yᵢ) par individu ; forme allongée → liaison entre x et y ; points presque alignés → ajustement affine envisageable ; forme courbe → non — TCOMP-319"],
  note="4 questions : tendance lue sur un nuage, ajustement affine adapté ou non (alignés / en U)."),
 dict(p=P1, g='Nuage de points', r='nuage de points', t='Applications',
  m=[('f3cb0c7a', 3), ('7461bb44', 1, [0])], ecrire=[],
  note="4 questions : placer les points d'un tableau (trois contextes), lire une valeur sur un nuage. Courte : rien d'autre à vérifier."),
 dict(p=P1, g='Point moyen', r='point moyen', t='Cours',
  m=[], ecrire=[
  "N2 Carte : point moyen G(x̄ ; ȳ), x̄ moyenne des xᵢ, ȳ moyenne des yᵢ ; G n'est pas forcément un point du nuage ; la droite des moindres carrés passe par G — TCOMP-320",
  "N3 Cours (choix simple, 3 var.) : coordonnées de G ? (x̄ ; ȳ) parmi (ȳ ; x̄), point du milieu, (Σxᵢ ; Σyᵢ) ; G est-il un point du nuage ? (pas forcément) ; par quel point passe la droite des moindres carrés ? ×3 — TCOMP-320"],
  note="4 questions. Aucune question de cours sur le point moyen aujourd'hui."),
 dict(p=P1, g='Point moyen', r='point moyen', t='Applications',
  m=[('1c65d58e', 3), ('4f328c8c', 2, [0, 2])], ecrire=[],
  note="5 questions : calculer G (rangs 1 à 5, valeurs quelconques, contexte), placer G sur un nuage, reconnaître G parmi des erreurs typiques."),
 dict(p=P1, g='Corrélation', r='coefficient de corrélation', t='Cours',
  m=[], ecrire=[
  "N4 Carte : coefficient de corrélation r — toujours entre −1 et 1 ; signe = sens de la liaison ; |r| proche de 1 → points presque alignés, ajustement affine pertinent ; r proche de 0 → pas de liaison affine ; donné par la calculatrice ; corrélation n'est pas causalité — TCOMP-322",
  "N5 Cours (choix simple, 3 var.) : valeurs possibles de r ([−1 ; 1]) ; r ≈ −0,98 signifie… ; une forte corrélation prouve-t-elle que x cause y ? (non) ×3 — TCOMP-322"],
  note="4 questions. Aucune question de cours sur r aujourd'hui."),
 dict(p=P1, g='Corrélation', r='coefficient de corrélation', t='Applications',
  m=[('a6cc7712', 3), ('860f59fc', 2)], ecrire=[],
  note="5 questions : r lu sur un nuage (proche de 1, de −1, de 0), interpréter la valeur affichée par la calculatrice."),
 dict(p=P1, g='Corrélation', r='coefficient de corrélation', t='Problèmes',
  m=[], ecrire=[
  "N6 Problème (choix simple, 3 var.) : corrélation et causalité en contexte — ventes de glaces et noyades (facteur caché : la chaleur), pointure et score en lecture chez des enfants (l'âge), nombre de pompiers et dégâts d'un incendie (la taille de l'incendie) : que peut-on conclure ? ×3 — TCOMP-322"],
  note="3 questions : le thème d'étude « Corrélation et causalité » du BO, qu'aucun modèle ne couvre."),
 dict(p=P1, g=None, r='Statistique à deux variables', t='Bilan', m='BILAN', ecrire=[]),

 # --- Partie 2 : Ajuster un nuage --------------------------------------------------------------------------
 dict(p=P2, g='Droite des moindres carrés', r='ajustement affine', t='Cours',
  m=[], ecrire=[
  "N7 Carte : droite des moindres carrés — la droite y = ax + b qui rend minimale S = Σ(yᵢ − axᵢ − b)² (écarts verticaux) ; elle passe par G ; a = Σ(xᵢ − x̄)(yᵢ − ȳ) / Σ(xᵢ − x̄)², b = ȳ − a x̄ ; a et b à la calculatrice ou au tableur — TCOMP-321",
  "N8 Cours (choix simple, 3 var.) : que rend minimale la droite des moindres carrés ? (somme des carrés des écarts verticaux) ; par quel point passe-t-elle ? (G) ; b = ? (ȳ − a x̄) ×3 — TCOMP-321"],
  note="4 questions. Aucune question de cours sur la droite des moindres carrés aujourd'hui."),
 dict(p=P2, g='Droite des moindres carrés', r='ajustement affine', t='Méthodes',
  m=[('43f1fd84', 1, [0])], ecrire=[
  "N9 Méthode (étapes à ranger, 2 var.) : déterminer la droite par calcul (x̄ et ȳ ; a par la formule ; b = ȳ − a x̄ ; écrire y = ax + b) ; à partir de a donné par la calculatrice (calculer G ; écrire que G est sur la droite ; en déduire b) ×2 — TCOMP-327"],
  note="3 questions : les deux démarches, et choisir le couple (a ; b) qui minimise S (43f1fd84 v0, Tle techno)."),
 dict(p=P2, g='Droite des moindres carrés', r='ajustement affine', t='Applications',
  m=[('e65efb64', 4), ('4f328c8c', 1, [1]), ('f88cc70d', 1, [0]), ('43f1fd84', 1, [1]), ('49fac266', 2)], ecrire=[],
  note="9 questions : calculatrice, tableur, calcul de a et b, b par G ; sens de « moindres carrés » (S pour une droite, comparer deux droites, Tle techno) ; interpréter a et b."),
 dict(p=P2, g='Droite des moindres carrés', r='ajustement affine', t='Démonstrations',
  m=[('582f94b1', 5)], ecrire=[],
  note="5 questions : la démonstration possible du BO, à trous puis à ranger."),
 dict(p=P2, g='Interpoler, extrapoler', r='ajustement affine', t='Cours',
  m=[('ef8ade24', 3, [0, 1, 2])], ecrire=[
  "N10 Carte : interpoler (estimer dans l'intervalle des valeurs observées) ; extrapoler (au-delà : la tendance peut ne pas durer, prudence) ; estimer y pour x donné : remplacer x ; estimer x pour y donné : résoudre ax + b = y — TCOMP-324"],
  note="4 questions."),
 dict(p=P2, g='Interpoler, extrapoler', r='ajustement affine', t='Méthodes',
  m=[], ecrire=[
  "N11 Méthode (choix simple, 3 var.) : quelle démarche ? estimer y en une année donnée (calculer le rang, puis remplacer x) ; estimer l'année où y atteint une valeur (résoudre ax + b = y₀, puis revenir à l'année) ; estimer y à partir d'un ajustement z = ln y (calculer z, puis y = eᶻ) ×3 — TCOMP-328"],
  note="3 questions. Aucune méthode aujourd'hui."),
 dict(p=P2, g='Interpoler, extrapoler', r='ajustement affine', t='Applications',
  m=[('a573d517', 3)], ecrire=[],
  note="3 questions : estimer y, estimer x, estimer en une année donnée. Courte : rien d'autre à vérifier."),
 dict(p=P2, g='Interpoler, extrapoler', r='ajustement affine', t='Problèmes',
  m=[('ef8ade24', 1, [3])], ecrire=[
  "N12 Problème (deux cases, 3 var.) : tableau (rang de l'année, valeur), droite donnée par la calculatrice ; estimer la valeur d'une année future, puis l'année où elle dépasse un seuil — émissions de CO₂, prix d'un loyer moyen, loi d'Ohm (tension selon l'intensité) ×3 — TCOMP-328"],
  note="4 questions : extrapoler en contexte, et le regard critique sur une extrapolation lointaine (ef8ade24 v3)."),
 dict(p=P2, g='Changement de variable', r='changement de variable', t='Cours',
  m=[], ecrire=[
  "N13 Carte : nuage à allure exponentielle → poser z = ln y ; si z ≈ ax + b, alors y ≈ eᵇ·eᵃˣ ; on vérifie sur le nuage (x ; z) que les points sont presque alignés ; d'autres changements possibles (t = x², z = 1/y) — TCOMP-323",
  "N14 Cours (choix simple, 2 var.) : z = ln y et z = ax + b, alors y = ? (eᵇ·eᵃˣ parmi eᵃˣ + eᵇ, ln(ax + b), a·eˣ + b) ; quel changement pour un nuage à allure exponentielle ? (z = ln y) ×2 — TCOMP-323"],
  note="3 questions. Aucune question de cours sur le changement de variable aujourd'hui."),
 dict(p=P2, g='Changement de variable', r='changement de variable', t='Méthodes',
  m=[('50bf587d', 2, [0, 1])], ecrire=[
  "N15 Méthode (étapes à ranger, 2 var.) : ajustement exponentiel — calculer zᵢ = ln yᵢ ; vérifier que le nuage (xᵢ ; zᵢ) est presque aligné ; ajustement affine z = ax + b à la calculatrice ; revenir à y = eᵇ·eᵃˣ ; puis estimer y, ou le seuil ×2 — TCOMP-323"],
  note="4 questions : quel changement de variable redresse le nuage (50bf587d, Tle techno), puis les étapes."),
 dict(p=P2, g='Changement de variable', r='changement de variable', t='Applications',
  m=[('17f35a67', 3, [0, 1, 2]), ('80850db7', 2, [0, 1]), ('68ee10e5', 2, [0, 1]), ('007822c5', 1, [1])], ecrire=[],
  note="8 questions : z = ln y (calculer zᵢ, estimer y, trouver k), z = 1/y et t = x² (estimer y, conjecturer la relation, compléter le tableau ; Tle techno). log décimal (80850db7 v2, 68ee10e5 v2, 007822c5 v2) écarté : hors programme de Tle comp."),
 dict(p=P2, g='Changement de variable', r='changement de variable', t='Problèmes',
  m=[('17f35a67', 1, [3])], ecrire=[
  "N16 Problème (deux cases, 3 var.) : désintégration radioactive, concentration d'un médicament, loi de Moore — tableau, ajustement z = ln y fourni ; écrire y = k·eᵃˣ (k arrondi), puis estimer une valeur ou le moment d'un seuil ×3 — TCOMP-328"],
  note="4 questions : seuil par le modèle exponentiel (17f35a67 v3) et les problèmes possibles du BO."),
 dict(p=P2, g=None, r='Statistique à deux variables', t='Bilan', m='BILAN', ecrire=[]),

 # --- Partie 3 : Mesurer les inégalités ---------------------------------------------------------------------
 dict(p=P3, g='Déciles', r='déciles et rapport interdécile', t='Cours',
  m=[('337d4c9f', 2, [0, 5])], ecrire=[
  "N17 Carte : déciles — D₁ plus petite valeur telle qu'au moins 10 % des valeurs lui soient inférieures ou égales, D₉ de même pour 90 % ; série rangée de n valeurs : D₁ est la valeur de rang ⌈n/10⌉ ; comme les quartiles (Q₁ : 25 %) — TCOMP-202"],
  note="3 questions : définition de D₁, interpréter D₉."),
 dict(p=P3, g='Déciles', r='déciles et rapport interdécile', t='Méthodes',
  m=[], ecrire=[
  "N18 Méthode (étapes à ranger, 2 var.) : D₁ (ou D₉) d'une série de n valeurs — ranger dans l'ordre croissant ; calculer n/10 (9n/10) ; prendre l'entier égal ou juste au-dessus ; lire la valeur de ce rang ; à partir des fréquences cumulées : lire l'abscisse de 0,1 (0,9) ×2 — TCOMP-202"],
  note="2 questions. Aucune méthode aujourd'hui."),
 dict(p=P3, g='Déciles', r='déciles et rapport interdécile', t='Applications',
  m=[('337d4c9f', 4, [1, 2, 3, 4])], ecrire=[],
  note="4 questions : série rangée, série non rangée, tableau d'effectifs, polygone des fréquences cumulées."),
 dict(p=P3, g='Rapport interdécile', r='déciles et rapport interdécile', t='Cours',
  m=[('d0970fef', 2, [0, 2])], ecrire=[
  "N19 Carte : rapport interdécile D₉ / D₁ — mesure l'écart entre les 10 % les plus aisés et les 10 % les plus modestes ; plus il est grand, plus la répartition est inégale ; sans unité — TCOMP-331"],
  note="3 questions : définition, interprétation."),
 dict(p=P3, g='Rapport interdécile', r='déciles et rapport interdécile', t='Applications',
  m=[('d0970fef', 2, [1, 4])], ecrire=[],
  note="2 questions : calculer D₉ / D₁, le lire sur le polygone des fréquences cumulées. Courte : rien d'autre à vérifier."),
 dict(p=P3, g='Rapport interdécile', r='déciles et rapport interdécile', t='Problèmes',
  m=[('d0970fef', 1, [3])], ecrire=[
  "N20 Problème (deux cases et choix, 3 var.) : comparer deux répartitions — salaires de deux entreprises, revenus d'un pays à deux dates, deux régions : calculer les deux rapports interdéciles, puis dire laquelle est la plus inégale ×3 — TCOMP-331"],
  note="4 questions : le thème « Répartition des richesses, inégalités » du BO."),
 dict(p=P3, g=None, r='déciles et rapport interdécile', t='Bilan', m='BILAN', ecrire=[]),

 # --- Préparation (rappels de 2de) ---------------------------------------------------------------------------
 dict(p=None, g='Droites et indicateurs (rappels de 2de)', r=None, t='Préparation',
  m=[('7d6cf480', 1, [0]), ('f5585668', 2, [0, 1]), ('7f308eb4', 1, [1]), ('8725107f', 1, [1]),
     ('2d014bcb', 1, [0]), ('ba0925ce', 1, [0]), ('a4de4154', 1, [0]), ('82ba1365', 2, [0, 1])], ecrire=[],
  note="10 questions de 2de : pente par deux points, lire une équation réduite, ordonnée d'un point de la droite, fonction affine par deux images, modéliser par une fonction affine ; moyenne (linéarité, ajout d'une valeur) ; interpréter un quartile (avant les déciles)."),
]

# Les cartes (non évaluables) n'entrent pas dans les bilans.
CARTES = {'N1', 'N2', 'N4', 'N7', 'N10', 'N13', 'N17', 'N19'}

ECARTES = {
    '3fec6b41': 'droite de Mayer et ajustement au jugé (1re gén., 1re techno) : hors BO de Tle comp. ; v5 doublon de e65efb64 v0',
    '43f1fd84#2': 'programme Python : la rubrique n\'a pas d\'exemple d\'algorithme, et un bilan n\'en prend pas',
    '43f1fd84#3': 'formule de tableur MIN : rien de plus que v0',
    'f88cc70d#1': 'programme Python (voir 43f1fd84 v2)',
    'f88cc70d#2': 'formule de tableur : rien de plus que v0',
    '80850db7#2': 'log décimal : hors programme de Tle comp.',
    '80850db7#3': 'droite de Mayer : hors BO',
    '68ee10e5#2': 'log décimal',
    '007822c5#0': 't = x² : rien de plus que 68ee10e5 v0',
    '007822c5#2': 'log décimal',
    '007822c5#3': 'placer les points (t ; y) : rien de plus que f3cb0c7a',
    '50bf587d#2': 'troisième nuage, même question que v0 et v1',
    'fdbc6cb0': 'Lorenz et Gini (Tle spé) : intégrale, contexte du ch. 9',
}

# Modèles empruntés à d'autres niveaux que T_COMP (à valider par David)
NIVEAUX_ACCEPTES = {'T_TECHNO': ['43f1fd84', 'f88cc70d', '80850db7', '68ee10e5', '007822c5', '50bf587d']}
NIVEAUX_PREPARATION = ['2']
