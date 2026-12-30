"""Briques communes aux scripts g1.py à g5.py (objectifs « variations et extrémums », 2de).

Paquets : docs/archive/wip/objectifs-2de-variations-extremums-progress.md. Les briques de « notion de fonction » servent de base.
Une courbe se déduit de son tableau de variations (`formule`) : une seule formule, lisse, sans raccord visible.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'objectifs-2de-fonctions'))

import commun as _commun  # noqa: E402
from commun import *  # noqa: E402,F401,F403
from commun import CF, LA, case, courbe, distinctes, ens, err, var, variation  # noqa: E402,F401

VAR = 'Fonctions > Généralités sur les fonctions > variations'
EXT = 'Fonctions > Généralités sur les fonctions > extremums'
COEF = 'Fonctions > Fonctions affines > coefficient directeur et ordonnée à l\'origine'
SIGNE = 'Fonctions > Fonctions affines > variations et signe'
EQAFF = 'Fonctions > Fonctions affines > équations'
WHILE = 'Algorithmique > Boucles > boucle non bornée'
N2 = ('2',)


def v(x):
    """Gabarit d'une valeur : `v('a')` → `{{a}}`, `v('a+1')` → `{{eval:a+1}}`."""
    if x.isdigit():
        return x
    return '{{%s}}' % x if x.isalnum() else '{{eval:%s}}' % x


def intervalle(a, b, g='[', d=']'):
    return f'{g}{v(a)};{v(b)}{d}'


def joli(a, b, g='[', d=']'):
    return f'\\left{g}{v(a)}\\,;{v(b)}\\right{d}'


def formule(xs, ys):
    """Fonction qui a ce tableau : f(x_0) + somme des (écart) * rampe lisse, la rampe allant de 0 à 1 sur chaque morceau."""
    morceaux, n = [v(ys[0])], len(xs) - 1
    for i in range(n):
        a, b = xs[i], xs[i + 1]
        t = f'((abs(x-({v(a)}))-abs(x-({v(b)}))+{v(f"({b})-({a})")})/{v(f"2*(({b})-({a}))")})'
        forme = f'(2*{t}-{t}^2)' if i == 0 else f'{t}^2' if i == n - 1 else f'(3*{t}^2-2*{t}^3)'
        morceaux.append(f'({v(f"({ys[i + 1]})-({ys[i]})")})*{forme}')
    return '+'.join(morceaux)


def fenetre(xs, ys):
    liste = ','.join(ys)
    return f'{v(f"min(-1,{xs[0]}-1)")} ; {v(f"max(1,{xs[-1]}+1)")}', f'{v(f"min(-1,min({liste})-1)")} ; {v(f"max(1,max({liste})+1)")}'


def trace(xs, ys, taille='moyenne', cadre=None, plus='', nom=True, description='Courbe d\'une fonction f.', formule_=None):
    x, y = cadre or fenetre(xs, ys)
    return courbe(x, y, f'f(x) = {formule_ or formule(xs, ys)} sur [{v(xs[0])} ; {v(xs[-1])}]   bleu' + ('   nom=C_f' if nom else '') + plus, description, taille=taille)


def places(s, n):
    """Position des valeurs : s = 1 si la première flèche monte."""
    return [('bottom' if (i % 2 == 0) == (s > 0) else 'top') for i in range(n)]


def tableau(xs, ys, s, cache=False, nom='f(x)'):
    """Tableau de variations ; `cache` : abscisses intérieures, valeurs et flèches à compléter."""
    q = '?' if cache else ''
    n = len(xs)
    dom = ', '.join((q if 0 < i < n - 1 else '') + v(x) for i, x in enumerate(xs))
    lignes = [f'  {v(x)}: {q}{v(y)}, {p}' for x, y, p in zip(xs, ys, places(s, n))]
    if cache:
        lignes += [f'  {v(xs[i])},{v(xs[i + 1])}: ?flèche' for i in range(n - 1)]
    return f'```variation\nvariable: x\ndomain: {dom}\n\nvariation: {nom}\n' + '\n'.join(lignes) + '\n```'


def cellule(attendu, erreurs=None):
    """Case d'un tableau : la valeur sert aux specs, puis `modele` la vide (le bloc la porte)."""
    return {**case(attendu, erreurs), 'cellule': True}


def cellules(xs, ys, s, erreurs_x=None, erreurs_y=None):
    """Cases d'un `tableau(cache=True)`, dans l'ordre de lecture."""
    n = len(xs)
    cases = [cellule(v(x), (erreurs_x or {}).get(i)) for i, x in enumerate(xs) if 0 < i < n - 1]
    for i, y in enumerate(ys):
        cases.append(cellule(v(y), (erreurs_y or {}).get(i)))
        if i < n - 1:
            cases.append(cellule('↗' if (i % 2 == 0) == (s > 0) else '↘'))
    return cases


def blocs(options, melanger=True):
    """Bloc choix dont les options sont des blocs (courbes)."""
    return '````choix\n' + ('' if melanger else 'melanger: non\n') + ''.join('- ' + o.replace('\n', '\n  ') + '\n' for o in options) + '````'


def groupe2(chemin, noeud):
    ecrire = _commun.groupe(chemin, noeud, N2)

    def modele(nom, *a, **k):
        ecrire(nom, *a, **k)
        f = os.path.join(chemin, nom + '.json')
        m = json.load(open(f, encoding='utf-8'))
        for va in m['variations']:
            for b in va.get('blanks', []):
                if b.pop('cellule', False):
                    b['expectedAnswer'] = ''
        with open(f, 'w', encoding='utf-8') as s:
            json.dump(m, s, ensure_ascii=False, indent='\t')
            s.write('\n')

    return modele


# Points d'un tableau à une ou deux variations de sens : abscisses a < b < c (< d), écarts d'images toujours positifs.
X3 = [var('a', '-6..-3'), var('g', '3..5'), var('b', 'eval:a+g'), var('h', '3..4'), var('c', 'eval:b+h')]
X4 = X3 + [var('l', '2..3'), var('d', 'eval:c+l')]


def images(s, n, bas='2..4', debut='-2..2'):
    """Variables des images p, q, r (, t) : q est un sommet si s = 1, un creux sinon."""
    o, i = ('-', '+') if s > 0 else ('+', '-')
    vs = [var('q', debut), var('u', bas), var('w', bas), var('p', f'eval:q{o}u'), var('r', f'eval:q{o}w')]
    return vs + ([var('z', '1..3'), var('t', f'eval:r{i}z')] if n == 4 else [])


ABC, ABCD, PQR, PQRT = ['a', 'b', 'c'], ['a', 'b', 'c', 'd'], ['p', 'q', 'r'], ['p', 'q', 'r', 't']
