"""Briques communes aux scripts g1.py à g3.py (objectifs « tableaux de signes », 2de).

Paquets : docs/archive/wip/objectifs-2de-tableaux-de-signes-progress.md. Une expression est une liste de facteurs rangés sur des
valeurs croissantes `xs` ; le tableau, les solutions et les erreurs prévues s'en déduisent (`Cas`). Un cas = une variation.
"""
import copy
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'objectifs-2de-fonctions'))

import commun as _commun  # noqa: E402
from commun import *  # noqa: E402,F401,F403
from commun import case, ens, err, var, variation  # noqa: E402,F401

TS = 'Algèbre > Inéquations : produit et quotient > tableau de signes'
AFF = 'Fonctions > Fonctions affines > variations et signe'
QUOTIENT = 'Algèbre > Équations : produit et quotient > équation quotient'
N2 = ('2',)
RESOUS = 'Résous.'
SYMB = ['<', '\\leqslant ', '>', '\\geqslant ']


def v(x):
    """Gabarit d'une valeur : `v('a')` → `{{a}}`, `v('a+1')` → `{{eval:a+1}}`, `v('0')` → `0`."""
    if x.isdigit():
        return x
    return '{{%s}}' % x if x.isalnum() else '{{eval:%s}}' % x


def oppose(x):
    return '0' if x == '0' else f'-({x})'


class Facteur:
    """`tex` : écriture ; `i` : rang de la valeur qui l'annule (None : constante) ; `s` : signe à droite ; `pair` : carré."""

    def __init__(self, tex, i, s=1, pair=False):
        self.tex, self.i, self.s, self.pair = tex, i, s, pair

    def signes(self, n):
        if self.i is None or self.pair:
            return [self.s] * (n + 1)
        return [self.s if k > self.i else -self.s for k in range(n + 1)]

    def marques(self, n):
        return ['z' if k == self.i else 'rien' for k in range(n)]


def plus(a, x, i):
    """a*(X - x), a > 1 : `ax + b` (a = '1' : `x + b`)."""
    return Facteur('x' + v0(f'-({x})') if a == '1' else v(a) + 'x' + v0(f'-{a}*({x})'), i)


def moins(a, x, i):
    """-a*(X - x) : `-ax + b` (a = '1' : `-x + b`)."""
    return Facteur('-x' + v0(x) if a == '1' else '-' + v(a) + 'x' + v0(f'{a}*({x})'), i, -1)


def retro(a, x, i):
    """a*(x - X), x > 0 : `b - ax`."""
    return Facteur((v(x) if a == '1' else v(f'{a}*({x})')) + '-' + ('' if a == '1' else v(a)) + 'x', i, -1)


def v0(x):
    return '{{%s;+}}' % x if x.isalnum() else '{{eval:%s;+}}' % x


XX = lambda i: Facteur('x', i)  # noqa: E731


def carre(f):
    return Facteur(f'({f.tex})^2', f.i, 1, True)


def par(f):
    return f.tex if f.i is None or f.pair or re.fullmatch(r'(\{\{\w+\}\}|\d+)?[xt]', f.tex) else f'({f.tex})'


class Cas:
    """`num`, `den` : facteurs ; `xs` : valeurs croissantes (expressions)."""

    def __init__(self, xs, num, den=()):
        self.xs, self.num, self.den = xs, list(num), list(den)
        n = len(xs)
        self.signes = [1] * (n + 1)
        for f in self.num + self.den:
            self.signes = [a * b for a, b in zip(self.signes, f.signes(n))]
        self.marques = ['rien'] * n
        for f in self.num:
            if f.i is not None:
                self.marques[f.i] = 'z'
        for f in self.den:
            if f.i is not None:
                self.marques[f.i] = '||'

    @staticmethod
    def _produit(fs):
        return fs[0].tex if len(fs) == 1 else ''.join(par(f) for f in fs)

    @property
    def tex(self):
        if not self.den:
            return self._produit(self.num)
        return '\\dfrac{ %s }{ %s }' % (self._produit(self.num), self._produit(self.den))

    def lignes(self, seule=False, nom='f(x)'):
        n = len(self.xs)
        ls = [] if seule or len(self.num + self.den) == 1 else [(f.tex, f.signes(n), f.marques(n)) for f in self.num + self.den]
        return ls + [(nom, self.signes, self.marques)]

    def tableau(self, cache=False, seule=False, nom='f(x)'):
        q = '?' if cache else ''
        X = [v(x) for x in self.xs]
        bornes = ['-inf'] + X + ['+inf']
        t = '```variation\nvariable: x\ndomain: ' + ', '.join(['-inf'] + [q + x for x in X] + ['+inf']) + '\n'
        for tex, sg, mq in self.lignes(seule, nom):
            t += f'\nsign: {tex}\n'
            for k, s in enumerate(sg):
                t += f'  {bornes[k]},{bornes[k + 1]}: {q}{"+" if s > 0 else "-"}\n'
                if k < len(X) and (cache or mq[k] != 'rien'):
                    t += f'  {X[k]}: {q}{mq[k]}\n'
        return t + '```'

    def cases(self, seule=False, erreurs=None):
        """Cases d'un `tableau(cache=True)`, dans l'ordre de lecture ; `erreurs` : une liste par valeur de x."""
        cs = [cellule(v(x), (erreurs or {}).get(i)) for i, x in enumerate(self.xs)]
        for _, sg, mq in self.lignes(seule):
            for k, s in enumerate(sg):
                cs.append(cellule('+' if s > 0 else '-'))
                if k < len(mq):
                    cs.append(cellule(mq[k]))
        return cs

    def solutions(self, s, xs=None, marques=None, beau=False):
        """Ensemble des x où l'expression est `SYMB[s]` 0."""
        X = [v(x) for x in (xs or self.xs)]
        mq = marques or self.marques
        voulu, large = (-1 if s < 2 else 1), s % 2 == 1
        dans = [m == 'z' and large for m in mq]
        morceaux, debut = [], ('-\\infty', ']')
        for k, sg in enumerate(self.signes):
            fin = k == len(X)
            if sg == voulu:
                if debut is None:
                    debut = (X[k - 1], '[' if dans[k - 1] else ']')
                if fin:
                    morceaux.append((*debut, '+\\infty', '['))
                elif not (dans[k] and self.signes[k + 1] == voulu):
                    morceaux.append((*debut, X[k], ']' if dans[k] else '['))
                    debut = None
            else:
                debut = None
                if not fin and dans[k] and self.signes[k + 1] != voulu:
                    morceaux.append((X[k],))
        if beau:
            ts = ['\\{ %s \\}' % m[0] if len(m) == 1 else f'\\left{m[1]}{m[0]}\\,;{m[2]}\\right{m[3]}' for m in morceaux]
        else:
            ts = ['\\{ %s \\}' % m[0] if len(m) == 1 else f'{m[1]}{m[0]};{m[2]}{m[3]}' for m in morceaux]
        return '\\cup '.join(ts) if ts else '\\varnothing'


def cellule(attendu, erreurs=None):
    """Case d'un tableau : la valeur sert aux specs, puis `modele` la vide (le bloc la porte)."""
    return {**case(attendu, erreurs), 'cellule': True}


M_SIGNE = 'Tu as pris les intervalles de l\'autre signe : relis le sens de l\'inégalité.'
M_CROCHET = 'Regarde si l\'inégalité est stricte ou large : les valeurs où l\'expression est nulle sont-elles solutions ?'
M_BARRE = 'Une valeur interdite n\'est jamais solution : le crochet y est toujours ouvert.'
M_RACINES = 'Vérifie les valeurs qui annulent chaque facteur : remplace $x$ par ta valeur.'


def erreurs_solutions(c, s, racines=True):
    es = [err(c.solutions(s ^ 2), 'Autre signe', M_SIGNE)]
    if 'z' in c.marques:
        es.append(err(c.solutions(s ^ 1), 'Crochet', M_CROCHET))
    if '||' in c.marques and s % 2:
        es.append(err(c.solutions(s, marques=['z' if m == '||' else m for m in c.marques]), 'Valeur interdite', M_BARRE))
    if racines:
        es.append(err(c.solutions(s, xs=[oppose(x) for x in reversed(c.xs)], marques=c.marques[::-1]), 'Signe des valeurs', M_RACINES))
    return es


def etapes(c, nom='f(x)', nommer=False):
    """Valeurs qui annulent, puis tableau."""
    vals = []
    for f in c.num + c.den:
        if f.i is None:
            vals.append(f'Le nombre ${f.tex}$ est {"positif" if f.s > 0 else "négatif"} et ne s\'annule jamais.')
        else:
            t = f'${f.tex}=0$ pour $x={v(c.xs[f.i])}$' if f.tex != 'x' else 'Le facteur $x$ est nul pour $0$'
            t += ' (un carré n\'est jamais négatif)' if f.pair else ''
            vals.append(t + (' (valeur interdite).' if f in c.den else '.'))
    regle = 'Dans chaque colonne, on applique la règle des signes' + (', la même que pour un produit.' if c.den else '.') if len(c.num + c.den) > 1 else f'Le nombre qui multiplie $x$ est {"positif : $f(x)$ est négatif, puis positif" if c.num[0].s > 0 else "négatif : $f(x)$ est positif, puis négatif"}.'
    if nommer:
        regle = f'On note $f(x)$ ce {"quotient" if c.den else "produit"}. ' + regle
    return vals + [regle, c.tableau(nom=nom)]


def groupe2(chemin, noeud):
    ecrire = _commun.groupe(chemin, noeud, N2)

    def modele(nom, *a, **k):
        ecrire(nom, *a, **k)
        f = os.path.join(chemin, nom + '.json')
        m = json.load(open(f, encoding='utf-8'))
        ajout = []
        for i, va in enumerate(m['variations']):
            bs = va.get('blanks', [])
            if not any('cellule' in b for b in bs):
                continue
            derniere = len(bs) - (2 * sum(1 for b in bs if b['expectedAnswer'].startswith(('{{', '0'))) + 1)
            for s in [s for s in m['testSpecs'] if s['variationIndex'] == i and s['expected']['status'] == 'correct']:
                t = copy.deepcopy(s)
                t['description'], t['expected'] = 'signes de la dernière ligne inversés', {'status': 'incorrect'}
                t['answers'] = [{'+': '-', '-': '+'}.get(r, r) if j >= derniere else r for j, r in enumerate(t['answers'])]
                ajout.append(t)
                if '||' in s['answers']:
                    t = copy.deepcopy(s)
                    t['description'], t['expected'] = 'un 0 à la place de la double barre', {'status': 'incorrect'}
                    t['answers'] = ['z' if r == '||' else r for r in t['answers']]
                    ajout.append(t)
            for b in bs:
                b.pop('cellule', None)
                b['expectedAnswer'] = ''
        m['testSpecs'] += ajout
        with open(f, 'w', encoding='utf-8') as s:
            json.dump(m, s, ensure_ascii=False, indent='\t')
            s.write('\n')

    return modele


# Deux valeurs p < q, non nulles et non opposées.
PQ = [var('p', '-7..3!0'), var('g', '2..6'), var('q', 'eval:p+g')]
CPQ = ['q != 0', 'p+q != 0']
