"""Ajoute les erreurs prévues (et leurs specs) aux 4 modèles publiés repris dans les séries du chapitre « Construire en
pointe : pyramides et cônes » de 4e : 0ea43bcd (v3), 235df57a (v4, v5), 6a770d04 (v2, v4, v5), 35002b15 (v2, v4).
Chantier series-4e-espace, erreurs validées par David le 2026-12-23 (phase 0 du lot).

Source : l'instantané de prod `scripts/questions/4e-series-espace-publies/` ; sortie :
`scripts/questions/4e-series-espace-erreurs/`. Seuls changent `expectedErrors` des cases ciblées et les `testSpecs`
(une spec `incorrect` par erreur, avec son message). `verifier()` parcourt TOUS les tirages ; une garde
`{{if:condition|erreur|repli}}` reprend une erreur précédente de la case (doublon inerte) quand l'erreur tomberait sur
la bonne réponse ou sur une autre erreur.

Usage : python3 docs/wip/questions/series-4e-espace-erreurs.py
"""
import copy
import json
import os
import sys
from fractions import Fraction as Fr
from math import pi

SOURCE = 'scripts/questions/4e-series-espace-publies'
SORTIE = 'scripts/questions/4e-series-espace-erreurs'


def R(a, b):
    return list(range(a, b + 1))


def E(label, expr, msg, garde=None, repli=None):
    """expr : 'a*b', ou un couple (Python, gabarit) pour une valeur arrondie ou qui dépend du cas tiré.
    garde : condition sous laquelle l'erreur s'applique ; sinon le repli."""
    return {'label': label, 'expr': expr, 'msg': msg, 'garde': garde, 'repli': repli}


CIBLES = []   # (id8, variation, tirages, [(expression juste, erreurs) par case])

# --- 0ea43bcd v3 : faces, arêtes et sommets d'une pyramide dont la base a n côtés ---------------------------------
CIBLES.append(('0ea43bcd', 3, [{'n': n} for n in R(3, 8)], [
    ('n+1', [
        E('Base oubliée', 'n', r"Tu as compté les faces latérales : ajoute la base."),
        E('Comme un prisme', 'n+2', r"Un prisme a deux bases, une pyramide n'en a qu'une."),
        E('Deux faces par côté', '2*n', r"Il n'y a qu'une face latérale par côté de la base, plus la base.")]),
    ('2*n', [
        E('Base seule', 'n', r"Tu n'as compté qu'une partie des arêtes : il y en a autour de la base, et d'autres qui"
          r" montent au sommet."),
        E('Une seule arête en plus', 'n+1', r"Une arête monte au sommet depuis **chaque** sommet de la base."),
        E('Comme un prisme', '3*n', r"C'est le nombre d'arêtes d'un prisme : une pyramide n'a pas de seconde base.")]),
    ('n+1', [
        E('Sommet oublié', 'n', r"Tu as compté les sommets de la base : ajoute la pointe de la pyramide."),
        E('Comme un prisme', '2*n', r"C'est le nombre de sommets d'un prisme : une pyramide n'a qu'une base et une"
          r" pointe."),
        E('Un sommet de trop', 'n+2', r"Tu as un sommet de trop : il y a ceux de la base, et une seule pointe.")])]))

# --- 235df57a v4 : longueur du rectangle d'un patron de cylindre, au dixième --------------------------------------
P_RECT = ('Fr(round(20*PI*r))/10', r'round(10*(2*\pi*r))/10')
CIBLES.append(('235df57a', 4, [{'r': r, 'h': h} for r in R(2, 10) for h in R(2, 10)], [
    (P_RECT, [
        E('Diamètre', '2*r', r"C'est le diamètre du disque : le rectangle s'enroule autour, il faut le périmètre."),
        E('Moitié du périmètre', ('Fr(round(10*PI*r))/10', r'round(10*(\pi*r))/10'),
          r"C'est la moitié du tour du disque : le périmètre est $2 \times \pi \times r$."),
        E('Aire du disque', ('Fr(round(10*PI*r*r))/10', r'round(10*(\pi*r^2))/10'),
          r"C'est l'aire du disque : on cherche une longueur, son périmètre.", 'r!=2', '2*r')])]))


def selon(w0, w1, w2):
    """Une dimension qui dépend de la face grise (w) : (Python, gabarit)."""
    return (f'({w0} if w==0 else {w1} if w==1 else {w2})',
            '{{if:w==0|{{eval:' + w0 + '}}|{{if:w==1|{{eval:' + w1 + '}}|{{eval:' + w2 + '}}}}}}')


# --- 235df57a v5 : dimensions de la face grise d'un patron de pavé ------------------------------------------------
HORS = r"Cette dimension du pavé n'est pas un côté de la face grise."
SOMME = r"Tu as additionné deux dimensions : on demande chacune à part."
LONG, LARG, TIERS = selon('l', 'l', 'p'), selon('p', 'h', 'h'), selon('h', 'p', 'l')
G_SOMME = '(2-w)+abs(p+h-l)!=0'
CIBLES.append(('235df57a', 5, [{'l': l, 'p': p, 'h': h, 'w': w, 'f': 1} for l in R(5, 8) for p in R(3, 4)
                               for h in R(1, 2) for w in R(0, 2)], [
    (LONG, [
        E('Troisième dimension', TIERS, HORS),
        E('Largeur', LARG, r"C'est la largeur de la face grise : la longueur est sa plus grande dimension."),
        E('Somme', selon('l+p', 'l+h', 'p+h'), SOMME, G_SOMME, TIERS)]),
    (LARG, [
        E('Troisième dimension', TIERS, HORS),
        E('Longueur', LONG, r"C'est la longueur de la face grise : la largeur est sa plus petite dimension."),
        E('Somme', selon('l+p', 'l+h', 'p+h'), SOMME, G_SOMME, TIERS)])]))

# --- 6a770d04 : volume d'une pyramide -----------------------------------------------------------------------------
SANS_3 = r"Tu as oublié de diviser par $3$ : c'est le volume du prisme de même base et de même hauteur."
PAR_2 = r"On divise par $3$, pas par $2$ : le volume d'une pyramide est le tiers de celui du prisme."
CIBLES.append(('6a770d04', 2, [{'l': l, 'p': p, 'h': h} for l in R(4, 12) for p in R(2, 8) for h in R(3, 15)
                               if l * p * h % 3 == 0 and p < l and h <= 10 * p], [
    ('l*p*h/3', [
        E('Tiers oublié', 'l*p*h', SANS_3),
        E('Divisé par 2', 'l*p*h/2', PAR_2),
        E('Somme des côtés', '(l+p)*h/3', r"Tu as additionné la longueur et la largeur : pour l'aire de la base, on les"
          r" multiplie.")])]))
CIBLES.append(('6a770d04', 4, [{'a': a, 'c': c, 'h': h} for a in R(2, 10) for c in R(2, 10) for h in R(3, 15)
                               if a * c * h % 6 == 0 and a != c], [
    ('a*c*h/6', [
        E('Moitié du triangle oubliée', 'a*c*h/3', r"Tu as oublié la moitié : l'aire d'un triangle rectangle est la"
          r" moitié du produit des côtés de l'angle droit."),
        E('Tiers oublié', 'a*c*h/2', SANS_3),
        E('Les deux divisions oubliées', 'a*c*h', r"Tu as oublié les deux divisions : l'aire du triangle par $2$, puis"
          r" le volume par $3$.")])]))
CIBLES.append(('6a770d04', 5, [{'m': m, 'w': 3 * m} for m in R(4, 90)], [
    ('m', [
        E('Volume du pavé recopié', 'w', r"C'est le volume du pavé : la pyramide n'en est que le tiers."),
        E('Moitié', 'w/2', r"La pyramide n'est pas la moitié du pavé : elle en est le tiers."),
        E('Triple', '3*w', r"Tu as multiplié par $3$ : la pyramide est plus petite que le pavé, on divise.")])]))

# --- 35002b15 : volume d'un cône ----------------------------------------------------------------------------------
CIBLES.append(('35002b15', 2, [{'r': r, 'h': h} for r in R(2, 9) for h in R(3, 15)
                               if abs(r * r * h * pi / 3 - round(r * r * h * pi / 3)) < 0.4 and 2 * h > r
                               and h <= 10 * r], [
    (('round(PI*r*r*h/3)', r'round(\pi*r^2*h/3)'), [
        E('Tiers oublié', ('round(PI*r*r*h)', r'round(\pi*r^2*h)'),
          r"Tu as oublié de diviser par $3$ : c'est le volume du cylindre de même base et de même hauteur."),
        E('Carré oublié', ('round(PI*r*h/3)', r'round(\pi*r*h/3)'), r"Tu n'as pas mis le rayon au **carré**."),
        E('π oublié', ('round(r*r*h/3)', r'round(r^2*h/3)'), r"Tu as oublié $\pi$ : l'aire de la base est"
          r" $\pi \times r^2$.", 'r!=3', ('round(PI*r*r*h)', r'round(\pi*r^2*h)'))])]))
CIBLES.append(('35002b15', 4, [{'m': m, 'w': 3 * m} for m in R(4, 90)], [
    ('m', [
        E('Volume du cylindre recopié', 'w', r"C'est le volume du cylindre : le cône n'en est que le tiers."),
        E('Moitié', 'w/2', r"Le cône n'est pas la moitié du cylindre : il en est le tiers."),
        E('Triple', '3*w', r"Tu as multiplié par $3$ : le cône est plus petit que le cylindre, on divise.")])]))


def ev(expr, t):
    if isinstance(expr, tuple):
        return Fr(eval(expr[0], {'__builtins__': {}, 'round': round, 'PI': pi, 'Fr': Fr}, dict(t)))
    return eval(expr, {'__builtins__': {}, 'abs': abs}, {k: Fr(v) for k, v in t.items()})


def valeur(x, t):
    """(valeur, True si le repli a joué)."""
    if x['garde'] and not ev(x['garde'], t):
        return ev(x['repli'], t), True
    return ev(x['expr'], t), False


def verifier():
    soucis = 0
    for tid, vi, ts, cases in CIBLES:
        for ci, (juste, errs) in enumerate(cases):
            replis = [0] * len(errs)
            for t in ts:
                j, vals = ev(juste, t), []
                for k, x in enumerate(errs):
                    w, repli = valeur(x, t)
                    replis[k] += repli
                    if w == j or w <= 0 or (w in vals) != repli:
                        soucis += 1
                        if soucis < 20:
                            print('SOUCI', tid, vi, ci, x['label'], t, j, w, vals)
                    vals.append(w)
            print(f'  {tid} v{vi} case {ci} : {len(ts)} tirages ; replis : {replis}')
    print('soucis :', soucis)
    return soucis


def fini(q):
    return (Fr(q) * 10 ** 6).denominator == 1


def un(expr, ts):
    """Gabarit d'une expression : décimale si elle est finie sur tous les tirages, fraction sinon."""
    if isinstance(expr, tuple):
        if '{{' in expr[1]:
            return expr[1]
        return '{{eval:' + expr[1] + ';d}}'
    return '{{eval:' + expr + (';d' if all(fini(ev(expr, t)) for t in ts) else '') + '}}'


def gabarit(x, ts):
    corps = un(x['expr'], ts)
    return '{{if:' + x['garde'] + '|' + corps + '|' + un(x['repli'], ts) + '}}' if x['garde'] else corps


def tape(q):
    q = Fr(q)
    if not fini(q):
        return r'\frac{' + str(q.numerator) + '}{' + str(q.denominator) + '}'
    return f'{int(q * 10 ** 6) / 10 ** 6:.6f}'.rstrip('0').rstrip('.').replace('.', '{,}')


def appliquer():
    os.makedirs(SORTIE, exist_ok=True)
    for tid in dict.fromkeys(c[0] for c in CIBLES):
        m = json.load(open(os.path.join(SOURCE, tid + '.json'), encoding='utf-8'))
        neuf = copy.deepcopy(m)
        for (_, vi, ts, cases) in (c for c in CIBLES if c[0] == tid):
            b = neuf['variations'][vi]['blanks']
            assert len(b) == len(cases) and not any(x.get('expectedErrors') for x in b), (tid, vi)
            t = next(t for t in ts[len(ts) // 2:] + ts if not any(valeur(x, t)[1] for _, errs in cases for x in errs))
            justes = [tape(ev(j, t)) for j, _ in cases]
            for ci, (_, errs) in enumerate(cases):
                b[ci]['expectedErrors'] = [{'label': x['label'], 'answer': gabarit(x, ts), 'message': x['msg']}
                                           for x in errs]
                for x in errs:
                    rep = list(justes)
                    rep[ci] = tape(valeur(x, t)[0])
                    neuf['testSpecs'].append({
                        'answers': rep,
                        'expected': {'status': 'incorrect', 'expectedErrorMessage': x['msg']},
                        'variables': {k: str(v) for k, v in t.items()},
                        'description': 'Erreur prévue : ' + x['label'] + (f' (case {ci + 1})' if len(cases) > 1 else ''),
                        'variationIndex': vi})
        # contrôle : rien d'autre ne change
        def nu(x):
            y = copy.deepcopy(x)
            for v in y['variations']:
                for b in v.get('blanks', []):
                    b.pop('expectedErrors', None)
            return y
        temoin = nu(neuf)
        temoin['testSpecs'] = temoin['testSpecs'][:len(m['testSpecs'])]
        assert temoin == nu(m), tid
        with open(os.path.join(SORTIE, tid + '.json'), 'w', encoding='utf-8') as f:
            json.dump(neuf, f, ensure_ascii=False, indent=2)
            f.write('\n')
    print('modèles écrits dans', SORTIE)


if __name__ == '__main__':
    if verifier():
        sys.exit(1)
    appliquer()
