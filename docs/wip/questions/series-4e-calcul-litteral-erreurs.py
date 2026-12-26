"""Ajoute les erreurs prévues (et leurs specs) aux 9 modèles publiés repris dans les séries du chapitre
« Calcul littéral » de 4e : 54107079 (v0, v2, v4, v6, v8, v12, v16, v17), 3abfcd7b (v0 à v3),
d7f2568a (v0 à v3), dac2e771 (v0 à v3), 11607586 (v0, v1), 2120ce5f (v0 à v3), 9a06de2e (v2, v3),
050c8807 (v0, v1, v2, v4), 43c4f21f (v0, v2). Chantier series-4e-calcul-litteral, phase 0 du lot validée
par David le 2026-12-20.

Source : l'instantané de prod `scripts/questions/4e-series-calcul-litteral-publies/` ; sortie :
`scripts/questions/4e-series-calcul-litteral-erreurs/`.

Seuls changent : `expectedErrors` des cases ciblées et les `testSpecs` (une spec `incorrect` par erreur
prévue, avec son message). Ni énoncés, ni variables, ni réponses, ni corrections, ni specs existantes.
Variations à choix et variations non listées : rien.

Les réponses sont des expressions littérales : le juge compare par ÉQUIVALENCE. Une valeur est donc ici
le tuple des évaluations de l'expression en plusieurs points (lettre x, et a, b, h pour 050c8807) : deux
polynômes de degré au plus 3 égaux en 5 points sont égaux. Une erreur qui tombe, sur un tirage, sur la
bonne réponse ou sur une erreur précédente de la case porte une garde `{{if:garde|erreur|repli}}` : sur ces
tirages, elle reprend une autre erreur de la case (« doublon inerte »). `verifier()` parcourt TOUS les
tirages des domaines des variables (sur-ensemble quand le modèle exclut des valeurs par `!cd(…)`).

54107079 v16 et v17 ont DÉJÀ trois erreurs prévues (et leurs specs) : elles sont gardées telles quelles ;
seules s'ajoutent, à la suite, les erreurs de la phase 0 qui n'y sont pas (v16 : kx × ax pris pour 2kax ;
v17 : nombre c oublié). Les erreurs déjà là entrent dans la vérification des nouvelles.

Usage : python3 docs/wip/questions/series-4e-calcul-litteral-erreurs.py [--soucis]
"""
import copy
import json
import math
import os
import re
import sys
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/4e-series-calcul-litteral-publies'
SORTIE = 'scripts/questions/4e-series-calcul-litteral-erreurs'

# Points d'évaluation des lettres : x (lettre tirée ou n), A, B, H (lettres a, b, h de 050c8807)
POINTS = [dict(x=Fr(2), A=Fr(3), B=Fr(5), H=Fr(7)), dict(x=Fr(-3), A=Fr(11, 3), B=Fr(2), H=Fr(13)),
          dict(x=Fr(5, 2), A=Fr(-4), B=Fr(17, 5), H=Fr(3)), dict(x=Fr(7), A=Fr(6), B=Fr(-9), H=Fr(5, 7)),
          dict(x=Fr(-11, 4), A=Fr(19, 2), B=Fr(8), H=Fr(-2))]


def tirages(**dom):
    out = [{}]
    for k, vals in dom.items():
        out = [{**t, k: v} for t in out for v in vals]
    return out


R = lambda a, b: list(range(a, b + 1))
PM = lambda a, b: [v for v in R(a, b)] + [-v for v in R(a, b)]


def poly(f):
    """f(t, X) -> valeur au point X ; renvoie la fonction t -> tuple des valeurs aux POINTS."""
    return lambda t: tuple(Fr(f(t, X)) for X in POINTS)


# Une erreur : (réponse (gabarit), valeur(t), message, nom court, garde, repli (indice), tapé, déjà là)
def E(answer, val, msg, label, garde=None, repli=None, tape=None, existante=False):
    return {'answer': answer, 'val': val, 'msg': msg, 'label': label, 'garde': garde, 'repli': repli,
            'tape': tape, 'existante': existante}


def sg(v, first=False):
    """Écriture tapée d'un coefficient entier devant ce qui suit (signe compris)."""
    if first:
        return str(v)
    return ('+' if v >= 0 else '') + str(v)


def dec(q):
    """Écriture tapée d'un nombre (virgule en {,})."""
    q = Fr(q)
    if q.denominator == 1:
        return str(q.numerator)
    return str(float(q)).replace('.', '{,}')


def mono(c, lettre, first=False):
    """Monôme c·lettre tapé (1x → x, -1x → -x)."""
    if c == 1:
        s = lettre
    elif c == -1:
        s = '-' + lettre
    else:
        s = str(c) + lettre
    if not first and c >= 0:
        s = '+' + s
    return s


LOTS = {}
SPEC_TIRAGES = {}  # tid -> vi -> [tirages candidats pour les specs] (une lettre : 'x|x')
SPEC_KEYS = {}     # tid -> vi -> clés écrites dans `variables` de la spec

M_SECOND = "Tu n'as multiplié que le premier terme de la parenthèse : le facteur multiplie chacun des termes."
M_SIGNE_PROD = "Vérifie le signe du second produit : applique la règle des signes à chaque produit."
M_PREMIER = "Il manque un terme : le facteur multiplie chacun des deux termes de la parenthèse."
M_CARRE = "Une lettre multipliée par elle-même donne son carré : $x \\times x = x^2$."
M_UN_DIVISE = "Tu n'as divisé qu'un des termes par le facteur commun : divise aussi l'autre."
M_SIGNE_PAR = "Vérifie le signe dans la parenthèse : c'est le même que dans l'expression de départ."

# ---------------------------------------------------------------------------------------------
# 54107079 : développer, coefficients relatifs
# ---------------------------------------------------------------------------------------------
T_PQR = []
for p in R(2, 9):
    for q in PM(1, 9):
        if q in (p, -p):
            continue
        for r in PM(1, 9):
            if r in (p, -p, q, -q):
                continue
            T_PQR.append({'p': p, 'q': q, 'r': r})


def lot_kab(signe):
    """v0, v4 (signe 1) : p(q + rs) ; v2, v6 (signe −1) : −p(q + rs)."""
    m = '' if signe == 1 else '-'
    P = '(p)' if signe == 1 else '(-p)'
    return (T_PQR, [(0, poly(lambda t, X: signe * t['p'] * (t['q'] + t['r'] * X['x'])), [
        E('{{eval:q*' + P + '}}{{eval:rs;+}}', poly(lambda t, X: signe * t['p'] * t['q'] + t['r'] * X['x']),
          M_SECOND, 'Second terme non multiplié',
          tape=lambda t: sg(signe * t['p'] * t['q'], True) + mono(t['r'], 'x')),
        E('{{eval:q*' + P + '}}{{eval:rs*' + ('(-p)' if signe == 1 else '(p)') + ';+}}',
          poly(lambda t, X: signe * t['p'] * t['q'] - signe * t['p'] * t['r'] * X['x']),
          M_SIGNE_PROD, 'Signe du second produit',
          tape=lambda t: sg(signe * t['p'] * t['q'], True) + mono(-signe * t['p'] * t['r'], 'x')),
        E('{{eval:rs*' + P + '}}', poly(lambda t, X: signe * t['p'] * t['r'] * X['x']),
          M_PREMIER, 'Premier produit oublié',
          tape=lambda t: mono(signe * t['p'] * t['r'], 'x', True)),
    ])])


def lot_sx(signe):
    """v8 (signe 1) : s(q + rs) ; v12 (signe −1) : −s(q + rs)."""
    return (T_PQR, [(0, poly(lambda t, X: signe * X['x'] * (t['q'] + t['r'] * X['x'])), [
        E('{{eval:' + ('' if signe == 1 else '-') + '(q+2*r)*s}}',
          poly(lambda t, X: signe * (t['q'] + 2 * t['r']) * X['x']),
          M_CARRE, 'x × x pris pour 2x',
          tape=lambda t: mono(signe * (t['q'] + 2 * t['r']), 'x', True)
          if t['q'] + 2 * t['r'] != 0 else '0'),
        E('{{eval:' + ('(q+r)*s' if signe == 1 else '(r-q)*s') + '}}',
          poly(lambda t, X: (signe * t['q'] + t['r']) * X['x']),
          M_SECOND, 'Second terme non multiplié',
          tape=lambda t: mono(signe * t['q'], 'x', True) + mono(t['r'], 'x')),
        E('{{eval:' + ('qs' if signe == 1 else 'q*(-s)') + '}}{{eval:' + ('-(r)' if signe == 1 else 'r')
          + 's^2;+}}',
          poly(lambda t, X: signe * t['q'] * X['x'] - signe * t['r'] * X['x'] ** 2),
          M_SIGNE_PROD, 'Signe du second produit',
          tape=lambda t: mono(signe * t['q'], 'x', True) + mono(-signe * t['r'], 'x^2')),
    ])])


T_V16 = tirages(k=PM(2, 9), a=PM(1, 9), b=PM(1, 9))
T_V17 = []
for t in tirages(w=[0, 1], k=R(2, 9), a=PM(1, 9), b=PM(1, 9), c=PM(1, 9)):
    t['s'] = 1 - 2 * t['w']
    if t['s'] * t['k'] * t['b'] + t['c'] != 0:
        T_V17.append(t)
juste17 = lambda t, X: t['s'] * t['k'] * (t['a'] * X['x'] + t['b']) + t['c']
juste17_ = poly(juste17)

LOTS['54107079'] = {
    0: lot_kab(1), 2: lot_kab(-1), 4: lot_kab(1), 6: lot_kab(-1),
    8: lot_sx(1), 12: lot_sx(-1),
    16: (T_V16, [(0, poly(lambda t, X: t['k'] * X['x'] * (t['a'] * X['x'] + t['b'])), [
        E(None, poly(lambda t, X: t['k'] * t['a'] * X['x'] ** 2 + t['b']), None, 'Second terme non multiplié',
          existante=True),
        E(None, poly(lambda t, X: (t['k'] * t['a'] + t['k'] * t['b']) * X['x']), None, 'x × x = x',
          existante=True),
        E(None, poly(lambda t, X: t['k'] * t['a'] * X['x'] ** 2 + t['k'] * t['b']), None,
          'x oublié dans le second produit', existante=True),
        E('{{eval:(2*k*a+k*b)*x}}', poly(lambda t, X: (2 * t['k'] * t['a'] + t['k'] * t['b']) * X['x']),
          "Tu as pris $x \\times x$ pour $2x$ : une lettre multipliée par elle-même donne son carré.",
          'x × x pris pour 2x',
          tape=lambda t: mono(2 * t['k'] * t['a'] + t['k'] * t['b'], 'x', True)
          if 2 * t['a'] + t['b'] != 0 else '0'),
    ])]),
    17: (T_V17, [(0, juste17_, [
        E(None, poly(lambda t, X: t['s'] * t['k'] * t['a'] * X['x'] + t['s'] * t['b'] + t['c']), None,
          'Second terme non multiplié', existante=True),
        # déjà là : sur w = 0, la garde du modèle rend la bonne réponse (doublon inerte du juge)
        E(None, lambda t: poly(lambda t2, X: -t['k'] * t['a'] * X['x'] + t['k'] * t['b'] + t['c'])(t)
          if t['w'] == 1 else juste17_(t), None, 'Signe du second produit', existante=True),
        E(None, lambda t: poly(lambda t2, X: (t['c'] - t['k']) * (t['a'] * X['x'] + t['b']))(t)
          if t['w'] == 1 else juste17_(t), None, '(c − k)(ax + b) : priorité oubliée', existante=True),
        E('{{eval:((s)*(k)*(a))*x+((s)*(k)*(b))}}',
          poly(lambda t, X: t['s'] * t['k'] * (t['a'] * X['x'] + t['b'])),
          "Tu as oublié le nombre écrit hors du produit : il reste à le regrouper avec le terme constant.",
          'Nombre hors du produit oublié',
          garde='(c-s*b*(k-1))*(c+2*k*b*w)!=0', repli=0,
          tape=lambda t: mono(t['s'] * t['k'] * t['a'], 'x', True) + sg(t['s'] * t['k'] * t['b'])),
    ])]),
}
_S = dict(p=9, q=-7, r=-6, s='x|x')
SPEC_TIRAGES['54107079'] = {0: [_S], 2: [_S], 4: [_S], 6: [_S], 8: [_S], 12: [_S],
                            16: [dict(a=2, b=-5, k=-3)],
                            17: [dict(a=2, b=-4, c=5, k=3, w=1, s=-1), dict(a=-2, b=3, c=-7, k=4, w=0, s=1)]}
SPEC_KEYS['54107079'] = {vi: ['p', 'q', 'r', 's'] for vi in (0, 2, 4, 6, 8, 12)}
SPEC_KEYS['54107079'][16] = ['a', 'b', 'k']
SPEC_KEYS['54107079'][17] = ['a', 'b', 'c', 'k', 'w']

# ---------------------------------------------------------------------------------------------
# 3abfcd7b : plus grand facteur commun de a·c + ab (c lettre), réponse a
# ---------------------------------------------------------------------------------------------
T_AB = tirages(a=R(2, 9), b=R(2, 9))
lot_3ab = (T_AB, [(0, poly(lambda t, X: t['a']), [
    E('{{eval:a*b}}', poly(lambda t, X: t['a'] * t['b']),
      "Tu as donné un des termes de la somme : le facteur commun est un nombre qui divise les deux termes.",
      'Terme constant', tape=lambda t: str(t['a'] * t['b'])),
    E('{{b}}', poly(lambda t, X: t['b']),
      "Ce nombre est ce qui reste après la division par le facteur commun, pas le facteur lui-même.",
      'Le quotient', garde='b!=a', repli=0, tape=lambda t: str(t['b'])),
    E('{{a}}{{c}}', poly(lambda t, X: t['a'] * X['x']),
      "Un facteur commun apparaît dans les deux produits : la lettre n'est que dans un seul.",
      'Premier terme entier', tape=lambda t: str(t['a']) + 'z'),
])])
LOTS['3abfcd7b'] = {vi: lot_3ab for vi in range(4)}
SPEC_TIRAGES['3abfcd7b'] = {vi: [dict(a=7, b=9, c='z|z')] for vi in range(4)}
SPEC_KEYS['3abfcd7b'] = {vi: ['a', 'b', 'c'] for vi in range(4)}

# ---------------------------------------------------------------------------------------------
# d7f2568a : factoriser a·c ± ab (a premier, b 2..9 : sur-ensemble de `!cd(a)`)
# ---------------------------------------------------------------------------------------------
T_D7 = tirages(a=[2, 3, 5, 7], b=R(2, 9))
M_GARDE = "Le facteur mis devant la parenthèse doit être retiré de chaque terme : divise chacun par ce facteur."


def lot_d7(x_first, sgn):
    """x_first : la lettre vient d'abord ; sgn : + ou −."""
    o = '+' if sgn == 1 else '-'
    ao = '-' if sgn == 1 else '+'
    if x_first:
        juste = lambda t, X: t['a'] * (X['x'] + sgn * t['b'])
        g1 = '{{a}}({{a}}{{c}}' + o + '{{eval:a*b}})'
        g2 = '{{a}}({{c}}' + o + '{{eval:a*b}})'
        g3 = '{{a}}({{c}}' + ao + '{{b}})'
        v1 = lambda t, X: t['a'] * (t['a'] * X['x'] + sgn * t['a'] * t['b'])
        v2 = lambda t, X: t['a'] * (X['x'] + sgn * t['a'] * t['b'])
        v3 = lambda t, X: t['a'] * (X['x'] - sgn * t['b'])
        t1 = lambda t: f"{t['a']}({t['a']}z{o}{t['a'] * t['b']})"
        t2 = lambda t: f"{t['a']}(z{o}{t['a'] * t['b']})"
        t3 = lambda t: f"{t['a']}(z{ao}{t['b']})"
    else:
        juste = lambda t, X: t['a'] * (t['b'] + sgn * X['x'])
        g1 = '{{a}}({{eval:a*b}}' + o + '{{a}}{{c}})'
        g2 = '{{a}}({{eval:a*b}}' + o + '{{c}})'
        g3 = '{{a}}({{b}}' + ao + '{{c}})'
        v1 = lambda t, X: t['a'] * (t['a'] * t['b'] + sgn * t['a'] * X['x'])
        v2 = lambda t, X: t['a'] * (t['a'] * t['b'] + sgn * X['x'])
        v3 = lambda t, X: t['a'] * (t['b'] - sgn * X['x'])
        t1 = lambda t: f"{t['a']}({t['a'] * t['b']}{o}{t['a']}z)"
        t2 = lambda t: f"{t['a']}({t['a'] * t['b']}{o}z)"
        t3 = lambda t: f"{t['a']}({t['b']}{ao}z)"
    return (T_D7, [(0, poly(juste), [
        E(g1, poly(v1), M_GARDE, 'Facteur gardé dans la parenthèse', tape=t1),
        E(g2, poly(v2), M_UN_DIVISE, 'Terme constant non divisé', tape=t2),
        E(g3, poly(v3), M_SIGNE_PAR, 'Signe changé', tape=t3),
    ])])


LOTS['d7f2568a'] = {0: lot_d7(True, 1), 1: lot_d7(False, 1), 2: lot_d7(True, -1), 3: lot_d7(False, -1)}
SPEC_TIRAGES['d7f2568a'] = {vi: [dict(a=5, b=9, c='z|z')] for vi in range(4)}
SPEC_KEYS['d7f2568a'] = {vi: ['a', 'b', 'c'] for vi in range(4)}

# ---------------------------------------------------------------------------------------------
# dac2e771 : factoriser a ± ab·c, réponse a(1 ± bc)
# ---------------------------------------------------------------------------------------------


def lot_dac(un_first, sgn):
    o = '+' if sgn == 1 else '-'
    if un_first:
        juste = lambda t, X: t['a'] * (1 + sgn * t['b'] * X['x'])
        g1 = '{{a}}\\times' + ('' if sgn == 1 else '(-') + '{{b}}{{c}}' + ('' if sgn == 1 else ')')
        v1 = lambda t, X: sgn * t['a'] * t['b'] * X['x']
        t1 = lambda t: f"{t['a']}\\times" + (f"{t['b']}z" if sgn == 1 else f"(-{t['b']}z)")
        g2 = '{{a}}({{a}}' + o + '{{b}}{{c}})'
        v2 = lambda t, X: t['a'] * (t['a'] + sgn * t['b'] * X['x'])
        t2 = lambda t: f"{t['a']}({t['a']}{o}{t['b']}z)"
        g3 = '{{a}}(1' + o + '{{eval:a*b}}{{c}})'
        v3 = lambda t, X: t['a'] * (1 + sgn * t['a'] * t['b'] * X['x'])
        t3 = lambda t: f"{t['a']}(1{o}{t['a'] * t['b']}z)"
    else:
        juste = lambda t, X: t['a'] * (t['b'] * X['x'] + sgn)
        g1 = '{{a}}\\times{{b}}{{c}}'
        v1 = lambda t, X: t['a'] * t['b'] * X['x']
        t1 = lambda t: f"{t['a']}\\times{t['b']}z"
        g2 = '{{a}}({{b}}{{c}}' + o + '{{a}})'
        v2 = lambda t, X: t['a'] * (t['b'] * X['x'] + sgn * t['a'])
        t2 = lambda t: f"{t['a']}({t['b']}z{o}{t['a']})"
        g3 = '{{a}}({{eval:a*b}}{{c}}' + o + '1)'
        v3 = lambda t, X: t['a'] * (t['a'] * t['b'] * X['x'] + sgn)
        t3 = lambda t: f"{t['a']}({t['a'] * t['b']}z{o}1)"
    return (T_AB, [(0, poly(juste), [
        E(g1, poly(v1), "Développe ta réponse : tu ne retrouves pas l'expression de départ, un des termes a disparu.",
          'Le 1 oublié', tape=t1),
        E(g2, poly(v2), "Tu as gardé le facteur commun dans la parenthèse : chaque terme est divisé par ce facteur.",
          'Facteur gardé au lieu de 1', tape=t2),
        E(g3, poly(v3), M_UN_DIVISE, 'Terme en lettre non divisé', tape=t3),
    ])])


LOTS['dac2e771'] = {0: lot_dac(True, 1), 1: lot_dac(False, 1), 2: lot_dac(True, -1), 3: lot_dac(False, -1)}
SPEC_TIRAGES['dac2e771'] = {vi: [dict(a=7, b=9, c='z|z')] for vi in range(4)}
SPEC_KEYS['dac2e771'] = {vi: ['a', 'b', 'c'] for vi in range(4)}

# ---------------------------------------------------------------------------------------------
# 11607586 : factoriser ab·f ± ac, réponse a(bf ± c) (c 2..9 : sur-ensemble de `!cd(b)`)
# ---------------------------------------------------------------------------------------------
T_116 = tirages(a=R(2, 9), b=R(2, 9), c=R(2, 9))


def lot_116(sgn):
    o = '+' if sgn == 1 else '-'
    ao = '-' if sgn == 1 else '+'
    return (T_116, [(0, poly(lambda t, X: t['a'] * (t['b'] * X['x'] + sgn * t['c'])), [
        E('{{a}}({{b}}{{f}}' + o + '{{eval:a*c}})',
          poly(lambda t, X: t['a'] * (t['b'] * X['x'] + sgn * t['a'] * t['c'])),
          M_UN_DIVISE, 'Second terme non divisé', tape=lambda t: f"{t['a']}({t['b']}x{o}{t['a'] * t['c']})"),
        E('{{a}}({{eval:a*b}}{{f}}' + o + '{{c}})',
          poly(lambda t, X: t['a'] * (t['a'] * t['b'] * X['x'] + sgn * t['c'])),
          M_UN_DIVISE, 'Premier terme non divisé', tape=lambda t: f"{t['a']}({t['a'] * t['b']}x{o}{t['c']})"),
        E('{{a}}({{b}}{{f}}' + ao + '{{c}})', poly(lambda t, X: t['a'] * (t['b'] * X['x'] - sgn * t['c'])),
          M_SIGNE_PAR, 'Signe changé', tape=lambda t: f"{t['a']}({t['b']}x{ao}{t['c']})"),
    ])])


LOTS['11607586'] = {0: lot_116(1), 1: lot_116(-1)}
SPEC_TIRAGES['11607586'] = {0: [dict(a=7, b=9, c=4, f='x|x')], 1: [dict(a=7, b=9, c=4, f='x|x')]}
SPEC_KEYS['11607586'] = {0: ['a', 'b', 'c', 'f'], 1: ['a', 'b', 'c', 'f']}

# ---------------------------------------------------------------------------------------------
# 2120ce5f : factoriser ab·d² ± ac·d, réponse fd(gd ± h) ; f = pgcd(ac, ab), g = ab/f, h = ac/f
# ---------------------------------------------------------------------------------------------
T_212 = []
for t in tirages(a=R(2, 9), b=R(1, 9), c=R(1, 9)):
    if t['c'] == t['b']:
        continue
    t['f'] = math.gcd(t['a'] * t['c'], t['a'] * t['b'])
    t['g'] = t['a'] * t['b'] // t['f']
    t['h'] = t['a'] * t['c'] // t['f']
    T_212.append(t)
M_X2 = "Le terme au carré doit lui aussi être divisé par la lettre mise en facteur."
M_XG = "La lettre mise en facteur doit être retirée de chaque terme : un des termes la garde encore."
M_XP = "Développe ta réponse : tu ne retrouves pas l'expression de départ. La lettre est commune aux deux termes."


def lot_212(carre_first, sgn):
    """carre_first : le terme en d² vient d'abord (v0, v2) ; sgn : + ou −."""
    o = '+' if sgn == 1 else '-'

    def tm(c, lettre):  # monôme tapé dans une parenthèse, premier terme
        return (lettre if c == 1 else f'{c}{lettre}')
    if carre_first:
        juste = lambda t, X: t['f'] * X['x'] * (t['g'] * X['x'] + sgn * t['h'])
        g1, v1 = ('{{f}}{{d}}({{eval:g*d^2}}' + o + '{{eval:h}})',
                  lambda t, X: t['f'] * X['x'] * (t['g'] * X['x'] ** 2 + sgn * t['h']))
        t1 = lambda t: f"{t['f']}y({tm(t['g'], 'y^2')}{o}{t['h']})"
        g3, v3 = ('{{f}}({{eval:g*d}}' + o + '{{eval:h}})', lambda t, X: t['f'] * (t['g'] * X['x'] + sgn * t['h']))
        t3 = lambda t: f"{t['f']}({tm(t['g'], 'y')}{o}{t['h']})"
    else:
        juste = lambda t, X: t['f'] * X['x'] * (t['g'] + sgn * t['h'] * X['x'])
        g1, v1 = ('{{f}}{{d}}({{eval:g}}' + o + '{{eval:h*d^2}})',
                  lambda t, X: t['f'] * X['x'] * (t['g'] + sgn * t['h'] * X['x'] ** 2))
        t1 = lambda t: f"{t['f']}y({t['g']}{o}{tm(t['h'], 'y^2')})"
        g3, v3 = ('{{f}}({{eval:g}}' + o + '{{eval:h*d}})', lambda t, X: t['f'] * (t['g'] + sgn * t['h'] * X['x']))
        t3 = lambda t: f"{t['f']}({t['g']}{o}{tm(t['h'], 'y')})"
    g2 = '{{f}}{{d}}({{eval:g*d}}' + o + '{{eval:h*d}})'
    v2 = lambda t, X: t['f'] * X['x'] * (t['g'] * X['x'] + sgn * t['h'] * X['x'])
    t2 = lambda t: f"{t['f']}y({tm(t['g'], 'y')}{o}{tm(t['h'], 'y')})"
    return (T_212, [(0, poly(juste), [
        E(g1, poly(v1), M_X2, 'Carré non divisé par la lettre', tape=t1),
        E(g2, poly(v2), M_XG, 'Lettre gardée dans la parenthèse', tape=t2),
        E(g3, poly(v3), M_XP, 'Lettre perdue en facteur', tape=t3),
    ])])


LOTS['2120ce5f'] = {0: lot_212(True, 1), 1: lot_212(False, 1), 2: lot_212(True, -1), 3: lot_212(False, -1)}
SPEC_TIRAGES['2120ce5f'] = {vi: [dict(a=7, b=9, c=2, d='y|y', f=7, g=9, h=2)] for vi in range(4)}
SPEC_KEYS['2120ce5f'] = {vi: ['a', 'b', 'c', 'd'] for vi in range(4)}

# ---------------------------------------------------------------------------------------------
# 9a06de2e : pair suivant (v2), impair suivant (v3) ; lettre n (sans variable)
# ---------------------------------------------------------------------------------------------
T_VIDE = [{}]
LOTS['9a06de2e'] = {
    2: (T_VIDE, [(0, poly(lambda t, X: 2 * X['x'] + 2), [
        E('2n+1', poly(lambda t, X: 2 * X['x'] + 1), "Ce nombre suit bien $2n$, mais il est impair.",
          "L'impair suivant", tape=lambda t: '2n+1'),
        E('n+2', poly(lambda t, X: X['x'] + 2),
          "Le nombre pair de départ est $2n$, pas $n$ : c'est de lui qu'il faut partir.", 'n + 2',
          tape=lambda t: 'n+2'),
        E('2n+4', poly(lambda t, X: 2 * X['x'] + 4),
          "Tu as sauté un nombre pair : cherche celui qui vient juste après $2n$.", 'Un pair sauté',
          tape=lambda t: '2n+4'),
    ])]),
    3: (T_VIDE, [(0, poly(lambda t, X: 2 * X['x'] + 3), [
        E('2n+2', poly(lambda t, X: 2 * X['x'] + 2), "Ce nombre suit bien $2n + 1$, mais il est pair.",
          'Le pair suivant', tape=lambda t: '2n+2'),
        E('n+3', poly(lambda t, X: X['x'] + 3),
          "Le nombre impair de départ est $2n + 1$, pas $n$ : c'est de lui qu'il faut partir.", 'n + 3',
          tape=lambda t: 'n+3'),
        E('2n+4', poly(lambda t, X: 2 * X['x'] + 4),
          "Ce nombre est pair : les nombres impairs vont de deux en deux à partir de $2n + 1$.", '2n + 4',
          tape=lambda t: '2n+4'),
    ])]),
}
SPEC_TIRAGES['9a06de2e'] = {2: [{}], 3: [{}]}
SPEC_KEYS['9a06de2e'] = {2: [], 3: []}

# ---------------------------------------------------------------------------------------------
# 050c8807 : aire du triangle (v0, v1), maison (v2), aire calculée (v4)
# ---------------------------------------------------------------------------------------------
M_RECT = "C'est l'aire d'un rectangle de côtés $b$ et $h$ : le triangle n'en occupe que la moitié."
M_SOMME = "Additionner deux longueurs ne donne pas une aire : l'aire vient d'un produit."
M_SOMME2 = "Additionner deux longueurs ne donne pas une aire, même divisées par $2$ : l'aire vient d'un produit."
lot_tri = (T_VIDE, [(0, poly(lambda t, X: X['B'] * X['H'] / 2), [
    E('b\\times h', poly(lambda t, X: X['B'] * X['H']), M_RECT, 'Division par 2 oubliée',
      tape=lambda t: 'b\\times h'),
    E('b+h', poly(lambda t, X: X['B'] + X['H']), M_SOMME, 'b + h', tape=lambda t: 'b+h'),
    E('\\dfrac{b+h}{2}', poly(lambda t, X: (X['B'] + X['H']) / 2), M_SOMME2, '(b + h) ÷ 2',
      tape=lambda t: '\\dfrac{b+h}{2}'),
])])
T_V4 = tirages(bb=R(3, 15), hh=R(2, 12))
LOTS['050c8807'] = {
    0: lot_tri, 1: lot_tri,
    2: (T_VIDE, [(0, poly(lambda t, X: X['A'] * X['B'] + X['A'] * X['H'] / 2), [
        E('a\\times b+a\\times h', poly(lambda t, X: X['A'] * X['B'] + X['A'] * X['H']),
          "Le toit est un triangle : son aire est la moitié de celle du rectangle qui l'entoure.",
          'Toit compté en entier', tape=lambda t: 'a\\times b+a\\times h'),
        E('a\\times b+h', poly(lambda t, X: X['A'] * X['B'] + X['H']),
          "La hauteur $h$ est une longueur, pas une aire : calcule l'aire du toit triangulaire.",
          'Hauteur du toit ajoutée', tape=lambda t: 'a\\times b+h'),
        E('a\\times b+\\dfrac{b\\times h}{2}', poly(lambda t, X: X['A'] * X['B'] + X['B'] * X['H'] / 2),
          "Regarde la figure : la base du toit est le côté horizontal de la maison, pas $b$.",
          'Base du toit prise pour b', tape=lambda t: 'a\\times b+\\dfrac{b\\times h}{2}'),
    ])]),
    4: (T_V4, [(0, poly(lambda t, X: Fr(t['bb'] * t['hh'], 2)), [
        E('{{eval:bb*hh}}', poly(lambda t, X: t['bb'] * t['hh']),
          "C'est l'aire du rectangle de côtés $b$ et $h$ : applique toute la formule.",
          'Division par 2 oubliée', tape=lambda t: str(t['bb'] * t['hh'])),
        E('{{eval:bb+hh}}', poly(lambda t, X: t['bb'] + t['hh']),
          "La formule multiplie $b$ par $h$ : elle ne les additionne pas.", 'b + h',
          garde='bb*hh!=2*(bb+hh)', repli=0, tape=lambda t: str(t['bb'] + t['hh'])),
        E('{{eval:(bb+hh)/2;d}}', poly(lambda t, X: Fr(t['bb'] + t['hh'], 2)),
          "La formule multiplie $b$ par $h$ avant de diviser par $2$ : elle ne les additionne pas.",
          '(b + h) ÷ 2', tape=lambda t: dec(Fr(t['bb'] + t['hh'], 2))),
    ])]),
}
SPEC_TIRAGES['050c8807'] = {0: [{}], 1: [{}], 2: [{}], 4: [dict(bb=6, hh=4)]}
SPEC_KEYS['050c8807'] = {0: [], 1: [], 2: [], 4: ['bb', 'hh']}

# ---------------------------------------------------------------------------------------------
# 43c4f21f : trois consécutifs (v0, lettre n) ; programme A (v2, lettre x)
# ---------------------------------------------------------------------------------------------
LOTS['43c4f21f'] = {
    0: (T_VIDE, [(0, poly(lambda t, X: 3 * X['x'] + 3), [
        E('3n', poly(lambda t, X: 3 * X['x']),
          "Tu as oublié les nombres des parenthèses : ajoute-les aussi.", 'Nombres oubliés',
          tape=lambda t: '3n'),
        E('3n+2', poly(lambda t, X: 3 * X['x'] + 2),
          "Recompte les nombres : les parenthèses contiennent $+1$ et $+2$.", '3n + 2', tape=lambda t: '3n+2'),
        E('n+3', poly(lambda t, X: X['x'] + 3),
          "Il y a un $n$ dans chacun des trois termes : regroupe-les tous.", 'n + 3', tape=lambda t: 'n+3'),
    ])]),
    2: (tirages(a=R(2, 9), k=R(2, 5)), [(0, poly(lambda t, X: t['k'] * X['x']), [
        E('{{k}}x+{{eval:k*a}}', poly(lambda t, X: t['k'] * X['x'] + t['k'] * t['a']),
          "Tu as oublié la dernière étape du programme : la soustraction.", 'Soustraction oubliée',
          tape=lambda t: f"{t['k']}x+{t['k'] * t['a']}"),
        E('{{k}}x-{{eval:(k-1)*a}}', poly(lambda t, X: t['k'] * X['x'] + t['a'] - t['k'] * t['a']),
          "${{k}}$ multiplie tout le résultat de l'étape précédente, pas seulement $x$.",
          'k appliqué à x seul', tape=lambda t: f"{t['k']}x-{(t['k'] - 1) * t['a']}"),
        E('x', poly(lambda t, X: X['x']),
          "Vérifie en développant : la multiplication par ${{k}}$ ne disparaît pas.", 'x',
          tape=lambda t: 'x'),
    ])]),
}
SPEC_TIRAGES['43c4f21f'] = {0: [{}], 2: [dict(a=5, k=3)]}
SPEC_KEYS['43c4f21f'] = {0: [], 2: ['a', 'k']}


# ---------------------------------------------------------------------------------------------
# Vérification et écriture
# ---------------------------------------------------------------------------------------------

def garde_ok(garde, t):
    if garde is None:
        return True
    env = {k: v for k, v in t.items() if not isinstance(v, str)}
    env.update(floor=math.floor, abs=abs, min=min, max=max)
    expr = garde.replace('&&', ' and ').replace('^', '**')
    return bool(eval(expr, {}, env))


def resolue(errs, k, t):
    """Valeur de l'erreur k sur le tirage t, gardes comprises."""
    e = errs[k]
    if garde_ok(e['garde'], t):
        return e['val'](t), False
    return errs[e['repli']]['val'](t), True


def verifier(strict=True):
    soucis = 0
    for tid, lot in LOTS.items():
        for vi, (tirs, cases) in lot.items():
            for ci, juste, errs in cases:
                for t in tirs:
                    j = juste(t)
                    vus = []
                    for k in range(len(errs)):
                        v, repli = resolue(errs, k, t)
                        if not errs[k]['existante'] and (v == j or (not repli and v in vus)):
                            soucis += 1
                            if not strict or soucis < 20:
                                print('SOUCI', tid, 'v%d' % vi, 'case', ci, errs[k]['label'], t)
                        if not repli:
                            vus.append(v)
            print(f'  {tid} v{vi} : {len(tirs)} tirages')
    if strict:
        assert soucis == 0, soucis
    print('soucis :', soucis)


def construire(errs, k):
    e = errs[k]
    if not e['garde']:
        return e['answer'], e['msg']
    r = errs[e['repli']]
    # repli vers une erreur déjà là : son gabarit est relu dans le modèle (cf. main)
    ans_r, msg_r = (r['_answer'], r['_msg']) if r['existante'] else (r['answer'], r['msg'])
    return ('{{if:' + e['garde'] + '|' + e['answer'] + '|' + ans_r + '}}',
            '{{if:' + e['garde'] + '|' + e['msg'] + '|' + msg_r + '}}')


def resoudre(msg, t):
    """Message tel que le juge l'affiche : variables remplacées, et dans `$…$` un nombre collé à une
    lettre séparé par une espace (`$2n$` → `$2 n$`), comme le réécrit le juge."""
    for k, v in t.items():
        msg = msg.replace('{{' + k + '}}', str(v))
    assert '{{' not in msg, msg
    parts = msg.split('$')
    for i in range(1, len(parts), 2):
        parts[i] = re.sub(r'(\d)([a-zA-Z])', r'\1 \2', parts[i])
    return '$'.join(parts)


def main():
    verifier()
    os.makedirs(SORTIE, exist_ok=True)
    total = {}
    for tid, lot in LOTS.items():
        d = json.load(open(os.path.join(SOURCE, tid + '.json'), encoding='utf-8'))
        d2 = copy.deepcopy(d)
        total[tid] = 0
        for vi, (tirs, cases) in lot.items():
            n_cases = len(d2['variations'][vi]['blanks'])
            for t in SPEC_TIRAGES[tid][vi]:
                assert any(all(x.get(k) == v for k, v in t.items() if not isinstance(v, str)) for x in tirs), \
                    (tid, vi, t)
            for ci, juste, errs in cases:
                blank = d2['variations'][vi]['blanks'][ci]
                deja = blank.get('expectedErrors') or []
                n_exist = sum(1 for e in errs if e['existante'])
                assert len(deja) == n_exist, (tid, vi, ci, len(deja), n_exist)
                for e, ee in zip([e for e in errs if e['existante']], deja):
                    assert e['label'] == ee['label'], (e['label'], ee['label'])
                    e['_answer'], e['_msg'] = ee['answer'], ee['message']
                blank['expectedErrors'] = list(deja)
                for k in range(len(errs)):
                    if errs[k]['existante']:
                        continue
                    ans, msg = construire(errs, k)
                    assert len(ans) <= 500 and len(msg) <= 500, (ans, msg)
                    assert '$i$' not in msg and '$e$' not in msg
                    assert ' ' not in ans + msg
                    blank['expectedErrors'].append({'label': errs[k]['label'], 'answer': ans, 'message': msg})
                for k, e in enumerate(errs):
                    if e['existante']:
                        continue
                    # premier tirage de spec où l'erreur est elle-même (sans garde) et distincte de toutes
                    t = None
                    for cand in SPEC_TIRAGES[tid][vi]:
                        if not garde_ok(e['garde'], cand):
                            continue
                        vals = [resolue(errs, kk, cand)[0] for kk in range(len(errs))]
                        if e['val'](cand) == juste(cand) or vals.count(e['val'](cand)) > 1:
                            continue
                        t = cand
                        break
                    assert t is not None, (tid, vi, ci, e['label'])
                    answers = [None] * n_cases
                    answers[ci] = e['tape'](t)
                    d2['testSpecs'].append({
                        'description': f"Erreur prévue : v{vi}, " + e['label'][0].lower() + e['label'][1:]
                        + (f' (case {ci + 1})' if n_cases > 1 else ''),
                        'variationIndex': vi,
                        'variables': {k2: str(t[k2]) for k2 in SPEC_KEYS[tid][vi]},
                        'answers': answers,
                        'expected': {'status': 'incorrect', 'expectedErrorMessage': resoudre(e['msg'], t)}})
                    total[tid] += 1
        with open(os.path.join(SORTIE, tid + '.json'), 'w', encoding='utf-8') as f:
            json.dump(d2, f, ensure_ascii=False, indent=2)
            f.write('\n')
    for tid, n in total.items():
        print(f'  {tid} : {n} specs ajoutées')
    print(len(LOTS), 'modèles écrits dans', SORTIE)


if __name__ == '__main__':
    if '--soucis' in sys.argv:
        verifier(strict=False)
    else:
        main()
