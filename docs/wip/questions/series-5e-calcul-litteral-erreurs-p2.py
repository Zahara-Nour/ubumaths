"""Ajoute les erreurs prévues (et leurs specs) à 11 des 17 modèles publiés de 5e repris dans les séries du
chapitre « Calcul littéral » (partie 2) : 9356e80e, 378f7535, 8af22815, ac5d0413, 08a3f943, 7410800b,
d4679e2d, 2f556139, e66089e0, 9231b54b, 1e68327e. Chantier series-5e-calcul-litteral, phase 0 du lot
validée par David le 2026-12-21 (table « Erreurs prévues des 17 publiés de 5e » du journal).

Source : l'instantané de prod `scripts/questions/5e-series-calcul-litteral-publies/` ; sortie :
`scripts/questions/5e-series-calcul-litteral-erreurs/` (seulement ces 11 fichiers).

Seuls changent : `expectedErrors` des cases à écrire et les `testSpecs` (une spec `incorrect` par erreur
prévue, avec son message). 1e68327e : case 3 seule ; ses cases 1 et 2 (recopier un nombre) restent sans
erreur prévue (avertissement gardé, validé).

Réponses littérales : le juge compare par ÉQUIVALENCE. Une valeur est donc le tuple des évaluations de
l'expression en plusieurs points (lettre x, seconde lettre y de 8af22815) : deux polynômes de degré au plus
3 égaux en 5 points sont égaux. Une erreur qui tombe, sur un tirage, sur la bonne réponse ou sur une erreur
précédente de la case porte une garde `{{if:garde|erreur|repli}}` : sur ces tirages, elle reprend une autre
erreur de la case (« doublon inerte »). `verifier()` parcourt TOUS les tirages des domaines des variables
(la lettre tirée ne change pas les valeurs : une seule suffit).

Usage : python3 docs/wip/questions/series-5e-calcul-litteral-erreurs-p2.py [--soucis]
"""
import copy
import json
import math
import os
import re
import sys
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/5e-series-calcul-litteral-publies'
SORTIE = 'scripts/questions/5e-series-calcul-litteral-erreurs'

POINTS = [dict(x=Fr(2), y=Fr(3)), dict(x=Fr(-3), y=Fr(11, 3)), dict(x=Fr(5, 2), y=Fr(-4)),
          dict(x=Fr(7), y=Fr(6)), dict(x=Fr(-11, 4), y=Fr(19, 2))]


def tirages(conds=(), **dom):
    out = [{}]
    for k, vals in dom.items():
        out = [{**t, k: v} for t in out for v in vals]
    return [t for t in out if all(c(t) for c in conds)]


R = lambda a, b: list(range(a, b + 1))
PM = lambda a, b: [v for v in R(a, b)] + [-v for v in R(a, b)]


def poly(f):
    """f(t, X) -> valeur au point X ; renvoie la fonction t -> tuple des valeurs aux POINTS."""
    return lambda t: tuple(Fr(f(t, X)) for X in POINTS)


def E(answer, val, msg, label, garde=None, repli=None, tape=None):
    return {'answer': answer, 'val': val, 'msg': msg, 'label': label, 'garde': garde, 'repli': repli,
            'tape': tape}


def sg(v, first=False):
    """Écriture tapée d'un nombre entier dans une somme (signe compris)."""
    if first:
        return str(v)
    return ('+' if v >= 0 else '') + str(v)


def dec(q):
    """Écriture tapée d'un nombre (virgule en {,})."""
    q = Fr(q)
    if q.denominator == 1:
        return str(q.numerator)
    s = f'{float(q):.6f}'.rstrip('0').rstrip('.')
    return s.replace('.', '{,}')


def mono(c, lettre, first=False):
    """Monôme c·lettre tapé (1x → x, -1x → -x, 0 → 0)."""
    if c == 0:
        return '0' if first else ''
    if c == 1:
        s = lettre
    elif c == -1:
        s = '-' + lettre
    else:
        s = dec(c) + lettre
    if not first and c >= 0:
        s = '+' + s
    return s


LOTS = {}
SPEC_TIRAGES = {}  # tid -> vi -> [tirages candidats pour les specs] (lettres : chaîne simple)
SPEC_KEYS = {}     # tid -> vi -> clés écrites dans `variables` de la spec
SPEC_AUTRES = {}   # tid -> vi -> réponses justes des autres cases (fonction du tirage), modèle à cases

# Messages communs
M_CARRE_SOMME = "Tu as mis la lettre au carré : en réduisant, on calcule avec les nombres devant la lettre, qui reste sans exposant."
M_LETTRE_OUBLIEE = "Tu as oublié la lettre : le résultat est un nombre de fois la lettre."
M_SECOND = "Tu n'as multiplié que le premier terme de la parenthèse : le facteur multiplie chacun des termes."
M_GARDE = "Le facteur mis devant la parenthèse doit être retiré de chaque terme : divise chacun par ce facteur."
M_UN_DIVISE = "Tu n'as divisé qu'un des termes par le facteur commun : divise aussi l'autre."
M_SIGNE_PAR = "Vérifie le signe dans la parenthèse : c'est le même que dans l'expression de départ."
M_NON_COMMUN = "Ce facteur n'est que dans un des termes : le facteur commun apparaît dans les deux."

# ---------------------------------------------------------------------------------------------
# 9356e80e : q p + r p (v0), r p − q p (v1, r ≥ q)
# ---------------------------------------------------------------------------------------------
T_9356_0 = tirages(q=R(1, 9), r=R(1, 9))
T_9356_1 = tirages([lambda t: t['r'] >= t['q']], q=R(1, 8), r=R(1, 9))
LOTS['9356e80e'] = {
    0: (T_9356_0, [(0, poly(lambda t, X: (t['q'] + t['r']) * X['x']), [
        E('{{eval:(q+r)*p^2}}', poly(lambda t, X: (t['q'] + t['r']) * X['x'] ** 2), M_CARRE_SOMME,
          'Lettre au carré', tape=lambda t: mono(t['q'] + t['r'], t['p'] + '^2', True)),
        E('{{eval:(q*r)*p}}', poly(lambda t, X: t['q'] * t['r'] * X['x']),
          "Tu as multiplié les nombres devant la lettre : pour réduire une somme, on les additionne.",
          'Nombres multipliés', garde='q*r!=q+r', repli=0, tape=lambda t: mono(t['q'] * t['r'], t['p'], True)),
        E('{{eval:q+r}}', poly(lambda t, X: t['q'] + t['r']), M_LETTRE_OUBLIEE, 'Lettre oubliée',
          tape=lambda t: str(t['q'] + t['r'])),
    ])]),
    1: (T_9356_1, [(0, poly(lambda t, X: (t['r'] - t['q']) * X['x']), [
        E('{{eval:(r-q)*p^2}}', poly(lambda t, X: (t['r'] - t['q']) * X['x'] ** 2), M_CARRE_SOMME,
          'Lettre au carré', garde='r!=q', repli=1, tape=lambda t: mono(t['r'] - t['q'], t['p'] + '^2', True)),
        E('{{eval:(q*r)*p}}', poly(lambda t, X: t['q'] * t['r'] * X['x']),
          "Tu as multiplié les nombres devant la lettre : pour réduire une différence, on les soustrait.",
          'Nombres multipliés', tape=lambda t: mono(t['q'] * t['r'], t['p'], True)),
        E('{{eval:r-q}}', poly(lambda t, X: t['r'] - t['q']), M_LETTRE_OUBLIEE, 'Lettre oubliée',
          garde='r!=q', repli=1, tape=lambda t: str(t['r'] - t['q'])),
    ])]),
}
SPEC_TIRAGES['9356e80e'] = {0: [dict(p='c', q=4, r=7)], 1: [dict(p='c', q=3, r=8)]}
SPEC_KEYS['9356e80e'] = {0: ['p', 'q', 'r'], 1: ['p', 'q', 'r']}

# ---------------------------------------------------------------------------------------------
# 378f7535 : s + q p + r p (v0–v2), s + r p − q p (v3–v5, r ≥ q), dans divers ordres
# ---------------------------------------------------------------------------------------------
T_378_P = tirages(q=R(1, 9), r=R(1, 9), s=R(1, 9))
T_378_M = tirages([lambda t: t['r'] >= t['q']], q=R(1, 8), r=R(1, 9), s=R(1, 9))
M_378_TOUT = ("Tu as ajouté le nombre seul aux nombres devant la lettre : il n'a pas de lettre, "
              "il reste à part.")
M_378_NOMBRE = "Tu as oublié le nombre seul : il reste dans le résultat, à côté du terme avec la lettre."


def lot_378(moins):
    c = (lambda t: t['r'] - t['q']) if moins else (lambda t: t['q'] + t['r'])
    cs = '(r-q)' if moins else '(q+r)'
    tout = '(s+r-q)' if moins else '(s+q+r)'
    return ((T_378_M if moins else T_378_P), [(0, poly(lambda t, X: c(t) * X['x'] + t['s']), [
        E('{{eval:' + tout + '*p}}', poly(lambda t, X: (t['s'] + c(t)) * X['x']), M_378_TOUT, 'Tout additionné',
          tape=lambda t: mono(t['s'] + c(t), t['p'], True)),
        E('{{eval:' + cs + '*p^2+s}}', poly(lambda t, X: c(t) * X['x'] ** 2 + t['s']), M_CARRE_SOMME,
          'Lettre au carré', garde=('r!=q' if moins else None), repli=(0 if moins else None),
          tape=lambda t: mono(c(t), t['p'] + '^2', True) + sg(t['s'])),
        E('{{eval:' + cs + '*p}}', poly(lambda t, X: c(t) * X['x']), M_378_NOMBRE, 'Nombre seul oublié',
          tape=lambda t: mono(c(t), t['p'], True)),
    ])])


LOTS['378f7535'] = {vi: lot_378(vi >= 3) for vi in range(6)}
SPEC_TIRAGES['378f7535'] = {vi: [dict(p='c', q=3, r=7, s=5)] for vi in range(6)}
SPEC_KEYS['378f7535'] = {vi: ['p', 'q', 'r', 's'] for vi in range(6)}

# ---------------------------------------------------------------------------------------------
# 8af22815 : q p + r p + t s + u s (dans divers ordres), réponse (q + r) p + (t + u) s
# ---------------------------------------------------------------------------------------------
T_8AF = tirages(q=R(2, 9), r=R(2, 9), t=R(2, 9), u=R(2, 9))
lot_8af = (T_8AF, [(0, poly(lambda t, X: (t['q'] + t['r']) * X['x'] + (t['t'] + t['u']) * X['y']), [
    E('{{eval:(q+r+t+u)*p}}', poly(lambda t, X: (t['q'] + t['r'] + t['t'] + t['u']) * X['x']),
      "Tu as tout regroupé sur une seule lettre : on ne regroupe que les termes qui ont la même lettre.",
      'Tout sur une lettre', tape=lambda t: mono(t['q'] + t['r'] + t['t'] + t['u'], t['p'], True)),
    E('{{eval:(q+r)*p^2+(t+u)*s^2}}',
      poly(lambda t, X: (t['q'] + t['r']) * X['x'] ** 2 + (t['t'] + t['u']) * X['y'] ** 2),
      "Tu as mis les lettres au carré : en réduisant, chaque lettre reste sans exposant.", 'Lettres au carré',
      tape=lambda t: mono(t['q'] + t['r'], t['p'] + '^2', True) + mono(t['t'] + t['u'], t['s'] + '^2')),
    E('{{eval:(q+r)*p}}', poly(lambda t, X: (t['q'] + t['r']) * X['x']),
      "Il manque les termes de l'autre lettre : regroupe-les aussi.", 'Un groupe oublié',
      tape=lambda t: mono(t['q'] + t['r'], t['p'], True)),
])])
LOTS['8af22815'] = {vi: lot_8af for vi in range(3)}
SPEC_TIRAGES['8af22815'] = {vi: [dict(p='c', s='b', q=3, r=4, t=7, u=2)] for vi in range(3)}
SPEC_KEYS['8af22815'] = {vi: ['p', 'q', 'r', 's', 't', 'u'] for vi in range(3)}

# ---------------------------------------------------------------------------------------------
# ac5d0413 : q p + r p, coefficients relatifs
# ---------------------------------------------------------------------------------------------
T_AC5 = tirages(q=PM(1, 9), r=PM(1, 9))
LOTS['ac5d0413'] = {0: (T_AC5, [(0, poly(lambda t, X: (t['q'] + t['r']) * X['x']), [
    E('{{eval:(q+r)*p^2}}', poly(lambda t, X: (t['q'] + t['r']) * X['x'] ** 2), M_CARRE_SOMME, 'Lettre au carré',
      garde='q+r!=0', repli=1, tape=lambda t: mono(t['q'] + t['r'], t['p'] + '^2', True)),
    E('{{eval:(q-r)*p}}', poly(lambda t, X: (t['q'] - t['r']) * X['x']),
      "Tu as changé le signe du second nombre : additionne les nombres devant la lettre avec leur signe.",
      'Signe du second nombre changé', tape=lambda t: mono(t['q'] - t['r'], t['p'], True)),
    E('{{eval:q+r}}', poly(lambda t, X: t['q'] + t['r']), M_LETTRE_OUBLIEE, 'Lettre oubliée',
      garde='q+r!=0', repli=1, tape=lambda t: str(t['q'] + t['r'])),
])])}
SPEC_TIRAGES['ac5d0413'] = {0: [dict(p='c', q=-7, r=4)]}
SPEC_KEYS['ac5d0413'] = {0: ['p', 'q', 'r']}

# ---------------------------------------------------------------------------------------------
# 08a3f943 : produit de p (lettre), q, r (v0–v2) ; p × q × p (v3–v5)
# ---------------------------------------------------------------------------------------------
T_08A_3 = tirages(q=R(2, 9), r=R(2, 9))
T_08A_1 = tirages(q=R(2, 9), r=R(2, 9))  # r tiré (variable partagée), sans effet
lot_08a_3 = (T_08A_3, [(0, poly(lambda t, X: t['q'] * t['r'] * X['x']), [
    E('{{eval:(q+r)*p}}', poly(lambda t, X: (t['q'] + t['r']) * X['x']),
      "Tu as additionné les nombres : dans un produit, on les multiplie.", 'Nombres additionnés',
      garde='q*r!=q+r', repli=1, tape=lambda t: mono(t['q'] + t['r'], t['p'], True)),
    E('{{eval:q*r}}', poly(lambda t, X: t['q'] * t['r']),
      "Tu as oublié la lettre : elle reste dans le produit.", 'Lettre oubliée',
      tape=lambda t: str(t['q'] * t['r'])),
    E('{{eval:q*r}}+{{p}}', poly(lambda t, X: t['q'] * t['r'] + X['x']),
      "Tu as ajouté la lettre : tout est multiplié, on écrit le nombre devant la lettre, sans signe +.",
      'Lettre ajoutée', tape=lambda t: f"{t['q'] * t['r']}+{t['p']}"),
])])
lot_08a_1 = (T_08A_1, [(0, poly(lambda t, X: t['q'] * X['x'] ** 2), [
    E('{{eval:(2*q)*p}}', poly(lambda t, X: 2 * t['q'] * X['x']),
      "Une lettre multipliée par elle-même donne son carré, pas son double.", 'Lettre fois lettre pris pour le double',
      tape=lambda t: f"{2 * t['q']}{t['p']}"),
    E('{{q}}{{p}}', poly(lambda t, X: t['q'] * X['x']),
      "Tu as gardé la lettre une seule fois : une lettre multipliée par elle-même donne son carré.",
      'Lettre fois lettre pris pour la lettre', tape=lambda t: f"{t['q']}{t['p']}"),
    E('{{q}}+{{p}}^2', poly(lambda t, X: t['q'] + X['x'] ** 2),
      "Tu as additionné le nombre : dans un produit, il multiplie le carré de la lettre.", 'Nombre additionné',
      tape=lambda t: f"{t['q']}+{t['p']}^2"),
])])
LOTS['08a3f943'] = {0: lot_08a_3, 1: lot_08a_3, 2: lot_08a_3, 3: lot_08a_1, 4: lot_08a_1, 5: lot_08a_1}
SPEC_TIRAGES['08a3f943'] = {vi: [dict(p='z', q=4, r=7)] for vi in range(6)}
SPEC_KEYS['08a3f943'] = {vi: ['p', 'q', 'r'] for vi in range(6)}

# ---------------------------------------------------------------------------------------------
# 7410800b : p × p (v0), p × p × p (v1)
# ---------------------------------------------------------------------------------------------
LOTS['7410800b'] = {
    0: ([{}], [(0, poly(lambda t, X: X['x'] ** 2), [
        E('2{{p}}', poly(lambda t, X: 2 * X['x']),
          "Tu as calculé le double : une lettre multipliée par elle-même donne son carré.", 'Le double',
          tape=lambda t: '2' + t['p']),
        E('{{p}}', poly(lambda t, X: X['x']),
          "La lettre ne reste pas seule : multipliée par elle-même, elle donne son carré.", 'La lettre seule',
          tape=lambda t: t['p']),
        E('{{p}}+2', poly(lambda t, X: X['x'] + 2),
          "Tu as ajouté $2$ : une lettre multipliée par elle-même donne son carré.", 'Lettre plus 2',
          tape=lambda t: t['p'] + '+2'),
    ])]),
    1: ([{}], [(0, poly(lambda t, X: X['x'] ** 3), [
        E('3{{p}}', poly(lambda t, X: 3 * X['x']),
          "Tu as calculé le triple : le produit de trois facteurs égaux à la lettre est son cube.", 'Le triple',
          tape=lambda t: '3' + t['p']),
        E('{{p}}^2', poly(lambda t, X: X['x'] ** 2),
          "Tu as compté deux facteurs : il y en a trois, c'est le cube de la lettre.", 'Le carré',
          tape=lambda t: t['p'] + '^2'),
        E('{{p}}+3', poly(lambda t, X: X['x'] + 3),
          "Tu as ajouté $3$ : le produit de trois facteurs égaux à la lettre est son cube.", 'Lettre plus 3',
          tape=lambda t: t['p'] + '+3'),
    ])]),
}
SPEC_TIRAGES['7410800b'] = {0: [dict(p='y')], 1: [dict(p='y')]}
SPEC_KEYS['7410800b'] = {0: ['p'], 1: ['p']}

# ---------------------------------------------------------------------------------------------
# d4679e2d : développer p(q ± r) (r lettre), dans divers ordres
# ---------------------------------------------------------------------------------------------
T_D46 = tirages([lambda t: t['q'] != t['p']], p=R(2, 9), q=R(2, 9))
M_D46_SIGNE = "Tu as changé le signe du second produit : c'est le signe de la parenthèse."
M_D46_TOUT = ("Tu as tout multiplié ensemble : le facteur multiplie chaque terme, et le signe entre "
              "les deux produits reste.")


def lot_d46(lettre_first, sgn):
    """lettre_first : la lettre vient d'abord dans la parenthèse (v1, v3, v5, v7) ; sgn : + ou −."""
    o = '+' if sgn == 1 else '-'
    ao = '-' if sgn == 1 else '+'
    if lettre_first:
        juste = lambda t, X: t['p'] * (X['x'] + sgn * t['q'])
        g1, v1 = '{{p}}{{r}}' + o + '{{q}}', lambda t, X: t['p'] * X['x'] + sgn * t['q']
        t1 = lambda t: f"{t['p']}{t['r']}{o}{t['q']}"
        g2, v2 = '{{p}}{{r}}' + ao + '{{eval:p*q}}', lambda t, X: t['p'] * X['x'] - sgn * t['p'] * t['q']
        t2 = lambda t: f"{t['p']}{t['r']}{ao}{t['p'] * t['q']}"
    else:
        juste = lambda t, X: t['p'] * (t['q'] + sgn * X['x'])
        g1, v1 = '{{eval:p*q}}' + o + '{{r}}', lambda t, X: t['p'] * t['q'] + sgn * X['x']
        t1 = lambda t: f"{t['p'] * t['q']}{o}{t['r']}"
        g2, v2 = '{{eval:p*q}}' + ao + '{{p}}{{r}}', lambda t, X: t['p'] * t['q'] - sgn * t['p'] * X['x']
        t2 = lambda t: f"{t['p'] * t['q']}{ao}{t['p']}{t['r']}"
    return (T_D46, [(0, poly(juste), [
        E(g1, poly(v1), M_SECOND, 'Second terme non multiplié', tape=t1),
        E(g2, poly(v2), M_D46_SIGNE, 'Signe du second produit changé', tape=t2),
        E('{{eval:p*q}}{{r}}', poly(lambda t, X: t['p'] * t['q'] * X['x']), M_D46_TOUT, 'Tout multiplié',
          tape=lambda t: f"{t['p'] * t['q']}{t['r']}"),
    ])])


LOTS['d4679e2d'] = {0: lot_d46(False, 1), 1: lot_d46(True, 1), 2: lot_d46(False, 1), 3: lot_d46(True, 1),
                    4: lot_d46(False, -1), 5: lot_d46(True, -1), 6: lot_d46(False, -1), 7: lot_d46(True, -1)}
SPEC_TIRAGES['d4679e2d'] = {vi: [dict(p=7, q=4, r='b')] for vi in range(8)}
SPEC_KEYS['d4679e2d'] = {vi: ['p', 'q', 'r'] for vi in range(8)}

# ---------------------------------------------------------------------------------------------
# 2f556139 : k(x ± q) (v0, v1 ; k = K/10) ; (x + r) × p (v2), p(x − r) (v3 ; r = Q/10)
# ---------------------------------------------------------------------------------------------
T_2F5_K = tirages([lambda t: t['K'] not in (10, 20)], K=R(1, 25), q=R(2, 9))
T_2F5_Q = tirages([lambda t: t['Q'] not in (10, 20)], Q=R(1, 25), p=R(2, 9))
M_2F5_VIRG = "La virgule du second produit est mal placée : refais cette multiplication d'un décimal."
M_2F5_X = "Tu n'as pas multiplié $x$ : le facteur multiplie aussi $x$."
M_2F5_SIGNE = "Tu as changé le signe du second produit : c'est le signe de la parenthèse."


def lot_2f5(decimal_k, sgn):
    """decimal_k : facteur décimal k = K/10, nombre q entier (v0, v1) ; sinon facteur p entier, nombre
    décimal r = Q/10 (v2, v3)."""
    o = '+' if sgn == 1 else '-'
    if decimal_k:
        f = lambda t: Fr(t['K'], 10)          # facteur
        n = lambda t: Fr(t['q'])              # nombre de la parenthèse
        F, N, P = '{{k}}', '{{q}}', 'K*q'     # P : produit × 10
        prod10 = lambda t: t['K'] * t['q']
        tirs = T_2F5_K
    else:
        f = lambda t: Fr(t['p'])
        n = lambda t: Fr(t['Q'], 10)
        F, N, P = '{{p}}', '{{r}}', 'p*Q'
        prod10 = lambda t: t['p'] * t['Q']
        tirs = T_2F5_Q
    errs = [
        E(F + 'x' + o + N, poly(lambda t, X: f(t) * X['x'] + sgn * n(t)), M_SECOND, 'Second terme non multiplié',
          tape=lambda t: mono(f(t), 'x', True) + o + dec(n(t))),
        E(F + 'x' + o + '{{eval:' + P + '/100;d}}', poly(lambda t, X: f(t) * X['x'] + sgn * Fr(prod10(t), 100)),
          M_2F5_VIRG, 'Virgule du second produit mal placée',
          tape=lambda t: mono(f(t), 'x', True) + o + dec(Fr(prod10(t), 100))),
    ]
    if sgn == 1:
        errs.append(E('x+{{eval:' + P + '/10;d}}', poly(lambda t, X: X['x'] + Fr(prod10(t), 10)), M_2F5_X,
                      'x non multiplié', tape=lambda t: 'x+' + dec(Fr(prod10(t), 10))))
    else:
        errs.append(E(F + 'x+{{eval:' + P + '/10;d}}', poly(lambda t, X: f(t) * X['x'] + Fr(prod10(t), 10)),
                      M_2F5_SIGNE, 'Signe du second produit changé',
                      tape=lambda t: mono(f(t), 'x', True) + '+' + dec(Fr(prod10(t), 10))))
    return (tirs, [(0, poly(lambda t, X: f(t) * (X['x'] + sgn * n(t))), errs)])


LOTS['2f556139'] = {0: lot_2f5(True, 1), 1: lot_2f5(True, -1), 2: lot_2f5(False, 1), 3: lot_2f5(False, -1)}
SPEC_TIRAGES['2f556139'] = {0: [dict(K=15, k='1.5', q=6)], 1: [dict(K=15, k='1.5', q=6)],
                            2: [dict(Q=15, r='1.5', p=6)], 3: [dict(Q=15, r='1.5', p=6)]}
SPEC_KEYS['2f556139'] = {0: ['K', 'k', 'q'], 1: ['K', 'k', 'q'], 2: ['Q', 'p', 'r'], 3: ['Q', 'p', 'r']}

# ---------------------------------------------------------------------------------------------
# e66089e0 : un facteur commun de a × b ± a c (v0–v3, réponse a) ou de a c ± b c (v4, v5, réponse c)
# (b premier avec a : `!cd(a)`)
# ---------------------------------------------------------------------------------------------
T_E66 = tirages([lambda t: math.gcd(t['a'], t['b']) == 1], a=[2, 3, 5, 7], b=R(2, 9))
M_E66_AUTRE = "Ce facteur n'est que dans un des produits : le facteur commun apparaît dans les deux."
M_E66_TERME = "Tu as donné un terme entier : le facteur commun est un des facteurs de chaque produit."
M_E66_RESTE = ("Tu as donné ce qui reste dans la parenthèse : le facteur commun est le facteur présent "
               "dans les deux produits.")


def lot_e66(vi):
    if vi <= 3:
        juste = lambda t, X: t['a']
        sgn = 1 if vi <= 1 else -1
        b_first = vi in (0, 2)
        o = '+' if sgn == 1 else '-'
        if b_first:
            g3, v3 = '{{b}}' + o + '{{c}}', lambda t, X: t['b'] + sgn * X['x']
            t3 = lambda t: f"{t['b']}{o}{t['c']}"
        else:
            g3, v3 = '{{c}}' + o + '{{b}}', lambda t, X: X['x'] + sgn * t['b']
            t3 = lambda t: f"{t['c']}{o}{t['b']}"
        return (T_E66, [(0, poly(juste), [
            E('{{b}}', poly(lambda t, X: t['b']), M_E66_AUTRE, 'Autre facteur', tape=lambda t: str(t['b'])),
            E('{{eval:a*b}}', poly(lambda t, X: t['a'] * t['b']), M_E66_TERME, 'Terme entier',
              tape=lambda t: str(t['a'] * t['b'])),
            E(g3, poly(v3), M_E66_RESTE, 'Ce qui reste dans la parenthèse', tape=t3),
        ])])
    o = '+' if vi == 4 else '-'
    sgn = 1 if vi == 4 else -1
    return (T_E66, [(0, poly(lambda t, X: X['x']), [
        E('{{b}}', poly(lambda t, X: t['b']), M_E66_AUTRE, 'Autre facteur', tape=lambda t: str(t['b'])),
        E('{{a}}{{c}}', poly(lambda t, X: t['a'] * X['x']), M_E66_TERME, 'Terme entier',
          tape=lambda t: f"{t['a']}{t['c']}"),
        E('{{a}}' + o + '{{b}}', poly(lambda t, X: t['a'] + sgn * t['b']), M_E66_RESTE,
          'Ce qui reste dans la parenthèse', tape=lambda t: f"{t['a']}{o}{t['b']}"),
    ])])


LOTS['e66089e0'] = {vi: lot_e66(vi) for vi in range(6)}
SPEC_TIRAGES['e66089e0'] = {vi: [dict(a=5, b=9, c='z')] for vi in range(6)}
SPEC_KEYS['e66089e0'] = {vi: ['a', 'b', 'c'] for vi in range(6)}

# ---------------------------------------------------------------------------------------------
# 9231b54b : factoriser a × b ± a c (v0–v3) ou a c ± b c (v4, v5) ; b premier avec a
# ---------------------------------------------------------------------------------------------
T_923 = tirages([lambda t: math.gcd(t['a'], t['b']) == 1], a=R(2, 9), b=R(2, 9))


def lot_923(vi):
    a, b = lambda t: t['a'], lambda t: t['b']
    if vi <= 3:
        sgn = 1 if vi in (0, 1) else -1
        o = '+' if sgn == 1 else '-'
        ao = '-' if sgn == 1 else '+'
        if vi in (0, 2):   # a(b ± c)
            juste = lambda t, X: t['a'] * (t['b'] + sgn * X['x'])
            g1, v1 = ('{{a}}({{eval:a*b}}' + o + '{{a}}{{c}})',
                      lambda t, X: t['a'] * (t['a'] * t['b'] + sgn * t['a'] * X['x']))
            t1 = lambda t: f"{t['a']}({t['a'] * t['b']}{o}{t['a']}{t['c']})"
            g2, v2 = ('{{a}}({{eval:a*b}}' + o + '{{c}})', lambda t, X: t['a'] * (t['a'] * t['b'] + sgn * X['x']))
            t2 = lambda t: f"{t['a']}({t['a'] * t['b']}{o}{t['c']})"
            if sgn == 1:
                g3, v3 = ('{{b}}({{a}}+{{a}}{{c}})', lambda t, X: t['b'] * (t['a'] + t['a'] * X['x']))
                t3 = lambda t: f"{t['b']}({t['a']}+{t['a']}{t['c']})"
            else:
                g3, v3 = ('{{a}}({{b}}+{{c}})', lambda t, X: t['a'] * (t['b'] + X['x']))
                t3 = lambda t: f"{t['a']}({t['b']}+{t['c']})"
        else:              # a(c ± b)
            juste = lambda t, X: t['a'] * (X['x'] + sgn * t['b'])
            g1, v1 = ('{{a}}({{a}}{{c}}' + o + '{{eval:a*b}})',
                      lambda t, X: t['a'] * (t['a'] * X['x'] + sgn * t['a'] * t['b']))
            t1 = lambda t: f"{t['a']}({t['a']}{t['c']}{o}{t['a'] * t['b']})"
            g2, v2 = ('{{a}}({{c}}' + o + '{{eval:a*b}})', lambda t, X: t['a'] * (X['x'] + sgn * t['a'] * t['b']))
            t2 = lambda t: f"{t['a']}({t['c']}{o}{t['a'] * t['b']})"
            if sgn == 1:
                g3, v3 = ('{{b}}({{a}}{{c}}+{{a}})', lambda t, X: t['b'] * (t['a'] * X['x'] + t['a']))
                t3 = lambda t: f"{t['b']}({t['a']}{t['c']}+{t['a']})"
            else:
                g3, v3 = ('{{a}}({{c}}+{{b}})', lambda t, X: t['a'] * (X['x'] + t['b']))
                t3 = lambda t: f"{t['a']}({t['c']}+{t['b']})"
    else:                  # (a ± b)c
        sgn = 1 if vi == 4 else -1
        o = '+' if sgn == 1 else '-'
        juste = lambda t, X: (t['a'] + sgn * t['b']) * X['x']
        g1, v1 = ('({{a}}{{c}}' + o + '{{b}}{{c}}){{c}}', lambda t, X: (t['a'] + sgn * t['b']) * X['x'] ** 2)
        t1 = lambda t: f"({t['a']}{t['c']}{o}{t['b']}{t['c']}){t['c']}"
        g2, v2 = ('({{a}}{{c}}' + o + '{{b}}){{c}}', lambda t, X: (t['a'] * X['x'] + sgn * t['b']) * X['x'])
        t2 = lambda t: f"({t['a']}{t['c']}{o}{t['b']}){t['c']}"
        if sgn == 1:
            g3, v3 = ('{{a}}({{c}}+{{b}}{{c}})', lambda t, X: t['a'] * (X['x'] + t['b'] * X['x']))
            t3 = lambda t: f"{t['a']}({t['c']}+{t['b']}{t['c']})"
        else:
            g3, v3 = ('({{a}}+{{b}}){{c}}', lambda t, X: (t['a'] + t['b']) * X['x'])
            t3 = lambda t: f"({t['a']}+{t['b']}){t['c']}"
    l3 = 'Facteur non commun' if sgn == 1 else 'Signe changé'
    m3 = M_NON_COMMUN if sgn == 1 else M_SIGNE_PAR
    return (T_923, [(0, poly(juste), [
        E(g1, poly(v1), M_GARDE, 'Facteur gardé dans la parenthèse', tape=t1),
        E(g2, poly(v2), M_UN_DIVISE, 'Un terme non divisé', tape=t2),
        E(g3, poly(v3), m3, l3, tape=t3),
    ])])


LOTS['9231b54b'] = {vi: lot_923(vi) for vi in range(6)}
SPEC_TIRAGES['9231b54b'] = {vi: [dict(a=7, b=9, c='z')] for vi in range(6)}
SPEC_KEYS['9231b54b'] = {vi: ['a', 'b', 'c'] for vi in range(6)}

# ---------------------------------------------------------------------------------------------
# 1e68327e : a x ± b x = (a ± b) x, case 3 (indice 2) seule
# ---------------------------------------------------------------------------------------------
T_1E6_0 = tirages([lambda t: t['a'] != t['b']], a=R(2, 9), b=R(2, 9))
_DEC = [v for v in R(11, 49) if v % 10 != 0]
T_1E6_1 = tirages([lambda t: t['A'] != t['B']], A=_DEC, B=_DEC)
T_1E6_4 = tirages([lambda t: t['A'] > t['B']], A=_DEC, B=_DEC)
T_1E6_A = tirages(A=_DEC)
M_1E6_PROD_P = "Tu as multiplié les nombres : dans la parenthèse, on les additionne."
M_1E6_PROD_M = "Tu as multiplié les nombres : dans la parenthèse, on les soustrait."
M_1E6_MOINS = "Tu as soustrait : la parenthèse contient une somme."
M_1E6_PLUS = "Tu as additionné : la parenthèse contient une différence."
M_1E6_RANGS = ("Tu as placé la virgule comme pour un produit : pour additionner ou soustraire des décimaux, "
               "on aligne les virgules.")
M_1E6_UN_P = "Tu as oublié le $1$ : $x$, c'est $1x$, il faut l'ajouter."
M_1E6_UN_M = "Tu as oublié le $1$ : $x$, c'est $1x$, il faut le soustraire."
M_1E6_DIXIEMES = "Tu as compté le $1$ en dixièmes : c'est une unité, aligne-le sous les unités."
A10 = lambda t: Fr(t['A'], 10)
B10 = lambda t: Fr(t['B'], 10)
cst = lambda f: poly(lambda t, X: f(t))
LOTS['1e68327e'] = {
    0: (T_1E6_0, [(2, cst(lambda t: t['a'] + t['b']), [
        E('{{eval:a*b}}', cst(lambda t: t['a'] * t['b']), M_1E6_PROD_P, 'Nombres multipliés',
          tape=lambda t: str(t['a'] * t['b'])),
        E('{{eval:a-b}}', cst(lambda t: t['a'] - t['b']), M_1E6_MOINS, 'Différence au lieu de la somme',
          tape=lambda t: str(t['a'] - t['b'])),
    ])]),
    1: (T_1E6_1, [(2, cst(lambda t: A10(t) + B10(t)), [
        E('{{eval:A*B/100;d}}', cst(lambda t: A10(t) * B10(t)), M_1E6_PROD_P, 'Nombres multipliés',
          garde='A*B!=10*(A+B)', repli=1, tape=lambda t: dec(A10(t) * B10(t))),
        E('{{eval:(A-B)/10;d}}', cst(lambda t: A10(t) - B10(t)), M_1E6_MOINS, 'Différence au lieu de la somme',
          tape=lambda t: dec(A10(t) - B10(t))),
        E('{{eval:(A+B)/100;d}}', cst(lambda t: Fr(t['A'] + t['B'], 100)), M_1E6_RANGS, 'Virgule mal placée',
          garde='9*A!=11*B', repli=0, tape=lambda t: dec(Fr(t['A'] + t['B'], 100))),
    ])]),
    2: (T_1E6_A, [(2, cst(lambda t: A10(t) + 1), [
        E('{{a}}', cst(A10), M_1E6_UN_P, 'Le 1 oublié', tape=lambda t: dec(A10(t))),
        E('{{eval:(A-10)/10;d}}', cst(lambda t: A10(t) - 1), M_1E6_MOINS, 'Différence au lieu de la somme',
          tape=lambda t: dec(A10(t) - 1)),
        E('{{eval:(A+1)/10;d}}', cst(lambda t: Fr(t['A'] + 1, 10)), M_1E6_DIXIEMES, 'Virgule mal placée',
          tape=lambda t: dec(Fr(t['A'] + 1, 10))),
    ])]),
    4: (T_1E6_4, [(2, cst(lambda t: A10(t) - B10(t)), [
        E('{{eval:A*B/100;d}}', cst(lambda t: A10(t) * B10(t)), M_1E6_PROD_M, 'Nombres multipliés',
          tape=lambda t: dec(A10(t) * B10(t))),
        E('{{eval:(A+B)/10;d}}', cst(lambda t: A10(t) + B10(t)), M_1E6_PLUS, 'Somme au lieu de la différence',
          garde='A*B!=10*(A+B)', repli=2, tape=lambda t: dec(A10(t) + B10(t))),
        E('{{eval:(A-B)/100;d}}', cst(lambda t: Fr(t['A'] - t['B'], 100)), M_1E6_RANGS, 'Virgule mal placée',
          tape=lambda t: dec(Fr(t['A'] - t['B'], 100))),
    ])]),
    5: (T_1E6_A, [(2, cst(lambda t: A10(t) - 1), [
        E('{{a}}', cst(A10), M_1E6_UN_M, 'Le 1 oublié', tape=lambda t: dec(A10(t))),
        E('{{eval:(A+10)/10;d}}', cst(lambda t: A10(t) + 1), M_1E6_PLUS, 'Somme au lieu de la différence',
          tape=lambda t: dec(A10(t) + 1)),
        E('{{eval:(A-1)/10;d}}', cst(lambda t: Fr(t['A'] - 1, 10)), M_1E6_DIXIEMES, 'Virgule mal placée',
          tape=lambda t: dec(Fr(t['A'] - 1, 10))),
    ])]),
}
# v3 : 1 + a, mêmes erreurs que v2 (somme commutative)
LOTS['1e68327e'][3] = LOTS['1e68327e'][2]
SPEC_TIRAGES['1e68327e'] = {0: [dict(a=4, b=7)], 1: [dict(A=27, B=16, a='2.7', b='1.6')],
                            2: [dict(A=27, a='2.7')], 3: [dict(A=27, a='2.7')],
                            4: [dict(A=37, B=14, a='3.7', b='1.4')], 5: [dict(A=27, a='2.7')]}
SPEC_KEYS['1e68327e'] = {0: ['a', 'b'], 1: ['A', 'B', 'a', 'b'], 2: ['A', 'a'], 3: ['A', 'a'],
                         4: ['A', 'B', 'a', 'b'], 5: ['A', 'a']}
# Réponses justes des cases 1 et 2 dans les specs (seule la case 3 est fausse)
_ab = lambda t: [str(t['a']).replace('.', '{,}'), str(t['b']).replace('.', '{,}')]
_a1 = lambda t: [str(t['a']).replace('.', '{,}'), '1']
_1a = lambda t: ['1', str(t['a']).replace('.', '{,}')]
SPEC_AUTRES['1e68327e'] = {0: _ab, 1: _ab, 2: _a1, 3: _1a, 4: _ab, 5: _a1}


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
    r = errs[e['repli']]
    assert r['garde'] is None or garde_ok(r['garde'], t), 'repli gardé lui aussi'
    return r['val'](t), True


def verifier(strict=True):
    soucis = 0
    n = 0
    for tid, lot in LOTS.items():
        for vi, (tirs, cases) in lot.items():
            for ci, juste, errs in cases:
                for t in tirs:
                    j = juste(t)
                    vus = []
                    for k in range(len(errs)):
                        v, repli = resolue(errs, k, t)
                        if v == j or (not repli and v in vus):
                            soucis += 1
                            if not strict or soucis < 20:
                                print('SOUCI', tid, 'v%d' % vi, 'case', ci, errs[k]['label'], t)
                        if not repli:
                            vus.append(v)
                n += len(tirs)
            print(f'  {tid} v{vi} : {len(tirs)} tirages')
    if strict:
        assert soucis == 0, soucis
    print('soucis :', soucis, '— tirages vérifiés :', n)


def construire(errs, k):
    e = errs[k]
    if not e['garde']:
        return e['answer'], e['msg']
    r = errs[e['repli']]
    return ('{{if:' + e['garde'] + '|' + e['answer'] + '|' + r['answer'] + '}}',
            '{{if:' + e['garde'] + '|' + e['msg'] + '|' + r['msg'] + '}}')


def resoudre(msg, t):
    """Message tel que le juge l'affiche : variables remplacées, et dans `$…$` un nombre collé à une
    lettre séparé par une espace (`$1x$` → `$1 x$`), comme le réécrit le juge."""
    for k, v in t.items():
        msg = msg.replace('{{' + k + '}}', str(v))
    assert '{{' not in msg, msg
    parts = msg.split('$')
    for i in range(1, len(parts), 2):
        parts[i] = re.sub(r'(\d)([a-zA-Z])', r'\1 \2', parts[i])
    return '$'.join(parts)


def spec_var(v):
    if isinstance(v, str) and v.isalpha():
        return f'{v}|{v}'
    return str(v)


def main():
    verifier()
    os.makedirs(SORTIE, exist_ok=True)
    total = {}
    for tid, lot in LOTS.items():
        d = json.load(open(os.path.join(SOURCE, tid + '.json'), encoding='utf-8'))
        d2 = copy.deepcopy(d)
        total[tid] = 0
        for vi in sorted(lot):
            tirs, cases = lot[vi]
            n_cases = len(d2['variations'][vi]['blanks'])
            for t in SPEC_TIRAGES[tid][vi]:
                assert any(all(x.get(k) == v for k, v in t.items() if not isinstance(v, str)) for x in tirs), \
                    (tid, vi, t)
            for ci, juste, errs in cases:
                blank = d2['variations'][vi]['blanks'][ci]
                assert not blank.get('expectedErrors'), (tid, vi, ci)
                blank['expectedErrors'] = []
                for k in range(len(errs)):
                    ans, msg = construire(errs, k)
                    assert len(ans) <= 500 and len(msg) <= 500, (ans, msg)
                    assert '$i$' not in msg and '$e$' not in msg and '||' not in ans + msg
                    assert '\u00a0' not in ans + msg
                    blank['expectedErrors'].append({'label': errs[k]['label'], 'answer': ans, 'message': msg})
                for k, e in enumerate(errs):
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
                    if n_cases > 1:
                        answers = SPEC_AUTRES[tid][vi](t) + [None] * (n_cases - 2)
                        assert ci == 2 and len(answers) == 3
                    else:
                        answers = [None]
                    answers[ci] = e['tape'](t)
                    d2['testSpecs'].append({
                        'description': f"Erreur prévue : v{vi}, " + e['label'][0].lower() + e['label'][1:]
                        + (f' (case {ci + 1})' if n_cases > 1 else ''),
                        'variationIndex': vi,
                        'variables': {k2: spec_var(t[k2]) for k2 in SPEC_KEYS[tid][vi]},
                        'answers': answers,
                        'expected': {'status': 'incorrect', 'expectedErrorMessage': resoudre(e['msg'], t)}})
                    total[tid] += 1
        with open(os.path.join(SORTIE, tid + '.json'), 'w', encoding='utf-8') as f:
            json.dump(d2, f, ensure_ascii=False, indent='\t')
            f.write('\n')
    for tid, n in total.items():
        print(f'  {tid} : {n} specs ajoutées')
    print(len(LOTS), 'modèles écrits dans', SORTIE)


if __name__ == '__main__':
    if '--soucis' in sys.argv:
        verifier(strict=False)
    else:
        main()
