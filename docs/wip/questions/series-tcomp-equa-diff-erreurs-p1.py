"""Ajoute les erreurs prévues à 10 modèles publiés repris dans les séries du chapitre des équations différentielles
et primitives (Tle compl.), partie 1.

Chantier series-tcomp-equa-diff. Phase 0 validée par David (journal, « Erreurs prévues des 15 publiés »). Source :
l'instantané de prod `scripts/questions/tcomp-series-equa-diff-publies/` ; sortie :
`scripts/questions/tcomp-series-equa-diff-erreurs/` (même dossier que la partie 2, ids disjoints).

Seuls changent : `expectedErrors` des cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message, ajoutée à la fin). Rien d'autre.

Messages sans formule, pour qu'ils ne soient pas réécrits à la résolution. Une erreur n'est retenue que si elle ne
peut égaler la bonne réponse sur aucun tirage (balayage des tirages) ; d'où, sur quelques cases, moins de trois
erreurs.

Usage : python3 docs/wip/questions/series-tcomp-equa-diff-erreurs-p1.py
"""
import copy
import json
import os

SOURCE = 'scripts/questions/tcomp-series-equa-diff-publies'
SORTIE = 'scripts/questions/tcomp-series-equa-diff-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


# ---------------------------------------------------------------------------------------------
# Gabarits d'écriture : coefficient C (expression des variables) devant un monôme
# ---------------------------------------------------------------------------------------------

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


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

M_DERIVEE = 'Tu as dérivé f : on cherche une fonction F dont la dérivée est f. Dérive ton résultat pour vérifier.'
M_SANS_DIVISER = "L'exposant augmente de 1, et il faut aussi diviser par le nouvel exposant : dérive ton résultat" \
                 ' pour vérifier.'
M_ANCIEN_EXPOSANT = "On divise par le nouvel exposant, pas par l'ancien : dérive ton résultat pour vérifier."
M_CONDITION = "Tu as oublié la condition de l'énoncé : ajoute la constante qui la vérifie."
M_LN_1 = 'ln 1 vaut 0, pas 1 : recalcule la constante avec la condition.'
M_E_0 = 'e puissance 0 vaut 1, pas 0 : recalcule la constante avec la condition.'
M_SIGNE_CONSTANTE = 'Vérifie le signe de la constante : écris la condition, puis isole la constante.'
M_INVERSE_X = 'Une primitive de 1 sur x au carré est moins 1 sur x : dérive ton résultat, le signe ne va pas.'
M_CONSTANTE_Y0 = "La constante n'est pas la valeur imposée : remplace x dans toute l'expression de F, puis isole la" \
                 ' constante.'
M_RACINE = 'La dérivée de racine de x est 1 sur 2 racine de x : une primitive de 1 sur racine de x est 2 racine de x.'

M_K_2UU_DEMI = 'Dérive F : la dérivée de u au carré est 2 fois u′ fois u, et ici u′ vaut 2 fois x. Le coefficient' \
               ' de f est donc divisé par 4.'
M_K_MULTIPLIE = 'Il faut diviser le coefficient de f, pas le multiplier : dérive F et compare avec f.'
M_K_OUBLIE_2UU = 'Dérive F : la dérivée de u au carré fait apparaître un facteur 4, à compenser en divisant.'
M_K_LN = 'Dérive F : la dérivée de ln u est u′ sur u, et ici u′ vaut 2 fois x : il faut diviser par 2.'
M_K_EXP_LINEAIRE = 'Dérive F : la dérivée fait apparaître le coefficient de x de l\'exposant, à compenser en divisant' \
                   ' par lui.'
M_K_EXP_CARRE = 'Dérive F : la dérivée de e puissance x au carré fait apparaître 2 fois x : il faut diviser par 2.'

M_COEFF_2UU = 'Dérive ton résultat : tu obtiens le double de f. La fonction f est déjà de la forme 2 fois u′ fois u :' \
              ' une primitive est u au carré, sans coefficient.'
M_COEFF_EXP = 'Dérive ton résultat : tu ne retrouves pas f. La dérivée de e puissance u fait déjà apparaître u′ :' \
              ' divise par lui.'
M_COEFF_LN = 'Dérive ton résultat : la dérivée de ln u est u′ sur u, et u′ est déjà au numérateur de f. Ne multiplie' \
             ' pas par lui.'

M_CONSTANTE_GARDEE = "G est une autre primitive : elle diffère de F par une constante, choisie pour vérifier la" \
                     ' condition.'
M_SENS_G0 = 'La constante à ajouter à F est la valeur de G en 0 moins celle de F en 0, dans cet ordre.'
M_SENS_GF = 'On calcule G moins F, dans cet ordre : la valeur de G en 1 moins celle de F en 1.'
M_EGALES = "Deux primitives d'une même fonction ne sont pas forcément égales : elles diffèrent d'une constante."
M_FOIS_T = 'G moins F est constante : sa valeur en t est la même qu\'en 1.'
M_SENS_K = 'La constante k vaut G moins F, dans cet ordre, pas F moins G.'
M_CARRE = 'Développe le carré avec soin : le carré de x + p contient aussi le carré de p.'

M_H_EGAL_F = 'La dérivée de H est la dérivée de F moins celle de G ; toutes deux valent f, leur différence est nulle.'
M_H_SOMME = 'H est une différence : sa dérivée est la dérivée de F moins celle de G, pas leur somme.'
M_H_CONSTANTE = "C'est H qui est constante, on le démontre ensuite : ici, on demande sa dérivée."

# ---------------------------------------------------------------------------------------------
# Gabarits des modèles
# ---------------------------------------------------------------------------------------------

A_LN = premier('a', '\\ln(x)')
A_EX = premier('a', 'e^{x}')
U_194 = ('{{if:a==1|x}}{{if:a==-1|-x}}{{if:a!=1 && a!=-1|{{eval:a}}x}}{{if:b>0|+{{eval:b}}}}'
         '{{if:b<0|{{eval:b}}}}')
H_LN_194 = premier('h', '\\ln(' + U_194 + ')')
E_AX = 'e^{ {{eval:a}}x}'

# ---------------------------------------------------------------------------------------------
# Erreurs : id8 → [(variation, case, [erreurs])], variation et case comptées depuis 0
# ---------------------------------------------------------------------------------------------

ERREURS = {
    'fe25be0a': [
        (0, 0, [E(premier('6*a', 'x') + constante('2*b'), M_DERIVEE, 'Dérivée'),
                E(premier('3*a', 'x^3') + suivant('2*b', 'x^2') + suivant('c', 'x'), M_SANS_DIVISER,
                  'Exposant augmenté sans diviser'),
                E(premier('3*a/2', 'x^3') + suivant('2*b', 'x^2') + suivant('c', 'x'), M_ANCIEN_EXPOSANT,
                  'Divisé par l\'ancien exposant')]),
        (1, 0, [E(premier('a', 'x^3') + suivant('b', 'x^2') + suivant('c', 'x'), M_CONDITION, 'Condition oubliée'),
                E(premier('6*a', 'x') + constante('2*b'), M_DERIVEE, 'Dérivée'),
                E(premier('3*a', 'x^3') + suivant('2*b', 'x^2') + suivant('c', 'x') + constante('y0-3*a-2*b-c'),
                  M_SANS_DIVISER, 'Exposant augmenté sans diviser')]),
        (2, 0, [E('{{eval:n}}x^{ {{eval:n-1}} }', M_DERIVEE, 'Dérivée'),
                E('x^{ {{eval:n+1}} }', M_SANS_DIVISER, 'Exposant augmenté sans diviser'),
                E('\\frac{1}{ {{eval:n}} }x^{ {{eval:n+1}} }', M_ANCIEN_EXPOSANT, 'Divisé par l\'ancien exposant')]),
    ],
    'd0930e8c': [
        (0, 0, [E('{{if:a>0|-}}\\frac{ {{eval:abs(a)}} }{x^2}', M_DERIVEE, 'Dérivée'),
                E(A_LN + constante('y0-a'), M_LN_1, 'ln 1 = 1')]),
        (1, 0, [E(A_EX, M_CONDITION, 'Condition oubliée'),
                E(A_EX + constante('y0'), M_E_0, 'e⁰ = 0'),
                E(A_EX + constante('a-y0'), M_SIGNE_CONSTANTE, 'Signe de la constante')]),
        (2, 0, [E('\\frac{1}{x}' + constante('y0-1'), M_INVERSE_X, '1/x au lieu de −1/x'),
                E('-\\frac{1}{x}', M_CONDITION, 'Condition oubliée'),
                E('-\\frac{1}{x}' + constante('y0'), M_CONSTANTE_Y0, 'Constante = valeur imposée')]),
        (3, 0, [E('\\sqrt{x}' + constante('y0-1'), M_RACINE, '√x au lieu de 2√x'),
                E('2\\sqrt{x}', M_CONDITION, 'Condition oubliée'),
                E('2\\sqrt{x}' + constante('y0'), M_CONSTANTE_Y0, 'Constante = valeur imposée')]),
    ],
    '5439aae4': [
        (0, 0, [E('{{eval:c/2}}', M_K_2UU_DEMI, 'Divisé par 2 seulement'),
                E('{{eval:4*c}}', M_K_MULTIPLIE, 'Multiplié au lieu de divisé'),
                E('{{eval:c}}', M_K_OUBLIE_2UU, 'Facteur oublié')]),
    ],
    '11eac96b': [
        (0, 0, [E('{{eval:c}}', M_K_LN, 'Facteur ½ oublié'),
                E('{{eval:2*c}}', M_K_MULTIPLIE, 'Multiplié au lieu de divisé')]),
    ],
    'f01270c2': [
        (0, 0, [E('{{eval:a}}', M_K_MULTIPLIE, 'Multiplié au lieu de divisé'),
                E('1', M_K_EXP_LINEAIRE, 'Facteur 1/a oublié')]),
        (1, 0, [E('{{eval:c}}', M_K_EXP_CARRE, 'Facteur ½ oublié'),
                E('{{eval:2*c}}', M_K_MULTIPLIE, 'Multiplié au lieu de divisé')]),
    ],
    '0cbbbe91': [
        (0, 0, [E('(x^2+{{eval:m}})^2', M_CONDITION, 'Condition oubliée'),
                E('2(x^2+{{eval:m}})^2' + constante('y0-2*m^2'), M_COEFF_2UU, 'Coefficient 2 gardé'),
                E('12x^2+{{eval:4*m}}', M_DERIVEE, 'Dérivée de f')]),
    ],
    '2d480f3d': [
        (0, 0, [E(premier('h', 'e^{x^2}'), M_CONDITION, 'Condition oubliée'),
                E(premier('h', 'e^{x^2}') + constante('y0'), M_E_0, 'e⁰ = 0'),
                E('{{eval:2*h}}e^{x^2}' + constante('y0-2*h'), M_COEFF_EXP, 'u′ non divisé')]),
        (1, 0, [E(premier('h', E_AX), M_CONDITION, 'Condition oubliée'),
                E(premier('h', E_AX) + constante('y0'), M_E_0, 'e⁰ = 0'),
                E('{{eval:a*h}}' + E_AX + constante('y0-a*h'), M_COEFF_EXP, 'u′ non divisé')]),
    ],
    '194a7c10': [
        (0, 0, [E('{{eval:h*a}}\\ln(' + U_194 + ')' + constante('y0'), M_COEFF_LN, 'u′ non divisé'),
                E('{{if:h>0|-}}\\frac{ {{eval:abs(h)*a*a}} }{(' + U_194 + ')^2}', M_DERIVEE, 'Dérivée de f'),
                E(H_LN_194 + constante('y0-h'), M_LN_1, 'ln 1 = 1')]),
    ],
    '3dbc5a7b': [
        (0, 0, [E(premier('a', 'x^2') + suivant('b', 'x') + constante('c'), M_CONSTANTE_GARDEE, 'G = F'),
                E(premier('a', 'x^2') + suivant('b', 'x') + constante('2*c-y0'), M_SENS_G0,
                  'Différence dans le mauvais sens')]),
        (1, 0, [E('{{eval:p-q}}', M_SENS_GF, 'Différence dans le mauvais sens'),
                E('0', M_EGALES, 'Primitives égales'),
                E('{{eval:t*(q-p)}}', M_FOIS_T, 'Multiplié par t')]),
        (2, 0, [E('{{eval:p^2}}', M_SENS_K, 'Différence dans le mauvais sens'),
                E('0', M_CARRE, 'Carré mal développé')]),
    ],
    'eaf0f7f5': [
        (0, 0, [E('f(x)', M_H_EGAL_F, 'H′ = f'), E('2f(x)', M_H_SOMME, 'Somme des dérivées'),
                E('c', M_H_CONSTANTE, 'H′ = c')]),
    ],
}

# Specs : id8 → [(variation, variables, réponses, message)]
V_FE_1 = {'a': 2, 'b': 1, 'c': -3}
V_FE_2 = {'a': 1, 'b': 2, 'c': 3, 'y0': 4}
V_194 = {'a': 2, 'h': 3, 'x0': 1, 'y0': 4}
SPECS = {
    'fe25be0a': [
        (0, V_FE_1, ['12x+2'], M_DERIVEE), (0, V_FE_1, ['6x^3+2x^2-3x'], M_SANS_DIVISER),
        (0, V_FE_1, ['3x^3+2x^2-3x'], M_ANCIEN_EXPOSANT),
        (1, V_FE_2, ['x^3+2x^2+3x'], M_CONDITION), (1, V_FE_2, ['6x+4'], M_DERIVEE),
        (1, V_FE_2, ['3x^3+4x^2+3x-6'], M_SANS_DIVISER),
        (2, {'n': 3}, ['3x^2'], M_DERIVEE), (2, {'n': 3}, ['x^4'], M_SANS_DIVISER),
        (2, {'n': 3}, ['\\frac{1}{3}x^4'], M_ANCIEN_EXPOSANT),
    ],
    'd0930e8c': [
        (0, {'a': 2, 'y0': 3}, ['-\\frac{2}{x^2}'], M_DERIVEE), (0, {'a': 2, 'y0': 3}, ['2\\ln(x)+1'], M_LN_1),
        (1, {'a': 2, 'y0': 5}, ['2e^{x}'], M_CONDITION), (1, {'a': 2, 'y0': 5}, ['2e^{x}+5'], M_E_0),
        (1, {'a': 2, 'y0': 5}, ['2e^{x}-3'], M_SIGNE_CONSTANTE),
        (2, {'y0': 3}, ['\\frac{1}{x}+2'], M_INVERSE_X), (2, {'y0': 3}, ['-\\frac{1}{x}'], M_CONDITION),
        (2, {'y0': 3}, ['-\\frac{1}{x}+3'], M_CONSTANTE_Y0),
        (3, {'y0': 5}, ['\\sqrt{x}+4'], M_RACINE), (3, {'y0': 5}, ['2\\sqrt{x}'], M_CONDITION),
        (3, {'y0': 5}, ['2\\sqrt{x}+5'], M_CONSTANTE_Y0),
    ],
    '5439aae4': [
        (0, {'c': 3, 'm': 2}, ['\\frac{3}{2}'], M_K_2UU_DEMI), (0, {'c': 3, 'm': 2}, ['12'], M_K_MULTIPLIE),
        (0, {'c': 3, 'm': 2}, ['3'], M_K_OUBLIE_2UU),
    ],
    '11eac96b': [
        (0, {'c': 3, 'm': 2}, ['3'], M_K_LN), (0, {'c': 3, 'm': 2}, ['6'], M_K_MULTIPLIE),
    ],
    'f01270c2': [
        (0, {'a': 3, 'b': 1}, ['3'], M_K_MULTIPLIE), (0, {'a': 3, 'b': 1}, ['1'], M_K_EXP_LINEAIRE),
        (1, {'c': 3}, ['3'], M_K_EXP_CARRE), (1, {'c': 3}, ['6'], M_K_MULTIPLIE),
    ],
    '0cbbbe91': [
        (0, {'m': 2, 'y0': 1}, ['(x^2+2)^2'], M_CONDITION), (0, {'m': 2, 'y0': 1}, ['2(x^2+2)^2-7'], M_COEFF_2UU),
        (0, {'m': 2, 'y0': 1}, ['12x^2+8'], M_DERIVEE),
    ],
    '2d480f3d': [
        (0, {'h': 2, 'y0': -1}, ['2e^{x^2}'], M_CONDITION), (0, {'h': 2, 'y0': -1}, ['2e^{x^2}-1'], M_E_0),
        (0, {'h': 2, 'y0': -1}, ['4e^{x^2}-5'], M_COEFF_EXP),
        (1, {'a': 3, 'h': 2, 'y0': 1}, ['2e^{3x}'], M_CONDITION),
        (1, {'a': 3, 'h': 2, 'y0': 1}, ['2e^{3x}+1'], M_E_0),
        (1, {'a': 3, 'h': 2, 'y0': 1}, ['6e^{3x}-5'], M_COEFF_EXP),
    ],
    '194a7c10': [
        (0, V_194, ['6\\ln(2x-1)+4'], M_COEFF_LN), (0, V_194, ['-\\frac{12}{(2x-1)^2}'], M_DERIVEE),
        (0, V_194, ['3\\ln(2x-1)+1'], M_LN_1),
    ],
    '3dbc5a7b': [
        (0, {'a': 2, 'b': -3, 'c': 1, 'y0': 4}, ['2x^2-3x+1'], M_CONSTANTE_GARDEE),
        (0, {'a': 2, 'b': -3, 'c': 1, 'y0': 4}, ['2x^2-3x-2'], M_SENS_G0),
        (1, {'p': 2, 'q': 7, 't': 3}, ['-5'], M_SENS_GF), (1, {'p': 2, 'q': 7, 't': 3}, ['0'], M_EGALES),
        (1, {'p': 2, 'q': 7, 't': 3}, ['15'], M_FOIS_T),
        (2, {'p': 3}, ['9'], M_SENS_K), (2, {'p': 3}, ['0'], M_CARRE),
    ],
    'eaf0f7f5': [
        (0, {}, ['f(x)'], M_H_EGAL_F), (0, {}, ['2f(x)'], M_H_SOMME), (0, {}, ['c'], M_H_CONSTANTE),
    ],
}


def spec_json(vi, variables, answers, message):
    return {'description': 'Erreur prévue : ' + message, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()}, 'answers': answers,
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


os.makedirs(SORTIE, exist_ok=True)
for id8, cases in ERREURS.items():
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        m = json.load(f)
    m = copy.deepcopy(m)
    for vi, ci, erreurs in cases:
        blank = m['variations'][vi]['blanks'][ci]
        assert not blank.get('expectedErrors'), f'{id8} v{vi + 1} case {ci + 1} a déjà des erreurs prévues'
        blank['expectedErrors'] = erreurs
    if id8 == '3dbc5a7b':
        # Défaut déjà en prod : en v4, l'erreur « Signe » (k = c) égale la bonne réponse d×a − c quand d×a = 2c.
        # Sur ces tirages, elle prend la valeur de l'erreur 1 (−c), qui ne coïncide jamais (d×a ≠ 0).
        signe = m['variations'][3]['blanks'][0]['expectedErrors'][1]
        assert signe['label'] == 'Signe' and signe['answer'] == '{{c}}', signe
        signe['answer'] = '{{if:d*a==2*c|{{eval:-c}}|{{c}}}}'
    m['testSpecs'] = m.get('testSpecs', []) + [spec_json(*s) for s in SPECS[id8]]
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles écrits dans', SORTIE)
