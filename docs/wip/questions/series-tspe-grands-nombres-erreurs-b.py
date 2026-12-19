"""Erreurs prévues de 10 modèles publiés repris dans les séries du chapitre « Concentration, loi des grands nombres »
(Tle spé), partie 2 : Bienaymé-Tchebychev, inégalité de concentration, Python, marche aléatoire, estimation.

Chantier series-tspe-grands-nombres. Phase 0 validée par David : trois vraies erreurs d'élèves par case d'écriture
signalée par `question:specs` (« aucune erreur prévue »), jusqu'à cinq, avec un message court qui explique l'erreur.
Source : l'instantané de prod `scripts/questions/tspe-series-grands-nombres-publies/` (jamais modifié) ; sortie :
`scripts/questions/tspe-series-grands-nombres-erreurs/` (la partie 1 y écrit d'autres modèles, ids disjoints).
Modèle suivi : `series-tspe-integrales-erreurs.py`.

Seuls changent : `expectedErrors` des cases visées (ajout) et `testSpecs` (une spec `incorrect` par erreur, avec son
message, ajoutée à la fin). Le script le vérifie à la fin (comparaison source / sortie, clé par clé).

Cases laissées sans erreur : les cases choix (`choix`) des variations Python et des questions de cours ne sont pas
signalées et ne prennent pas d'erreur prévue.

Messages en mots, sans formule ni nombre tiré, pour qu'ils ne soient pas réécrits par le juge.
Chaque erreur est vérifiée sur TOUS les tirages (énumération des variables tirées, conditions comprises) en fractions
exactes : elle n'égale ni la bonne réponse ni une autre erreur active de la case. Une erreur qui coïnciderait sur
quelques tirages est gardée par `{{if:cond|erreur|repli}}` : le repli est une erreur écrite AVANT elle, active sur ce
tirage (doublon inerte). Une case à réponse expression (7f9366af v0, case 2 : « n ») est comparée en plusieurs points.

Usage : python3 docs/wip/questions/series-tspe-grands-nombres-erreurs-b.py
"""
import copy
import itertools
import json
import math
import os
from fractions import Fraction as F

SOURCE = 'scripts/questions/tspe-series-grands-nombres-publies'
SORTIE = 'scripts/questions/tspe-series-grands-nombres-erreurs'

# Points où l'on compare une réponse expression de n (7f9366af v0, case 2) ; une réponse nombre ignore x
POINTS = (F(3, 10), F(7, 10), F(11, 10), F(49, 20))


def E(answer, message, label, valeur, garde=None):
    """Erreur prévue : écriture du modèle, message, étiquette, valeur exacte (v, x) pour le balayage.
    `garde` facultative : (écriture de la condition, fonction Python de v, rang d'une erreur écrite AVANT)."""
    return {'answer': answer, 'message': message, 'label': label, 'valeur': valeur, 'garde': garde}


def plage(expr):
    """Valeurs d'une variable du modèle : `a..b` ou `a|b|c`."""
    if '|' in expr:
        return [int(t) for t in expr.split('|')]
    a, b = (int(t) for t in expr.split('..'))
    return list(range(a, b + 1))


def ceil_f(x):
    return -math.floor(-x)


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

# 0943e867 : Bienaymé-Tchebychev
M_BT_DELTA = "L'inégalité divise la variance par le carré de l'écart, pas par l'écart lui-même."
M_BT_INVERSE = ("Fraction à l'envers : on divise la variance par le carré de l'écart. Un majorant de probabilité "
                "plus grand que 1 n'apprend rien.")
M_BT_CONTRAIRE_MAJ = ("Ce nombre minore la probabilité que X reste proche de son espérance. Ici, on majore "
                      "directement la probabilité de l'écart, sans passer par le contraire.")
M_BT_CONTRAIRE_OUBLI = ("Ce nombre majore la probabilité de l'écart. L'événement demandé est son contraire : "
                        "retranche ce majorant à 1.")
M_BT_INVERSE_MIN = ("Fraction à l'envers : on divise la variance par le carré de l'écart, puis on retranche le "
                    "résultat à 1.")
M_BT_LARGEUR = "L'écart à l'espérance est la moitié de la largeur de l'intervalle, pas sa largeur entière."
M_BT_SIGMA = "L'inégalité utilise la variance, qui est le carré de l'écart type : élève l'écart type au carré."
M_BT_SIGMA_DELTA = "Le carré de l'écart type, la variance, se divise par le carré de l'écart, pas par l'écart lui-même."

# 95f73515 : inégalité de concentration
M_C_DELTA = ("L'inégalité de concentration divise la variance par n fois le carré de l'écart : tu as oublié "
             "d'élever l'écart au carré.")
M_C_N = ("Pour la moyenne d'un échantillon, la variance est aussi divisée par la taille de l'échantillon : tu as "
         "oublié de diviser par n.")
M_C_MULT = ("Tu as multiplié par le carré de l'écart au lieu de diviser : le majorant est la variance divisée par n "
            "fois le carré de l'écart.")

# 91db0034 : taille d'échantillon
M_N_DELTA = ("Tu as oublié d'élever l'écart au carré : n doit dépasser la variance divisée par le produit du risque et "
             "du carré de l'écart.")
M_N_DEFAUT = ("Tu as arrondi par défaut : n doit être supérieur ou égal au quotient, on prend donc l'entier juste "
              "au-dessus.")
M_N_NUM = ("Le carré de l'écart va au dénominateur, avec le risque : n doit dépasser la variance divisée par le "
           "produit du risque et du carré de l'écart.")
M_N_P = "La variance d'une loi de Bernoulli est p fois 1 moins p, pas p seul."
M_N_QUART = ("Ici, p est connu : utilise la variance de la loi de Bernoulli, pas son majorant un quart, qui donne un "
             "n suffisant mais pas le plus petit.")

# daa7f4e5 : P_ecart avec la table
M_PY_UNE_QUEUE = ("Tu n'as gardé qu'un côté : la valeur absolue compte aussi les valeurs de k au-dessus de "
                  "l'espérance.")
M_PY_BORNE_HAUTE = ("Pour les grandes valeurs, la probabilité que S soit supérieur ou égal à un entier vaut 1 moins "
                    "la probabilité que S soit inférieur ou égal à l'entier précédent : tu as lu la mauvaise colonne.")
M_PY_LARGE = ("Tu as pris une valeur de trop de chaque côté : la fonction ne garde que les k dont l'écart à "
              "l'espérance dépasse strictement la racine carrée de n.")

# d01b1293 : borne(n, p)
M_B_SANS_DIV = "Tu as donné la variance V : la fonction la divise ensuite par delta au carré, qui vaut n."
M_B_DELTA = "La fonction divise par delta au carré, pas par delta : delta au carré vaut n."
M_B_P = "La variance d'une loi binomiale est n fois p fois 1 moins p : tu as oublié le facteur 1 moins p."

# a24cffa6 : écart type des moyennes
M_E_N = "L'écart type de la moyenne est l'écart type de X divisé par la racine carrée de n, pas par n."
M_E_SIGMA = ("Les moyennes d'échantillons sont moins dispersées que X : leur écart type est celui de X divisé par la "
             "racine carrée de n.")
M_E_VAR = "Tu as donné la variance de la moyenne : son écart type en est la racine carrée."

# 957c2012 : moyenne des positions
M_M_EY = ("C'est l'espérance du nombre de pas en avant. La position vaut deux fois ce nombre moins le nombre "
          "d'étapes : calcule son espérance.")
M_M_2EY = ("Tu as oublié de retrancher le nombre d'étapes : la position vaut deux fois le nombre de pas en avant "
           "moins le nombre d'étapes.")
M_M_ZERO = "Le pion avance plus souvent qu'il ne recule : sa position moyenne n'est pas nulle."

# 7f9366af : marche aléatoire
M_S_RECULS = "Le pion recule aussi : chaque étape sans avancée est un recul, qui retire 1 à l'abscisse."
M_S_SENS = "Attention au sens : une avancée augmente l'abscisse, un recul la diminue."
M_S_PARENTHESE = ("Attention au signe devant la parenthèse : retrancher le nombre de reculs, c'est retrancher le "
                  "nombre d'étapes et ajouter le nombre d'avancées.")
M_S_CONSTANTE = ("Il manque le terme constant : le pion recule à chaque étape où il n'avance pas, ce qui retire le "
                 "nombre d'étapes au double des avancées.")
M_S_SIGNE = "Attention au signe : l'abscisse vaut le double des avancées moins le nombre d'étapes, pas plus."
M_S_UNE_ETAPE = "C'est la formule pour une seule étape : après n étapes, on retranche n, pas 1."
M_S4_COEF = ("Tu as compté un seul chemin : les deux avancées peuvent se placer de plusieurs façons parmi les quatre "
             "étapes. Multiplie par le coefficient binomial.")
M_S4_QUATRE = ("Le nombre de façons de placer deux avancées parmi quatre étapes est le coefficient binomial « 2 parmi "
               "4 », qui vaut 6, pas 4.")
M_S4_RECULS = ("Le pion revient à l'origine quand il avance deux fois et recule deux fois, pas quand il recule à "
               "chaque étape.")
M_ES_EX = ("C'est l'espérance du nombre d'avancées. L'abscisse vaut deux fois ce nombre moins le nombre d'étapes : "
           "calcule son espérance.")
M_ES_2EX = ("Tu as oublié de retrancher le nombre d'étapes : l'abscisse vaut deux fois le nombre d'avancées moins le "
            "nombre d'étapes.")
M_ES_FACTEUR = ("L'abscisse vaut deux fois le nombre d'avancées moins le nombre d'étapes : tu as oublié le "
                "facteur 2.")
M_VS_2V = "Multiplier une variable par 2 multiplie sa variance par le carré de 2, soit 4, pas par 2."
M_VS_V = ("C'est la variance du nombre d'avancées. Multiplier une variable par 2 multiplie sa variance par 4 : "
          "l'abscisse a une variance quatre fois plus grande.")
M_VS_CONSTANTE = "Retrancher une constante ne change pas la variance : ne retranche pas le nombre d'étapes."

# 38c8774e et f55ce309 : majorant un sur quatre n fois le carré de l'écart
M_Q_DELTA = "Tu as oublié d'élever l'écart au carré : le majorant divise 1 par 4 fois n fois le carré de l'écart."
M_Q_QUATRE = "Tu as oublié le facteur 4 du dénominateur."
M_Q_INVERSE = "Tu as donné le dénominateur : le majorant est 1 divisé par ce nombre."
M_Q_DOUBLE = ("Élever au carré, ce n'est pas multiplier par 2 : le carré de l'écart est l'écart multiplié par "
              "lui-même.")
M_Q_PUISSANCE = ("Le carré de 10 puissance moins 3 est 10 puissance moins 6 : élève aussi la puissance de 10 au "
                 "carré.")
M_QN_DELTA = ("Tu as oublié d'élever l'écart au carré : n doit dépasser 1 divisé par 4 fois le risque fois le carré "
              "de l'écart.")
M_IC_DOUBLE_G = ("Chaque borne est à la distance de l'écart de la fréquence observée : on retranche l'écart une seule "
                 "fois, pas deux.")
M_IC_DOUBLE_D = ("Chaque borne est à la distance de l'écart de la fréquence observée : on ajoute l'écart une seule "
                 "fois, pas deux.")
M_IC_INV_G = "Bornes inversées : la borne de gauche est la plus petite, la fréquence observée moins l'écart."
M_IC_INV_D = "Bornes inversées : la borne de droite est la plus grande, la fréquence observée plus l'écart."
M_IC_CARRE_G = "On retranche l'écart lui-même à la fréquence observée, pas son carré."
M_IC_CARRE_D = "On ajoute l'écart lui-même à la fréquence observée, pas son carré."
M_EXP_DELTA = "Le majorant divise par le carré de l'écart : l'exposant de l'écart est doublé."
M_EXP_QUART = ("Tu as oublié de diviser par 4 : un quart vaut 2,5 fois 10 puissance moins 1, ce qui retire 1 à "
               "l'exposant.")
M_EXP_SIGNE = ("Attention au signe de l'exposant : diviser par 10 puissance un nombre négatif, c'est multiplier par 10 "
               "puissance son opposé.")

# ---------------------------------------------------------------------------------------------
# Table de daa7f4e5 : n → P(S ≤ k) pour k = lo − 1, lo, lo + 1, hi − 2, hi − 1, hi (en dix-millièmes)
# ---------------------------------------------------------------------------------------------

TABLE = {
    36: (57, 144, 326, 9674, 9856, 9943),
    49: (106, 222, 427, 9573, 9778, 9894),
    64: (84, 164, 300, 9700, 9836, 9916),
    100: (105, 176, 284, 9716, 9824, 9895),
}


def t(v, i):
    return F(TABLE[v['n']][i], 10000)


def selon_n(f):
    """Écriture `{{if:n==36|…|{{if:n==49|…|{{if:n==64|…|…}}}}}}` d'une valeur décimale selon n."""
    def dec(n):
        x = f({'n': n})
        s = f'{float(x):.4f}'
        assert F(s) == x
        return s
    return ('{{if:n==36|' + dec(36) + '|{{if:n==49|' + dec(49) + '|{{if:n==64|' + dec(64) + '|' + dec(100)
            + '}}}}}}')


V_UNE_QUEUE = lambda v: t(v, 1)
V_BORNE_HAUTE = lambda v: t(v, 1) + 1 - t(v, 5)
V_LARGE = lambda v: t(v, 2) + 1 - t(v, 3)

# ---------------------------------------------------------------------------------------------
# Erreurs : id8 → [(variation, case, valeur juste (v, x), [erreurs])], variation et case comptées depuis 0
# ---------------------------------------------------------------------------------------------

ERREURS = {
    '0943e867': [
        (0, 0, lambda v, x: F(v['v'], v['d'] ** 2), [
            E('{{eval:v/d}}', M_BT_DELTA, 'Écart non élevé au carré', lambda v, x: F(v['v'], v['d'])),
            # d²/v vaut v/d quand d³ = v² (d = 4, v = 8)
            E('{{eval:d^2/v}}', M_BT_INVERSE, 'Fraction inversée', lambda v, x: F(v['d'] ** 2, v['v']),
              ('d^3!=v^2', lambda v: v['d'] ** 3 != v['v'] ** 2, 0)),
            # 1 − v/d² vaut la bonne réponse quand 2v = d²
            E('{{eval:1-v/d^2}}', M_BT_CONTRAIRE_MAJ, 'Minorant du contraire', lambda v, x: 1 - F(v['v'], v['d'] ** 2),
              ('2*v!=d^2', lambda v: 2 * v['v'] != v['d'] ** 2, 0)),
        ]),
        (1, 0, lambda v, x: 1 - F(v['v'], v['d'] ** 2), [
            E('{{eval:1-v/d}}', M_BT_DELTA, 'Écart non élevé au carré', lambda v, x: 1 - F(v['v'], v['d'])),
            # v/d² vaut la bonne réponse quand 2v = d²
            E('{{eval:v/d^2}}', M_BT_CONTRAIRE_OUBLI, 'Contraire oublié', lambda v, x: F(v['v'], v['d'] ** 2),
              ('2*v!=d^2', lambda v: 2 * v['v'] != v['d'] ** 2, 0)),
            # 1 − d²/v vaut 1 − v/d quand d³ = v²
            E('{{eval:1-d^2/v}}', M_BT_INVERSE_MIN, 'Fraction inversée', lambda v, x: 1 - F(v['d'] ** 2, v['v']),
              ('d^3!=v^2', lambda v: v['d'] ** 3 != v['v'] ** 2, 0)),
        ]),
        (2, 0, lambda v, x: 1 - F(v['v'], v['d'] ** 2), [
            E('{{eval:1-v/d}}', M_BT_DELTA, 'Écart non élevé au carré', lambda v, x: 1 - F(v['v'], v['d'])),
            E('{{eval:v/d^2}}', M_BT_CONTRAIRE_OUBLI, 'Contraire oublié', lambda v, x: F(v['v'], v['d'] ** 2),
              ('2*v!=d^2', lambda v: 2 * v['v'] != v['d'] ** 2, 0)),
            # 1 − v/(4d²) vaut v/d² quand 4d² = 5v (d = 5, v = 20)
            E('{{eval:1-v/(4*d^2)}}', M_BT_LARGEUR, "Largeur de l'intervalle", lambda v, x: 1 - F(v['v'], 4 * v['d'] ** 2),
              ('4*d^2!=5*v', lambda v: 4 * v['d'] ** 2 != 5 * v['v'], 0)),
        ]),
        (3, 0, lambda v, x: F(v['s'] ** 2, v['d'] ** 2), [
            E('{{eval:s^2/d}}', M_BT_SIGMA_DELTA, 'Écart non élevé au carré', lambda v, x: F(v['s'] ** 2, v['d'])),
            # s/d² vaut la bonne réponse quand s = 1
            E('{{eval:s/d^2}}', M_BT_SIGMA, 'Écart type au lieu de la variance', lambda v, x: F(v['s'], v['d'] ** 2),
              ('s!=1', lambda v: v['s'] != 1, 0)),
            E('{{eval:1-s^2/d^2}}', M_BT_CONTRAIRE_MAJ, 'Minorant du contraire', lambda v, x: 1 - F(v['s'] ** 2, v['d'] ** 2)),
        ]),
    ],
    '95f73515': [
        (0, 0, lambda v, x: F(v['v'] * v['d'] ** 2, v['n']), [
            E('{{eval:v*d/n}}', M_C_DELTA, 'Écart non élevé au carré', lambda v, x: F(v['v'] * v['d'], v['n'])),
            E('{{eval:v*d^2}}', M_C_N, 'n oublié', lambda v, x: F(v['v'] * v['d'] ** 2)),
            E('{{eval:v/(n*d^2)}}', M_C_MULT, "Multiplié par le carré de l'écart",
              lambda v, x: F(v['v'], v['n'] * v['d'] ** 2)),
        ]),
    ],
    '91db0034': [
        (0, 0, lambda v, x: ceil_f(F(v['v'] * v['d'] ** 2 * 100, v['a'])), [
            E('{{eval:-floor(-v*d*100/a)}}', M_N_DELTA, 'Écart non élevé au carré',
              lambda v, x: ceil_f(F(v['v'] * v['d'] * 100, v['a']))),
            # Arrondi par défaut : vaut la bonne réponse quand x est entier ; gardé sous 10 000 (cinq chiffres)
            E('{{eval:floor(x)}}', M_N_DEFAUT, 'Arrondi par défaut',
              lambda v, x: math.floor(F(v['v'] * v['d'] ** 2 * 100, v['a'])),
              ('floor(x)!=x && x<10000',
               lambda v: F(v['v'] * v['d'] ** 2 * 100, v['a']).denominator != 1
               and F(v['v'] * v['d'] ** 2 * 100, v['a']) < 10000, 0)),
            E('{{eval:-floor(-v*100/(a*d^2))}}', M_N_NUM, "Carré de l'écart au numérateur",
              lambda v, x: ceil_f(F(v['v'] * 100, v['a'] * v['d'] ** 2))),
        ]),
        (1, 0, lambda v, x: F(20 * v['t'] * (10 - v['t'])), [
            E('{{eval:200*t}}', M_N_P, 'Variance p', lambda v, x: F(200 * v['t'])),
            E('{{eval:2*t*(10-t)}}', M_N_DELTA, 'Écart non élevé au carré', lambda v, x: F(2 * v['t'] * (10 - v['t']))),
            # Majorant 1/4 : 500, la bonne réponse quand t = 5
            E('500', M_N_QUART, 'Majorant un quart', lambda v, x: F(500),
              ('t!=5', lambda v: v['t'] != 5, 0)),
        ]),
    ],
    'daa7f4e5': [
        (0, 0, lambda v, x: t(v, 1) + 1 - t(v, 4), [
            E(selon_n(V_UNE_QUEUE), M_PY_UNE_QUEUE, 'Un seul côté', lambda v, x: V_UNE_QUEUE(v)),
            E(selon_n(V_BORNE_HAUTE), M_PY_BORNE_HAUTE, 'Mauvaise colonne en haut', lambda v, x: V_BORNE_HAUTE(v)),
            E(selon_n(V_LARGE), M_PY_LARGE, 'Une valeur de trop de chaque côté', lambda v, x: V_LARGE(v)),
        ]),
    ],
    'd01b1293': [
        (0, 0, lambda v, x: F(v['q'] - 1, v['q'] ** 2), [
            E('{{eval:n*(q-1)/q^2}}', M_B_SANS_DIV, 'Variance non divisée', lambda v, x: F(v['n'] * (v['q'] - 1), v['q'] ** 2)),
            E('{{eval:sqrt(n)*(q-1)/q^2}}', M_B_DELTA, 'Divisé par delta',
              lambda v, x: F(math.isqrt(v['n']) * (v['q'] - 1), v['q'] ** 2)),
            E('{{eval:1/q}}', M_B_P, 'Facteur 1 − p oublié', lambda v, x: F(1, v['q'])),
        ]),
    ],
    'a24cffa6': [
        (1, 0, lambda v, x: F(v['s'], v['m']), [
            E('{{eval:s/m^2}}', M_E_N, 'Divisé par n', lambda v, x: F(v['s'], v['m'] ** 2)),
            E('{{eval:s}}', M_E_SIGMA, 'Écart type de X', lambda v, x: F(v['s'])),
            # s²/m² vaut s/m² quand s = 1, la bonne réponse quand s = m (= 5)
            E('{{eval:s^2/m^2}}', M_E_VAR, 'Variance', lambda v, x: F(v['s'] ** 2, v['m'] ** 2),
              ('s!=1 && s!=m', lambda v: v['s'] != 1 and v['s'] != v['m'], 0)),
        ]),
    ],
    '957c2012': [
        (2, 0, lambda v, x: F(v['n'] * (2 * v['q'] - 10), 10), [
            E('{{eval:n*q/10}}', M_M_EY, 'Espérance des pas en avant', lambda v, x: F(v['n'] * v['q'], 10)),
            E('{{eval:2*n*q/10}}', M_M_2EY, 'Nombre d\'étapes non retranché', lambda v, x: F(2 * v['n'] * v['q'], 10)),
            E('0', M_M_ZERO, 'Position moyenne nulle', lambda v, x: F(0)),
        ]),
    ],
    '7f9366af': [
        (0, 0, lambda v, x: F(2), [
            E('1', M_S_RECULS, 'Reculs oubliés', lambda v, x: F(1)),
            E('-2', M_S_SENS, 'Sens inversé', lambda v, x: F(-2)),
            E('0', M_S_PARENTHESE, 'Signe devant la parenthèse', lambda v, x: F(0)),
        ]),
        (0, 1, lambda v, x: x, [
            E('0', M_S_CONSTANTE, 'Terme constant oublié', lambda v, x: F(0)),
            E('-n', M_S_SIGNE, 'Signe du terme constant', lambda v, x: -x),
            E('1', M_S_UNE_ETAPE, 'Une seule étape', lambda v, x: F(1)),
        ]),
        (1, 0, lambda v, x: F(6 * v['k'] ** 2 * (10 - v['k']) ** 2, 10000), [
            E('{{eval:k^2*(10-k)^2/10000}}', M_S4_COEF, 'Coefficient binomial oublié',
              lambda v, x: F(v['k'] ** 2 * (10 - v['k']) ** 2, 10000)),
            E('{{eval:4*k^2*(10-k)^2/10000}}', M_S4_QUATRE, 'Coefficient 4',
              lambda v, x: F(4 * v['k'] ** 2 * (10 - v['k']) ** 2, 10000)),
            # q⁴ vaut le premier quand k = 5
            E('{{eval:(10-k)^4/10000}}', M_S4_RECULS, 'Quatre reculs', lambda v, x: F((10 - v['k']) ** 4, 10000),
              ('k!=5', lambda v: v['k'] != 5, 0)),
        ]),
        (2, 0, lambda v, x: F(v['N'] * (2 * v['k'] - 10), 10), [
            E('{{eval:N*k/10}}', M_ES_EX, 'Espérance du nombre d\'avancées', lambda v, x: F(v['N'] * v['k'], 10)),
            E('{{eval:2*N*k/10}}', M_ES_2EX, 'Nombre d\'étapes non retranché', lambda v, x: F(2 * v['N'] * v['k'], 10)),
            E('{{eval:N*(k-10)/10}}', M_ES_FACTEUR, 'Facteur 2 oublié', lambda v, x: F(v['N'] * (v['k'] - 10), 10)),
        ]),
        (2, 1, lambda v, x: F(4 * v['N'] * v['k'] * (10 - v['k']), 100), [
            E('{{eval:2*N*k*(10-k)/100}}', M_VS_2V, 'Variance doublée', lambda v, x: F(2 * v['N'] * v['k'] * (10 - v['k']), 100)),
            E('{{eval:N*k*(10-k)/100}}', M_VS_V, 'Variance du nombre d\'avancées',
              lambda v, x: F(v['N'] * v['k'] * (10 - v['k']), 100)),
            E('{{eval:4*N*k*(10-k)/100-N}}', M_VS_CONSTANTE, 'Constante retranchée',
              lambda v, x: F(4 * v['N'] * v['k'] * (10 - v['k']), 100) - v['N']),
        ]),
    ],
    '38c8774e': [
        (1, 0, lambda v, x: F(1, v['m'] * v['d'] ** 2), [
            E('{{eval:1/(20*m*d)}}', M_Q_DELTA, 'Écart non élevé au carré', lambda v, x: F(1, 20 * v['m'] * v['d'])),
            E('{{eval:4/(m*d^2)}}', M_Q_QUATRE, 'Facteur 4 oublié', lambda v, x: F(4, v['m'] * v['d'] ** 2)),
            # m·d² vaut 4/(m·d²) quand m·d² = 2
            E('{{eval:m*d^2}}', M_Q_INVERSE, 'Dénominateur seul', lambda v, x: F(v['m'] * v['d'] ** 2),
              ('m*d^2!=2', lambda v: v['m'] * v['d'] ** 2 != 2, 0)),
        ]),
        (2, 0, lambda v, x: F(2000, v['a'] * v['d'] ** 2), [
            E('{{eval:100/(a*d)}}', M_QN_DELTA, 'Écart non élevé au carré', lambda v, x: F(100, v['a'] * v['d'])),
            E('{{eval:8000/(a*d^2)}}', M_Q_QUATRE, 'Facteur 4 oublié', lambda v, x: F(8000, v['a'] * v['d'] ** 2)),
            E('{{eval:50/(a*d)}}', M_Q_DOUBLE, 'Carré pris pour un double', lambda v, x: F(50, v['a'] * v['d'])),
        ]),
        (3, 0, lambda v, x: F(v['r'] - 5 * v['d'], 100), [
            E('{{eval:(r-10*d)/100}}', M_IC_DOUBLE_G, 'Écart retranché deux fois', lambda v, x: F(v['r'] - 10 * v['d'], 100)),
            E('{{eval:(r+5*d)/100}}', M_IC_INV_G, 'Bornes inversées', lambda v, x: F(v['r'] + 5 * v['d'], 100)),
            E('{{eval:r/100-d^2/400}}', M_IC_CARRE_G, "Carré de l'écart", lambda v, x: F(v['r'], 100) - F(v['d'] ** 2, 400)),
        ]),
        (3, 1, lambda v, x: F(v['r'] + 5 * v['d'], 100), [
            E('{{eval:(r+10*d)/100}}', M_IC_DOUBLE_D, 'Écart ajouté deux fois', lambda v, x: F(v['r'] + 10 * v['d'], 100)),
            E('{{eval:(r-5*d)/100}}', M_IC_INV_D, 'Bornes inversées', lambda v, x: F(v['r'] - 5 * v['d'], 100)),
            E('{{eval:r/100+d^2/400}}', M_IC_CARRE_D, "Carré de l'écart", lambda v, x: F(v['r'], 100) + F(v['d'] ** 2, 400)),
        ]),
    ],
    'f55ce309': [
        (0, 0, lambda v, x: F(1, 10 * v['d'] ** 2), [
            E('{{eval:1/(200*d)}}', M_Q_DELTA, 'Écart non élevé au carré', lambda v, x: F(1, 200 * v['d'])),
            E('{{eval:4/(10*d^2)}}', M_Q_QUATRE, 'Facteur 4 oublié', lambda v, x: F(4, 10 * v['d'] ** 2)),
            E('{{eval:1/(400*d)}}', M_Q_DOUBLE, 'Carré pris pour un double', lambda v, x: F(1, 400 * v['d'])),
        ]),
        (1, 0, lambda v, x: F(1, 4 * v['d'] ** 2), [
            E('{{eval:1/d^2}}', M_Q_QUATRE, 'Facteur 4 oublié', lambda v, x: F(1, v['d'] ** 2)),
            E('{{eval:1/(4000*d)}}', M_Q_DELTA, 'Écart non élevé au carré', lambda v, x: F(1, 4000 * v['d'])),
            E('{{eval:1/(4000*d^2)}}', M_Q_PUISSANCE, 'Puissance de 10 non élevée au carré',
              lambda v, x: F(1, 4000 * v['d'] ** 2)),
            E('{{eval:4*d^2}}', M_Q_INVERSE, 'Dénominateur seul', lambda v, x: F(4 * v['d'] ** 2)),
        ]),
        (2, 0, lambda v, x: F(2 * v['k'] - 24), [
            E('{{eval:k-24}}', M_EXP_DELTA, 'Écart non élevé au carré', lambda v, x: F(v['k'] - 24)),
            E('{{eval:2*k-23}}', M_EXP_QUART, 'Division par 4 oubliée', lambda v, x: F(2 * v['k'] - 23)),
            E('{{eval:-2*k-24}}', M_EXP_SIGNE, "Signe de l'exposant", lambda v, x: F(-2 * v['k'] - 24)),
        ]),
    ],
}

# Conditions des modèles, en Python (le balayage les respecte)
CONDITIONS = {
    ('0943e867', 0): lambda v: v['v'] < v['d'] ** 2,
    ('0943e867', 1): lambda v: v['v'] < v['d'] ** 2,
    ('0943e867', 2): lambda v: v['v'] < v['d'] ** 2,
    ('0943e867', 3): lambda v: v['s'] < v['d'],
    ('95f73515', 0): lambda v: v['v'] * v['d'] ** 2 < v['n'],
}

# Specs : id8 → [(variation, variables, réponses, message)]
V_BT = {'d': 5, 'm': 10, 'v': 4}
V_BT2 = {'d': 6, 'm': 40, 'v': 9}
V_BT3 = {'d': 5, 'm': 10, 's': 2}
V_C = {'d': 2, 'n': 100, 'v': 1}
V_N0 = {'a': 3, 'd': 2, 'v': 1}
V_PY = {'m': 10, 'n': 100, 'r': '0.0352', 'hi': 61, 'lo': 39}
V_B = {'n': 25, 'q': 5, 'r': '0.16'}
V_E = {'m': 5, 'r': '0.4', 's': 2}
V_M = {'n': 20, 'q': 7, 'r': 8}
V_S2 = {'N': 20, 'k': 3}
V_IC = {'d': 1, 'r': 42}
SPECS = {
    '0943e867': [
        (0, V_BT, ['\\frac{4}{5}'], M_BT_DELTA), (0, V_BT, ['\\frac{25}{4}'], M_BT_INVERSE),
        (0, V_BT, ['\\frac{21}{25}'], M_BT_CONTRAIRE_MAJ),
        (1, V_BT, ['\\frac{1}{5}'], M_BT_DELTA), (1, V_BT, ['\\frac{4}{25}'], M_BT_CONTRAIRE_OUBLI),
        (1, V_BT, ['-\\frac{21}{4}'], M_BT_INVERSE_MIN),
        (2, V_BT2, ['-\\frac{1}{2}'], M_BT_DELTA), (2, V_BT2, ['\\frac{1}{4}'], M_BT_CONTRAIRE_OUBLI),
        (2, V_BT2, ['\\frac{15}{16}'], M_BT_LARGEUR),
        (3, V_BT3, ['\\frac{4}{5}'], M_BT_SIGMA_DELTA), (3, V_BT3, ['\\frac{2}{25}'], M_BT_SIGMA),
        (3, V_BT3, ['\\frac{21}{25}'], M_BT_CONTRAIRE_MAJ),
    ],
    '95f73515': [
        (0, V_C, ['0,02'], M_C_DELTA), (0, V_C, ['4'], M_C_N), (0, V_C, ['\\frac{1}{400}'], M_C_MULT),
    ],
    '91db0034': [
        (0, V_N0, ['67'], M_N_DELTA), (0, V_N0, ['133'], M_N_DEFAUT), (0, V_N0, ['9'], M_N_NUM),
        (1, {'t': 3}, ['600'], M_N_P), (1, {'t': 3}, ['42'], M_N_DELTA), (1, {'t': 3}, ['500'], M_N_QUART),
    ],
    'daa7f4e5': [
        (0, V_PY, ['0.0176'], M_PY_UNE_QUEUE), (0, V_PY, ['0,0281'], M_PY_BORNE_HAUTE),
        (0, V_PY, ['0.0568'], M_PY_LARGE),
    ],
    'd01b1293': [
        (0, V_B, ['4'], M_B_SANS_DIV), (0, V_B, ['0,8'], M_B_DELTA), (0, V_B, ['0,2'], M_B_P),
    ],
    'a24cffa6': [
        (1, V_E, ['0,08'], M_E_N), (1, V_E, ['2'], M_E_SIGMA), (1, V_E, ['0,16'], M_E_VAR),
    ],
    '957c2012': [
        (2, V_M, ['14'], M_M_EY), (2, V_M, ['28'], M_M_2EY), (2, V_M, ['0'], M_M_ZERO),
    ],
    '7f9366af': [
        (0, {'k': 3}, ['1', 'n'], M_S_RECULS), (0, {'k': 3}, ['-2', 'n'], M_S_SENS),
        (0, {'k': 3}, ['0', 'n'], M_S_PARENTHESE),
        (0, {'k': 3}, ['2', '0'], M_S_CONSTANTE), (0, {'k': 3}, ['2', '-n'], M_S_SIGNE),
        (0, {'k': 3}, ['2', '1'], M_S_UNE_ETAPE),
        (1, {'k': 3}, ['0,0441'], M_S4_COEF), (1, {'k': 3}, ['0,1764'], M_S4_QUATRE),
        (1, {'k': 3}, ['0,2401'], M_S4_RECULS),
        (2, V_S2, ['6', '16,8'], M_ES_EX), (2, V_S2, ['12', '16,8'], M_ES_2EX), (2, V_S2, ['-14', '16,8'], M_ES_FACTEUR),
        (2, V_S2, ['-8', '8,4'], M_VS_2V), (2, V_S2, ['-8', '4,2'], M_VS_V), (2, V_S2, ['-8', '-3,2'], M_VS_CONSTANTE),
    ],
    '38c8774e': [
        (1, {'d': 1, 'm': 4}, ['\\frac{1}{80}'], M_Q_DELTA), (1, {'d': 1, 'm': 4}, ['1'], M_Q_QUATRE),
        (1, {'d': 1, 'm': 4}, ['4'], M_Q_INVERSE),
        (2, {'a': 1, 'd': 1}, ['100'], M_QN_DELTA), (2, {'a': 1, 'd': 1}, ['8000'], M_Q_QUATRE),
        (2, {'a': 1, 'd': 1}, ['50'], M_Q_DOUBLE),
        (3, V_IC, ['0,32', '0,47'], M_IC_DOUBLE_G), (3, V_IC, ['0,47', '0,47'], M_IC_INV_G),
        (3, V_IC, ['0,4175', '0,47'], M_IC_CARRE_G),
        (3, V_IC, ['0,37', '0,52'], M_IC_DOUBLE_D), (3, V_IC, ['0,37', '0,37'], M_IC_INV_D),
        (3, V_IC, ['0,37', '0,4225'], M_IC_CARRE_D),
    ],
    'f55ce309': [
        (0, {'d': 1}, ['0,005'], M_Q_DELTA), (0, {'d': 1}, ['0,4'], M_Q_QUATRE), (0, {'d': 1}, ['0,0025'], M_Q_DOUBLE),
        (1, {'d': 2}, ['\\frac{1}{4}'], M_Q_QUATRE), (1, {'d': 2}, ['\\frac{1}{8000}'], M_Q_DELTA),
        (1, {'d': 2}, ['\\frac{1}{16000}'], M_Q_PUISSANCE), (1, {'d': 2}, ['16'], M_Q_INVERSE),
        (2, {'k': 6}, ['-18'], M_EXP_DELTA), (2, {'k': 6}, ['-11'], M_EXP_QUART), (2, {'k': 6}, ['-36'], M_EXP_SIGNE),
    ],
}

# Messages tels que le juge les rend (question:specs, « obtenu ») quand ils diffèrent de l'écrit
RENDUS = {}


def egales_f(f, g, v):
    return all(f(v, x) == g(v, x) for x in POINTS)


def balayage(id8, vi, ci, juste, erreurs, variables):
    """Tous les tirages : chaque erreur active diffère de la bonne réponse et des autres actives ; une erreur
    inactive se replie sur une erreur écrite avant elle et active sur ce tirage."""
    tirees = [var for var in (variables or []) if not var['expression'].startswith(('eval:', '{{'))]
    noms = [var['name'] for var in tirees]
    plages = [plage(var['expression']) for var in tirees]
    n = 0
    for valeurs in itertools.product(*plages):
        v = dict(zip(noms, valeurs))
        if not CONDITIONS.get((id8, vi), lambda _: True)(v):
            continue
        n += 1
        actif = [e['garde'] is None or e['garde'][1](v) for e in erreurs]
        for k, e in enumerate(erreurs):
            if not actif[k]:
                r = e['garde'][2]
                assert r < k and actif[r], f'{id8} v{vi} « {e["label"]} » : repli {r} inactif pour {v}'
        actives = [e for k, e in enumerate(erreurs) if actif[k]]
        for i, e in enumerate(actives):
            assert not egales_f(e['valeur'], juste, v), f'{id8} v{vi} c{ci} « {e["label"]} » = juste pour {v}'
            for autre in actives[i + 1:]:
                assert not egales_f(e['valeur'], autre['valeur'], v), \
                    f'{id8} v{vi} c{ci} « {e["label"]} » = « {autre["label"]} » pour {v}'
    return n


def spec_json(vi, variables, answers, message):
    message = RENDUS.get(message, message)
    return {'description': 'Erreur prévue : ' + message, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()}, 'answers': answers,
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


def ecriture(e, erreurs):
    if e['garde'] is None:
        answer = e['answer']
    else:
        cond, _, repli = e['garde']
        answer = '{{if:' + cond + '|' + e['answer'] + '|' + erreurs[repli]['answer'] + '}}'
    assert len(answer) <= 500, f'{e["label"]} : {len(answer)} caractères'
    assert len(e['message']) <= 500, f'{e["label"]} : message de {len(e["message"])} caractères'
    assert '||' not in answer
    return {'answer': answer, 'message': e['message'], 'label': e['label']}


def controle(source, sortie, ajouts):
    """Entre source et sortie, seuls `expectedErrors` (ajoutés) et `testSpecs` (ajoutées à la fin) diffèrent."""
    s, o = copy.deepcopy(source), copy.deepcopy(sortie)
    assert set(s) == set(o), 'clés de tête changées'
    n_src = len(s.get('testSpecs', []))
    assert o['testSpecs'][:n_src] == s.get('testSpecs', []), 'specs existantes changées'
    assert len(o['testSpecs']) == n_src + ajouts
    s.pop('testSpecs', None)
    o.pop('testSpecs')
    for vs, vo in zip(s['variations'], o['variations']):
        for bs, bo in zip(vs.get('blanks', []), vo.get('blanks', [])):
            if 'expectedErrors' in bo and 'expectedErrors' not in bs:
                del bo['expectedErrors']
    assert s == o, 'autre chose que expectedErrors et testSpecs a changé'


os.makedirs(SORTIE, exist_ok=True)
for id8, cases in ERREURS.items():
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        source = json.load(f)
    m = copy.deepcopy(source)
    for vi, ci, juste, erreurs in cases:
        variation = m['variations'][vi]
        n = balayage(id8, vi, ci, juste, erreurs, variation.get('variables'))
        print(f'{id8} v{vi} case {ci} : {len(erreurs)} erreurs, {n} tirages balayés')
        blank = variation['blanks'][ci]
        assert not blank.get('expectedErrors'), f'{id8} v{vi} case {ci} a déjà des erreurs prévues'
        blank['expectedErrors'] = [ecriture(e, erreurs) for e in erreurs]
    m['testSpecs'] = m.get('testSpecs', []) + [spec_json(*s) for s in SPECS[id8]]
    controle(source, m, len(SPECS[id8]))
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles écrits dans', SORTIE, '(contrôle : seuls expectedErrors et testSpecs changent)')
