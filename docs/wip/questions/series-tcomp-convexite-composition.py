# Découpage et composition des séries de « Décrire la courbure d'une courbe : la convexité » (Tle comp.)
# m = (id8, quantité) ou (id8, quantité, [variations retenues, numérotées depuis 0]) ;
# « ecrire » = modèles à écrire (aucun dans ce chapitre) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# t = 'Bilan' : un exemplaire de chaque modèle évaluable des séries de la partie (ni carte, ni algorithme,
# ni démonstration). t = 'Préparation' : section « Préparation » (niveauxPreparation : ["1_SPE"]).
# Source : les séries de la convexité de Tle spé (T_SPE-convexite.json), sans ce que le BO de Tle comp. n'a pas :
# composée (ch. 2 de Tle comp.), inégalités de convexité, démonstration, approfondissements.
P = 'Convexité'
S = [
 dict(p=P, g='Dérivée seconde', r='dérivée seconde', t='Cours',
  m=[('b7d181d7', 1), ('ddf2124e', 2)], ecrire=[],
  note="3 questions : la carte (f″ = (f′)′, exemples), puis f″ de x³, de e^(kx), d'un trinôme."),
 dict(p=P, g='Dérivée seconde', r='dérivée seconde', t='Applications',
  m=[('a3fa892a', 4), ('c4775a3a', 4)], ecrire=[],
  note="8 questions : calculer f″ (polynôme, (ax + b)eˣ, ax² + b ln x, ke^(ax)) ; plus grand intervalle de convexité ou de concavité par le signe de f″. La variation ln de a3fa892a, écartée en Tle spé (ln après la convexité), est gardée : en Tle comp. ln est au ch. 4."),
 dict(p=P, g='Définition et caractérisations', r='caractérisations', t='Cours',
  m=[('07c21a6f', 1), ('12ed13ec', 2), ('eeb72d3a', 2, [0, 1, 2]), ('cfd13223', 2, [0, 1, 2]), ('a80a780f', 2, [0, 1, 2, 4])], ecrire=[],
  note="9 questions : la carte, puis sécantes, tangentes, croissance de f′, signe de f″ (2 de chaque) : chaque caractérisation du BO (TCOMP-260, 261, 262, 352) a sa paire."),
 dict(p=P, g='Définition et caractérisations', r='caractérisations', t='Méthodes',
  m=[('bf866011', 2), ('11c4907f', 1)], ecrire=[],
  note="3 questions : que regarder (expression, courbe de f′, de f″, tableau de f′) ; étapes de l'étude de la convexité, à ranger."),
 dict(p=P, g="Point d'inflexion", r="point d'inflexion", t='Cours',
  m=[('05e4d81e', 1), ('a80a780f', 1, [3]), ('ec3e3311', 2)], ecrire=[],
  note="4 questions : la carte, la définition, deux vrai ou faux (f″(a) = 0 ne suffit pas…)."),
 dict(p=P, g="Point d'inflexion", r="point d'inflexion", t='Applications',
  m=[('08f9ad7b', 3), ('98f9d4b2', 2), ('9102bbb0', 2), ('5ffe398a', 2)], ecrire=[],
  note="9 questions : abscisse (ou ordonnée) par le calcul ; lu sur la courbe de f, de f′, de f″."),
 dict(p=P, g='Lectures graphiques', r='Convexité', t='Applications',
  m=[('37ce7759', 2), ('e3e19d28', 2), ('225c8682', 2), ('91841156', 1), ('02253f0a', 1), ('21840f6c', 2), ('eeb72d3a', 1, [3, 4]), ('cfd13223', 1, [3])], ecrire=[],
  note="12 questions : convexité lue sur la courbe de f, de f′, de f″ ; signe de f′(a) ou f″(a) ; reconnaître f à partir de f″ ; allure à partir de tableaux ; position par rapport à une tangente ; tableau de f′. Plus que la dizaine : « reconnaître sur une représentation graphique » (TCOMP-264, 353) est la capacité du BO, et chaque courbe (f, f′, f″, tableaux) se lit autrement."),
 dict(p=P, g='Convexité en situation', r='Convexité', t='Problèmes',
  m=[('08a60264', 2), ('7b5a733c', 2), ('fdbc6cb0', 2, [0, 3])], ecrire=[],
  note="6 questions : épidémie ou ventes (point d'inflexion = la propagation ralentit), coût de production et coût marginal, courbe de Lorenz (thème d'étude « Répartition des richesses » de Tle comp. : quelle fonction peut être une fonction de Lorenz, lire L(0,2) = 0,05). Lorenz est un approfondissement en Tle spé, mais un thème d'étude ici. Ses variations 1 et 2 (calcul de l'indice de Gini par une intégrale, ch. 9) écartées."),
 dict(p=P, g=None, r='Convexité', t='Bilan',
  m=[('ddf2124e', 1), ('a3fa892a', 1), ('c4775a3a', 1), ('12ed13ec', 1), ('eeb72d3a', 1, [0, 1, 2]), ('cfd13223', 1, [0, 1, 2]), ('a80a780f', 1, [0, 1, 2, 4]), ('bf866011', 1), ('11c4907f', 1), ('ec3e3311', 1), ('08f9ad7b', 1), ('98f9d4b2', 1), ('9102bbb0', 1), ('5ffe398a', 1), ('37ce7759', 1), ('e3e19d28', 1), ('225c8682', 1), ('21840f6c', 1), ('08a60264', 1), ('7b5a733c', 1), ('fdbc6cb0', 1, [0])], ecrire=[],
  note="Un exemplaire de chaque modèle évaluable de la partie (sans les trois cartes), comme le bilan de Tle spé sans les inégalités de convexité. Ni programme ni démonstration."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["1_SPE"]) : modèles publiés de 1re spé.
# Distincte de celle du ch. 2 (« Dérivées et variations », calculs de dérivées) : ici les objets que la convexité relit,
# sécante, tangente, lecture de f′ ; Cours en tête (David, 2026-12-13).
PREPARATION = [
 dict(titre='Sécantes, tangentes et variations (rappels de 1re)',
  m=[('e581889f', 1), ('d90214d4', 1), ('8784b67b', 1), ('8556b0dd', 1), ('3d6820c8', 1), ('05387201', 2), ('782bf7f8', 2)],
  note="9 questions de 1re spé : pente d'une sécante, nombre dérivé et pente de la tangente, équation de la tangente (cours puis calcul), signe de f′ et variations, lire f′(a) sur un graphique, variations lues sur la courbe de f′. La convexité se définit par les sécantes et les tangentes et se lit sur la courbe de f′."),
]

# Niveaux empruntés : T_SPE (13 modèles publiés en Tle spé seule : Cours, Méthodes, Problèmes du lot de la convexité
# de Tle spé, #3999) ; 1_SPE pour la Préparation seulement.
NIVEAUX_ACCEPTES = ['T_SPE']

# Modèles retenus sans erreur prévue (question:specs, 2026-12-14) : aucun.
SANS_ERREUR = []
