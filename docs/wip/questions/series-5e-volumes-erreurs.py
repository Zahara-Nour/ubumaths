"""Ajoute les erreurs prévues (et leurs specs) aux 7 modèles publiés repris dans les séries du chapitre « Mesurer ce
que contient un solide : les volumes » de 5e : 0761124d (v0, v2), b79d4cb7 (v0 à v4), 355bd41a (v0 à v7), 9dea9199
(v0, v1), 8db109a5 (v0, v1), 28d7ad74 (v0, v1), 55b26d32 (v0). Chantier series-5e-volumes, erreurs validées par David le
2026-12-22 (phase 0 du lot).

Source : l'instantané de prod `scripts/questions/5e-series-volumes-publies/` ; sortie :
`scripts/questions/5e-series-volumes-erreurs/`. Seuls changent `expectedErrors` des cases ciblées et les `testSpecs`
(une spec `incorrect` par erreur, avec son message). `verifier()` parcourt TOUS les tirages ; une garde
`{{if:condition|erreur|repli}}` reprend une erreur précédente de la case (doublon inerte) quand l'erreur tomberait sur
la bonne réponse ou sur une autre erreur.

Usage : python3 docs/wip/questions/series-5e-volumes-erreurs.py
"""
import copy
import json
import os
import sys
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/5e-series-volumes-publies'
SORTIE = 'scripts/questions/5e-series-volumes-erreurs'


def R(a, b):
    return list(range(a, b + 1))


def E(label, expr, msg, garde=None, repli=None, pi=False):
    """garde : condition sous laquelle l'erreur s'applique ; sinon le repli. pi : la réponse porte π."""
    return {'label': label, 'expr': expr, 'msg': msg, 'garde': garde, 'repli': repli, 'pi': pi}


CIBLES = []   # (id8, variation, tirages, expression juste, la réponse porte π, erreurs)

# --- 0761124d : cube, piscine -----------------------------------------------------------------------------------
CIBLES.append(('0761124d', 0, [{'a': a} for a in R(2, 12)], 'a*a*a', False, [
    E("Aire d'une face", 'a*a', r"C'est l'aire d'une face : multiplie encore une fois par l'arête."),
    E('Triple', '3*a', r"Tu as additionné trois fois l'arête : le volume est arête $\times$ arête $\times$ arête.",
      'a!=3', 'a*a'),
    E('Aire des six faces', '6*a*a', r"C'est l'aire des six faces du cube : le volume est arête $\times$ arête"
      r" $\times$ arête.", 'a!=6', 'a*a')]))
CIBLES.append(('0761124d', 2, [{'L': L, 'l': l, 'h': h} for L in R(6, 25) for l in R(3, 12) for h in R(1, 3) if l < L],
               'L*l*h', False, [
    E('Somme', 'L+l+h', r"Tu as additionné les dimensions : le volume d'un pavé est le **produit** des trois."),
    E('Aire du fond', 'L*l', r"C'est l'aire du fond de la piscine : multiplie encore par la profondeur.", 'h!=1',
      'L+l+h'),
    E('Aire des six faces', '2*(L*l+l*h+L*h)', r"C'est l'aire des six faces du pavé : le volume est longueur $\times$"
      r" largeur $\times$ hauteur.", 'L*l*h!=2*(L*l+l*h+L*h)', 'L+l+h')]))

# --- b79d4cb7 : m³, dm³, cm³ ------------------------------------------------------------------------------------
TA = [{'a': a} for a in R(1, 9)]
F10 = r"$10$ est le facteur des longueurs : pour des volumes, on passe d'une unité à la suivante avec $1\,000$."
F100 = r"$100$ est le facteur des aires : pour des volumes, on passe d'une unité à la suivante avec $1\,000$."
PLUS_GRANDE = r"L'unité d'arrivée est plus grande : il en faut moins, on divise."
PLUS_PETITE = r"L'unité d'arrivée est plus petite : il en faut plus, on multiplie."
DIV = [E('Facteur 10', 'a/10', F10), E('Facteur 100', 'a/100', F100), E('Sens inverse', 'a*1000', PLUS_GRANDE)]
MUL = [E('Facteur 10', 'a*10', F10), E('Facteur 100', 'a*100', F100), E('Sens inverse', 'a/1000', PLUS_PETITE)]
CIBLES.append(('b79d4cb7', 0, TA, 'a/1000', False, DIV))
CIBLES.append(('b79d4cb7', 1, TA, 'a/1000000', False, [
    E('Une seule étape', 'a/1000', r"Tu as converti en décimètres cubes seulement : divise encore par $1\,000$."),
    E('Facteurs des aires', 'a/10000', F100),
    E('Facteurs des longueurs', 'a/100', F10)]))
CIBLES.append(('b79d4cb7', 2, TA, 'a*1000', False, MUL))
CIBLES.append(('b79d4cb7', 3, TA, 'a*1000', False, MUL))
CIBLES.append(('b79d4cb7', 4, TA, 'a/1000', False, DIV))

# --- 355bd41a : volumes et contenances --------------------------------------------------------------------------
G_M3 = r"$1~\unit{m^3} = 1\,000~\unit{L}$, car un mètre cube contient $1\,000$ décimètres cubes."
G_CM3 = r"$1~\unit{L} = 1\,000~\unit{cm^3}$, car un décimètre cube contient $1\,000$ centimètres cubes."
EG_L = r"$1~\unit{dm^3} = 1~\unit{L}$ : le nombre ne change pas."
EG_ML = r"$1~\unit{cm^3} = 1~\unit{mL}$ : le nombre ne change pas."


def lies(op, regle):
    return [E('Facteur 100', f'a{op}100', 'Tu as utilisé le facteur 100. ' + regle),
            E('Facteur 10', f'a{op}10', 'Tu as utilisé le facteur 10. ' + regle),
            E('Nombre recopié', 'a', 'Ces deux unités ne sont pas égales. ' + regle)]


def egales(regle):
    return [E('Multiplié par 1 000', 'a*1000', 'Tu as multiplié par 1 000. ' + regle),
            E('Divisé par 1 000', 'a/1000', 'Tu as divisé par 1 000. ' + regle),
            E('Multiplié par 10', 'a*10', 'Tu as multiplié par 10. ' + regle)]


for vi, juste, errs in ((0, 'a*1000', lies('*', G_M3)), (1, 'a/1000', lies('/', G_M3)), (2, 'a', egales(EG_L)),
                        (3, 'a', egales(EG_L)), (4, 'a', egales(EG_ML)), (5, 'a', egales(EG_ML)),
                        (6, 'a/1000', lies('/', G_CM3)), (7, 'a*1000', lies('*', G_CM3))):
    CIBLES.append(('355bd41a', vi, TA, juste, False, errs))

# --- 9dea9199 : prisme droit ------------------------------------------------------------------------------------
CIBLES.append(('9dea9199', 0, [{'B': B, 'h': h} for B in R(5, 60) for h in R(2, 15)], 'B*h', False, [
    E('Somme', 'B+h', r"Tu as additionné : le volume est l'aire de la base **multipliée** par la hauteur."),
    E('Aire de la base recopiée', 'B', r"C'est l'aire de la base : multiplie-la par la hauteur."),
    E('Moitié en trop', 'B*h/2', r"Tu as divisé par 2 : l'aire de la base est déjà donnée, il suffit de la multiplier par"
      r" la hauteur.", '(h-2)*(B*h-2*B-2*h)!=0', 'B')]))
CIBLES.append(('9dea9199', 1, [{'a': a, 'b': b, 'h': h} for a in R(2, 12) for b in R(2, 12) for h in R(2, 12)
                               if a * b % 2 == 0 and a != b], 'a*b/2*h', False, [
    E('Moitié oubliée', 'a*b*h', r"Tu as oublié la moitié : l'aire d'un triangle rectangle est la moitié du produit des"
      r" côtés de l'angle droit."),
    E('Aire de la base seule', 'a*b/2', r"C'est l'aire de la base : multiplie-la par la hauteur du prisme."),
    E('Somme au lieu du produit', '(a+b)/2*h', r"Tu as additionné les deux côtés de l'angle droit : pour une aire, on"
      r" les multiplie.", 'a*b!=(a+b)*h', 'a*b*h')]))

# --- 8db109a5 : aire exacte d'un disque -------------------------------------------------------------------------
PERIM = r"C'est le périmètre du disque : l'aire est $\pi \times R \times R$."
CARRE = r"Tu n'as utilisé le rayon qu'une fois : l'aire est $\pi \times R \times R$."
SANS_PI = r"On demande la valeur exacte : garde $\pi$ dans le résultat."
DIAM = r"Tu as pris le diamètre pour le rayon : le rayon est la moitié du diamètre."
CIBLES.append(('8db109a5', 0, [{'r': r} for r in R(2, 10)], 'r*r', True, [
    E('Un seul rayon', 'r', CARRE, pi=True),
    E('Périmètre', '2*r', PERIM, 'r!=2', 'r', pi=True),
    E('Sans π', 'r*r', SANS_PI)]))
CIBLES.append(('8db109a5', 1, [{'r': r, 'd': 2 * r} for r in R(2, 10)], 'r*r', True, [
    E('Diamètre pour rayon', 'd*d', DIAM, pi=True),
    E('Périmètre', 'd', PERIM, 'r!=2', 'd*d', pi=True),
    E('Sans π', 'r*r', SANS_PI)]))

# --- 28d7ad74 et 55b26d32 : π ≈ 3,14 ----------------------------------------------------------------------------
RAYONS = (1, 2, 3, 5, 10)
DIAM_R = r"Tu as utilisé le diamètre : c'est le rayon, déjà donné, qui entre dans la formule."


def disque(diam):
    return [E('Diamètre pour rayon', '1256*r*r/100', diam),
            E('Périmètre', '628*r/100', PERIM, 'r!=2', '1256*r*r/100'),
            E('Un seul rayon', '314*r/100', CARRE, 'r!=1', '1256*r*r/100')]


CIBLES.append(('28d7ad74', 0, [{'r': r} for r in RAYONS], '314*r*r/100', False, disque(DIAM_R)))
CIBLES.append(('28d7ad74', 1, [{'r': r, 'd': 2 * r} for r in RAYONS], '314*r*r/100', False, disque(DIAM)))
CIBLES.append(('55b26d32', 0, [{'r': r, 'h': h} for r in RAYONS for h in R(2, 10)], '314*r*r*h/100', False, [
    E('Diamètre pour rayon', '1256*r*r*h/100', DIAM_R),
    E('Un seul rayon', '314*r*h/100', r"Tu n'as utilisé le rayon qu'une fois : l'aire de la base est"
      r" $\pi \times R \times R$.", 'r!=1', '1256*r*r*h/100'),
    E('Périmètre de la base', '628*r*h/100', r"Tu as calculé $2 \times \pi \times R \times h$ : c'est le périmètre de la"
      r" base multiplié par la hauteur. Prends l'aire de la base.", 'r!=2', '1256*r*r*h/100')]))


def ev(expr, t):
    return eval(expr, {'__builtins__': {}}, {k: Fr(v) for k, v in t.items()})


def valeur(x, t):
    """(valeur, porte π), et True si le repli a joué."""
    if x['garde'] and not ev(x['garde'], t):
        return (ev(x['repli'], t), x['pi']), True
    return (ev(x['expr'], t), x['pi']), False


def verifier():
    soucis = 0
    for tid, vi, ts, juste, pi, errs in CIBLES:
        replis = [0] * len(errs)
        for t in ts:
            j, vals = (ev(juste, t), pi), []
            for k, x in enumerate(errs):
                w, repli = valeur(x, t)
                replis[k] += repli
                if w == j or (w in vals) != repli:
                    soucis += 1
                    if soucis < 20:
                        print('SOUCI', tid, vi, x['label'], t, j, w, vals)
                vals.append(w)
        print(f'  {tid} v{vi} : {len(ts)} tirages ; replis : {replis}')
    print('soucis :', soucis)
    return soucis


def gabarit(x):
    def g(expr):
        return '{{eval:' + expr + ';d}}'
    corps = g(x['expr'])
    if x['garde']:
        corps = '{{if:' + x['garde'] + '|' + corps + '|' + g(x['repli']) + '}}'
    return corps + (r'\pi' if x['pi'] else '')


def tape(w):
    q, pi = w
    n = q * 10 ** 6
    assert n.denominator == 1, q
    return f'{int(n) / 10 ** 6:.6f}'.rstrip('0').rstrip('.').replace('.', ',') + (r'\pi' if pi else '')


def appliquer():
    os.makedirs(SORTIE, exist_ok=True)
    for tid in dict.fromkeys(c[0] for c in CIBLES):
        m = json.load(open(os.path.join(SOURCE, tid + '.json'), encoding='utf-8'))
        neuf = copy.deepcopy(m)
        for (_, vi, ts, juste, pi, errs) in (c for c in CIBLES if c[0] == tid):
            b = neuf['variations'][vi]['blanks']
            assert len(b) == 1 and not b[0].get('expectedErrors'), (tid, vi)
            b[0]['expectedErrors'] = [{'label': x['label'], 'answer': gabarit(x), 'message': x['msg']} for x in errs]
            t = next(t for t in ts[len(ts) // 2:] + ts if not any(valeur(x, t)[1] for x in errs))
            for x in errs:
                neuf['testSpecs'].append({
                    'answers': [tape(valeur(x, t)[0])],
                    'expected': {'status': 'incorrect', 'expectedErrorMessage': x['msg']},
                    'variables': {k: str(v) for k, v in t.items()},
                    'description': 'Erreur prévue : ' + x['label'], 'variationIndex': vi})
        # contrôle : rien d'autre ne change
        temoin = copy.deepcopy(neuf)
        for v in temoin['variations']:
            for b in v['blanks']:
                b.pop('expectedErrors', None)
        ref = copy.deepcopy(m)
        for v in ref['variations']:
            for b in v['blanks']:
                b.pop('expectedErrors', None)
        temoin['testSpecs'] = temoin['testSpecs'][:len(m['testSpecs'])]
        assert temoin == ref, tid
        with open(os.path.join(SORTIE, tid + '.json'), 'w', encoding='utf-8') as f:
            json.dump(neuf, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print('modèles écrits dans', SORTIE)


if __name__ == '__main__':
    if verifier():
        sys.exit(1)
    appliquer()
