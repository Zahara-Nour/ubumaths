"""Fichier des 18 séries (+ 2 de Préparation) de « Se repérer et se déplacer dans l'espace : les vecteurs »
(Tle spé), d'après la composition validée (2026-12-13) et la phase 0 du lot des 19 modèles neufs.

Usage : python3 docs/wip/questions/series-tspe-vecteurs-fichier.py <worktree>
  - composition : series-tspe-vecteurs-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/tspe-series-vecteurs/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_SPE-vecteurs-de-l-espace.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tspe-vecteurs-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = 'Term Spé'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13)
NOEUDS = {
    'Espace': '8f7d9107-69f8-42ab-bfaa-db1f65e8b5dd',
    "vecteurs de l'espace": '5ac82044-a866-4723-8f80-465779049f9a',
    'colinéarité et alignement': '88f73ff0-dbc1-44ff-b20b-f8ba1ade6d80',
    'coplanarité et décomposition': '4c2e809b-040c-48ab-8386-b12e13951050',
    'coordonnées': '091bc001-bf79-42b3-8ac0-33046883d0e5',
    'positions relatives et intersections': '2fa8e507-20f2-4cb1-b95e-ec43eaab12a3',
    'combinaison linéaire': 'd101bb12-4dfd-4e7a-9b95-72795c37a430',
}
# Modèles existants retenus (prod, publiés, 2026-12-13) : id, titre, nombre de variations
EX = {
    '1422eeb1': ('1422eeb1-1915-4c40-841f-5e08cffb89fb', 'Écrire un vecteur avec deux vecteurs non colinéaires', 1),
    '14a02a32': ('14a02a32-092f-4c1c-83cc-44f912c66f43', 'Espace : position relative de deux plans', 3),
    '158e5e1a': ('158e5e1a-c501-404e-b270-253c2b9e86a3', 'Espace : translations', 2),
    '27203b17': ('27203b17-d0a1-4e55-9d8f-fee3e7ffa88c', "Associativité du barycentre : bimédianes d'un tétraèdre", 4),
    '37a1b7ab': ('37a1b7ab-94c8-4ad7-9286-934d10cc7b5f', "Milieu d'un segment et vecteurs", 4),
    '40ddef82': ('40ddef82-52e9-4e2a-8073-e87c7b8918ed', 'Espace : trois points alignés ?', 1),
    '4c19f2cb': ('4c19f2cb-1c90-4b43-83ad-521ee4edb1f0', "Espace : deux vecteurs forment-ils une base d'un plan ?", 3),
    '51192dc4': ('51192dc4-78df-4d5d-b6be-7062f456cef3', 'Représenter la somme de deux vecteurs', 3),
    '5a97d95a': ('5a97d95a-8d28-40d6-a64c-79dbad34bc63', 'Coordonnées du vecteur AB', 7),
    '63669e60': ('63669e60-3140-4f55-8d5e-cc9d390adaf1', "Espace : coordonnées d'un vecteur dans une base", 3),
    '6514d084': ('6514d084-b34e-4277-9e13-c1e3e65e0b78', 'Trois points alignés ?', 2),
    '66685cd0': ('66685cd0-b15c-4592-a791-31aa7bef4f62', 'Plan : un point et deux vecteurs non colinéaires', 2),
    '77581bce': ('77581bce-b0b6-459b-bbdc-fda93623fc8d', "Barycentre de trois ou quatre points de l'espace", 4),
    '7ce9936b': ('7ce9936b-7835-4b99-9e2b-f3644f2956af', 'Espace : tracer une combinaison linéaire de vecteurs', 5),
    '84227334': ('84227334-c406-4d8f-a25a-ca0024599ae3', 'Critère de colinéarité', 2),
    '8d099a87': ('8d099a87-ac26-4c0c-98fd-39cf18be69f2', "Produit d'un vecteur par un réel", 2),
    '9bc52d3e': ('9bc52d3e-417f-42c4-b747-3e0db2997acf', "Quatrième sommet d'un parallélogramme", 4),
    'a45a315b': ('a45a315b-9610-4452-9ab3-df00d5eb24bf', 'Espace : coplanarité et parallélisme sur un cube', 2),
    'ac94a453': ('ac94a453-5a3f-43f0-9984-d832e9117263', 'Espace : décomposer un vecteur, vecteurs coplanaires', 3),
    'affceacd': ('affceacd-5dab-474e-aa7e-75d2d542a935', 'Espace : vecteurs colinéaires, points alignés', 3),
    'd2ad4df0': ('d2ad4df0-bbb6-4fa3-9d16-f55794249e65', "Espace : coordonnées d'un point dans un repère du cube", 4),
    'd3ae0ac1': ('d3ae0ac1-2a8e-4d07-bad1-f5d396297313', 'Droite : un point et un vecteur directeur', 2),
    'd6938108': ('d6938108-2f87-430c-bc69-c2b148356087', 'Espace : coordonnées de vecteurs et de points', 6),
    'd6d9d5f7': ('d6d9d5f7-8af1-45ba-aa9f-fb5f9e0fc82e', 'Espace : position relative de deux droites', 3),
    'd7a361ca': ('d7a361ca-3a71-430a-82e4-720a1b14c0ad', "Espace : exprimer un vecteur à l'aide des arêtes", 3),
    'da5554a9': ('da5554a9-71e7-46e7-92d6-b42f808a791f', 'Vecteurs colinéaires, sur la figure', 3),
    'e50f68d0': ('e50f68d0-ae5f-4a5d-b4c7-28a4a9da2e30', 'Fonction vectorielle de Leibniz', 4),
    'f61cd451': ('f61cd451-0435-4fa7-ba72-93b1f98f65b8', "Espace : position relative d'une droite et d'un plan", 3),
    'f9df1cd9': ('f9df1cd9-9791-42a3-bb5f-c0c84ad84d9c', 'Espace : trois vecteurs forment-ils une base ?', 3),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1) et leur quantité (phase 0)
NEUFS_PAR_SERIE = {
    1: [('A1', 1), ('A2', 2)],
    3: [('B1', 1), ('B2', 2)],
    4: [('B3', 2)],
    5: [('C1', 1), ('C2', 2)],
    6: [('C3', 2)],
    7: [('D1', 3), ('D2', 2)],
    10: [('E1', 1), ('E2', 2)],
    12: [('F1', 1), ('F2', 2)],
    14: [('G1', 1), ('G2', 2)],
    15: [('G3', 3)],
    17: [('H1', 2), ('H2', 2)],
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte)
NEUFS_PAR_BILAN = {8: ['A2', 'B2', 'B3', 'C2', 'C3', 'D1', 'D2'], 18: ['E2', 'F2', 'G2', 'G3', 'H1', 'H2']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tspe-series-vecteurs/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')),
                                      len(d.get('variations', [])))
assert len(neufs) == 19, len(neufs)


def item(ident, titre, q, variations=None):
    ligne = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        ligne['variations'] = variations
    return ligne


def existant(m):
    id8, q = m[0], m[1]
    variations = m[2] if len(m) > 2 else None
    ident, titre, nv = EX[id8]
    assert q <= (len(variations) if variations else nv), (id8, q)
    return item(ident, titre, q, variations)


series = []
for num, s in enumerate(S, 1):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    if g == 'Pour aller plus loin':
        # Chaque chapitre a la sienne : le titre seul existe déjà (chapitre des Suites)
        titre = f'{COURT} · {p} · {g} · {t}'
    items = [existant(m) for m in s['m']]
    for cle, q in NEUFS_PAR_SERIE.get(num, []):
        ident, nom, _, nv = neufs[cle]
        assert q <= nv, (cle, q)
        items.append(item(ident, nom, q))
    for cle in NEUFS_PAR_BILAN.get(num, []):
        ident, nom, carte, _ = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    serie = {'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
             'part_name': p, 'form': forme, 'items': items}
    if g:
        serie['group_name'] = g
    series.append(serie)

# Tous les neufs placés ; aucun bilan ne reprend un modèle de « Pour aller plus loin »
places = {c for v in NEUFS_PAR_SERIE.values() for c, _ in v}
assert places == set(neufs), set(neufs) - places
interdits = {i['templateId'] for s in series
             if s['series_type'] in ('algorithms', 'proofs') or s.get('group_name') == 'Pour aller plus loin'
             for i in s['items']}
for s in series:
    if s['series_type'] == 'review':
        assert not interdits & {i['templateId'] for i in s['items']}, s['title']

for prep in PREPARATION:
    items = [existant(m) for m in prep['m']]
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items})

doc = {'modeleDeChapitre': {'titre': "Se repérer et se déplacer dans l'espace : les vecteurs",
                            'id': '504c0704-b722-4b20-a5e0-fe361f9a8fc1'},
       'grade': 'T_SPE', 'niveauxAcceptes': [], 'niveauxPreparation': ['2'],
       'series': series}
out = W + '/scripts/series/chapitres/T_SPE-vecteurs-de-l-espace.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
