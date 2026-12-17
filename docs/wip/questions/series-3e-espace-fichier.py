"""Fichier des 15 séries (+ 2 de Préparation) de « Couper un solide : la sphère et les sections » (3e),
d'après la composition validée (2026-12-16) et la phase 0 du lot des 21 modèles neufs.

Usage : python3 docs/wip/questions/series-3e-espace-fichier.py <worktree> [<dossier des neufs>]
  - composition : series-3e-espace-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-16), ci-dessous ;
  - modèles neufs : scripts/questions/3-series-espace/ (id écrit par create-questions), ou le
    dossier donné (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/3-espace.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-3e-espace-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
DOSSIER_NEUFS = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/3-series-espace'
COURT = '3e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-16)
NOEUDS = {
    'propriétés': 'ae67e98f-5588-45e0-a23e-cd6eece43dc8',
    'sections planes': '79a5ec75-b67e-4787-87e1-d76e9facf094',
    'Solides': 'e567352e-4416-438b-a4a3-bc2d817f8231',
    'boule': '17e866a3-f184-4d42-99f1-b928fda1129d',
}
# Modèles existants retenus (prod, publiés, 2026-12-16)
EX = {
    '6bcb3535': ('6bcb3535-6632-4659-9a83-23a740b8e685', 'Boule ou sphère ?'),
    'cd756e21': ('cd756e21-af71-4922-8106-8387658a45e1', "Grands cercles et diamètre d'une sphère"),
    '7bb95104': ('7bb95104-9256-4bdb-a481-bdd2aae66a67', 'Sections de solides'),
    '87f79961': ('87f79961-03c8-44af-98b5-438165d2f689', "Volume d'une boule"),
    '0761124d': ('0761124d-6ca7-47bd-bd16-eaa31d47025f', "Volume d'un cube ou d'un pavé droit"),
    '47971d3d': ('47971d3d-cc14-4880-8b1b-09f80f703d2a', "Volume d'un cylindre : valeur exacte"),
    '6a770d04': ('6a770d04-b763-4887-95a9-336709a92fba', "Volume d'une pyramide"),
    '35002b15': ('35002b15-46dc-4813-aa6e-d241762d1b69', "Volume d'un cône"),
    '22d947f4': ('22d947f4-1093-44d1-8d58-96a976520fb7', 'Calculer une longueur avec Pythagore'),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1) et leur quantité (phase 0).
# Cartes en tête de leur série de Cours ; en Cours et Méthodes, les neufs d'abord ; ailleurs,
# après les publiés.
NEUFS_PAR_SERIE = {
    1: [('C1', 1), ('C2', 2)],
    2: [('A1', 1)],
    3: [('C3', 1), ('C4', 2)],
    4: [('M1', 2)],
    5: [('A2', 2), ('A3', 1)],
    6: [('C5', 1), ('C6', 2)],
    7: [('M2', 2), ('M3', 1)],
    8: [('A4', 1)],
    9: [('P1', 1), ('P2', 2)],
    11: [('C7', 1), ('C8', 2)],
    12: [('M4', 2)],
    13: [('A5', 1)],
    14: [('P3', 1), ('P4', 1)],
}
# Bilan : chaque neuf évaluable retenu par la composition, une fois (jamais une carte)
NEUFS_PAR_BILAN = {10: [x[0] for x in S[9]['ecrire']], 15: [x[0] for x in S[14]['ecrire']]}

neufs = {}
for f in sorted(glob.glob(DOSSIER_NEUFS + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert 'id' in d, f
    neufs[os.path.basename(f).split('-')[0]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 21, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def items_existants(m):
    return [item(*EX[x[0]], x[1], x[2] if len(x) > 2 else None) for x in m]


def serie(s, neufs_serie=(), neufs_bilan=()):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    cartes, autres = [], []
    for cle, q in neufs_serie:
        ident, nom, carte = neufs[cle]
        (cartes if carte else autres).append(item(ident, nom, q))
    if t in ('Cours', 'Méthodes'):
        items = cartes + autres + items_existants(s['m'])
    else:
        items = cartes + items_existants(s['m']) + autres
    for cle in neufs_bilan:
        ident, nom, carte = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    return {'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
            'group_name': g, 'part_name': p, 'form': forme, 'items': items}


series = [serie(s, NEUFS_PAR_SERIE.get(n, []), NEUFS_PAR_BILAN.get(n, [])) for n, s in enumerate(S, 1)]

# Tous les neufs placés ; chaque série sans doublon de modèle ; étapes à ranger hors des bilans
places = {c for v in NEUFS_PAR_SERIE.values() for c, _ in v}
assert places == set(neufs), set(neufs) ^ places
titres = [s['title'] for s in series]
assert len(titres) == len(set(titres)), titres
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
    if s['series_type'] == 'review':
        assert neufs['M3'][0] not in ids, 'étapes laissées à leur série'

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items_existants(prep['m'])})

doc = {'modeleDeChapitre': {'titre': 'Couper un solide : la sphère et les sections',
                            'id': '6bb6a024-982b-4a1d-9e96-0790bbdb29e3'},
       'grade': '3', 'niveauxAcceptes': [], 'niveauxPreparation': ['4', '5'],
       'series': series}
out = W + '/scripts/series/chapitres/3-espace.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
