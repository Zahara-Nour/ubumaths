"""Ajoute les erreurs prévues (et leurs specs) aux 7 modèles publiés repris dans les séries du chapitre
« Statistiques » de 4e : c2497d96 (v3), e4d9eb0f (v1), 410c104b (v0, v1), 7bb351d0 (v1), et en Préparation
c73289f0 (v0, v1), 087c7c9c (v0, v1), 21ebfb57 (v0, v2). Chantier series-4e-statistiques, phase 0 du lot
validée par David le 2026-12-21.

Source : l'instantané de prod `scripts/questions/4-series-statistiques-publies/` ; sortie :
`scripts/questions/4-series-statistiques-erreurs/`.

Seuls changent : `expectedErrors` de la case des variations ciblées et les `testSpecs` (une spec
`incorrect` par erreur prévue, avec son message). Ni énoncés, ni variables, ni réponses, ni corrections, ni
specs existantes.

Les réponses sont des nombres : une valeur est une fraction exacte. Une erreur qui, sur un tirage, tombe sur
la bonne réponse, sur une erreur précédente de la case, ou sur un décimal illimité (que l'élève ne peut pas
taper), porte une garde `{{if:garde|erreur|repli}}` : sur ces tirages, elle reprend une erreur précédente de
la case (« doublon inerte »). `verifier()` parcourt TOUS les tirages qui respectent les conditions du
modèle.

Usage : python3 docs/wip/questions/series-4e-statistiques-erreurs.py [--soucis]
"""
import copy
import json
import os
import sys
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/4-series-statistiques-publies'
SORTIE = 'scripts/questions/4-series-statistiques-erreurs'

R = lambda a, b: list(range(a, b + 1))


def tirages(**dom):
    out = [{}]
    for k, vals in dom.items():
        out = [{**t, k: v} for t in out for v in vals]
    return out


def decimal_fini(q):
    q = Fr(q)
    d = q.denominator
    for p in (2, 5):
        while d % p == 0:
            d //= p
    return d == 1


def tape(q):
    """Réponse tapée : 12,5 ; fraction gardée telle quelle si c'est une chaîne."""
    if isinstance(q, str):
        return q
    q = Fr(q)
    if q.denominator == 1:
        return str(q.numerator)
    return ('%.6f' % float(q)).rstrip('0').replace('.', ',')


def G(cond, oui, non):
    return '{{if:' + cond + '|' + oui + '|' + non + '}}'


# Une erreur : (gabarit, valeur(t) ou None si gardée inactive, message, nom court)
def E(answer, val, msg, label):
    return {'answer': answer, 'val': val, 'msg': msg, 'label': label}


CIBLES = {}   # id8 -> [(vi, tirages, juste(t), [erreurs])]

# ---------------------------------------------------------------------------------------------
# c2497d96 v3 : moyenne à coefficients 1, 2, 3 = (p + 2q + 3r) / 6
# ---------------------------------------------------------------------------------------------
T = [t for t in tirages(p=R(6, 20), q=R(6, 20), r=R(6, 20))
     if (t['p'] + 2 * t['q'] + 3 * t['r']) % 3 == 0 and t['p'] != t['q'] and t['q'] != t['r']]
SP = '(p+2*q+3*r)'
CIBLES['c2497d96'] = [(3, T, lambda t: Fr(t['p'] + 2 * t['q'] + 3 * t['r'], 6), [
    E('{{eval:' + SP + '/3}}', lambda t: Fr(t['p'] + 2 * t['q'] + 3 * t['r'], 3),
      "Tu as divisé par le nombre de notes : avec des coefficients, on divise par la somme des coefficients,"
      " 1 + 2 + 3 = 6.", 'somme pondérée divisée par 3'),
    E('{{eval:' + SP + '}}', lambda t: t['p'] + 2 * t['q'] + 3 * t['r'],
      "Tu as la somme des notes multipliées par leurs coefficients : il reste à la diviser par la somme des"
      " coefficients.", 'somme pondérée non divisée'),
    E(G('mod(p+q+r,3)==0', G('p!=r', '{{eval:(p+q+r)/3}}', '{{eval:' + SP + '/3}}'), '{{eval:' + SP + '/3}}'),
      lambda t: Fr(t['p'] + t['q'] + t['r'], 3) if (t['p'] + t['q'] + t['r']) % 3 == 0 and t['p'] != t['r']
      else None,
      "Tu as fait la moyenne des trois notes sans leurs coefficients : chaque note compte autant de fois que"
      " son coefficient.", 'moyenne sans les coefficients'),
])]

# ---------------------------------------------------------------------------------------------
# e4d9eb0f v1 : plus haute note = L + E
# ---------------------------------------------------------------------------------------------
T = [t for t in tirages(L=R(2, 10), E=R(4, 12)) if t['L'] + t['E'] <= 20 and t['E'] != t['L']]
CIBLES['e4d9eb0f'] = [(1, T, lambda t: t['L'] + t['E'], [
    E('{{E}}', lambda t: t['E'],
      "L'étendue est l'écart entre la note la plus haute et la note la plus basse : ajoute-la à la note la"
      " plus basse.", "l'étendue seule"),
    E('{{eval:E-L}}', lambda t: t['E'] - t['L'],
      "Étendue = plus haute note − plus basse note : la plus haute note est donc la plus basse plus"
      " l'étendue.", "l'étendue moins la plus basse"),
    E(G('E!=2*L', '{{L}}', '{{E}}'), lambda t: t['L'] if t['E'] != 2 * t['L'] else None,
      "C'est la note la plus basse : on cherche la plus haute, qui la dépasse de l'étendue.", 'la plus basse'),
])]

# ---------------------------------------------------------------------------------------------
# 410c104b v0, v1 : six valeurs, puis une septième Z, très grande
# ---------------------------------------------------------------------------------------------
T = []
for v1 in R(6, 9):
    for d2 in (1, 2):
        for d3 in (1, 2):
            for d4 in (1, 2):
                for d5 in (1, 2):
                    for d6 in (1, 2):
                        vs = [v1]
                        for dd in (d2, d3, d4, d5, d6):
                            vs.append(vs[-1] + dd)
                        s6 = sum(vs)
                        for M in R(12, 18):
                            Z = 7 * M - s6
                            if Z >= vs[5] + 15 and Z <= 60 and s6 % 3 == 0:
                                T.append({'s': 0, 'v1': v1, 'dv2': d2, 'dv3': d3, 'dv4': d4, 'dv5': d5,
                                          'dv6': d6, 'M': M, '_v': vs, '_Z': Z, '_s6': s6})
S6 = '(v1+v2+v3+v4+v5+v6)'
CIBLES['410c104b'] = [
    (0, T, lambda t: t['M'], [
        E('{{eval:' + S6 + '/6;d}}', lambda t: Fr(t['_s6'], 6),
          "C'est la moyenne des six premiers joueurs : il faut ajouter les points du septième et diviser par 7.",
          "l'ancienne moyenne"),
        E(G('mod(M,3)==0', '{{eval:7*M/6;d}}', '{{eval:' + S6 + '/6;d}}'),
          lambda t: Fr(7 * t['M'], 6) if t['M'] % 3 == 0 else None,
          "Il y a maintenant sept joueurs : la somme des sept valeurs se divise par 7.",
          'somme des sept divisée par 6'),
        E('{{eval:(' + S6 + '/6+Z)/2;d}}', lambda t: (Fr(t['_s6'], 6) + t['_Z']) / 2,
          "Tu as fait la moyenne de l'ancienne moyenne et de la nouvelle valeur : la nouvelle valeur ne compte"
          " que pour un joueur sur sept.", "moyenne de l'ancienne moyenne et de la valeur ajoutée"),
    ]),
    (1, T, lambda t: t['_v'][3], [
        E('{{eval:(v3+v4)/2;d}}', lambda t: Fr(t['_v'][2] + t['_v'][3], 2),
          "C'est la médiane des six premières valeurs : avec la septième, il y a une seule valeur au milieu.",
          "l'ancienne médiane"),
        E('{{Z}}', lambda t: t['_Z'],
          "C'est la valeur ajoutée : la médiane est la valeur du milieu de la série rangée, pas sa plus grande"
          " valeur.", 'la valeur ajoutée'),
        E('{{v3}}', lambda t: t['_v'][2],
          "Avec sept valeurs rangées, la médiane est la quatrième : il y a trois valeurs avant elle et trois"
          " après.", 'la valeur de rang 3'),
    ]),
]

# ---------------------------------------------------------------------------------------------
# 7bb351d0 v1 : somme des notes = N × m, m = h / 2
# ---------------------------------------------------------------------------------------------
T = [t for t in tirages(N=R(20, 30), h=R(19, 29)) if (t['N'] * t['h']) % 2 == 0 and t['h'] % 2 == 1]
CIBLES['7bb351d0'] = [(1, T, lambda t: Fr(t['N'] * t['h'], 2), [
    E('{{eval:h/2;d}}', lambda t: Fr(t['h'], 2),
      "C'est la moyenne : la somme des notes est la moyenne multipliée par le nombre d'élèves.",
      'la moyenne seule'),
    E('{{eval:N+h/2;d}}', lambda t: t['N'] + Fr(t['h'], 2),
      "Tu as ajouté la moyenne et le nombre d'élèves : il faut les multiplier.", "moyenne + nombre d'élèves"),
    E('{{N}}', lambda t: t['N'],
      "C'est le nombre d'élèves : la somme des notes est la moyenne multipliée par le nombre d'élèves.",
      "le nombre d'élèves"),
])]

# ---------------------------------------------------------------------------------------------
# c73289f0 v0 (4 notes), v1 (5 températures) : moyenne entière k
# ---------------------------------------------------------------------------------------------
T0 = [t for t in tirages(k=R(9, 15), a=R(6, 18), b=R(6, 18), c=R(6, 18))
      if 4 <= 4 * t['k'] - t['a'] - t['b'] - t['c'] <= 20 and t['a'] != t['b']
      and t['c'] != 4 * t['k'] - t['a'] - t['b'] - t['c']]
T1 = [t for t in tirages(k=R(12, 25), a=R(8, 30), b=R(8, 30), c=R(8, 30), d=R(8, 30))
      if 8 <= 5 * t['k'] - t['a'] - t['b'] - t['c'] - t['d'] <= 30 and t['a'] != t['b'] and t['c'] != t['d']]
M_SOMME = "Tu as la somme des valeurs : il reste à la diviser par le nombre de valeurs."
M_MOINS = "Tu as divisé par une valeur de moins : compte bien les valeurs de la série."
M_PLUS = "Tu as divisé par une valeur de plus : compte bien les valeurs de la série."


def lot_moyenne_k(n):
    """Somme n·k ; divisée par n − 1 et n + 1, gardées quand le quotient n'est pas un décimal fini."""
    out = [E('{{eval:' + str(n) + '*k}}', lambda t: n * t['k'], M_SOMME, 'somme non divisée')]
    for d, msg in ((n - 1, M_MOINS), (n + 1, M_PLUS)):
        net = '{{eval:' + str(n) + '*k/' + str(d) + ';d}}'
        if decimal_fini(Fr(1, d)):
            out.append(E(net, (lambda d: lambda t: Fr(n * t['k'], d))(d), msg, 'somme divisée par ' + str(d)))
        else:
            out.append(E(G('mod(' + str(n) + '*k,' + str(d) + ')==0', net, '{{eval:' + str(n) + '*k}}'),
                         (lambda d: lambda t: Fr(n * t['k'], d) if (n * t['k']) % d == 0 else None)(d),
                         msg, 'somme divisée par ' + str(d)))
    return out


CIBLES['c73289f0'] = [(0, T0, lambda t: t['k'], lot_moyenne_k(4)), (1, T1, lambda t: t['k'], lot_moyenne_k(5))]

# ---------------------------------------------------------------------------------------------
# 087c7c9c v0 (4 valeurs), v1 (5 valeurs) : moyenne non entière
# ---------------------------------------------------------------------------------------------
T0 = [t for t in tirages(a=R(5, 40), b=R(5, 40), c=R(5, 40), d=R(5, 40))
      if sum(t.values()) % 4 != 0 and t['a'] != t['b'] and t['c'] != t['d']]
M_TRONQUE = "Tu t'es arrêté à la partie entière : la moyenne n'est pas forcément un nombre entier, termine la division."


def lot_moyenne_s(n, somme):
    S = '(' + somme + ')'
    return [
        E('{{eval:' + S + '}}', lambda t: sum(t.values()), M_SOMME, 'somme non divisée'),
        E(G('mod(' + somme + ',' + str(n - 1) + ')==0', '{{eval:' + S + '/' + str(n - 1) + ';d}}',
            '{{eval:' + S + '}}') if n == 4 else '{{eval:' + S + '/' + str(n - 1) + ';d}}',
          (lambda t: Fr(sum(t.values()), n - 1) if sum(t.values()) % (n - 1) == 0 else None) if n == 4 else
          (lambda t: Fr(sum(t.values()), n - 1)),
          M_MOINS, 'somme divisée par ' + str(n - 1)),
        E('{{eval:(' + somme + '-mod(' + somme + ',' + str(n) + '))/' + str(n) + '}}',
          lambda t: (sum(t.values()) - sum(t.values()) % n) // n, M_TRONQUE, 'quotient tronqué à l\'unité'),
    ]


CIBLES['087c7c9c'] = [(0, T0, lambda t: Fr(sum(t.values()), 4), lot_moyenne_s(4, 'a+b+c+d'))]
# v1 : 5 valeurs de 4 à 20 (17⁵ tirages : on les parcourt tous, par la somme seulement)
T1 = []
from collections import Counter
cnt = Counter()
for t in tirages(a=R(4, 20), b=R(4, 20), c=R(4, 20)):
    for d in R(4, 20):
        if t['c'] == d:
            continue
        if t['a'] == t['b']:
            continue
        cnt[t['a'] + t['b'] + t['c'] + d] += 1
for s, _ in cnt.items():
    for f in R(4, 20):
        if (s + f) % 5 != 0:
            T1.append({'_somme': s + f})
T1 = [dict(x) for x in {tuple(sorted(t.items())) for t in T1}]
# les valeurs des erreurs ne dépendent que de la somme : t = {'_somme': S}
SOMME = lambda t: t['_somme']
CIBLES['087c7c9c'].append((1, T1, lambda t: Fr(SOMME(t), 5), [
    E('{{eval:(a+b+c+d+f)}}', lambda t: SOMME(t), M_SOMME, 'somme non divisée'),
    E('{{eval:(a+b+c+d+f)/4;d}}', lambda t: Fr(SOMME(t), 4), M_MOINS, 'somme divisée par 4'),
    E('{{eval:(a+b+c+d+f-mod(a+b+c+d+f,5))/5}}', lambda t: (SOMME(t) - SOMME(t) % 5) // 5, M_TRONQUE,
      'quotient tronqué à l\'unité'),
]))

# ---------------------------------------------------------------------------------------------
# 21ebfb57 v0 (fréquence a / n en fraction), v2 (pourcentage 100 b / n)
# ---------------------------------------------------------------------------------------------
T = [t for t in tirages(n=[20, 25, 50], a=R(2, 12), b=R(2, 12), c=R(2, 12))
     if t['n'] - t['a'] - t['b'] - t['c'] >= 2 and t['a'] != t['b'] and t['a'] != t['c']]
CIBLES['21ebfb57'] = [
    (0, T, lambda t: Fr(t['a'], t['n']), [
        E(r'\dfrac{{{n}}}{{{a}}}', lambda t: Fr(t['n'], t['a']),
          "Tu as renversé la fraction : la fréquence est l'effectif divisé par l'effectif total.",
          'fraction renversée'),
        E(r'\dfrac{{{a}}}{{{eval:n-a}}}', lambda t: Fr(t['a'], t['n'] - t['a']),
          "Tu as divisé par le nombre des autres élèves : la fréquence se calcule sur l'effectif total.",
          'divisé par les autres'),
        E(r'\dfrac{{{a}}}{100}', lambda t: Fr(t['a'], 100),
          "Tu as divisé par 100 : la fréquence est l'effectif divisé par l'effectif total, ici le nombre"
          " d'élèves de la classe.", 'divisé par 100'),
    ]),
    (2, T, lambda t: Fr(100 * t['b'], t['n']), [
        E('{{b}}', lambda t: t['b'],
          "C'est l'effectif : pour un pourcentage, divise par l'effectif total, puis multiplie par 100.",
          "l'effectif pris pour un pourcentage"),
        E('{{eval:b/n;d}}', lambda t: Fr(t['b'], t['n']),
          "C'est la fréquence en écriture décimale : multiplie-la par 100 pour avoir un pourcentage.",
          'la fréquence sans × 100'),
        E(G('100*b!=50*n', '{{eval:100-100*b/n;d}}', '{{b}}'),
          lambda t: 100 - Fr(100 * t['b'], t['n']) if 100 * t['b'] != 50 * t['n'] else None,
          "C'est le pourcentage des élèves qui ne viennent pas à vélo : on demande ceux qui viennent à vélo.",
          'le complément'),
    ]),
]

# Tirage des specs par modèle et variation (variables écrites dans la spec : celles du tirage, sans les
# clés internes `_…`)
SPEC_T = {
    ('c2497d96', 3): {'p': 12, 'q': 9, 'r': 15},
    ('e4d9eb0f', 1): {'L': 6, 'E': 9},
    ('410c104b', 0): None, ('410c104b', 1): None,  # repris d'une spec existante du modèle
    ('7bb351d0', 1): {'N': 24, 'h': 23},
    ('c73289f0', 0): {'k': 12, 'a': 12, 'b': 16, 'c': 9},
    ('c73289f0', 1): {'k': 18, 'a': 15, 'b': 20, 'c': 12, 'd': 22},
    ('087c7c9c', 0): {'a': 12, 'b': 15, 'c': 9, 'd': 15},
    ('087c7c9c', 1): {'a': 12, 'b': 15, 'c': 9, 'd': 14, 'f': 7},
    ('21ebfb57', 0): {'n': 20, 'a': 8, 'b': 5, 'c': 4},
    ('21ebfb57', 2): {'n': 20, 'a': 8, 'b': 5, 'c': 4},
}


def verifier():
    soucis = 0
    for tid, lots in CIBLES.items():
        for vi, ts, juste, errs in lots:
            actives = [0] * len(errs)
            for t in ts:
                j = juste(t)
                vals = []
                for k, x in enumerate(errs):
                    v = x['val'](t)
                    if v is None:
                        continue
                    actives[k] += 1
                    fraction = (tid, vi) == ('21ebfb57', 0)
                    if Fr(v) == j or Fr(v) in vals or not (fraction or decimal_fini(v)):
                        soucis += 1
                        if soucis < 20:
                            print('SOUCI', tid, vi, x['label'], t, j, v, vals)
                    vals.append(Fr(v))
            print(f'  {tid} v{vi} : {len(ts)} tirages ; erreurs actives : {actives}')
    print('soucis :', soucis)
    return soucis


def variables_spec(m, tid, vi):
    t = SPEC_T[(tid, vi)]
    if t is None:
        for s in m['testSpecs']:
            if s['variationIndex'] == vi and s['expected']['status'] == 'correct':
                return dict(s['variables'])
    return {k: str(v) for k, v in t.items()}


def t_python(tid, vi, var):
    """Tirage python des variables d'une spec (clés internes recalculées)."""
    t = {k: int(v) for k, v in var.items()}
    if tid == '410c104b':
        vs = [t['v1']]
        for dd in ('dv2', 'dv3', 'dv4', 'dv5', 'dv6'):
            vs.append(vs[-1] + t[dd])
        t = {**t, '_v': vs, '_s6': sum(vs), '_Z': 7 * t['M'] - sum(vs)}
    if tid == '087c7c9c' and vi == 1:
        t = {'_somme': sum(t.values())}
    if tid == 'c73289f0':
        t = {'k': t['k']}
    if tid == '087c7c9c' and vi == 0:
        t = {k: t[k] for k in 'abcd'}
    return t


def appliquer():
    os.makedirs(SORTIE, exist_ok=True)
    for tid, lots in CIBLES.items():
        m = json.load(open(os.path.join(SOURCE, tid + '.json'), encoding='utf-8'))
        neuf = copy.deepcopy(m)
        for vi, ts, juste, errs in lots:
            blank = neuf['variations'][vi]['blanks'][0]
            assert not blank.get('expectedErrors'), (tid, vi)
            blank['expectedErrors'] = [{'label': x['label'][0].upper() + x['label'][1:], 'answer': x['answer'],
                                        'message': x['msg']} for x in errs]
            var = variables_spec(m, tid, vi)
            t = t_python(tid, vi, var)
            for x in errs:
                v = x['val'](t)
                assert v is not None and Fr(v) != juste(t), (tid, vi, x['label'], var)
                rep = r'\frac{' + str(Fr(v).numerator) + '}{' + str(Fr(v).denominator) + '}' \
                    if tid == '21ebfb57' and vi == 0 else tape(v)
                if tid == '21ebfb57' and vi == 0:
                    num, den = {'fraction renversée': (t['n'], t['a']),
                                'divisé par les autres': (t['a'], t['n'] - t['a']),
                                'divisé par 100': (t['a'], 100)}[x['label']]
                    rep = r'\frac{' + str(num) + '}{' + str(den) + '}'
                neuf['testSpecs'].append({
                    'answers': [rep], 'expected': {'status': 'incorrect', 'expectedErrorMessage': x['msg']},
                    'variables': var, 'description': 'Erreur prévue : ' + x['label'], 'variationIndex': vi})
        with open(os.path.join(SORTIE, tid + '.json'), 'w', encoding='utf-8') as f:
            json.dump(neuf, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print(len(CIBLES), 'modèles écrits dans', SORTIE)


if __name__ == '__main__':
    n = verifier()
    if '--soucis' in sys.argv or n:
        sys.exit(1 if n else 0)
    appliquer()
