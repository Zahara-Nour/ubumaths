"""Briques communes aux scripts g1.py à g6.py (objectifs des équations de droites, 2de).

Paquets : docs/wip/objectifs-2de-droites-progress.md. Un cas = une variation, plutôt que des `{{if:}}` imbriqués.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

from objectifs_suites_commun import case, choix, cocher, distinctes, err, groupe, qcm, spec, var, variation  # noqa: E402,F401

N = ('2',)
REP = 'Géométrie > Géométrie repérée'
DIR = REP + ' > vecteur directeur'
EQD = REP + ' > équations de droites'
INTER = REP + ' > intersection de deux droites'
PENTE = "Fonctions > Fonctions affines > coefficient directeur et ordonnée à l'origine"
COLIN = 'Géométrie > Vecteurs > colinéarité'
U = '\\vec{u}'
DESC = 'Repère gradué de 1 en 1, de −6 à 6 sur les deux axes'


def E(x, fmt=''):
    return f'{{{{eval:{x}{";" + fmt if fmt else ""}}}}}'


def frac(n, q, premier=True):
    """Fraction n/q lisible : signe devant, `\\dfrac` (n et q : noms de variables, q > 0)."""
    return f'{{{{if:{n}<0|-|{"" if premier else "+"}}}}}\\dfrac{{ {{{{eval:abs({n})}}}} }}{{ {{{{{q}}}}} }}'


def col(x, y):
    return f'\\begin{{pmatrix}}{x}\\\\{y}\\end{{pmatrix}}'


def point(nom, x, y):
    return f'{nom}({x}\\,;\\,{y})'


def nombre(attendu, erreurs=None):
    """Nombre : le décimal exact est accepté (0,5 vaut 1/2)."""
    return case(attendu, erreurs, acceptDecimal=True)


def equation(attendu, erreurs=None, forme=None):
    """Équation de droite : toute équation équivalente, ou une forme exigée (`reduite`, `cartesienne`)."""
    c = case(attendu, erreurs, **{'answerKind': 'equation', 'acceptDecimal': True})
    return {**c, 'requiredForm': forme} if forme else c


def directeur(x, y, erreurs=None):
    """Vecteur directeur : tout vecteur non nul colinéaire est juste."""
    return case(f'({x};{y})', erreurs, answerKind='vecteur', vectorMode='colineaire', acceptDecimal=True)


def courbe(corps, description=DESC + ', où la droite d est tracée.', x='-6 ; 6', y='-6 ; 6', grille='1 ; 1'):
    return f'```courbe\nx: {x}\ny: {y}\ngrille: {grille}\n{corps}\ntaille: moyenne\ndescription: {description}\n```'


def pt(nom, x, y):
    return f'{nom}({E(x)} ; {E(y)})'


def dedans(*expressions, borne=5):
    return [f'abs({e}) <= {borne}' for e in expressions]


def gestes(vi, jeu, justes, fausses):
    """Specs d'une droite à tracer : réponses `x1;y1/x2;y2`."""
    return ([spec(f'juste {i + 1}', vi, r, 'correct', jeu) for i, r in enumerate(justes)]
            + [spec('Erreur : ' + d, vi, r, 'incorrect', jeu) for d, r in fausses.items()])


def neq(*paires):
    """Points (ou vecteurs) deux à deux différents : `neq((x, y), (z, t), …)`."""
    return [f'({a}-({c}))*({a}-({c}))+({b}-({d}))*({b}-({d})) != 0' for i, (a, b) in enumerate(paires) for c, d in paires[i + 1:]]


def carte(a, b, c):
    """`ax + by + c = 0` (noms de variables non nulles)."""
    return f'{{{{{a}}}}}x{{{{{b};+}}}}y{{{{{c};+}}}}=0'
