"""Ajoute les erreurs prévues (et leurs specs) aux 3 modèles publiés repris dans les séries du chapitre
« Relier deux grandeurs : la notion de fonction » de 5e : ef117fcd (v0, v1 : 4 cases chacune), 832df844 (v0 : 1 case ;
v1 : 2 cases), b9e88a6e (v2 : 2 cases). Chantier series-5e-fonctions, erreurs validées par David le 2026-12-22
(phase 0 du lot), avec la consigne de 832df844 v0 corrigée (« atteint » au lieu de « dépasse », écart V355).

Source : l'instantané de prod `scripts/questions/5e-series-fonctions-publies/` ; sortie :
`scripts/questions/5e-series-fonctions-erreurs/`.

Seuls changent : `expectedErrors` des cases ciblées, les `testSpecs` (une spec `incorrect` par erreur prévue, avec
son message) et, pour 832df844 v0 seulement, l'énoncé et la seconde étape de la correction. Chaque erreur est écrite
une fois en expression, `verifier()` parcourt TOUS les tirages ; une garde `{{if:garde|erreur|repli}}` reprend une
erreur précédente de la case (doublon inerte) quand l'erreur tomberait sur la bonne réponse ou sur une autre erreur.

Usage : python3 docs/wip/questions/series-5e-fonctions-erreurs.py
"""
import copy
import itertools
import json
import os
import sys
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/5e-series-fonctions-publies'
SORTIE = 'scripts/questions/5e-series-fonctions-erreurs'

R = lambda a, b: list(range(a, b + 1))


def ev(expr, t):
    env = {k: Fr(v) for k, v in t.items()}
    return Fr(eval(expr, {'__builtins__': {}, 'min': min, 'abs': abs}, env))


def G(cond, oui, non):
    return '{{if:' + cond + '|' + oui + '|' + non + '}}'


class Err:
    def __init__(self, label, expr, msg, gardes=()):
        self.label, self.expr, self.msg, self.gardes = label, expr, msg, list(gardes)

    def gabarit(self):
        t = '{{eval:' + self.expr + '}}'
        for cond, repli in reversed(self.gardes):
            t = G(cond, t, '{{eval:' + repli + '}}')
        return t

    def val(self, t):
        for cond, repli in self.gardes:
            if not ev_cond(cond, t):
                return ev(repli, t), True
        return ev(self.expr, t), False


def ev_cond(c, t):
    env = {k: Fr(v) for k, v in t.items()}
    return bool(eval(c, {'__builtins__': {}}, env))


# id8 -> [(vi, tirages, [(case, juste, [Err])], variables de spec)]
CIBLES = {}

# --- ef117fcd v0 : tulipes à a €, livraison b € ; x1 1..3, x2 4..6, x3 7..9, x4 = 10 ; réponse a·x + b ---------
M_LIV = "Tu as oublié la livraison : elle se paie une fois, et s'ajoute au prix des tulipes."
M_LIV_X = "Tu as fait payer la livraison pour chaque tulipe : elle ne se paie qu'une fois."
M_ECH = "Tu as échangé les deux prix : on multiplie le prix d'une tulipe par le nombre de tulipes, puis on ajoute la livraison."


def e_tulipes(x):
    return [Err('Livraison oubliée', f'a*{x}', M_LIV),
            Err('Livraison payée par tulipe', f'(a+b)*{x}', M_LIV_X, [(f'{x}!=1', f'a*{x}')]),
            Err('Prix échangés', f'b*{x}+a', M_ECH, [(f'({x}-1)*(a-b)!=0', f'a*{x}'),
                                                       (f'a*{x}!=b*{x}+a', f'(a+b)*{x}')])]


T_EF0 = [{'a': a, 'b': b, 'x1': x1, 'x2': x2, 'x3': x3, 'x4': 10} for a in R(2, 5) for b in R(3, 8)
         for x1 in R(1, 3) for x2 in R(4, 6) for x3 in R(7, 9)]
# --- ef117fcd v1 : programme × a puis − b ; entrées 0, 1, x3 (3..6), 10 ; réponse a·x − b ----------------------
M_ORD = "Tu as fait les deux étapes dans l'autre ordre : le programme multiplie d'abord par {{a}}, puis soustrait {{b}}."
M_SOUS = "Tu as oublié la seconde étape : il faut encore soustraire {{b}} au résultat."
M_AJ = "Tu as ajouté {{a}} au lieu de multiplier par {{a}}."


def e_prog(x):
    return [Err('Ordre inversé', f'({x}-b)*a', M_ORD),
            Err('Soustraction oubliée', f'a*{x}', M_SOUS),
            Err('Ajouté au lieu de multiplié', f'{x}+a-b', M_AJ, [(f'({x}+a-b-a*{x})*({x}+a-b-({x}-b)*a)!=0', f'a*{x}')])]


T_EF1 = [{'a': a, 'b': b, 'x3': x3} for a in R(2, 5) for b in R(3, 9) for x3 in R(3, 6)]
CIBLES['ef117fcd'] = [
    (0, T_EF0, [(k, f'a*{x}+b', e_tulipes(x)) for k, x in enumerate(['x1', 'x2', 'x3', 'x4'])],
     ['a', 'b', 'x1', 'x2', 'x3']),
    (1, T_EF1, [(k, f'a*{x}-b', e_prog(x)) for k, x in enumerate(['0', '1', 'x3', '10'])], ['a', 'b', 'x3']),
]

# --- 832df844 v0 : température qui monte ; elle atteint s au bout de k min (k 2..5) ------------------------------
T_83_0 = []
for y0 in R(2, 4):
    for ds in itertools.product([1, 2], repeat=6):
        ys = [y0]
        for d in ds:
            ys.append(ys[-1] + d)
        for k in R(2, 5):
            T_83_0.append({'y0': y0, **{f'd{j + 1}': ds[j] for j in range(6)}, 'k': k, 's': ys[k]})
CIBLES['832df844'] = [
    (0, T_83_0, [(0, 'k', [
        Err('Ordonnée donnée', 's', "Tu as donné une température : la durée se lit sur l'axe horizontal."),
        Err('Une minute trop tôt', 'k-1', "Une graduation trop tôt : à ce moment, la courbe est encore sous la"
            " ligne horizontale de la température demandée."),
        Err('Une minute trop tard', 'k+1', "Une graduation trop tard : la courbe atteint déjà cette température un peu"
            " avant."),
    ])], ['y0', 'd1', 'd2', 'd3', 'd4', 'd5', 'd6', 'k']),
    # v1 : fusée, h 10..14, dd 1..2 ; s = h − dd², au-dessus de s de 3 − dd à 3 + dd
    (1, [{'h': h, 'dd': dd, 's': h - dd * dd, 'x1': 3 - dd, 'x2': 3 + dd} for h in R(10, 14) for dd in R(1, 2)], [
        (0, 'x1', [
            Err('Début du vol', '0', "C'est l'instant du lancement : à ce moment, la fusée est sous la ligne"
                " horizontale de la hauteur demandée."),
            Err('Sommet', '3', "C'est l'instant où la fusée est la plus haute : elle dépasse déjà la hauteur demandée"
                " avant."),
            Err('Hauteur recopiée', 's', "Tu as donné une hauteur : les instants se lisent sur l'axe horizontal."),
        ]),
        (1, 'x2', [
            Err('Sommet', '3', "C'est l'instant où la fusée est la plus haute : elle reste au-dessus de la hauteur"
                " demandée encore un moment après."),
            Err('Fin du vol', '6', "C'est la fin du graphique : la fusée est déjà redescendue sous la hauteur demandée.",
                [('s!=6', '3')]),
            Err('Hauteur recopiée', 's', "Tu as donné une hauteur : les instants se lisent sur l'axe horizontal.",
                [('s!=6', '3')]),
        ]),
    ], ['h', 'dd']),
]

# --- b9e88a6e v2 : longueur p (3..12), largeur q (2..9), p > q ; sorties 2(p + q) puis pq ------------------------
CIBLES['b9e88a6e'] = [
    (2, [{'p': p, 'q': q} for p in R(3, 12) for q in R(2, 9) if p > q], [
        (0, '2*(p+q)', [
            Err('× 2 oublié', 'p+q', "Tu as seulement ajouté les deux nombres : le programme multiplie ensuite la somme"
                " par 2."),
            Err('Sorties échangées', 'p*q', "C'est la seconde sortie : le lutin dit d'abord 2 × (longueur + largeur).",
                [('p*q!=2*(p+q)', 'p+q')]),
            Err('Priorités', '2*p+q', "Tu as multiplié seulement la longueur par 2 : les parenthèses font calculer la"
                " somme d'abord."),
        ]),
        (1, 'p*q', [
            Err('Somme', 'p+q', "Tu as ajouté les deux nombres : la seconde sortie est leur produit."),
            Err('Sorties échangées', '2*(p+q)', "C'est la première sortie : le lutin dit ensuite longueur × largeur.",
                [('p*q!=2*(p+q)', 'p+q')]),
            Err('Double', '2*p*q', "Tu as multiplié par 2 : la seconde sortie est seulement longueur × largeur."),
        ]),
    ], ['p', 'q']),
]


def verifier():
    soucis = 0
    for tid, lots in CIBLES.items():
        for vi, ts, cases, _ in lots:
            for ci, juste, errs in cases:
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
                                    print('SOUCI repli', tid, vi, ci, x.label, t, j, v, vals)
                        elif v == j or v in vals:
                            soucis += 1
                            if soucis < 25:
                                print('SOUCI', tid, vi, ci, x.label, t, j, v, vals)
                        vals.append(v)
                print(f'  {tid} v{vi} case {ci} : {len(ts)} tirages ; gardes déclenchées : {replis}')
    print('soucis :', soucis)
    return soucis


def tape(q):
    q = Fr(q)
    assert q.denominator == 1
    return str(q.numerator)


def resoudre(msg, t):
    for k, v in t.items():
        msg = msg.replace('{{' + k + '}}', str(v))
    return msg


MESSAGES = {}   # (id8, vi, case, label) -> message « obtenu » du juge, s'il réécrit le message

# 832df844 v0 : « atteint » (V355)
ANCIEN_83 = "À partir de combien de minutes la température dépasse-t-elle ${{s}}$ dizaines de degrés ?"
NEUF_83 = "Au bout de combien de minutes la température atteint-elle ${{s}}$ dizaines de degrés ?"
ANCIEN_83_PAS = "Elle dépasse ${{s}}$ dizaines de degrés à partir de $\\textcolor{{{color:primary.0}}}{{{k}}}$ min."
NEUF_83_PAS = ("Elle atteint ${{s}}$ dizaines de degrés au bout de $\\textcolor{{{color:primary.0}}}{{{k}}}$ min, puis la"
               " dépasse.")
ANCIEN_83_CASE = "À partir de $?$ min"
NEUF_83_CASE = "Au bout de $?$ min"


def corriger_832(neuf):
    v = neuf['variations'][0]
    for a, b in ((ANCIEN_83, NEUF_83), (ANCIEN_83_CASE, NEUF_83_CASE)):
        assert v['statement'].count(a) == 1, a
        v['statement'] = v['statement'].replace(a, b)
    steps = v['correction']['steps']
    assert steps[1] == ANCIEN_83_PAS, steps[1]
    steps[1] = NEUF_83_PAS


def appliquer():
    os.makedirs(SORTIE, exist_ok=True)
    for tid, lots in CIBLES.items():
        m = json.load(open(os.path.join(SOURCE, tid + '.json'), encoding='utf-8'))
        neuf = copy.deepcopy(m)
        if tid == '832df844':
            corriger_832(neuf)
        for vi, ts, cases, cles in lots:
            v = neuf['variations'][vi]
            # tirage de spec : le premier sans garde déclenchée
            t = next(t for t in ts if all(not x.val(t)[1] for _, _, errs in cases for x in errs))
            justes = [None] * len(v['blanks'])
            for ci, juste, _ in cases:
                justes[ci] = tape(ev(juste, t))
            assert None not in justes, (tid, vi)
            var = {k: str(t[k]) for k in cles}
            for ci, juste, errs in cases:
                b = v['blanks'][ci]
                assert not b.get('expectedErrors'), (tid, vi, ci)
                b['expectedErrors'] = [{'label': x.label, 'answer': x.gabarit(), 'message': x.msg} for x in errs]
                for x in errs:
                    rep = list(justes)
                    rep[ci] = tape(x.val(t)[0])
                    neuf['testSpecs'].append({
                        'answers': rep,
                        'expected': {'status': 'incorrect',
                                     'expectedErrorMessage': MESSAGES.get((tid, vi, ci, x.label), resoudre(x.msg, t))},
                        'variables': var,
                        'description': f'Erreur prévue : {x.label} (case {ci + 1})', 'variationIndex': vi})
        with open(os.path.join(SORTIE, tid + '.json'), 'w', encoding='utf-8') as f:
            json.dump(neuf, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print(len(CIBLES), 'modèles écrits dans', SORTIE)


if __name__ == '__main__':
    if verifier():
        sys.exit(1)
    appliquer()
