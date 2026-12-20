"""Ajoute les erreurs prévues (et leurs specs) à 4 modèles publiés repris dans les séries de 4e « Pythagore » :
22d947f4 v1 v2 v5, 207d451a v1, 4df558f0 v1 v2, 8b6f9e98 v1 v2 v3. Erreurs validées par David.

Source : l'instantané de prod `scripts/questions/4e-series-pythagore-publies/` ; sortie :
`scripts/questions/4e-series-pythagore-erreurs/`.

Seuls changent : `expectedErrors` des cases ciblées et les `testSpecs` (une spec `incorrect` par erreur
prévue, avec son message). Ni énoncés, ni variables, ni réponses, ni corrections, ni specs existantes.

Le juge compare la VALEUR. Une erreur qui tombe, sur un tirage, sur la bonne réponse ou sur une erreur
précédente de la case porte une garde `{{if:garde|erreur|repli}}` : sur ces tirages, elle reprend une autre
erreur de la case (« doublon inerte »). `verifier()` parcourt TOUS les tirages.

Usage : python3 docs/wip/questions/series-4e-pythagore-erreurs.py [--soucis]
"""
import copy
import json
import math
import os
import sys
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/4e-series-pythagore-publies'
SORTIE = 'scripts/questions/4e-series-pythagore-erreurs'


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

M_ADD = "Les longueurs ne s'additionnent pas : dans le théorème de Pythagore, ce sont leurs carrés."
M_SUB = "Les longueurs ne se soustraient pas : dans le théorème de Pythagore, ce sont leurs carrés."
M_RAC = "Tu as calculé le **carré** de la longueur cherchée : il reste à prendre sa racine carrée."
M_DBL = "Le carré d'un nombre n'est pas son double : c'est ce nombre multiplié par lui-même."

# ---------------------------------------------------------------------------------------------
# 22d947f4 : v1 (hypoténuse), v2 (côté de l'angle droit), v5 (valeur exacte)
# ---------------------------------------------------------------------------------------------
TRIPLETS = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29)]


def t_pyth():
    out = []
    for ti, (p, q, hy) in enumerate(TRIPLETS):
        for k in R(1, 6):
            if k * hy > 30:
                continue
            for r in (0, 1):
                out.append({'k': k, 'o': 0, 'p': p, 'q': q, 'r': r, 's': 0, 't': ti,
                            'ab': k * (r * q + (1 - r) * p), 'ac': k * (r * p + (1 - r) * q), 'bc': k * hy,
                            'hy': hy})
    return out


T_PY = t_pyth()
T_V5 = [t for t in tirages(o=[0], s=[0], ab=R(1, 9), ac=R(1, 9))
        if abs(math.sqrt(t['ab'] ** 2 + t['ac'] ** 2) - round(math.sqrt(t['ab'] ** 2 + t['ac'] ** 2))) > 0.01
        and all(abs((t['ab'] ** 2 + t['ac'] ** 2) / d - round((t['ab'] ** 2 + t['ac'] ** 2) / d)) > 0.01
                for d in (4, 9, 25, 49))]

LOTS['22d947f4'] = {
    1: (T_PY, [(0, num(lambda t: Fr(t['bc'])), [
        E('{{eval:ab+ac}}', num(lambda t: t['ab'] + t['ac']), M_ADD, 'Longueurs additionnées',
          tape=lambda t: str(t['ab'] + t['ac'])),
        E('{{eval:ab^2+ac^2}}', num(lambda t: t['ab'] ** 2 + t['ac'] ** 2), M_RAC, 'Racine oubliée',
          tape=lambda t: str(t['ab'] ** 2 + t['ac'] ** 2)),
        E('{{eval:2*ab+2*ac}}', num(lambda t: 2 * t['ab'] + 2 * t['ac']), M_DBL, 'Carré pris pour le double',
          tape=lambda t: str(2 * t['ab'] + 2 * t['ac'])),
    ])]),
    2: (T_PY, [(0, num(lambda t: Fr(t['ab'])), [
        E('{{eval:bc-ac}}', num(lambda t: t['bc'] - t['ac']), M_SUB, 'Longueurs soustraites',
          tape=lambda t: str(t['bc'] - t['ac'])),
        E('{{eval:bc^2-ac^2}}', num(lambda t: t['bc'] ** 2 - t['ac'] ** 2), M_RAC, 'Racine oubliée',
          tape=lambda t: str(t['bc'] ** 2 - t['ac'] ** 2)),
        E('{{eval:2*bc-2*ac}}', num(lambda t: 2 * t['bc'] - 2 * t['ac']), M_DBL, 'Carré pris pour le double',
          garde='(2*bc-2*ac-ab)*(2*bc-2*ac-(bc-ac))*(2*bc-2*ac-(bc^2-ac^2))!=0', repli=0,
          tape=lambda t: str(2 * t['bc'] - 2 * t['ac'])),
    ])]),
    5: (T_V5, [(0, num(lambda t: math.sqrt(t['ab'] ** 2 + t['ac'] ** 2)), [
        E('{{eval:ab+ac}}', num(lambda t: t['ab'] + t['ac']), M_ADD, 'Longueurs additionnées',
          tape=lambda t: str(t['ab'] + t['ac'])),
        E('{{eval:ab^2+ac^2}}', num(lambda t: t['ab'] ** 2 + t['ac'] ** 2),
          "Tu as calculé le **carré** de la longueur cherchée : la valeur exacte est sa racine carrée.",
          'Racine oubliée', garde='ab+ac!=2', repli=0, tape=lambda t: str(t['ab'] ** 2 + t['ac'] ** 2)),
        E('\\sqrt{ {{eval:2*ab+2*ac}} }', num(lambda t: math.sqrt(2 * t['ab'] + 2 * t['ac'])), M_DBL,
          'Carré pris pour le double', garde='ab+ac!=2', repli=0, tape=lambda t: '\\sqrt{' + str(2 * t['ab'] + 2 * t['ac']) + '}'),
    ])]),
}
SPEC_TIRAGES['22d947f4'] = {
    1: [dict(k=2, o=0, p=3, q=4, r=0, s=0, t=0, ab=6, ac=8, bc=10, hy=5)],
    2: [dict(k=1, o=0, p=5, q=12, r=0, s=0, t=1, ab=5, ac=12, bc=13, hy=13),
        dict(k=1, o=0, p=7, q=24, r=0, s=0, t=3, ab=7, ac=24, bc=25, hy=25)],
    5: [dict(o=0, s=0, ab=4, ac=5)],
}
SPEC_KEYS['22d947f4'] = {1: list('kopqrstabbchy'.replace('abbc', '')) + ['ab', 'ac', 'bc', 'hy'],
                         2: list('kopqrst') + ['ab', 'ac', 'bc', 'hy'], 5: ['o', 's', 'ab', 'ac']}
SPEC_KEYS['22d947f4'][1] = list('kopqrst') + ['ab', 'ac', 'bc', 'hy']

# ---------------------------------------------------------------------------------------------
# 207d451a v1 : côté d'un carré d'aire n, entre m et m + 1
# ---------------------------------------------------------------------------------------------
T_207 = [{'m': m, 'r': r, 'n': m * m + r} for m in R(1, 11) for r in R(1, 2 * m)]
fl = lambda t: t['n'] // 2
LOTS['207d451a'] = {1: (T_207, [
    (0, num(lambda t: t['m']), [
        E('{{eval:floor(n/2)}}', num(fl),
          "L'aire n'est pas le double du côté : cherche un nombre qui, multiplié par lui-même, donne à peu près ${{n}}$.",
          'La moitié de n',
          garde='(floor(n/2)-m)*(floor(n/2)-(m+1))!=0', repli=1, tape=lambda t: str(fl(t))),
        E('{{eval:m-1}}', num(lambda t: t['m'] - 1),
          "Ton nombre est trop petit : il y a un entier plus proche du côté. Compare les carrés avec ${{n}}$.",
          'Un entier trop bas', tape=lambda t: str(t['m'] - 1)),
        E('{{eval:m+1}}', num(lambda t: t['m'] + 1),
          "Ton nombre est trop grand pour la borne de gauche : son carré dépasse déjà ${{n}}$.",
          'Borne de droite à gauche', tape=lambda t: str(t['m'] + 1)),
    ]),
    (1, num(lambda t: t['m'] + 1), [
        E('{{eval:floor(n/2)+1}}', num(lambda t: fl(t) + 1),
          "L'aire n'est pas le double du côté : cherche un nombre qui, multiplié par lui-même, dépasse ${{n}}$.",
          'La moitié de n, plus 1',
          garde='(floor(n/2)-m)*(floor(n/2)-(m+1))!=0', repli=1, tape=lambda t: str(fl(t) + 1)),
        E('{{m}}', num(lambda t: t['m']),
          "Ton nombre est trop petit pour la borne de droite : son carré ne dépasse pas ${{n}}$.",
          'Borne de gauche à droite', tape=lambda t: str(t['m'])),
        E('{{eval:m+2}}', num(lambda t: t['m'] + 2),
          "Ton nombre est trop grand : il y a un entier plus proche du côté. Compare les carrés avec ${{n}}$.",
          'Un entier trop haut', tape=lambda t: str(t['m'] + 2)),
    ]),
])}
SPEC_TIRAGES['207d451a'] = {1: [dict(m=4, n=20, r=4)]}
SPEC_KEYS['207d451a'] = {1: ['m', 'n', 'r']}

# ---------------------------------------------------------------------------------------------
# 4df558f0 : √(a²) (v1) et √((−a)²) (v2), a = 2..50 (variable partagée)
# ---------------------------------------------------------------------------------------------
T_A = [{'a': a} for a in R(2, 50)]
M_RAC_NEG = "Une racine carrée n'est jamais négative."
M_RAC_SQ = "Tu as calculé le carré : la racine carrée fait l'inverse, elle défait le carré."
M_RAC_HALF = "La racine carrée n'est pas la moitié : c'est l'opération qui défait le carré."
M_RAC_DBL = "La racine carrée n'est pas le double : c'est l'opération qui défait le carré."
LOTS['4df558f0'] = {
    1: (T_A, [(0, num(lambda t: t['a']), [
        E('{{eval:a^2}}', num(lambda t: t['a'] ** 2), M_RAC_SQ, 'Carré au lieu de la racine',
          tape=lambda t: str(t['a'] ** 2)),
        E('{{eval:a^2/2;d}}', num(lambda t: Fr(t['a'] ** 2, 2)), M_RAC_HALF, 'Racine prise pour la moitié',
          garde='a!=2', repli=0, tape=lambda t: dec(Fr(t['a'] ** 2, 2))),
        E('{{eval:2*a}}', num(lambda t: 2 * t['a']), M_RAC_DBL, 'Racine prise pour le double',
          garde='(a-2)*(a-4)!=0', repli=0, tape=lambda t: str(2 * t['a'])),
    ])]),
    2: (T_A, [(0, num(lambda t: t['a']), [
        E('{{eval:-a}}', num(lambda t: -t['a']), M_RAC_NEG, 'Résultat négatif', tape=lambda t: str(-t['a'])),
        E('{{eval:a^2}}', num(lambda t: t['a'] ** 2), M_RAC_SQ, 'Carré au lieu de la racine',
          tape=lambda t: str(t['a'] ** 2)),
        E('{{eval:a^2/2;d}}', num(lambda t: Fr(t['a'] ** 2, 2)), M_RAC_HALF, 'Racine prise pour la moitié',
          garde='a!=2', repli=0, tape=lambda t: dec(Fr(t['a'] ** 2, 2))),
    ])]),
}
SPEC_TIRAGES['4df558f0'] = {1: [dict(a=7)], 2: [dict(a=7)]}
SPEC_KEYS['4df558f0'] = {1: ['a'], 2: ['a']}

# ---------------------------------------------------------------------------------------------
# 8b6f9e98 : instruction conditionnelle
# ---------------------------------------------------------------------------------------------
T_8B1 = []
for t in tirages(a=R(5, 15), b=R(1, 9), o=R(-4, 4)):
    t['n'] = t['a'] + t['o']
    t['r1'] = 2 * t['n']
    t['r2'] = t['n'] - t['b']
    T_8B1.append(t)
j1 = lambda t: t['r1'] if t['n'] < t['a'] else t['r2']
wrong1 = lambda t: t['r2'] if t['n'] < t['a'] else t['r1']

T_8B2 = []
for t in tirages(a=R(10, 15), b=R(4, 9), c=R(6, 9), d=R(2, 9), n=R(3, 20)):
    t['m'] = t['n'] - t['b'] if t['n'] > t['a'] else t['n']
    t['p'] = t['m'] + t['d']
    t['r'] = t['p'] if t['m'] < t['c'] else t['m']
    t['q'] = t['p'] if t['n'] < t['c'] else t['m']
    if t['q'] != t['r']:
        T_8B2.append(t)

LOTS['8b6f9e98'] = {
    1: (T_8B1, [(0, num(j1), [
        E('{{if:n<a|{{r2}}|{{r1}}}}', num(wrong1),
          "Vérifie le test : c'est lui qui décide de l'instruction à suivre pour le nombre saisi.",
          'Mauvaise branche', tape=lambda t: str(wrong1(t))),
        E('{{n}}', num(lambda t: t['n']),
          "Le programme modifie le nombre, que l'on suive « alors » ou « sinon » : le lutin ne dit pas le nombre saisi.",
          'Nombre saisi recopié', tape=lambda t: str(t['n'])),
        E('{{eval:2*n-b}}', num(lambda t: 2 * t['n'] - t['b']),
          "Une seule des deux branches est suivie : « alors » ou « sinon », jamais les deux.",
          'Les deux branches appliquées', garde='n!=b', repli=0, tape=lambda t: str(2 * t['n'] - t['b'])),
    ])]),
    2: (T_8B2, [(0, num(lambda t: t['r']), [
        E('{{q}}', num(lambda t: t['q']),
          "Le second « si » teste le nombre obtenu après le premier « si », pas le nombre saisi.",
          'Second test sur le nombre saisi', tape=lambda t: str(t['q'])),
        E('{{n}}', num(lambda t: t['n']),
          "Au moins une instruction s'applique : le lutin ne dit pas le nombre saisi.",
          'Nombre saisi recopié', garde='(n-r)*(n-q)!=0', repli=0, tape=lambda t: str(t['n'])),
        # « les deux si appliqués sans test » (n − b + d) est TOUJOURS la bonne réponse : la condition q != r
        # force n > a et n − b < c <= n, donc les deux « si » s'exécutent. Remplacée par l'oubli du premier « si ».
        E('{{eval:n+d}}', num(lambda t: t['n'] + t['d']),
          "Le premier « si » modifie le nombre avant le second : n'oublie pas cette étape.",
          'Premier « si » oublié', tape=lambda t: str(t['n'] + t['d'])),
    ])]),
    3: (tirages(a=R(11, 49)), [(0, num(lambda t: t['a']), [
        E('{{eval:a-1}}', num(lambda t: t['a'] - 1),
          "Avec ce nombre, le lutin dit « Trop petit » : relis les deux tests.", 'Un de moins',
          tape=lambda t: str(t['a'] - 1)),
        E('{{eval:a+1}}', num(lambda t: t['a'] + 1),
          "Avec ce nombre, le lutin dit « Trop grand » : relis les deux tests.", 'Un de plus',
          tape=lambda t: str(t['a'] + 1)),
    ])]),
}
SPEC_TIRAGES['8b6f9e98'] = {
    1: [dict(a=10, b=3, o=-3, n=7, r1=14, r2=4), dict(a=10, b=3, o=2, n=12, r1=24, r2=9)],
    2: [dict(a=12, b=7, c=9, d=5, n=15, m=8, p=13, r=13, q=8)],
    3: [dict(a=23)],
}
SPEC_KEYS['8b6f9e98'] = {1: ['a', 'b', 'o'], 2: ['a', 'b', 'c', 'd', 'n'], 3: ['a']}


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
