"""Recompte par énumération les réponses des modèles neufs du dénombrement, sans aucune formule de dénombrement.

Usage : python3 docs/wip/questions/objectifs-denombrement-controle.py   (depuis la racine, moins d'une minute)
"""
import glob
import json
import os
import re
from fractions import Fraction as F
from itertools import combinations as C
from itertools import permutations as P
from itertools import product

from objectifs_denombrement_commun import valeur


def n_(it):
    return sum(1 for _ in it)


def listes(n, k, garde=lambda c: True):
    return sum(1 for c in product(range(n), repeat=k) if garde(c))


def groupes(n, k, garde=lambda c: True):
    return sum(1 for c in C(range(n), k) if garde(c))


def proba(it, garde):
    cas = list(it)
    return F(sum(1 for c in cas if garde(c)), len(cas))


def chemins(p, q):
    return 1 if p == 0 or q == 0 else chemins(p - 1, q) + chemins(p, q - 1)


def sous(n, m, k):  # nombre de parties de k éléments pris parmi n dont exactement m… (éléments 0 à m−1 = le groupe)
    return lambda g: groupes(n, k, lambda c: sum(x < m for x in c) == g)


def parties(n, garde):
    return sum(garde(sum(b)) for b in product((0, 1), repeat=n))


deux = lambda c: c.count(0) == 2
CAS = {  # fichier : une liste par variation de (valeurs, compte)
    'O3a': [[('a=6 b=4', 10)], [('a=20 b=12', 32)]],
    'O3b': [[('n=52', n_(x for x in range(52) if x // 13 == 0 or x % 13 == 0))], [('n=32', n_(x for x in range(32) if x // 8 == 0 or x % 8 < 3))],
            [('n=%d p=%d' % (n, p), n_(x for x in range(1, n + 1) if x % p == 0 or x % 5 == 0)) for n in (31, 44, 59, 60) for p in (2, 3)]],
    'O4a': [[('a=3 b=4 c=2', n_(product(range(3), range(4), range(2))))]] * 2,
    'O4b': [[('a=5 b=6 c=3', n_(product(range(5), range(6))) + n_(product(range(6), range(3))))],
            [('a=6 b=5 c=4 d=7', n_(product(range(6), range(5))) + n_(product(range(4), range(7))))]],
    'O5a': [[('k=4 m=5', listes(5, 4))], [('k=4 m=7', listes(7, 4))], [('k=4 m=8', listes(8, 4))]],
    'O5b': [[('k=4', listes(10, 4, lambda c: c[0]))], [('k=3', listes(10, 3, lambda c: c[-1] % 2 == 0))], [('k=2', listes(26, 2, lambda c: c[0] < 6))]],
    'O6a': [[('n=7', parties(7, lambda t: True))]] * 3,
    'O6b': [[('n=7', parties(7, lambda t: t > 0))]] * 3,
    'O8a': [[('n=8 k=3', n_(P(range(8), 3)))]] * 3 + [[('n=7 k=4', n_(P(range(7), 4)))]],
    'O8b': [[('p=2 m=6', listes(10, 2) * n_(P(range(6), 2)))], [('p=2 m=5', listes(5, 2) * n_(P(range(10), 3)))]],
    'O9a': [[('n=6', n_(P(range(6))))]] * 3,
    'O9b': [[('n=6', n_(p for p in P(range(6)) if p[0] == 0))]] * 2 + [[('n=6', n_(p for p in P(range(6)) if p[0] == 0 or p[-1] == 0))]],
    'O10': [[('n=12 k=3', groupes(12, 3))]] * 3 + [[('n=9 k=2', groupes(9, 2))]],
    'O11a': [[('n=8 k=3', listes(2, 8, lambda c: sum(c) == 3))]] * 2,
    'O11b': [[('a=2 b=1 p=5 q=4', chemins(5, 4)), ('a=3 b=3 p=2 q=4', chemins(2, 4))]],
    'O12a': [[('n=11', groupes(11, 2))], [('n=10', groupes(10, 3))]],
    'O13': [[('n=12 k=5', 7)]],
    'O14b': [[('n=8 k=2', groupes(8, 3))], [('n=8 k=2', groupes(8, 2))]],
    'O15a': [[('n=7', parties(7, lambda t: True))]] * 2,
    'O15b': [[('n=6', parties(6, g))] for g in (lambda t: t >= 1, lambda t: t <= 5, lambda t: 1 <= t <= 5, lambda t: t >= 2)],
    'O17a': [[('f=5 g=7 k=4', groupes(12, 4) - sous(12, 5, 4)(0))], [('k=4', groupes(32, 4, lambda c: min(c) < 4))], [('n=13 k=4', groupes(13, 4, lambda c: min(c) < 3))]],
    'O17b': [[('k=4', listes(10, 4, lambda c: 7 in c))], [('k=4', listes(6, 4, lambda c: 5 in c))], [('k=3', listes(26, 3, lambda c: min(c) < 6))]],
    'O18a': [[('k=3', groupes(32, 5, lambda c: c[2] < 8 <= c[3]))], [('a=6 c=5 k=2', sous(11, 6, 4)(2))], [('a=7 c=6 k=3', sous(13, 7, 5)(3))]],
    'O18b': [[('k=5', listes(10, 5, deux))], [('k=5', listes(6, 5, deux))], [('k=6', listes(4, 6, deux))]],
    'O19a': [[('a=5 c=4 k=2', proba(C(range(9), 3), lambda c: sum(x < 5 for x in c) == 2))], [('a=5 c=6 k=2', proba(C(range(11), 4), lambda c: sum(x < 5 for x in c) == 2))]],
    'O19b': [[('k=3', proba(C(range(32), 3), lambda c: min(c) < 4))], [('n=11 k=3', proba(C(range(11), 3), lambda c: min(c) < 3))]],
    'O19c': [[('k=4', proba(product(range(10), repeat=4), lambda c: len(set(c)) == 4))], [('k=4', proba(product(range(6), repeat=4), lambda c: len(set(c)) == 4))]],
    'O20a': [[('k=2', listes(36, 2) + listes(36, 3))], [('k=2', listes(26, 2) + listes(10, 3))]],
    'O20b': [[('k=6', listes(4, 6, lambda c: c[0] == 0 and c[-1] == 3))], [('k=6', listes(4, 6, lambda c: c[0] in (0, 2) and c[-1] == 1))]],
    'O20c': [[('n=9', groupes(9, 2))], [('n=9', n_(P(range(9), 2)))], [('n=6', 2 * groupes(6, 2))]],
}
faux = total = 0
vus = set()
for chemin in sorted(glob.glob('scripts/questions/tspe-objectifs-denombrement-*/*.json')):
    nom = os.path.basename(chemin).split('-')[0]
    if nom not in CAS:
        continue
    vus.add(nom)
    variations = json.load(open(chemin, encoding='utf-8'))['variations']
    assert len(variations) == len(CAS[nom]), nom
    for v, essais in zip(variations, CAS[nom]):
        for vals, compte in essais:
            c = F(compte)
            attendu = str(c.numerator) if c.denominator == 1 else '\\frac{%d}{%d}' % (c.numerator, c.denominator)
            obtenu = valeur(v['blanks'][0]['expectedAnswer'], dict(x.split('=') for x in vals.split()))
            total += 1
            if obtenu != attendu:
                faux += 1
                print('FAUX', nom, vals, 'modèle', obtenu, 'énumération', attendu)
assert vus == set(CAS), set(CAS) - vus
sans = sorted({re.sub(r'-.*', '', os.path.basename(c)) for c in glob.glob('scripts/questions/tspe-objectifs-denombrement-*/*.json')} - vus)
print('%d comptes, %d faux ; non recomptés (choix, écritures) : %s' % (total, faux, ' '.join(sans)))
