"""Fichier des 13 séries (+ 2 de Préparation) de « Écrire l'infiniment grand et petit : les puissances »
(3e), d'après la composition validée (2026-12-13) et la phase 0 du lot des 18 modèles neufs.

Usage : python3 docs/wip/questions/series-3e-puissances-fichier.py <worktree>
  - composition : series-3e-puissances-composition.py (id courts, quantités, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/3-series-puissances/ (id écrit par create-questions).
Écrit scripts/series/chapitres/3-puissances.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-3e-puissances-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '3e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13)
NOEUDS = {
    'définition': '9ab3a0d8-7a2c-4a7a-973f-92c9a6a757ab',
    'Puissances : calculs': '0440f40d-9150-4dc7-915d-a473affcbcae',
    'puissances de 10': 'ba16f838-55ac-4080-8a04-d851d9e92809',
    'Nombres et calculs': 'ba60d71a-751d-42f2-96ab-ef3d1780351e',
    'notation scientifique': '1f0316af-18fd-40db-8c32-4f72e78d77f8',
}
# Titre d'une série sans nom de groupe : sa notion, avec une majuscule
SANS_GROUPE = {'puissances de 10': 'Puissances de 10', 'notation scientifique': 'Notation scientifique'}
# Modèles existants retenus (prod, publiés, 2026-12-13)
EX = {
    '15368b02': ('15368b02-73cc-4f0d-b978-fa0d0848eb03', "Définition d'une puissance à exposant négatif"),
    '18761148': ('18761148-ca6b-4c7f-ae72-506819de30bb', "Diviser $2$ puissances d'un même nombre."),
    '1db08bdc': ('1db08bdc-e262-464c-9a51-b77b281e0510', 'Diviser $2$ puissances de $10$.'),
    '27d0361f': ('27d0361f-e935-4443-b631-f69d523928ea', "Multiplier $2$ puissances d'un même nombre."),
    '2d8e7948': ('2d8e7948-bec8-4520-8d3d-4d6ac6d3d34c', 'Puissances de 10'),
    '2e9b26b0': ('2e9b26b0-a75f-4531-bb59-49fd2171b2ef', "Puissance d'un produit"),
    '35f82aad': ('35f82aad-c94f-4d8a-84d6-12faeebf1c7f', 'Problèmes et notation scientifique'),
    '3a27da01': ('3a27da01-651a-41ff-b45a-4ba51963ec2a', 'Beaucoup de très petits'),
    '3fe98dd9': ('3fe98dd9-7545-4287-8301-7d87e8c1976f', 'Traduire une puissance en produit'),
    '4115768c': ('4115768c-ddd5-4ecd-9436-ae3228dd9eed', "Calculer l'inverse d'un nombre"),
    '5b627bb7': ('5b627bb7-201f-4482-91e7-58b98604a4f9', 'Multiplier $2$ puissances de $10$'),
    '62eae788': ('62eae788-7844-4b17-a9fa-9b938d566dc7', "L'inverse d'un nombre"),
    '65110463': ('65110463-afc0-4dfd-91b3-977fd7402de7', "Calculer l'inverse d'un nombre"),
    '65d05984': ('65d05984-666d-4749-9851-d4f60f83512f', 'Méga, giga : clés USB et téléchargements'),
    '743c0809': ('743c0809-885f-4536-bad4-267cffbb1ae7', 'Diviser $2$ puissances de $10$.'),
    '8ac99be4': ('8ac99be4-a6be-4c89-90c8-c7d8974313f4', 'Multiplier et diviser des puissances de $10$.'),
    '8b213d74': ('8b213d74-4ffa-4a6e-88c4-cb6bf3bed88a', "Diviser $2$ puissances d'un même nombre."),
    '953574d4': ('953574d4-e345-4a5d-9435-7faecc3ff7ac', "Écrire un nombre décimal à l'aide de la notation scientifique"),
    '9f380957': ('9f380957-48db-4b31-9f28-61fc4bfb5420', "Écrire un nombre écrit avec une puissance de $10$ à l'aide de la notation scientifique"),
    '9f660581': ('9f660581-dcd2-470e-9ad1-6c7b5982ee1c', "Carré et opposé d'un carré"),
    'ac0e5b62': ('ac0e5b62-b6bc-4a82-85c4-d1b25a9d4d69', "Écrire un nombre entier à l'aide d'une puissance de $10$"),
    'bb9cff7b': ('bb9cff7b-f2c7-40ce-af3c-249970ad0a9e', "Multiplier $2$ puissances d'un même nombre."),
    'd95b5eff': ('d95b5eff-201d-40e6-bb0a-570710330c57', 'Le trajet de la lumière'),
    'd9f2003b': ('d9f2003b-d028-4bcb-b5ab-2fe93933c5b4', 'Traduire un produit en puissance'),
    'dc68386c': ('dc68386c-1490-40e4-a1ac-4b2a12928324', 'Puissances : bases cachées'),
    'f0ad3ff0': ('f0ad3ff0-3785-4521-921d-ab43a71ca407', 'Comparer de très petites masses'),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1) et leur quantité (phase 0)
NEUFS_PAR_SERIE = {
    1: [('C1', 1), ('C2', 2), ('C3', 1)],
    2: [('A1', 2)],
    3: [('C4', 1), ('C5', 2), ('C6', 2)],
    4: [('M1', 2), ('M2', 1), ('M3', 1)],
    6: [('A1', 1)],
    8: [('C7', 1), ('C8', 2), ('C9', 1)],
    9: [('M4', 1), ('M5', 1), ('M6', 1)],
    11: [('M7', 2), ('M8', 1)],
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte)
NEUFS_PAR_BILAN = {7: ['C2', 'C3', 'A1', 'C5', 'C6', 'M1', 'M2', 'M3'],
                   13: ['C8', 'C9', 'M4', 'M5', 'M6', 'M7', 'M8']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/3-series-puissances/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 18, len(neufs)


def item(ident, titre, q):
    return {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}


series = []
for num, s in enumerate(S, 1):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g or SANS_GROUPE[r]} · {t}'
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

doc = {'modeleDeChapitre': {'titre': "Écrire l'infiniment grand et petit : les puissances",
                            'id': 'b2604d73-b9ca-4269-9411-52d42af5529d'},
       'grade': '3', 'niveauxAcceptes': ['4'], 'niveauxPreparation': ['4'],
       'series': series}
out = W + '/scripts/series/chapitres/3-puissances.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
