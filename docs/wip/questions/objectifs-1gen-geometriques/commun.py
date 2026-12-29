"""Briques communes aux scripts g1.py et g2.py (objectifs des suites géométriques, 1re générale).

Notation u(n) partout, termes strictement positifs seulement (BO de 1re générale).
Paquets : docs/archive/wip/objectifs-1gen-geometriques-progress.md.
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

import objectifs_suites_commun as _suites  # noqa: E402
from objectifs_suites_commun import SENS3, case, choix, cocher, distinctes, err, groupe, qcm, spec, var, variation  # noqa: E402,F401

# Le juge écrit `u\left( 0 \right)` sans espace après u ou v (messages des specs).
_espacer = _suites._espacer
_suites._espacer = lambda formule: re.sub(r'(?<![a-z\\])([uv]) \\left', r'\1\\left', _espacer(formule))

G = ('1_GEN',)
GE = 'Suites > Suites géométriques'
DEF, TERME = GE + ' > définition', GE + ' > terme général'
GRAPHE = 'Suites > Généralités sur les suites > représentation graphique'
EXPO = 'Fonctions > Fonction exponentielle > croissance et décroissance exponentielles'
SEUIL = 'Suites > Modèles d\'évolution > seuil'
N = '\n\nEn fonction de $n$ : $u(n)=?$'


def dec(attendu, erreurs):
    """Case dont la réponse est un nombre décimal."""
    return {**case(attendu, erreurs), 'acceptDecimal': True}


def courbe(x, y, pas, corps, description, taille='moyenne'):
    return f'```courbe\nx: {x}\ny: {y}\ngrille: 1 ; {pas}\n{corps}\ntaille: {taille}\ndescription: {description}\n```'


def suite(formule):
    return f'La suite $u$ est définie, pour tout entier naturel $n$, par $u(n)={formule}$.'


def recurrence(premier, suivant, rang=0):
    debut = 'tout entier naturel $n$' if rang == 0 else 'tout entier $n\\geqslant 1$'
    return f'La suite $u$ est définie par $u({rang})={premier}$ et, pour {debut}, $u(n+1)={suivant}$.'
