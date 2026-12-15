"""Fichier des 13 séries (+ 2 de Préparation) de « Simuler pour prévoir : les probabilités » (3e),
d'après la composition validée (2026-12-15) et la phase 0 du lot des 15 modèles neufs.

Usage : python3 docs/wip/questions/series-3e-probabilites-fichier.py <worktree> [<dossier des neufs>]
  - composition : series-3e-probabilites-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-15), ci-dessous ;
  - modèles neufs : scripts/questions/3-series-probabilites/ (id écrit par create-questions), ou le
    dossier donné (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/3-probabilites.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-3e-probabilites-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
DOSSIER_NEUFS = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/3-series-probabilites'
COURT = '3e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive'), 'Algorithmes': ('algorithms', 'typing')}
# Nœuds de l'arbre (prod, 2026-12-15)
NOEUDS = {
    'événements': 'bf76cfc3-c293-417c-a623-2a7cb502072a',
    'fréquences': 'fee494e2-ff92-4406-bde4-f7debea7ddea',
    'Variables et instructions': '506c3771-9751-41eb-9608-6a318fc7c280',
}
# Modèles existants retenus (prod, publiés, 2026-12-15)
EX = {
    '17a469bb': ('17a469bb-bfb8-4c3d-b11b-8e9e87929f5f', 'Fluctuation des fréquences'),
    '247fddd1': ('247fddd1-1467-46db-888a-0871b02617c5', 'Évènement contraire'),
    '2c0bc696': ('2c0bc696-a8ad-4fd0-be34-b61637a6b620', "Probabilités dans un tableau d'effectifs"),
    '302655b9': ('302655b9-3be3-485c-9d68-0a5fcf49dad4', 'Stabilisation des fréquences'),
    '9507c1eb': ('9507c1eb-1aaf-4570-9bb4-604e722707e8', 'Cours : calculer une probabilité'),
    'abd1eeb7': ('abd1eeb7-24dd-4f51-bb29-0c85223cd553', 'Contraire, réunion, intersection'),
    'b28ed4fa': ('b28ed4fa-8a9c-4aaa-986f-00da7fde2215', 'Deux épreuves'),
    'bb4dc318': ('bb4dc318-4dbc-4411-92f2-5c27a67763e0', 'Fréquences et probabilités'),
    'bfb21166': ('bfb21166-6482-4f30-b2e5-b5f86f5de0e0', 'Jeux à deux épreuves : évènements « et », « ou »'),
    'c7928fc7': ('c7928fc7-836c-4422-9972-ec3d0b567af1', 'Simuler deux épreuves indépendantes'),
    'cd2ffd9b': ('cd2ffd9b-287b-4409-9384-9060b5ad3fe0', 'Probabilité de A ou B, de A et B'),
    'e73b947f': ('e73b947f-b2c7-4003-97b3-32ec00ffdaf4', "Probabilité d'un évènement"),
    'ee4f1c09': ('ee4f1c09-e79f-453b-8fe7-8b888d810a2b', 'Cours : fréquence et probabilité'),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1) et leur quantité (phase 0).
# Cartes en tête de leur série de Cours ; en Cours et Méthodes, les neufs d'abord ; en Applications,
# après les publiés.
NEUFS_PAR_SERIE = {
    1: [('C1', 1), ('C2', 2), ('C3', 1)],
    2: [('M1', 2), ('M2', 1), ('M3', 1)],
    6: [('C4', 1), ('C5', 2)],
    7: [('M4', 2)],
    8: [('A1', 2)],
    9: [('C6', 2)],
    10: [('M5', 2)],
    13: [('ALG1', 2), ('ALG2', 2), ('ALG3', 2)],
}
# Bilan : chaque neuf évaluable retenu par la composition, une fois (jamais une carte)
NEUFS_PAR_BILAN = {5: [x[0] for x in S[4]['ecrire']], 12: [x[0] for x in S[11]['ecrire']]}

neufs = {}
for f in sorted(glob.glob(DOSSIER_NEUFS + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert 'id' in d, f
    neufs[os.path.basename(f).split('-')[0]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 15, len(neufs)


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

# Tous les neufs placés ; chaque série sans doublon de modèle ; aucun modèle des Algorithmes dans un bilan
places = {c for v in NEUFS_PAR_SERIE.values() for c, _ in v}
assert places == set(neufs), set(neufs) ^ places
algo = {i['templateId'] for s in series if s['series_type'] == 'algorithms' for i in s['items']}
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
    if s['series_type'] == 'review':
        assert not algo & set(ids), s['title']
        assert neufs['M3'][0] not in ids, 'étapes laissées à leur série'

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items_existants(prep['m'])})

doc = {'modeleDeChapitre': {'titre': 'Simuler pour prévoir : les probabilités',
                            'id': '6ea00eac-5232-417d-8c4e-86231fa6843c'},
       'grade': '3', 'niveauxAcceptes': ['4'], 'niveauxPreparation': ['4', '6'],
       'series': series}
out = W + '/scripts/series/chapitres/3-probabilites.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
