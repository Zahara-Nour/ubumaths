"""Ajoute les erreurs prévues à 7 modèles publiés repris dans les séries du chapitre du calcul intégral (Tle spé).

Chantier series-tspe-integrales. Phase 0 validée par David (journal, erreurs prévues des 7 publiés). Source :
l'instantané de prod `scripts/questions/tspe-series-integrales-publies/` ; sortie :
`scripts/questions/tspe-series-integrales-erreurs/`. Modèle suivi : `series-tspe-equa-diff-erreurs.py`.

Seuls changent : `expectedErrors` des cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message, ajoutée à la fin). Rien d'autre.

Écriture d'une erreur : jamais `2e-1` (lu `2 × 10⁻¹` dans l'erreur prévue, alors qu'une réponse d'élève `2e-1` vaut
2e − 1) : écrire `-1+2e`.

Messages sans formule (une exponentielle, une puissance s'écrivent en mots), pour qu'ils ne soient pas réécrits.
Chaque erreur est vérifiée sur TOUS les tirages possibles (énumération des variables, conditions comprises, plus bas) :
elle ne doit égaler ni la bonne réponse ni une autre erreur de la case. Une erreur qui coïnciderait sur quelques
tirages est gardée par un `{{if:…}}` : hors de la garde, elle prend l'écriture d'une erreur écrite AVANT elle et
active sur ce tirage (doublon inerte : la première erreur trouvée l'emporte, le QCM écarte les doublons de valeur).

Première erreur qui tomberait juste sur quelques tirages (e68152f7 v2) : écrite `{{if:…|erreur|autre erreur}}`,
message compris, pour qu'elle soit valide partout ; les suivantes se replient sur elle.

Usage : python3 docs/wip/questions/series-tspe-integrales-erreurs.py
"""
import copy
import itertools
import json
import math
import os

SOURCE = 'scripts/questions/tspe-series-integrales-publies'
SORTIE = 'scripts/questions/tspe-series-integrales-erreurs'

# Points où l'on compare les réponses fonctions de n (22f0fe4b v1) ; une réponse nombre ignore x
POINTS = (0.3, 0.7, 1.1, 2.45)

E_ = math.e
LN2 = math.log(2)
INF = math.inf


def E(answer, message, label, valeur, garde=None):
    """Erreur prévue : écriture du modèle, message, étiquette, valeur Python (v, x) pour le balayage.
    `garde` facultative : (écriture de la condition, fonction Python de v, repli). Le repli est le rang d'une erreur
    écrite AVANT, ou (condition, fonction, rang si vrai, rang si faux) quand il dépend du tirage ; l'erreur de repli
    doit être active sur le tirage (vérifié)."""
    return {'answer': answer, 'message': message, 'label': label, 'valeur': valeur, 'garde': garde}


def plage(expr):
    """Valeurs d'une variable du modèle : `a..b`, `a..b;±` ou `a|b|c`."""
    if '|' in expr:
        return [int(t) for t in expr.split('|')]
    bornes, _, signe = expr.partition(';')
    a, b = (int(t) for t in bornes.split('..'))
    vals = list(range(a, b + 1))
    return sorted(set(vals + [-t for t in vals])) if signe == '±' else vals


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

# fc2ea212 : intégration par parties
M_IPP_OUBLI = "Tu as oublié de retrancher la seconde intégrale de la formule d'intégration par parties."
M_IPP_SIGNE = "Attention au signe : dans l'intégration par parties, on retranche la seconde intégrale, on ne l'ajoute pas."
M_IPP_BORNE_0 = "Tu as oublié la valeur en 0 : en 0, l'exponentielle vaut 1, pas 0."
M_IPP_BORNE_1 = 'Tu as oublié la valeur en 1 de la primitive : en 1, elle ne vaut pas 0.'
M_IPP_BORNE_1_BIS = 'Dans la seconde intégrale, tu as oublié de retrancher la valeur en 1 de la primitive.'
M_IPP_EXP_MOINS = "Une primitive de l'exponentielle de moins x est moins l'exponentielle de moins x : attention au signe."

# e68152f7 : linéarité
M_LIN_K = "Tu as oublié le coefficient devant f : par linéarité, il multiplie l'intégrale de f."
M_LIN_M = "Tu as oublié le coefficient devant g, signe compris : par linéarité, il multiplie l'intégrale de g."
M_LIN_FACT = "Le coefficient devant f ne multiplie que l'intégrale de f, pas celle de g."
M_LIN_PLUS = "Tu as ajouté au lieu de soustraire : l'intégrale de g est celle de la somme moins celle de f."
M_LIN_SENS = "Tu as soustrait dans le mauvais sens : c'est l'intégrale de la somme moins celle de f."
M_LIN_OUBLI_F = "Tu as oublié de retirer l'intégrale de f à celle de la somme."
M_CST = "L'intégrale d'une constante vaut cette constante fois la longueur de l'intervalle, pas la constante seule."
M_CST_K = 'Le coefficient devant f ne multiplie pas la constante : intègre-la à part.'
M_CST_BORNE = "L'intégrale d'une constante vaut cette constante fois la longueur de l'intervalle : retranche la borne du bas."

# fafe2d94 : majorer
M_MAJ_ANCIEN = "On divise par le nouvel exposant, pas par l'ancien : dérive ta primitive pour vérifier."
M_MAJ_PAR_1 = 'Tu as majoré aussi la puissance de x par 1 : garde-la et intègre e fois cette puissance.'
M_MAJ_E_OUBLI = 'Tu as oublié le facteur e : on intègre e fois la puissance de x.'
M_MAJ_DIV2 = 'Tu as oublié de diviser par 2 : une primitive de x est x au carré sur 2.'
M_MAJ_INT_1 = 'Tu as intégré 1 au lieu de x : une primitive de x est x au carré sur 2.'
M_MAJ_1_PLUS_X = "C'est x qui majore le logarithme de 1 + x : intègre x, pas 1 + x."
M_MIN_OUBLI_1 = "Tu as oublié d'intégrer le 1 : on intègre 1 moins x au carré."
M_MIN_SIGNE = "Attention au signe : on retranche l'intégrale de x au carré, on ne l'ajoute pas."
M_MIN_DIV3 = 'Tu as oublié de diviser par 3 : une primitive de x au carré est x au cube sur 3.'

# 6035aa61 : suites d'intégrales
M_SUITE_ANCIEN = "On divise par le nouvel exposant, pas par l'ancien : dérive ta primitive pour vérifier."
M_SUITE_DIV = 'Tu as oublié de diviser par le nouvel exposant : dérive ta primitive pour vérifier.'
M_SUITE_DERIVE = 'Tu as dérivé au lieu de chercher une primitive.'
M_REL_SIGNE = "Attention au signe : la relation retranche le terme précédent multiplié par n + 1, elle ne l'ajoute pas."
M_REL_FACTEUR = 'Tu as oublié de multiplier le terme précédent par n + 1.'
M_REL_INDICE = "Indice décalé : pour le terme d'indice n + 1, on multiplie le terme précédent par n + 1, pas par n."
M_J_SIGNE = 'Attention aux signes : le nouveau terme vaut 1 sur (n + 1) moins le précédent.'
M_J_AJOUTE = 'Tu as ajouté le terme précédent : il faut le retrancher de 1 sur (n + 1).'
M_J_INDICE = "Indice décalé : pour passer du terme d'indice n au suivant, on utilise 1 sur (n + 1), pas 1 sur (n + 2)."

# c9cd3e4e : méthode des milieux
M_PY_GAUCHE = "Tu as pris l'image du bord gauche de chaque intervalle, pas celle du milieu."
M_PY_DROITE = "Tu as pris l'image du bord droit de chaque intervalle, pas celle du milieu."
M_PY_SANS_H = 'Tu as oublié la dernière ligne : la fonction renvoie s multiplié par h, pas s.'

# 22f0fe4b : suites adjacentes
M_ADJ_N = 'Tu as oublié de diviser par n : chaque rectangle a pour largeur a sur n.'
M_ADJ_A2 = 'Il manque un facteur a : les rectangles ont pour largeur a sur n, pas 1 sur n.'
M_ADJ_A = "Il manque l'image de a : la différence vaut la largeur des rectangles fois a au carré."
M_SEUIL_PUISS = "Pour que l'écart soit au plus 10 puissance moins p, n doit valoir au moins son numérateur fois 10 puissance p."
M_SEUIL_NUM = "Tu as oublié le numérateur de l'écart : multiplie 10 puissance p par lui."
M_SEUIL_A2 = "L'écart vaut a au cube sur n, pas a au carré sur n."
M_AIRE_DIV3 = 'Tu as oublié de diviser par 3 : la limite de la somme est a au cube sur 3.'
M_AIRE_DIV2 = 'Le quotient de (n + 1)(2n + 1) par n au carré tend vers 2 : avec le 6, on divise a au cube par 3, pas par 2.'
M_AIRE_CARRE = 'La borne a se met au cube : une primitive de x au carré est x au cube sur 3.'

# a4fab858 : Hₙ
M_H_DERNIER = "Pour k égal au dernier indice, l'inégalité fait intervenir le logarithme de cet indice plus 1."
M_H_COMPTE = 'Compte bien : k va de 1 au dernier indice, et chaque inégalité fait intervenir k + 1.'
M_H_UN_OUBLI = "La somme des 1 sur (k + 1) commence à 1 sur 2 : c'est H moins son premier terme, qui vaut 1."
M_H_DERNIER_TERME = 'Tu as retiré le dernier terme : la somme des 1 sur (k + 1) commence à 1 sur 2, il manque le premier terme.'
M_LIM_0 = "Le numérateur et le dénominateur tendent vers l'infini : encadre le quotient et utilise les gendarmes."
M_LIM_INF = "Forme indéterminée : divise l'encadrement par le logarithme de n et utilise les gendarmes."

# ---------------------------------------------------------------------------------------------
# Valeurs Python des suites d'intégrales (6035aa61)
# ---------------------------------------------------------------------------------------------


def suite_i(m, signe, facteur):
    """I_{n+1} = e + signe·facteur(n)·I_n, I_0 = e − 1."""
    i = E_ - 1
    for n in range(m):
        i = E_ + signe * facteur(n) * i
    return i


def suite_j(m, depart, signe, decalage):
    """J_{n+1} = signe·(1/(n + 1 + décalage) − depart·J_n) ; J_0 = ln 2."""
    j = LN2
    for n in range(m):
        j = signe * (1 / (n + 1 + decalage) - depart * j)
    return j


# ---------------------------------------------------------------------------------------------
# Erreurs : id8 → [(variation, case, valeur juste (v, x), [erreurs])], variation et case comptées depuis 0
# ---------------------------------------------------------------------------------------------

ERREURS = {
    'fc2ea212': [
        (0, 0, lambda v, x: (v['a'] - 1) * E_ ** v['a'] + 1, [
            E('{{if:a==1|e|{{a}}e^{ {{a}} }}}', M_IPP_OUBLI, 'Seconde intégrale oubliée',
              lambda v, x: v['a'] * E_ ** v['a']),
            E('{{eval:a+1}}e^{ {{a}} }-1', M_IPP_SIGNE, 'Signe', lambda v, x: (v['a'] + 1) * E_ ** v['a'] - 1),
            E('{{if:a==1|0|{{if:a==2|e^{2}|{{eval:a-1}}e^{ {{a}} }}}}}', M_IPP_BORNE_0, 'Valeur en 0 oubliée',
              lambda v, x: (v['a'] - 1) * E_ ** v['a']),
        ]),
        (1, 0, lambda v, x: 1, [
            E('e', M_IPP_OUBLI, 'Seconde intégrale oubliée', lambda v, x: E_),
            E('0', M_IPP_BORNE_1, 'Valeur en 1 oubliée', lambda v, x: 0),
            E('-1+2e', M_IPP_SIGNE, 'Signe', lambda v, x: 2 * E_ - 1),
        ]),
        (2, 0, lambda v, x: (E_ ** 2 + 1) / 4, [
            E('\\frac{e^2}{2}', M_IPP_OUBLI, 'Seconde intégrale oubliée', lambda v, x: E_ ** 2 / 2),
            E('\\frac{e^2}{4}', M_IPP_BORNE_1_BIS, 'Valeur en 1 oubliée', lambda v, x: E_ ** 2 / 4),
            E('\\frac{3e^2-1}{4}', M_IPP_SIGNE, 'Signe', lambda v, x: (3 * E_ ** 2 - 1) / 4),
        ]),
        (3, 0, lambda v, x: 1 - 2 / E_, [
            E('-\\frac{2}{e}', M_IPP_BORNE_0, 'Valeur en 0 oubliée', lambda v, x: -2 / E_),
            E('\\frac{2}{e}-1', M_IPP_EXP_MOINS, "Primitive de l'exponentielle de −x", lambda v, x: 2 / E_ - 1),
            E('-\\frac{1}{e}', M_IPP_OUBLI, 'Seconde intégrale oubliée', lambda v, x: -1 / E_),
        ]),
    ],
    'e68152f7': [
        (0, 0, lambda v, x: v['k'] * v['p'] + v['m'] * v['q'], [
            E('{{eval:p+m*q}}', M_LIN_K, 'Coefficient de f oublié', lambda v, x: v['p'] + v['m'] * v['q']),
            # kp + q vaut la bonne réponse quand m = 1, et p + mq quand (k − 1)p = (m − 1)q
            E('{{eval:k*p+q}}', M_LIN_M, 'Coefficient de g oublié', lambda v, x: v['k'] * v['p'] + v['q'],
              ('m!=1 && (k-1)*p!=(m-1)*q',
               lambda v: v['m'] != 1 and (v['k'] - 1) * v['p'] != (v['m'] - 1) * v['q'], 0)),
            # k(p + q) vaut la bonne réponse quand m = k, et p + mq quand (k − 1)p = (m − k)q
            E('{{eval:k*(p+q)}}', M_LIN_FACT, 'Coefficient de f mis en facteur',
              lambda v, x: v['k'] * (v['p'] + v['q']),
              ('m!=k && (k-1)*p!=(m-k)*q',
               lambda v: v['m'] != v['k'] and (v['k'] - 1) * v['p'] != (v['m'] - v['k']) * v['q'], 0)),
        ]),
        (1, 0, lambda v, x: v['t'] - v['p'], [
            E('{{eval:t+p}}', M_LIN_PLUS, 'Somme au lieu de différence', lambda v, x: v['t'] + v['p']),
            E('{{eval:p-t}}', M_LIN_SENS, "Différence à l'envers", lambda v, x: v['p'] - v['t']),
            # t vaut p − t quand p = 2t
            E('{{eval:t}}', M_LIN_OUBLI_F, 'Intégrale de f non retirée', lambda v, x: v['t'],
              ('2*t!=p', lambda v: 2 * v['t'] != v['p'], 0)),
        ]),
        # ∫c = c vaut la bonne réponse quand b − a = 1 (a = 1, b = 2) : la première erreur s'écrit alors k(p + c), qui
        # ne vaut ni la bonne réponse (k ⩾ 2, c ≠ 0) ni kp + c ; son message suit le même {{if}}. Elle est donc
        # valide sur tous les tirages, et les deux autres se replient sur elle.
        (2, 0, lambda v, x: v['k'] * v['p'] + v['c'] * (v['b'] - v['a']), [
            E('{{if:b-a!=1|{{eval:k*p+c}}|{{eval:k*(p+c)}}}}', '{{if:b-a!=1|' + M_CST + '|' + M_CST_K + '}}',
              'Intégrale de c égale à c (coefficient mis en facteur si b − a = 1)',
              lambda v, x: v['k'] * v['p'] + v['c'] if v['b'] - v['a'] != 1 else v['k'] * (v['p'] + v['c'])),
            # k(p + c) vaut la bonne réponse quand k = b − a, et la première erreur quand b − a = 1
            E('{{eval:k*(p+c)}}', M_CST_K, 'Coefficient de f mis en facteur', lambda v, x: v['k'] * (v['p'] + v['c']),
              ('k!=b-a && b-a!=1', lambda v: v['k'] != v['b'] - v['a'] and v['b'] - v['a'] != 1, 0)),
            # kp + cb vaut la bonne réponse quand a = 0, et k(p + c) quand b = k (première ou deuxième erreur)
            E('{{eval:k*p+c*b}}', M_CST_BORNE, 'Borne du bas oubliée', lambda v, x: v['k'] * v['p'] + v['c'] * v['b'],
              ('a!=0 && b!=k', lambda v: v['a'] != 0 and v['b'] != v['k'], 0)),
        ]),
    ],
    'fafe2d94': [
        (0, 0, lambda v, x: E_ / (v['n'] + 1), [
            E('\\dfrac{e}{{{eval:n}}}', M_MAJ_ANCIEN, "Divisé par l'ancien exposant", lambda v, x: E_ / v['n']),
            E('e', M_MAJ_PAR_1, 'Puissance majorée par 1', lambda v, x: E_),
            E('\\dfrac{1}{{{eval:n+1}}}', M_MAJ_E_OUBLI, 'Facteur e oublié', lambda v, x: 1 / (v['n'] + 1)),
        ]),
        (1, 0, lambda v, x: v['b'] ** 2 / 2, [
            E('{{eval:b^2}}', M_MAJ_DIV2, 'Division par 2 oubliée', lambda v, x: v['b'] ** 2),
            # b vaut la bonne réponse quand b = 2
            E('{{eval:b}}', M_MAJ_INT_1, 'Intégré 1 au lieu de x', lambda v, x: v['b'],
              ('b!=2', lambda v: v['b'] != 2, 0)),
            E('{{eval:(b+1)^2/2}}', M_MAJ_1_PLUS_X, 'Intégré 1 + x', lambda v, x: (v['b'] + 1) ** 2 / 2),
        ]),
        (2, 0, lambda v, x: 2 / 3, [
            E('\\dfrac{1}{3}', M_MIN_OUBLI_1, 'Le 1 oublié', lambda v, x: 1 / 3),
            E('\\dfrac{4}{3}', M_MIN_SIGNE, 'Signe', lambda v, x: 4 / 3),
            E('0', M_MIN_DIV3, 'Division par 3 oubliée', lambda v, x: 0),
        ]),
    ],
    '6035aa61': [
        (0, 0, lambda v, x: 1 / (v['k'] + 1), [
            E('\\dfrac{1}{{{eval:k}}}', M_SUITE_ANCIEN, "Divisé par l'ancien exposant", lambda v, x: 1 / v['k']),
            E('1', M_SUITE_DIV, 'Division oubliée', lambda v, x: 1),
            E('{{eval:k}}', M_SUITE_DERIVE, "Dérivé au lieu d'intégrer", lambda v, x: v['k']),
        ]),
        (2, 0, lambda v, x: suite_i(v['m'], -1, lambda n: n + 1), [
            E('{{if:m==1|-1+2e}}{{if:m==2|-2+5e}}{{if:m==3|-6+16e}}', M_REL_SIGNE, 'Signe de la relation',
              lambda v, x: suite_i(v['m'], 1, lambda n: n + 1)),
            # Facteur oublié : sans effet pour m = 1 (le facteur vaut 1)
            E('{{if:m==2|e-1}}{{if:m==3|1}}', M_REL_FACTEUR, 'Facteur n + 1 oublié',
              lambda v, x: suite_i(v['m'], -1, lambda n: 1),
              ('m!=1', lambda v: v['m'] != 1, 0)),
            E('{{if:m==1|e}}{{if:m==2|0}}{{if:m==3|e}}', M_REL_INDICE, 'Facteur n au lieu de n + 1',
              lambda v, x: suite_i(v['m'], -1, lambda n: n)),
        ]),
        (3, 0, lambda v, x: suite_j(v['m'], 1, 1, 0), [
            E('{{if:m==1|\\ln 2-1}}{{if:m==2|\\ln 2-\\dfrac{3}{2}}}', M_J_SIGNE, 'Signes',
              lambda v, x: suite_j(v['m'], 1, -1, 0)),
            E('{{if:m==1|1+\\ln 2}}{{if:m==2|\\dfrac{3}{2}+\\ln 2}}', M_J_AJOUTE, 'Terme précédent ajouté',
              lambda v, x: suite_j(v['m'], -1, 1, 0)),
            E('{{if:m==1|\\dfrac{1}{2}-\\ln 2}}{{if:m==2|\\ln 2-\\dfrac{1}{6}}}', M_J_INDICE, '1 sur (n + 2)',
              lambda v, x: suite_j(v['m'], 1, 1, 1)),
        ]),
    ],
    'c9cd3e4e': [
        # s sans × h vaut la bonne réponse quand h = 1 (B = n = 2) et la somme à droite quand B = 1, n = 2 : active
        # pour n = 4 seulement
        (0, 0, lambda v, x: v['B'] ** 3 * (4 * v['n'] ** 2 - 1) / (12 * v['n'] ** 2), [
            E('{{eval:B^3*(n-1)*(2*n-1)/(6*n^2)}}', M_PY_GAUCHE, 'Rectangles à gauche',
              lambda v, x: v['B'] ** 3 * (v['n'] - 1) * (2 * v['n'] - 1) / (6 * v['n'] ** 2)),
            E('{{eval:B^3*(n+1)*(2*n+1)/(6*n^2)}}', M_PY_DROITE, 'Rectangles à droite',
              lambda v, x: v['B'] ** 3 * (v['n'] + 1) * (2 * v['n'] + 1) / (6 * v['n'] ** 2)),
            E('{{eval:B^2*(4*n^2-1)/(12*n)}}', M_PY_SANS_H, 'Somme non multipliée par h',
              lambda v, x: v['B'] ** 2 * (4 * v['n'] ** 2 - 1) / (12 * v['n']),
              ('n==4', lambda v: v['n'] == 4, 0)),
        ]),
    ],
    '22f0fe4b': [
        # Pour a = 1, a²/n et a/n valent la bonne réponse : a³ (toujours valide) en premier, repli sur elle
        (1, 0, lambda v, x: v['a'] ** 3 / x, [
            E('{{eval:a^3}}', M_ADJ_N, 'Division par n oubliée', lambda v, x: v['a'] ** 3),
            E('\\frac{{{eval:a^2}}}{n}', M_ADJ_A2, 'Facteur a oublié', lambda v, x: v['a'] ** 2 / x,
              ('a!=1', lambda v: v['a'] != 1, 0)),
            E('\\frac{{{eval:a}}}{n}', M_ADJ_A, 'Image de a oubliée', lambda v, x: v['a'] / x,
              ('a!=1', lambda v: v['a'] != 1, 0)),
        ]),
        # Pour a = 1, 10ᵖ et a²·10ᵖ valent la bonne réponse : a³·10ᵖ⁻¹ (toujours valide) en premier
        (2, 0, lambda v, x: v['a'] ** 3 * 10 ** v['p'], [
            E('{{eval:a^3*10^(p-1)}}', M_SEUIL_PUISS, 'Puissance de 10 décalée',
              lambda v, x: v['a'] ** 3 * 10 ** (v['p'] - 1)),
            E('{{eval:10^p}}', M_SEUIL_NUM, 'Numérateur oublié', lambda v, x: 10 ** v['p'],
              ('a!=1', lambda v: v['a'] != 1, 0)),
            E('{{eval:a^2*10^p}}', M_SEUIL_A2, 'a au carré au lieu de a au cube', lambda v, x: v['a'] ** 2 * 10 ** v['p'],
              ('a!=1', lambda v: v['a'] != 1, 0)),
        ]),
        # Pour a = 1, a²/3 vaut la bonne réponse : en dernier, repli sur a³
        (3, 0, lambda v, x: v['a'] ** 3 / 3, [
            E('{{eval:a^3}}', M_AIRE_DIV3, 'Division par 3 oubliée', lambda v, x: v['a'] ** 3),
            E('{{eval:a^3/2}}', M_AIRE_DIV2, 'Divisé par 2', lambda v, x: v['a'] ** 3 / 2),
            E('{{eval:a^2/3}}', M_AIRE_CARRE, 'a au carré au lieu de a au cube', lambda v, x: v['a'] ** 2 / 3,
              ('a!=1', lambda v: v['a'] != 1, 0)),
        ]),
    ],
    'a4fab858': [
        # Deux erreurs seulement par case (validé en phase 0)
        (1, 0, lambda v, x: v['N'] + 1, [
            E('{{eval:N}}', M_H_DERNIER, 'Logarithme de N', lambda v, x: v['N']),
            E('{{eval:N-1}}', M_H_COMPTE, 'Logarithme de N − 1', lambda v, x: v['N'] - 1),
        ]),
        (2, 0, lambda v, x: 1, [
            E('0', M_H_UN_OUBLI, 'Premier terme oublié', lambda v, x: 0),
            E('\\frac{1}{{{eval:N}}}', M_H_DERNIER_TERME, 'Dernier terme retiré', lambda v, x: 1 / v['N']),
        ]),
        (3, 0, lambda v, x: 1, [
            E('0', M_LIM_0, 'Limite 0', lambda v, x: 0),
            E('+\\infty', M_LIM_INF, 'Limite infinie', lambda v, x: INF),
        ]),
    ],
}

# Conditions des modèles, en Python (le balayage les respecte)
CONDITIONS = {
    ('e68152f7', 1): lambda v: v['t'] != v['p'],
}

# Specs : id8 → [(variation, variables, réponses, message)]
V_E6_0 = {'a': 0, 'b': 3, 'k': 2, 'm': -1, 'p': 3, 'q': 4}
V_E6_1 = {'a': 0, 'b': 3, 'p': 2, 't': 5}
V_E6_2 = {'a': -1, 'b': 3, 'c': 4, 'k': 2, 'p': 3}
V_E6_2_B = {'a': 1, 'b': 2, 'c': 4, 'k': 3, 'p': 3}
V_C9 = {'B': 1, 'h': '1/4', 'n': 4, 'r': '21/64'}
SPECS = {
    'fc2ea212': [
        (0, {'a': 2}, ['2e^2'], M_IPP_OUBLI), (0, {'a': 2}, ['3e^2-1'], M_IPP_SIGNE),
        (0, {'a': 2}, ['e^2'], M_IPP_BORNE_0),
        (1, {}, ['e'], M_IPP_OUBLI), (1, {}, ['0'], M_IPP_BORNE_1), (1, {}, ['2e-1'], M_IPP_SIGNE),
        (2, {}, ['\\frac{e^2}{2}'], M_IPP_OUBLI), (2, {}, ['\\frac{e^2}{4}'], M_IPP_BORNE_1_BIS),
        (2, {}, ['\\frac{3e^2-1}{4}'], M_IPP_SIGNE),
        (3, {}, ['-\\frac{2}{e}'], M_IPP_BORNE_0), (3, {}, ['\\frac{2}{e}-1'], M_IPP_EXP_MOINS),
        (3, {}, ['-\\frac{1}{e}'], M_IPP_OUBLI),
    ],
    'e68152f7': [
        (0, V_E6_0, ['-1'], M_LIN_K), (0, V_E6_0, ['10'], M_LIN_M), (0, V_E6_0, ['14'], M_LIN_FACT),
        (1, V_E6_1, ['7'], M_LIN_PLUS), (1, V_E6_1, ['-3'], M_LIN_SENS), (1, V_E6_1, ['5'], M_LIN_OUBLI_F),
        (2, V_E6_2, ['10'], M_CST), (2, V_E6_2, ['14'], M_CST_K), (2, V_E6_2, ['18'], M_CST_BORNE),
        # b − a = 1 : la première erreur s'écrit k(p + c), avec son message
        (2, V_E6_2_B, ['21'], M_CST_K), (2, V_E6_2_B, ['17'], M_CST_BORNE),
    ],
    'fafe2d94': [
        (0, {'n': 3}, ['\\dfrac{e}{3}'], M_MAJ_ANCIEN), (0, {'n': 3}, ['e'], M_MAJ_PAR_1),
        (0, {'n': 3}, ['\\dfrac{1}{4}'], M_MAJ_E_OUBLI),
        (1, {'b': 4}, ['16'], M_MAJ_DIV2), (1, {'b': 4}, ['4'], M_MAJ_INT_1),
        (1, {'b': 4}, ['\\frac{25}{2}'], M_MAJ_1_PLUS_X),
        (2, {}, ['\\dfrac{1}{3}'], M_MIN_OUBLI_1), (2, {}, ['\\dfrac{4}{3}'], M_MIN_SIGNE), (2, {}, ['0'], M_MIN_DIV3),
    ],
    '6035aa61': [
        (0, {'k': 3}, ['\\dfrac{1}{3}'], M_SUITE_ANCIEN), (0, {'k': 3}, ['1'], M_SUITE_DIV),
        (0, {'k': 3}, ['3'], M_SUITE_DERIVE),
        (2, {'m': 2}, ['5e-2'], M_REL_SIGNE), (2, {'m': 2}, ['e-1'], M_REL_FACTEUR), (2, {'m': 2}, ['0'], M_REL_INDICE),
        (3, {'m': 1}, ['\\ln 2-1'], M_J_SIGNE), (3, {'m': 1}, ['1+\\ln 2'], M_J_AJOUTE),
        (3, {'m': 1}, ['\\frac{1}{2}-\\ln 2'], M_J_INDICE),
    ],
    'c9cd3e4e': [
        (0, V_C9, ['\\frac{7}{32}'], M_PY_GAUCHE), (0, V_C9, ['\\frac{15}{32}'], M_PY_DROITE),
        (0, V_C9, ['\\frac{21}{16}'], M_PY_SANS_H),
    ],
    '22f0fe4b': [
        (1, {'a': 2}, ['8'], M_ADJ_N), (1, {'a': 2}, ['\\frac{4}{n}'], M_ADJ_A2), (1, {'a': 2}, ['\\frac{2}{n}'], M_ADJ_A),
        (2, {'a': 2, 'p': 2}, ['80'], M_SEUIL_PUISS), (2, {'a': 2, 'p': 2}, ['100'], M_SEUIL_NUM),
        (2, {'a': 2, 'p': 2}, ['400'], M_SEUIL_A2),
        (3, {'a': 3}, ['27'], M_AIRE_DIV3), (3, {'a': 3}, ['\\frac{27}{2}'], M_AIRE_DIV2), (3, {'a': 3}, ['3'], M_AIRE_CARRE),
    ],
    'a4fab858': [
        (1, {'N': 12}, ['12'], M_H_DERNIER), (1, {'N': 12}, ['11'], M_H_COMPTE),
        (2, {'N': 12}, ['0'], M_H_UN_OUBLI), (2, {'N': 12}, ['\\frac{1}{12}'], M_H_DERNIER_TERME),
        (3, {}, ['0'], M_LIM_0), (3, {}, ['+\\infty'], M_LIM_INF),
    ],
}

# Messages tels que le juge les rend (question:specs, « obtenu ») quand ils diffèrent de l'écrit
RENDUS = {}


def egales(a, b):
    if math.isinf(a) or math.isinf(b):
        return a == b
    return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)


def egales_f(f, g, v):
    return all(egales(f(v, x), g(v, x)) for x in POINTS)


def rang_repli(garde, v):
    repli = garde[2]
    if isinstance(repli, int):
        return repli
    _, fn, si_vrai, si_faux = repli
    return si_vrai if fn(v) else si_faux


def balayage(id8, vi, ci, juste, erreurs, variables):
    """Tous les tirages : chaque erreur active diffère de la bonne réponse et des autres actives ; une erreur
    inactive se replie sur une erreur écrite avant elle et active sur ce tirage."""
    tirees = [var for var in (variables or []) if not var['expression'].startswith('eval:')]
    noms = [var['name'] for var in tirees]
    plages = [plage(var['expression']) for var in tirees]
    n = 0
    for valeurs in itertools.product(*plages):
        v = dict(zip(noms, valeurs))
        if not CONDITIONS.get((id8, vi), lambda t: True)(v):
            continue
        n += 1
        actif = [e['garde'] is None or e['garde'][1](v) for e in erreurs]
        for k, e in enumerate(erreurs):
            if not actif[k]:
                r = rang_repli(e['garde'], v)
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
        if isinstance(repli, int):
            autre = erreurs[repli]['answer']
        else:
            c2, _, si_vrai, si_faux = repli
            autre = '{{if:' + c2 + '|' + erreurs[si_vrai]['answer'] + '|' + erreurs[si_faux]['answer'] + '}}'
        answer = '{{if:' + cond + '|' + e['answer'] + '|' + autre + '}}'
    assert len(answer) <= 500, f'{e["label"]} : {len(answer)} caractères'
    return {'answer': answer, 'message': e['message'], 'label': e['label']}


os.makedirs(SORTIE, exist_ok=True)
for id8, cases in ERREURS.items():
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        m = copy.deepcopy(json.load(f))
    for vi, ci, juste, erreurs in cases:
        variation = m['variations'][vi]
        n = balayage(id8, vi, ci, juste, erreurs, variation.get('variables'))
        print(f'{id8} v{vi} case {ci} : {len(erreurs)} erreurs, {n} tirages balayés')
        blank = variation['blanks'][ci]
        assert not blank.get('expectedErrors'), f'{id8} v{vi} case {ci} a déjà des erreurs prévues'
        blank['expectedErrors'] = [ecriture(e, erreurs) for e in erreurs]
    m['testSpecs'] = m.get('testSpecs', []) + [spec_json(*s) for s in SPECS[id8]]
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles écrits dans', SORTIE)
