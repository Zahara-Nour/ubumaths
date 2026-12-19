"""Fichier des 12 séries (+ 1 de Préparation) de « Tester une division sans la poser : multiples et diviseurs » (5e),
d'après la composition validée (2026-12-19) et le lot des 17 modèles neufs.

Usage : python3 docs/wip/questions/series-5e-multiples-fichier.py <worktree> [<dossier du lot>]
  - composition : series-5e-multiples-composition.py (id courts, quantités, neufs par clé C1…P2) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-19), ci-dessous ;
  - modèles neufs : scripts/questions/5e-series-multiples/ (id écrit par create-questions), ou le dossier donné
    (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/5-multiples-et-diviseurs.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-5e-multiples-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/5e-series-multiples'
OUT = sys.argv[3] if len(sys.argv) > 3 else W + '/scripts/series/chapitres/5-multiples-et-diviseurs.json'
COURT = '5e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-19)
NOEUDS = {'multiples et diviseurs': '28de56e3-64d8-4a43-97cd-a070b551fbe1',
          'critères de divisibilité': '476ce05e-94d1-496f-9d16-d1ec12ce562b'}
# Modèles existants retenus (prod, publiés, 2026-12-19) : id8 → (id, titre)
EX = {
    '16056d25': ('16056d25-3fb3-489c-bab1-f833f5de007c', 'Utiliser un critère de divisibilité'),
    '2c8eb424': ('2c8eb424-e415-486b-9dbc-cef505d47c49', 'Diviseurs communs à deux nombres'),
    '58cf29a1': ('58cf29a1-7110-4882-b514-dcaf6bf4efef', 'Utiliser un critère de divisibilité'),
    '5dbcc8dd': ('5dbcc8dd-861a-4d4d-ba98-735fb7418c3d', 'Est-ce un multiple ?'),
    '6dbea912': ('6dbea912-4647-4021-91e8-18e6f9dc36b9', 'Est-ce un diviseur ?'),
    '7048083d': ('7048083d-c33b-4275-a1f8-1ec91e961f2d', 'Cours : vrai ou faux sur la division euclidienne'),
    '84749b7b': ('84749b7b-839d-46f2-aae3-796549146c33', 'Multiples communs à deux nombres'),
    '9c03423a': ('9c03423a-38ce-44e3-ab44-20b4e90659b7', 'Utiliser un critère de divisibilité'),
    '9c69a637': ('9c69a637-1c74-4789-82a5-addab3ec775f', "Reconnaître les multiples d'un nombre"),
    'c04b78f8': ('c04b78f8-04ab-46e9-b8c9-cc330fb84b19', "L'égalité de la division euclidienne"),
    'd01396e6': ('d01396e6-9123-481c-9143-d8452c7ff1fe', 'Diviseurs et multiples avec un programme'),
    'd2be01f6': ('d2be01f6-bc9c-47a7-a2dd-80e090544146', "Des diviseurs d'un nombre"),
    'd6e49340': ('d6e49340-e465-4228-8c37-306398c71ccb', 'Utiliser un critère de divisibilité'),
    'e81493f7': ('e81493f7-38fe-4028-a265-872329534ae3', 'Utiliser un critère de divisibilité'),
    'faf57d3b': ('faf57d3b-a954-4a3e-bd80-5ce4f5ee908c', 'Multiples et diviseurs'),
}

neufs = {}
for f in sorted(glob.glob(LOT + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 17, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def existant(m):
    id8, q, *v = m
    # Carte de cours (quantité 0 dans la composition) : un item, comme les cartes neuves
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

# Tous les neufs placés ; chaque série sans doublon de modèle ; titres uniques
places = {cle for s in S for cle, _, _ in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
assert len({s['title'] for s in series}) == len(series)

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Tester une division sans la poser : multiples et diviseurs',
                            'id': 'b1e8fdbd-da42-4e04-a6d6-e32867ec9289'},
       'grade': '5', 'niveauxAcceptes': ['6', 'CM2'], 'niveauxPreparation': ['6', 'CM2', 'CM1'],
       'series': series}
out = OUT
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
