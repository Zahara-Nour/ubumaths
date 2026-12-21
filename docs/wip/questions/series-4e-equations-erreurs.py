"""Ajoute les erreurs prévues (et leurs specs) aux 9 modèles publiés repris dans les séries du chapitre
« Équations » de 4e : 53b5e68d (v0-v3), 6a60ed10 (v0, v1), 4466d293 (v0, v1), d80e2e02 (v0, v1),
dcf060e6 (v0-v7), 8c173562 (v0), 5e2db3d1 (v1, v3, v4), b5fb27b0 (v0-v3), aca32223 (v0, v1).
Chantier series-4e-equations, erreurs validées par David le 2026-12-21.

Source : l'instantané de prod `scripts/questions/4-series-equations-publies/` ; sortie :
`scripts/questions/4-series-equations-erreurs/`.

Seuls changent : `expectedErrors` de la case des variations ciblées et les `testSpecs` (une spec
`incorrect` par erreur prévue, avec son message). Ni énoncés, ni variables, ni réponses, ni corrections, ni
specs existantes.

Chaque erreur est écrite UNE fois, en expression (python = langage du modèle : `mod`, `+ - * /`, `==`,
`!=`), évaluée en fractions exactes pour `verifier()` et recopiée dans `{{eval:…}}`. Une erreur qui, sur un
tirage, tombe sur la bonne réponse, sur une erreur précédente de la case, ou (réponse entière) sur un
décimal illimité que l'élève ne peut pas taper, porte des gardes `{{if:garde|erreur|repli}}` : sur ces
tirages, elle reprend une erreur précédente de la case (« doublon inerte »). `verifier()` parcourt TOUS les
tirages qui respectent les conditions du modèle.

Usage : python3 docs/wip/questions/series-4e-equations-erreurs.py
"""
import copy
import json
import os
import sys
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/4-series-equations-publies'
SORTIE = 'scripts/questions/4-series-equations-erreurs'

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

# --- messages communs --------------------------------------------------------------------------------------
M_SOUSTRAIT = ("Tu as soustrait le coefficient de x au second membre : pour isoler x, il faut diviser les deux"
               " membres par ce coefficient.")
M_MULTIPLIE = ("Tu as multiplié le second membre par le coefficient de x : pour isoler x, il faut diviser les"
               " deux membres par ce coefficient.")
M_SIGNE_QUOTIENT = ("Il y a une erreur de signe : quand tu divises, le signe du résultat suit la règle des"
                    " signes appliquée aux deux nombres.")
M_RECOPIE_DIV = "Tu as recopié le second membre : il reste à diviser par le coefficient de x."

# ---------------------------------------------------------------------------------------------
# 53b5e68d v0-v3 : ax = ab, réponse b
# ---------------------------------------------------------------------------------------------
def t_ab(da, db):
    return [{'a': a, 'b': b} for a in da for b in db]


def err_ax_ab():
    return [
        Err('a × ab', 'a*a*b', M_MULTIPLIE),
        Err('Signe', '-b', M_SIGNE_QUOTIENT),
        Err('ab − a', 'a*b-a', M_SOUSTRAIT, [('a*b-a!=b', 'a*a*b'), ('a*b-a!=-b', 'a*a*b')]),
    ]


CIBLES['53b5e68d'] = [(0, t_ab(PM(2, 9), PM(2, 9)), 'b', err_ax_ab(), False),
                      (1, t_ab(PM(2, 9), PM(2, 9)), 'b', err_ax_ab(), False),
                      (2, t_ab(R(2, 9), PM(2, 9)), 'b', err_ax_ab(), False),
                      (3, t_ab(R(-9, -2), PM(2, 9)), 'b', err_ax_ab(), False)]

# ---------------------------------------------------------------------------------------------
# 6a60ed10 v0, v1 : ax = b, réponse b/a (fraction)
# ---------------------------------------------------------------------------------------------
T = [{'a': a, 'b': b} for a in R(2, 9) for b in R(2, 9) if b % a != 0 and a % b != 0]
E6 = lambda: [
    Err('Fraction renversée', 'a/b', "Tu as renversé le quotient : on divise le second membre par le coefficient"
        " de x, pas l'inverse."),
    Err('b − a', 'b-a', M_SOUSTRAIT),
    Err('a × b', 'a*b', M_MULTIPLIE),
]
CIBLES['6a60ed10'] = [(0, T, 'b/a', E6(), True), (1, T, 'b/a', E6(), True)]

# ---------------------------------------------------------------------------------------------
# 4466d293 v0, v1 : x/a = b, réponse ab
# ---------------------------------------------------------------------------------------------
E4 = lambda: [
    Err('−ab', '-a*b', M_SIGNE_QUOTIENT.replace('quand tu divises', 'quand tu multiplies')
        .replace('le signe du résultat suit', 'le signe du produit suit')),
    Err('a + b', 'a+b', "Tu as ajouté les deux nombres : pour supprimer la division par le nombre, on"
        " multiplie les deux membres par ce nombre.", [('a+b!=a*b', '-a*b'), ('a+b!=-a*b', '-a*b')]),
    Err('b/a', 'b/a', "Tu as divisé le second membre par le nombre qui divise x : pour isoler x, il faut"
        " multiplier les deux membres par ce nombre.", [(fini('b', 'a'), '-a*b'), ('b/a!=a+b', '-a*b')]),
]
CIBLES['4466d293'] = [(0, t_ab(R(2, 9), PM(2, 9)), 'a*b', E4(), False),
                      (1, t_ab(R(-9, -2), PM(2, 9)), 'a*b', E4(), False)]

# ---------------------------------------------------------------------------------------------
# d80e2e02 v0, v1 : (a + b) − x = a, réponse b
# ---------------------------------------------------------------------------------------------
ED = lambda: [
    Err('−b', '-b', "Tu as oublié de changer le signe : l'équation donne d'abord −x, et x est son opposé."),
    Err('2a + b', '2*a+b', "Tu as additionné au lieu de soustraire : x est le nombre qu'on retire du premier"
        " membre pour obtenir le second, il se trouve par une soustraction.", [('a+b!=0', '-b')]),
    Err('Le second membre recopié', 'a', "Tu as recopié le second membre : retranche ce nombre au premier"
        " membre pour trouver ce qu'on retire.", [('a+b!=0', '-b'), ('a!=b', '-b')]),
]
CIBLES['d80e2e02'] = [(0, t_ab(R(2, 9), PM(2, 9)), 'b', ED(), False),
                      (1, t_ab(R(-9, -2), PM(2, 9)), 'b', ED(), False)]

# ---------------------------------------------------------------------------------------------
# dcf060e6 v0-v7 : ax + b = 0 sous huit écritures ; solution σ·b/a (σ = −1 pour v0, v1, v6, v7)
# ---------------------------------------------------------------------------------------------
T = [{'a': a, 'b': b} for a in R(2, 9) for b in R(1, 9) if b != a]
SIGMA = {0: -1, 1: -1, 2: 1, 3: 1, 4: 1, 5: 1, 6: -1, 7: -1}
CIBLES['dcf060e6'] = []
for vi in range(8):
    s = '-' if SIGMA[vi] < 0 else ''
    juste = s + 'b/a'
    opp = '' if SIGMA[vi] < 0 else '-'
    CIBLES['dcf060e6'].append((vi, T, juste, [
        Err("L'opposé de la solution", opp + 'b/a', "Il y a une erreur de signe : vérifie les signes quand tu"
            " passes un terme de l'autre côté du signe égal."),
        Err('Fraction renversée', s + 'a/b', "Tu as renversé la fraction : on divise le terme constant par le"
            " coefficient de x, pas l'inverse."),
        Err('Coefficient soustrait', s + 'b-a', "Tu as soustrait le coefficient de x au lieu de diviser : pour"
            " isoler x, il faut diviser les deux membres par ce coefficient.",
            [] if SIGMA[vi] < 0 else [('b-a!=b/a', opp + 'b/a')]),
    ], True))

# ---------------------------------------------------------------------------------------------
# 8c173562 v0 : cx + b = dx + a, réponse (a − b)/(c − d) (fraction)
# ---------------------------------------------------------------------------------------------
T = [{'a': a, 'b': b, 'c': c, 'd': d} for a in R(2, 9) for b in R(1, a - 1) for c in R(3, 9)
     for d in R(1, c - 2)]
CIBLES['8c173562'] = [(0, T, '(a-b)/(c-d)', [
    Err('Termes en x additionnés', '(a-b)/(c+d)', "Tu as additionné les termes en x des deux membres : pour les"
        " regrouper, passe celui de droite à gauche en le soustrayant."),
    Err('Nombres additionnés', '(a+b)/(c-d)', "Tu as additionné les nombres sans x : pour les regrouper, passe"
        " celui de gauche à droite en le soustrayant."),
    Err('Signe', '(b-a)/(c-d)', "Les signes sont à revoir : en passant les nombres d'un membre à l'autre, le"
        " numérateur se calcule dans le même sens que le dénominateur."),
], True)]

# ---------------------------------------------------------------------------------------------
# 5e2db3d1 v1 (tarifs), v3 (nombre pensé), v4 (cuves) : réponse entière s
# ---------------------------------------------------------------------------------------------
T1 = [{'s': s, 'c': c, 'a': a, 'b': (c - a) * s} for s in R(4, 15) for c in R(6, 12) for a in R(2, c - 2)]
T3 = []
for s in R(-9, 9):
    for a in R(2, 9):
        for c in R(2, 9):
            for b in R(1, 20):
                d = (a - c) * s + b
                if s != 0 and a != c and d > 0 and d != b and d <= 60:
                    T3.append({'s': s, 'a': a, 'c': c, 'b': b, 'd': d})
T4 = [{'s': s, 'a': a, 'c': c, 'b': b, 'd': b + (a - c) * s}
      for s in R(2, 12) for a in R(4, 9) for c in R(2, a - 1) for b in R(5, 40)]
M_DIFF = ("Tu as additionné les deux prix par séance : on cherche quand les deux tarifs coûtent autant, ce sont"
          " les prix par séance qu'il faut comparer par une différence.")
E5_1 = [
    Err('b non divisé', 'b', "Tu as oublié de diviser : une fois les termes en x regroupés, il reste à diviser par"
        " ce qui multiplie x."),
    Err('b/(c + a)', 'b/(c+a)', M_DIFF, [(fini('b', 'c+a'), 'b')]),
    Err('b/c', 'b/c', "Tu n'as utilisé que le prix par séance du tarif B : ce qui compte, c'est la différence"
        " des deux prix par séance.", [(fini('b', 'c'), 'b')]),
    Err('b/a', 'b/a', "Tu n'as utilisé que le prix par séance du tarif A : ce qui compte, c'est la différence"
        " des deux prix par séance.", [(fini('b', 'a'), 'b'), ('c!=2*a', 'b')]),
]
E5_3 = [
    Err('Signe', '(b-d)/(a-c)', "Tu as inversé l'ordre d'une soustraction : vérifie les signes quand tu passes"
        " les termes d'un membre à l'autre."),
    Err('(d − b)/(a + c)', '(d-b)/(a+c)', "Tu as additionné les coefficients de x : pour regrouper les termes en"
        " x, on les soustrait.", [(fini('d-b', 'a+c'), '(b-d)/(a-c)')]),
    Err('d − b non divisé', 'd-b', "Tu as oublié de diviser : une fois les termes en x et les nombres"
        " regroupés, il reste à diviser par ce qui multiplie x.", [('d-b!=s', '(b-d)/(a-c)'),
                                                                   ('d-b!=-s', '(b-d)/(a-c)')]),
]
E5_4 = [
    Err('Signe', '(b-d)/(a-c)', "Tu as inversé l'ordre d'une soustraction : vérifie les signes quand tu passes"
        " les termes d'un membre à l'autre."),
    Err('(d − b)/(a + c)', '(d-b)/(a+c)', "Tu as additionné les deux débits : chaque cuve se remplit de son côté,"
        " c'est la différence des débits qui compte.", [(fini('d-b', 'a+c'), '(b-d)/(a-c)')]),
    Err('d − b non divisé', 'd-b', "Tu as oublié de diviser : l'écart des deux volumes se comble en le"
        " divisant par l'écart des deux débits.", [('d-b!=s', '(b-d)/(a-c)')]),
    Err('(d + b)/(a − c)', '(d+b)/(a-c)', "Tu as additionné les volumes de départ : c'est l'écart entre les deux"
        " volumes qu'il faut combler.", [(fini('d+b', 'a-c'), '(b-d)/(a-c)'),
                                                  ('(d+b)/(a-c)!=d-b', '(b-d)/(a-c)')]),
]
CIBLES['5e2db3d1'] = [(1, T1, 's', E5_1, False), (3, T3, 's', E5_3, False), (4, T4, 's', E5_4, False)]

# ---------------------------------------------------------------------------------------------
# b5fb27b0 v0-v3 : x + a = a + b, réponse b
# ---------------------------------------------------------------------------------------------
EB = lambda: [
    Err('−b', '-b', "Il y a une erreur de signe : vérifie le signe du résultat quand tu retranches le même"
        " nombre aux deux membres."),
    Err('2a + b', '2*a+b', "Tu as ajouté le nombre au lieu de le retrancher : pour isoler x, on retranche ce"
        " nombre des deux côtés.", [('a+b!=0', '-b')]),
    Err('Le second membre recopié', 'a+b', "Tu as recopié le second membre : il reste à retrancher le nombre"
        " ajouté à x, des deux côtés.", [('a+2*b!=0', '-b')]),
]
CIBLES['b5fb27b0'] = [(0, t_ab(R(2, 9), PM(2, 9)), 'b', EB(), False),
                      (1, t_ab(R(2, 9), PM(2, 9)), 'b', EB(), False),
                      (2, t_ab(R(-9, -2), PM(2, 9)), 'b', EB(), False),
                      (3, t_ab(R(-9, -2), PM(2, 9)), 'b', EB(), False)]

# ---------------------------------------------------------------------------------------------
# aca32223 v0, v1 : ax = ab, a et b de 2 à 9, réponse b
# ---------------------------------------------------------------------------------------------
EA = lambda: [
    Err('a × ab', 'a*a*b', M_MULTIPLIE),
    Err('Le second membre recopié', 'a*b', M_RECOPIE_DIV),
    Err('ab − a', 'a*b-a', M_SOUSTRAIT, [('a*b-a!=b', 'a*a*b')]),
]
CIBLES['aca32223'] = [(0, t_ab(R(2, 9), R(2, 9)), 'b', EA(), False),
                      (1, t_ab(R(2, 9), R(2, 9)), 'b', EA(), False)]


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
            cand = {k: int(v) for k, v in s['variables'].items()}
            if all(not x.val(cand)[1] for x in errs):
                return cand
    for t in ts:
        if all(not x.val(t)[1] for x in errs):
            return {k: v for k, v in t.items() if cles is None or k in cles}
    raise SystemExit('pas de tirage libre de garde : %s v%d' % (m['id'], vi))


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
                    'variables': {k: str(w) for k, w in var.items()},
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
