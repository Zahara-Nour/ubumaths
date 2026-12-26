"""Fichier des 17 séries (+ 1 de Préparation) de « Écrire plus précis que l'unité : les nombres décimaux » (6e),
d'après la composition validée (2026-12-13) et la phase 0 du lot des 20 modèles neufs.

Usage : python3 docs/wip/questions/series-6e-decimaux-fichier.py <worktree>
  - composition : series-6e-decimaux-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/6e-series-decimaux/ (id écrit par create-questions).
Écrit scripts/series/chapitres/6-nombres-decimaux.json.
"""
import glob
import json
import os
import re
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-6e-decimaux-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '6e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13) ; « droite graduée » et « ordre » : ceux de « Décimaux : numération »
NOEUDS = {
    'Nombres et calculs': 'ba60d71a-751d-42f2-96ab-ef3d1780351e',
    'Décimaux : numération': 'c1718129-d89c-4291-8015-905e41307b0d',
    'Entiers : numération': '8bd9867e-2828-4155-9027-31de2bedffe8',
    'droite graduée': '47c3b363-5e0c-41b0-abf5-1c5c79e6122a',
    'ordre': '89798048-ae78-417d-98b3-b92ce3296957',
}
# Groupe sans nom dans la composition (le groupe est le nœud) : le nom du découpage validé, sinon la page
# montre le nom du nœud (« droite graduée ») au milieu de groupes nommés
TITRE_GROUPE = {'droite graduée': 'Demi-droite graduée'}
# Modèles existants retenus (prod, publiés, 2026-12-13)
EX = {
    '030e3554': ('030e3554-0a49-4a22-9931-bebd2a8cb227', 'Encadrer un nombre décimal'),
    '0ce253ea': ('0ce253ea-fd79-4810-81c3-5a0dc2e9d38d', 'Placer un nombre décimal'),
    '111ba9c5': ('111ba9c5-8069-4416-8699-7de77939ae77', 'Lire un nombre décimal sur le matériel'),
    '25b269de': ('25b269de-5019-4ecf-90bf-7feed86eb444', 'Unités, dixièmes, centièmes, millièmes'),
    '2c5bae8f': ('2c5bae8f-03e3-44c6-9dbd-6849c7177ceb', 'Liens entre les unités de numération'),
    '2e982062': ('2e982062-0fc9-473f-8aa2-affaf55c567d', 'Intercaler un nombre décimal'),
    '4a2edffb': ('4a2edffb-8237-4dee-8308-2f45261a33bd', 'Repérer un point par un nombre décimal'),
    '4bcbbaae': ('4bcbbaae-a01d-43c2-903c-1b365a438761', 'Le nombre de dizaines, de centièmes…'),
    '4d825d44': ('4d825d44-928a-4461-9df0-3b3c3fdc74fc', "Le chiffre d'un rang"),
    '67954fbb': ('67954fbb-d89f-4893-a2a0-30d393e979c5',
                 "Par combien multiplier ou diviser pour changer le rang d'un chiffre"),
    '6dba93c8': ('6dba93c8-b8e6-4888-843b-ac9f821c4a7e', 'Lire une abscisse grâce à des zooms'),
    '8166ccbf': ('8166ccbf-cdc7-4d47-aa6f-8db2cbd80267', "Lire et écrire un nombre décimal (jusqu'à 999 999,999)"),
    '8adac6d1': ('8adac6d1-3537-48b8-9bc4-dcf41eb27590', 'Repérer un nombre décimal'),
    '8d7edbde': ('8d7edbde-d1d0-4a9d-bb6e-7e516ef1381d', "Grands nombres jusqu'aux milliards"),
    '92db5823': ('92db5823-66b8-4778-9c40-42f6b5eed9fe', 'Ranger des nombres décimaux'),
    'a1b46489': ('a1b46489-4566-449e-a4e9-e1e144a0b11d', 'Comparer deux nombres décimaux'),
    'b7d28fdd': ('b7d28fdd-58ad-4b27-acc1-891820883536', 'Le nombre mystère'),
    'bc2cc245': ('bc2cc245-bb5c-4063-bb15-8243a5dbefb5', 'Lire et écrire un nombre décimal'),
    'd7781eed': ('d7781eed-7930-4619-9b00-caade882a637', 'Reconnaître un nombre décimal'),
    'd9c8ff67': ('d9c8ff67-3f11-4a45-94c4-1068627c700e', 'Écrire un nombre sans zéros inutiles'),
    'e28629a0': ('e28629a0-7a21-47a1-86e8-34aa827abc79', "Arrondir un nombre décimal à l'unité"),
    'e75cb1a3': ('e75cb1a3-56f6-4498-b6bf-06e852b3252d', 'Arrondir un nombre décimal'),
    'e76ab26f': ('e76ab26f-60f2-4fd6-b045-1be72afd9154', 'Écrire un grand nombre en lettres et en chiffres'),
    'e831225e': ('e831225e-20fc-4aad-9c51-994dd2032de8', 'Recomposer un nombre décimal'),
    'fdf0418e': ('fdf0418e-3be5-4837-b5e5-d4bee77d1fcf', 'Comparer deux nombres décimaux'),
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte), phase 0
NEUFS_PAR_BILAN = {6: ['C3', 'M1', 'M3', 'M2', 'M5'],
                   17: ['C6', 'M6', 'M7', 'C8', 'M8', 'M9', 'P1', 'C10', 'M10', 'M11']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/6e-series-decimaux/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[0]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 20, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def existant(m):
    id8, q, *v = m
    return item(*EX[id8], q, v[0] if v else None)


series = []
for num, s in enumerate(S, 1):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    if type_ == 'review':
        titre = f'{COURT} · {p} · {t}'
    else:
        g = g or TITRE_GROUPE[r]
        titre = f'{COURT} · {g} · {t}'
    items = [existant(m) for m in s['m']]
    # Neufs de la série : clé et quantité (« ×N » de la composition ; une carte ×1)
    for ligne in s['ecrire']:
        cle = ligne.split('.')[0]
        q = re.search(r'×(\d)', ligne)
        ident, nom, carte = neufs[cle]
        assert carte == (q is None), cle
        items.append(item(ident, nom, int(q.group(1)) if q else 1))
    for cle in NEUFS_PAR_BILAN.get(num, []):
        ident, nom, carte = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle ; tous les existants connus
places = {l.split('.')[0] for s in S for l in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']

for prep in PREPARATION:
    items = [existant(m) for m in prep['m']]
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items})

doc = {'modeleDeChapitre': {'titre': "Écrire plus précis que l'unité : les nombres décimaux",
                            'id': '43097a09-d04c-47d1-b52d-becd26386393'},
       'grade': '6', 'niveauxAcceptes': [], 'niveauxPreparation': ['CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/6-nombres-decimaux.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
