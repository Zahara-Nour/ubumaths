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


def figure(kind, axes, classes_, description, titre=None, retrait='', petite=False):
    """Bloc `histogramme` ou `frequences-cumulees` ; `classes_` : [(borne gauche, borne droite, valeur)]."""
    lignes = ['```' + kind] + (['titre: ' + titre] if titre else []) + ['axes: ' + axes] + [f'[{a} ; {b}[ = {v}' for a, b, v in classes_] + (['taille: petite'] if petite else []) + ['description: ' + description, '```']
    return ('\n' + retrait).join(lignes)


def borne(i, x0='x0', h='h'):
    """La borne x0 + i·h (0 = gauche de la première classe)."""
    return '{{%s}}' % x0 if i == 0 else '{{eval:%s+%d*%s}}' % (x0, i, h)


def intervalle(i):
    return '$\\left[%s\\,;%s\\right[$' % (borne(i), borne(i + 1))


def classes(valeurs):
    return [(borne(i), borne(i + 1), v) for i, v in enumerate(valeurs)]


def trois_figures(kind, axes, p, ordres, description):
    """Trois graphiques l'un sous l'autre (dans les propositions, ils sont coupés à droite sur téléphone).

    `ordres` : l'ordre des classes du bon graphique, puis des deux mauvais ; `o` (0, 1 ou 2) est la place du bon.
    Variables à ajouter : TROIS_PLACES. Réponses fausses : (o + 1) mod 3, puis (o + 2) mod 3.
    """
    blocs = []
    for j in range(3):
        valeurs = ['{{if:g%d==0|{{%s%d}}|{{if:g%d==1|{{%s%d}}|{{%s%d}}}}}}' % (j, p, a, j, p, b, p, c) for a, b, c in zip(*ordres)]
        blocs.append(figure(kind, axes, classes(valeurs), description + ' : ' + ' ; '.join(valeurs) + '.', titre=f'Graphique {j + 1}', petite=True))
    return '\n\n'.join(blocs)


TROIS_PLACES = [var('o', '0|1|2')] + [var(f'g{j}', f'eval:mod({j}-o+3,3)') for j in range(3)]
GRAPHIQUES = choix(['le graphique 1', 'le graphique 2', 'le graphique 3'], melanger=False)


# Niveau et régularité : quatre phrases dans un ordre fixe, indice 2·(niveau : 0 = A) + (régularité : 0 = A)
def quatre(meilleur, regulier, a, b):
    return choix([f'{meilleur}\u00a0: {x}\u00a0; {regulier}\u00a0: {y}' for x in (a, b) for y in (a, b)], melanger=False)


def case_quatre(niveau, regularite, message_niveau, message_regularite):
    j = f'2*{niveau}+{regularite}'
    return case('{{eval:%s}}' % j, [err('{{eval:2*%s+1-%s}}' % (niveau, regularite), 'Régularité échangée', message_regularite), err('{{eval:2*(1-%s)+%s}}' % (niveau, regularite), 'Niveau échangé', message_niveau),
                                    err('{{eval:2*(1-%s)+1-%s}}' % (niveau, regularite), 'Tout échangé', message_niveau)])
