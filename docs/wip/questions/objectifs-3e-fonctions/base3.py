"""Briques communes aux scripts g1.py à g5.py (objectifs de la notion de fonction, 3e).

Paquets : docs/wip/objectifs-3e-fonctions-progress.md. Reprend les briques des objectifs de Seconde.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'objectifs-2de-fonctions'))

from commun import *  # noqa: E402,F401,F403

N3 = ('3',)
GEN3 = 'Fonctions > Généralités sur les fonctions'
IMAGES3 = GEN3 + ' > images et antécédents'
COURBE3 = GEN3 + ' > appartenance à une courbe'
BLOCS = 'Algorithmique > Variables et instructions > blocs personnalisés'
DEF3 = 'La fonction $f$ est définie par $f(x)=%s$.'


def tableau(xs, ys):
    """Tableau de valeurs en largeur : une ligne x, une ligne f(x)."""
    return ('| $x$ | ' + ' | '.join(f'${v}$' for v in xs) + ' |\n|' + '---|' * (len(xs) + 1)
            + '\n| $f(x)$ | ' + ' | '.join(f'${v}$' for v in ys) + ' |')


def pas(base, decalage):
    return '{{%s}}' % base if decalage == 0 else '{{eval:%s%+d}}' % (base, decalage)


def differents(*noms):
    """Conditions : noms de variables ou expressions, deux à deux différents."""
    return distinctes(*noms)  # noqa: F405
