"""Écrit les 9 modèles neufs du groupe « Implication et équivalence » (objectifs 11 à 14).

Usage : python3 docs/wip/questions/objectifs-2de-equations/g3.py scripts/questions/2de-objectifs-equations-implication
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], LOGIQUE, N)

# --- 11. Écrire sous la forme « si …, alors … » ---------------------------------------------------------------------------
M11 = {1: ('Réciproque', 'Tu as échangé la condition et la conclusion : la propriété ne dit pas cela.'),
       2: ('Négations', 'La propriété ne dit rien quand la condition n\'est pas remplie.'),
       3: ('« Et » au lieu de « si »', 'La propriété n\'affirme pas que les deux faits sont vrais : elle dit que l\'un entraîne l\'autre.')}


def ecrire(propriete, p, q, non_p, non_q, variables=(), conditions=None):
    """Phrases complètes : `p`, `q` et leurs négations."""
    return qcm(f'Quelle phrase dit la même chose que cette propriété ?\n\n« {propriete} »', [f'Si {p}, alors {q}.', f'Si {q}, alors {p}.', f'Si {non_p}, alors {non_q}.', f'{p[0].upper() + p[1:]}, et {q}.'],
               0, M11, list(variables), [f'La condition est « {p} » ; la conclusion est « {q} ».', f'Donc : si {p}, alors {q}.'],
               'Qu\'est-ce qui est supposé, et qu\'est-ce qui en découle ? La condition vient après « si ».', conditions, melanger=True)


VM = [var('m', '2..9'), var('k', '2..5'), var('a', 'eval:m*k')]
MULT = ('$n$ est un multiple de ${{a}}$', '$n$ est un multiple de ${{m}}$', '$n$ n\'est pas un multiple de ${{a}}$', '$n$ n\'est pas un multiple de ${{m}}$')
modele('O11a-si-alors', 'Écrire une propriété sous la forme « si …, alors … » : cas 1', 'La condition est dite en premier.', '2-213',
       [ecrire('Tout entier $n$ multiple de ${{a}}$ est un multiple de ${{m}}$.', *MULT, VM),
        ecrire('Tout carré est un losange.', '$ABCD$ est un carré', '$ABCD$ est un losange', '$ABCD$ n\'est pas un carré', '$ABCD$ n\'est pas un losange'),
        ecrire('Les diagonales d\'un rectangle $ABCD$ ont la même longueur.', '$ABCD$ est un rectangle', 'les diagonales de $ABCD$ ont la même longueur', '$ABCD$ n\'est pas un rectangle', 'les diagonales de $ABCD$ n\'ont pas la même longueur'),
        ecrire('Le carré d\'un réel $x$ supérieur à ${{a}}$ est supérieur à ${{eval:a^2}}$.', '$x$ est supérieur à ${{a}}$', '$x^2$ est supérieur à ${{eval:a^2}}$', '$x$ n\'est pas supérieur à ${{a}}$', '$x^2$ n\'est pas supérieur à ${{eval:a^2}}$', [var('a', '2..9')])],
       [{'m': 3, 'k': 2}, {}, {}, {'a': 3}], delay=60)
modele('O11b-si-alors', 'Écrire une propriété sous la forme « si …, alors … » : cas 2', 'La conclusion est dite en premier.', '2-213',
       [ecrire('Les diagonales de $ABCD$ ont la même longueur dès que $ABCD$ est un rectangle.', '$ABCD$ est un rectangle', 'les diagonales de $ABCD$ ont la même longueur', '$ABCD$ n\'est pas un rectangle', 'les diagonales de $ABCD$ n\'ont pas la même longueur'),
        ecrire('L\'entier $n$ est un multiple de ${{m}}$ quand $n$ est un multiple de ${{a}}$.', *MULT, VM),
        ecrire('Le triangle $ABC$ est isocèle dès qu\'il est équilatéral.', '$ABC$ est équilatéral', '$ABC$ est isocèle', '$ABC$ n\'est pas équilatéral', '$ABC$ n\'est pas isocèle'),
        ecrire('Le réel $x^2$ est égal à ${{eval:a^2}}$ quand $x$ est égal à $-{{a}}$.', '$x=-{{a}}$', '$x^2={{eval:a^2}}$', '$x\\neq -{{a}}$', '$x^2\\neq {{eval:a^2}}$', [var('a', '2..9')])],
       [{}, {'m': 3, 'k': 2}, {}, {'a': 3}], delay=60)

# --- 12. Dire si une implication est vraie ------------------------------------------------------------------------------
Q12 = 'Coche les implications vraies.'
H12 = 'Pour chacune, cherche un contre-exemple : la condition est remplie, mais pas la conclusion.'
REEL = 'Soit $x$ un réel. '


def vraies(cadre, justes, fausses, variables, valeurs_fausses, conditions=None):
    """`fausses` : (texte, contre-exemple en phrase)."""
    return cocher(cadre + Q12, justes, [(t, 'Implication fausse', 'Cette implication a un contre-exemple : ' + c) for t, c in fausses], variables,
                  ['Une implication est fausse dès qu\'elle a un contre-exemple.'] + [f'« {t[:-1]} » est fausse. Contre-exemple : {c}' for t, c in fausses] + ['Les autres sont vraies.'], H12, conditions)


VG = [var('b', '-5..5'), var('t', '2..5'), var('g', 'eval:b+t'), var('m', 'eval:b+1')]
modele('O12a-implications-inegalites', 'Dire si une implication est vraie : cas 1', 'Des inégalités.', '2-410',
       [vraies(REEL, ['Si $x>{{g}}$, alors $x>{{b}}$.', 'Si $x<{{b}}$, alors $x<{{g}}$.'], [('Si $x>{{b}}$, alors $x>{{g}}$.', '$x={{m}}$.'), ('Si $x\\geqslant {{b}}$, alors $x>{{b}}$.', '$x={{b}}$.')], VG, None),
        vraies(REEL, ['Si $x\\geqslant {{g}}$, alors $x>{{b}}$.', 'Si $x>{{g}}$, alors $x\\geqslant {{g}}$.'], [('Si $x<{{g}}$, alors $x<{{b}}$.', '$x={{m}}$.'), ('Si $x\\leqslant {{g}}$, alors $x<{{g}}$.', '$x={{g}}$.')], VG, None),
        vraies(REEL, ['Si ${{b}}<x<{{g}}$, alors $x>{{b}}$.', 'Si $x>{{g}}$, alors $x\\neq {{b}}$.'], [('Si $x>{{b}}$, alors ${{b}}<x<{{g}}$.', '$x={{g}}$.'), ('Si $x\\neq {{b}}$, alors $x>{{b}}$.', '$x={{eval:b-1}}$.')], VG[:3], None)],
       [{'b': 1, 't': 3}, {'b': 1, 't': 3}, {'b': 1, 't': 3}], delay=90)
modele('O12b-implications-egalites', 'Dire si une implication est vraie : cas 2', 'Des égalités et des carrés.', '2-410',
       [vraies(REEL, ['Si $x={{a}}$, alors $x^2={{eval:a^2}}$.', 'Si $x=-{{a}}$, alors $x^2={{eval:a^2}}$.'], [('Si $x^2={{eval:a^2}}$, alors $x={{a}}$.', '$x=-{{a}}$.'), ('Si $x^2={{eval:a^2}}$, alors $x=-{{a}}$.', '$x={{a}}$.')], [var('a', '2..9')], None),
        vraies(REEL, ['Si $x={{a}}$, alors $x^2={{a}}x$.', 'Si $x^2={{a}}x$, alors $x=0$ ou $x={{a}}$.'], [('Si $x^2={{a}}x$, alors $x={{a}}$.', '$x=0$.'), ('Si $x^2={{a}}x$, alors $x=0$.', '$x={{a}}$.')], [var('a', '2..9')], None),
        vraies(REEL, ['Si ${{k}}x={{eval:k*a}}$, alors $x={{a}}$.', 'Si $x={{a}}$, alors ${{k}}x={{eval:k*a}}$.'], [('Si $x^2={{eval:a^2}}$, alors ${{k}}x={{eval:k*a}}$.', '$x=-{{a}}$.'), ('Si $x({{k}}x{{eval:-k*a;+}})=0$, alors $x={{a}}$.', '$x=0$.')], [var('a', '2..6'), var('k', '2..9')], None)],
       [{'a': 3}, {'a': 3}, {'a': 3, 'k': 2}], delay=90)
QUAD, TRI, ENT = 'Soit $ABCD$ un quadrilatère. ', 'Soit $ABC$ un triangle. ', 'Soit $n$ un entier naturel. '
modele('O12c-implications-figures-entiers', 'Dire si une implication est vraie : cas 3', 'Des quadrilatères, des triangles, des multiples.', '2-410',
       [vraies(QUAD, ['Si $ABCD$ est un carré, alors $ABCD$ est un losange.', 'Si $ABCD$ est un rectangle, alors ses diagonales ont la même longueur.'],
               [('Si $ABCD$ est un losange, alors $ABCD$ est un carré.', 'un losange qui n\'a pas d\'angle droit.'), ('Si $ABCD$ est un parallélogramme, alors $ABCD$ est un rectangle.', 'un parallélogramme qui n\'a pas d\'angle droit.')], [], None),
        vraies(TRI, ['Si $ABC$ est équilatéral, alors $ABC$ est isocèle.', 'Si $ABC$ est rectangle en $A$, alors $AB^2+AC^2=BC^2$.'],
               [('Si $ABC$ est isocèle, alors $ABC$ est équilatéral.', 'un triangle de côtés $3$, $3$ et $5$.'), ('Si $ABC$ est rectangle, alors $ABC$ est isocèle.', 'un triangle de côtés $3$, $4$ et $5$.')], [], None),
        vraies(ENT, ['Si $n$ est un multiple de ${{a}}$, alors $n$ est un multiple de ${{m}}$.', 'Si $n$ est un multiple de ${{m}}$, alors $n+{{a}}$ est un multiple de ${{m}}$.'],
               [('Si $n$ est un multiple de ${{m}}$, alors $n$ est un multiple de ${{a}}$.', '$n={{m}}$.'), ('Si $n$ n\'est pas un multiple de ${{a}}$, alors $n$ n\'est pas un multiple de ${{m}}$.', '$n={{m}}$.')], VM, None)],
       [{}, {}, {'m': 3, 'k': 2}], delay=90)

# --- 13. Propositions équivalentes --------------------------------------------------------------------------------------
Q13 = 'Coche les équations équivalentes à l\'équation $%s$.'
H13 = 'Deux équations équivalentes ont exactement les mêmes solutions.'
TROP = 'Cette équation a une autre solution, que la première n\'a pas.'
AUTRE = 'Cette équation n\'a pas la même solution : vérifie l\'opération faite sur les deux membres.'
modele('O13a-equations-equivalentes', 'Reconnaître des équations équivalentes', 'Mêmes solutions, ou une solution de trop.', '2-409',
       [cocher(Q13 % '{{a}}x{{b;+}}=0', ['${{a}}x={{eval:-b}}$', '${{eval:k*a}}x{{eval:k*b;+}}=0$'], [('${{a}}x={{b}}$', 'Signe', AUTRE), ('$x^2={{eval:r^2}}$', 'Solution en trop', TROP), ('$x({{a}}x{{b;+}})=0$', 'Solution en trop', TROP)],
               [var('a', '2..5'), var('r', '1..6;±'), var('b', 'eval:-a*r'), var('k', '2..4')],
               ['${{a}}x{{b;+}}=0$ a une seule solution : ${{r}}$.', '${{a}}x={{eval:-b}}$ et ${{eval:k*a}}x{{eval:k*b;+}}=0$ ont pour seule solution ${{r}}$ : elles sont équivalentes à la première.',
                '${{a}}x={{b}}$ a pour solution ${{eval:-r}}$ ; $x^2={{eval:r^2}}$ a aussi ${{eval:-r}}$ pour solution ; $x({{a}}x{{b;+}})=0$ a aussi $0$ pour solution.'], H13),
        cocher(Q13 % '{{a}}x{{b;+}}={{c}}x{{d;+}}', ['${{eval:a-c}}x={{eval:d-b}}$', '${{a}}x={{c}}x{{eval:d-b;+}}$'], [('${{eval:a+c}}x={{eval:d-b}}$', 'Signe du terme en x', AUTRE), ('${{eval:a-c}}x={{eval:d+b}}$', 'Signe du nombre', AUTRE)],
               [var('c', '2..4'), var('t', '2..5'), var('a', 'eval:c+t'), var('b', '1..9;±'), var('d', '1..9;±')],
               ['On retire ${{c}}x$ des deux membres, puis on retire ${{b}}$ : ${{eval:a-c}}x={{eval:d-b}}$.', '${{a}}x={{c}}x{{eval:d-b;+}}$ s\'obtient en retirant seulement ${{b}}$.', 'Les deux autres ont une erreur de signe : elles n\'ont pas la même solution.'], H13, ['d != b', 'd+b != 0'])],
       [{'a': 2, 'r': -3, 'k': 2}, {'c': 2, 't': 3, 'b': 4, 'd': 7}], delay=90)

# --- 14. Ce qu'on peut conclure -----------------------------------------------------------------------------------------
TROIS = ['vraie.', 'fausse.', 'vraie ou fausse : on ne peut pas savoir.']
H14 = 'Sais-tu si la condition est remplie, ou si la conclusion l\'est ? Dans quel sens va la propriété ?'
PORTE = ('le voyant est rouge', 'la machine est arrêtée', 'le voyant n\'est pas rouge', 'la machine n\'est pas arrêtée')
CLUB = ('Zoé a son badge', 'Zoé peut entrer', 'Zoé n\'a pas son badge', 'Zoé ne peut pas entrer')
REELS2 = ('$x>{{g}}$', '$x>{{b}}$', '$x\\leqslant {{g}}$', '$x\\leqslant {{b}}$')
CARRES = ('$ABCD$ est un carré', '$ABCD$ est un losange', '$ABCD$ n\'est pas un carré', '$ABCD$ n\'est pas un losange')


def conclure(cadre, props, cas, equivalence=False, variables=()):
    """`cas` : P vraie, Q vraie, P fausse, Q fausse ; on demande l'autre proposition."""
    p, q, np, nq = props
    su, demande, rep = {'P': (p, q, 0), 'Q': (q, p, 0 if equivalence else 2), 'nP': (np, q, 1 if equivalence else 2), 'nQ': (nq, p, 1)}[cas]
    regle = f'{p[0].upper() + p[1:]} si et seulement si {q}.' if equivalence else f'Si {p}, alors {q}.'
    if equivalence:
        dit = 'Les deux propositions sont vraies en même temps, ou fausses en même temps.'
    else:
        dit = {'P': 'La condition est remplie, donc la conclusion l\'est aussi.', 'Q': 'La conclusion est vraie, mais elle peut l\'être pour une autre raison : on ne sait rien de la condition.',
               'nP': 'La condition n\'est pas remplie : la propriété ne dit rien dans ce cas.', 'nQ': 'Si la condition était remplie, la conclusion serait vraie, ce qui n\'est pas le cas.'}[cas]
    return qcm(f'{cadre}On sait que cette phrase est vraie :\n\n« {regle} »\n\nOn sait aussi que {su}. La proposition « {demande} » est donc :', TROIS, rep,
               {i: (['Vraie', 'Fausse', 'On ne sait pas'][i], dit) for i in range(3) if i != rep}, list(variables), [dit, f'La proposition « {demande} » est {["vraie", "fausse", "vraie ou fausse : on ne peut pas savoir"][rep]}.'], H14)


VR = VG[:3]
J = {'b': 1, 't': 3}
modele('O14a-conclure', 'Dire ce qu\'on peut conclure : cas 1', 'L\'implication permet de conclure.', '2-410',
       [conclure('', PORTE, 'P'), conclure('', CLUB, 'nQ'), conclure(REEL, REELS2, 'nQ', variables=VR), conclure(QUAD, CARRES, 'P')], [{}, {}, J, {}], delay=60)
modele('O14b-conclure', 'Dire ce qu\'on peut conclure : cas 2', 'L\'implication ne permet pas de conclure.', '2-410',
       [conclure('', PORTE, 'Q'), conclure('', CLUB, 'nP'), conclure(REEL, REELS2, 'Q', variables=VR), conclure(QUAD, CARRES, 'nP')], [{}, {}, J, {}], delay=60)
PYTH = ('$ABC$ est rectangle en $A$', '$AB^2+AC^2=BC^2$', '$ABC$ n\'est pas rectangle en $A$', '$AB^2+AC^2\\neq BC^2$')
modele('O14c-conclure', 'Dire ce qu\'on peut conclure : cas 3', 'Une équivalence.', '2-410',
       [conclure('', PORTE, 'Q', True), conclure('', CLUB, 'nP', True), conclure(TRI, PYTH, 'nQ', True), conclure(TRI, PYTH, 'Q', True)], [{}, {}, {}, {}], delay=60)
