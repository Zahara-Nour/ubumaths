"""Ajoute les erreurs prévues (et leurs specs) à 5 modèles publiés repris dans les séries de 4e « Ratios et
grandeurs quotients » : 6b44d220 v0, 1dd4d0ea v0 v2 v3, 342cff76 v0 v1, 21c79ea0 v0 v1, 0c5f6039 v0 v1 v2.
Erreurs validées par David (phase 0 du 2026-12-21).

Source : l'instantané de prod `scripts/questions/4e-series-ratios-publies/` ; sortie :
`scripts/questions/4e-series-ratios-erreurs/`.

Seuls changent : `expectedErrors` des cases ciblées et les `testSpecs` (une spec `incorrect` par erreur
prévue, avec son message). Ni énoncés, ni variables, ni réponses, ni corrections, ni specs existantes.

Le juge compare la VALEUR. `verifier()` parcourt TOUS les tirages (aucune erreur égale à la bonne réponse ni à
une autre erreur de la case ; une erreur gardée par `{{if}}` se replie sur une autre vraie erreur).

Usage : python3 docs/wip/questions/series-4e-ratios-erreurs.py [--soucis]
"""
import copy
import json
import os
import sys
from fractions import Fraction as Fr
from math import gcd

SOURCE = 'scripts/questions/4e-series-ratios-publies'
SORTIE = 'scripts/questions/4e-series-ratios-erreurs'

R = lambda a, b: list(range(a, b + 1))


def tirages(dom, cond=lambda t: True, derive=lambda t: t):
    out = [{}]
    for k, vals in dom.items():
        out = [{**t, k: v} for t in out for v in vals]
    return [derive(t) for t in out if cond(t)]


def dec(q, milliers=False):
    q = Fr(q)
    if q.denominator == 1:
        s = str(q.numerator)
        if milliers and abs(q.numerator) >= 1000:
            neg = s.startswith('-')
            s = s.lstrip('-')
            g = []
            while len(s) > 3:
                g.insert(0, s[-3:])
                s = s[:-3]
            g.insert(0, s)
            s = ('-' if neg else '') + '\\,'.join(g)
        return s
    return ('%.6f' % float(q)).rstrip('0').rstrip('.').replace('.', '{,}')


def frac(q):
    q = Fr(q)
    if q.denominator == 1:
        return str(q.numerator)
    return r'\frac{%d}{%d}' % (q.numerator, q.denominator)


def E(answer, val, msg, label, tape, garde=None, repli=None):
    """garde : condition (syntaxe du moteur) sous laquelle l'erreur vaut `answer` ; sinon `repli` (une autre E)."""
    return dict(answer=answer, val=val, msg=msg, label=label, tape=tape, garde=garde, repli=repli)


LOTS = {}       # tid -> vi -> (tirages, [(ci, juste(t), tape_juste(t), [E])])
SPEC_T = {}     # tid -> vi -> tirage des specs
SPEC_KEYS = {}  # tid -> vi -> clés écrites dans `variables`

# --- 6b44d220 : vitesse moyenne (réponse avec unité) ----------------------------------------------------

U = r'\unit{km.h^{-1}}'
T_6B = tirages(dict(a1=R(2, 9), c1=R(2, 9)), derive=lambda t: {**t, 'a': 10 * t['a1']})
LOTS['6b44d220'] = {0: (T_6B, [(0, lambda t: t['a'], lambda t: str(t['a']) + U, [
    E('{{eval:(10*a1*c1*c1)[km.h^{-1}]}}', lambda t: t['a'] * t['c1'] ** 2,
      "Pour une vitesse, on **divise** la distance par la durée : on ne les multiplie pas.",
      'Distance multipliée par la durée', lambda t: str(t['a'] * t['c1'] ** 2) + U),
    E('{{eval:(10*a1*c1)[km.h^{-1}]}}', lambda t: t['a'] * t['c1'],
      "C'est la distance parcourue en ${{c1}}$ heures : la vitesse est la distance parcourue en **une** heure.",
      'Distance recopiée', lambda t: str(t['a'] * t['c1']) + U),
    E(r'\frac{1}{{{a}}}\unit{km.h^{-1}}', lambda t: Fr(1, t['a']),
      "Tu as divisé la durée par la distance : la vitesse est la **distance** divisée par la durée.",
      'Durée divisée par la distance', lambda t: r'\frac{1}{%d}' % t['a'] + U)])])}
SPEC_T['6b44d220'] = {0: dict(a1=7, c1=7, a=70)}
SPEC_KEYS['6b44d220'] = {0: ['a1', 'c1']}

# --- 1dd4d0ea : convertir des vitesses (espace des milliers) ---------------------------------------------

M = lambda v: dec(v, True)
LOTS['1dd4d0ea'] = {
    0: (tirages(dict(a=R(1, 9))), [(0, lambda t: 1000 * t['a'], lambda t: M(1000 * t['a']), [
        E('{{eval:a*100}}', lambda t: 100 * t['a'],
          "$1~\\unit{km} = 1\\,000~\\unit{m}$, pas $100~\\unit{m}$ : on multiplie par $1\\,000$.",
          'Multiplié par 100', lambda t: M(100 * t['a'])),
        E('{{eval:a/1000}}', lambda t: Fr(t['a'], 1000),
          "Un mètre est plus **petit** qu'un kilomètre : il y a plus de mètres que de kilomètres, on multiplie par"
          " $1\\,000$.", 'Divisé par 1 000', lambda t: M(Fr(t['a'], 1000))),
        E('{{a}}', lambda t: t['a'],
          "Les heures ne changent pas, mais les kilomètres deviennent des mètres : $1~\\unit{km} = 1\\,000~\\unit{m}$.",
          'Nombre recopié', lambda t: M(t['a']))])]),
    2: (tirages(dict(a1=R(1, 9)), derive=lambda t: {**t, 'a': 1000 * t['a1']}),
        [(0, lambda t: t['a1'], lambda t: M(t['a1']), [
            E('{{eval:a*1000}}', lambda t: 1000 * t['a'],
              "Un kilomètre est plus **grand** qu'un mètre : il y a moins de kilomètres que de mètres, on divise par"
              " $1\\,000$.", 'Multiplié par 1 000', lambda t: M(1000 * t['a'])),
            E('{{eval:a/100}}', lambda t: Fr(t['a'], 100),
              "$1~\\unit{km} = 1\\,000~\\unit{m}$, pas $100~\\unit{m}$ : on divise par $1\\,000$.",
              'Divisé par 100', lambda t: M(Fr(t['a'], 100))),
            E('{{a}}', lambda t: t['a'],
              "Les secondes ne changent pas, mais les mètres deviennent des kilomètres : on divise par $1\\,000$.",
              'Nombre recopié', lambda t: M(t['a']))])]),
    3: (tirages(dict(a=R(1, 2))), [(0, lambda t: 3600 * t['a'], lambda t: M(3600 * t['a']), [
        E('{{eval:a*60}}', lambda t: 60 * t['a'],
          "Tu as trouvé des mètres par **minute** : une heure compte $60$ minutes de $60$ secondes, soit"
          " $3\\,600~\\unit{s}$.", 'Multiplié par 60', lambda t: M(60 * t['a'])),
        E('{{eval:a*1000}}', lambda t: 1000 * t['a'],
          "On ne change pas les mètres, mais les secondes : une heure compte $3\\,600$ secondes.",
          'Multiplié par 1 000', lambda t: M(1000 * t['a'])),
        E(r'\frac{{{a}}}{3600}', lambda t: Fr(t['a'], 3600),
          "Une heure est plus **longue** qu'une seconde : on parcourt plus de mètres en une heure, on multiplie"
          " par $3\\,600$.", 'Divisé par 3 600', lambda t: frac(Fr(t['a'], 3600)))])]),
}
SPEC_T['1dd4d0ea'] = {0: dict(a=7), 2: dict(a1=3, a=3000), 3: dict(a=2)}
SPEC_KEYS['1dd4d0ea'] = {0: ['a'], 2: ['a1', 'a'], 3: ['a']}

# --- 342cff76 : comparer avec un rapport ----------------------------------------------------------------

T_342_0 = tirages(dict(p=R(2, 5), q=R(2, 5), m=R(2, 6)),
                  lambda t: gcd(t['p'], t['q']) == 1 and t['p'] != t['q'] and 12 <= (t['p'] + t['q']) * t['m'] <= 32,
                  lambda t: {**t, 'f': t['p'] * t['m'], 'g': t['q'] * t['m']})
T_342_1 = tirages(dict(c=R(2, 9), k=R(2, 6)), derive=lambda t: {**t, 'a': t['c'] * t['k']})
E_SOMME = E('{{eval:a+c}}', lambda t: t['a'] + t['c'],
            "On n'additionne pas les longueurs : on cherche combien de fois $CD$ tient dans $AB$, c'est un"
            " **quotient**.", 'Longueurs additionnées', lambda t: dec(t['a'] + t['c']))
LOTS['342cff76'] = {
    0: (T_342_0, [(0, lambda t: Fr(t['p'], t['q']), lambda t: frac(Fr(t['p'], t['q'])), [
        E(r'\frac{{{q}}}{{{p}}}', lambda t: Fr(t['q'], t['p']),
          "Le rapport du nombre de filles au nombre de garçons a le nombre de **filles** au numérateur.",
          'Rapport inversé', lambda t: frac(Fr(t['q'], t['p']))),
        E(r'\frac{{{p}}}{{{eval:p+q}}}', lambda t: Fr(t['p'], t['p'] + t['q']),
          "C'est la part des filles dans **toute** la classe. On compare les filles aux garçons seulement.",
          'Filles sur le total', lambda t: frac(Fr(t['p'], t['p'] + t['q']))),
        E('{{eval:f-g}}', lambda t: t['f'] - t['g'],
          "Une différence ne dit pas combien de fois : le rapport des filles aux garçons est un **quotient**.",
          'Différence au lieu du rapport', lambda t: str(t['f'] - t['g']))])]),
    1: (T_342_1, [
        (0, lambda t: t['k'], lambda t: str(t['k']), [
            E(r'\frac{1}{{{k}}}', lambda t: Fr(1, t['k']),
              "$AB$ est plus **long** que $CD$ : il en vaut plusieurs fois la longueur, pas une fraction.",
              'Rapport inversé', lambda t: frac(Fr(1, t['k']))),
            E('{{eval:a-c}}', lambda t: t['a'] - t['c'],
              "La différence dit de combien $AB$ dépasse $CD$, pas combien de fois : on divise $AB$ par $CD$.",
              'Différence au lieu du rapport', lambda t: str(t['a'] - t['c']),
              garde='(a-c-k)*(k-2)!=0', repli=E_SOMME),
            E('{{c}}', lambda t: t['c'],
              "C'est la longueur $CD$ : on cherche par quel nombre multiplier $CD$ pour obtenir $AB$.",
              'Longueur recopiée', lambda t: str(t['c']), garde='c!=k',
              repli=E('{{a}}', lambda t: t['a'],
                      "C'est la longueur $AB$ : on cherche par quel nombre multiplier $CD$ pour l'obtenir.",
                      'Longueur AB recopiée', lambda t: str(t['a'])))]),
        (1, lambda t: Fr(1, t['k']), lambda t: frac(Fr(1, t['k'])), [
            E('{{k}}', lambda t: t['k'],
              "$CD$ est plus **court** que $AB$ : il en est une fraction, $\\dfrac{CD}{AB}$.",
              'Rapport inversé', lambda t: str(t['k'])),
            E('{{eval:c-a}}', lambda t: t['c'] - t['a'],
              "Une différence ne dit pas combien de fois : on divise $CD$ par $AB$.",
              'Différence au lieu du rapport', lambda t: str(t['c'] - t['a'])),
            E('{{a}}', lambda t: t['a'],
              "C'est la longueur $AB$ : on cherche par quel nombre multiplier $AB$ pour obtenir $CD$.",
              'Longueur recopiée', lambda t: str(t['a']))])]),
}
SPEC_T['342cff76'] = {0: dict(f=12, g=18, m=6, p=2, q=3), 1: dict(a=15, c=5, k=3)}
SPEC_KEYS['342cff76'] = {0: ['f', 'g', 'm', 'p', 'q'], 1: ['a', 'c', 'k']}

# --- 21c79ea0 : égalités de rapports --------------------------------------------------------------------

T_21_0 = tirages(dict(p=R(2, 5), q=R(2, 9), k=R(2, 9)), lambda t: t['p'] != t['q'],
                 lambda t: {**t, 'x': t['p'] * t['k']})
T_21_1 = tirages(dict(p=R(2, 5), q=R(2, 9), r=R(2, 9), k=R(2, 9)),
                 lambda t: len({t['p'], t['q'], t['r']}) == 3 and gcd(gcd(t['p'], t['q']), t['r']) == 1,
                 lambda t: {**t, 'a': t['p'] * t['k']})
LOTS['21c79ea0'] = {
    0: (T_21_0, [(0, lambda t: t['q'] * t['k'], lambda t: str(t['q'] * t['k']), [
        E('{{eval:x+q-p}}', lambda t: t['x'] + t['q'] - t['p'],
          "Des rapports égaux ne se gardent pas en ajoutant l'écart : $\\dfrac{y}{ {{q}} }$ vaut le même nombre que"
          " $\\dfrac{x}{ {{p}} }$.", 'Écart ajouté', lambda t: str(t['x'] + t['q'] - t['p'])),
        E(r'\frac{{{eval:p*q}}}{{{x}}}', lambda t: Fr(t['p'] * t['q'], t['x']),
          "Produit en croix mal posé : $x \\times {{q}} = {{p}} \\times y$, donc $y = \\dfrac{x \\times {{q}}}{ {{p}} }$.",
          'Mauvaise diagonale', lambda t: frac(Fr(t['p'] * t['q'], t['x'])), garde='q!=p*k*k',
          repli=E(r'\frac{{{eval:x*p}}}{{{q}}}', lambda t: Fr(t['x'] * t['p'], t['q']),
                  "Produit en croix mal posé : $x \\times {{q}} = {{p}} \\times y$, donc"
                  " $y = \\dfrac{x \\times {{q}}}{ {{p}} }$.", 'Mauvaise diagonale (bis)',
                  lambda t: frac(Fr(t['x'] * t['p'], t['q'])))),
        E('{{x}}', lambda t: t['x'],
          "C'est la valeur de $x$ : $y$ se calcule avec le rapport commun.", 'x recopié', lambda t: str(t['x']))])]),
    1: (T_21_1, [(0, lambda t: t['r'] * t['k'], lambda t: str(t['r'] * t['k']), [
        E('{{eval:a+r-p}}', lambda t: t['a'] + t['r'] - t['p'],
          "Des rapports égaux ne se gardent pas en ajoutant l'écart : chaque rapport vaut le même nombre.",
          'Écart ajouté', lambda t: str(t['a'] + t['r'] - t['p']), garde='a+r-p!=q*k',
          repli=E('{{a}}', lambda t: t['a'], "C'est la valeur de $a$ : $c$ se calcule avec le rapport commun.",
                  'a recopié', lambda t: str(t['a']))),
        E(r'\frac{{{eval:a*p}}}{{{r}}}', lambda t: Fr(t['a'] * t['p'], t['r']),
          "Produit en croix mal posé : $a \\times {{r}} = {{p}} \\times c$, donc $c = \\dfrac{a \\times {{r}}}{ {{p}} }$.",
          'Mauvaise diagonale', lambda t: frac(Fr(t['a'] * t['p'], t['r']))),
        E('{{eval:q*k}}', lambda t: t['q'] * t['k'],
          "C'est la valeur de $b$ : pour $c$, on multiplie le rapport commun par ${{r}}$, pas par ${{q}}$.",
          'Mauvais rapport', lambda t: str(t['q'] * t['k']))])]),
}
SPEC_T['21c79ea0'] = {0: dict(k=5, p=2, q=3, x=10), 1: dict(p=2, q=3, r=5, k=4, a=8)}
SPEC_KEYS['21c79ea0'] = {0: ['k', 'p', 'q', 'x'], 1: ['p', 'q', 'r', 'k', 'a']}

# --- 0c5f6039 : partage proportionnel -------------------------------------------------------------------

T_0C_0 = tirages(dict(a=R(2, 11), b=R(2, 11), u=R(2, 20)), lambda t: t['a'] != t['b'] and gcd(t['a'], t['b']) == 1,
                 lambda t: {**t, 'N': (t['a'] + t['b']) * t['u']})


def d0c1(t):
    k = t['k']
    n = t['a'] * (1 - k) * (2 - k) // 2 + t['b'] * k * (2 - k) + t['c'] * k * (k - 1) // 2
    o = t['b'] * (1 - k) * (2 - k) // 2 + t['c'] * k * (2 - k) + t['a'] * k * (k - 1) // 2
    return {**t, 'N': (t['a'] + t['b'] + t['c']) * t['u'], 'n': n, 'o': o}


T_0C_1 = tirages(dict(k=R(0, 2), a=R(2, 6), b=R(2, 6), c=R(2, 6), u=R(2, 15)),
                 lambda t: len({t['a'], t['b'], t['c']}) == 3, d0c1)
T_0C_2 = tirages(dict(a=R(2, 5), b=R(2, 5), u=R(11, 40)), lambda t: t['a'] != t['b'] and gcd(t['a'], t['b']) == 1,
                 lambda t: {**t, 'm': 10 * t['a'], 'p': 10 * t['b'], 'G': (t['a'] + t['b']) * t['u']})
O_EXPR = 'b*(1-k)*(2-k)/2+c*k*(2-k)+a*k*(k-1)/2'
E_TOTAL = E('{{N}}', lambda t: t['N'],
            "C'est la somme à partager : la part cherchée n'en est qu'une partie, ${{n}}$ parts sur"
            " ${{a}} + {{b}} + {{c}}$.", 'Total recopié', lambda t: str(t['N']))
E_PARN = E(r'\frac{{{N}}}{{{n}}}', lambda t: Fr(t['N'], t['n']),
           "On ne divise pas le total par le nombre de parts de la personne : on le divise par le nombre **total** de"
           " parts, ${{a}} + {{b}} + {{c}}$.", 'Total divisé par ses parts', lambda t: frac(Fr(t['N'], t['n'])),
           garde='(n*n-a-b-c)*(n*(' + O_EXPR + ')-a-b-c)*(n-3)!=0', repli=E_TOTAL)
LOTS['0c5f6039'] = {
    0: (T_0C_0, [(0, lambda t: t['a'] * t['u'], lambda t: str(t['a'] * t['u']), [
        E('{{eval:N/2;d}}', lambda t: Fr(t['N'], 2),
          "Le partage n'est pas égal : dans le ratio ${{a}} : {{b}}$, Inès reçoit ${{a}}$ parts sur ${{a}} + {{b}}$.",
          'Partage égal', lambda t: dec(Fr(t['N'], 2))),
        E(r'\frac{{{eval:N*a}}}{{{b}}}', lambda t: Fr(t['N'] * t['a'], t['b']),
          "Le ratio ${{a}} : {{b}}$ ne veut pas dire « les $\\dfrac{{{a}}}{{{b}}}$ du total » : il y a"
          " ${{a}} + {{b}}$ parts en tout.", 'Ratio lu comme une fraction du total',
          lambda t: frac(Fr(t['N'] * t['a'], t['b']))),
        E('{{eval:b*u}}', lambda t: t['b'] * t['u'],
          "C'est la part de **Tom**, qui reçoit ${{b}}$ parts. Inès en reçoit ${{a}}$.", 'Part de Tom',
          lambda t: str(t['b'] * t['u']))])]),
    1: (T_0C_1, [(0, lambda t: t['n'] * t['u'], lambda t: str(t['n'] * t['u']), [
        E('{{eval:N/3;d}}', lambda t: Fr(t['N'], 3),
          "Le partage n'est pas égal : chacun reçoit son nombre de parts du ratio.", 'Partage égal',
          lambda t: dec(Fr(t['N'], 3)), garde='(3*n-a-b-c)*(3*(' + O_EXPR + ')-a-b-c)!=0&&mod(N,3)==0', repli=E_TOTAL),
        E('{{eval:(' + O_EXPR + ')*u}}', lambda t: t['o'] * t['u'],
          "C'est la part d'une autre personne : lis bien l'ordre du ratio.", "Part d'une autre personne",
          lambda t: str(t['o'] * t['u'])),
        E_PARN]),
    ]),
    2: (T_0C_2, [(0, lambda t: t['a'] * t['u'], lambda t: str(t['a'] * t['u']), [
        E('{{eval:G/2;d}}', lambda t: Fr(t['G'], 2),
          "Le partage n'est pas égal : il suit les mises, ${{m}}$ € et ${{p}}$ €.", 'Partage égal',
          lambda t: dec(Fr(t['G'], 2))),
        E('{{m}}', lambda t: t['m'],
          "C'est la mise de Lina : on cherche sa part du gain.", 'Mise recopiée', lambda t: str(t['m']),
          garde='(G-2*m)*(m-b*u)!=0',
          repli=E('{{G}}', lambda t: t['G'],
                  "C'est le gain entier : Lina n'en reçoit qu'une partie, selon sa mise.", 'Gain recopié',
                  lambda t: str(t['G']))),
        E('{{eval:b*u}}', lambda t: t['b'] * t['u'],
          "C'est la part de **Noé**, qui a misé ${{p}}$ €.", 'Part de Noé', lambda t: str(t['b'] * t['u']))])]),
}
SPEC_T['0c5f6039'] = {0: dict(N=80, a=5, b=11, u=5), 1: d0c1(dict(a=6, b=3, c=2, k=0, u=6)),
                      2: dict(G=120, a=3, b=5, m=30, p=50, u=15)}
SPEC_KEYS['0c5f6039'] = {0: ['N', 'a', 'b', 'u'], 1: ['N', 'a', 'b', 'c', 'k', 'n', 'u'],
                         2: ['G', 'a', 'b', 'm', 'p', 'u']}


# ---------------------------------------------------------------------------------------------
# Vérification et écriture
# ---------------------------------------------------------------------------------------------

def garde_ok(e, t):
    if e['garde'] is None:
        return True
    expr = e['garde'].replace('&&', ' and ')
    return bool(eval(expr, {'mod': lambda x, y: x % y}, dict(t)))


def valeur(e, t):
    return Fr(e['val'](t)) if garde_ok(e, t) else Fr(e['repli']['val'](t))


def verifier(strict=True):
    soucis = 0
    for tid, lot in LOTS.items():
        for vi, (tirs, cases) in lot.items():
            for ci, juste, _, errs in cases:
                for t in tirs:
                    j = Fr(juste(t))
                    vals = [valeur(e, t) for e in errs]
                    if j in vals or 0 in vals:
                        soucis += 1
                        if soucis < 20:
                            print('SOUCI', tid, 'v%d' % vi, 'case', ci, t, j, vals)
                    # deux erreurs égales : permis seulement quand l'une est un repli
                    sans_repli = [valeur(e, t) for e in errs if garde_ok(e, t)]
                    if len(set(sans_repli)) < len(sans_repli):
                        soucis += 1
                        if soucis < 20:
                            print('SOUCI (doublon)', tid, 'v%d' % vi, 'case', ci, t, vals)
            print(f'  {tid} v{vi} : {len(tirs)} tirages')
    print('soucis :', soucis)
    if strict:
        assert soucis == 0, soucis


def construire(e):
    if not e['garde']:
        return e['answer'], e['msg']
    r = e['repli']
    return ('{{if:' + e['garde'] + '|' + e['answer'] + '|' + r['answer'] + '}}',
            '{{if:' + e['garde'] + '|' + e['msg'] + '|' + r['msg'] + '}}')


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
            t = SPEC_T[tid][vi]
            assert any(all(x.get(k) == v for k, v in t.items()) for x in tirs), (tid, vi, t)
            n_cases = len(d2['variations'][vi]['blanks'])
            justes = [None] * n_cases
            for ci, _, tj, _ in cases:
                justes[ci] = tj(t)
            for ci, juste, _, errs in cases:
                blank = d2['variations'][vi]['blanks'][ci]
                assert not blank.get('expectedErrors'), (tid, vi, ci)
                blank['expectedErrors'] = []
                for e in errs:
                    ans, msg = construire(e)
                    assert len(ans) <= 500 and len(msg) <= 500, (ans, msg)
                    blank['expectedErrors'].append({'answer': ans, 'message': msg, 'label': e['label']})
                for e in errs:
                    assert garde_ok(e, t), (tid, vi, e['label'], 'tirage de spec sous la garde')
                    answers = list(justes)
                    answers[ci] = e['tape'](t)
                    d2['testSpecs'].append({
                        'description': f"Erreur prévue : v{vi}, " + e['label'][0].lower() + e['label'][1:]
                        + (f' (case {ci + 1})' if n_cases > 1 else ''),
                        'variationIndex': vi,
                        'variables': {k2: str(t[k2]) for k2 in SPEC_KEYS[tid][vi]},
                        'answers': answers,
                        'expected': {'status': 'incorrect', 'expectedErrorMessage': resoudre(e['msg'], t)}})
        with open(os.path.join(SORTIE, tid + '.json'), 'w', encoding='utf-8') as f:
            json.dump(d2, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print(len(LOTS), 'modèles écrits dans', SORTIE)


if __name__ == '__main__':
    if '--soucis' in sys.argv:
        verifier(strict=False)
    else:
        main()
