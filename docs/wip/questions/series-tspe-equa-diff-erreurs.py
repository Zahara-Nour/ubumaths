"""Ajoute les erreurs prévues à 5 modèles publiés repris dans les séries du chapitre des équations différentielles
et primitives (Tle spé).

Chantier series-tspe-equa-diff. Phase 0 validée par David (journal, « Erreurs prévues des 5 publiés »). Source :
l'instantané de prod `scripts/questions/tspe-series-equa-diff-publies/` ; sortie :
`scripts/questions/tspe-series-equa-diff-erreurs/`.

Seuls changent : `expectedErrors` des cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message, ajoutée à la fin). Rien d'autre.

Messages sans formule (une exponentielle s'écrit en mots), pour qu'ils ne soient pas réécrits à la résolution.
Chaque erreur est vérifiée sur TOUS les tirages possibles (énumération des variables, conditions comprises, plus bas) :
elle ne doit égaler ni la bonne réponse ni une autre erreur de la case. Une erreur qui coïnciderait sur quelques
tirages est gardée par un `{{if:…}}` (`garde`, voir `E`) ou écartée (dit dans le commentaire de la case).

Usage : python3 docs/wip/questions/series-tspe-equa-diff-erreurs.py
"""
import copy
import itertools
import json
import math
import os

SOURCE = 'scripts/questions/tspe-series-equa-diff-publies'
SORTIE = 'scripts/questions/tspe-series-equa-diff-erreurs'

# Points où l'on compare les fonctions (réponses fonctions de x) ; une réponse nombre ignore x
POINTS = (0.3, 0.7, 1.1, -0.45)


def E(answer, message, label, valeur, garde=None):
    """Erreur prévue : écriture du modèle, message, étiquette, valeur Python (v, x) pour le balayage, garde
    facultative (écriture de la condition, fonction Python de v, rang d'une erreur écrite AVANT). Hors de la garde,
    l'erreur prend la valeur de cette erreur antérieure : doublon inerte (la première erreur trouvée l'emporte, et le
    QCM tiré des erreurs écarte les doublons de valeur) ; une réponse vide serait jugée « empty »."""
    return {'answer': answer, 'message': message, 'label': label, 'valeur': valeur, 'garde': garde}


def premier(c, mon):
    """Premier terme, coefficient jamais nul."""
    return (f'{{{{if:{c}==1|{mon}}}}}{{{{if:{c}==-1|-{mon}}}}}'
            f'{{{{if:{c}!=1 && {c}!=-1|{{{{eval:{c}}}}}{mon}}}}}')


def suivant(c, mon):
    """Terme suivant, avec son signe ; rien si le coefficient est nul."""
    return (f'{{{{if:{c}==1|+{mon}}}}}{{{{if:{c}==-1|-{mon}}}}}'
            f'{{{{if:{c}>0 && {c}!=1|+{{{{eval:{c}}}}}{mon}}}}}{{{{if:{c}<0 && {c}!=-1|{{{{eval:{c}}}}}{mon}}}}}')


def constante(c):
    """Constante, avec son signe ; rien si elle est nulle."""
    return f'{{{{if:{c}>0|+{{{{eval:{c}}}}}}}}}{{{{if:{c}<0|{{{{eval:{c}}}}}}}}}'


def plage(expr):
    """Valeurs d'une variable du modèle : `a..b` ou `a..b;±`."""
    bornes, _, signe = expr.partition(';')
    a, b = (int(t) for t in bornes.split('..'))
    vals = list(range(a, b + 1))
    return sorted(set(vals + [-t for t in vals])) if signe == '±' else vals


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

M_K_U_OUBLIE = 'Dérive F : la dérivée de u fait apparaître u′, ici le coefficient de x. Il faut aussi diviser par lui.'
M_K_MULTIPLIE = 'Il faut diviser le coefficient, pas le multiplier : dérive F et compare avec f.'
M_K_ANCIEN = "On divise par le nouvel exposant, pas par l'ancien : dérive F et compare avec f."
M_K_EXPOSANT = "Tu as oublié de diviser par le nouvel exposant : dérive F, l'exposant descend devant."
M_K_2X = 'Dérive F : la dérivée de x au carré plus m est 2 fois x. Il faut aussi diviser par 2.'
M_K_2X_SIN = 'Dérive F : la dérivée de sinus de x au carré fait apparaître 2 fois x. Il faut diviser par 2.'
M_K_SIGNE_COS = 'Une primitive de u′ fois cosinus de u est sinus de u, sans signe moins : dérive F pour vérifier.'
M_K_SIGNE_U2 = 'Une primitive de u′ sur u au carré est moins 1 sur u : dérive F, le signe ne va pas.'
M_K_U2_OUBLIE = 'Dérive F : la dérivée de 1 sur u fait apparaître u′, ici le coefficient de x. Il faut diviser par lui.'

M_W_MULTIPLIE = 'La dérivée fait apparaître ω : pour le compenser, on divise par ω, on ne multiplie pas.'
M_W_OUBLIE = 'Dérive ton résultat : la dérivée fait apparaître ω, il faut diviser par lui.'
M_SIGNE_COS = 'Une primitive de cosinus est sinus, sans signe moins : dérive ton résultat pour vérifier.'
M_SIGNE_SIN = 'Une primitive de sinus est moins cosinus : dérive ton résultat, le signe ne va pas.'
M_COS_0 = 'En 0, cosinus vaut 1, pas 0 : recalcule la constante avec la condition.'
M_SIN_0 = 'En 0, sinus vaut 0, pas 1 : recalcule la constante avec la condition.'
M_CONDITION = "Tu as oublié la condition de l'énoncé : ajoute la constante qui la vérifie."

M_OMEGA = 'Chaque dérivation fait apparaître ω : en dérivant deux fois, on obtient ω au carré.'
M_MOINS_OMEGA2 = 'La dérivée seconde vaut moins ω au carré fois f : pour obtenir 0, on ajoute ω au carré fois f.'
M_UN = "C'est le cas de cosinus de x et sinus de x : ici, chaque dérivation fait apparaître ω."
M_SIGNE_INVERSE = "La dérivée de 1 sur f est moins f′ sur f au carré : n'oublie pas le signe moins."
M_ECHANGE = 'Tu as échangé les deux nombres : le coefficient de g vient du terme en f, la constante du terme en f au carré.'
M_K_COEFF_G = 'Le coefficient de g ne contient pas K : développe moins f′ sur f au carré terme à terme.'
M_K_OUBLIE = 'Développe moins f′ sur f au carré : le terme constant est divisé par K.'
M_F0_EXP_0 = "En 0, l'exponentielle vaut 1, pas 0 : le dénominateur ne vaut pas 1."
M_F0_UN_OUBLIE = "En 0, l'exponentielle vaut 1 : le dénominateur est 1 plus le coefficient, pas le coefficient seul."
M_F0_NUMERATEUR = "Tu as oublié le numérateur de f : en 0, f vaut K divisé par le dénominateur."
M_LIM_0 = "Quand t tend vers plus l'infini, l'exponentielle tend vers 0 : le dénominateur tend vers 1, pas vers l'infini."
M_LIM_F0 = "C'est la valeur en 0. Quand t tend vers plus l'infini, l'exponentielle tend vers 0 : le dénominateur tend vers 1."

M_C_Y0 = "La constante n'est pas la valeur imposée : h en 0 vaut la constante plus g en 0. Retire g en 0."
M_G_OUBLIEE = 'Les solutions sont la constante fois une exponentielle, plus la solution particulière g : tu as oublié g.'
M_SIGNE_C = 'Vérifie le signe de la constante : h en 0 vaut la constante plus g en 0, isole la constante.'
M_EXP_MOINS = "Les solutions de l'équation sans second membre ont l'exponentielle de a x, pas celle de moins a x."

# ---------------------------------------------------------------------------------------------
# Écritures
# ---------------------------------------------------------------------------------------------

W = '{{eval:w}}'
SIN_W = '\\sin(' + W + 'x)'
COS_W = '\\cos(' + W + 'x)'
FRAC_W = '\\frac{1}{' + W + '}'
SIN_X = '\\sin(x)'
COS_X = '\\cos(x)'
EAX = 'e^{' + premier('a', 'x') + '}'
EMAX = 'e^{' + premier('-a', 'x') + '}'
PXQ = suivant('p', 'x') + constante('q')
# e02fb162 v0 : a vaut ±2 ou ±3, jamais ±1 : coefficient écrit sans `{{if}}` (réponse sous 500 caractères)
EAX0 = 'e^{ {{eval:a}}x}'
EMAX0 = 'e^{ {{eval:-a}}x}'

exp, sin, cos = math.exp, math.sin, math.cos

# ---------------------------------------------------------------------------------------------
# Erreurs : id8 → [(variation, case, valeur juste (v, x), [erreurs])], variation et case comptées depuis 0
# ---------------------------------------------------------------------------------------------

ERREURS = {
    'e332140f': [
        # 1/a (exposant oublié) écarté : égale 1/(n+1) quand a = n + 1 et a/(n+1) quand a² = n + 1.
        (0, 0, lambda v, x: 1 / (v['a'] * (v['n'] + 1)), [
            E('{{eval:1/(n+1)}}', M_K_U_OUBLIE, 'Facteur de u′ oublié', lambda v, x: 1 / (v['n'] + 1)),
            E('{{eval:a/(n+1)}}', M_K_MULTIPLIE, 'Multiplié au lieu de divisé', lambda v, x: v['a'] / (v['n'] + 1)),
            E('{{eval:1/(a*n)}}', M_K_ANCIEN, "Divisé par l'ancien exposant", lambda v, x: 1 / (v['a'] * v['n'])),
        ]),
        # 2c/(n+1) (multiplié) écarté : égale c/2 quand n = 3.
        (1, 0, lambda v, x: v['c'] / (2 * (v['n'] + 1)), [
            E('{{eval:c/2}}', M_K_EXPOSANT, 'Nouvel exposant oublié', lambda v, x: v['c'] / 2),
            E('{{eval:c/(n+1)}}', M_K_2X, 'Facteur 2 oublié', lambda v, x: v['c'] / (v['n'] + 1)),
            E('{{eval:c/(2*n)}}', M_K_ANCIEN, "Divisé par l'ancien exposant", lambda v, x: v['c'] / (2 * v['n'])),
        ]),
        (2, 0, lambda v, x: v['c'] / 2, [
            E('{{eval:c}}', M_K_2X_SIN, 'Facteur 2 oublié', lambda v, x: v['c']),
            E('{{eval:2*c}}', M_K_MULTIPLIE, 'Multiplié au lieu de divisé', lambda v, x: 2 * v['c']),
            E('{{eval:-c/2}}', M_K_SIGNE_COS, 'Signe', lambda v, x: -v['c'] / 2),
        ]),
        (3, 0, lambda v, x: -v['c'] / v['a'], [
            E('{{eval:c/a}}', M_K_SIGNE_U2, 'Signe', lambda v, x: v['c'] / v['a']),
            E('{{eval:-c}}', M_K_U2_OUBLIE, 'Facteur de u′ oublié', lambda v, x: -v['c']),
            E('{{eval:-a*c}}', M_K_MULTIPLIE, 'Multiplié au lieu de divisé', lambda v, x: -v['a'] * v['c']),
        ]),
    ],
    '264b9c11': [
        (0, 0, lambda v, x: sin(v['w'] * x) / v['w'], [
            E(W + SIN_W, M_W_MULTIPLIE, 'ω multiplié', lambda v, x: v['w'] * sin(v['w'] * x)),
            E(SIN_W, M_W_OUBLIE, 'ω oublié', lambda v, x: sin(v['w'] * x)),
            E('-' + FRAC_W + SIN_W, M_SIGNE_COS, 'Signe', lambda v, x: -sin(v['w'] * x) / v['w']),
        ]),
        (1, 0, lambda v, x: (1 - cos(v['w'] * x)) / v['w'], [
            E('-' + FRAC_W + COS_W, M_COS_0, 'cos 0 = 1 oublié', lambda v, x: -cos(v['w'] * x) / v['w']),
            E(FRAC_W + COS_W + '-' + FRAC_W, M_SIGNE_SIN, 'Signe', lambda v, x: (cos(v['w'] * x) - 1) / v['w']),
            E('-' + W + COS_W + '+' + W, M_W_MULTIPLIE, 'ω multiplié', lambda v, x: v['w'] * (1 - cos(v['w'] * x))),
            E('-' + COS_W + '+1', M_W_OUBLIE, 'ω oublié', lambda v, x: 1 - cos(v['w'] * x)),
        ]),
    ],
    '23402520': [
        # Condition oubliée gardée : elle égale la bonne réponse quand y0 = 0, et « sin 0 = 1 » quand y0 = a.
        (0, 0, lambda v, x: v['a'] * sin(x) + v['y0'], [
            E(premier('-a', SIN_X) + constante('y0'), M_SIGNE_COS, 'Signe', lambda v, x: -v['a'] * sin(x) + v['y0']),
            E(premier('a', SIN_X) + constante('y0-a'), M_SIN_0, 'sin 0 = 1', lambda v, x: v['a'] * sin(x) + v['y0'] - v['a']),
            E(premier('a', SIN_X), M_CONDITION, 'Condition oubliée', lambda v, x: v['a'] * sin(x),
              ('y0!=0 && y0!=a', lambda v: v['y0'] != 0 and v['y0'] != v['a'], 1)),
        ]),
        # Condition oubliée gardée : elle égale « cos 0 = 1 oublié » quand y0 = 0.
        (1, 0, lambda v, x: -v['a'] * cos(x) + v['y0'] + v['a'], [
            E(premier('a', COS_X) + constante('y0-a'), M_SIGNE_SIN, 'Signe', lambda v, x: v['a'] * cos(x) + v['y0'] - v['a']),
            E(premier('-a', COS_X) + constante('y0'), M_COS_0, 'cos 0 = 1 oublié', lambda v, x: -v['a'] * cos(x) + v['y0']),
            E(premier('-a', COS_X), M_CONDITION, 'Condition oubliée', lambda v, x: -v['a'] * cos(x),
              ('y0!=0', lambda v: v['y0'] != 0, 1)),
        ]),
    ],
    '90ddb100': [
        # 2ω écarté : égale ω² quand ω = 2.
        (1, 0, lambda v, x: v['w'] ** 2, [
            E('{{eval:w}}', M_OMEGA, 'ω au lieu de ω²', lambda v, x: v['w']),
            E('{{eval:-w^2}}', M_MOINS_OMEGA2, '−ω²', lambda v, x: -v['w'] ** 2),
            E('1', M_UN, 'ω oublié', lambda v, x: 1),
        ]),
        (2, 0, lambda v, x: -v['r'], [
            E('{{eval:r}}', M_SIGNE_INVERSE, 'Signe', lambda v, x: v['r']),
            E('{{eval:r/K}}', M_ECHANGE, 'Nombres échangés', lambda v, x: v['r'] / v['K']),
            E('{{eval:-r/K}}', M_K_COEFF_G, 'K mal placé', lambda v, x: -v['r'] / v['K']),
        ]),
        (2, 1, lambda v, x: v['r'] / v['K'], [
            E('{{eval:-r/K}}', M_SIGNE_INVERSE, 'Signe', lambda v, x: -v['r'] / v['K']),
            E('{{eval:-r}}', M_ECHANGE, 'Nombres échangés', lambda v, x: -v['r']),
            E('{{eval:r}}', M_K_OUBLIE, 'K oublié', lambda v, x: v['r']),
        ]),
        # K/c gardée : elle égale K (e⁰ = 0) quand c = 1.
        (3, 0, lambda v, x: v['m'], [
            E('{{eval:K}}', M_F0_EXP_0, 'e⁰ = 0', lambda v, x: v['K']),
            E('{{eval:K/c}}', M_F0_UN_OUBLIE, 'Le 1 oublié', lambda v, x: v['K'] / v['c'],
              ('c!=1', lambda v: v['c'] != 1, 0)),
            E('{{eval:1/(1+c)}}', M_F0_NUMERATEUR, 'Numérateur oublié', lambda v, x: 1 / (1 + v['c'])),
        ]),
        # Deux erreurs seulement : une troisième limite d'élève (plus l'infini) n'est pas un nombre de la case.
        (3, 1, lambda v, x: v['K'], [
            E('0', M_LIM_0, 'Limite 0', lambda v, x: 0),
            E('{{eval:m}}', M_LIM_F0, 'Valeur en 0', lambda v, x: v['m']),
        ]),
    ],
    'e02fb162': [
        # « C = y0 » gardée (en dernier) : elle égale la bonne réponse quand q = 0, « signe de C » quand q = 2 y0 ; y0 = 0
        # aussi écarté (coefficient nul, écriture trop longue sinon). Hors garde : valeur de « g oubliée ».
        (0, 0, lambda v, x: (v['y0'] - v['q']) * exp(v['a'] * x) + v['p'] * x + v['q'], [
            E('{{if:y0==0|0}}{{if:y0!=0|' + premier('y0', EAX0) + '}}', M_G_OUBLIEE, 'g oubliée',
              lambda v, x: v['y0'] * exp(v['a'] * x)),
            E(premier('q-y0', EAX0) + PXQ, M_SIGNE_C, 'Signe de C',
              lambda v, x: (v['q'] - v['y0']) * exp(v['a'] * x) + v['p'] * x + v['q']),
            E(premier('y0-q', EMAX0) + PXQ, M_EXP_MOINS, 'Exponentielle de −ax',
              lambda v, x: (v['y0'] - v['q']) * exp(-v['a'] * x) + v['p'] * x + v['q']),
            E(premier('y0', EAX0) + PXQ,
              M_C_Y0, 'C = y0', lambda v, x: v['y0'] * exp(v['a'] * x) + v['p'] * x + v['q'],
              ('q!=0 && q!=2*y0 && y0!=0', lambda v: v['q'] != 0 and v['q'] != 2 * v['y0'] and v['y0'] != 0, 0)),
        ]),
        # « C = y0 » sans objet ici : g(0) = 0, elle égale toujours la bonne réponse.
        (1, 0, lambda v, x: (x + v['y0']) * exp(v['a'] * x), [
            E(premier('y0', EAX), M_G_OUBLIEE, 'g oubliée', lambda v, x: v['y0'] * exp(v['a'] * x)),
            E('(x' + constante('-y0') + ')' + EAX, M_SIGNE_C, 'Signe de C',
              lambda v, x: (x - v['y0']) * exp(v['a'] * x)),
            E(premier('y0', EMAX) + '+x' + EAX, M_EXP_MOINS, 'Exponentielle de −ax',
              lambda v, x: v['y0'] * exp(-v['a'] * x) + x * exp(v['a'] * x)),
        ]),
    ],
}

# Conditions des modèles, en Python (le balayage les respecte)
CONDITIONS = {
    ('23402520', 1): lambda v: v['y0'] + v['a'] != 0,
    ('e02fb162', 0): lambda v: v['y0'] != v['q'] and v['p'] - v['a'] * v['q'] != 0,
}
# Variables calculées
CALCULEES = {
    ('90ddb100', 3): lambda v: {**v, 'K': v['m'] * (v['c'] + 1)},
}

# Specs : id8 → [(variation, variables, réponses, message)]
SPECS = {
    'e332140f': [
        (0, {'a': 2, 'b': 1, 'n': 3}, ['\\frac{1}{4}'], M_K_U_OUBLIE),
        (0, {'a': 2, 'b': 1, 'n': 3}, ['\\frac{1}{2}'], M_K_MULTIPLIE),
        (0, {'a': 2, 'b': 1, 'n': 3}, ['\\frac{1}{6}'], M_K_ANCIEN),
        (1, {'c': 3, 'm': 2, 'n': 2}, ['\\frac{3}{2}'], M_K_EXPOSANT),
        (1, {'c': 3, 'm': 2, 'n': 2}, ['1'], M_K_2X),
        (1, {'c': 3, 'm': 2, 'n': 2}, ['\\frac{3}{4}'], M_K_ANCIEN),
        (2, {'c': 3}, ['3'], M_K_2X_SIN), (2, {'c': 3}, ['6'], M_K_MULTIPLIE),
        (2, {'c': 3}, ['-\\frac{3}{2}'], M_K_SIGNE_COS),
        (3, {'a': 2, 'b': 1, 'c': 3}, ['\\frac{3}{2}'], M_K_SIGNE_U2),
        (3, {'a': 2, 'b': 1, 'c': 3}, ['-3'], M_K_U2_OUBLIE),
        (3, {'a': 2, 'b': 1, 'c': 3}, ['-6'], M_K_MULTIPLIE),
    ],
    '264b9c11': [
        (0, {'w': 3}, ['3\\sin(3x)'], M_W_MULTIPLIE), (0, {'w': 3}, ['\\sin(3x)'], M_W_OUBLIE),
        (0, {'w': 3}, ['-\\frac{1}{3}\\sin(3x)'], M_SIGNE_COS),
        (1, {'w': 3}, ['-\\frac{1}{3}\\cos(3x)'], M_COS_0),
        (1, {'w': 3}, ['\\frac{1}{3}\\cos(3x)-\\frac{1}{3}'], M_SIGNE_SIN),
        (1, {'w': 3}, ['-3\\cos(3x)+3'], M_W_MULTIPLIE), (1, {'w': 3}, ['-\\cos(3x)+1'], M_W_OUBLIE),
    ],
    '23402520': [
        (0, {'a': 2, 'y0': 3}, ['-2\\sin(x)+3'], M_SIGNE_COS), (0, {'a': 2, 'y0': 3}, ['2\\sin(x)+1'], M_SIN_0),
        (0, {'a': 2, 'y0': 3}, ['2\\sin(x)'], M_CONDITION),
        (1, {'a': 2, 'y0': 3}, ['2\\cos(x)+1'], M_SIGNE_SIN), (1, {'a': 2, 'y0': 3}, ['-2\\cos(x)+3'], M_COS_0),
        (1, {'a': 2, 'y0': 3}, ['-2\\cos(x)'], M_CONDITION),
    ],
    '90ddb100': [
        (1, {'a': 2, 'b': 1, 'w': 3}, ['3'], M_OMEGA), (1, {'a': 2, 'b': 1, 'w': 3}, ['-9'], M_MOINS_OMEGA2),
        (1, {'a': 2, 'b': 1, 'w': 3}, ['1'], M_UN),
        (2, {'r': 2, 'K': 5}, ['2', '\\frac{2}{5}'], M_SIGNE_INVERSE),
        (2, {'r': 2, 'K': 5}, ['\\frac{2}{5}', '\\frac{2}{5}'], M_ECHANGE),
        (2, {'r': 2, 'K': 5}, ['-\\frac{2}{5}', '\\frac{2}{5}'], M_K_COEFF_G),
        (2, {'r': 2, 'K': 5}, ['-2', '-\\frac{2}{5}'], M_SIGNE_INVERSE),
        (2, {'r': 2, 'K': 5}, ['-2', '-2'], M_ECHANGE),
        (2, {'r': 2, 'K': 5}, ['-2', '2'], M_K_OUBLIE),
        (3, {'r': 1, 'c': 2, 'm': 3, 'K': 9}, ['9', '9'], M_F0_EXP_0),
        (3, {'r': 1, 'c': 2, 'm': 3, 'K': 9}, ['\\frac{9}{2}', '9'], M_F0_UN_OUBLIE),
        (3, {'r': 1, 'c': 2, 'm': 3, 'K': 9}, ['\\frac{1}{3}', '9'], M_F0_NUMERATEUR),
        (3, {'r': 1, 'c': 2, 'm': 3, 'K': 9}, ['3', '0'], M_LIM_0),
        (3, {'r': 1, 'c': 2, 'm': 3, 'K': 9}, ['3', '3'], M_LIM_F0),
    ],
    'e02fb162': [
        (0, {'a': 2, 'p': 1, 'q': 3, 'y0': 5}, ['5e^{2x}+x+3'], M_C_Y0),
        (0, {'a': 2, 'p': 1, 'q': 3, 'y0': 5}, ['5e^{2x}'], M_G_OUBLIEE),
        (0, {'a': 2, 'p': 1, 'q': 3, 'y0': 5}, ['-2e^{2x}+x+3'], M_SIGNE_C),
        (0, {'a': 2, 'p': 1, 'q': 3, 'y0': 5}, ['2e^{-2x}+x+3'], M_EXP_MOINS),
        (1, {'a': 2, 'y0': 3}, ['3e^{2x}'], M_G_OUBLIEE),
        (1, {'a': 2, 'y0': 3}, ['(x-3)e^{2x}'], M_SIGNE_C),
        (1, {'a': 2, 'y0': 3}, ['3e^{-2x}+xe^{2x}'], M_EXP_MOINS),
    ],
}

# Messages tels que le juge les rend (question:specs, « obtenu ») quand ils diffèrent de l'écrit
RENDUS = {}


def egales(f, g, v):
    return all(math.isclose(f(v, x), g(v, x), rel_tol=1e-9, abs_tol=1e-9) for x in POINTS)


def balayage(id8, vi, ci, juste, erreurs, variables):
    """Tous les tirages : aucune erreur (gardée active) n'égale la bonne réponse ni une autre erreur active."""
    noms = [var['name'] for var in variables if not var['expression'].startswith('eval:')]
    plages = [plage(var['expression']) for var in variables if not var['expression'].startswith('eval:')]
    n = 0
    for valeurs in itertools.product(*plages):
        v = dict(zip(noms, valeurs))
        v = CALCULEES.get((id8, vi), lambda t: t)(v)
        if not CONDITIONS.get((id8, vi), lambda t: True)(v):
            continue
        n += 1
        actives = [e for e in erreurs if e['garde'] is None or e['garde'][1](v)]
        for k, e in enumerate(erreurs):
            if e['garde'] is not None and not e['garde'][1](v):
                assert e['garde'][2] < k and erreurs[e['garde'][2]]['garde'] is None, e['label']
        for i, e in enumerate(actives):
            assert not egales(e['valeur'], juste, v), f'{id8} v{vi} c{ci} « {e["label"]} » = juste pour {v}'
            for autre in actives[i + 1:]:
                assert not egales(e['valeur'], autre['valeur'], v), \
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
        cond, _, rang = e['garde']
        answer = '{{if:' + cond + '|' + e['answer'] + '|' + erreurs[rang]['answer'] + '}}'
    return {'answer': answer, 'message': e['message'], 'label': e['label']}


os.makedirs(SORTIE, exist_ok=True)
for id8, cases in ERREURS.items():
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        m = copy.deepcopy(json.load(f))
    for vi, ci, juste, erreurs in cases:
        variation = m['variations'][vi]
        n = balayage(id8, vi, ci, juste, erreurs, variation['variables'])
        print(f'{id8} v{vi} case {ci} : {len(erreurs)} erreurs, {n} tirages balayés')
        blank = variation['blanks'][ci]
        assert not blank.get('expectedErrors'), f'{id8} v{vi} case {ci} a déjà des erreurs prévues'
        blank['expectedErrors'] = [ecriture(e, erreurs) for e in erreurs]
    m['testSpecs'] = m.get('testSpecs', []) + [spec_json(*s) for s in SPECS[id8]]
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles écrits dans', SORTIE)
