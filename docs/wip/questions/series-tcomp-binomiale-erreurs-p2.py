"""Ajoute les erreurs prévues à 18 modèles publiés de la partie « Loi binomiale » (Terminale maths complémentaires).

Chantier series-tcomp-binomiale, partie 2 sur 3 (les parties 1 et 3 écrivent d'autres modèles dans le même dossier).
Phase 0 validée par David. Source : l'instantané de prod `scripts/questions/tcomp-series-binomiale-publies/` ;
sortie : `scripts/questions/tcomp-series-binomiale-erreurs/`.

Seuls changent : `expectedErrors` des cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message), ajoutées à la fin. Rien d'autre.

Les valeurs lues dans les tables de probabilités cumulées sont recopiées des énoncés (nombres littéraux dans des
`{{if:…}}`). Messages sans formule, pour qu'ils ne soient pas réécrits à la résolution.

Usage : python3 docs/wip/questions/series-tcomp-binomiale-erreurs-p2.py
"""
import copy
import json
import os
from fractions import Fraction
from math import comb

SOURCE = 'scripts/questions/tcomp-series-binomiale-publies'
SORTIE = 'scripts/questions/tcomp-series-binomiale-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def S(vi, variables, answers, message):
    return (vi, variables, answers, message)


def fr(x):
    """Fraction → réponse LaTeX (entier ou \\frac)."""
    x = Fraction(x)
    if x.denominator == 1:
        return str(x.numerator)
    s = '-' if x < 0 else ''
    return f'{s}\\frac{{{abs(x.numerator)}}}{{{x.denominator}}}'


def dec(x):
    """Décimal (str ou nombre) → réponse à virgule."""
    return str(x).replace('.', ',')


def table_if(var, valeurs):
    """{{if:var==k1|v1|{{if:var==k2|v2|…|vN}}}} à partir d'un dict ordonné {k: v}."""
    items = list(valeurs.items())
    s = str(items[-1][1])
    for k, v in reversed(items[:-1]):
        s = f'{{{{if:{var}=={k}|{v}|{s}}}}}'
    return s


def r4(x):
    return f'{round(x, 4):.4f}'.rstrip('0').rstrip('.')


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

# Coefficients binomiaux, triangle de Pascal
M_NK = ('Tu as multiplié le nombre d\'épreuves par le nombre de succès : compte plutôt les chemins, un à un'
        ' ou avec le triangle de Pascal.')
M_2N = 'Tu as compté tous les chemins de l\'arbre : garde seulement ceux qui ont le bon nombre de succès.'
M_UN_CHEMIN = 'Tu n\'as compté qu\'un chemin : les succès peuvent arriver à des épreuves différentes.'
M_K0_NUL = 'Tu as confondu « aucun succès » et « aucun chemin » : compte les chemins sans aucun succès.'
M_K0_N = 'Tu as compté les chemins à un seul succès : ici, on n\'en veut aucun.'
M_K1_UN = 'Tu n\'as compté qu\'un chemin : le succès peut arriver à n\'importe laquelle des épreuves.'
M_KN_N = 'Tu as compté les chemins à un seul succès : ici, toutes les épreuves sont des succès.'
M_KN_NUL = ('Tu as confondu « que des succès » et « aucun chemin » : compte les chemins où toutes les épreuves'
            ' sont des succès.')
M_SYM_INDICE = 'Tu as recopié le nombre du bas : on demande un nombre de chemins.'
M_SYM_COMPL = ('Tu as compté les autres chemins : choisir les places des échecs revient à choisir celles'
               ' des succès.')
M_COL_GAUCHE = 'Tu as lu la case de gauche : la première colonne est celle où k vaut 0.'
M_LIGNE_HAUT = 'Tu as lu la ligne du dessus : la première ligne est celle où n vaut 0.'
M_COL_DROITE = 'Tu as lu la case de droite : repère bien la colonne demandée.'
M_LIGNE_TOT = 'Tu t\'es arrêté une ligne trop tôt : la ligne 0 ne contient que 1, compte à partir d\'elle.'
M_LIGNE_LOIN = 'Tu es allé une ligne trop loin : la ligne 0 ne contient que 1, compte à partir d\'elle.'
M_CASE_GAUCHE = 'Tu as pris la case de gauche : dans chaque ligne, la première case correspond à k = 0.'
M_PASCAL_PRODUIT = 'Tu as multiplié les deux coefficients : la relation de Pascal les additionne.'
M_PASCAL_DIFF = 'Tu as soustrait les deux coefficients : la relation de Pascal les additionne.'
M_PASCAL_RECOPIE = 'Tu as recopié un coefficient de la ligne du dessus : celui demandé est sur la ligne suivante.'
M_PASCAL_LIGNE = 'Tu as lu la ligne donnée : le coefficient demandé est sur la ligne suivante.'
M_PASCAL_PRODUIT_V = 'Tu as multiplié deux coefficients voisins : la relation de Pascal les additionne.'
M_PASCAL_DECALE = ('Tu t\'es décalé d\'une colonne : additionne le coefficient de la même colonne et celui de la'
                   ' colonne précédente.')
M_PY_INDICE = 'En Python, les indices d\'une liste commencent à 0 : tu as pris l\'élément d\'avant.'
M_PY_LIGNE_TOT = ('La boucle construit une nouvelle ligne à chaque tour : tu t\'es arrêté une ligne trop tôt.')
M_PY_LIGNE_LOIN = 'La liste de départ est déjà la ligne 0 : tu es allé une ligne trop loin.'

# Ce que compte X
M_NB_VALEURS = 'Tu as donné le nombre de valeurs : on demande la plus grande.'
M_MAX_TOT = 'Tu t\'es arrêté trop tôt : toutes les pièces prélevées peuvent être défectueuses.'
M_BERNOULLI_MAX = ('Tu as confondu avec une loi de Bernoulli : X compte les pièces défectueuses parmi toutes'
                   ' celles prélevées.')
M_OUBLI_ZERO = 'Tu as oublié la valeur 0 : il peut n\'y avoir aucune pièce défectueuse.'
M_BERNOULLI_NB = 'Tu as confondu avec une loi de Bernoulli : X ne prend pas que deux valeurs.'

# Paramètres n et p
M_N_FACES = 'Tu as donné le nombre de faces du dé : n compte les répétitions de l\'expérience.'
M_N_FAVORABLES = 'Tu as donné le nombre de faces favorables : n compte les répétitions de l\'expérience.'
M_P_UNE_FACE = 'Tu n\'as compté qu\'une face : plusieurs faces donnent un résultat favorable.'
M_P_ECHEC = 'Tu as calculé la probabilité de l\'échec : p est celle du succès.'
M_P_LANCERS = 'Tu as divisé par le nombre de lancers : p se calcule sur un seul lancer.'
M_N_BOULES = 'Tu as donné le nombre de boules : n compte les tirages.'
M_N_ROUGES = 'Tu as donné le nombre de boules rouges : n compte les tirages.'
M_P_BLANCHES = 'Tu as divisé par le nombre de boules blanches : divise par le nombre total de boules.'
M_P_BLANCHE = 'Tu as calculé la probabilité de tirer une boule blanche : le succès, c\'est une boule rouge.'
M_P_TIRAGES = 'Tu as divisé par le nombre de tirages : p se calcule sur un seul tirage.'
M_N_PROPOSEES = 'Tu as donné le nombre de réponses proposées : n compte les questions.'
M_N_TOUTES = 'Tu as compté toutes les réponses proposées : n compte les questions.'
M_P_FAUX = 'Tu as calculé la probabilité de se tromper : le succès, c\'est une bonne réponse.'
M_P_QUESTIONS = 'Tu as divisé par le nombre de questions : p se calcule sur une seule question.'
M_P_DEMI = 'Juste et faux ne sont pas équiprobables : compte les réponses proposées.'
M_N_POURCENT = 'Tu as donné le pourcentage de pièces défectueuses : n compte les pièces prélevées.'
M_N_MOYEN = 'Tu as calculé le nombre moyen de pièces conformes : n compte les pièces prélevées.'
M_P_DEFECT = 'Tu as donné la proportion de pièces défectueuses : X compte les pièces conformes.'
M_P_POURCENT = 'Tu as donné un pourcentage : une probabilité est comprise entre 0 et 1.'
M_P_MOYEN = 'Tu as calculé le nombre moyen de pièces conformes : p est la probabilité pour une seule pièce.'

# P(X = k) à la main
M_SANS_COEF = 'Tu as oublié le coefficient binomial : plusieurs chemins mènent à ce nombre de succès.'
M_EXPOSANTS = 'Tu as échangé les exposants : la probabilité du succès est élevée au nombre de succès.'
M_SANS_ECHECS = 'Tu as oublié les échecs : chaque chemin compte aussi les épreuves ratées.'
M_JAMAIS_PN = 'Tu as calculé la probabilité de toujours atteindre la cible : on veut qu\'il la manque à chaque tir.'
M_JAMAIS_CONTRAIRE = 'Tu as calculé la probabilité de l\'évènement contraire : relis l\'évènement demandé.'
M_UN_TIR = 'Tu as calculé pour un seul tir : il en fait plusieurs, indépendants.'
M_AU_MOINS_JAMAIS = ('Tu as calculé la probabilité qu\'il n\'atteigne jamais la cible : passe à l\'évènement'
                     ' contraire.')
M_AU_MOINS_PN = ('Tu as retiré la probabilité de toujours atteindre la cible : le contraire de « au moins une'
                 ' fois », c\'est « jamais ».')
M_AU_MOINS_SOMME = ('Tu as additionné les probabilités des tirs : atteindre la cible au premier tir et au'
                    ' deuxième ne sont pas des évènements incompatibles.')

# Tables cumulées
M_CUMULEE = 'Tu as lu la probabilité cumulée : on demande la probabilité d\'une seule valeur.'
M_CUMULEE_HAUT = 'Tu as lu la probabilité cumulée de la ligne du dessus : on demande celle d\'une seule valeur.'
M_CUMULEE_SOMME = ('Tu as additionné deux probabilités cumulées : c\'est leur différence qui isole une seule'
                   ' valeur.')
M_INTER_BORNE = 'Tu as retiré aussi la borne de gauche : elle fait partie de l\'intervalle.'
M_INTER_SEULE = 'Tu as lu une seule probabilité cumulée : elle compte aussi les valeurs à gauche de l\'intervalle.'
M_INTER_SOMME = 'Tu as additionné deux probabilités cumulées : il faut retirer les valeurs à gauche de l\'intervalle.'
M_SUP_CUMULEE = ('Tu as lu la probabilité cumulée : elle compte les valeurs inférieures ou égales, pas les'
                 ' valeurs supérieures.')
M_SUP_LARGE = 'Tu as compté la valeur elle-même : l\'inégalité est stricte.'
M_SUP_TROP = 'Tu as retiré une valeur de trop : seules les valeurs inférieures ou égales sont à retirer.'
M_SEUIL_AVANT = 'Pour cette valeur, la probabilité cumulée n\'atteint pas encore le seuil.'
M_SEUIL_AVANT_STRICT = 'Pour cette valeur, la probabilité cumulée ne dépasse pas encore le seuil.'
M_SEUIL_APRES = 'Tu es allé un rang trop loin : on cherche le plus petit entier qui convient.'
M_SEUIL_PROBA = 'Tu as donné une probabilité : on demande un entier.'
M_PY_AVANT = 'Pour cette valeur, la boucle continue encore : la probabilité de dépasser k est trop grande.'
M_PY_APRES = 'La boucle s\'arrête dès que sa condition devient fausse : tu es allé un tour trop loin.'
M_PY_PROBA = 'La fonction renvoie la valeur de k, pas une probabilité.'

# Espérance, variance, écart type
M_E_VARIANCE = 'Tu as calculé la variance : relis la formule de l\'espérance.'
M_E_ECHEC = 'Tu as utilisé la probabilité de l\'échec : l\'espérance compte les succès.'
M_E_MAUVAISES = 'Tu as compté les mauvaises réponses : on cherche les bonnes.'
M_E_UNE = 'Tu as donné la probabilité pour une seule question : il y en a plusieurs.'
M_V_ESPERANCE = 'Tu as calculé l\'espérance : la variance tient compte aussi de la probabilité de l\'échec.'
M_V_UNE = 'Tu as oublié le nombre d\'épreuves : c\'est la variance d\'une seule épreuve.'
M_V_ECART = 'Tu as calculé l\'écart type : la variance ne prend pas de racine carrée.'
M_S_VARIANCE = 'Tu as calculé la variance : l\'écart type est sa racine carrée.'
M_S_ESPERANCE = 'Tu as calculé l\'espérance : relis la formule de l\'écart type.'
M_S_SANS_ECHEC = 'Tu as oublié la probabilité de l\'échec sous la racine.'

# Diagramme en bâtons, Galton
M_BATON_GAUCHE = 'Tu as pris le bâton voisin, à gauche : compare bien sa hauteur à celle du plus haut.'
M_BATON_DROITE = 'Tu as pris le bâton voisin, à droite : compare bien sa hauteur à celle du plus haut.'
M_BATON_ECHEC = 'Tu as raisonné avec la probabilité de l\'échec : regarde le bâton le plus haut.'
M_GALTON_EQUI = 'Les cases ne sont pas équiprobables : plusieurs chemins mènent à certaines cases.'
M_GALTON_UN = 'Tu n\'as compté qu\'un chemin : plusieurs chemins mènent à cette case.'
M_GALTON_DROITE = 'Tu n\'as compté que les rebonds à droite : chaque rangée compte, à droite comme à gauche.'

# ---------------------------------------------------------------------------------------------
# Tables des énoncés
# ---------------------------------------------------------------------------------------------

T_7A58 = {8: 0.0539, 9: 0.1148, 10: 0.2122, 11: 0.345, 12: 0.5, 13: 0.655, 14: 0.7878, 15: 0.8852, 16: 0.9461}
T_F0C8 = {2: 0.0355, 3: 0.1071, 4: 0.2375, 5: 0.4164, 6: 0.608, 7: 0.7723, 8: 0.8867, 9: 0.952, 10: 0.9829}

# P(a ⩽ X ⩽ b) : F(b) − F(a), une ligne de trop retirée (fb est une variable du modèle)
INTER_BORNE = table_if('a', {a: f'{{{{eval:fb-{T_7A58[a]};d}}}}' for a in range(9, 13)})
# P(X > k) : 1 − F(k − 1) et 1 − F(k + 1)
SUP_LARGE = table_if('k', {k: r4(1 - T_F0C8[k - 1]) for k in range(3, 10)})
SUP_TROP = table_if('k', {k: r4(1 - T_F0C8[k + 1]) for k in range(3, 10)})

# ---------------------------------------------------------------------------------------------
# Erreurs : (variation, case, [erreurs])
# ---------------------------------------------------------------------------------------------

K0 = [E('0', M_K0_NUL, 'Aucun succès pris pour aucun chemin'), E('{{n}}', M_K0_N, 'Confusion avec k = 1')]
K1 = [E('1', M_K1_UN, 'Un seul chemin compté')]
KN = [E('{{n}}', M_KN_N, 'Confusion avec k = 1'), E('0', M_KN_NUL, 'Que des succès pris pour aucun chemin')]

ERREURS = {
    # Coefficients binomiaux : chemins à k succès
    '07ebdcbe': [
        (0, 0, [E('{{eval:n*k}}', M_NK, 'Produit n × k'), E('{{eval:2^n}}', M_2N, 'Tous les chemins (2ⁿ)'),
                E('1', M_UN_CHEMIN, 'Un seul chemin compté')]),
    ],
    # Coefficients binomiaux particuliers
    '4dcbae71': [(0, 0, K0), (0, 1, K1), (0, 2, KN)],
    # Symétrie
    '970dab52': [
        (0, 0, [E('{{eval:n-k}}', M_SYM_INDICE, 'Nombre du bas recopié'),
                E('{{eval:2^n-binom(n,k)}}', M_SYM_COMPL, 'Complément à 2ⁿ')]),
    ],
    # Triangle de Pascal
    '04e65a91': [
        (0, 0, [E('{{eval:binom(n,k-1)}}', M_COL_GAUCHE, 'Colonnes comptées à partir de 1'),
                E('{{eval:binom(n-1,k)}}', M_LIGNE_HAUT, 'Lignes comptées à partir de 1'),
                E('{{eval:binom(n,k+1)}}', M_COL_DROITE, 'Case de droite')]),
        (1, 0, [E('{{eval:binom(n-1,k)}}', M_LIGNE_TOT, 'Une ligne trop tôt'),
                E('{{eval:binom(n+1,k)}}', M_LIGNE_LOIN, 'Une ligne trop loin'),
                E('{{eval:binom(n,k-1)}}', M_CASE_GAUCHE, 'Case de gauche')]),
        (2, 0, [E('{{eval:n-k}}', M_SYM_INDICE, 'Nombre du bas recopié'),
                E('{{eval:2^n-binom(n,k)}}', M_SYM_COMPL, 'Complément à 2ⁿ')]),
        (2, 1, K0),
        (2, 2, K1),
    ],
    # Relation de Pascal
    'ef3c495c': [
        (0, 0, [E('{{eval:A*B}}', M_PASCAL_PRODUIT, 'Produit au lieu de la somme'),
                E('{{eval:B-A}}', M_PASCAL_DIFF, 'Différence au lieu de la somme'),
                E('{{B}}', M_PASCAL_RECOPIE, 'Coefficient de la ligne n recopié')]),
        (1, 0, [E('{{eval:binom(n,k)}}', M_PASCAL_LIGNE, 'Coefficient de la ligne n lu'),
                E('{{eval:binom(n,k)*binom(n,k-1)}}', M_PASCAL_PRODUIT_V, 'Produit au lieu de la somme'),
                E('{{eval:binom(n+1,k+1)}}', M_PASCAL_DECALE, 'Voisins décalés d\'une colonne')]),
    ],
    # Python : ligne du triangle
    '96be181c': [
        (0, 0, [E('{{eval:binom(n,k-1)}}', M_PY_INDICE, 'Indices comptés à partir de 1'),
                E('{{eval:binom(n-1,k)}}', M_PY_LIGNE_TOT, 'Une ligne trop tôt'),
                E('{{eval:binom(n+1,k)}}', M_PY_LIGNE_LOIN, 'Une ligne trop loin')]),
    ],
    # Ce que compte X
    '9fa1b0e9': [
        (3, 0, [E('{{eval:n+1}}', M_NB_VALEURS, 'Nombre de valeurs donné'),
                E('{{eval:n-1}}', M_MAX_TOT, 'Valeurs de 0 à n − 1'),
                E('1', M_BERNOULLI_MAX, 'Confusion avec Bernoulli')]),
        (3, 1, [E('{{n}}', M_OUBLI_ZERO, 'Valeur 0 oubliée'), E('2', M_BERNOULLI_NB, 'Confusion avec Bernoulli')]),
    ],
    # Paramètres n et p
    '4ff9d049': [
        (0, 0, [E('6', M_N_FACES, 'n pris pour le nombre de faces'),
                E('{{m}}', M_N_FAVORABLES, 'n pris pour le nombre de faces favorables')]),
        (0, 1, [E('{{eval:1/6}}', M_P_UNE_FACE, 'Une seule face comptée'),
                E('{{eval:(6-m)/6}}', M_P_ECHEC, 'p et 1 − p confondus'),
                E('{{eval:m/n}}', M_P_LANCERS, 'Divisé par le nombre de lancers')]),
        (1, 0, [E('{{eval:r+b}}', M_N_BOULES, 'n pris pour le nombre de boules'),
                E('{{r}}', M_N_ROUGES, 'n pris pour le nombre de boules rouges')]),
        (1, 1, [E('{{eval:r/b}}', M_P_BLANCHES, 'Rouges / blanches'),
                E('{{eval:b/(r+b)}}', M_P_BLANCHE, 'p et 1 − p confondus'),
                E('{{eval:r/n}}', M_P_TIRAGES, 'Divisé par le nombre de tirages')]),
        (2, 0, [E('{{q}}', M_N_PROPOSEES, 'n pris pour le nombre de réponses proposées'),
                E('{{eval:n*q}}', M_N_TOUTES, 'Toutes les réponses proposées comptées')]),
        (2, 1, [E('{{eval:(q-1)/q}}', M_P_FAUX, 'p et 1 − p confondus'),
                E('{{eval:1/n}}', M_P_QUESTIONS, 'Divisé par le nombre de questions'),
                E('{{eval:1/2}}', M_P_DEMI, 'Une chance sur deux')]),
        (3, 0, [E('{{t}}', M_N_POURCENT, 'n pris pour le pourcentage'),
                E('{{eval:n*(100-t)/100;d}}', M_N_MOYEN, 'Nombre moyen de pièces conformes')]),
        (3, 1, [E('{{eval:t/100;d}}', M_P_DEFECT, 'p et 1 − p confondus'),
                E('{{eval:100-t}}', M_P_POURCENT, 'Pourcentage au lieu d\'une probabilité'),
                E('{{eval:n*(100-t)/100;d}}', M_P_MOYEN, 'Nombre moyen de pièces conformes')]),
    ],
    # P(X = k) à la main
    'a95a9c0d': [
        (0, 0, [E('{{eval:(1/q)^k*(1-1/q)^h}}', M_SANS_COEF, 'Coefficient binomial oublié'),
                E('{{eval:c*(1/q)^h*(1-1/q)^k}}', M_EXPOSANTS, 'Exposants échangés'),
                E('{{eval:c*(1/q)^k}}', M_SANS_ECHECS, 'Facteur des échecs oublié')]),
        (1, 0, [E('{{eval:(t/10)^k*(1-t/10)^(n-k);d}}', M_SANS_COEF, 'Coefficient binomial oublié'),
                E('{{eval:c*(t/10)^(n-k)*(1-t/10)^k;d}}', M_EXPOSANTS, 'Exposants échangés'),
                E('{{eval:c*(t/10)^k;d}}', M_SANS_ECHECS, 'Facteur des échecs oublié')]),
        (2, 0, [E('{{eval:(1/q)^n}}', M_JAMAIS_PN, 'pⁿ au lieu de (1 − p)ⁿ'),
                E('{{eval:1-(1-1/q)^n}}', M_JAMAIS_CONTRAIRE, 'Évènement contraire'),
                E('{{eval:1-1/q}}', M_UN_TIR, 'Un seul tir')]),
        (3, 0, [E('{{eval:(1-1/q)^n}}', M_AU_MOINS_JAMAIS, 'P(X = 0) au lieu de son contraire'),
                E('{{eval:1-(1/q)^n}}', M_AU_MOINS_PN, '1 − pⁿ'),
                E('{{eval:n/q}}', M_AU_MOINS_SOMME, 'Probabilités des tirs additionnées')]),
    ],
    # P(X = k) avec une table
    '4943ca05': [
        (0, 0, [E('{{f}}', M_CUMULEE, 'P(X ⩽ k) lu'), E('{{g}}', M_CUMULEE_HAUT, 'P(X ⩽ k − 1) lu'),
                E('{{eval:f+g;d}}', M_CUMULEE_SOMME, 'Somme au lieu de la différence')]),
    ],
    # P(a ⩽ X ⩽ b) avec une table
    '7a58b19e': [
        (0, 0, [E(INTER_BORNE, M_INTER_BORNE, 'F(b) − F(a) : rang décalé'), E('{{fb}}', M_INTER_SEULE, 'F(b) seul'),
                E('{{eval:fb+fa;d}}', M_INTER_SOMME, 'Somme au lieu de la différence')]),
    ],
    # P(X > k) avec une table
    'f0c8c1fc': [
        (0, 0, [E('{{f}}', M_SUP_CUMULEE, 'P(X ⩽ k) lu'), E(SUP_LARGE, M_SUP_LARGE, '1 − P(X ⩽ k − 1) : rang décalé'),
                E(SUP_TROP, M_SUP_TROP, '1 − P(X ⩽ k + 1) : rang décalé')]),
    ],
    # Seuil et intervalle
    '6c80b4ec': [
        (0, 0, [E('{{eval:r-1}}', M_SEUIL_AVANT, 'Rang juste avant le seuil'),
                E('{{eval:r+1}}', M_SEUIL_APRES, 'Un rang trop loin'), E('{{fr}}', M_SEUIL_PROBA, 'Probabilité donnée')]),
        (1, 0, [E('{{eval:ra-1}}', M_SEUIL_AVANT_STRICT, 'Rang juste avant le seuil'),
                E('{{eval:ra+1}}', M_SEUIL_APRES, 'Un rang trop loin'),
                E('{{if:j==1|0.0433|0.0962}}', M_SEUIL_PROBA, 'Probabilité donnée')]),
        (1, 1, [E('{{eval:rb-1}}', M_SEUIL_AVANT, 'Rang juste avant le seuil'),
                E('{{eval:rb+1}}', M_SEUIL_APRES, 'Un rang trop loin'),
                E('{{if:j==1|0.9884|0.9738}}', M_SEUIL_PROBA, 'Probabilité donnée')]),
    ],
    # Surréservation en Python
    '88d644e6': [
        (0, 0, [E('{{eval:r-1}}', M_PY_AVANT, 'Dernier k qui ne convient pas'),
                E('{{eval:r+1}}', M_PY_APRES, 'Un tour trop loin'), E('{{fr}}', M_PY_PROBA, 'Probabilité donnée')]),
    ],
    # Espérance
    'dbee4649': [
        (0, 0, [E('{{eval:n*t*(100-t)/10000}}', M_E_VARIANCE, 'Variance au lieu de l\'espérance'),
                E('{{eval:n*(100-t)/100}}', M_E_ECHEC, 'n(1 − p)')]),
        (1, 0, [E('{{eval:n*(q-1)/q}}', M_E_MAUVAISES, 'n(1 − p)'),
                E('{{eval:n*(q-1)/q^2}}', M_E_VARIANCE, 'Variance au lieu de l\'espérance'),
                E('{{eval:1/q}}', M_E_UNE, 'p seul')]),
    ],
    # Variance et écart type
    '38001c3f': [
        (0, 0, [E('{{eval:n*t/10}}', M_V_ESPERANCE, 'np au lieu de np(1 − p)'),
                E('{{eval:t*(10-t)/100}}', M_V_UNE, 'p(1 − p) sans n'),
                E('\\sqrt{ {{eval:n*t*(10-t)/100}} }', M_V_ECART, 'Écart type au lieu de la variance')]),
        (1, 0, [E('{{eval:s^2}}', M_S_VARIANCE, 'Variance au lieu de l\'écart type'),
                E('{{eval:n*pp;d}}', M_S_ESPERANCE, 'np au lieu de l\'écart type'),
                E('\\sqrt{ {{eval:n*pp;d}} }', M_S_SANS_ECHEC, 'Racine de np')]),
    ],
    # Diagramme en bâtons
    'bacd052e': [
        (0, 0, [E('{{eval:m-1}}', M_BATON_GAUCHE, 'Bâton voisin à gauche'),
                E('{{eval:m+1}}', M_BATON_DROITE, 'Bâton voisin à droite'),
                E('{{eval:10-m}}', M_BATON_ECHEC, 'p et 1 − p confondus')]),
    ],
    # Galton
    'a29488bc': [
        (2, 0, [E('{{eval:1/(n+1)}}', M_GALTON_EQUI, 'Cases équiprobables'),
                E('{{eval:1/2^n}}', M_GALTON_UN, 'Coefficient binomial oublié'),
                E('{{eval:1/2^k}}', M_GALTON_DROITE, 'Rebonds à gauche oubliés')]),
    ],
}

# ---------------------------------------------------------------------------------------------
# Specs : une par erreur, variables fixées, réponses concrètes
# ---------------------------------------------------------------------------------------------

V_04_0 = {'n': 7, 'k': 2}          # C(7,2) = 21
V_04_1 = {'n': 10, 'k': 3}         # C(10,3) = 120
V_04_2 = {'n': 7, 'k': 2, 'c': 21}
V_EF_0 = {'n': 10, 'k': 2}         # A = 45, B = 120
V_EF_1 = {'n': 6, 'k': 2}          # C(7,2) = 21
V_96 = {'n': 7, 'k': 3}            # C(7,3) = 35
V_9F = {'n': 8, 'p': '0.05'}
V_4F0 = {'n': 10, 'm': 2}
V_4F1 = {'r': 3, 'b': 5, 'n': 10}
V_4F2 = {'n': 10, 'q': 4}
V_4F3 = {'n': 20, 't': 5}
V_A9_0 = {'n': 5, 'q': 3, 'k': 2, 'c': 10, 'h': 3}  # 80/243
V_A9_1 = {'n': 3, 't': 3, 'k': 1, 'c': 3}           # 0,441
V_A9_2 = {'n': 3, 'q': 4}
V_49 = {'k': 12, 'f': '0.5785', 'g': '0.4311', 'r': '0.1474'}
V_7A = {'a': 11, 'b': 15, 'fb': '0.8852', 'fa': '0.2122', 'r': '0.673'}
V_F0 = {'k': 5, 'f': '0.4164', 'r': '0.5836'}
V_6C0 = {'j': 2, 's': '0.95', 'r': 15, 'fr': '0.9692', 'fq': '0.9393'}
V_6C1 = {'j': 1, 'h': '0.025', 'g': '0.975', 'c': '0.95', 'ra': 5, 'rb': 16}
V_88 = {'j': 3, 'r': 76, 'fq': '0{,}9120', 'fr': '0{,}9647'}
V_DB0 = {'n': 50, 't': 30}
V_DB1 = {'n': 20, 'q': 4}
V_38_0 = {'n': 50, 't': 2}
V_38_1 = {'w': 6, 'n': 100, 'pp': '0.2', 'p': '0.2', 's': 4}
V_BA = {'p': '0.3', 'm': 3}
V_A2 = {'n': 4, 'k': 2, 'c': 6, 'd': 16, 'r': '3/8'}

SPECS = {
    '07ebdcbe': [
        S(0, {'n': 4, 'k': 2}, ['8'], M_NK), S(0, {'n': 4, 'k': 2}, ['16'], M_2N),
        S(0, {'n': 4, 'k': 2}, ['1'], M_UN_CHEMIN),
    ],
    '4dcbae71': [
        S(0, {'n': 12}, ['0', '12', '1'], M_K0_NUL), S(0, {'n': 12}, ['12', '12', '1'], M_K0_N),
        S(0, {'n': 12}, ['1', '1', '1'], M_K1_UN),
        S(0, {'n': 12}, ['1', '12', '12'], M_KN_N), S(0, {'n': 12}, ['1', '12', '0'], M_KN_NUL),
    ],
    '970dab52': [
        S(0, {'n': 12, 'k': 3}, ['9'], M_SYM_INDICE), S(0, {'n': 12, 'k': 3}, ['3876'], M_SYM_COMPL),
    ],
    '04e65a91': [
        S(0, V_04_0, [str(comb(7, 1))], M_COL_GAUCHE), S(0, V_04_0, [str(comb(6, 2))], M_LIGNE_HAUT),
        S(0, V_04_0, [str(comb(7, 3))], M_COL_DROITE),
        S(1, V_04_1, [str(comb(9, 3))], M_LIGNE_TOT), S(1, V_04_1, [str(comb(11, 3))], M_LIGNE_LOIN),
        S(1, V_04_1, [str(comb(10, 2))], M_CASE_GAUCHE),
        S(2, V_04_2, ['5', '1', '7'], M_SYM_INDICE), S(2, V_04_2, [str(2 ** 7 - 21), '1', '7'], M_SYM_COMPL),
        S(2, V_04_2, ['21', '0', '7'], M_K0_NUL), S(2, V_04_2, ['21', '7', '7'], M_K0_N),
        S(2, V_04_2, ['21', '1', '1'], M_K1_UN),
    ],
    'ef3c495c': [
        S(0, V_EF_0, ['5400'], M_PASCAL_PRODUIT), S(0, V_EF_0, ['75'], M_PASCAL_DIFF),
        S(0, V_EF_0, ['120'], M_PASCAL_RECOPIE),
        S(1, V_EF_1, [str(comb(6, 2))], M_PASCAL_LIGNE), S(1, V_EF_1, [str(comb(6, 2) * comb(6, 1))], M_PASCAL_PRODUIT_V),
        S(1, V_EF_1, [str(comb(7, 3))], M_PASCAL_DECALE),
    ],
    '96be181c': [
        S(0, V_96, [str(comb(7, 2))], M_PY_INDICE), S(0, V_96, [str(comb(6, 3))], M_PY_LIGNE_TOT),
        S(0, V_96, [str(comb(8, 3))], M_PY_LIGNE_LOIN),
    ],
    '9fa1b0e9': [
        S(3, V_9F, ['9', '9'], M_NB_VALEURS), S(3, V_9F, ['7', '9'], M_MAX_TOT), S(3, V_9F, ['1', '9'], M_BERNOULLI_MAX),
        S(3, V_9F, ['8', '8'], M_OUBLI_ZERO), S(3, V_9F, ['8', '2'], M_BERNOULLI_NB),
    ],
    '4ff9d049': [
        S(0, V_4F0, ['6', '\\frac{1}{3}'], M_N_FACES), S(0, V_4F0, ['2', '\\frac{1}{3}'], M_N_FAVORABLES),
        S(0, V_4F0, ['10', '\\frac{1}{6}'], M_P_UNE_FACE), S(0, V_4F0, ['10', '\\frac{2}{3}'], M_P_ECHEC),
        S(0, V_4F0, ['10', '\\frac{1}{5}'], M_P_LANCERS),
        S(1, V_4F1, ['8', '\\frac{3}{8}'], M_N_BOULES), S(1, V_4F1, ['3', '\\frac{3}{8}'], M_N_ROUGES),
        S(1, V_4F1, ['10', '\\frac{3}{5}'], M_P_BLANCHES), S(1, V_4F1, ['10', '\\frac{5}{8}'], M_P_BLANCHE),
        S(1, V_4F1, ['10', '\\frac{3}{10}'], M_P_TIRAGES),
        S(2, V_4F2, ['4', '\\frac{1}{4}'], M_N_PROPOSEES), S(2, V_4F2, ['40', '\\frac{1}{4}'], M_N_TOUTES),
        S(2, V_4F2, ['10', '\\frac{3}{4}'], M_P_FAUX), S(2, V_4F2, ['10', '\\frac{1}{10}'], M_P_QUESTIONS),
        S(2, V_4F2, ['10', '\\frac{1}{2}'], M_P_DEMI),
        S(3, V_4F3, ['5', '0,95'], M_N_POURCENT), S(3, V_4F3, ['19', '0,95'], M_N_MOYEN),
        S(3, V_4F3, ['20', '0,05'], M_P_DEFECT), S(3, V_4F3, ['20', '95'], M_P_POURCENT),
        S(3, V_4F3, ['20', '19'], M_P_MOYEN),
    ],
    'a95a9c0d': [
        S(0, V_A9_0, [fr(Fraction(1, 3) ** 2 * Fraction(2, 3) ** 3)], M_SANS_COEF),
        S(0, V_A9_0, [fr(10 * Fraction(1, 3) ** 3 * Fraction(2, 3) ** 2)], M_EXPOSANTS),
        S(0, V_A9_0, [fr(10 * Fraction(1, 3) ** 2)], M_SANS_ECHECS),
        S(1, V_A9_1, ['0,147'], M_SANS_COEF), S(1, V_A9_1, ['0,189'], M_EXPOSANTS),
        S(1, V_A9_1, ['0,9'], M_SANS_ECHECS),
        S(2, V_A9_2, ['\\frac{1}{64}'], M_JAMAIS_PN), S(2, V_A9_2, ['\\frac{37}{64}'], M_JAMAIS_CONTRAIRE),
        S(2, V_A9_2, ['\\frac{3}{4}'], M_UN_TIR),
        S(3, V_A9_2, ['\\frac{27}{64}'], M_AU_MOINS_JAMAIS), S(3, V_A9_2, ['\\frac{63}{64}'], M_AU_MOINS_PN),
        S(3, V_A9_2, ['\\frac{3}{4}'], M_AU_MOINS_SOMME),
    ],
    '4943ca05': [
        S(0, V_49, ['0,5785'], M_CUMULEE), S(0, V_49, ['0,4311'], M_CUMULEE_HAUT),
        S(0, V_49, ['1,0096'], M_CUMULEE_SOMME),
    ],
    '7a58b19e': [
        S(0, V_7A, ['0,5402'], M_INTER_BORNE), S(0, V_7A, ['0,8852'], M_INTER_SEULE),
        S(0, V_7A, ['1,0974'], M_INTER_SOMME),
    ],
    'f0c8c1fc': [
        S(0, V_F0, ['0,4164'], M_SUP_CUMULEE), S(0, V_F0, ['0,7625'], M_SUP_LARGE), S(0, V_F0, ['0,392'], M_SUP_TROP),
    ],
    '6c80b4ec': [
        S(0, V_6C0, ['14'], M_SEUIL_AVANT), S(0, V_6C0, ['16'], M_SEUIL_APRES), S(0, V_6C0, ['0,9692'], M_SEUIL_PROBA),
        S(1, V_6C1, ['4', '16'], M_SEUIL_AVANT_STRICT), S(1, V_6C1, ['6', '16'], M_SEUIL_APRES),
        S(1, V_6C1, ['0,0433', '16'], M_SEUIL_PROBA),
        S(1, V_6C1, ['5', '15'], M_SEUIL_AVANT), S(1, V_6C1, ['5', '17'], M_SEUIL_APRES),
        S(1, V_6C1, ['5', '0,9884'], M_SEUIL_PROBA),
    ],
    '88d644e6': [
        S(0, V_88, ['75'], M_PY_AVANT), S(0, V_88, ['77'], M_PY_APRES), S(0, V_88, ['0,9647'], M_PY_PROBA),
    ],
    'dbee4649': [
        S(0, V_DB0, ['10,5'], M_E_VARIANCE), S(0, V_DB0, ['35'], M_E_ECHEC),
        S(1, V_DB1, ['15'], M_E_MAUVAISES), S(1, V_DB1, ['3,75'], M_E_VARIANCE), S(1, V_DB1, ['0,25'], M_E_UNE),
    ],
    '38001c3f': [
        S(0, V_38_0, ['10'], M_V_ESPERANCE), S(0, V_38_0, ['0,16'], M_V_UNE), S(0, V_38_0, ['\\sqrt{8}'], M_V_ECART),
        S(1, V_38_1, ['16'], M_S_VARIANCE), S(1, V_38_1, ['20'], M_S_ESPERANCE),
        S(1, V_38_1, ['\\sqrt{20}'], M_S_SANS_ECHEC),
    ],
    'bacd052e': [
        S(0, V_BA, ['2'], M_BATON_GAUCHE), S(0, V_BA, ['4'], M_BATON_DROITE), S(0, V_BA, ['7'], M_BATON_ECHEC),
    ],
    'a29488bc': [
        S(2, V_A2, ['\\frac{1}{5}'], M_GALTON_EQUI), S(2, V_A2, ['\\frac{1}{16}'], M_GALTON_UN),
        S(2, V_A2, ['\\frac{1}{4}'], M_GALTON_DROITE),
    ],
}


def spec_json(id8, vi, variables, answers, message):
    return {'description': 'Erreur prévue : ' + message, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()}, 'answers': answers,
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


assert set(ERREURS) == set(SPECS)
os.makedirs(SORTIE, exist_ok=True)
for id8, cases in ERREURS.items():
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        m = json.load(f)
    m = copy.deepcopy(m)
    for vi, ci, erreurs in cases:
        blank = m['variations'][vi]['blanks'][ci]
        assert not blank.get('expectedErrors'), f'{id8} v{vi + 1} case {ci + 1} a déjà des erreurs prévues'
        blank['expectedErrors'] = copy.deepcopy(erreurs)
    m['testSpecs'] = m.get('testSpecs', []) + [spec_json(id8, *s) for s in SPECS[id8]]
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles écrits dans', SORTIE)
