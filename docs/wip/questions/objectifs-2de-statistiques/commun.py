"""Briques communes aux scripts g1.py à g6.py (objectifs des statistiques, 2de).

Paquets : docs/wip/objectifs-2de-statistiques-progress.md. Messages d'erreur en mots : le juge réécrit les formules.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

from objectifs_suites_commun import case, choix, cocher, distinctes, err, groupe, qcm, spec, var, variation  # noqa: E402,F401

G = ('2',)
MOYENNE = 'Statistiques > Indicateurs > moyenne'
MEDIANE = 'Statistiques > Indicateurs > médiane'
QUARTILES = 'Statistiques > Indicateurs > quartiles'
ECART_TYPE = 'Statistiques > Indicateurs > écart-type'
INDICATEURS = 'Statistiques > Indicateurs'
DONNEES = 'Statistiques > Représenter des données'

EVOLUTION = ['augmente', 'ne change pas', 'diminue']


def liste(*noms):
    """Une série écrite : 4 ; 7 ; 9, en une formule."""
    return '$' + '\\ ;\\ '.join('{{%s}}' % n for n in noms) + '$'


def rangees(n, depart='3..9', pas='1..4'):
    """Variables x1 < x2 < … < xn."""
    v = [var('x1', depart)]
    for i in range(2, n + 1):
        v += [var(f'd{i}', pas), var(f'x{i}', f'eval:x{i - 1}+d{i}')]
    return v


def trois(t, message, noms=('augmente', 'ne change pas', 'diminue')):
    """Case d'un choix à trois options ; `t`, variable qui vaut 0, 1 ou 2, est l'indice de la bonne."""
    return case('{{%s}}' % t, [err('{{eval:mod(%s+1,3)}}' % t, 'Mauvais choix (option suivante)', message),
                              err('{{eval:mod(%s+2,3)}}' % t, 'Mauvais choix (option précédente)', message)])


def tableau(entetes, lignes):
    """Tableau en colonne : en largeur, il est coupé à droite sur téléphone."""
    return '\n'.join('| ' + ' | '.join(ligne) + ' |' for ligne in [entetes, ['---'] * len(entetes)] + lignes)


def arrondi(attendu, chiffres, erreurs):
    """Case dont la réponse est arrondie à `chiffres` décimales."""
    return case(attendu, erreurs, precision={'type': 'decimal', 'digits': chiffres})


def deux(juste, message, nom='Mauvais choix'):
    """Case d'un choix à deux options : `juste`, variable qui vaut 0 ou 1."""
    return case('{{%s}}' % juste, [err('{{eval:1-%s}}' % juste, nom, message)])


def classe(a, b, crochets=True):
    return f'$\\left[{a}\\,;{b}\\right[$'


import builtins  # noqa: E402
import math  # noqa: E402
from fractions import Fraction  # noqa: E402

builtins.sqrt = lambda x: Fraction(math.sqrt(x))  # connu du calcul des specs (`_valeur`)
