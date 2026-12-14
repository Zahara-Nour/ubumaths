"""Ajoute les erreurs prévues aux 12 modèles publiés repris dans les séries du chapitre « Mesurer ce qui ne tombe
pas juste : les fractions » (6e).

Chantier series-6e-fractions, section « Erreurs prévues des modèles publiés : phase 0 » du journal ; phase 0
validée par David le 2026-12-14. Source : l'instantané de prod `scripts/questions/6e-series-fractions-publies/`
(export du 2026-12-14) ; sortie : `scripts/questions/6e-series-fractions-erreurs/`, lot `fractions-erreurs-6` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message). Rien d'autre.

Messages sans formule ni variable, pour qu'ils ne soient pas réécrits à la résolution. Les réponses des specs sont
calculées ici (fractions exactes), et le script vérifie qu'aucune erreur ne tombe sur la bonne réponse de sa spec ni
sur une autre erreur de la même case.

Écarts à la phase 0 : 93147367 v1 n'a que deux erreurs (la fraction renversée n'est pas toujours décimale, et
« 0,b » tombe sur la bonne réponse quand le dénominateur est 10) ; dd7db98e n'a pas de numérateur ni de dénominateur
en variables (la fraction est tirée d'une liste) : ses deux erreurs sont la virgule décalée d'un rang, dans un sens
ou dans l'autre ; 0d011693 v2 et v4 : erreurs revues sur les tirages réels (voir ERREURS).

Usage : python3 docs/wip/questions/series-6e-fractions-erreurs.py
"""
import copy
import json
import os
from fractions import Fraction as F

SOURCE = 'scripts/questions/6e-series-fractions-publies'
SORTIE = 'scripts/questions/6e-series-fractions-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def dec(x):
    """Nombre décimal exact → saisie d'élève (virgule)."""
    x = F(x)
    neg = x < 0
    x = abs(x)
    n = 0
    while x.denominator != 1 and n < 8:
        x *= 10
        n += 1
    assert x.denominator == 1, 'non décimal'
    s = str(x.numerator).rjust(n + 1, '0')
    ent, d = (s[:-n], s[-n:]) if n else (s, '')
    d = d.rstrip('0')
    return ('-' if neg else '') + ent + ('{,}' + d if d else '')


class Fr:
    """Réponse d'élève écrite en fraction."""

    def __init__(self, n, d):
        self.n, self.d = n, d

    def valeur(self):
        return F(self.n, self.d)

    def saisie(self):
        return '\\frac{' + str(self.n) + '}{' + str(self.d) + '}'


def valeur(x):
    return x.valeur() if isinstance(x, Fr) else F(x)


def saisie(x):
    return x.saisie() if isinstance(x, Fr) else dec(x)


# ---------------------------------------------------------------------------------------------
# Messages (sans formule ni variable : ils ne sont pas réécrits à la résolution)
# ---------------------------------------------------------------------------------------------

M_FACTEUR = ('Tu as donné le facteur : un quotient multiplié par son diviseur redonne le dividende, le'
             ' numérateur.')
M_PRODUIT_ENTIERS = ('Tu as multiplié les deux nombres entiers : multiplier le quotient par son diviseur'
                     ' redonne simplement le numérateur.')
M_QUOTIENT_RECOPIE = 'Tu as recopié la fraction : il reste à la multiplier par son dénominateur.'

M_RENVERSEE = ('Tu as renversé la fraction : le nombre qu\'on obtient, le produit, va au numérateur ; le'
               ' facteur connu, au dénominateur.')
M_DIFFERENCE = 'Ce n\'est pas une soustraction : cherche le nombre qui, multiplié par le facteur, donne le produit.'
M_PRODUIT = 'Tu as multiplié : le nombre cherché est un quotient, pas un produit.'

M_VIRGULE = 'La barre de fraction n\'est pas une virgule : une fraction, c\'est le numérateur divisé par le dénominateur.'
M_NUMERATEUR = 'Tu as recopié le numérateur : il faut encore le diviser par le dénominateur.'

M_DENOMINATEUR = 'Tu as recopié le dénominateur : la fraction est le numérateur divisé par le dénominateur.'
M_SOUSTRAIT = 'Tu as soustrait : une fraction est une division.'
M_MULTIPLIE = 'Tu as multiplié : une fraction est une division.'

M_AJOUTE = ('Tu as ajouté le même nombre en haut et en bas : pour une fraction égale, on multiplie le numérateur'
            ' et le dénominateur par le même nombre.')
M_COEFFICIENT = ('Tu as donné le nombre par lequel on multiplie : applique-le maintenant à l\'autre terme de la'
                 ' fraction.')
M_MAUVAIS_FACTEUR = ('Tu as multiplié par le dénominateur entier : cherche d\'abord par quel nombre il a été'
                     ' multiplié.')
M_RETIRE = ('Tu as retiré le même nombre en haut et en bas : pour simplifier, on divise le numérateur et le'
            ' dénominateur par le même nombre.')
M_GARDE = 'Tu as recopié le terme de la grande fraction : il faut encore le diviser.'
M_DEJA_D = ('Cette fraction a déjà le dénominateur demandé : elle ne change pas, recopie son numérateur.')

M_ENC_DENOM = 'Tu as pris le dénominateur : cherche combien d\'unités entières contient la fraction.'
M_ENC_RESTE = 'Tu as pris le reste de la division : la partie entière, c\'est le quotient.'
M_ENC_LARGE = 'Ton encadrement est trop large : les deux entiers doivent être consécutifs, au plus près de la fraction.'
M_ENC_NUMER = 'Tu as pris le numérateur : cherche combien d\'unités entières contient la fraction.'
M_ENC_EGAL = 'La fraction n\'est pas un nombre entier : elle est strictement entre deux entiers consécutifs.'

M_FIG_RENVERSEE = ('Tu as renversé la fraction : le nombre de parts coloriées va au numérateur, le nombre total de'
                   ' parts au dénominateur.')
M_FIG_NON_COLORIEE = ('Tu as divisé par le nombre de parts non coloriées : le dénominateur est le nombre total de'
                      ' parts.')
M_FIG_BLANCHE = 'Tu as compté les parts non coloriées : on demande la part coloriée.'
M_FIG_TOTAL = ('Tu as compté toutes les parts de toutes les figures : chaque figure est une unité, le'
               ' dénominateur est le nombre de parts d\'une seule figure.')
M_FIG_BLANCHE_TOTAL = 'Tu as compté les parts non coloriées : on demande la part coloriée.'

M_DRO_TRAITS = ('Tu as compté les traits de graduation : entre 0 et 1, il y a un trait de plus que de parts. Compte'
                ' les intervalles.')
M_DRO_RENVERSEE = ('Tu as renversé la fraction : le nombre de parts comptées depuis 0 va au numérateur, le nombre'
                   ' de parts dans une unité au dénominateur.')
M_DRO_UN_DE_TROP = 'Tu as compté une part de trop : on compte les parts depuis 0, pas les traits.'
M_DRO_ENTIER = ('Tu as compté les parts depuis le premier entier affiché, pas depuis 0 : ajoute les unités'
                ' entières.')

M_REL_NUM = 'Tu as recopié le numérateur : il change aussi quand le dénominateur change.'
M_REL_ZERO_TROP = 'Tu as un zéro de trop : vérifie avec un exemple simple, comme un demi égale cinq dixièmes.'
M_REL_ZERO_MOINS = 'Il te manque un zéro : vérifie avec un exemple simple, comme un demi égale cinq dixièmes.'
M_REL_NUMERATEURS = ('Tu as calculé avec les numérateurs sans mettre les fractions au même dénominateur : écris-les'
                     ' d\'abord en quarts.')
M_REL_DENOMINATEURS = 'On n\'additionne pas les dénominateurs : écris les deux fractions en quarts.'
M_REL_RECOPIE = 'Tu as recopié le numérateur de la fraction retirée : calcule ce qui reste de l\'unité.'
M_REL_DEMIS = 'Tu as retiré un seul quart : un demi, c\'est deux quarts.'

M_DEC_RANG_TROP = ('Ta virgule est décalée d\'un rang : vérifie en multipliant ta réponse par le dénominateur.')


def e(formule, py, message, label):
    return (formule, py, message, label)


FRV = lambda n, d: Fr(n, d)  # noqa: E731

ERREURS = {
    '6fdcdda1': [
        (vi, 0, [e('{{a}}', lambda v: v['a'], M_FACTEUR, 'Facteur recopié'),
                 e('{{eval:a*b}}', lambda v: v['a'] * v['b'], M_PRODUIT_ENTIERS, 'Produit des entiers'),
                 e('\\frac{{{b}}}{{{a}}}', lambda v: Fr(v['b'], v['a']), M_QUOTIENT_RECOPIE,
                   'Quotient recopié')])
        for vi in (0, 1)
    ],
    'c415d81d': [
        (vi, 0, [e('\\frac{{{b}}}{{{a}}}', lambda v: Fr(v['b'], v['a']), M_RENVERSEE, 'Fraction renversée'),
                 e('{{eval:a-b}}', lambda v: v['a'] - v['b'], M_DIFFERENCE, 'Différence'),
                 e('{{eval:a*b}}', lambda v: v['a'] * v['b'], M_PRODUIT, 'Produit')])
        for vi in (0, 1)
    ],
    '93147367': [
        (0, 0, [e('{{eval:b+a/10;d}}', lambda v: v['b'] + F(v['a'], 10), M_VIRGULE, 'Barre lue comme une virgule'),
                e('{{b}}', lambda v: v['b'], M_NUMERATEUR, 'Numérateur recopié')]),
    ],
    'ab257a42': [
        (0, 0, [e('{{a}}', lambda v: v['a'], M_DENOMINATEUR, 'Dénominateur recopié'),
                e('{{eval:b*a-a}}', lambda v: v['b'] * v['a'] - v['a'], M_SOUSTRAIT, 'Différence'),
                e('{{eval:b*a*a}}', lambda v: v['b'] * v['a'] ** 2, M_MULTIPLIE, 'Produit')]),
    ],
    '5aa1d44c': [
        (vi, 0, [e('{{eval:b+a*c-a}}', lambda v: v['b'] + v['a'] * v['c'] - v['a'], M_AJOUTE, 'Ajouté'),
                 e('{{c}}', lambda v: v['c'], M_COEFFICIENT, 'Coefficient donné'),
                 e('{{eval:a*b*c}}', lambda v: v['a'] * v['b'] * v['c'], M_MAUVAIS_FACTEUR, 'Mauvais facteur')])
        for vi in (0, 2)
    ] + [
        (vi, 0, [e('{{eval:a+b*c-b}}', lambda v: v['a'] + v['b'] * v['c'] - v['b'], M_AJOUTE, 'Ajouté'),
                 e('{{c}}', lambda v: v['c'], M_COEFFICIENT, 'Coefficient donné'),
                 e('{{eval:a*b*c}}', lambda v: v['a'] * v['b'] * v['c'], M_MAUVAIS_FACTEUR, 'Mauvais facteur')])
        for vi in (1, 3)
    ],
    'c6fe3cbf': [
        (vi, 0, [e('{{eval:b*c-a*c+a}}', lambda v: v['b'] * v['c'] - v['a'] * v['c'] + v['a'], M_RETIRE, 'Retiré'),
                 e('{{c}}', lambda v: v['c'], M_COEFFICIENT, 'Coefficient donné'),
                 e('{{eval:b*c}}', lambda v: v['b'] * v['c'], M_GARDE, 'Terme recopié')])
        for vi in (0, 2)
    ] + [
        (vi, 0, [e('{{eval:a*c-b*c+b}}', lambda v: v['a'] * v['c'] - v['b'] * v['c'] + v['b'], M_RETIRE, 'Retiré'),
                 e('{{c}}', lambda v: v['c'], M_COEFFICIENT, 'Coefficient donné'),
                 e('{{eval:a*c}}', lambda v: v['a'] * v['c'], M_GARDE, 'Terme recopié')])
        for vi in (1, 3)
    ],
    # v1, case 2 : la seconde fraction a déjà le dénominateur commun (c/D = ?/D) : on la multiplie quand même.
    'eae76a51': [
        (0, 1, [e('{{eval:c*k}}', lambda v: v['c'] * v['k'], M_DEJA_D, 'Multiplié pour rien'),
                e('{{eval:c*D}}', lambda v: v['c'] * v['D'], M_DEJA_D, 'Multiplié par le dénominateur')]),
    ],
    '7ff1ac44': [
        (vi, 0, [e('{{b}}', lambda v: v['b'], M_ENC_DENOM, 'Dénominateur'),
                 e('{{r}}', lambda v: v['r'], M_ENC_RESTE, 'Reste'),
                 e('{{eval:q-1}}', lambda v: v['q'] - 1, M_ENC_LARGE, 'Trop large')])
        for vi in (0, 1)
    ] + [
        (vi, 1, [e('{{a}}', lambda v: v['a'], M_ENC_NUMER, 'Numérateur'),
                 e('{{eval:q+2}}', lambda v: v['q'] + 2, M_ENC_LARGE, 'Trop large'),
                 e('{{q}}', lambda v: v['q'], M_ENC_EGAL, 'Même entier')])
        for vi in (0, 1)
    ] + [
        (2, 0, [e('{{a}}', lambda v: v['a'], M_ENC_NUMER, 'Numérateur'),
                e('{{b}}', lambda v: v['b'], M_ENC_DENOM, 'Dénominateur')]),
        (2, 1, [e('{{b}}', lambda v: v['b'], M_ENC_DENOM, 'Dénominateur'),
                e('{{a}}', lambda v: v['a'], M_ENC_NUMER, 'Numérateur')]),
    ],
    '46b9aa11': [
        (vi, 0, [e('\\frac{{{N}}}{{{g}}}', lambda v: Fr(v['N'], v['g']), M_FIG_RENVERSEE, 'Fraction renversée'),
                 e('\\frac{{{g}}}{{{eval:N-g}}}', lambda v: Fr(v['g'], v['N'] - v['g']), M_FIG_NON_COLORIEE,
                   'Sur les parts non coloriées'),
                 e('\\frac{{{eval:N-g}}}{{{N}}}', lambda v: Fr(v['N'] - v['g'], v['N']), M_FIG_BLANCHE,
                   'Part non coloriée')])
        for vi in (0, 1)
    ] + [
        (2, 0, [e('\\frac{{{g}}}{{{eval:u*d}}}', lambda v: Fr(v['g'], v['u'] * v['d']), M_FIG_TOTAL,
                  'Sur le total des parts'),
                e('\\frac{{{d}}}{{{g}}}', lambda v: Fr(v['d'], v['g']), M_FIG_RENVERSEE, 'Fraction renversée'),
                e('\\frac{{{eval:u*d-g}}}{{{eval:u*d}}}', lambda v: Fr(v['u'] * v['d'] - v['g'], v['u'] * v['d']),
                  M_FIG_BLANCHE_TOTAL, 'Part non coloriée')]),
    ],
    'de02429a': [
        (0, 0, [e('\\frac{{{n}}}{{{eval:d+1}}}', lambda v: Fr(v['n'], v['d'] + 1), M_DRO_TRAITS, 'Traits comptés'),
                e('\\frac{{{d}}}{{{n}}}', lambda v: Fr(v['d'], v['n']), M_DRO_RENVERSEE, 'Fraction renversée'),
                e('\\frac{{{eval:n+1}}}{{{d}}}', lambda v: Fr(v['n'] + 1, v['d']), M_DRO_UN_DE_TROP,
                  'Une part de trop')]),
        (1, 0, [e('\\frac{{{r}}}{{{d}}}', lambda v: Fr(v['r'], v['d']), M_DRO_ENTIER, 'Unités oubliées'),
                e('\\frac{{{d}}}{{{n}}}', lambda v: Fr(v['d'], v['n']), M_DRO_RENVERSEE, 'Fraction renversée'),
                e('\\frac{{{n}}}{{{eval:d+1}}}', lambda v: Fr(v['n'], v['d'] + 1), M_DRO_TRAITS, 'Traits comptés')]),
    ],
    '0d011693': [
        (0, 0, [e('{{p}}', lambda v: v['p'], M_REL_NUM, 'Numérateur recopié'),
                e('{{eval:r*10}}', lambda v: v['r'] * 10, M_REL_ZERO_TROP, 'Un zéro de trop'),
                e('{{eval:r/10;d}}', lambda v: F(v['r'], 10), M_REL_ZERO_MOINS, 'Un zéro de moins')]),
        (1, 0, [e('{{eval:r*10}}', lambda v: v['r'] * 10, M_REL_ZERO_TROP, 'Un zéro de trop'),
                e('{{eval:r/10}}', lambda v: F(v['r'], 10), M_REL_ZERO_MOINS, 'Un zéro de moins')]),
        # 3/4 + 1/4, 1/2 + 1/4, 3/4 − 1/2, 3/4 − 1/4 : numérateurs combinés sans dénominateur commun (tombe juste
        # quand les dénominateurs sont déjà égaux : le juge l'ignore alors), dénominateurs additionnés.
        (2, 0, [e('{{if:k<=2|{{eval:a+c}}|{{eval:a-c}}}}', lambda v: v['a'] + v['c'] if v['k'] <= 2 else v['a'] - v['c'],
                  M_REL_NUMERATEURS, 'Numérateurs sans dénominateur commun'),
                e('{{eval:b+d}}', lambda v: v['b'] + v['d'], M_REL_DENOMINATEURS, 'Dénominateurs additionnés')]),
        # 1 − 3/4, 1 − 1/4, 1 − 1/2 : numérateur recopié ; un seul quart retiré au lieu d'un demi (tombe juste
        # quand on retire des quarts : le juge l'ignore alors).
        (3, 0, [e('{{p}}', lambda v: v['p'], M_REL_RECOPIE, 'Numérateur recopié'),
                e('{{eval:4-p}}', lambda v: 4 - v['p'], M_REL_DEMIS, 'Un quart au lieu d\'un demi')]),
    ],
    'dd7db98e': [
        (0, 0, [e('{{eval:10*a;d}}', lambda v: 10 * v['a'], M_DEC_RANG_TROP, 'Virgule décalée vers la droite'),
                e('{{eval:a/10;d}}', lambda v: v['a'] / 10, M_DEC_RANG_TROP, 'Virgule décalée vers la gauche')]),
    ],
}

# Variables des specs (une par variation) et bonne réponse de chaque case (python).
VARS = {
    ('6fdcdda1', 0): {'a': 7, 'b': 4}, ('6fdcdda1', 1): {'a': 13, 'b': 10},
    ('c415d81d', 0): {'a': 5, 'b': 3}, ('c415d81d', 1): {'a': 5, 'b': 3},
    ('93147367', 0): {'a': 4, 'b': 3},
    ('ab257a42', 0): {'a': 3, 'b': 4},
    **{('5aa1d44c', vi): {'a': 4, 'b': 5, 'c': 3} for vi in range(4)},
    **{('c6fe3cbf', vi): {'a': 4, 'b': 5, 'c': 3} for vi in range(4)},
    ('eae76a51', 0): {'D': 12, 'a': 2, 'b': 3, 'c': 5, 'k': 4},
    ('7ff1ac44', 0): {'a': 11, 'b': 4, 'q': 2, 'r': 3}, ('7ff1ac44', 1): {'a': 53, 'b': 6, 'q': 8, 'r': 5},
    ('7ff1ac44', 2): {'a': 2, 'b': 5, 'q': 0, 'r': 2},
    ('46b9aa11', 0): {'N': 24, 'c': 6, 'g': 17, 'j': 5, 'l': 4},
    ('46b9aa11', 1): {'N': 24, 'c': 6, 'g': 5, 'j': 5, 'l': 4, 'p': 5, 's': 0},
    ('46b9aa11', 2): {'d': 4, 'g': 11, 'k': 0, 'u': 3},
    ('de02429a', 0): {'d': 3, 'n': 7, 'u': 4, 'n0': 4, 'nm': 11},
    ('de02429a', 1): {'d': 7, 'k': 2, 'n': 17, 'r': 3, 'dm': 6},
    ('0d011693', 0): {'D': 100, 'k': 6, 'p': 3, 'q': 4, 'r': 75},
    ('0d011693', 1): {'k': 5, 'r': 100, 'mot': 'un dixième', 'vise': 'millièmes'},
    ('0d011693', 2): {'a': 3, 'b': 4, 'c': 1, 'd': 2, 'k': 3, 'r': 1, 'op': '-'},
    ('0d011693', 3): {'k': 3, 'p': 1, 'q': 2, 'r': 2},  # 1 − 1/2 = 2/4
    ('dd7db98e', 0): {'a': '1/4'},
}
BONNES = {
    '6fdcdda1': lambda v, ci: v['b'],
    'c415d81d': lambda v, ci: Fr(v['a'], v['b']),
    '93147367': lambda v, ci: F(v['b'], v['a']),
    'ab257a42': lambda v, ci: v['b'],
    '5aa1d44c': None, 'c6fe3cbf': None,
    'eae76a51': lambda v, ci: v['a'] * v['k'] if ci == 0 else v['c'],
    '7ff1ac44': lambda v, ci: v['q'] + ci,
    '46b9aa11': lambda v, ci: Fr(v['g'], v['N']) if 'N' in v else Fr(v['g'], v['d']),
    'de02429a': lambda v, ci: Fr(v['n'], v['d']),
    '0d011693': lambda v, ci: v['r'],
    'dd7db98e': lambda v, ci: v['a'],
}
BONNES_VI = {
    '5aa1d44c': lambda v, vi: v['b'] * v['c'] if vi in (0, 2) else v['a'] * v['c'],
    'c6fe3cbf': lambda v, vi: v['b'] if vi in (0, 2) else v['a'],
}


def prep(id8, variables):
    v = dict(variables)
    if id8 == 'dd7db98e':
        n, d = v['a'].split('/')
        v['a'] = F(int(n), int(d))
    return v


def spec_json(vi, variables, answers, message):
    return {'description': 'Erreur prévue : ' + message, 'variationIndex': vi,
            'variables': {k: str(x) for k, x in variables.items()},
            'answers': answers, 'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


os.makedirs(SORTIE, exist_ok=True)
n_err = n_specs = n_cases = 0
for id8, cases in ERREURS.items():
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        m = copy.deepcopy(json.load(f))
    specs = []
    for vi, ci, erreurs in cases:
        blank = m['variations'][vi]['blanks'][ci]
        assert not blank.get('expectedErrors'), f'{id8} v{vi + 1} case {ci + 1} a déjà des erreurs prévues'
        blank['expectedErrors'] = [E(f, msg, lab) for f, _, msg, lab in erreurs]
        n_err += len(erreurs)
        n_cases += 1
        variables = VARS[(id8, vi)]
        v = prep(id8, variables)

        def bonne(c):
            if id8 in BONNES_VI:
                return BONNES_VI[id8](v, vi)
            return BONNES[id8](v, c)

        nb_cases = len(m['variations'][vi]['blanks'])
        vus = set()
        for _, py, msg, _ in erreurs:
            x = py(v)
            assert valeur(x) != valeur(bonne(ci)), f'{id8} v{vi + 1} : « {msg} » tombe sur la bonne réponse'
            assert valeur(x) not in vus, f'{id8} v{vi + 1} : deux erreurs donnent la même réponse'
            vus.add(valeur(x))
            if nb_cases == 1:
                answers = [saisie(x)]
            else:
                autre = saisie(bonne(1 - ci))
                answers = [saisie(x), autre] if ci == 0 else [autre, saisie(x)]
            specs.append(spec_json(vi, variables, answers, msg))
    m['testSpecs'] = m.get('testSpecs', []) + specs
    n_specs += len(specs)
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles,', n_cases, 'cases,', n_err, 'erreurs,', n_specs, 'specs écrits dans', SORTIE)
