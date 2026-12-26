"""Ajoute les erreurs prévues (et leurs specs) aux 7 modèles publiés repris dans les séries du chapitre
« Programmes de calcul » de 4e : edcc194a v2, bd2aa548 v3, 15dd2a0f v0 v1 v3, cb545bd7 v2, 20cb9b55 v0 v1
(4e) ; 2cc9db57 v0 à v3, 5e4f9ecf v0 à v2 (5e, Préparation). Chantier series-4e-programmes, phase 0 du lot
validée par David le 2026-12-19 (« oui », 5e comprise).

Source : l'instantané de prod `scripts/questions/4e-series-programmes-publies/` ; sortie :
`scripts/questions/4e-series-programmes-erreurs/`, lot `programmes-erreurs-4` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases ciblées et les `testSpecs` (une spec `incorrect` par erreur
prévue, avec son message). Ni énoncés, ni variables, ni réponses, ni corrections, ni specs existantes.

Le juge compare la VALEUR (un nombre, ou une expression en x). Une erreur qui tombe, sur un tirage, sur la
bonne réponse ou sur une erreur précédente de la case porte une garde `{{if:garde|erreur|repli}}` : sur ces
tirages, elle reprend une autre erreur de la case (« doublon inerte »). `verifier()` parcourt TOUS les
tirages ; une expression en x est comparée par ses valeurs en trois x.

Usage : python3 docs/wip/questions/series-4e-programmes-erreurs.py [--soucis]
"""
import copy
import json
import os
import sys
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/4e-series-programmes-publies'
SORTIE = 'scripts/questions/4e-series-programmes-erreurs'

XS = [Fr(3, 7), Fr(19, 11), Fr(-5, 3)]  # pour comparer deux expressions en x


def poly(f):
    """f(t, x) → valeurs en trois x (une expression en x)."""
    return lambda t: tuple(f(t, x) for x in XS)


def num(f):
    return lambda t: f(t)


def tirages(**dom):
    out = [{}]
    for k, vals in dom.items():
        out = [{**t, k: v} for t in out for v in vals]
    return out


R = lambda a, b: list(range(a, b + 1))


# Une erreur : (réponse (gabarit), valeur(t), message, nom court, garde (gabarit, ou None), repli (indice))
def E(answer, val, msg, label, garde=None, repli=None, tape=None):
    return {'answer': answer, 'val': val, 'msg': msg, 'label': label, 'garde': garde, 'repli': repli,
            'tape': tape}


# Chaque case : (indice de case, valeur juste(t), [erreurs], écriture tapée de chaque erreur pour la spec(t))
LOTS = {}
SPEC_VARS = {}

# ---------------------------------------------------------------------------------------------
# edcc194a v2 : × 4, − a, × 3 appliqué à (2m + 1)/2. Juste : 3(4m + 2 − a).
# ---------------------------------------------------------------------------------------------
T_EDC = [t for t in tirages(m=R(1, 5), a=R(1, 9))]
LOTS['edcc194a'] = {2: (T_EDC, [(0, num(lambda t: 3 * (4 * t['m'] + 2 - t['a'])), [
    E('{{eval:3*(4*m+2)-a}}', num(lambda t: 3 * (4 * t['m'] + 2) - t['a']),
      "La dernière étape porte sur tout le résultat : soustrais d'abord, puis multiplie le tout par 3.",
      'Dernière multiplication sur un seul terme', tape=lambda t: str(3 * (4 * t['m'] + 2) - t['a'])),
    E('{{eval:4*m+2-a}}', num(lambda t: 4 * t['m'] + 2 - t['a']),
      "Tu t'es arrêté avant la fin : il reste à multiplier le résultat par 3.",
      'Dernière étape oubliée', garde='a!=4*m+2', repli=0, tape=lambda t: str(4 * t['m'] + 2 - t['a'])),
    E('{{eval:3*(4*m+2+a)}}', num(lambda t: 3 * (4 * t['m'] + 2 + t['a'])),
      "La deuxième étape demande de soustraire, pas d'ajouter.",
      'Soustraction changée en addition', tape=lambda t: str(3 * (4 * t['m'] + 2 + t['a']))),
])])}
SPEC_VARS['edcc194a'] = {2: {'m': 2, 'a': 3}}

# ---------------------------------------------------------------------------------------------
# bd2aa548 v3 : on divise par a, puis on soustrait b ; on trouve r = t − b. Juste : s = a t.
# ---------------------------------------------------------------------------------------------
T_BD2 = [t for t in tirages(t=R(-9, 9), a=R(2, 6), b=R(1, 12)) if t['t'] != 0]
for t in T_BD2:
    t['r'] = t['t'] - t['b']
LOTS['bd2aa548'] = {3: (T_BD2, [(0, num(lambda t: Fr(t['a'] * t['t'])), [
    E('{{eval:r*a+b}}', num(lambda t: Fr(t['r'] * t['a'] + t['b'])),
      "Pour remonter, on défait les étapes dans l'ordre inverse : d'abord la soustraction, puis la division.",
      "Étapes défaites dans l'ordre", tape=lambda t: str(t['r'] * t['a'] + t['b'])),
    E('{{eval:(r-b)*a}}', num(lambda t: Fr((t['r'] - t['b']) * t['a'])),
      "Pour défaire « soustraire », on ajoute : le contraire d'une soustraction est une addition.",
      'Soustraction non défaite', garde='(r-b)*a!=r*a+b', repli=0, tape=lambda t: str((t['r'] - t['b']) * t['a'])),
    E('{{eval:(r+b)/a}}', num(lambda t: Fr(t['r'] + t['b'], t['a'])),
      "Pour défaire « diviser par », on multiplie : Léa a divisé, il faut donc multiplier.",
      'Division non défaite', garde='((r+b)/a-(r*a+b))*((r+b)/a-(r-b)*a)!=0', repli=0,
      tape=lambda t: frac_tape(Fr(t['r'] + t['b'], t['a']))),
])])}
SPEC_VARS['bd2aa548'] = {3: {'a': 4, 'b': 3, 't': 2, 'r': -1}}


def frac_tape(q):
    if q.denominator == 1:
        return str(q.numerator)
    s = '-' if q < 0 else ''
    return s + '\\frac{' + str(abs(q.numerator)) + '}{' + str(q.denominator) + '}'


# ---------------------------------------------------------------------------------------------
# 15dd2a0f : × a, + b, × c (v0, v1) ; + a, × b, − x (v3)
# ---------------------------------------------------------------------------------------------
T_15 = tirages(a=R(2, 6), b=R(1, 9), c=R(2, 6))
T_15_3 = tirages(a=R(1, 9), b=R(3, 6))
LOTS['15dd2a0f'] = {
    0: (T_15, [(0, poly(lambda t, x: t['c'] * (t['a'] * x + t['b'])), [
        E('{{a}}x+{{b}}\\times{{c}}', poly(lambda t, x: t['a'] * x + t['b'] * t['c']),
          "Il manque des parenthèses : la multiplication par {{c}} porte sur tout le résultat, pas seulement sur {{b}}.",
          'Parenthèses oubliées', tape=lambda t: f"{t['a']}x+{t['b']}\\times{t['c']}"),
        E('{{eval:a*c}}x+{{b}}', poly(lambda t, x: t['a'] * t['c'] * x + t['b']),
          "La dernière étape multiplie tout le résultat : {{b}} aussi est multiplié par {{c}}.",
          'Un seul terme multiplié', tape=lambda t: f"{t['a'] * t['c']}x+{t['b']}"),
        E('{{c}}\\times{{a}}(x+{{b}})', poly(lambda t, x: t['c'] * t['a'] * (x + t['b'])),
          "Respecte l'ordre des étapes : on multiplie x par {{a}} d'abord, puis on ajoute {{b}}.",
          'Étapes dans le désordre', tape=lambda t: f"{t['c']}\\times{t['a']}(x+{t['b']})"),
    ])]),
    1: (T_15, [(0, poly(lambda t, x: t['c'] * (t['a'] * x + t['b'])), [
        E('{{eval:a*c}}x+{{b}}', poly(lambda t, x: t['a'] * t['c'] * x + t['b']),
          "En développant, multiplie aussi {{b}} par {{c}}.",
          'Un seul terme multiplié', tape=lambda t: f"{t['a'] * t['c']}x+{t['b']}"),
        E('{{a}}x+{{eval:b*c}}', poly(lambda t, x: t['a'] * x + t['b'] * t['c']),
          "La multiplication par {{c}} porte sur tout le résultat : {{a}}x aussi est multiplié par {{c}}.",
          'Parenthèses oubliées', tape=lambda t: f"{t['a']}x+{t['b'] * t['c']}"),
        E('{{a}}x+{{b}}', poly(lambda t, x: t['a'] * x + t['b']),
          "Tu as oublié la dernière étape : multiplier le résultat par {{c}}.",
          'Dernière étape oubliée', tape=lambda t: f"{t['a']}x+{t['b']}"),
    ])]),
    3: (T_15_3, [(0, poly(lambda t, x: t['b'] * (x + t['a']) - x), [
        E('{{b}}x+{{eval:a*b}}', poly(lambda t, x: t['b'] * x + t['a'] * t['b']),
          "Tu as oublié la dernière étape : soustraire le nombre choisi, x.",
          'Dernière étape oubliée', tape=lambda t: f"{t['b']}x+{t['a'] * t['b']}"),
        E('{{eval:b-1}}x+{{a}}', poly(lambda t, x: (t['b'] - 1) * x + t['a']),
          "La multiplication par {{b}} porte sur tout le résultat : {{a}} aussi est multiplié par {{b}}.",
          'Parenthèses oubliées', tape=lambda t: f"{t['b'] - 1}x+{t['a']}"),
        E('{{b}}x+{{eval:a*b-1}}', poly(lambda t, x: t['b'] * x + t['a'] * t['b'] - 1),
          "La dernière étape soustrait le nombre choisi, x, et non 1.",
          '1 soustrait au lieu de x', tape=lambda t: f"{t['b']}x+{t['a'] * t['b'] - 1}"),
    ])]),
}
SPEC_VARS['15dd2a0f'] = {0: {'a': 2, 'b': 5, 'c': 3}, 1: {'a': 2, 'b': 5, 'c': 3}, 3: {'a': 2, 'b': 4}}

# ---------------------------------------------------------------------------------------------
# cb545bd7 v2 : périmètre d'un rectangle x × (x + a). Juste : 4x + 2a.
# ---------------------------------------------------------------------------------------------
LOTS['cb545bd7'] = {2: (tirages(a=R(2, 9)), [(0, poly(lambda t, x: 4 * x + 2 * t['a']), [
    E('2x+{{a}}', poly(lambda t, x: 2 * x + t['a']),
      "Tu as ajouté une largeur et une longueur : le périmètre fait le tour, il compte deux largeurs et deux longueurs.",
      'Demi-périmètre', tape=lambda t: f"2x+{t['a']}"),
    E('x(x+{{a}})', poly(lambda t, x: x * (x + t['a'])),
      "Tu as calculé l'aire (largeur × longueur) : le périmètre est la longueur du tour.",
      'Aire au lieu du périmètre', tape=lambda t: f"x(x+{t['a']})"),
    E('4x+{{a}}', poly(lambda t, x: 4 * x + t['a']),
      "Les deux longueurs ont chacune {{a}} cm de plus que la largeur : {{a}} compte deux fois.",
      'Écart compté une seule fois', tape=lambda t: f"4x+{t['a']}"),
])])}
SPEC_VARS['cb545bd7'] = {2: {'a': 3}}

# ---------------------------------------------------------------------------------------------
# 20cb9b55 v0 : score = s0 + k a ; v1 : x = a × 2^k
# ---------------------------------------------------------------------------------------------
LOTS['20cb9b55'] = {
    0: (tirages(s0=R(1, 10), k=R(3, 8), a=R(2, 9)), [(0, num(lambda t: t['s0'] + t['k'] * t['a']), [
        E('{{eval:k*a}}', num(lambda t: t['k'] * t['a']),
          "La variable score ne part pas de 0 : elle vaut {{s0}} au départ.",
          'Valeur de départ oubliée', tape=lambda t: str(t['k'] * t['a'])),
        E('{{eval:s0+(k-1)*a}}', num(lambda t: t['s0'] + (t['k'] - 1) * t['a']),
          "La boucle tourne {{k}} fois : on ajoute {{a}} à score {{k}} fois.",
          'Un tour de moins', garde='a!=s0', repli=2, tape=lambda t: str(t['s0'] + (t['k'] - 1) * t['a'])),
        E('{{eval:s0+(k+1)*a}}', num(lambda t: t['s0'] + (t['k'] + 1) * t['a']),
          "La boucle tourne {{k}} fois, pas une de plus : on ajoute {{a}} à score {{k}} fois.",
          'Un tour de plus', tape=lambda t: str(t['s0'] + (t['k'] + 1) * t['a'])),
    ])]),
    1: (tirages(a=R(1, 5), k=R(2, 4)), [(0, num(lambda t: t['a'] * 2 ** t['k']), [
        E('{{eval:a*2^(k-1)}}', num(lambda t: t['a'] * 2 ** (t['k'] - 1)),
          "La boucle tourne {{k}} fois : x est doublé {{k}} fois.",
          'Un doublement de moins', tape=lambda t: str(t['a'] * 2 ** (t['k'] - 1))),
        E('{{eval:a*2^(k+1)}}', num(lambda t: t['a'] * 2 ** (t['k'] + 1)),
          "La boucle tourne {{k}} fois, pas une de plus : x est doublé {{k}} fois.",
          'Un doublement de plus', tape=lambda t: str(t['a'] * 2 ** (t['k'] + 1))),
        E('{{eval:a+2*k}}', num(lambda t: t['a'] + 2 * t['k']),
          "L'instruction multiplie x par 2 à chaque tour : elle n'ajoute pas 2.",
          '2 ajouté au lieu de multiplier', garde='a+2*k!=a*2^(k-1)', repli=1, tape=lambda t: str(t['a'] + 2 * t['k'])),
    ])]),
}
SPEC_VARS['20cb9b55'] = {0: {'s0': 5, 'k': 4, 'a': 3}, 1: {'a': 3, 'k': 3}}

# ---------------------------------------------------------------------------------------------
# 2cc9db57 (5e) : formules p = kn ; p = a + bn ; d = vt ; m = gn
# ---------------------------------------------------------------------------------------------
LOTS['2cc9db57'] = {
    0: (tirages(k=R(2, 9)), [(0, poly(lambda t, x: t['k'] * x), [
        E('{{k}}+n', poly(lambda t, x: t['k'] + x),
          "Chaque cahier coûte {{k}} € : pour n cahiers, on multiplie {{k}} par n.", 'Addition au lieu de produit',
          tape=lambda t: f"{t['k']}+n"),
        E('n', poly(lambda t, x: x), "n est le nombre de cahiers, pas le prix : multiplie-le par le prix d'un cahier.",
          'Prix d\'un cahier oublié', tape=lambda t: 'n'),
        E('{{k}}', poly(lambda t, x: Fr(t['k'])), "{{k}} € est le prix d'un seul cahier : le prix dépend de n.",
          'Prix d\'un seul cahier', tape=lambda t: str(t['k'])),
    ])]),
    1: ([t for t in tirages(a=R(3, 10), b=R(2, 5)) if t['a'] != t['b']], [(0, poly(lambda t, x: t['a'] + t['b'] * x), [
        E('{{eval:a+b}}n', poly(lambda t, x: (t['a'] + t['b']) * x),
          "L'inscription se paie une seule fois : elle n'est pas multipliée par le nombre de films.",
          'Inscription multipliée', tape=lambda t: f"{t['a'] + t['b']}n"),
        E('{{a}}n+{{b}}', poly(lambda t, x: t['a'] * x + t['b']),
          "C'est le prix d'un film, {{b}} €, qui est multiplié par n ; l'inscription, {{a}} €, s'ajoute une fois.",
          'Prix inversés', tape=lambda t: f"{t['a']}n+{t['b']}"),
        E('{{b}}n', poly(lambda t, x: t['b'] * x),
          "Il manque l'inscription, payée une fois en plus des films.", 'Inscription oubliée',
          tape=lambda t: f"{t['b']}n"),
    ])]),
    2: (tirages(v=[50, 60, 70, 80, 90, 110, 130]), [(0, poly(lambda t, x: t['v'] * x), [
        E('{{v}}+t', poly(lambda t, x: t['v'] + x),
          "À {{v}} km/h, on parcourt {{v}} km en une heure : en t heures, on multiplie {{v}} par t.",
          'Addition au lieu de produit', tape=lambda t: f"{t['v']}+t"),
        E('\\frac{t}{ {{v}} }', poly(lambda t, x: x / t['v']),
          "Plus on roule longtemps, plus la distance est grande : on multiplie la vitesse par la durée.",
          'Division au lieu de produit', tape=lambda t: f"\\frac{{t}}{{{t['v']}}}"),
        E('t', poly(lambda t, x: x), "t est la durée : multiplie-la par la vitesse pour avoir la distance.",
          'Vitesse oubliée', tape=lambda t: 't'),
    ])]),
    3: (tirages(g=[40, 50, 60, 75, 80, 100]), [(0, poly(lambda t, x: t['g'] * x), [
        E('{{g}}+n', poly(lambda t, x: t['g'] + x),
          "Il faut {{g}} g pour chaque personne : pour n personnes, on multiplie {{g}} par n.",
          'Addition au lieu de produit', tape=lambda t: f"{t['g']}+n"),
        E('\\frac{ {{g}} }{n}', poly(lambda t, x: t['g'] / x),
          "Plus il y a de personnes, plus il faut de farine : on multiplie, on ne divise pas.",
          'Division au lieu de produit', tape=lambda t: f"\\frac{{{t['g']}}}{{n}}"),
        E('n', poly(lambda t, x: x), "n est le nombre de personnes : multiplie-le par la masse pour une personne.",
          'Masse par personne oubliée', tape=lambda t: 'n'),
    ])]),
}
SPEC_VARS['2cc9db57'] = {0: {'k': 3}, 1: {'a': 4, 'b': 2}, 2: {'v': 60}, 3: {'g': 50}}

# ---------------------------------------------------------------------------------------------
# 5e4f9ecf (5e) : tableaux de valeurs, quatre cases par variation
# ---------------------------------------------------------------------------------------------
M_C2 = "Le carré de c, c'est c × c, pas c × 2."
M_C4 = "Tu as calculé le périmètre du carré (4 × c) : l'aire est c × c."
M_C1 = "Tu as recopié le côté : l'aire est c × c."


def cases_carre(nom):
    """Case d'aire c × c, c = la variable `nom` (ou 1 pour la case fixe)."""
    c = (lambda t: 1) if nom is None else (lambda t: t[nom])
    s = '1' if nom is None else '{{' + nom + '}}'
    ev = '1' if nom is None else nom
    errs = [E('{{eval:2*' + ev + '}}', num(lambda t: 2 * c(t)), M_C2, 'c × 2 au lieu de c × c',
              garde=None if nom is None else ev + '!=2', repli=1, tape=lambda t: str(2 * c(t))),
            E('{{eval:4*' + ev + '}}', num(lambda t: 4 * c(t)), M_C4, 'Périmètre au lieu de l\'aire',
              garde=None if nom is None else ev + '!=4', repli=0, tape=lambda t: str(4 * c(t)))]
    if nom is not None:
        errs.append(E(s, num(c), M_C1, 'Côté recopié', tape=lambda t: str(c(t))))
    return errs


def cases_freinage(nom):
    w = lambda t: t[nom]
    return [E('{{eval:100*' + nom + '*' + nom + '}}', num(lambda t: 100 * w(t) ** 2),
              "Tu as oublié de diviser par 100 : d = v × v ÷ 100.", 'Division par 100 oubliée',
              tape=lambda t: str(100 * w(t) ** 2)),
            E('{{eval:10*' + nom + '*' + nom + '}}', num(lambda t: 10 * w(t) ** 2),
              "On divise v × v par 100, pas par 10.", 'Divisé par 10 au lieu de 100',
              tape=lambda t: str(10 * w(t) ** 2)),
            E('{{eval:2*' + nom + '/10}}', num(lambda t: Fr(2 * w(t), 10)),
              "v × v, c'est v multiplié par lui-même, pas v × 2.", 'v × 2 au lieu de v × v',
              tape=lambda t: frac_dec(Fr(2 * w(t), 10)))]


def frac_dec(q):
    if q.denominator == 1:
        return str(q.numerator)
    return str(float(q)).replace('.', ',')


def cases_perimetre(nom):
    L = lambda t: t[nom]
    return [E('{{eval:2*' + nom + '+3}}', num(lambda t: 2 * L(t) + 3),
              "Il manque des parenthèses : on multiplie par 2 toute la somme L + 3.", 'Parenthèses oubliées',
              tape=lambda t: str(2 * L(t) + 3)),
            E('{{eval:' + nom + '+3}}', num(lambda t: L(t) + 3),
              "Tu as oublié de multiplier par 2 : le périmètre compte deux longueurs et deux largeurs.",
              'Multiplication par 2 oubliée', tape=lambda t: str(L(t) + 3)),
            E('{{eval:6*' + nom + '}}', num(lambda t: 6 * L(t)),
              "La formule ajoute 3 à L, elle ne multiplie pas L par 3.", 'Produit au lieu de somme',
              tape=lambda t: str(6 * L(t)))]


LOTS['5e4f9ecf'] = {
    0: (tirages(c2=R(2, 4), c3=R(5, 7), c4=R(8, 12)), [
        (0, num(lambda t: 1), cases_carre(None)),
        (1, num(lambda t: t['c2'] ** 2), cases_carre('c2')),
        (2, num(lambda t: t['c3'] ** 2), cases_carre('c3')),
        (3, num(lambda t: t['c4'] ** 2), cases_carre('c4'))]),
    1: (tirages(w1=R(2, 3), w2=R(4, 5), w3=R(6, 7), w4=R(8, 10)), [
        (i, num(lambda t, n=n: t[n] ** 2), cases_freinage(n)) for i, n in enumerate(['w1', 'w2', 'w3', 'w4'])]),
    2: (tirages(l1=R(4, 5), l2=R(6, 8), l3=R(9, 12), l4=R(15, 20)), [
        (i, num(lambda t, n=n: 2 * (t[n] + 3)), cases_perimetre(n)) for i, n in enumerate(['l1', 'l2', 'l3', 'l4'])]),
}
SPEC_VARS['5e4f9ecf'] = {0: {'c2': 3, 'c3': 6, 'c4': 10}, 1: {'w1': 2, 'w2': 4, 'w3': 6, 'w4': 8},
                         2: {'l1': 4, 'l2': 6, 'l3': 9, 'l4': 15}}


# ---------------------------------------------------------------------------------------------
# Vérification et écriture
# ---------------------------------------------------------------------------------------------

def garde_ok(garde, t):
    if garde is None:
        return True
    env = {k: v for k, v in t.items()}
    expr = garde.replace('&&', ' and ').replace('^', '**')
    return bool(eval(expr, {}, env))


def resolue(errs, k, t):
    """Valeur de l'erreur k sur le tirage t, gardes comprises."""
    e = errs[k]
    if garde_ok(e['garde'], t):
        return e['val'](t), False
    return errs[e['repli']]['val'](t), True  # repli = la valeur brute d'une autre erreur


def norm(v):
    return tuple(Fr(x) for x in v) if isinstance(v, tuple) else Fr(v)


def verifier(strict=True):
    soucis = 0
    for tid, lot in LOTS.items():
        for vi, (tirs, cases) in lot.items():
            for ci, juste, errs in cases:
                for t in tirs:
                    j = norm(juste(t))
                    vus = []
                    for k in range(len(errs)):
                        v, repli = resolue(errs, k, t)
                        v = norm(v)
                        if v == j or (not repli and v in vus):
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
    assert '||' not in e['garde']
    r = errs[e['repli']]
    r_ans, r_msg = r['answer'], r['msg']
    return ('{{if:' + e['garde'] + '|' + e['answer'] + '|' + r_ans + '}}',
            '{{if:' + e['garde'] + '|' + e['msg'] + '|' + r_msg + '}}')


def resoudre(msg, t):
    for k, v in t.items():
        msg = msg.replace('{{' + k + '}}', str(v))
    assert '{{' not in msg, msg
    return msg


def main():
    verifier()
    os.makedirs(SORTIE, exist_ok=True)
    for tid, lot in LOTS.items():
        d = json.load(open(os.path.join(SOURCE, tid + '.json'), encoding='utf-8'))
        d2 = copy.deepcopy(d)
        for vi, (tirs, cases) in lot.items():
            t = SPEC_VARS[tid][vi]
            assert any(all(x.get(k) == v for k, v in t.items()) for x in tirs), (tid, vi, t)
            n_cases = len(d2['variations'][vi]['blanks'])
            for ci, juste, errs in cases:
                blank = d2['variations'][vi]['blanks'][ci]
                assert not blank.get('expectedErrors'), (tid, vi, ci)
                blank['expectedErrors'] = []
                for k in range(len(errs)):
                    ans, msg = construire(errs, k)
                    assert len(ans) <= 500 and len(msg) <= 500, (ans, msg)
                    blank['expectedErrors'].append({'answer': ans, 'message': msg, 'label': errs[k]['label']})
                for k, e in enumerate(errs):
                    if not garde_ok(e['garde'], t):
                        continue
                    if any(v == norm(juste(t)) for v in [norm(e['val'](t))]):
                        continue
                    answers = [None] * n_cases
                    for cj, jj, _ in cases:
                        answers[cj] = tape_juste(jj(t))
                    answers[ci] = e['tape'](t)
                    d2['testSpecs'].append({
                        'description': 'Erreur prévue : ' + e['label'][0].lower() + e['label'][1:]
                        + (f' (case {ci + 1})' if n_cases > 1 else ''),
                        'variationIndex': vi,
                        'variables': {k2: str(v2) for k2, v2 in t.items() if k2 != 'r'},
                        'answers': answers,
                        'expected': {'status': 'incorrect', 'expectedErrorMessage': resoudre(e['msg'], t)}})
        with open(os.path.join(SORTIE, tid + '.json'), 'w', encoding='utf-8') as f:
            json.dump(d2, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print(len(LOTS), 'modèles écrits dans', SORTIE)


def tape_juste(v):
    if isinstance(v, tuple):
        return None
    return frac_tape(Fr(v))


if __name__ == '__main__':
    if '--soucis' in sys.argv:
        verifier(strict=False)
    else:
        main()
