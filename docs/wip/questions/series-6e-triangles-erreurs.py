"""Ajoute les erreurs prévues aux 3 modèles publiés repris dans les séries du chapitre « les triangles » (6e).

Chantier series-6e-triangles, section « Erreurs prévues des modèles publiés : phase 0 » du journal ; phase 0
validée par David le 2026-12-15. Source : l'instantané de prod `scripts/questions/6e-series-triangles-publies/`
(export du 2026-12-15) ; sortie : `scripts/questions/6e-series-triangles-erreurs/`, lot `triangles-erreurs-6` de
`scripts/update-published-questions.ts`.

Seuls changent : `expectedErrors` des 8 cases signalées par `question:specs` (« aucune erreur prévue ») et les
`testSpecs` (une spec `incorrect` par erreur, avec son message). Rien d'autre.

Messages sans formule ni variable, pour qu'ils ne soient pas réécrits à la résolution. Sur un tirage où une erreur
égale la bonne réponse, un `{{if}}` lui donne la valeur ET le message d'une erreur précédente de la case (doublon
sans effet : le juge prend la première erreur qui correspond). `verifier()` le contrôle sur tous les tirages.

Usage : python3 docs/wip/questions/series-6e-triangles-erreurs.py
"""
import copy
import json
import os
from fractions import Fraction as F

SOURCE = 'scripts/questions/6e-series-triangles-publies'
SORTIE = 'scripts/questions/6e-series-triangles-erreurs'


def fr(x):
    """Nombre décimal exact → saisie d'élève (virgule)."""
    x = F(x)
    n = 0
    while x.denominator != 1 and n < 8:
        x *= 10
        n += 1
    assert x.denominator == 1, 'non décimal'
    s = str(x.numerator).rjust(n + 1, '0')
    ent, dec = (s[:-n], s[-n:]) if n else (s, '')
    dec = dec.rstrip('0')
    return ent + ('{,}' + dec if dec else '')


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

# e4b77481 v1 : isocèle en A, angle en B connu, angle en C cherché
I_SOMMET = ('Tu as calculé l\'angle au sommet. Dans un triangle isocèle en A, ce sont les angles en B et en C,'
            ' à la base, qui ont la même mesure.')
I_DEMI = ('Tu as pris l\'angle donné pour l\'angle au sommet. L\'angle en B est un angle à la base : l\'angle'
          ' en C, l\'autre angle à la base, a la même mesure.')
I_DROIT = ('Tu as complété jusqu\'à un angle droit : le triangle n\'est pas rectangle. Il est isocèle en A, ses'
           ' angles en B et en C sont égaux.')
# e4b77481 v2 : équilatéral
Q_SOMME = '180 degrés est la somme des trois angles. Dans un triangle équilatéral, chacun en est le tiers.'
Q_DROIT = 'Un triangle équilatéral n\'a pas d\'angle droit : ses trois angles sont égaux, ils se partagent 180 degrés.'
Q_DEUX = ('Tu as partagé 360 degrés en trois. La somme des angles d\'un triangle est 180 degrés : chacun en est'
          ' le tiers.')
# e4b77481 v4 : rectangle en B, angle en C connu, angle en A cherché
R_PLAT = ('Tu as retiré l\'angle connu de 180 degrés en oubliant l\'angle droit. Les deux angles aigus font 90'
          ' degrés à eux deux.')
R_PLUS = ('Tu as ajouté l\'angle connu à l\'angle droit. Les deux angles aigus font 90 degrés à eux deux :'
          ' retire l\'angle connu de 90 degrés.')
R_RECOPIE = ('Tu as recopié l\'angle connu. Les deux angles aigus ne sont égaux que si le triangle est aussi'
             ' isocèle ; ils font 90 degrés à eux deux.')
# 7a3e2bc9 v1 : troisième angle
T_B = 'Tu n\'as retiré qu\'un des deux angles connus de 180 degrés : retire aussi l\'angle en C.'
T_C = 'Tu n\'as retiré qu\'un des deux angles connus de 180 degrés : retire aussi l\'angle en B.'
T_SOMME = ('Tu as ajouté les deux angles connus. L\'angle cherché est ce qu\'il reste de 180 degrés quand on les'
           ' retire.')
# 7a3e2bc9 v2 : isocèle, angle au sommet connu, angle à la base cherché
S_PAS_PARTAGE = ('Tu as retiré l\'angle au sommet de 180 degrés : il reste les deux angles à la base ensemble.'
                 ' Partage-les en deux.')
S_MOITIE = ('Tu as pris la moitié de l\'angle au sommet. Ce sont les angles à la base qui sont égaux : ils se'
            ' partagent ce qui reste de 180 degrés.')
S_UN_SEUL = ('Tu as retiré de 180 degrés la moitié de l\'angle au sommet. Retire l\'angle au sommet entier,'
             ' puis partage le reste entre les deux angles à la base.')
# 7a3e2bc9 v3 : isocèle, angle à la base connu, angle au sommet cherché
B_UN_SEUL = ('Tu n\'as retiré qu\'un angle à la base. L\'autre angle à la base a la même mesure : retire-le'
             ' aussi de 180 degrés.')
B_DEMI = ('Tu as partagé en deux comme pour un angle à la base. Ici on cherche l\'angle au sommet : retire de'
          ' 180 degrés les deux angles à la base.')
B_RECOPIE = ('Tu as recopié l\'angle à la base. L\'angle au sommet n\'est pas égal aux angles à la base, sauf'
             ' dans un triangle équilatéral.')
# ec11ca90 v2 : OB et OC d'après OA
O_DIAMETRE = ('Tu as doublé OA : c\'est le diamètre du cercle. O est le centre : il est à la même distance des'
              ' trois sommets, OB et OC sont égaux à OA.')
O_QUART = ('Tu as partagé OA en deux. O est à la même distance des trois sommets : OB et OC sont égaux à OA.')


def si(cond, oui, non):
    return '{{if:' + cond + '|' + oui + '|' + non + '}}'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


# ---------------------------------------------------------------------------------------------
# Erreurs : (variation, case, [erreurs]) ; chaque erreur a sa version Python (valeur, message)
# pour la vérification sur les tirages.
# ---------------------------------------------------------------------------------------------

ERREURS = {
    'e4b77481': [
        # v1 : b de 30 à 70, réponse b. 90 − b = b à 45 ; 180 − 2b et (180 − b) ÷ 2 = b à 60.
        (0, 0, [E(si('b==45', '{{eval:180-2*b}}', '{{eval:90-b}}'), si('b==45', I_SOMMET, I_DROIT),
                  'Complément à 90'),
                E(si('b==60', '{{eval:90-b}}', '{{eval:180-2*b}}'), si('b==60', I_DROIT, I_SOMMET),
                  'Angle au sommet'),
                E(si('b==60', '{{eval:90-b}}', '{{eval:(180-b)/2;d}}'), si('b==60', I_DROIT, I_DEMI),
                  'Angle donné pris pour le sommet')]),
        # v2 : 60
        (1, 0, [E('180', Q_SOMME, 'La somme'), E('90', Q_DROIT, 'Angle droit'),
                E('120', Q_DEUX, '360 ÷ 3')]),
        # v4 : c de 25 à 60, réponse 90 − c. c = 90 − c à 45 ; 90 + c = 180 − c à 45.
        (3, 0, [E('{{eval:180-c}}', R_PLAT, 'Angle droit oublié'),
                E(si('c==45', '{{eval:180-c}}', '{{eval:90+c}}'), si('c==45', R_PLAT, R_PLUS), '90 + c'),
                E(si('c==45', '{{eval:180-c}}', '{{c}}'), si('c==45', R_PLAT, R_RECOPIE),
                  'Angle recopié')]),
    ],
    '7a3e2bc9': [
        # v1 : b de 35 à 70, c de 35 à 65, réponse 180 − b − c.
        (0, 0, [E('{{eval:180-b}}', T_B, '180 − b'),
                E(si('b==c', '{{eval:180-b}}', '{{eval:180-c}}'), si('b==c', T_B, T_C), '180 − c'),
                E(si('(b+c-90)*(2*b+c-180)*(b+2*c-180)==0', '{{eval:180-b}}', '{{eval:b+c}}'),
                  si('(b+c-90)*(2*b+c-180)*(b+2*c-180)==0', T_B, T_SOMME), 'b + c')]),
        # v2 : r de 20 à 55, angle au sommet 2r, réponse 90 − r. r = 90 − r à 45.
        (1, 0, [E('{{eval:180-2*r}}', S_PAS_PARTAGE, '180 − sommet'),
                E(si('r==45', '{{eval:180-2*r}}', '{{r}}'), si('r==45', S_PAS_PARTAGE, S_MOITIE),
                  'Moitié du sommet'),
                E('{{eval:180-r}}', S_UN_SEUL, '180 − moitié du sommet')]),
        # v3 : b de 30 à 70, réponse 180 − 2b. b et (180 − b) ÷ 2 = 180 − 2b à 60.
        (2, 0, [E('{{eval:180-b}}', B_UN_SEUL, '180 − b'),
                E(si('b==60', '{{eval:180-b}}', '{{eval:(180-b)/2;d}}'), si('b==60', B_UN_SEUL, B_DEMI),
                  '(180 − b) ÷ 2'),
                E(si('b==60', '{{eval:180-b}}', '{{b}}'), si('b==60', B_UN_SEUL, B_RECOPIE),
                  'Angle recopié')]),
    ],
    'ec11ca90': [
        # v2 : u de 5 à 19, OA = OB = OC = u ÷ 2. Deux erreurs : pas de troisième erreur réelle.
        (1, 0, [E('{{u}}', O_DIAMETRE, 'Diamètre'), E('{{eval:u/4;d}}', O_QUART, 'Moitié de OA')]),
        (1, 1, [E('{{u}}', O_DIAMETRE, 'Diamètre'), E('{{eval:u/4;d}}', O_QUART, 'Moitié de OA')]),
    ],
}

# Version Python, case par case : (plages, réponse, [(valeur, message)])
PY = {
    ('e4b77481', 0, 0): ({'b': range(30, 71)}, lambda b: b,
                         [lambda b: (180 - 2 * b, I_SOMMET) if b == 45 else (90 - b, I_DROIT),
                          lambda b: (90 - b, I_DROIT) if b == 60 else (180 - 2 * b, I_SOMMET),
                          lambda b: (90 - b, I_DROIT) if b == 60 else (F(180 - b, 2), I_DEMI)]),
    ('e4b77481', 1, 0): ({}, lambda: 60, [lambda: (180, Q_SOMME), lambda: (90, Q_DROIT),
                                          lambda: (120, Q_DEUX)]),
    ('e4b77481', 3, 0): ({'c': range(25, 61)}, lambda c: 90 - c,
                         [lambda c: (180 - c, R_PLAT),
                          lambda c: (180 - c, R_PLAT) if c == 45 else (90 + c, R_PLUS),
                          lambda c: (180 - c, R_PLAT) if c == 45 else (c, R_RECOPIE)]),
    ('7a3e2bc9', 0, 0): ({'b': range(35, 71), 'c': range(35, 66)}, lambda b, c: 180 - b - c,
                         [lambda b, c: (180 - b, T_B),
                          lambda b, c: (180 - b, T_B) if b == c else (180 - c, T_C),
                          lambda b, c: ((180 - b, T_B) if (b + c - 90) * (2 * b + c - 180)
                                        * (b + 2 * c - 180) == 0 else (b + c, T_SOMME))]),
    ('7a3e2bc9', 1, 0): ({'r': range(20, 56)}, lambda r: 90 - r,
                         [lambda r: (180 - 2 * r, S_PAS_PARTAGE),
                          lambda r: (180 - 2 * r, S_PAS_PARTAGE) if r == 45 else (r, S_MOITIE),
                          lambda r: (180 - r, S_UN_SEUL)]),
    ('7a3e2bc9', 2, 0): ({'b': range(30, 71)}, lambda b: 180 - 2 * b,
                         [lambda b: (180 - b, B_UN_SEUL),
                          lambda b: (180 - b, B_UN_SEUL) if b == 60 else (F(180 - b, 2), B_DEMI),
                          lambda b: (180 - b, B_UN_SEUL) if b == 60 else (b, B_RECOPIE)]),
    ('ec11ca90', 1, 0): ({'u': range(5, 20)}, lambda u: F(u, 2),
                         [lambda u: (u, O_DIAMETRE), lambda u: (F(u, 4), O_QUART)]),
}
PY[('ec11ca90', 1, 1)] = PY[('ec11ca90', 1, 0)]


def tirages(plages):
    noms = list(plages)
    if not noms:
        yield {}
        return
    def rec(i, acc):
        if i == len(noms):
            yield dict(acc)
            return
        for v in plages[noms[i]]:
            acc[noms[i]] = v
            yield from rec(i + 1, acc)
    yield from rec(0, {})


def verifier():
    """Sur chaque tirage : aucune erreur n'égale la réponse ; une valeur répétée porte le même message
    (doublon sans effet) ; le nombre de tirages qui n'ont plus qu'une valeur d'erreur."""
    n = 0
    seules = []
    for (id8, vi, ci), (plages, rep, errs) in PY.items():
        for t in tirages(plages):
            r = rep(**t)
            vus = {}
            for e in errs:
                v, msg = e(**t)
                assert v != r, (id8, vi, ci, t, 'erreur = réponse')
                if v in vus:
                    assert vus[v] == msg, (id8, vi, ci, t, 'doublon de message différent')
                vus[v] = msg
            seules.append(len(vus) == 1)
            n += 1
    print('erreurs vérifiées sur', n, 'tirages ;', sum(seules),
          'tirages à une seule valeur d\'erreur (b = 60, c = 45 : triangles équilatéral ou rectangle isocèle)')


# ---------------------------------------------------------------------------------------------
# Specs : une par erreur, (variation, variables, réponses de toutes les cases, message)
# ---------------------------------------------------------------------------------------------

SPECS = {
    'e4b77481': [(0, {'b': 50}, [80], I_SOMMET), (0, {'b': 50}, [F(65)], I_DEMI),
                 (0, {'b': 50}, [40], I_DROIT), (0, {'b': 45}, [90], I_SOMMET),
                 (0, {'b': 60}, [30], I_DROIT),
                 (1, {}, [180], Q_SOMME), (1, {}, [90], Q_DROIT), (1, {}, [120], Q_DEUX),
                 (3, {'c': 30}, [150], R_PLAT), (3, {'c': 30}, [120], R_PLUS),
                 (3, {'c': 30}, [30], R_RECOPIE), (3, {'c': 45}, [135], R_PLAT)],
    '7a3e2bc9': [(0, {'b': 50, 'c': 60}, [130], T_B), (0, {'b': 50, 'c': 60}, [120], T_C),
                 (0, {'b': 50, 'c': 60}, [110], T_SOMME), (0, {'b': 45, 'c': 45}, [135], T_B),
                 (1, {'r': 30}, [120], S_PAS_PARTAGE), (1, {'r': 30}, [30], S_MOITIE),
                 (1, {'r': 30}, [150], S_UN_SEUL),
                 (2, {'b': 40}, [140], B_UN_SEUL), (2, {'b': 40}, [70], B_DEMI),
                 (2, {'b': 40}, [40], B_RECOPIE), (2, {'b': 35}, [F(145, 2)], B_DEMI)],
    'ec11ca90': [(1, {'u': 9}, [9, F(9, 2)], O_DIAMETRE), (1, {'u': 9}, [F(9, 4), F(9, 2)], O_QUART),
                 (1, {'u': 9}, [F(9, 2), 9], O_DIAMETRE), (1, {'u': 9}, [F(9, 2), F(9, 4)], O_QUART)],
}


def spec_json(vi, variables, valeurs, message):
    return {'description': 'Erreur prévue : ' + message, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()},
            'answers': [fr(v) for v in valeurs],
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


verifier()
os.makedirs(SORTIE, exist_ok=True)
for id8, cases in ERREURS.items():
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        m = json.load(f)
    m = copy.deepcopy(m)
    for vi, ci, erreurs in cases:
        blank = m['variations'][vi]['blanks'][ci]
        assert not blank.get('expectedErrors'), f'{id8} v{vi + 1} case {ci + 1} a déjà des erreurs prévues'
        blank['expectedErrors'] = erreurs
    m['testSpecs'] = m.get('testSpecs', []) + [spec_json(*s) for s in SPECS[id8]]
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles,', sum(len(e) for c in ERREURS.values() for _, _, e in c), 'erreurs,',
      sum(len(s) for s in SPECS.values()), 'specs écrits dans', SORTIE)
