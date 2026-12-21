"""Ajoute les erreurs prévues (et leurs specs) à 3 modèles publiés repris dans les séries de 4e « Droite des
milieux et cercle circonscrit » : bdcc75c5 v1 v2 v3, f7d802ae v1 v2, 75713f0c v2. Erreurs validées par David
(phase 0 du 2026-12-21).

Source : l'instantané de prod `scripts/questions/4e-series-milieux-publies/` ; sortie :
`scripts/questions/4e-series-milieux-erreurs/`.

Seuls changent : `expectedErrors` des cases ciblées et les `testSpecs` (une spec `incorrect` par erreur
prévue, avec son message). Ni énoncés, ni variables, ni réponses, ni corrections, ni specs existantes.
Les lettres des figures sont tirées (s) : les messages parlent des côtés en mots, jamais par leurs lettres.

Le juge compare la VALEUR. `verifier()` parcourt TOUS les tirages (aucune erreur égale à la bonne réponse ni à
une autre erreur de la case).

Usage : python3 docs/wip/questions/series-4e-milieux-erreurs.py [--soucis]
"""
import copy
import json
import math
import os
import sys
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/4e-series-milieux-publies'
SORTIE = 'scripts/questions/4e-series-milieux-erreurs'


def num(f):
    return lambda t: f(t)


def tirages(**dom):
    out = [{}]
    for k, vals in dom.items():
        out = [{**t, k: v} for t in out for v in vals]
    return out


R = lambda a, b: list(range(a, b + 1))


# Une erreur : (réponse (gabarit), valeur(t), message, nom court, garde, repli (indice, ou autre E), tapé)
def E(answer, val, msg, label, garde=None, repli=None, tape=None):
    return {'answer': answer, 'val': val, 'msg': msg, 'label': label, 'garde': garde, 'repli': repli,
            'tape': tape}


def dec(q):
    """Écriture tapée d'un nombre (virgule en {,} comme les specs existantes)."""
    q = Fr(q)
    if q.denominator == 1:
        return str(q.numerator)
    return str(float(q)).replace('.', '{,}')


LOTS = {}
SPEC_TIRAGES = {}  # tid -> vi -> [tirages candidats pour les specs]
SPEC_KEYS = {}     # tid -> vi -> clés écrites dans `variables` de la spec

M_RECOPIE = ("Tu as recopié la longueur du troisième côté. Le segment qui joint les milieux de deux côtés en mesure"
             " la **moitié**.")
M_DOUBLE = "Le segment qui joint les milieux de deux côtés est plus **court** que le troisième côté : il en mesure la moitié."
M_QUART = "On ne divise qu'une fois par $2$ : le segment des milieux mesure la moitié du troisième côté."

LOTS['bdcc75c5'] = {
    1: (tirages(s=[0], o=[0], bc=R(4, 19)), [(0, num(lambda t: Fr(t['bc'], 2)), [
        E('{{bc}}', num(lambda t: t['bc']), M_RECOPIE, 'Troisième côté recopié', tape=lambda t: str(t['bc'])),
        E('{{eval:2*bc}}', num(lambda t: 2 * t['bc']), M_DOUBLE, 'Double au lieu de la moitié',
          tape=lambda t: str(2 * t['bc'])),
        E('{{eval:bc/4;d}}', num(lambda t: Fr(t['bc'], 4)), M_QUART, 'Moitié de la moitié',
          tape=lambda t: dec(Fr(t['bc'], 4))),
    ])]),
    2: ([dict(s=0, o=0, m=m, mn=dec(Fr(m, 10)).replace('{,}', '.')) for m in R(15, 75)],
        [(0, num(lambda t: Fr(t['m'], 5)), [
            E('{{eval:mn;d}}', num(lambda t: Fr(t['m'], 10)),
              "Tu as recopié la longueur du segment des milieux. Le troisième côté est plus long : il en mesure le"
              " **double**.", 'Segment des milieux recopié', tape=lambda t: dec(Fr(t['m'], 10))),
            E('{{eval:mn/2;d}}', num(lambda t: Fr(t['m'], 20)),
              "C'est le segment des milieux qui mesure la moitié du troisième côté : le troisième côté en est le"
              " **double**.", 'Moitié au lieu du double', tape=lambda t: dec(Fr(t['m'], 20))),
            E('{{eval:4*mn;d}}', num(lambda t: Fr(2 * t['m'], 5)),
              "On ne double qu'une fois : le troisième côté mesure deux fois le segment des milieux.",
              'Doublé deux fois', tape=lambda t: dec(Fr(2 * t['m'], 5))),
        ])]),
    3: (tirages(s=[0], o=[0], ac=R(4, 19)), [(0, num(lambda t: Fr(t['ac'], 2)), [
        E('{{ac}}', num(lambda t: t['ac']),
          "Tu as recopié la longueur du côté entier. La parallèle coupe ce côté **en son milieu** : on cherche la"
          " moitié.", 'Côté recopié', tape=lambda t: str(t['ac'])),
        E('{{eval:2*ac}}', num(lambda t: 2 * t['ac']),
          "Le point est le milieu du côté : la longueur cherchée en est la **moitié**, pas le double.",
          'Double au lieu de la moitié', tape=lambda t: str(2 * t['ac'])),
        E('{{eval:ac/4;d}}', num(lambda t: Fr(t['ac'], 4)),
          "On ne divise qu'une fois par $2$ : le point est le milieu du côté.", 'Moitié de la moitié',
          tape=lambda t: dec(Fr(t['ac'], 4))),
    ])]),
}
SPEC_TIRAGES['bdcc75c5'] = {1: [dict(s=0, o=0, bc=9)], 2: [dict(s=0, o=0, m=35, mn='3.5')],
                            3: [dict(s=0, o=0, ac=11)]}
SPEC_KEYS['bdcc75c5'] = {1: ['s', 'o', 'bc'], 2: ['s', 'o', 'm', 'mn'], 3: ['s', 'o', 'ac']}

# Triplets de f7d802ae v2 et 75713f0c v2 : t = 0..4, k = 1..6, k*hy <= 30, r = 0..1
TRIPLETS = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29)]


def t_pyth():
    out = []
    for ti, (p, q, hy) in enumerate(TRIPLETS):
        for k in R(1, 6):
            if k * hy > 30:
                continue
            for r in (0, 1):
                out.append({'s': 0, 'o': 0, 't': ti, 'k': k, 'p': p, 'q': q, 'hy': hy, 'r': r,
                            'ab': k * (r * q + (1 - r) * p), 'ac': k * (r * p + (1 - r) * q), 'bc': k * hy})
    return out


T_PY = t_pyth()
CLES_PY = ['s', 'o', 't', 'k', 'p', 'q', 'hy', 'r', 'ab', 'ac', 'bc']
M_DIAM = ("Tu as donné l'hypoténuse : c'est un **diamètre** du cercle circonscrit. Le rayon en est la"
          " moitié.")

LOTS['f7d802ae'] = {
    1: (tirages(s=[0], o=[0], bc=R(5, 19)), [(0, num(lambda t: Fr(t['bc'], 2)), [
        E('{{bc}}', num(lambda t: t['bc']), M_DIAM, 'Diamètre au lieu du rayon', tape=lambda t: str(t['bc'])),
        E('{{eval:2*bc}}', num(lambda t: 2 * t['bc']),
          "Le rayon est plus **court** que l'hypoténuse, qui est un diamètre : il en mesure la moitié.",
          'Double au lieu de la moitié', tape=lambda t: str(2 * t['bc'])),
        E('{{eval:bc/4;d}}', num(lambda t: Fr(t['bc'], 4)),
          "On ne divise qu'une fois par $2$ : le rayon est la moitié du diamètre, l'hypoténuse.",
          'Moitié de la moitié', tape=lambda t: dec(Fr(t['bc'], 4))),
    ])]),
    2: (T_PY, [(0, num(lambda t: Fr(t['bc'], 2)), [
        E('{{bc}}', num(lambda t: t['bc']), M_DIAM, 'Diamètre au lieu du rayon', tape=lambda t: str(t['bc'])),
        E('{{eval:(ab+ac)/2;d}}', num(lambda t: Fr(t['ab'] + t['ac'], 2)),
          "L'hypoténuse ne s'obtient pas en ajoutant les deux autres côtés : ce sont leurs **carrés** qui"
          " s'ajoutent (théorème de Pythagore).", 'Côtés ajoutés', tape=lambda t: dec(Fr(t['ab'] + t['ac'], 2))),
        E('{{eval:(ab^2+ac^2)/2;d}}', num(lambda t: Fr(t['ab'] ** 2 + t['ac'] ** 2, 2)),
          "Tu as divisé le **carré** de l'hypoténuse : prends d'abord sa racine carrée, puis la moitié.",
          'Racine oubliée', tape=lambda t: dec(Fr(t['ab'] ** 2 + t['ac'] ** 2, 2))),
    ])]),
}
SPEC_TIRAGES['f7d802ae'] = {1: [dict(s=0, o=0, bc=13)], 2: [x for x in T_PY if x['t'] == 0 and x['k'] == 2 and x['r'] == 0]}
SPEC_KEYS['f7d802ae'] = {1: ['s', 'o', 'bc'], 2: CLES_PY}

LOTS['75713f0c'] = {
    2: (T_PY, [(0, num(lambda t: t['ac']), [
        E('{{eval:round(10*sqrt(bc^2+ab^2))/10;d}}', lambda t: round(10 * math.sqrt(t['bc'] ** 2 + t['ab'] ** 2)) / 10,
          "Le diamètre est l'hypoténuse, le plus long côté : la longueur cherchée se trouve en **soustrayant** les"
          " carrés, pas en les ajoutant.", 'Carrés ajoutés',
          tape=lambda t: dec(Fr(round(10 * math.sqrt(t['bc'] ** 2 + t['ab'] ** 2)), 10))),
        E('{{eval:bc-ab}}', num(lambda t: t['bc'] - t['ab']),
          "On ne soustrait pas les longueurs : ce sont leurs **carrés** qui se soustraient (théorème de"
          " Pythagore), puis on prend la racine carrée.", 'Longueurs soustraites',
          tape=lambda t: str(t['bc'] - t['ab'])),
        E('{{eval:bc^2-ab^2}}', num(lambda t: t['bc'] ** 2 - t['ab'] ** 2),
          "Tu as calculé le **carré** de la longueur cherchée : il reste à prendre sa racine carrée.",
          'Racine oubliée', tape=lambda t: str(t['bc'] ** 2 - t['ab'] ** 2)),
    ])]),
}
SPEC_TIRAGES['75713f0c'] = {2: [x for x in T_PY if x['t'] == 0 and x['k'] == 2 and x['r'] == 0]}
SPEC_KEYS['75713f0c'] = {2: CLES_PY}

# ---------------------------------------------------------------------------------------------
# Vérification et écriture
# ---------------------------------------------------------------------------------------------

def garde_ok(garde, t):
    if garde is None:
        return True
    env = dict(t)
    env.update(floor=math.floor, abs=abs, min=min, max=max)
    expr = garde.replace('&&', ' and ').replace('^', '**')
    return bool(eval(expr, {}, env))


def repli_of(errs, e):
    r = e['repli']
    return r if isinstance(r, dict) else errs[r]


def resolue(errs, k, t):
    """Valeur de l'erreur k sur le tirage t, gardes comprises."""
    e = errs[k]
    if garde_ok(e['garde'], t):
        return e['val'](t), False
    return repli_of(errs, e)['val'](t), True


def norm(v):
    if isinstance(v, float):
        return round(v, 9)
    return Fr(v)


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
    r = repli_of(errs, e)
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
            n_cases = len(d2['variations'][vi]['blanks'])
            for t in SPEC_TIRAGES[tid][vi]:
                assert any(all(x.get(k) == v for k, v in t.items()) for x in tirs), (tid, vi, t)
            for ci, juste, errs in cases:
                blank = d2['variations'][vi]['blanks'][ci]
                assert not blank.get('expectedErrors'), (tid, vi, ci)
                blank['expectedErrors'] = []
                for k in range(len(errs)):
                    ans, msg = construire(errs, k)
                    assert len(ans) <= 500 and len(msg) <= 500, (ans, msg)
                    assert '$i$' not in msg and '$e$' not in msg
                    blank['expectedErrors'].append({'answer': ans, 'message': msg, 'label': errs[k]['label']})
                for k, e in enumerate(errs):
                    # premier tirage de spec où l'erreur est elle-même (sans garde) et distincte de toutes
                    t = None
                    for cand in SPEC_TIRAGES[tid][vi]:
                        if not garde_ok(e['garde'], cand):
                            continue
                        vals = [norm(x['val'](cand)) for x in errs if garde_ok(x['garde'], cand)]
                        if norm(e['val'](cand)) == norm(juste(cand)) or vals.count(norm(e['val'](cand))) > 1:
                            continue
                        t = cand
                        break
                    assert t is not None, (tid, vi, ci, e['label'])
                    answers = [None] * n_cases
                    for cj, jj, _ in cases:
                        answers[cj] = dec(jj(t)) if not isinstance(jj(t), float) else None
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
