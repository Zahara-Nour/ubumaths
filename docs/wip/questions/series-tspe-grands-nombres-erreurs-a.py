"""Ajoute les erreurs prévues à 10 modèles publiés repris dans les séries de « Sommes de variables aléatoires »
(Tle spé), partie 1 (la partie 2 est écrite par `series-tspe-grands-nombres-erreurs-b.py`, ids disjoints).

Chantier series-tspe-grands-nombres. Phase 0 validée par David : trois vraies erreurs d'élèves par case à écriture
mathématique sans erreur prévue, avec un message court qui explique l'erreur. Source : l'instantané de prod
`scripts/questions/tspe-series-grands-nombres-publies/` ; sortie : `scripts/questions/tspe-series-grands-nombres-erreurs/`.
Modèles suivis : `series-tspe-integrales-erreurs.py` (gardes `{{if}}`, balayage) et `series-tspe-binomiale-erreurs.py`
(calcul exact en fractions).

Seuls changent : `expectedErrors` des cases visées et `testSpecs` (une spec `incorrect` par erreur, avec son message,
ajoutée à la fin). Un contrôle final le vérifie, modèle par modèle.

Chaque erreur est évaluée, telle qu'elle est écrite (gardes comprises), sur TOUS les tirages (énumération des variables
et des conditions) : une erreur active ne doit égaler ni la bonne réponse ni une autre erreur active de la case. Une
erreur qui coïnciderait sur quelques tirages est gardée par `{{if:cond|erreur|erreur de repli}}` : hors de la garde,
elle prend l'écriture d'une erreur écrite AVANT elle et active sur ce tirage (doublon inerte : la première erreur trouvée
l'emporte). Une première erreur qui tomberait juste quelque part prend une autre erreur (`alt`), message compris.

Messages en mots, sans formule ni nombre tiré : le juge ne les réécrit pas.

Cases laissées sans erreur : les cases choix (c413489d v2, e8e14e8f v0, 040b57c3 v1, 3e797f0a v1, 81353e4d v0) et
ranger (040b57c3 v3, 3e797f0a v3, 81353e4d v4).

Usage : python3 docs/wip/questions/series-tspe-grands-nombres-erreurs-a.py
"""
import copy
import itertools
import json
import math
import os
import re
from fractions import Fraction

SOURCE = 'scripts/questions/tspe-series-grands-nombres-publies'
SORTIE = 'scripts/questions/tspe-series-grands-nombres-erreurs'


def E(answer, message, label, garde=None, alt=None):
    """Erreur prévue. `garde` : (condition, rang d'une erreur écrite avant) ; `alt` : (condition, réponse, message)
    pour une première erreur : hors de la condition, elle s'écrit autrement."""
    return {'answer': answer, 'message': message, 'label': label, 'garde': garde, 'alt': alt}


def sans_echappement(x):
    """Les chaînes brutes r'…\\'…' gardent la barre oblique devant l'apostrophe : on la retire."""
    return x.replace("\\'", "'") if isinstance(x, str) else x


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

# c413489d : loi de la somme
M_COUPLE_SEUL = ('Plusieurs couples de valeurs de X et de Y donnent cette somme : additionne les probabilités de '
                 'tous ces couples.')
M_COUPLE_OUBLI = ("Il manque un couple : liste toutes les façons d'obtenir cette somme avec une valeur de X et une "
                  'valeur de Y.')
M_COUPLE_SOMME = ('Les variables sont indépendantes : la probabilité d\'un couple est le produit des deux '
                  'probabilités, pas leur somme.')
M_DES_10 = 'Les deux dés donnent 24 couples équiprobables (4 faces fois 6 faces), pas 10.'
M_DES_1 = 'Plusieurs couples donnent cette somme : compte-les tous parmi les 24 couples équiprobables.'
M_DES_9 = ('Les sommes possibles ne sont pas équiprobables : compte les couples qui donnent cette somme parmi les 24 '
           'couples équiprobables.')

# 7974722d : linéarité de l'espérance
M_LIN_B = "Tu as oublié le coefficient devant Y : par linéarité, il multiplie l'espérance de Y."
M_LIN_AB = "Tu as oublié les coefficients : par linéarité, chacun multiplie l'espérance de sa variable."
M_LIN_CARRE = "Pour l'espérance, les coefficients ne se mettent pas au carré : c'est pour la variance."

# e8e14e8f : somme d'indicatrices
M_DE_UN = "C'est l'espérance d'un seul dé : par linéarité, multiplie-la par le nombre de dés."
M_DE_21 = "L'espérance d'un dé est la moyenne de ses faces : divise la somme des faces par 6."
M_DE_3 = "L'espérance d'un dé équilibré est la moyenne de ses six faces, soit trois et demi, pas trois."
M_N_DEMI = "Pour le dé, la probabilité d'obtenir 6 vaut un sixième, pas un demi."
M_N_SANS = 'Tu as oublié de multiplier chaque probabilité de succès par le nombre de lancers.'
M_N_UN = ("Chaque lancer compte pour sa probabilité de succès, pas pour 1 : l'espérance d'une variable de Bernoulli "
          'est sa probabilité de succès.')
M_VN_ESP = ("C'est l'espérance de N : la variance d'une variable de Bernoulli vaut la probabilité de succès fois "
            "celle d'échec.")
M_VN_CARRE = ("La variance d'une variable de Bernoulli vaut la probabilité de succès fois celle d'échec, pas le carré "
              'de la probabilité de succès.')
M_VN_N2 = ('Les lancers sont indépendants : additionne leurs variances une à une, sans élever le nombre de lancers '
           'au carré.')

# 71cb8ab7 : variance d'une somme de variables indépendantes
M_VS_CARRE_SOMME = ('Tu as élevé la somme des variances au carré : pour des variables indépendantes, la variance de '
                    'la somme est la somme des variances.')
M_VS_PRODUIT = ('Pour des variables indépendantes, la variance de la somme est la somme des variances, pas leur '
                'produit.')
M_VS_CARRES = 'Tu as élevé chaque variance au carré : on additionne les variances telles quelles.'
M_VD_DIFF = ('La variance de moins Y est égale à celle de Y : pour une différence aussi, les variances '
             "s'additionnent.")
M_VD_PRODUIT = "Pour des variables indépendantes, les variances s'additionnent, elles ne se multiplient pas."
M_VD_CARRES = "Tu as élevé les variances au carré : elles s'additionnent telles quelles."
M_VC_PAS_CARRE = 'Pour la variance, chaque coefficient se met au carré.'
M_VC_OUBLI = 'Tu as oublié les coefficients : chacun multiplie la variance de sa variable par son carré.'
M_VC_B = 'Le coefficient devant Y se met aussi au carré.'
M_SIG_SOMME = ('Les écarts types ne s\'additionnent pas : ce sont les variances qui s\'additionnent, puis on prend '
               'la racine carrée.')
M_SIG_RACINE = "C'est la variance de la somme : prends sa racine carrée pour obtenir l'écart type."
M_SIG_PRODUIT = ('Les écarts types ne se multiplient pas : additionne les variances, puis prends la racine '
                 'carrée.')

# 32bf80ae : variance de aX + b
M_A_PAS_CARRE = 'Le coefficient se met au carré : la variance est multipliée par le carré du coefficient.'
M_A_ABS = ("C'est l'écart type qui est multiplié par la valeur absolue du coefficient ; la variance est multipliée "
           'par son carré.')
M_A_TOUT_CARRE = 'Seul le coefficient se met au carré : la variance de X reste telle quelle.'
M_B_GARDE = ('Ajouter une constante ne change pas la variance : elle décale les valeurs sans changer leur '
             'dispersion.')
M_B_LINEAIRE = ("La variance n'est pas linéaire comme l'espérance : la constante disparaît et le coefficient se met "
                'au carré.')
M_B_RETRANCHE = ('Retrancher une constante ne change pas la variance : elle décale les valeurs sans changer leur '
                 'dispersion.')
M_S_NEGATIF = 'Un écart type est positif : il est multiplié par la valeur absolue du coefficient.'
M_S_CARRE = ("C'est la variance qui est multipliée par le carré du coefficient ; l'écart type l'est par sa valeur "
             'absolue.')
M_S_B = ("Ajouter une constante ne change pas l'écart type : elle décale les valeurs sans changer leur "
         'dispersion.')

# 040b57c3 : espérance de la loi binomiale
M_EB_UN = 'Le second terme est multiplié par 0 : il est nul, il ne reste que le premier.'
M_EB_ECHEC = ("C'est la probabilité d'échec : le terme multiplié par 1 contient la probabilité de succès, l'autre "
              'est nul.')
M_EB_VARIANCE = "C'est la variance d'une variable de Bernoulli, pas son espérance."
M_EX_PLUS = ("Par linéarité, l'espérance de X est la somme de n espérances égales : on multiplie n par p, on ne "
             "les additionne pas.")
M_EX_UNE = "C'est l'espérance d'une seule variable : l'espérance de X est la somme des n espérances."
M_EX_VARIANCE = "C'est la variance de X : son espérance est le produit de n par p."

# 3e797f0a : variance de la loi binomiale
M_VB_P = ('Chaque écart au carré est multiplié par la probabilité de sa valeur : la valeur 0 a pour probabilité '
          "la probabilité d'échec.")
M_VB_ECART = ("C'est l'écart au carré de la valeur 1 : multiplie l'écart de la valeur 0 par la probabilité de "
              'cette valeur.')
M_VB_RECOPIE = ("Tu as recopié l'écart au carré : il faut le multiplier par la probabilité de la valeur 0, la "
                "probabilité d'échec.")
M_VX_ESP = "C'est l'espérance de X : pour la variance, multiplie aussi par la probabilité d'échec."
M_VX_UNE = ("C'est la variance d'une seule variable : les variables sont indépendantes, on additionne les n "
            'variances.')
M_VX_N2 = ('X est une somme de n variables indépendantes, pas n fois une même variable : la variance est '
           'multipliée par n, pas par n au carré.')

# de8fa591 : espérance de la somme d'un échantillon
M_ES_UNE = "C'est l'espérance de chaque variable : celle de la somme vaut n fois plus."
M_ES_PLUS = "On multiplie l'espérance par la taille de l'échantillon, on ne l'ajoute pas."
M_ES_DIV = "On divise par n pour la moyenne de l'échantillon ; pour la somme, on multiplie par n."

# aced2e6c : variance et écart type d'un échantillon
M_VS_UNE = "C'est la variance de chaque variable : celle de la somme vaut n fois plus."
M_VS_N2 = ('La somme de n variables indépendantes n\'est pas n fois une même variable : la variance est '
           'multipliée par n, pas par n au carré.')
M_VS_DIV = ("On divise par n pour la moyenne de l'échantillon ; pour la somme, on multiplie la variance par n.")
M_VM_UNE = ("C'est la variance de chaque variable : la moyenne de l'échantillon varie moins, sa variance est "
            'divisée par n.')
M_VM_SOMME = ("C'est la variance de la somme : la moyenne est la somme divisée par n, sa variance est divisée par "
              'n au carré.')
M_VM_N2 = ('La variance de la somme vaut déjà n fois la variance commune : divisée par n au carré, il reste la '
           'variance commune divisée par n.')
M_SM_N = ("On divise l'écart type par la racine carrée de n, pas par n : c'est la variance qui est divisée par n.")
M_SM_UNE = "C'est l'écart type de chaque variable : celui de la moyenne est divisé par la racine carrée de n."
M_SM_SOMME = "C'est l'écart type de la somme : celui de la moyenne est divisé par la racine carrée de n."

# 81353e4d : E(XY) et variance d'une somme
M_DP_UN = 'En développant le carré de X + Y, le double produit fait apparaître un facteur 2.'
M_DP_SIGNE = "Attention au signe : en développant, le facteur devant l'espérance du produit XY est positif."
M_DP_ZERO = ("Sans hypothèse d'indépendance, ce terme ne s'annule pas : il vient du double produit du carré de "
             'X + Y.')
M_C2_OUBLI = ('Tu as oublié le double produit du carré de X + Y : par indépendance, son espérance vaut deux fois le '
              'produit des espérances.')
M_C2_FACTEUR = 'Il manque le facteur 2 du double produit.'
M_C2_CARRE = "C'est le carré de l'espérance de X + Y, pas l'espérance de son carré."
M_V2_OUBLI = ('Tu as oublié de retrancher les carrés des espérances : la variance est l\'espérance du carré moins '
              "le carré de l'espérance.")
M_V2_ESP = "C'est l'espérance du carré de X + Y : il faut encore retrancher le carré de son espérance."
M_V2_DP = ("Développe entièrement le carré de l'espérance de X + Y : son double produit compense celui de "
           "l'espérance du carré.")
M_XY_INDEP = ("L'espérance d'un produit n'est le produit des espérances que pour des variables indépendantes ; "
              'ici, XY est égal à X au carré, donc à X, car X vaut 0 ou 1.')
M_XY_SOMME = "C'est l'espérance de X + Y : ici, XY est égal à X au carré, donc à X, car X vaut 0 ou 1."
M_XY_VARIANCE = "C'est la variance de X : ici, XY est égal à X au carré, donc à X, car X vaut 0 ou 1."

# ---------------------------------------------------------------------------------------------
# Erreurs : id8 → [(variation, case, variables de la spec, [erreurs])], variation et case comptées depuis 0.
# Erreurs symboliques (sans variable) : réponse de la spec donnée à part (SPEC_SYMB).
# ---------------------------------------------------------------------------------------------

V_C4_0 = {'k': 0, 'a': 2, 'b': 3, 'c': 4, 'g': 3}

ERREURS = {
    'c413489d': [
        (0, 0, V_C4_0, [
            E('{{eval:((1-k)*b*g+k*b*(10-c-g))/100}}', M_COUPLE_SEUL, 'Un seul couple'),
            E('{{eval:((1-k)*(a*(10-c-g)+(10-a-b)*c)+k*(10-a-b)*g)/100}}', M_COUPLE_OUBLI, 'Un couple oublié',
              garde=('(1-k)*(b*g-a*(10-c-g)-(10-a-b)*c)+k*(b*(10-c-g)-(10-a-b)*g)!=0', 0)),
            E('{{eval:(1-k)*2+k*(20-a-c)/10}}', M_COUPLE_SOMME, 'Probabilités additionnées'),
        ]),
        (1, 0, {'s': 7, 'cnt': 4}, [
            E('{{eval:cnt/10}}', M_DES_10, 'Dix couples'),
            E('\\frac{1}{24}', M_DES_1, 'Un seul couple'),
            E('\\frac{1}{9}', M_DES_9, 'Sommes équiprobables'),
        ]),
    ],
    '7974722d': [
        (0, 0, {'u': 4, 'w': 1, 'a': 2, 'b': 3}, [
            E('{{eval:a*u+w}}', M_LIN_B, 'Coefficient de Y oublié'),
            E('{{eval:u+w}}', M_LIN_AB, 'Coefficients oubliés', garde=('(a-1)*u+(b-1)*w!=0', 0)),
            E('{{eval:a^2*u+b^2*w}}', M_LIN_CARRE, 'Coefficients au carré',
              garde=('(a^2-a)*u+(b^2-b)*w!=0 && (a^2-a)*u+(b^2-1)*w!=0 && (a^2-1)*u+(b^2-1)*w!=0', 0)),
        ]),
    ],
    'e8e14e8f': [
        (1, 0, {'n': 4}, [
            E('\\frac{7}{2}', M_DE_UN, "Espérance d'un seul dé"),
            E('{{eval:21*n}}', M_DE_21, 'Somme des faces non divisée'),
            E('{{eval:3*n}}', M_DE_3, "Espérance d'un dé égale à 3"),
        ]),
        (2, 0, {'p': 4, 'q': 6}, [
            E('{{eval:(p+q)/2}}', M_N_DEMI, 'Un demi pour le dé'),
            E('\\frac{2}{3}', M_N_SANS, 'Nombres de lancers oubliés'),
            E('{{eval:p+q}}', M_N_UN, 'Chaque lancer compte pour 1'),
        ]),
        (3, 0, {'p': 4, 'q': 6}, [
            E('{{eval:p/2+q/6}}', M_VN_ESP, 'Espérance au lieu de la variance'),
            E('{{eval:p/4+q/36}}', M_VN_CARRE, 'Carré de la probabilité de succès'),
            E('{{eval:p^2/4+5*q^2/36}}', M_VN_N2, 'Nombres de lancers au carré'),
        ]),
    ],
    '71cb8ab7': [
        (0, 0, {'u': 12, 'w': 35}, [
            E('{{eval:(u+w)^2/100}}', M_VS_CARRE_SOMME, 'Carré de la somme',
              alt=('u+w!=10', '{{eval:u*w/100}}', M_VS_PRODUIT)),
            E('{{eval:u*w/100}}', M_VS_PRODUIT, 'Produit des variances', garde=('u*w!=10*(u+w) && u+w!=10', 0)),
            E('{{eval:(u^2+w^2)/100}}', M_VS_CARRES, 'Variances au carré', garde=('u^2+w^2!=10*(u+w)', 0)),
        ]),
        (1, 0, {'u': 12, 'w': 3}, [
            E('{{eval:u-w}}', M_VD_DIFF, 'Variances soustraites'),
            E('{{eval:u*w}}', M_VD_PRODUIT, 'Produit des variances'),
            E('{{eval:u^2+w^2}}', M_VD_CARRES, 'Variances au carré'),
        ]),
        (2, 0, {'u': 5, 'w': 4, 'a': 3, 'b': 2}, [
            E('{{eval:a*u+b*w}}', M_VC_PAS_CARRE, 'Coefficients non élevés au carré'),
            E('{{eval:u+w}}', M_VC_OUBLI, 'Coefficients oubliés'),
            E('{{eval:a^2*u+b*w}}', M_VC_B, 'Coefficient de Y non élevé au carré'),
        ]),
        (3, 0, {'w': 1, 'sx': 3, 'sy': 4, 'sz': 5}, [
            E('{{eval:sx+sy}}', M_SIG_SOMME, 'Écarts types additionnés'),
            E('{{eval:sx^2+sy^2}}', M_SIG_RACINE, 'Racine carrée oubliée'),
            E('{{eval:sx*sy}}', M_SIG_PRODUIT, 'Écarts types multipliés'),
        ]),
    ],
    '32bf80ae': [
        (0, 0, {'a': -3, 'v': 4}, [
            E('{{eval:a*v}}', M_A_PAS_CARRE, 'Coefficient non élevé au carré'),
            E('{{eval:-a*v}}', M_A_ABS, 'Valeur absolue du coefficient', garde=('a<0', 0)),
            E('{{eval:a^2*v^2}}', M_A_TOUT_CARRE, 'Variance aussi au carré'),
        ]),
        (1, 0, {'a': 3, 'b': 2, 'v': 12}, [
            E('{{eval:a*v/10}}', M_A_PAS_CARRE, 'Coefficient non élevé au carré'),
            E('{{eval:a^2*v/10+b}}', M_B_GARDE, 'Constante ajoutée'),
            E('{{eval:a*v/10+b}}', M_B_LINEAIRE, "Calcul comme pour l'espérance", garde=('(a^2-a)*v!=10*b', 0)),
        ]),
        (2, 0, {'a': -3, 'b': 2, 's': 4}, [
            E('{{eval:a*s}}', M_S_NEGATIF, 'Écart type négatif'),
            E('{{eval:a^2*s}}', M_S_CARRE, 'Coefficient au carré'),
            E('{{eval:-a*s+b}}', M_S_B, 'Constante ajoutée', garde=('(a^2+a)*s!=b', 0)),
        ]),
        (3, 0, {'a': 2, 'b': 5, 'v': 15}, [
            E('{{eval:a*v/10}}', M_A_PAS_CARRE, 'Coefficient non élevé au carré'),
            E('{{eval:a^2*v/10-b}}', M_B_RETRANCHE, 'Constante retranchée', garde=('(a^2-a)*v!=10*b', 0)),
            E('{{eval:a*v/10-b}}', M_B_LINEAIRE, "Calcul comme pour l'espérance"),
        ]),
    ],
    '040b57c3': [
        (0, 0, {}, [
            E('1', M_EB_UN, 'Second terme gardé'),
            E('1-p', M_EB_ECHEC, "Probabilité d'échec"),
            E('p(1-p)', M_EB_VARIANCE, 'Variance'),
        ]),
        (2, 0, {'n': 10, 't': 3}, [
            E('{{eval:n+t/10}}', M_EX_PLUS, 'Somme au lieu du produit'),
            E('{{eval:t/10}}', M_EX_UNE, 'Une seule variable'),
            E('{{eval:n*t*(10-t)/100}}', M_EX_VARIANCE, 'Variance', garde=('n*(10-t)!=10 && n*t*(10-t)!=100*n+10*t', 0)),
        ]),
    ],
    '3e797f0a': [
        (0, 0, {}, [
            E('p', M_VB_P, 'Probabilité de la valeur 1'),
            E('(1-p)^2', M_VB_ECART, 'Écart de la valeur 1'),
            E('p^2', M_VB_RECOPIE, 'Écart recopié'),
        ]),
        (2, 0, {'n': 10, 't': 3}, [
            E('{{eval:n*t/10}}', M_VX_ESP, 'Espérance'),
            E('{{eval:t*(10-t)/100}}', M_VX_UNE, 'Une seule variable'),
            E('{{eval:n^2*t*(10-t)/100}}', M_VX_N2, 'n au carré', garde=('n*(10-t)!=10', 0)),
        ]),
    ],
    'de8fa591': [
        (0, 0, {'n': 20, 'm': 15}, [
            E('{{eval:m/10}}', M_ES_UNE, 'Espérance commune'),
            E('{{eval:n+m/10}}', M_ES_PLUS, 'Taille ajoutée'),
            E('{{eval:m/(10*n)}}', M_ES_DIV, 'Divisé par n'),
        ]),
    ],
    'aced2e6c': [
        (0, 0, {'n': 6, 'v': 4}, [
            E('{{eval:v}}', M_VS_UNE, 'Variance commune'),
            E('{{eval:n^2*v}}', M_VS_N2, 'n au carré'),
            E('{{eval:v/n}}', M_VS_DIV, 'Divisé par n'),
        ]),
        (1, 0, {'n': 10, 'v': 5}, [
            E('{{eval:v}}', M_VM_UNE, 'Variance commune'),
            E('{{eval:n*v}}', M_VM_SOMME, 'Variance de la somme'),
            E('{{eval:v/n^2}}', M_VM_N2, 'Divisé par n au carré'),
        ]),
        (2, 0, {'n': 16, 's': 8}, [
            E('{{eval:s/n}}', M_SM_N, 'Divisé par n'),
            E('{{eval:s}}', M_SM_UNE, 'Écart type commun'),
            E('{{eval:s*sqrt(n)}}', M_SM_SOMME, 'Écart type de la somme'),
        ]),
    ],
    '81353e4d': [
        (1, 0, {}, [
            E('1', M_DP_UN, 'Facteur 2 oublié'),
            E('-2', M_DP_SIGNE, 'Signe'),
            E('0', M_DP_ZERO, 'Terme supposé nul'),
        ]),
        (2, 0, {'u': 2, 'w': 3, 'p': 1, 'q': 2, 's': 5, 't': 11}, [
            E('{{eval:s+t}}', M_C2_OUBLI, 'Double produit oublié'),
            E('{{eval:s+t+u*w}}', M_C2_FACTEUR, 'Facteur 2 oublié'),
            E('{{eval:(u+w)^2}}', M_C2_CARRE, "Carré de l'espérance", garde=('2*u*w!=p+q && u*w!=p+q', 0)),
        ]),
        (2, 1, {'u': 2, 'w': 3, 'p': 1, 'q': 2, 's': 5, 't': 11}, [
            E('{{eval:s+t}}', M_V2_OUBLI, 'Carrés des espérances oubliés'),
            E('{{eval:s+t+2*u*w}}', M_V2_ESP, 'Espérance du carré'),
            E('{{eval:p+q+2*u*w}}', M_V2_DP, 'Double produit gardé', garde=('u!=w', 0)),
        ]),
        (3, 0, {'k': 3}, [
            E('{{eval:(k/10)^2}}', M_XY_INDEP, 'Produit des espérances'),
            E('{{eval:2*k/10}}', M_XY_SOMME, 'Somme des espérances'),
            E('{{eval:k*(10-k)/100}}', M_XY_VARIANCE, 'Variance', garde=('k!=5', 0)),
        ]),
    ],
}

# Réponses des specs des erreurs symboliques (case sans variable) : id8, variation → réponses, dans l'ordre
SPEC_SYMB = {
    ('040b57c3', 0): ['1', '1-p', 'p(1-p)'],
    ('3e797f0a', 0): ['p', '(1-p)^2', 'p^2'],
    ('81353e4d', 1): ['1', '-2', '0'],
}

# ---------------------------------------------------------------------------------------------
# Évaluation exacte (fractions) des gabarits `{{eval:…}}`, `{{if:…|…|…}}`, `{{nom}}`
# ---------------------------------------------------------------------------------------------


def fsqrt(x):
    x = Fraction(x)
    rn, rd = math.isqrt(x.numerator), math.isqrt(x.denominator)
    if rn * rn == x.numerator and rd * rd == x.denominator:
        return Fraction(rn, rd)
    return math.sqrt(x)


def ev(expr, env):
    e = expr.strip().replace('^', '**').replace('&&', ' and ')
    e = re.sub(r'(?<![\w.])(\d+)(?![\w.])', r'F(\1)', e)
    ns = {'F': Fraction, 'min': min, 'max': max, 'sqrt': fsqrt}
    ns.update(env)
    return eval(e, ns)


def accolade_fermante(t, i):
    """Rang de la `}}` qui ferme la `{{` ouverte en i."""
    prof, j = 0, i
    while j < len(t):
        if t.startswith('{{', j):
            prof += 1
            j += 2
        elif t.startswith('}}', j):
            prof -= 1
            if prof == 0:
                return j
            j += 2
        else:
            j += 1
    raise ValueError(t)


def decoupe(t):
    """Découpe sur les `|` de premier niveau."""
    morceaux, prof, debut, j = [], 0, 0, 0
    while j < len(t):
        if t.startswith('{{', j):
            prof += 1
            j += 2
        elif t.startswith('}}', j):
            prof -= 1
            j += 2
        elif t[j] == '|' and prof == 0:
            morceaux.append(t[debut:j])
            debut = j = j + 1
        else:
            j += 1
    return morceaux + [t[debut:]]


def rendu(t, env):
    out, j = '', 0
    while True:
        i = t.find('{{', j)
        if i < 0:
            return out + t[j:]
        f = accolade_fermante(t, i)
        out += t[j:i]
        dedans = t[i + 2:f]
        if dedans.startswith('if:'):
            m = decoupe(dedans[3:])
            out += rendu(m[1] if ev(m[0], env) else (m[2] if len(m) > 2 else ''), env)
        elif dedans.startswith('eval:'):
            x = ev(rendu(dedans[5:].removesuffix(';d'), env), env)
            out += '(' + str(Fraction(x)) + ')'
        else:
            out += str(env[dedans.strip()])
        j = f + 2


def valeur(t, env):
    s = rendu(t, env).strip()
    m = re.fullmatch(r'\\frac\{(-?\d+)\}\{(\d+)\}', s)
    if m:
        return Fraction(int(m.group(1)), int(m.group(2)))
    return Fraction(s.strip('()'))


def plage(expr, env):
    if expr.startswith('eval:'):
        return [Fraction(ev(expr[5:], env))]
    if expr.startswith('{{'):
        return [valeur(expr, env)]
    if '|' in expr:
        return [Fraction(x) for x in expr.split('|')]
    bornes, _, signe = expr.partition(';')
    a, b = (int(x) for x in bornes.split('..'))
    vals = list(range(a, b + 1))
    if signe == '±':
        vals = sorted(set(vals + [-x for x in vals]))
    return [Fraction(x) for x in vals]


def tirages(variation):
    noms = variation.get('variables', [])

    def rec(i, env):
        if i == len(noms):
            if all(ev(c, env) for c in variation.get('conditions', [])):
                yield dict(env)
            return
        for x in plage(noms[i]['expression'], env):
            env[noms[i]['name']] = x
            yield from rec(i + 1, env)
        env.pop(noms[i]['name'], None)

    yield from rec(0, {})


def latex(x):
    """Écriture d'un nombre pour une spec : entier, décimal exact (virgule) ou fraction."""
    if x.denominator == 1:
        return str(x.numerator)
    d = x.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d == 1:
        s = format(x.numerator / x.denominator, '.6f').rstrip('0')
        assert Fraction(s) == x, x
        return s.replace('.', '{,}')
    signe = '-' if x < 0 else ''
    return f'{signe}\\frac{{{abs(x.numerator)}}}{{{x.denominator}}}'


# ---------------------------------------------------------------------------------------------
# Écriture des erreurs, balayage, specs
# ---------------------------------------------------------------------------------------------


def ecriture(e, erreurs):
    answer, message = e['answer'], e['message']
    if e['alt']:
        cond, alt_answer, alt_message = e['alt']
        answer = '{{if:' + cond + '|' + answer + '|' + alt_answer + '}}'
        message = '{{if:' + cond + '|' + message + '|' + alt_message + '}}'
    if e['garde']:
        cond, r = e['garde']
        answer = '{{if:' + cond + '|' + answer + '|' + ecriture(erreurs[r], erreurs)['answer'] + '}}'
    assert len(answer) <= 500 and len(message) <= 500, e['label']
    return {'answer': answer, 'message': sans_echappement(message), 'label': e['label']}


def balayage(id8, vi, ci, variation, erreurs, ecrites):
    n, longs = 0, 0
    for env in tirages(variation):
        n += 1
        juste = valeur(variation['blanks'][ci]['expectedAnswer'], env)
        vals = [valeur(w['answer'], env) for w in ecrites]
        actif = [e['garde'] is None or bool(ev(e['garde'][0], env)) for e in erreurs]
        for k, e in enumerate(erreurs):
            if not actif[k]:
                r = e['garde'][1]
                assert r < k and actif[r] and vals[k] == vals[r], f'{id8} v{vi} « {e["label"]} » : repli sur {env}'
        actives = [(e['label'], x) for k, (e, x) in enumerate(zip(erreurs, vals)) if actif[k]]
        for i, (lab, x) in enumerate(actives):
            assert x != juste, f'{id8} v{vi} c{ci} « {lab} » = juste pour {env}'
            for lab2, y in actives[i + 1:]:
                assert x != y, f'{id8} v{vi} c{ci} « {lab} » = « {lab2} » pour {env}'
            if abs(x) >= 10000:
                raise SystemExit(f'{id8} v{vi} c{ci} « {lab} » : {x} a 5 chiffres ou plus pour {env}')
            if len(latex(x).partition('{,}')[2]) > 3:
                longs += 1
    return n, longs


def controle(source, sortie):
    """Seuls `expectedErrors` (ajoutés) et `testSpecs` (ajoutées à la fin) diffèrent."""
    s, o = copy.deepcopy(source), copy.deepcopy(sortie)
    n = len(s.get('testSpecs', []))
    assert o['testSpecs'][:n] == s.get('testSpecs', []), 'specs existantes changées'
    o['testSpecs'] = o['testSpecs'][:n]
    if 'testSpecs' not in s:
        s['testSpecs'] = []
    for vs, vo in zip(s['variations'], o['variations']):
        for bs, bo in zip(vs.get('blanks', []), vo.get('blanks', [])):
            if 'expectedErrors' not in bs:
                bo.pop('expectedErrors', None)
    assert s == o, 'autre différence que expectedErrors / testSpecs'
    assert list(s.keys()) == list(o.keys()), 'ordre des clés changé'


def main():
    os.makedirs(SORTIE, exist_ok=True)
    total = 0
    for id8, cases in ERREURS.items():
        with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
            source = json.load(f)
        m = copy.deepcopy(source)
        specs = []
        for vi, ci, vars_spec, erreurs in cases:
            variation = m['variations'][vi]
            blank = variation['blanks'][ci]
            assert not blank.get('expectedErrors'), f'{id8} v{vi} case {ci} a déjà des erreurs prévues'
            ecrites = [ecriture(e, erreurs) for e in erreurs]
            blank['expectedErrors'] = ecrites
            total += len(ecrites)
            if (id8, vi) in SPEC_SYMB:
                assert not variation.get('variables')
                reponses = SPEC_SYMB[(id8, vi)]
                for e, w, rep in zip(erreurs, ecrites, reponses):
                    specs.append({'description': 'Erreur prévue : ' + e['label'], 'variationIndex': vi,
                                  'variables': {}, 'answers': [rep],
                                  'expected': {'status': 'incorrect', 'expectedErrorMessage': w['message']}})
                print(f'{id8} v{vi} case {ci} : {len(erreurs)} erreurs symboliques')
                continue
            n, longs = balayage(id8, vi, ci, variation, erreurs, ecrites)
            print(f'{id8} v{vi} case {ci} : {len(erreurs)} erreurs, {n} tirages balayés'
                  + (f', {longs} valeurs à plus de 3 décimales' if longs else ''))
            env = {k: Fraction(x) for k, x in vars_spec.items()}
            justes = [valeur(b['expectedAnswer'], env) for b in variation['blanks']]
            for e, w in zip(erreurs, ecrites):
                assert e['garde'] is None or ev(e['garde'][0], env), f'{id8} v{vi} « {e["label"]} » inactive'
                x = valeur(w['answer'], env)
                assert x not in justes[ci:ci + 1]
                answers = [latex(j) for j in justes]
                answers[ci] = latex(x)
                specs.append({'description': 'Erreur prévue : ' + e['label'], 'variationIndex': vi,
                              'variables': {k: str(v) for k, v in vars_spec.items()}, 'answers': answers,
                              'expected': {'status': 'incorrect',
                                           'expectedErrorMessage': rendu(w['message'], env)}})
        m['testSpecs'] = m.get('testSpecs', []) + specs
        controle(source, m)
        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent='\t')
            f.write('\n')
        # Relu depuis le disque : le contrôle porte sur le fichier écrit
        with open(os.path.join(SORTIE, id8 + '.json'), encoding='utf-8') as f:
            controle(source, json.load(f))
    print(len(ERREURS), 'modèles,', total, 'erreurs prévues →', SORTIE, '; contrôle : seuls expectedErrors et '
          'testSpecs changent')


if __name__ == '__main__':
    main()
