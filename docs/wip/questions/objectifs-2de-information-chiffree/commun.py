"""Briques communes aux scripts g1.py à g5.py (objectifs de l'information chiffrée, 2de).

Paquets : docs/archive/wip/objectifs-2de-information-chiffree-progress.md. Messages d'erreur en mots : le juge réécrit les formules.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

from objectifs_suites_commun import case, choix, cocher, distinctes, err, groupe, qcm, spec, var, variation  # noqa: E402,F401

G = ('2',)
FORMES = 'Nombres et calculs > Décimaux : numération'
EFFECTIFS = 'Statistiques > Représenter des données > effectifs et fréquences'
POURCENT = 'Proportionnalité > Pourcentages > calculs de pourcentages'
COMPARER = 'Algèbre > Inégalités > comparaison et encadrement'
EVOLUTION = 'Proportionnalité > Évolutions > variations en pourcentage'
SUCCESSIVES = 'Proportionnalité > Évolutions > évolutions successives et réciproque'
BOUCLE = 'Algorithmique > Boucles > boucle bornée'


def arrondi(attendu, chiffres, erreurs):
    """Case dont la réponse est arrondie à `chiffres` décimales."""
    return case(attendu, erreurs, precision={'type': 'decimal', 'digits': chiffres})


def deux(juste, message, nom='Mauvais choix'):
    """Case d'un choix à deux options : `juste` est 0, 1 ou une variable qui vaut 0 ou 1."""
    if juste in (0, 1):
        return case(str(juste), [err(str(1 - juste), nom, message)])
    return case('{{%s}}' % juste, [err('{{eval:1-%s}}' % juste, nom, message)])
