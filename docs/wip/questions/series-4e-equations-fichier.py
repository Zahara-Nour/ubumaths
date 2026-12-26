"""Fichier des 18 séries (+ 1 de Préparation) de « Trouver l'inconnue : les équations du premier degré » (4e),
d'après la composition validée (2026-12-21) et la phase 0 du lot des 22 modèles neufs.

Usage : python3 docs/wip/questions/series-4e-equations-fichier.py <worktree> [<dossier des neufs>] [<sortie>]
  - composition : series-4e-equations-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-21), ci-dessous ;
  - modèles neufs : scripts/questions/4-series-equations/ (id écrit par create-questions), ou un autre
    dossier (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/4-equations.json (ou, avec un 3e argument, ce chemin).
"""

import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-4e-equations-composition')
S = COMPO.S

W = sys.argv[1]
COURT = '4e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-21)
NOEUDS = {
    'ax + b = c': '603fba3a-b87d-44f6-a656-cfd2e33be342',
    'ax + b = cx + d': '3dc5bb7e-6b09-41e0-97a4-98a440ac81c3',
    'Équations : premier degré': 'f4d9a099-6f97-4dcb-8cc9-a9eaa78d9db7',
}
# Modèles existants retenus (prod, publiés, 2026-12-21 ; titres exacts)
EX = {
    'fd20acd6': ('fd20acd6-6d27-40e7-bd57-566e6a41200e', "Tester si un nombre est solution d'une équation"),
    '53b5e68d': ('53b5e68d-28ae-4bd8-9cb0-a4335ca689a7', 'Multiplication'),
    '6a60ed10': ('6a60ed10-3090-4278-b39a-292a6601c5c6', 'Multiplication'),
    '4466d293': ('4466d293-33fd-4a47-b707-2e56297ed527', 'Division'),
    'd80e2e02': ('d80e2e02-b4eb-4170-84f3-ce4fcbe94875', 'Soustraction (2) $a-x=b$'),
    'c81c5852': ('c81c5852-9be1-4bd0-bc87-855faabb54f5', 'Équation linéaire du premier degré'),
    'dcf060e6': ('dcf060e6-647c-40c7-b5e4-9bb680010bc6', 'Équation linéaire du premier degré'),
    '779ee55a': ('779ee55a-2fc4-4778-b7b0-4ea4b99e5646', 'Équation linéaire du premier degré'),
    '8c173562': ('8c173562-4cfe-4a98-9d03-ca33313ff4e2', 'Équation linéaire du premier degré'),
    '5e2db3d1': ('5e2db3d1-9ba5-4e90-8f64-24a40b6b2caf', 'Mettre en équation ax + b = cx + d'),
    'bf8a9d2d': ('bf8a9d2d-5d7a-442e-8180-9b55dbc2b53f', 'Résoudre un problème par une équation'),
    'b5fb27b0': ('b5fb27b0-dd83-4d19-bb23-fec0f51c82bb', 'Addition'),
    'aca32223': ('aca32223-37cb-4d05-8d4d-5fe27bb9b921', 'Multiplication $a \\times x=b$'),
    '1cd9dc60': ('1cd9dc60-8fcf-4f8e-85e4-b5a66398f8cf', 'Quelle équation traduit le problème ?'),
    'd4668b2d': ('d4668b2d-5eba-4836-8661-b13776b9c422', 'Quelle équation traduit le problème ?'),
}

NEUFS = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/4-series-equations'
neufs = {}
for f in sorted(glob.glob(NEUFS + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert 'id' in d, f
    neufs[os.path.basename(f).split('-')[1]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 22, sorted(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def items_existants(m):
    return [item(*EX[e[0]], max(e[1], 1), e[2] if len(e) > 2 else None) for e in m]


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

# Tous les neufs placés hors bilan ; pas de doublon ; ni algorithme ni démonstration dans un bilan
places = {i['templateId'] for s in series if s['series_type'] != 'review' for i in s['items']}
assert {v[0] for v in neufs.values()} <= places
interdits = {i['templateId'] for s in series if s['series_type'] in ('algorithms', 'proofs') for i in s['items']}
titres = [s['title'] for s in series]
assert len(titres) == len(set(titres)), titres
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
    if s['series_type'] == 'review':
        assert not interdits & set(ids), s['title']

for p in COMPO.PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {p['titre']}", 'section': 'Préparation',
                   'items': items_existants(p['m'])})

doc = {'modeleDeChapitre': {'titre': "Trouver l'inconnue : les équations du premier degré",
                            'id': '3e0374bf-1041-440b-a4ff-581188f879b6'},
       'grade': '4', 'niveauxAcceptes': ['3'], 'niveauxPreparation': ['5'],
       'series': series}
out = sys.argv[3] if len(sys.argv) > 3 else W + '/scripts/series/chapitres/4-equations.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
