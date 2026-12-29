"""Briques communes aux scripts g1.py à g5.py (objectifs de la notion de fonction, 2de).

Paquets : docs/wip/objectifs-2de-notion-de-fonction-progress.md. Un signe ou un cas = une variation, plutôt que des
`{{if:}}` imbriqués.
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

import objectifs_suites_commun as _suites  # noqa: E402
from objectifs_second_degre_commun import case as _case  # noqa: E402
from objectifs_suites_commun import case, choix, cocher, distinctes, err, groupe, qcm, spec, var, variation  # noqa: E402,F401

_espacer = _suites._espacer
_suites._espacer = lambda formule: re.sub(r'(?<![a-z\\])([fgA]) \\left', r'\1\\left', _espacer(formule))

N = ('2',)
GEN = 'Fonctions > Généralités sur les fonctions'
IMAGES = GEN + ' > images et antécédents'
DEF = GEN + ' > ensemble de définition'
COURBE = GEN + ' > appartenance à une courbe'
EQ = GEN + ' > équations et inéquations f(x) = k'
CF, CG = '\\mathcal{C}_f', '\\mathcal{C}_g'
DEFF = 'La fonction $f$ est définie par $f(x)=%s$.'
DEFC = 'La fonction $f$ est définie par $f(x)=%s$ ; on note $' + CF + '$ sa courbe.'
LA = 'La courbe $' + CF + '$ ci-dessous représente une fonction $f$'
VIDE = '\\varnothing'


def ens(attendu, erreurs=None):
    """Case ensemble : `{a ; b}`, intervalle, réunion, ∅."""
    return {**_case(attendu, erreurs), 'answerKind': 'intervalles'}


def strict(attendu, erreurs=None):
    """Expression littérale dont la forme (développée et réduite) est jugée."""
    return _case(attendu, erreurs)


def deci(attendu, erreurs=None):
    return {**_case(attendu, erreurs), 'acceptDecimal': True}


def courbe(x, y, corps, description, grille='1 ; 1', taille='moyenne', axes=None):
    return (f'```courbe\nx: {x}\ny: {y}\ngrille: {grille}\n' + (f'axes: {axes}\n' if axes else '')
            + f'{corps}\ntaille: {taille}\ndescription: {description}\n```')


SIGNES = ['<', '\\leqslant ', '>', '\\geqslant ']


def ensemble(*valeurs):
    return '\\{ ' + ' ; '.join(valeurs) + ' \\}'
