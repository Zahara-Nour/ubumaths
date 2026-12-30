"""Briques communes aux scripts g1.py à g6.py (objectifs du calcul algébrique, 2de).

Paquets validés : docs/wip/objectifs-2de-calcul-algebrique-progress.md, étape 2.
"""
import os
import re
import sys
from decimal import Decimal
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

import objectifs_suites_commun as _suites  # noqa: E402
from objectifs_second_degre_commun import IMPOSSIBLE  # noqa: E402
from objectifs_suites_commun import case, choix, cocher, distinctes, err, groupe, qcm, spec, var, variation  # noqa: E402,F401

G = ('2',)
CALCULE = 'Calcule.'
SEULE = 'Écris sous la forme d\'une seule puissance.'
IRREDUCTIBLE = 'Donne le résultat sous la forme d\'une fraction irréductible.'

_ecrire0, _rendre0 = _suites._ecrire, _suites.rendre


def _ecrire(v, fmt):
    """Décimal sans notation « 4.7e-05 »."""
    if not isinstance(v, bool) and fmt and 'd' in fmt and Fraction(v).denominator != 1:
        v = Fraction(v)
        return format(Decimal(v.numerator) / Decimal(v.denominator), 'f')
    return _ecrire0(v, fmt)


def _rendre(gabarit, valeurs):
    """Une variable peut être une lettre (`L` = x)."""
    for k, v in valeurs.items():
        if not re.fullmatch(r'-?\d+(\.\d+)?', str(v)):
            gabarit = gabarit.replace('{{%s}}' % k, str(v))
    return _rendre0(gabarit, valeurs)


def _spec(desc, vi, reponses, statut, variables, message=None):
    """Une lettre se fixe par `x|x` : `x` seul serait lu comme une variable."""
    fixees = {k: '%s|%s' % (v, v) if re.fullmatch(r'[a-z]', str(v)) else v for k, v in variables.items()}
    reponses = [IMPOSSIBLE if r == 'impossible' else r for r in reponses]
    return spec(desc, vi, reponses, statut, fixees, message)


_suites._ecrire, _suites.rendre, _suites.spec = _ecrire, _rendre, _spec


def ev(expression, fmt=''):
    return '{{eval:%s%s}}' % (expression, ';' + fmt if fmt else '')


def puissance(base, exposant):
    return '%s^{ %s }' % (base, exposant)


def frac(haut, bas, d=False):
    return '\\%s{ %s }{ %s }' % ('dfrac' if d else 'frac', haut, bas)


def calcul(formule, attendu, erreurs, variables, etapes, hint, conditions=None, forme=None, avant=''):
    """« formule = ? » ; `erreurs` : (réponse, nom, message)."""
    return variation(avant + '$$%s=?$$' % formule, variables, [case(attendu, [err(*e) for e in erreurs], forme)], etapes, hint, conditions)
