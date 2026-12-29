"""Briques communes aux scripts g1.py, g2.py, g3.py (objectifs de la variation linéaire, 1re générale).

Notation u(n) partout (BO de 1re générale). Paquets : docs/wip/objectifs-1gen-variation-lineaire-progress.md.
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

import objectifs_suites_commun as _suites  # noqa: E402
from objectifs_suites_commun import case, choix, cocher, distinctes, err, groupe, qcm, spec, var, variation  # noqa: E402,F401

# Le juge écrit `u\left( 0 \right)` sans espace après u, f ou h (messages des specs).
_espacer = _suites._espacer
_suites._espacer = lambda formule: re.sub(r'(?<![a-z\\])([ufh]) \\left', r'\1\\left', _espacer(formule))

G = ('1_GEN',)
AR = 'Suites > Suites arithmétiques'
DEF, TERME = AR + ' > définition', AR + ' > terme général'
GRAPHE = 'Suites > Généralités sur les suites > représentation graphique'
DROITE = 'Fonctions > Fonctions affines > expression et droite'
COEF = 'Fonctions > Fonctions affines > coefficient directeur et ordonnée à l\'origine'
EQ = 'Géométrie > Géométrie repérée > équations de droites'
EVOL = 'Suites > Modèles d\'évolution'
SEUIL = EVOL + ' > seuil'
LIB = {'pattern': 'u'}


def courbe(fenetre, corps, description, taille='moyenne'):
    x, y = fenetre
    return f'```courbe\nx: {x}\ny: {y}\ngrille: 1 ; 1\n{corps}\ntaille: {taille}\ndescription: {description}\n```'


def suite(formule):
    return f'La suite $u$ est définie, pour tout entier naturel $n$, par $u(n)={formule}$.'


def recurrence(premier, suivant, rang=0):
    debut = 'tout entier naturel $n$' if rang == 0 else 'tout entier $n\\geqslant 1$'
    return f'La suite $u$ est définie par $u({rang})={premier}$ et, pour {debut}, $u(n+1)={suivant}$.'
