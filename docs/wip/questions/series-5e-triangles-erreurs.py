"""Ajoute les erreurs prévues (et leurs specs) aux 6 modèles publiés repris dans les séries du chapitre
« Prouver avec les angles : les triangles » de 5e, qui n'en avaient pas sur leurs cases à saisie, et retire
`intent: proof` de 6bf0a792 (une application, pas une démonstration). Chantier series-5e-triangles, section
« Lot des modèles : phase 0 » du journal ; validée par David le 2026-12-19.

Source : l'instantané de prod `scripts/questions/5e-series-triangles-publies/` (export du 2026-12-19) ;
sortie : `scripts/questions/5e-series-triangles-erreurs/`, lot `triangles-erreurs-5` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases qui n'en avaient pas, les `testSpecs` (une spec `incorrect` par
erreur prévue, avec son message) et, pour 6bf0a792, `options.intent`.

Usage : python3 docs/wip/questions/series-5e-triangles-erreurs.py
"""
import copy
import json
import os
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/5e-series-triangles-publies'
SORTIE = 'scripts/questions/5e-series-triangles-erreurs'
UNITES = ['mm', 'cm', 'dm', 'm', 'dam', 'hm', 'km']


def R(a, b):
    return range(a, b + 1)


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


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

M_SOMME = 'Tu as additionné les deux angles connus : le troisième angle est ce qu\'il reste de 180 degrés.'
M_UN_A = 'Tu n\'as retiré de 180 degrés que l\'angle en A : retire aussi l\'angle en B.'
M_UN_B = 'Tu n\'as retiré de 180 degrés que l\'angle en B : retire aussi l\'angle en A.'
M_ISO_SANS2 = ('Tu as oublié de partager en deux : les angles en B et en C sont égaux, ils se partagent ce qui'
               ' reste de 180 degrés.')
M_ISO_MEME = 'Les trois angles ne sont pas égaux : seuls les angles à la base, en B et en C, sont égaux.'
M_ISO_DEUX_S = ('Tu as retiré deux fois l\'angle en A : c\'est l\'angle au sommet, il n\'y en a qu\'un. Les'
                ' deux angles égaux sont en B et en C.')
M_ISO_UN = 'Tu n\'as retiré qu\'un angle à la base : les angles en B et en C sont égaux, retire les deux.'
M_ISO_RECOPIE = 'Tu as recopié l\'angle en B : l\'angle au sommet est ce qu\'il reste quand on retire les deux angles à la base.'
M_ISO_PARTAGE = ('Tu as partagé en deux : on cherche l\'angle au sommet, qui est ce qu\'il reste quand on'
                 ' retire les deux angles égaux.')
M_RECT_OUBLI = 'Tu as oublié l\'angle droit : il mesure 90 degrés, retire-le aussi de 180 degrés.'
M_RECT_MEME = 'Les deux angles aigus ne sont pas égaux ici : ensemble, ils font 90 degrés.'
M_RECT_AJOUT = 'Tu as ajouté l\'angle à 90 degrés : on le retire, les deux angles aigus font ensemble 90 degrés.'
M_EQ_180 = 'Tu as donné la somme des trois angles : chacun en est le tiers.'
M_EQ_90 = 'Un triangle équilatéral n\'a pas d\'angle droit : ses trois angles égaux font 180 degrés en tout.'
M_EQ_120 = 'Tu as partagé 360 degrés en trois : la somme des angles d\'un triangle est 180 degrés.'
M_DIAM = ('Tu as donné l\'hypoténuse, qui est un diamètre du cercle : le rayon en est la moitié, le centre'
          ' étant le milieu de l\'hypoténuse.')
M_DIAM_X2 = 'Le rayon est la moitié de l\'hypoténuse, pas son double.'
M_DIAM_4 = 'Tu as partagé deux fois : le rayon est la moitié de l\'hypoténuse, une seule fois.'
M_BH_BC = ('Tu as recopié BC : dans un triangle isocèle en A, la hauteur issue de A tombe au milieu de [BC],'
           ' donc BH en est la moitié.')
M_BH_X2 = 'H est le milieu de [BC] : BH est la moitié de BC, pas son double.'
M_BH_4 = 'Tu as partagé deux fois : H est le milieu de [BC], BH en est la moitié.'


def msg_long(cherche, connue):
    return (
        ('Tu as divisé l\'aire par la ' + connue + ' : il faut d\'abord la multiplier par 2, car l\'aire'
         ' d\'un triangle est base × hauteur ÷ 2.'),
        ('Tu as divisé l\'aire par 2 au lieu de la multiplier par 2 : ' + cherche + ' = 2 × aire ÷ '
         + connue + '.'),
        ('Tu as multiplié l\'aire par 2 sans diviser par la ' + connue + ' : ' + cherche + ' = 2 × aire ÷ '
         + connue + '.'))


CASES = []


def case(id8, vi, bi, tirages, juste, erreurs, unite=None):
    CASES.append(dict(id8=id8, vi=vi, bi=bi, tirages=tirages, juste=juste, erreurs=erreurs, unite=unite))


def E(rep, msg, label, val):
    return {'rep': rep, 'msg': msg, 'label': label, 'val': val}


def G(err, cond_py, cond_tpl, repli):
    err = dict(err)
    err['garde'] = (cond_py, cond_tpl)
    err['repli'] = repli
    return err


# 6bf0a792 v0 : c = 180 − a − b
case('6bf0a792', 0, 0, [dict(a=a, b=b, c=180 - a - b) for a in R(20, 110) for b in R(15, 100)
                        if 180 - a - b >= 10 and len({a, b, 180 - a - b}) == 3], lambda t: t['c'], [
    G(E('{{eval:a+b}}', M_SOMME, 'a + b', lambda t: t['a'] + t['b']),
      lambda t: (t['a'] + t['b'] - 90) * (2 * t['a'] + t['b'] - 180) * (t['a'] + 2 * t['b'] - 180) != 0,
      '(a+b-90)*(2*a+b-180)*(a+2*b-180)!=0', 1),
    E('{{eval:180-a}}', M_UN_A, '180 − a', lambda t: 180 - t['a']),
    E('{{eval:180-b}}', M_UN_B, '180 − b', lambda t: 180 - t['b'])])
# 6bf0a792 v1 : isocèle en A, angle au sommet s → b = (180 − s)/2
case('6bf0a792', 1, 0, [dict(s=s, b=(180 - s) // 2) for s in R(20, 140) if s % 2 == 0 and s != 60],
     lambda t: t['b'], [
    E('{{eval:180-s}}', M_ISO_SANS2, '180 − s', lambda t: 180 - t['s']),
    G(E('{{s}}', M_ISO_MEME, 's recopié', lambda t: t['s']), lambda t: t['s'] != 90, 's!=90', 0),
    G(E('{{eval:180-2*s}}', M_ISO_DEUX_S, '180 − 2s', lambda t: 180 - 2 * t['s']), lambda t: t['s'] < 90,
      's<90', 0)])
# 6bf0a792 v2 : isocèle en A, angle à la base b → s = 180 − 2b
case('6bf0a792', 2, 0, [dict(b=b, s=180 - 2 * b) for b in R(20, 80) if b != 60], lambda t: t['s'], [
    E('{{eval:180-b}}', M_ISO_UN, '180 − b', lambda t: 180 - t['b']),
    E('{{b}}', M_ISO_RECOPIE, 'b recopié', lambda t: t['b']),
    E('{{eval:(180-b)/2}}', M_ISO_PARTAGE, '(180 − b) ÷ 2', lambda t: Fr(180 - t['b'], 2))])
# 6bf0a792 v3 : rectangle en A, c = 90 − b
case('6bf0a792', 3, 0, [dict(b=b, c=90 - b) for b in R(10, 80) if b != 45], lambda t: t['c'], [
    E('{{eval:180-b}}', M_RECT_OUBLI, '180 − b', lambda t: 180 - t['b']),
    E('{{b}}', M_RECT_MEME, 'b recopié', lambda t: t['b']),
    E('{{eval:90+b}}', M_RECT_AJOUT, '90 + b', lambda t: 90 + t['b'])])
# 6bf0a792 v4 : équilatéral, 60
case('6bf0a792', 4, 0, [dict()], lambda t: 60, [
    E('180', M_EQ_180, '180', lambda t: 180),
    E('90', M_EQ_90, '90', lambda t: 90),
    E('120', M_EQ_120, '120', lambda t: 120)])
# 0b7c4059 v1 : rayon h, BC = 2h
case('0b7c4059', 1, 0, [dict(h=h, c=2 * h) for h in R(3, 7)], lambda t: t['h'], [
    E('{{c}}', M_DIAM, 'hypoténuse', lambda t: t['c']),
    E('{{eval:2*c}}', M_DIAM_X2, 'double', lambda t: 2 * t['c']),
    E('{{eval:h/2}}', M_DIAM_4, 'quart', lambda t: Fr(t['h'], 2))])
# d8991c01 v0 : BH = h, BC = 2h
case('d8991c01', 0, 0, [dict(h=h, c=2 * h) for h in R(3, 8)], lambda t: t['h'], [
    E('{{c}}', M_BH_BC, 'BC recopié', lambda t: t['c']),
    E('{{eval:2*c}}', M_BH_X2, 'double', lambda t: 2 * t['c']),
    E('{{eval:h/2}}', M_BH_4, 'quart', lambda t: Fr(t['h'], 2))])
# 4a1e0767 (base), 91c0f9a0 (hauteur), d006d936 (côté de l'angle droit), 7 unités : réponse b, donnée a
for id8, cherche, connue in [('4a1e0767', 'base', 'hauteur'), ('91c0f9a0', 'hauteur', 'base'),
                             ('d006d936', 'deuxième côté', 'longueur du premier côté')]:
    m_moitie, m_quart, m_produit = msg_long(cherche, connue)
    for vi, u in enumerate(UNITES):
        case(id8, vi, 0, [dict(a=a, b=b) for a in R(1, 11) for b in R(1, 11) if a != b],
             lambda t: t['b'], [
            E('{{eval:(b/2)[' + u + ']}}', m_moitie, 'aire ÷ donnée', lambda t: Fr(t['b'], 2)),
            E('{{eval:(b/4)[' + u + ']}}', m_quart, 'aire ÷ 2 ÷ donnée', lambda t: Fr(t['b'], 4)),
            G(E('{{eval:(a*b)[' + u + ']}}', m_produit, '2 × aire', lambda t: t['a'] * t['b']),
              lambda t: t['a'] != 1, 'a!=1', 0)], unite=u)


# -------------------------------------------------------------------------------------------
# Vérification et écriture
# ---------------------------------------------------------------------------------------------

def unite_tapee(cs):
    return '\\unit{' + cs['unite'] + '}' if cs['unite'] else ''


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
        if id8 == '6bf0a792':
            assert m['options'].get('intent') == 'proof'
            del m['options']['intent']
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
                        reponses.append(tape(e['val'](t)) + unite_tapee(cs))
                    else:
                        cs2 = next(c for c in autres if c['bi'] == b)
                        reponses.append(tape(cs2['juste'](t)) + unite_tapee(cs2))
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
