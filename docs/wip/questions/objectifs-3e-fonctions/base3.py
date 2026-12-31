"""Briques communes aux scripts g1.py à g5.py (objectifs de la notion de fonction, 3e).

Paquets : docs/archive/wip/objectifs-3e-fonctions-progress.md. Reprend les briques des objectifs de Seconde.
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


def lier(t):
    """Guillemets liés à leur mot. Après une formule, une espace insécable ne retient rien : unité en toutes lettres."""
    return t.replace('« ', '«\u00a0').replace(' »', '\u00a0»').replace('$ €', '$ euros').replace('$ km', '$ kilomètres')


_variation = variation  # noqa: F405


def variation(enonce, variables, cases, etapes, hint, conditions=None):
    """`variation` des autres lots, avec les espaces insécables partout, messages compris."""
    for c in cases:
        for e in c.get('expectedErrors', []):
            e['message'] = lier(e['message'])
    return _variation(lier(enonce), variables, cases, [lier(x) for x in etapes], lier(hint), conditions)


def qcm(enonce, options, juste, erreurs, variables, etapes, hint, conditions=None, melanger=False):
    return variation(enonce + '\n\n' + choix(options, melanger=melanger), variables,  # noqa: F405
                     [case(str(juste), [err(str(i), *e) for i, e in erreurs.items()])], etapes, hint, conditions)  # noqa: F405
