"""Fichier des 12 séries (+ 2 de Préparation) de « Simplifier pour mieux calculer : les fractions » (3e),
d'après la composition validée (2026-12-12) et la phase 0 du lot des 17 modèles neufs.

Usage : python3 docs/wip/questions/series-3e-fractions-fichier.py <worktree>
  - composition : series-3e-fractions-composition.py (id courts, quantités, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/3-series-fractions/ (id écrit par create-questions).
Écrit scripts/series/chapitres/3-fractions.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-3e-fractions-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '3e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13)
NOEUDS = {
    'Arithmétique': '841b9ac9-0d08-4d54-bffa-d6b9fb2170d8',
    'Nombres premiers': '4f73aa09-f9ab-46ce-9272-7d58131da814',
    'multiples et diviseurs': '28de56e3-64d8-4a43-97cd-a070b551fbe1',
    'Nombres et calculs': 'ba60d71a-751d-42f2-96ab-ef3d1780351e',
    'simplification': '3e2f28ab-8ab7-469a-bb82-bfb19b4ed4f3',
    'Fractions : calculs': '20b2daba-a64f-4020-96a7-8b13cad55139',
}
# Modèles existants retenus (prod, publiés, 2026-12-13)
EX = {
    '00f35c55': ('00f35c55-d3a1-47e1-aada-08908b4e9615', 'Le labyrinthe des nombres premiers'),
    '1550954d': ('1550954d-ed8b-4ffd-b4b7-83ced8ec7dbd', 'Décomposer un entier en facteurs premiers, sans aide'),
    '1764d709': ('1764d709-57a0-45aa-bd29-c430454e95a5', 'Une partie, puis une partie du reste'),
    '30a906e7': ('30a906e7-b128-437c-9cc8-55361a50db36', 'Calculer un quotient'),
    '3527eaae': ('3527eaae-8a99-47fe-b7a3-8746b1c940f8', 'Calculer un quotient'),
    '4115768c': ('4115768c-ddd5-4ecd-9436-ae3228dd9eed', "Calculer l'inverse d'un nombre"),
    '415db113': ('415db113-8612-4bef-87b7-9006a863e057', 'Reconnaître un nombre premier'),
    '49a3d8ad': ('49a3d8ad-6467-45d1-8ee6-729241538c05', 'Problème de partage en lots identiques'),
    '4bbe387a': ('4bbe387a-6577-437f-8ae5-58619f22c115', 'Calculer un produit'),
    '5aa1d44c': ('5aa1d44c-074a-45d6-a03c-d4532b233b0a', 'Compléter une égalité de fractions'),
    '77ab770d': ('77ab770d-f591-4ad9-89e9-a03f6b413591', 'Décomposer en facteurs premiers'),
    '79a9aaa1': ('79a9aaa1-5b7a-44fd-b97d-fdfedfc62ffd', 'Additionner ou soustraire'),
    '86b80159': ('86b80159-8395-4546-8d0e-2828693b6d97', 'Compléter une addition ou soustraction à trou'),
    '90dca27a': ('90dca27a-fc58-4821-9648-9cdc406b263f', 'Simplifier une fraction'),
    '93998734': ('93998734-cf93-4db1-b437-ef073f8611de', 'Problèmes avec des fractions'),
    '9c03423a': ('9c03423a-38ce-44e3-ab44-20b4e90659b7', 'Utiliser un critère de divisibilité'),
    'a270c7aa': ('a270c7aa-6760-443e-bc1f-647486c33565', 'Enchaîner des calculs de fractions'),
    'a395f569': ('a395f569-1fa7-4d07-a85d-5c2a45edde3c', 'Calculer un quotient'),
    'ac63bdae': ('ac63bdae-faee-48e1-9d89-e496d42b4844', 'Ce qui reste de la tarte'),
    'acbd2280': ('acbd2280-4fc8-4842-8474-8693975e6019', 'Simplifier une fraction'),
    'c9d6c5db': ('c9d6c5db-e067-4056-9db9-4130485cb16a', 'Simplifier une fraction'),
    'd14fe0cf': ('d14fe0cf-cbbf-4349-a32d-4fd30de05c7f', 'Simplifier une fraction'),
    'e81493f7': ('e81493f7-38fe-4028-a265-872329534ae3', 'Utiliser un critère de divisibilité'),
    'eae76a51': ('eae76a51-a027-46c8-825e-bd8d5d897025', 'Mettre deux fractions au même dénominateur'),
    'eede19fb': ('eede19fb-a23a-4a94-af93-3f3163370155', "Une partie d'une partie"),
    'f4a88e1a': ('f4a88e1a-9c84-4a40-ae1d-6095d771a134', 'Engrenages et évènements qui reviennent ensemble'),
    'f705befd': ('f705befd-9b37-45a9-8ee5-1f431e99b884', 'Calculer un produit'),
    'f7d51551': ('f7d51551-3e17-4930-87aa-61835ed9692e', 'Trouver un chiffre pour que le nombre soit divisible'),
    'faf57d3b': ('faf57d3b-a954-4a3e-bd80-5ce4f5ee908c', 'Multiples et diviseurs'),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1) et leur quantité (phase 0)
NEUFS_PAR_SERIE = {
    1: [('C1', 1), ('C2', 1), ('C3', 2), ('C4', 2)],
    2: [('M1', 2), ('M2', 2), ('M3', 1)],
    6: [('C5', 1), ('C6', 2), ('C7', 1)],
    7: [('M4', 1), ('M5', 1), ('M6', 1)],
    8: [('A1', 3)],
    9: [('A1', 1)],
    10: [('M7', 2), ('M8', 1), ('M9', 1)],
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte)
NEUFS_PAR_BILAN = {5: ['C3', 'C4', 'M1', 'M2', 'M3'],
                   12: ['C6', 'C7', 'M4', 'M5', 'M6', 'A1', 'M7', 'M8', 'M9']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/3-series-fractions/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 17, len(neufs)


def item(ident, titre, q):
    return {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}


series = []
for num, s in enumerate(S, 1):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    items = [item(*EX[id8], q) for id8, q in s['m']]
    for cle, q in NEUFS_PAR_SERIE.get(num, []):
        ident, nom, _ = neufs[cle]
        items.append(item(ident, nom, q))
    for cle in NEUFS_PAR_BILAN.get(num, []):
        ident, nom, carte = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle
places = {c for v in NEUFS_PAR_SERIE.values() for c, _ in v}
assert places == set(neufs), set(neufs) - places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']

for prep in PREPARATION:
    items = [item(*EX[id8], q) for id8, q in prep['m']]
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items})

doc = {'modeleDeChapitre': {'titre': 'Simplifier pour mieux calculer : les fractions',
                            'id': '87b2f192-2acb-4780-93b8-39d086e98fbe'},
       'grade': '3', 'niveauxAcceptes': ['4', '5'], 'niveauxPreparation': ['4', '5', '6'],
       'series': series}
out = W + '/scripts/series/chapitres/3-fractions.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
