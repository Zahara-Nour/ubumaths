"""Ajoute les erreurs prévues (et leurs specs) à un modèle publié repris dans les séries de 4e « Faire évoluer
une quantité : les pourcentages » : 4f599434 v0 et v2 (v1 en a déjà).
Erreurs validées par David (phase 0 du 2026-12-22).

Source : l'instantané de prod `scripts/questions/4e-series-pourcentages-publies/` ; sortie :
`scripts/questions/4e-series-pourcentages-erreurs/`.

Seuls changent : `expectedErrors` des cases ciblées et les `testSpecs` (une spec `incorrect` par erreur
prévue, avec son message). Ni énoncés, ni variables, ni réponses, ni corrections, ni specs existantes.

Le juge compare la VALEUR. `verifier()` parcourt TOUS les tirages (aucune erreur égale à la bonne réponse ni à
une autre erreur de la case ; une erreur gardée par `{{if}}` se replie sur une autre vraie erreur).

Usage : python3 docs/wip/questions/series-4e-pourcentages-erreurs.py [--soucis]
"""
import copy
import json
import os
import sys
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/4e-series-pourcentages-publies'
SORTIE = 'scripts/questions/4e-series-pourcentages-erreurs'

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


def E(answer, val, msg, label, tape, garde=None, repli=None):
    """garde : condition (syntaxe du moteur) sous laquelle l'erreur vaut `answer` ; sinon `repli` (une autre E)."""
    return dict(answer=answer, val=val, msg=msg, label=label, tape=tape, garde=garde, repli=repli)


LOTS = {}       # tid -> vi -> (tirages, [(ci, juste(t), tape_juste(t), [E])])
SPEC_T = {}     # tid -> vi -> tirage des specs
SPEC_KEYS = {}  # tid -> vi -> clés écrites dans `variables`

# --- 4f599434 : calculer avec des pourcentages --------------------------------------------------------------

M = lambda v: dec(v, True)
R1 = "$1~\\%$ d'un nombre, c'est son **centième** : on divise par $100$, "
LOTS['4f599434'] = {
    0: (tirages(dict(c=R(120, 9999)), lambda t: t['c'] % 100 != 0), [(0, lambda t: Fr(t['c'], 100),
                                                                     lambda t: M(Fr(t['c'], 100)), [
        E('{{eval:c/10;d}}', lambda t: Fr(t['c'], 10), R1 + "pas par $10$ (ce serait $10~\\%$).", 'Divisé par 10',
          lambda t: M(Fr(t['c'], 10))),
        E('{{eval:c/1000;d}}', lambda t: Fr(t['c'], 1000), R1 + "pas par $1\\,000$.", 'Divisé par 1 000',
          lambda t: M(Fr(t['c'], 1000))),
        E('{{eval:c-1}}', lambda t: t['c'] - 1,
          "On ne soustrait pas $1$ : $1~\\%$ d'un nombre est une part de ce nombre, son centième.", '1 soustrait',
          lambda t: M(t['c'] - 1))])]),
    # t = 10 : v × t est la bonne réponse, et v ÷ t égale v × t ÷ 100 → replis
    2: (tirages(dict(t=[10, 20, 25, 50], v=R(3, 40))), [(0, lambda t: Fr(100 * t['v'], t['t']),
                                                        lambda t: M(Fr(100 * t['v'], t['t'])), [
        E('{{eval:v*t/100;d}}', lambda t: Fr(t['v'] * t['t'], 100),
          "Tu as calculé ${{t}}~\\%$ de ${{v}}$. Ici, ${{v}}$ est déjà le résultat : on cherche le nombre de départ,"
          " plus grand.", 't % de v', lambda t: M(Fr(t['v'] * t['t'], 100))),
        E('{{eval:v*t}}', lambda t: t['v'] * t['t'],
          "$1~\\%$ du nombre vaut ${{v}} \\div {{t}}$ : on divise par ${{t}}$, puis on multiplie par $100$.", 'v × t',
          lambda t: M(t['v'] * t['t']), garde='t!=10',
          repli=E('{{eval:v+t}}', lambda t: t['v'] + t['t'],
                  "On n'ajoute pas le taux : ${{v}}$, ce sont ${{t}}~\\%$ du nombre cherché.", 'v + t',
                  lambda t: M(t['v'] + t['t']))),
        E('{{eval:v/t;d}}', lambda t: Fr(t['v'], t['t']),
          "Tu as trouvé $1~\\%$ du nombre : le nombre entier, ce sont $100~\\%$, il faut encore multiplier par $100$.",
          'v ÷ t', lambda t: M(Fr(t['v'], t['t'])), garde='t!=10',
          repli=E('{{eval:100*v}}', lambda t: 100 * t['v'],
                  "${{v}}$, ce sont ${{t}}~\\%$ du nombre, pas $1~\\%$ : divise d'abord par ${{t}}$.", 'v × 100',
                  lambda t: M(100 * t['v'])))])]),
}
SPEC_T['4f599434'] = {0: dict(c=4537), 2: dict(t=20, v=30)}
SPEC_KEYS['4f599434'] = {0: ['c'], 2: ['t', 'v']}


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
