"""Ajoute les erreurs prévues (et leurs specs) aux 6 modèles publiés repris dans les séries du chapitre
« Équations » de 5e : 2c695c23 (v0), 60274461 (v0), 91d67722 (v0, v1), 8ad66c77 (v0), 1a6ff542 (v0),
59ac62a2 (v0, v1). Chantier series-5e-equations, erreurs validées par David le 2026-12-21 (phase 0 du lot).

Source : l'instantané de prod `scripts/questions/5e-series-equations-publies/` ; sortie :
`scripts/questions/5e-series-equations-erreurs/`.

Seuls changent : `expectedErrors` de la case des variations ciblées et les `testSpecs` (une spec
`incorrect` par erreur prévue, avec son message). Ni énoncés, ni variables, ni réponses, ni corrections, ni
specs existantes. Même démarche que `series-4e-equations-erreurs.py` : chaque erreur est écrite une fois en
expression, `verifier()` parcourt TOUS les tirages, les gardes `{{if:garde|erreur|repli}}` reprennent une
erreur précédente de la case quand l'erreur tomberait sur la bonne réponse ou sur une autre erreur.

Usage : python3 docs/wip/questions/series-5e-equations-erreurs.py
"""
import copy
import json
import os
import sys
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/5e-series-equations-publies'
SORTIE = 'scripts/questions/5e-series-equations-erreurs'

R = lambda a, b: list(range(a, b + 1))
PM = lambda a, b: R(-b, -a) + R(a, b)


def decimal_fini(q):
    d = Fr(q).denominator
    for p in (2, 5):
        while d % p == 0:
            d //= p
    return d == 1


def ev(expr, t):
    env = {k: Fr(v) for k, v in t.items()}
    env['mod'] = lambda x, y: x % y
    return Fr(eval(expr, {'__builtins__': {}}, env))


def G(cond, oui, non):
    return '{{if:' + cond + '|' + oui + '|' + non + '}}'


class Err:
    def __init__(self, label, expr, msg, gardes=()):
        self.label, self.expr, self.msg, self.gardes = label, expr, msg, list(gardes)

    def gabarit(self, decimal):
        def eva(e):
            return '{{eval:' + e + (';d' if decimal and '/' in e else '') + '}}'
        t = eva(self.expr)
        for cond, repli in reversed(self.gardes):
            t = G(cond, t, eva(repli))
        return t

    def val(self, t):
        """(valeur, repli ?) sur le tirage t."""
        for cond, repli in self.gardes:
            if not _cond(cond, t):
                return ev(repli, t), True
        return ev(self.expr, t), False


def _cond(c, t):
    env = {k: Fr(v) for k, v in t.items()}
    env['mod'] = lambda x, y: x % y
    return bool(eval(c, {'__builtins__': {}}, env))


# Garde « décimal fini » d'un quotient num/den (den ≤ 22 : 10 000 = 2⁴·5⁴ couvre les dénominateurs en 2 et 5)
def fini(num, den):
    return 'mod((' + num + ')*10000,' + den + ')==0'


CIBLES = {}   # id8 -> [(vi, tirages, juste_expr, [Err], fraction ?)]


def t_ab(da, db):
    return [{'a': a, 'b': b} for a in da for b in db]


# 2c695c23 v0 : x − a = b, a 5..9, b 2..9, réponse a + b
M_SOUSTRAIT = ("Tu as soustrait au lieu d'ajouter : pour défaire « soustraire » un nombre, on l'ajoute aux deux"
               " membres.")
M_RECOPIE = "Tu as recopié le second membre : il reste à défaire la soustraction, en ajoutant le nombre retiré à x."
CIBLES['2c695c23'] = [(0, t_ab(R(5, 9), R(2, 9)), 'a+b', [
    Err('b − a', 'b-a', M_SOUSTRAIT),
    Err('Le second membre recopié', 'b', M_RECOPIE),
    Err('−(a + b)', '-(a+b)', "Il y a une erreur de signe : x moins un nombre positif donne un nombre positif, donc"
        " x est plus grand que ce nombre."),
], False)]

# 60274461 v0 : x − a = b, a 2..9, b −9..−2, réponse a + b
CIBLES['60274461'] = [(0, t_ab(R(2, 9), R(-9, -2)), 'a+b', [
    Err('b − a', 'b-a', M_SOUSTRAIT),
    Err('Le second membre recopié', 'b', M_RECOPIE),
    Err('a − b', 'a-b', "Le second membre est négatif : ajoute-le avec son signe, a + (b) n'est pas a − b."),
], False)]

# 91d67722 v0, v1 : x + b/a = (b + c)/a, a 2..9, b 5..9 ≠ a, c 2..9 ≠ a, réponse c/a
T91 = [{'a': a, 'b': b, 'c': c} for a in R(2, 9) for b in R(5, 9) for c in R(2, 9) if b != a and c != a]
E91 = lambda: [
    Err('(2b + c)/a', '(2*b+c)/a', "Tu as ajouté la fraction au lieu de la soustraire : pour défaire « ajouter »,"
        " on soustrait la même fraction aux deux membres."),
    Err('Le second membre recopié', '(b+c)/a', "Tu as recopié le second membre : il reste à soustraire la fraction"
        " ajoutée à x."),
    Err('Le numérateur seul', 'c', "Tu as oublié le dénominateur : en soustrayant deux fractions de même"
        " dénominateur, on garde ce dénominateur.", [('c*a!=b+c', '(2*b+c)/a'), ('c*a!=2*b+c', '(b+c)/a')]),
]
CIBLES['91d67722'] = [(0, T91, 'c/a', E91(), True), (1, T91, 'c/a', E91(), True)]

# 8ad66c77 v0 : x − b/a = c/a, mêmes tirages, réponse (b + c)/a
CIBLES['8ad66c77'] = [(0, T91, '(b+c)/a', [
    Err('(c − b)/a', '(c-b)/a', "Tu as soustrait la fraction au lieu de l'ajouter : pour défaire « soustraire »,"
        " on ajoute la même fraction aux deux membres."),
    Err('Le second membre recopié', 'c/a', "Tu as recopié le second membre : il reste à ajouter la fraction retirée"
        " à x."),
    Err('Dénominateurs additionnés', '(b+c)/(2*a)', "Tu as additionné les dénominateurs : en additionnant deux"
        " fractions de même dénominateur, on garde ce dénominateur.", [('b!=c', '(c-b)/a')]),
], True)]

# 1a6ff542 v0 : x ÷ a = b, a et b de 2 à 9, réponse a × b
CIBLES['1a6ff542'] = [(0, t_ab(R(2, 9), R(2, 9)), 'a*b', [
    Err('Le second membre recopié', 'b', "Tu as recopié le second membre : il reste à défaire la division, en"
        " multipliant par le nombre qui divise x."),
    Err('b ÷ a', 'b/a', "Tu as divisé au lieu de multiplier : pour défaire « diviser par » un nombre, on multiplie"
        " par ce nombre.", [(fini('b', 'a'), 'b')]),
    Err('a + b', 'a+b', "Tu as ajouté les deux nombres : pour défaire « diviser par » un nombre, on multiplie par ce"
        " nombre.", [('a+b!=a*b', 'b')]),
], False)]

# 59ac62a2 v0, v1 : ? × 0,1 = c × 0,1 (et 0,1 × ?), c décimal : a chiffres avant la virgule, b après
T59 = []
for a in R(0, 3):
    for b in R(1, 2):
        lo = 10 ** (a - 1) if a > 0 else 0
        for n in range(lo * 10 ** b, 10 ** a * 10 ** b):
            if n % 10 != 0 and (a == 0 or n >= 10 ** (a - 1) * 10 ** b):
                T59.append({'c': Fr(n, 10 ** b)})
E59 = lambda: [
    Err('c × 0,01', 'c/100', "Tu as encore multiplié par 0,1 : on cherche le nombre qui, multiplié par 0,1, donne"
        " le résultat ; il est 10 fois plus grand que ce résultat."),
    Err('Le résultat recopié', 'c/10', "Tu as recopié le résultat : le nombre cherché, multiplié par 0,1, donne ce"
        " résultat ; il est donc 10 fois plus grand."),
    Err('Décalé de deux rangs', 'c*10', "Tu as décalé la virgule de deux rangs : multiplier par 0,1, c'est diviser"
        " par 10, donc le nombre cherché est seulement 10 fois plus grand que le résultat."),
]
CIBLES['59ac62a2'] = [(0, T59, 'c', E59(), False), (1, T59, 'c', E59(), False)]


def verifier():
    soucis = 0
    for tid, lots in CIBLES.items():
        for vi, ts, juste, errs, fraction in lots:
            replis = [0] * len(errs)
            for t in ts:
                j = ev(juste, t)
                vals = []
                for k, x in enumerate(errs):
                    v, repli = x.val(t)
                    if repli:
                        replis[k] += 1
                        if v == j or v not in vals:
                            soucis += 1
                            if soucis < 25:
                                print('SOUCI repli', tid, vi, x.label, t, j, v, vals)
                        vals.append(v)
                        continue
                    if v == j or v in vals or not (fraction or decimal_fini(v)):
                        soucis += 1
                        if soucis < 25:
                            print('SOUCI', tid, vi, x.label, t, j, v, vals)
                    vals.append(v)
            print(f'  {tid} v{vi} : {len(ts)} tirages ; gardes déclenchées par erreur : {replis}')
    print('soucis :', soucis)
    return soucis


def tape(q, fraction):
    q = Fr(q)
    if q.denominator == 1:
        return str(q.numerator)
    if fraction:
        return ('-' if q < 0 else '') + r'\frac{' + str(abs(q.numerator)) + '}{' + str(q.denominator) + '}'
    return ('%.6f' % float(q)).rstrip('0').replace('.', ',')


def spec_vars(m, vi, ts, errs, juste):
    """Variables de spec : celles d'une spec existante de la variation si toutes les erreurs y sont actives,
    sinon le premier tirage où aucune garde ne se déclenche."""
    cles = None
    for s in m['testSpecs']:
        if s['variationIndex'] == vi:
            cles = set(s['variables'])
            cand = {k: Fr(v) for k, v in s['variables'].items()}
            if all(not x.val(cand)[1] for x in errs):
                return cand
    for t in ts:
        if all(not x.val(t)[1] for x in errs):
            return {k: v for k, v in t.items() if cles is None or k in cles}
    raise SystemExit('pas de tirage libre de garde : %s v%d' % (m['id'], vi))


def affiche(w):
    """Variable de spec : entier, ou décimal écrit avec un point."""
    w = Fr(w)
    return str(w.numerator) if w.denominator == 1 else ('%.6f' % float(w)).rstrip('0')


MESSAGES = {}   # (id8, vi, label) -> message « obtenu » du juge, rempli à la main si le juge réécrit


def appliquer():
    os.makedirs(SORTIE, exist_ok=True)
    for tid, lots in CIBLES.items():
        m = json.load(open(os.path.join(SOURCE, tid + '.json'), encoding='utf-8'))
        neuf = copy.deepcopy(m)
        for vi, ts, juste, errs, fraction in lots:
            blank = neuf['variations'][vi]['blanks'][0]
            assert not blank.get('expectedErrors'), (tid, vi)
            decimal = not fraction
            blank['expectedErrors'] = [{'label': x.label, 'answer': x.gabarit(decimal), 'message': x.msg}
                                       for x in errs]
            var = spec_vars(m, vi, ts, errs, juste)
            for x in errs:
                v, repli = x.val(var)
                assert not repli and v != ev(juste, var), (tid, vi, x.label, var)
                neuf['testSpecs'].append({
                    'answers': [tape(v, fraction)],
                    'expected': {'status': 'incorrect',
                                 'expectedErrorMessage': MESSAGES.get((tid, vi, x.label), x.msg)},
                    'variables': {k: affiche(w) for k, w in var.items()},
                    'description': 'Erreur prévue : ' + x.label, 'variationIndex': vi})
        with open(os.path.join(SORTIE, tid + '.json'), 'w', encoding='utf-8') as f:
            json.dump(neuf, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print(len(CIBLES), 'modèles écrits dans', SORTIE)


if __name__ == '__main__':
    n = verifier()
    if n:
        sys.exit(1)
    appliquer()
