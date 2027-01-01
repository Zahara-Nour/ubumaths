"""Briques communes aux scripts g1.py à g4.py (objectifs de « Résoudre x² = a », 3e).

Paquets validés : docs/wip/objectifs-3e-racine-carree-progress.md, étape 2. À lancer depuis la racine du dépôt.
"""
import importlib.util
import math
import os
import re
import sys
from fractions import Fraction

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, '..'))
_s = importlib.util.spec_from_file_location('commun3puissances', os.path.join(ICI, '..', 'objectifs-3e-puissances', 'commun.py'))
p3 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(p3)
suites = p3.c2._suites
_insecable = p3.insecable


def insecable(x):
    """Comme en 3e-puissances, et aussi devant « ? » en fin de phrase et autour des guillemets."""
    if isinstance(x, str):
        return re.sub(r' \?(?=\n|$)', '\u00a0?', _insecable(x)).replace('« ', '«\u00a0').replace(' »', '\u00a0»')
    if isinstance(x, list):
        return [insecable(y) for y in x]
    return {k: insecable(v) for k, v in x.items()} if isinstance(x, dict) else x


p3.insecable = insecable
case, cocher, distinctes, echange, err, ev, geste, groupe, positions, qcm, spec, var, variation = (
    p3.case, p3.cocher, p3.distinctes, p3.echange, p3.err, p3.ev, p3.geste, p3.groupe, p3.positions, p3.qcm, p3.spec, p3.var, p3.variation)

EQ = 'Algèbre > Équations : produit et quotient > x² = a'
COURBE = 'Fonctions > Fonction carré > définition et courbe'
GRAPHIQUE = 'Fonctions > Fonction carré > x² = k, x² < k'
PROBLEME = 'Nombres et calculs > Racines carrées : calculs > techniques de calcul'
BOUCLE = 'Algorithmique > Boucles > boucle non bornée'
ALGO = {'intent': 'algorithm'}


def _valeur(expression, valeurs):
    """Comme `_valeur` des suites, avec la racine carrée et π."""
    e = expression.replace('\\pi', 'pi').replace('^', '**').replace('||', ' or ').replace('&&', ' and ')
    env = {k: Fraction(str(v)) for k, v in valeurs.items() if re.fullmatch(r'-?\d+(\.\d+)?', str(v))}
    e = re.sub(r'(?<![\w.])(\d+(?:\.\d+)?)', r'Fraction("\1")', e)
    return eval(e, {'Fraction': Fraction, 'abs': abs, 'min': min, 'max': max, 'round': round, 'floor': math.floor, 'sqrt': math.sqrt,
                    'pi': math.pi, 'gcd': lambda a, b: math.gcd(int(a), int(b)), 'mod': lambda a, b: a % b}, env)


suites._valeur = _valeur


def dixieme(x):
    return ev('round(10*(%s))/10' % x, 'd')


def autre_dixieme(x):
    """L'autre dixième qui encadre x : troncature, ou excès quand l'arrondi est par défaut."""
    return ev('(2*floor(10*(%s))+1-round(10*(%s)))/10' % (x, x), 'd')


def arrondi(x, erreurs=()):
    """Case arrondie au dixième ; le mauvais arrondi est toujours prévu. `erreurs` : (réponse, nom, message)."""
    return case(dixieme(x), [err(*e) for e in erreurs] + [err(autre_dixieme(x), 'Mauvais arrondi', 'Pour arrondir au dixième, regarde le chiffre des centièmes.')],
                precision={'type': 'decimal', 'digits': 1})


def vrai_dixieme(x):
    """Conditions : x n'est pas entier et son arrondi a un chiffre après la virgule."""
    return ['mod(round(10*(%s)),10) != 0' % x, 'floor(%s) != %s' % (x, x)]
