"""Fichier des 29 séries (+ 1 de Préparation) de « Mesurer ce que contient un solide : les volumes » (5e), d'après la
composition validée (2026-12-22) et le lot des 29 modèles neufs.

Usage : python3 docs/wip/questions/series-5e-volumes-fichier.py <worktree> [<dossier du lot>]
  - composition : series-5e-volumes-composition.py (id courts, quantités, neufs par clé C1…P5) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-22), ci-dessous ;
  - modèles neufs : scripts/questions/5e-series-volumes/ (id écrit par create-questions), ou le dossier donné
    (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/5-volumes.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-5e-volumes-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/5e-series-volumes'
COURT = '5e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-22) ; bilan de la partie 3 sur « Volumes » (David, 2026-12-22 : « disque » est sous
# « Aires », les deux autres groupes sous « Volumes »).
NOEUDS = {'perspective cavalière': '5becbd79-dfa5-4993-8183-f0b54ac23357',
          'patrons': '20e4f657-f2de-4636-bcfd-eae928e2fc4e',
          'Solides': 'e567352e-4416-438b-a4a3-bc2d817f8231',
          'cube et pavé': 'c89807d4-9675-4618-8c93-e548d36cc5e8',
          'conversions': '84d96a67-04c3-4bcf-b637-d0f0e090d9fa',
          'prisme et cylindre': '9cad2e9a-b1e9-4fb5-b3ad-f95ebf718f53',
          'disque': '940cf7df-187e-4bf9-baca-c6f0fd529954',
          'Volumes': '773d6f5c-62be-43a9-93bf-30d1b7cdf906'}
# Modèles existants retenus (prod, publiés, 2026-12-22) : id8 → (id, titre)
EX = {
    '0761124d': ('0761124d-6ca7-47bd-bd16-eaa31d47025f', "Volume d'un cube ou d'un pavé droit"),
    '0a155341': ('0a155341-edd0-4255-97c7-b1b2e7e676af', "Reconnaître le patron d'un pavé"),
    '1cc0d48a': ('1cc0d48a-c1f1-4f73-963c-bce809516519', "Cours : l'aire du carré et du rectangle"),
    '28d7ad74': ('28d7ad74-09ae-4e39-a4da-1a2ab2261af6', "Aire d'un disque avec π ≈ 3,14"),
    '2bbf37c8': ('2bbf37c8-15cc-4c7b-910c-a8f000ce3c32', 'Cours : le centimètre cube'),
    '355bd41a': ('355bd41a-1589-4c25-be09-5f062bada81a', 'Convertir dans une autre unité'),
    '47971d3d': ('47971d3d-cc14-4880-8b1b-09f80f703d2a', "Volume d'un cylindre : valeur exacte"),
    '55b26d32': ('55b26d32-b3dd-40cc-b294-a63938cc5325', "Volume d'un cylindre avec π ≈ 3,14"),
    '650dcfc6': ('650dcfc6-19f5-40a5-a9a1-13d3e657d60f', "Volume d'un assemblage de cubes"),
    '8cf3a394': ('8cf3a394-9d88-4170-83d3-f8f7a4ce1e4e', "Cours : le périmètre d'un disque"),
    '8db109a5': ('8db109a5-ea7a-41e6-9a6d-62caed1160de', "Aire d'un disque : valeur exacte"),
    '9cc1336b': ('9cc1336b-bb55-4995-884a-446e53727f16', 'Lire des perspectives cavalières'),
    '9dea9199': ('9dea9199-078b-4458-8ef5-2f160174d5e1', "Volume d'un prisme droit"),
    'b4c9a2a1': ('b4c9a2a1-320b-4f3c-86c6-dfa43908d31b', 'Perspective et patron'),
    'b79d4cb7': ('b79d4cb7-d138-4be0-86e5-57131c8e265d', 'Convertir dans une autre unité'),
    'b80d1619': ('b80d1619-1738-4a0e-ba1a-4d13fc9f2507', 'Nommer un solide, prisme droit compris'),
    'cfb4c692': ('cfb4c692-04d8-4cd9-9849-3b5cb94628e5', "Calculer le périmètre d'un disque"),
    'e2419609': ('e2419609-0d83-4531-a799-acf1659323a5', 'Reconnaître un cube, un pavé'),
    'e297293d': ('e297293d-41fd-4c8d-94de-be0e4e377756', 'Relations entre les unités de contenance'),
}

neufs = {}
for f in sorted(glob.glob(LOT + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 29, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        if q > len(variations):
            print(f'  ⚠ {titre} : {q} questions sur {len(variations)} variation(s) retenue(s)')
        it['variations'] = variations
    return it


def existant(m):
    id8, q, *v = m
    return item(*EX[id8], q or 1, v[0] if v else None)


series = []
for s in S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · Bilan' if type_ == 'review' else f'{COURT} · {g} · {t}'
    items = [existant(m) for m in s['m']]
    for cle, q, _ in s['ecrire']:
        ident, nom, carte = neufs[cle]
        assert not (carte and type_ == 'review'), (cle, titre)
        items.append(item(ident, nom, 1 if carte else q))
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle ; aucun titre en double
places = {cle for s in S for cle, _, _ in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
titres = [s['title'] for s in series]
assert len(titres) == len(set(titres))

for prep in PREPARATION:
    series.append({'title': prep['titre'], 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Mesurer ce que contient un solide : les volumes',
                            'id': 'e8148409-22ca-42ed-abc4-bc6bf2a772bf'},
       'grade': '5', 'niveauxPreparation': ['6', 'CM2', 'CM1'],
       'series': series}
out = W + '/scripts/series/chapitres/5-volumes.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
