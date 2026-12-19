"""Ajoute les erreurs prévues (et leurs specs) aux 12 modèles publiés repris dans les séries du chapitre
« Multiplier des fractions » de 4e : d14fe0cf, 4f4a5c94, 90dca27a (v0), 70c52ae9 (v1), b2af6f39, f4e3c18f,
f705befd, 25b78a6f, 4bbe387a, 23b29a15, a635df43, 63a06b04 (v1, v3). Chantier series-4e-fractions, phase 0
du lot (groupe N), validée par David le 2026-12-18.

Source : l'instantané de prod `scripts/questions/4e-series-fractions-publies/` (export du 2026-12-18) ;
sortie : `scripts/questions/4e-series-fractions-erreurs/`, lot `fractions-erreurs-4` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases ciblées (aucune n'en avait) et les `testSpecs` (une spec
`incorrect` par erreur prévue, avec son message). Ni énoncés, ni variables, ni réponses, ni corrections, ni
specs existantes.

Le juge compare la VALEUR (`8/6` déclenche `4/3`) : une erreur qui tombe sur la bonne réponse ou sur une autre
erreur de la case porte une garde : sur ces tirages, elle reprend la première erreur de la case (« doublon
inerte » : même valeur, même message), par `{{if:garde|erreur|première}}` dans la réponse et dans le message.
`verifier()` parcourt TOUS les tirages (domaines et conditions des modèles énumérés).

b2af6f39 : deux erreurs seulement (signe oublié, fraction inversée) ; une troisième ne serait pas une erreur
d'élève. 23b29a15 : la division à l'envers ne donne jamais un entier (b ÷ ab) ; remplacée par « numérateur
(ou dénominateur) du résultat recopié ».

Usage : python3 docs/wip/questions/series-4e-fractions-erreurs.py
"""
import copy
import json
import os
import re
from fractions import Fraction as Fr
from itertools import product
from math import gcd

SOURCE = 'scripts/questions/4e-series-fractions-publies'
SORTIE = 'scripts/questions/4e-series-fractions-erreurs'


# Tirages (domaines et conditions des modèles, énumérés)

def simplifier_dom(liste_a):
    return [{'a': a, 'b': b, 'c': c} for a in liste_a for b in range(1, 10) if gcd(b, a) == 1
            for c in range(2, 10) if gcd(c, a) == 1 and gcd(c, b) == 1]


D14 = simplifier_dom([2, 3, 5])
D4F = simplifier_dom([2, 3, 5, 7, 11])
D90 = [{'a': a, 'b': b, 'c': c} for a in range(2, 10) for b in range(1, 10) if b % a != 0 for c in range(2, 10)]
D70 = [{'X': X} for X in range(1, 100) if X % 10 != 0]
DB2 = [{'a': a, 'b': b} for a in range(1, 10) for b in range(2, 10) if gcd(a, b) == 1]
DF4 = [{'a': a, 'b': b, 'c': c, 'd': d} for a, b in product(range(2, 10), repeat=2)
       for c, d in product(range(2, 10), repeat=2)
       if gcd(c, a) == 1 and gcd(c, b) == 1 and gcd(d, a) == 1 and gcd(d, b) == 1]
REL = [s * m for m in range(2, 10) for s in (-1, 1)]
DREL = [{'a': a, 'b': b, 'c': c, 'd': d} for a, b in product(REL, repeat=2) for c, d in product(REL, repeat=2)
        if gcd(c, a) == 1 and gcd(c, b) == 1 and gcd(d, a) == 1 and gcd(d, b) == 1]
DF7_0 = [t for t in DREL if t['a'] * t['b'] * t['c'] * t['d'] < 0]
DF7_1 = [t for t in DREL if t['a'] * t['b'] * t['c'] * t['d'] > 0]
D25 = [{'a': a, 'b': b, 'c': c, 'd': d} for a, b, c, d in product(range(2, 10), repeat=4)
       if gcd(a * b, c * d) < c * d]
D4B = [{'a': a, 'b': b, 'c': c} for a in range(2, 10) for b in range(2, 10) if b != a
       for c in range(2, 10) if c != a and gcd(c, b) == 1]


def de_dom(bmin, bmax, amin, cond):
    return [{'a': a, 'b': b, 'c': c, 'd': d} for b in range(bmin, bmax + 1) for a in range(amin, b)
            for d in range(bmin, bmax + 1) for c in range(amin, d) if cond(a, b, c, d)]


DA6_0 = de_dom(2, 10, 1, lambda a, b, c, d: gcd(a, b) == 1 and gcd(c, d) == 1 and gcd(a * c, b * d) == 1)
DA6_1 = de_dom(2, 10, 1, lambda a, b, c, d: gcd(a, b) == 1 and gcd(c, d) == 1 and gcd(a * c, b * d) > 1
               and (a * c) % (b * d) != 0)
DA6_2 = de_dom(3, 6, 2, lambda a, b, c, d: gcd(a, b) == 1 and gcd(c, d) == 1)
D63_1 = de_dom(2, 5, 1, lambda a, b, c, d: True)
D63_3 = de_dom(2, 5, 1, lambda a, b, c, d: b * d <= 12)


# Gabarits : `{{x}}` et `{{eval:…}}` (entiers), résolus aussi en Python pour la vérification et les specs

def resoudre(texte, t):
    """Message tel que résolu pour les variables d'une spec (entiers seulement)."""
    def ev(m):
        v = Fr(eval(m.group(1), {'gcd': gcd, 'abs': abs}, dict(t))).limit_denominator()
        assert v.denominator == 1, (texte, t)
        return str(v.numerator)
    texte = re.sub(r'\{\{eval:([^}]*)\}\}', ev, texte)
    return re.sub(r'\{\{(\w+)\}\}', lambda m: str(t[m.group(1)]), texte)


def garde_ok(garde, t):
    return eval(garde.replace('&&', ' and '), {'gcd': gcd, 'abs': abs}, dict(t))


def fr(n, d):
    """Valeur et écriture tapée par l'élève (fraction telle que calculée, signe devant)."""
    v = Fr(n, d)
    if d == 1 or n % d == 0:
        return v, str(n // d)
    signe = '-' if (n < 0) != (d < 0) else ''
    return v, signe + '\\frac{' + str(abs(n)) + '}{' + str(abs(d)) + '}'


def ent(n):
    return Fr(n), str(n)


def dec(n10):
    """Nombre décimal n10 / 10, tapé avec la virgule."""
    v = Fr(n10, 10)
    s = str(abs(n10) // 10) + ',' + str(abs(n10) % 10)
    return v, ('-' if n10 < 0 else '') + s


def err(answer, calc, msg, garde=None):
    """answer : gabarit de la réponse ; calc(t) -> (valeur, écriture tapée) ; garde : condition ou None."""
    return {'answer': answer, 'calc': calc, 'msg': msg, 'garde': garde}


# Messages
INV = "Tu as inversé la fraction : le numérateur reste au numérateur."
NUM_A = "Tu as divisé le numérateur par ${{a}}$, mais pas le dénominateur : on divise les deux par le même nombre."
DEN_A = "Tu as divisé le dénominateur par ${{a}}$, mais pas le numérateur : on divise les deux par le même nombre."
NUM_G = ("Tu as divisé le numérateur par ${{eval:c*gcd(a,b)}}$, mais pas le dénominateur : on divise les deux "
         "par le même nombre.")
DEN_G = ("Tu as divisé le dénominateur par ${{eval:c*gcd(a,b)}}$, mais pas le numérateur : on divise les deux "
         "par le même nombre.")
SIGNE_OUBLI = "Tu as oublié le signe moins : le nombre est négatif."
DEC_RECOPIE = "Tu as recopié le nombre décimal : on cherche le numérateur de la fraction, un nombre entier."
FOIS_100 = "Tu as multiplié par $100$ au lieu de $10$."
SIGNE_QUOT = "Tu as oublié le signe moins : un quotient de deux nombres de signes contraires est négatif."
CROIX = "Tu as multiplié en croix : on multiplie les numérateurs entre eux et les dénominateurs entre eux."
ADD_DEN = "Tu as additionné les dénominateurs : dans un produit, on les multiplie."
COMME_SOMME = ("Tu as traité le produit comme une somme, avec un dénominateur commun : on multiplie les "
               "numérateurs entre eux et les dénominateurs entre eux.")
SIGNE_P = "Tu t'es trompé de signe : revois la règle des signes du produit."
MULT_Q = "Tu as multiplié au lieu de diviser."
RECOPIE_N = "Tu as recopié le numérateur du résultat : il faut encore le diviser."
RECOPIE_D = "Tu as recopié le dénominateur du résultat : il faut encore le diviser."
SOMME_DE = "Tu as additionné les deux fractions : prendre une fraction d'une fraction, c'est multiplier."
ADD_ND = ("Tu as additionné les numérateurs entre eux et les dénominateurs entre eux : prendre une fraction "
          "d'une fraction, c'est multiplier.")
PREMIERE = "Tu as donné la première fraction : elle se prend sur une partie seulement, pas sur le tout."
DEPART = "Tu as donné la partie de départ : il faut encore en prendre la fraction demandée."


def simplifier_errs():
    return [
        err('\\dfrac{{{b}}}{{{eval:a*c}}}', lambda t: fr(t['b'], t['a'] * t['c']), NUM_A),
        err('\\dfrac{{{eval:a*b}}}{{{c}}}', lambda t: fr(t['a'] * t['b'], t['c']), DEN_A),
        err('\\dfrac{{{c}}}{{{b}}}', lambda t: fr(t['c'], t['b']), INV)]


def produit_errs(garde_croix, garde_den):
    """f4e3c18f et 25b78a6f : a/c × b/d (« comme une somme » d'abord : elle ne tombe sur aucune autre)."""
    return [
        err('{{if:c==d|\\frac{ {{eval:a*b}} }{ {{c}} }|\\frac{ {{eval:a*d*b*c}} }{ {{eval:c*d}} }}}',
            lambda t: fr(t['a'] * t['b'], t['c']) if t['c'] == t['d']
            else fr(t['a'] * t['d'] * t['b'] * t['c'], t['c'] * t['d']), COMME_SOMME),
        err('\\frac{{{eval:a*d}}}{{{eval:b*c}}}', lambda t: fr(t['a'] * t['d'], t['b'] * t['c']), CROIX, garde_croix),
        err('\\frac{{{eval:a*b}}}{{{eval:c+d}}}', lambda t: fr(t['a'] * t['b'], t['c'] + t['d']), ADD_DEN, garde_den)]


def g(t):
    return gcd(t['a'], t['b'])


def sg(x):
    return 1 if x > 0 else -1


# Pour chaque modèle : {variation: (tirages, valeur juste, [erreurs])}
LOTS = {
    'd14fe0cf': {0: (D14, lambda t: Fr(t['b'], t['c']), simplifier_errs())},
    '4f4a5c94': {0: (D4F, lambda t: Fr(t['b'], t['c']), simplifier_errs())},
    '90dca27a': {0: (D90, lambda t: Fr(t['b'], t['a']), [
        err('\\dfrac{{{eval:a/gcd(a,b)}}}{{{eval:b/gcd(a,b)}}}', lambda t: fr(t['a'] // g(t), t['b'] // g(t)), INV),
        err('\\dfrac{{{eval:b/gcd(a,b)}}}{{{eval:a*c}}}', lambda t: fr(t['b'] // g(t), t['a'] * t['c']), NUM_G),
        err('\\dfrac{{{eval:b*c}}}{{{eval:a/gcd(a,b)}}}', lambda t: fr(t['b'] * t['c'], t['a'] // g(t)), DEN_G,
            'GARDE_90')])},
    '70c52ae9': {1: (D70, lambda t: Fr(-t['X']), [
        err('{{X}}', lambda t: ent(t['X']), SIGNE_OUBLI),
        err('{{eval:-X/10}}', lambda t: dec(-t['X']), DEC_RECOPIE),
        err('{{eval:-10*X}}', lambda t: ent(-10 * t['X']), FOIS_100)])},
    'b2af6f39': {vi: (DB2, lambda t: Fr(-t['a'], t['b']), [
        err('\\dfrac{{{a}}}{{{b}}}', lambda t: fr(t['a'], t['b']), SIGNE_QUOT),
        err('-\\dfrac{{{b}}}{{{a}}}', lambda t: fr(-t['b'], t['a']), INV)]) for vi in (0, 1)},
    'f4e3c18f': {0: (DF4, lambda t: Fr(t['a'] * t['b'], t['c'] * t['d']), produit_errs(None, 'DEN_F4'))},
    'f705befd': {vi: (dom, lambda t, s=s: s * Fr(abs(t['a'] * t['b']), abs(t['c'] * t['d'])), [
        err(('-' if s > 0 else '') + '\\frac{{{eval:abs(a*b)}}}{{{eval:abs(c*d)}}}',
            lambda t, s=s: fr(-s * abs(t['a'] * t['b']), abs(t['c'] * t['d'])), SIGNE_P),
        err(('-' if s < 0 else '') + '\\frac{{{eval:abs(a*d)}}}{{{eval:abs(b*c)}}}',
            lambda t, s=s: fr(s * abs(t['a'] * t['d']), abs(t['b'] * t['c'])), CROIX),
        err(('-' if s < 0 else '') + '\\frac{{{eval:abs(a*b)}}}{{{eval:abs(c)+abs(d)}}}',
            lambda t, s=s: fr(s * abs(t['a'] * t['b']), abs(t['c']) + abs(t['d'])), ADD_DEN, 'DEN_F7')])
        for vi, s, dom in ((0, -1, DF7_0), (1, 1, DF7_1))},
    '25b78a6f': {0: (D25, lambda t: Fr(t['a'] * t['b'], t['c'] * t['d']), produit_errs('CROIX_25', 'DEN_F4'))},
    '4bbe387a': {
        0: (D4B, lambda t: Fr(t['b'], t['c']), [
            err('\\frac{{{eval:a*a*b*c}}}{{{eval:a*c}}}',
                lambda t: fr(t['a'] ** 2 * t['b'] * t['c'], t['a'] * t['c']), COMME_SOMME),
            err('\\frac{{{eval:a*a}}}{{{eval:c*b}}}', lambda t: fr(t['a'] ** 2, t['c'] * t['b']), CROIX),
            err('\\frac{{{eval:a*b}}}{{{eval:c+a}}}', lambda t: fr(t['a'] * t['b'], t['c'] + t['a']), ADD_DEN,
                'DEN_4B')]),
        1: (D4B, lambda t: Fr(t['c'], t['b']), [
            err('\\frac{{{eval:c*b*a*a}}}{{{eval:a*b}}}',
                lambda t: fr(t['c'] * t['b'] * t['a'] ** 2, t['a'] * t['b']), COMME_SOMME),
            err('\\frac{{{eval:c*b}}}{{{eval:a*a}}}', lambda t: fr(t['c'] * t['b'], t['a'] ** 2), CROIX, 'CROIX_4B'),
            err('\\frac{{{eval:c*a}}}{{{eval:a+b}}}', lambda t: fr(t['c'] * t['a'], t['a'] + t['b']), ADD_DEN)]),
    },
    '23b29a15': {
        0: (DREL, lambda t: Fr(t['a']), [
            err('{{eval:a*b*b*c*d/abs(c*d)}}', lambda t: ent(t['a'] * t['b'] ** 2 * sg(t['c'] * t['d'])), MULT_Q),
            err('{{eval:-a}}', lambda t: ent(-t['a']), SIGNE_P),
            err('{{eval:a*b*c*d/abs(c*d)}}', lambda t: ent(t['a'] * t['b'] * sg(t['c'] * t['d'])), RECOPIE_N)]),
        1: (DREL, lambda t: Fr(t['c']), [
            err('{{eval:abs(c*d)*d}}', lambda t: ent(abs(t['c'] * t['d']) * t['d']), MULT_Q),
            err('{{eval:-c}}', lambda t: ent(-t['c']), SIGNE_P),
            err('{{eval:abs(c*d)}}', lambda t: ent(abs(t['c'] * t['d'])), RECOPIE_D)]),
        2: (DREL, lambda t: Fr(t['b']), [
            err('{{eval:a*a*b*c*d/abs(c*d)}}', lambda t: ent(t['a'] ** 2 * t['b'] * sg(t['c'] * t['d'])), MULT_Q),
            err('{{eval:-b}}', lambda t: ent(-t['b']), SIGNE_P),
            err('{{eval:a*b*c*d/abs(c*d)}}', lambda t: ent(t['a'] * t['b'] * sg(t['c'] * t['d'])), RECOPIE_N)]),
        3: (DREL, lambda t: Fr(t['d']), [
            err('{{eval:abs(c*d)*c}}', lambda t: ent(abs(t['c'] * t['d']) * t['c']), MULT_Q),
            err('{{eval:-d}}', lambda t: ent(-t['d']), SIGNE_P),
            err('{{eval:abs(c*d)}}', lambda t: ent(abs(t['c'] * t['d'])), RECOPIE_D)]),
    },
    'a635df43': {vi: (dom, lambda t: Fr(t['a'] * t['c'], t['b'] * t['d']), [
        err('\\frac{{{eval:a*d+b*c}}}{{{eval:b*d}}}', lambda t: fr(t['a'] * t['d'] + t['b'] * t['c'], t['b'] * t['d']),
            SOMME_DE),
        err('\\frac{{{eval:a*d}}}{{{eval:b*c}}}', lambda t: fr(t['a'] * t['d'], t['b'] * t['c']), CROIX,
            'CROIX_A6'),
        err('\\frac{{{eval:a+c}}}{{{eval:b+d}}}', lambda t: fr(t['a'] + t['c'], t['b'] + t['d']), ADD_ND,
            'ND_A6')])
        for vi, dom in ((0, DA6_0), (1, DA6_1), (2, DA6_2))},
    '63a06b04': {vi: (dom, lambda t: Fr(t['a'] * t['c'], t['b'] * t['d']), [
        err('\\frac{ {{eval:a*d+b*c}} }{ {{eval:b*d}} }',
            lambda t: fr(t['a'] * t['d'] + t['b'] * t['c'], t['b'] * t['d']), SOMME_DE),
        err('\\frac{ {{a}} }{ {{b}} }', lambda t: fr(t['a'], t['b']), PREMIERE),
        err('\\frac{ {{c}} }{ {{d}} }', lambda t: fr(t['c'], t['d']), DEPART, 'GARDE_63')])
        for vi, dom in ((1, D63_1), (3, D63_3))},
}

# Gardes (condition `{{if:…}}`, sans `||`), posées d'après `verifier()`
GARDES = {
    'GARDE_90': 'a*a!=b*b*c*gcd(a,b)',
    'GARDE_63': 'a*d!=b*c',
    'DEN_F4': 'c+d!=c*d && d*(c+d)!=b*b*c',
    'CROIX_25': 'b!=d && (c-d)*(c-d)+(d-b*b)*(d-b*b)!=0 && d!=b*b*c',
    'DEN_F7': 'abs(c)+abs(d)!=abs(c*d) && abs(d)*(abs(c)+abs(d))!=b*b*abs(c)',
    'DEN_4B': 'a*(c+a)!=b*b*c',
    'CROIX_4B': 'b!=a*a*a',
    'CROIX_A6': 'a*d*d!=c*(a*d+b*c)',
    'ND_A6': 'b*c*(a+c)!=a*d*(b+d)',
}


def effectif(errs, t):
    """Valeurs et messages effectifs sur un tirage (garde fausse → première erreur)."""
    out = []
    for e in errs:
        src = e
        if e['garde'] and not garde_ok(GARDES[e['garde']], t):
            src = errs[0]
        out.append((src['calc'](t)[0], src['msg']))
    return out


def verifier(strict=True):
    n_tirages = 0
    soucis = []
    for tid, lot in LOTS.items():
        for vi, (tirages, juste, errs) in lot.items():
            for t in tirages:
                j = Fr(juste(t))
                eff = effectif(errs, t)
                for k, (v, m) in enumerate(eff):
                    if v == j:
                        soucis.append((tid, vi, k, 'juste', t))
                    for k2, (v2, m2) in enumerate(eff):
                        if k2 > k and v2 == v and m2 != m:
                            soucis.append((tid, vi, (k, k2), 'doublon', t))
                n_tirages += 1
    if soucis:
        from collections import Counter
        print(Counter((s[0], s[1], s[2], s[3]) for s in soucis))
        for s in soucis[:40]:
            print(s)
    if strict:
        assert not soucis
    print('tirages vérifiés :', n_tirages)


LABELS = {
    INV: 'Fraction inversée', NUM_A: 'Numérateur seul divisé', DEN_A: 'Dénominateur seul divisé',
    NUM_G: 'Numérateur seul divisé', DEN_G: 'Dénominateur seul divisé', SIGNE_OUBLI: 'Signe oublié',
    DEC_RECOPIE: 'Décimal recopié', FOIS_100: 'Multiplié par 100', SIGNE_QUOT: 'Signe oublié',
    CROIX: 'Produit en croix', ADD_DEN: 'Dénominateurs additionnés', COMME_SOMME: 'Dénominateur commun gardé',
    SIGNE_P: 'Signe faux', MULT_Q: 'Produit au lieu du quotient', RECOPIE_N: 'Numérateur du résultat recopié',
    RECOPIE_D: 'Dénominateur du résultat recopié', SOMME_DE: 'Somme des fractions',
    ADD_ND: 'Numérateurs et dénominateurs additionnés', PREMIERE: 'Première fraction seule',
    DEPART: 'Partie de départ seule',
}

# Variables des specs ajoutées (toutes les gardes vraies), par modèle puis variation
SPEC_VARS = {
    'd14fe0cf': {0: {'a': 3, 'b': 7, 'c': 4}},
    '4f4a5c94': {0: {'a': 11, 'b': 9, 'c': 8}},
    '90dca27a': {0: {'a': 6, 'b': 4, 'c': 9}},
    '70c52ae9': {1: {'X': 37}},
    'b2af6f39': {0: {'a': 3, 'b': 4}, 1: {'a': 3, 'b': 4}},
    'f4e3c18f': {0: {'a': 2, 'b': 3, 'c': 5, 'd': 7}},
    'f705befd': {0: {'a': -8, 'b': 3, 'c': -5, 'd': -5}, 1: {'a': -8, 'b': 3, 'c': 5, 'd': -7}},
    '25b78a6f': {0: {'a': 7, 'b': 6, 'c': 4, 'd': 5}},
    '4bbe387a': {0: {'a': 5, 'b': 6, 'c': 7}, 1: {'a': 5, 'b': 6, 'c': 7}},
    '23b29a15': {vi: {'a': -5, 'b': 7, 'c': 8, 'd': -4} for vi in range(4)},
    'a635df43': {0: {'a': 2, 'b': 3, 'c': 4, 'd': 5}, 1: {'a': 3, 'b': 4, 'c': 2, 'd': 9},
                 2: {'a': 2, 'b': 3, 'c': 3, 'd': 4}},
    '63a06b04': {1: {'a': 2, 'b': 3, 'c': 3, 'd': 4}, 3: {'a': 1, 'b': 3, 'c': 3, 'd': 4}},
}

# Réponses des autres cases de la spec (63a06b04 v3 : le coloriage, juste, avant la fraction)
AUTRES_CASES = {('63a06b04', 3): ['1, 2, 3']}


def expected_error(e, premiere):
    out = {'answer': e['answer'], 'message': e['msg'], 'label': LABELS[e['msg']]}
    if e['garde']:
        g = GARDES[e['garde']]
        assert '||' not in g
        out = {'answer': '{{if:' + g + '|' + e['answer'] + '|' + premiere['answer'] + '}}',
               'message': '{{if:' + g + '|' + e['msg'] + '|' + premiere['msg'] + '}}',
               'label': LABELS[e['msg']]}
    assert len(out['answer']) <= 500 and len(out['message']) <= 500, out
    return out


def spec_variables(tid, t):
    v = {k: str(x) for k, x in t.items()}
    if tid == '70c52ae9':
        v['x'] = str(Fr(t['X'], 10).numerator / 10)
    return v


def main():
    verifier()
    os.makedirs(SORTIE, exist_ok=True)
    for tid, lot in LOTS.items():
        d = json.load(open(os.path.join(SOURCE, tid + '.json'), encoding='utf-8'))
        d2 = copy.deepcopy(d)
        for vi, (tirages, juste, errs) in lot.items():
            blank = d2['variations'][vi]['blanks'][0]
            assert not blank.get('expectedErrors'), (tid, vi)
            blank['expectedErrors'] = [expected_error(e, errs[0]) for e in errs]
            t = SPEC_VARS[tid][vi]
            assert t in tirages, (tid, vi, t)
            for e in errs:
                assert not e['garde'] or garde_ok(GARDES[e['garde']], t), (tid, vi, e['garde'])
                msg = resoudre(e['msg'], t)
                d2['testSpecs'].append({
                    'description': 'Erreur prévue : ' + LABELS[e['msg']].lower(), 'variationIndex': vi,
                    'variables': spec_variables(tid, t),
                    'answers': AUTRES_CASES.get((tid, vi), []) + [e['calc'](t)[1]],
                    'expected': {'status': 'incorrect', 'expectedErrorMessage': msg}})
        with open(os.path.join(SORTIE, tid + '.json'), 'w', encoding='utf-8') as f:
            json.dump(d2, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print(len(LOTS), 'modèles écrits dans', SORTIE)


main()
