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
