"""Ajoute les erreurs prévues (et leurs specs) aux 3 modèles publiés repris dans les séries du chapitre
« Faire un demi-tour : la symétrie centrale » de 5e, qui n'en avaient pas sur leurs cases à saisie.
Chantier series-5e-symetrie, section « Lot des modèles : phase 0 » du journal ; validée par David le
2026-12-19.

Source : l'instantané de prod `scripts/questions/5e-series-relatifs-publies/` (export du 2026-12-18) ;
sortie : `scripts/questions/5e-series-symetrie-erreurs/`, lot `symetrie-erreurs-5` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases qui n'en avaient pas et les `testSpecs` (une spec `incorrect`
par erreur prévue, avec son message). Ni énoncés, ni variables, ni conditions, ni réponses, ni corrections,
ni specs existantes.

Une erreur est (réponse écrite, message, étiquette, valeur en Python, réponse tapée en Python). Une erreur
qui peut égaler la bonne réponse sur un tirage est gardée par `{{if}}` : elle reprend alors la valeur et le
message d'une autre erreur de la case (« doublon inerte »). `verifier()` parcourt TOUS les tirages de
chaque variation : aucune erreur effective n'égale la bonne réponse ; deux erreurs de même valeur ont le
même message.

Usage : python3 docs/wip/questions/series-5e-symetrie-erreurs.py
"""
import copy
import json
import os
from fractions import Fraction as Fr
from itertools import product

SOURCE = 'scripts/questions/5e-series-symetrie-publies'
SORTIE = 'scripts/questions/5e-series-symetrie-erreurs'


def R(a, b):
    return range(a, b + 1)


def pm(a, b):
    return [s * k for k in R(a, b) for s in (1, -1)]


def tape(x):
    """Ce que l'élève tape pour la valeur x : entier, décimal à virgule `{,}` ou fraction."""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    d = x.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d != 1:
        s = '-' if x < 0 else ''
        return s + '\\frac{%d}{%d}' % (abs(x.numerator), x.denominator)
    n = 0
    while (x * 10 ** n).denominator != 1:
        n += 1
    texte = f'{float(abs(x)):.{n}f}'.replace('.', '{,}')
    return ('-' if x < 0 else '') + texte


def E(rep, msg, label, val):
    return {'rep': rep, 'msg': msg, 'label': label, 'val': val}


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

M_SUPPL = ('Ces deux angles ne sont pas supplémentaires : les droites sont parallèles, donc ces angles'
           ' alternes-internes (ou correspondants) ont la même mesure.')
M_TOUR = 'Tu as retiré l\'angle d\'un tour complet : ces deux angles ont la même mesure.'
M_COMPL = ('Ces deux angles ne sont pas complémentaires : les droites sont parallèles, donc ils ont la même'
           ' mesure.')
M_AC = 'Tu as pris la longueur de AC : le segment [A\'B\'] est le symétrique de [AB], pas de [AC].'
M_DOUBLE_L = 'Le demi-tour ne double pas les longueurs : la symétrie centrale les conserve, donc A\'B\' = AB.'
M_SOMME_L = 'Tu as additionné AB et AC : la symétrie centrale conserve les longueurs, donc A\'B\' = AB.'
M_DEMI_TOUR = ('Le demi-tour fait tourner la figure de 180 degrés, mais il ne change pas les angles : l\'angle'
               ' image a la même mesure.')
M_AJOUT_180 = 'Tu as ajouté 180 degrés : la symétrie centrale conserve les angles, l\'angle image a la même mesure.'
M_DOUBLE_A = 'Le demi-tour ne double pas les angles : la symétrie centrale les conserve.'
M_DROIT = 'Tu as donné l\'angle droit : on cherche un des deux autres angles de l\'équerre.'
M_EQ_30_60 = ('Cette équerre a deux angles égaux : ce n\'est pas celle à 30 et 60 degrés. Les trois angles font'
              ' 180 degrés.')
M_MEME = 'Tu as recopié l\'angle donné : les trois angles de l\'équerre font 180 degrés en tout.'
M_OUBLI_DROIT = ('Tu as oublié l\'angle droit : les trois angles font 180 degrés, et l\'un d\'eux mesure déjà 90'
                 ' degrés.')

CASES = []


def case(id8, vi, bi, tirages, juste, erreurs):
    CASES.append(dict(id8=id8, vi=vi, bi=bi, tirages=tirages, juste=juste, erreurs=erreurs))


def G(err, cond_py, cond_tpl, repli):
    err = dict(err)
    err['garde'] = (cond_py, cond_tpl)
    err['repli'] = repli
    return err


# a69eb7f7 v0 : angle rouge = a (égal à l'angle bleu, droites parallèles)
case('a69eb7f7', 0, 0, [dict(q=q, u=u, g=g, a=u + 60 * (g - 1), b=u + 60 * (g - 1))
                        for q in R(1, 2) for u in R(40, 80) for g in R(1, 2)], lambda t: t['a'], [
    E('{{eval:180-a}}', M_SUPPL, 'supplémentaire', lambda t: 180 - t['a']),
    E('{{eval:360-a}}', M_TOUR, 'tour complet', lambda t: 360 - t['a']),
    G(E('{{eval:90-a}}', M_COMPL, 'complémentaire', lambda t: 90 - t['a']), lambda t: t['a'] < 90 and t['a'] != 45,
      '(a-45)*(a-45)*(90-a)>0', 0)])

# b05fcd29 v0 : A'B' = AB = a (AC = c = a + w donné)
case('b05fcd29', 0, 0, [dict(a=a, w=w, c=a + w) for a in R(3, 9) for w in R(1, 3)], lambda t: t['a'], [
    E('{{c}}', M_AC, 'longueur de AC', lambda t: t['c']),
    G(E('{{eval:2*a}}', M_DOUBLE_L, 'longueur doublée', lambda t: 2 * t['a']), lambda t: t['w'] != t['a'],
      'w!=a', 0),
    E('{{eval:a+c}}', M_SOMME_L, 'AB + AC', lambda t: t['a'] + t['c'])])

# b05fcd29 v1 : angle image = g
case('b05fcd29', 1, 0, [dict(g=g) for g in R(25, 140)], lambda t: t['g'], [
    E('{{eval:g+180}}', M_AJOUT_180, '180 ajoutés', lambda t: t['g'] + 180),
    G(E('{{eval:180-g}}', M_DEMI_TOUR, '180 moins l\'angle', lambda t: 180 - t['g']), lambda t: t['g'] != 90,
      'g!=90', 0),
    G(E('{{eval:2*g}}', M_DOUBLE_A, 'angle doublé', lambda t: 2 * t['g']), lambda t: t['g'] != 60, 'g!=60',
      0)])

# ddf4a07c v0 : 45
case('ddf4a07c', 0, 0, [dict()], lambda t: 45, [
    E('90', M_DROIT, 'angle droit', lambda t: 90),
    E('60', M_EQ_30_60, 'autre équerre (60)', lambda t: 60),
    E('30', M_EQ_30_60, 'autre équerre (30)', lambda t: 30)])

# ddf4a07c v1 : 90 − a (a = 30 ou 60)
case('ddf4a07c', 1, 0, [dict(a=a, b=90 - a) for a in (30, 60)], lambda t: 90 - t['a'], [
    E('{{a}}', M_MEME, 'angle recopié', lambda t: t['a']),
    E('{{eval:180-a}}', M_OUBLI_DROIT, 'angle droit oublié', lambda t: 180 - t['a']),
    E('90', M_DROIT, 'angle droit', lambda t: 90)])


# ---------------------------------------------------------------------------------------------
# Vérification et écriture
# ---------------------------------------------------------------------------------------------

def effectif(cs, i, t):
    """L'erreur i effective sous le tirage t (après sa garde) : (valeur, message)."""
    e = cs['erreurs'][i]
    if 'garde' in e and not e['garde'][0](t):
        return effectif(cs, e['repli'], t)
    return Fr(e['val'](t)), e['msg']


def verifier():
    n = 0
    for cs in CASES:
        assert cs['tirages'], cs['id8']
        for t in cs['tirages']:
            juste = Fr(cs['juste'](t))
            vus = {}
            for i in range(len(cs['erreurs'])):
                v, m = effectif(cs, i, t)
                assert v != juste, (cs['id8'], cs['vi'], t, i, v)
                assert vus.get(v, m) == m, (cs['id8'], cs['vi'], t, i, v)
                vus[v] = m
            n += 1
    print('tirages vérifiés :', n)


def gabarit(cs, i, champ):
    e = cs['erreurs'][i]
    texte = e['rep'] if champ == 'rep' else e['msg']
    if 'garde' in e:
        return '{{if:' + e['garde'][1] + '|' + texte + '|' + gabarit(cs, e['repli'], champ) + '}}'
    return texte


def tirage_de_spec(cs, i):
    """Un tirage où l'erreur i n'est pas repliée (le premier)."""
    e = cs['erreurs'][i]
    for t in cs['tirages']:
        if 'garde' not in e or e['garde'][0](t):
            return t
    raise AssertionError((cs['id8'], cs['vi'], i))


def main():
    verifier()
    os.makedirs(SORTIE, exist_ok=True)
    par_modele = {}
    for cs in CASES:
        par_modele.setdefault(cs['id8'], []).append(cs)
    for id8, css in par_modele.items():
        with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
            m = copy.deepcopy(json.load(f))
        nerr = nspecs = 0
        for cs in css:
            v = m['variations'][cs['vi']]
            blank = v['blanks'][cs['bi']]
            assert 'expectedErrors' not in blank, (id8, cs['vi'], cs['bi'])
            blank['expectedErrors'] = [
                {'answer': gabarit(cs, i, 'rep'), 'message': gabarit(cs, i, 'msg'),
                 'label': cs['erreurs'][i]['label']} for i in range(len(cs['erreurs']))]
            nerr += len(cs['erreurs'])
            nb = len(v['blanks'])
            for i, e in enumerate(cs['erreurs']):
                t = tirage_de_spec(cs, i)
                # réponses des autres cases : justes (case unique sauf d4f38d30)
                autres = [cs2 for cs2 in CASES if cs2['id8'] == id8 and cs2['vi'] == cs['vi']]
                reponses = []
                for b in range(nb):
                    if b == cs['bi']:
                        reponses.append(tape(e['val'](t)))
                    else:
                        cs2 = next(c for c in autres if c['bi'] == b)
                        reponses.append(tape(cs2['juste'](t)))
                m.setdefault('testSpecs', []).append({
                    'description': 'Erreur prévue (%s) : %s' % (e['label'], reponses[cs['bi']]),
                    'variationIndex': cs['vi'],
                    'variables': {k: str(x) for k, x in t.items()},
                    'answers': reponses,
                    'expected': {'status': 'incorrect', 'expectedErrorMessage': e['msg']}})
                nspecs += 1
        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent='\t')
            f.write('\n')
        print(id8, nerr, 'erreurs,', nspecs, 'specs')
    print(len(par_modele), 'modèles écrits dans', SORTIE)


main()
