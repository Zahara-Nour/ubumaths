"""Ajoute les erreurs prévues (et leurs specs) aux 6 modèles publiés repris dans les séries du chapitre
« Reconnaître un quadrilatère : les parallélogrammes » de 5e, qui n'en avaient pas sur leurs cases à saisie
retenues. Chantier series-5e-parallelogrammes, section « Lot des modèles : phase 0 » du journal ; validée par
David le 2026-12-20.

Source : l'instantané de prod `scripts/questions/5e-series-parallelogrammes-publies/` (export du 2026-12-20) ;
sortie : `scripts/questions/5e-series-parallelogrammes-erreurs/`, lot `parallelogrammes-erreurs-5` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des cases qui n'en avaient pas, et les `testSpecs` (une spec `incorrect` par
erreur prévue, avec son message).

Usage : python3 docs/wip/questions/series-5e-parallelogrammes-erreurs.py
"""
import copy
import json
import os
from fractions import Fraction as Fr

SOURCE = 'scripts/questions/5e-series-parallelogrammes-publies'
SORTIE = 'scripts/questions/5e-series-parallelogrammes-erreurs'


def R(a, b):
    return range(a, b + 1)


def tape(x):
    """Ce que l'élève tape pour la valeur x : entier ou décimal à virgule `{,}`."""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    n = 0
    while (x * 10 ** n).denominator != 1:
        n += 1
        assert n < 5, x
    return f'{float(x):.{n}f}'.replace('.', '{,}')


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

M_CD_AD = ('Tu as recopié AD : [CD] est le côté opposé à [AB], c\'est donc AB qui a la même longueur. [AD] est un'
           ' côté consécutif à [AB].')
M_CD_SOMME = 'Tu as additionné deux côtés : [CD] est opposé à [AB], il a simplement la même longueur que lui.'
M_CD_DOUBLE = 'Tu as doublé AB : [CD] est opposé à [AB], il a la même longueur que lui, pas le double.'
M_BD_MOITIE = ('Tu as donné la moitié de la diagonale : dans un rectangle, les deux diagonales [AC] et [BD] ont la'
               ' même longueur.')
M_BD_DOUBLE = 'Les diagonales d\'un rectangle ont la même longueur : BD = AC, pas le double.'
M_AIRE_SOMME = 'Tu as additionné la base et la hauteur : l\'aire d\'un parallélogramme est base × hauteur.'
M_AIRE_PERIM = ('Tu as calculé 2 × (base + hauteur), comme un périmètre : l\'aire d\'un parallélogramme est'
                ' base × hauteur.')
M_AIRE_MOITIE = ('Tu as divisé par 2, comme pour un triangle : l\'aire d\'un parallélogramme est base × hauteur,'
                 ' sans diviser par 2.')


def msg_long(cherche, connue):
    return (
        ('Tu as multiplié l\'aire par la ' + connue + ' : comme aire = base × hauteur, la ' + cherche
         + ' = aire ÷ ' + connue + '.'),
        ('Tu as soustrait la ' + connue + ' de l\'aire : il faut diviser, la ' + cherche + ' = aire ÷ '
         + connue + '.'),
        ('Tu as multiplié l\'aire par 2, comme pour un triangle : pour un parallélogramme, la ' + cherche
         + ' = aire ÷ ' + connue + ', sans multiplier par 2.'))


M_CARR_100 = ('Tu as pris 1 m² = 100 cm² : un carré de 1 m de côté mesure 100 cm sur 100 cm, donc 1 m² ='
              ' 10 000 cm².')
M_CARR_M2 = ('Tu as donné l\'aire de la pièce en m² : il faut encore chercher combien de carreaux tiennent dans'
             ' cette aire.')
M_CARR_SOMME = ('Tu as additionné le nombre de carreaux sur la longueur et sur la largeur : il faut les'
                ' multiplier, car les carreaux remplissent toute la surface.')
M_HA_100 = 'Tu as pris 1 ha = 100 m² : 1 ha est l\'aire d\'un carré de 100 m de côté, soit 10 000 m².'
M_HA_1000 = 'Tu as pris 1 ha = 1 000 m² : 1 ha est l\'aire d\'un carré de 100 m de côté, soit 10 000 m².'
M_HA_SANS = 'Tu as donné l\'aire en m² : il faut la convertir en hectares, avec 1 ha = 10 000 m².'
M_M2_100 = 'Tu as pris 1 m² = 100 cm² : un carré de 1 m de côté mesure 100 cm sur 100 cm, donc 1 m² = 10 000 cm².'
M_M2_1000 = 'Tu as divisé par 1 000 : pour les aires, on passe de cm² à m² en divisant par 100 × 100 = 10 000.'
M_M2_SANS = 'Tu as donné l\'aire en cm² : il faut la convertir en m², avec 1 m² = 10 000 cm².'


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


# 95bea43b v0 : CD = a, AD = b = a − w
case('95bea43b', 0, 0, [dict(a=a, w=w, b=a - w) for a in R(3, 9) for w in R(1, 3)], lambda t: t['a'], [
    E('{{b}}', M_CD_AD, 'AD recopié', lambda t: t['b']),
    # b = 0 (a = 3, w = 3, tirage du modèle publié, écart au registre) : a + b = a, on replie sur 2a
    G(E('{{eval:a+b}}', M_CD_SOMME, 'AB + AD', lambda t: t['a'] + t['b']), lambda t: t['b'] != 0, 'b!=0', 2),
    E('{{eval:2*a}}', M_CD_DOUBLE, '2 × AB', lambda t: 2 * t['a'])])
# bd4bc904 v2 : rectangle, BD = AC = c
case('bd4bc904', 2, 0, [dict(c=c) for c in R(4, 12)], lambda t: t['c'], [
    E('{{eval:c/2}}', M_BD_MOITIE, 'AC ÷ 2', lambda t: Fr(t['c'], 2)),
    E('{{eval:2*c}}', M_BD_DOUBLE, '2 × AC', lambda t: 2 * t['c'])])

# 810fd3be v1 (cm), v3 (m) : aire a × b. (a − 2)(b − 2) = 4 ⇔ 2(a + b) = a × b (3 et 6) : on replie sur a + b.
PAIRES = [dict(a=a, b=b) for a in R(1, 11) for b in R(1, 11) if a != b]
GARDE = (lambda t: (t['a'] - 2) * (t['b'] - 2) != 4, '(a-2)*(b-2)!=4')
for vi, u in [(1, 'cm'), (3, 'm')]:
    case('810fd3be', vi, 0, PAIRES, lambda t: t['a'] * t['b'], [
        E('{{eval:(a+b)[' + u + '^2]}}', M_AIRE_SOMME, 'b + h', lambda t: t['a'] + t['b']),
        G(E('{{eval:(2*(a+b))[' + u + '^2]}}', M_AIRE_PERIM, '2 × (b + h)', lambda t: 2 * (t['a'] + t['b'])),
          GARDE[0], GARDE[1], 0),
        G(E('{{eval:(a*b/2)[' + u + '^2]}}', M_AIRE_MOITIE, 'b × h ÷ 2', lambda t: Fr(t['a'] * t['b'], 2)),
          GARDE[0], GARDE[1], 0)], unite=u + '^2')

# 5fb2d24b v1 (base) et 1de71a20 v1 (hauteur), en cm : donnée a, aire a × b, réponse b.
# A − donnée = b ⇔ a(b − 1) = b, et A − donnée = 2b ⇔ a(b − 1) = 2b (a = 4, b = 2) ; b = 1 donne 0 :
# on replie sur 2 × aire ÷ donnée. A × donnée = b ⇔ a = 1 : idem.
for id8, cherche, connue in [('5fb2d24b', 'base', 'hauteur'), ('1de71a20', 'hauteur', 'base')]:
    m_produit, m_diff, m_double = msg_long(cherche, connue)
    case(id8, 1, 0, PAIRES, lambda t: t['b'], [
        G(E('{{eval:(a*a*b)[cm]}}', m_produit, 'aire × donnée', lambda t: t['a'] * t['a'] * t['b']),
          lambda t: t['a'] != 1, 'a!=1', 2),
        G(E('{{eval:(a*b-a)[cm]}}', m_diff, 'aire − donnée', lambda t: t['a'] * t['b'] - t['a']),
          lambda t: (t['a'] * (t['b'] - 1) - t['b']) * (t['a'] * (t['b'] - 1) - 2 * t['b']) * (t['b'] - 1) != 0,
          '(a*(b-1)-b)*(a*(b-1)-2*b)*(b-1)!=0', 2),
        E('{{eval:(2*b)[cm]}}', m_double, '2 × aire ÷ donnée', lambda t: 2 * t['b'])], unite='cm')

# f628c809 v0 : carreaux n = (100L/c)(100l/c)
TIR0 = [dict(L=L, l=l, c=c) for L in R(2, 8) for l in R(2, 6) for c in (20, 25, 50)
        if l < L and (100 * L) % c == 0 and (100 * l) % c == 0]
case('f628c809', 0, 0, TIR0, lambda t: Fr(100 * t['L'], t['c']) * Fr(100 * t['l'], t['c']), [
    E('{{eval:n/100}}', M_CARR_100, '1 m² = 100 cm²', lambda t: Fr(100 * t['L'], t['c']) * Fr(100 * t['l'], t['c']) / 100),
    E('{{eval:L*l}}', M_CARR_M2, 'aire en m²', lambda t: t['L'] * t['l']),
    # la somme égale L × l pour 6 × 3 en carreaux de 50 cm : on replie sur ÷ 100
    G(E('{{eval:100*L/c+100*l/c}}', M_CARR_SOMME, 'somme',
        lambda t: Fr(100 * t['L'], t['c']) + Fr(100 * t['l'], t['c'])),
      lambda t: Fr(100 * t['L'], t['c']) + Fr(100 * t['l'], t['c']) != t['L'] * t['l'], '100*L/c+100*l/c!=L*l', 0)])
# f628c809 v1 : hectares, v2 : m²
TIR1 = [dict(L=L, l=l) for L in (100, 200, 250, 400, 500) for l in (50, 100, 200) if l < L]
case('f628c809', 1, 0, TIR1, lambda t: Fr(t['L'] * t['l'], 10000), [
    E('{{eval:L*l/100}}', M_HA_100, '1 ha = 100 m²', lambda t: Fr(t['L'] * t['l'], 100)),
    E('{{eval:L*l/1000}}', M_HA_1000, '1 ha = 1 000 m²', lambda t: Fr(t['L'] * t['l'], 1000)),
    E('{{eval:L*l}}', M_HA_SANS, 'en m²', lambda t: t['L'] * t['l'])])
TIR2 = [dict(L=L, l=l) for L in (50, 60, 80, 100, 120, 150) for l in (20, 40, 50, 60) if l < L]
case('f628c809', 2, 0, TIR2, lambda t: Fr(t['L'] * t['l'], 10000), [
    E('{{eval:L*l/100}}', M_M2_100, '1 m² = 100 cm²', lambda t: Fr(t['L'] * t['l'], 100)),
    E('{{eval:L*l/1000}}', M_M2_1000, '÷ 1 000', lambda t: Fr(t['L'] * t['l'], 1000)),
    E('{{eval:L*l}}', M_M2_SANS, 'en cm²', lambda t: t['L'] * t['l'])])


# ---------------------------------------------------------------------------------------------
# Vérification et écriture
# ---------------------------------------------------------------------------------------------

def unite_tapee(cs):
    return '\\unit{' + cs['unite'] + '}' if cs['unite'] else ''


def effectif(cs, i, t):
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
    e = cs['erreurs'][i]
    for t in cs['tirages'][len(cs['tirages']) // 3:] + cs['tirages']:
        if 'garde' not in e or e['garde'][0](t):
            return t
    raise AssertionError((cs['id8'], cs['vi'], i))


def variables_de(cs, t):
    """Variables de la spec : celles du tirage, et les `eval` du modèle que la réponse lit."""
    out = {k: str(x) for k, x in t.items()}
    if cs['id8'] == 'f628c809' and cs['vi'] == 0:
        out['n'] = str(Fr(100 * t['L'], t['c']) * Fr(100 * t['l'], t['c']))
    if cs['id8'] == 'f628c809' and cs['vi'] in (1, 2):
        out['A'] = tape(Fr(t['L'] * t['l'], 10000)).replace('{,}', '.')
    return out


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
            for i, e in enumerate(cs['erreurs']):
                t = tirage_de_spec(cs, i)
                rep = tape(e['val'](t)) + unite_tapee(cs)
                m.setdefault('testSpecs', []).append({
                    'description': 'Erreur prévue (%s) : %s' % (e['label'], rep),
                    'variationIndex': cs['vi'],
                    'variables': variables_de(cs, t),
                    'answers': [rep],
                    'expected': {'status': 'incorrect', 'expectedErrorMessage': e['msg']}})
                nspecs += 1
        with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
            json.dump(m, f, ensure_ascii=False, indent='\t')
            f.write('\n')
        print(id8, nerr, 'erreurs,', nspecs, 'specs')
    print(len(par_modele), 'modèles écrits dans', SORTIE)


main()
