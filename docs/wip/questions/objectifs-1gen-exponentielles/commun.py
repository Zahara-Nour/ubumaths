"""Briques communes aux scripts g1.py à g4.py (objectifs des fonctions exponentielles, 1re générale).

BO de 1re générale : x positif, a strictement positif ; ni exposant négatif, ni logarithme, ni nombre e.
Paquets : docs/archive/wip/objectifs-1gen-exponentielles-progress.md.
"""
import math
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

import objectifs_suites_commun as _suites  # noqa: E402
from objectifs_suites_commun import case, choix, cocher, err, groupe, qcm, spec, var, variation  # noqa: E402,F401

G = ('1_GEN',)
AX = 'Fonctions > Fonction exponentielle > fonctions x ↦ aˣ'
EXPO = 'Fonctions > Fonction exponentielle > croissance et décroissance exponentielles'
TAUX = 'Proportionnalité > Évolutions > taux d\'évolution moyen'
SEUIL = 'Suites > Modèles d\'évolution > seuil'
LIB = {'pattern': 'u'}

# Les specs se calculent avec ln, et avec les arrondis à N décimales de l'appli (`;a2`).
_valeur0, _ecrire0 = _suites._valeur, _suites._ecrire


def _valeur(expression, valeurs):
    sans_ln = re.sub(r'\bln\(', 'ln(', expression)
    e = sans_ln.replace('^', '**').replace('||', ' or ').replace('&&', ' and ')
    env = {k: Fraction(str(v)) for k, v in valeurs.items() if re.fullmatch(r'-?\d+(\.\d+)?', str(v))}
    e = re.sub(r'(?<![\w.])(\d+(?:\.\d+)?)', r'Fraction("\1")', e)
    return eval(e, {'Fraction': Fraction, 'abs': abs, 'min': min, 'max': max, 'round': lambda x: math.floor(x + Fraction(1, 2)),
                    'floor': math.floor, 'ln': math.log, 'gcd': lambda a, b: math.gcd(int(a), int(b)), 'mod': lambda a, b: a % b}, env)


def _ecrire(v, fmt):
    m = re.search(r'a(\d)', fmt or '')
    return f'{float(v):.{m[1]}f}' if m else _ecrire0(v, fmt)


_suites._valeur, _suites._ecrire = _valeur, _ecrire


def ecarts(marge, *expressions):
    """Conditions : deux à deux séparées de plus de `marge`."""
    return [f'abs(({a})-({b})) > {marge}' for i, a in enumerate(expressions) for b in expressions[i + 1:]]


def arrondi(expression, n):
    p = 10 ** n
    return '{{eval:round(%s)}}' % expression if n == 0 else '{{eval:round(%d*(%s))/%d;a%d}}' % (p, expression, p, n)


def approche(expression, erreurs, n=2):
    """Case arrondie à n décimales ; `erreurs` : (expression, nom, message)."""
    return case(arrondi(expression, n), [err(arrondi(x, n), nom, m) for x, nom, m in erreurs], precision={'type': 'decimal', 'digits': n})


def lecture(expression, erreurs, tolerance):
    """Case lue sur un graphique ; `erreurs` : (expression, nom, message)."""
    lu = '{{eval:round(10*(%s))/10;d}}'
    return case(lu % expression, [err(lu % x, nom, m) for x, nom, m in erreurs], precision={'mode': 'absolute', 'type': 'tolerance', 'tolerance': tolerance})


def dec(attendu, erreurs):
    return {**case(attendu, erreurs), 'acceptDecimal': True}


def courbe(x, y, grille, corps, description, taille='moyenne', axes=None):
    return (f'```courbe\nx: {x}\ny: {y}\ngrille: {grille}\n' + (f'axes: {axes}\n' if axes else '') + f'{corps}\ntaille: {taille}\ndescription: {description}\n```')


def fonction(formule):
    return f'La fonction $f$ est définie sur $[0\\,;+\\infty[$ par $f(x)={formule}$.'
