"""Fichier des 17 séries (+ 1 de Préparation) de « Trouver toutes les solutions : équations et inéquations » (3e),
d'après la composition validée (2026-12-14) et la phase 0 du lot des 14 modèles neufs.

Usage : python3 docs/wip/questions/series-3e-equations-fichier.py <worktree>
  - composition : series-3e-equations-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-14), ci-dessous ;
  - modèles neufs : scripts/questions/3-series-equations/ (id écrit par create-questions).
Écrit scripts/series/chapitres/3-equations.json.
Préparation : le schéma refuse un modèle deux fois dans une série ; 779ee55a (v0, puis v1 ou v2) devient
un seul item ×2 sur les variations 0, 1, 2 (le tirage ne répète pas).
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-3e-equations-composition')
S = COMPO.S

W = sys.argv[1]
COURT = '3e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-14)
NOEUDS = {
    'produit nul': '17987933-6e37-44f1-9b8b-05941722f52b',
    'Équations : premier degré': 'f4d9a099-6f97-4dcb-8cc9-a9eaa78d9db7',
    'Algèbre': '600d983b-da8d-4d22-8c9a-e5e8eda869fa',
    'ax + b < c': 'eab18112-d59d-4eec-9454-c9aec7404615',
    'instructions conditionnelles': '195147df-81b9-4bc6-8470-6ebc4ad72174',
}
# Modèles existants retenus (prod, publiés, 2026-12-14)
EX = {
    '2ab49a6f': ('2ab49a6f-2fc4-4583-9cbb-46ace580c019', 'Résoudre une équation produit nul'),
    'bf8a9d2d': ('bf8a9d2d-5d7a-442e-8180-9b55dbc2b53f', 'Résoudre un problème par une équation'),
    '24aff7b0': ('24aff7b0-dded-4530-b743-1072643bd7be', 'Résoudre une inéquation ax ⩾ b'),
    '06601c87': ('06601c87-7abb-4a3d-a0fc-750d61760faa', "Représenter les solutions d'une inéquation ax ⩾ b"),
    'f63c8200': ('f63c8200-9b91-40b6-9ec9-d365c3d4dd73', 'Méthode : résoudre graphiquement avec une fonction linéaire'),
    '320f5ac7': ('320f5ac7-b16a-48a7-b136-704d62854138', 'Résoudre ax ⩾ b graphiquement'),
    '77500c81': ('77500c81-ffb6-4404-a096-89476d219565', 'Résoudre f(x) ⩽ k sur un graphique'),
    '9f9bddbd': ('9f9bddbd-19cc-43cc-90b9-e67c9058468d', 'Conditions composées'),
    'a63f24b7': ('a63f24b7-f21c-4ac9-8c54-6f57e01d2397', 'Conditions composées en blocs'),
    'c81c5852': ('c81c5852-9be1-4bd0-bc87-855faabb54f5', 'Équation linéaire du premier degré'),
    '779ee55a': ('779ee55a-2fc4-4778-b7b0-4ea4b99e5646', 'Équation linéaire du premier degré'),
    '5e2db3d1': ('5e2db3d1-9ba5-4e90-8f64-24a40b6b2caf', 'Mettre en équation ax + b = cx + d'),
}
PREPARATION = [('Équations du premier degré',
                [('c81c5852', 1, [0, 1]), ('779ee55a', 2, [0, 1, 2]), ('5e2db3d1', 1, [2])])]

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/3-series-equations/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert 'id' in d, f
    neufs[os.path.basename(f).split('-')[0]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 14, sorted(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def items_existants(m):
    return [item(*EX[e[0]], e[1], e[2] if len(e) > 2 else None) for e in m]


def serie(s):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    cartes, autres = [], []
    for texte, q in s['ecrire']:
        cle = texte.split('.')[0]
        ident, nom, carte = neufs[cle]
        if type_ == 'review':
            assert not carte, cle
        (cartes if carte else autres).append(item(ident, nom, max(q, 1)))
    items = cartes + items_existants(s['m']) + autres
    out = {'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r]}
    if g:
        out['group_name'] = g
    out.update({'part_name': p, 'form': forme, 'items': items})
    return out


series = [serie(s) for s in S]

# Tous les neufs placés hors bilan ; pas de doublon ; pas d'algorithme dans un bilan
places = {i['templateId'] for s in series if s['series_type'] != 'review' for i in s['items']}
assert {v[0] for v in neufs.values()} <= places
algos = {i['templateId'] for s in series if s['series_type'] == 'algorithms' for i in s['items']}
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
    if s['series_type'] == 'review':
        assert not algos & set(ids), s['title']

for titre, m in PREPARATION:
    series.append({'title': f'{COURT} · Préparation · {titre}', 'section': 'Préparation', 'items': items_existants(m)})

doc = {'modeleDeChapitre': {'titre': 'Trouver toutes les solutions : équations et inéquations',
                            'id': 'd5d46267-e9a6-4f60-97fe-01a31003d692'},
       'grade': '3', 'niveauxAcceptes': [], 'niveauxPreparation': ['4'],
       'series': series}
out = W + '/scripts/series/chapitres/3-equations.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
