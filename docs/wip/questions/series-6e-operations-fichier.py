"""Fichier des 19 séries (+ 1 de Préparation) de « Prévoir avant de calculer : opérations sur les décimaux » (6e),
d'après la composition validée (2026-12-13) et la phase 0 du lot des 14 modèles neufs.

Usage : python3 docs/wip/questions/series-6e-operations-fichier.py <worktree>
  - composition : series-6e-operations-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (export, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/6e-series-operations/ (id écrit par create-questions).
Écrit scripts/series/chapitres/6-operations-sur-les-decimaux.json.
"""
import glob
import json
import os
import re
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-6e-operations-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '6e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13)
NOEUDS = {
    'Nombres et calculs': 'ba60d71a-751d-42f2-96ab-ef3d1780351e',
    'Décimaux : calculs': '83a0aeef-1abe-444e-b386-846a49017d1e',
    'multiplication': '41b6bef6-7831-49e9-a44f-7700a39207e9',
    'arrondis et ordres de grandeur': '883b5c2e-93c3-42f8-9f07-78b89d4798fe',
    'Préalgorithmique': '3854295b-677f-44bc-9eb2-9b5c717c81c8',
}
# Tous les groupes de la composition sont nommés
TITRE_GROUPE = {}
# Modèles existants retenus (prod, publiés, 2026-12-13)
EX = {
    '01bdf786': ('01bdf786-3813-4281-a45e-15fd6d11c87b', 'Place les nombres et calcule une soustraction de décimaux (jusqu’aux millièmes)'),
    '04586513': ('04586513-034d-4503-8eb8-e8a3789000b9', 'Multiplier par $0.5$'),
    '0a93ac99': ('0a93ac99-aa32-4471-9ce2-7180278d737b', 'Additionner par regroupements'),
    '0fad085e': ('0fad085e-0c6d-4f2f-901e-2b57701431a2', 'Multiplier un nombre décimal par $5$'),
    '2aae946c': ('2aae946c-e511-40e9-8a15-59967181590b', 'Problèmes avec des données inutiles'),
    '32b7a9bc': ('32b7a9bc-300c-44a1-af0d-a811ca688eb2', 'Problèmes de produits décimaux'),
    '33ff7000': ('33ff7000-4605-4e22-81db-6e2307cd6291', "Dernier chiffre et décimales d'un produit de décimaux"),
    '341cdac0': ('341cdac0-a149-438b-a1a4-ec9255fbca1c', 'Multiplier par $0.5$'),
    '34bfa4b1': ('34bfa4b1-fd08-4213-8e76-3c32198b5967', "Poser la multiplication d'un nombre décimal par un nombre entier"),
    '3c40e59b': ('3c40e59b-cde5-4eab-85b5-f8bd0f91ed80', 'Calculer un produit'),
    '44d352a2': ('44d352a2-579c-44cc-b804-43bbcec8da4e', 'Compléter une multiplication par 0,1, 0,01 ou 0,001'),
    '4643ed4a': ('4643ed4a-4cb9-456f-bc7b-a36c99b8290a', 'Multiplier deux multiples de $10$'),
    '4a097db2': ('4a097db2-5c7e-47d7-8e1b-7a7edd746363', 'Multiplier par $0.001$'),
    '4aa51892': ('4aa51892-3278-4b1d-af37-dbfc4e1ae5f1', 'Identifier une instruction dans un programme'),
    '4b0b03b7': ('4b0b03b7-3b46-4531-aaca-44ab04b13d1c', 'Soustraire des nombres décimaux'),
    '4b543657': ('4b543657-6739-4183-8959-32f282fa826f', 'Calculer astucieusement un produit'),
    '51c8a618': ('51c8a618-34da-4f41-830b-c959fb5afb67', 'Reconnaître une addition de décimaux bien posée'),
    '571ca739': ('571ca739-e3be-47de-b431-e888a9e46f18', 'Calculer un produit'),
    '5ae38a8a': ('5ae38a8a-240e-474b-a239-e78ec03d7560', 'Reconnaître une soustraction de décimaux bien posée'),
    '60ad8893': ('60ad8893-00b7-4f6e-aee9-fc255709c509', 'Quelles informations servent ?'),
    '6268eb21': ('6268eb21-1b8e-4264-953c-0c1abdcd6dc7', 'Placer la virgule dans le produit'),
    '6a16303a': ('6a16303a-acb1-46c4-aed2-ebae62cb5c32', 'Calculer une différence'),
    '6adcd053': ('6adcd053-17ce-40f7-9da7-92ab8d2d27e0', 'Additionner des décimaux en regroupant'),
    '7607426e': ('7607426e-7e1e-4312-a1ee-d3c70a64764d', 'Multiplier par $2.5$'),
    '7c1f54d2': ('7c1f54d2-88f4-4101-9fec-a3835165569c', 'Multiplier par $0.1$'),
    '7d57fb3b': ('7d57fb3b-a050-4920-8231-e5ac609fa07d', 'Calculer une différence'),
    '7dcb0da1': ('7dcb0da1-1975-4a9f-878a-71026aca612e', 'Problèmes à plusieurs étapes avec des décimaux'),
    '7deff4e0': ('7deff4e0-61c6-42bd-8cfb-ddcad1c94b35', 'Contrôler par un ordre de grandeur'),
    '814a46a9': ('814a46a9-2f73-4b2d-91e4-2052fc425b53', 'Calculer un produit'),
    '819df2a9': ('819df2a9-5dd9-40c5-9525-c68e626c04b6', 'Calculer un produit'),
    '85c1b573': ('85c1b573-a1f7-438f-966b-f43dc34f32e4', 'Ajouter 0,9 ; 1,9 ; 2,9 en compensant'),
    '918598f5': ('918598f5-d7b0-43f8-b679-f69ab2039134', 'Calculer astucieusement un produit'),
    '9826af8b': ('9826af8b-0ba0-4c43-b9ed-dd6ccf552723', 'Calculer astucieusement un produit'),
    'a29bf7c7': ('a29bf7c7-6ecc-4650-a731-a32fb896c9e4', 'Poser la multiplication de deux nombres décimaux'),
    'a2ba4759': ('a2ba4759-4bfb-419c-92d3-7f4b5411982c', 'Soustraire 0,9 ; 1,9 ; 2,9 en compensant'),
    'b586bdf8': ('b586bdf8-0b7b-452b-9fe5-a7f3d6da456a', 'Additionner des nombres décimaux'),
    'bac3e110': ('bac3e110-94a4-459e-a0a1-238c60266555', 'Multiplier par $0.01$'),
    'befab91c': ('befab91c-c77e-464e-a5bf-79206462928d', 'Programme pour un résultat donné'),
    'd3348c15': ('d3348c15-81a2-481b-bbe5-aa2ef1bc56c0', 'Multiplier par $0.1$'),
    'ddbce820': ('ddbce820-5e75-4a7a-832e-33980cd4b43a', 'Calculer un produit'),
    'e1b540fa': ('e1b540fa-1be8-4993-a731-e536eac64c3e', 'Calculer un produit'),
    'e3d87166': ('e3d87166-f0cb-4a9a-ab24-6377e612cfeb', "Multiplier par 0,1, c'est diviser par 10"),
    'e69cfdc9': ('e69cfdc9-5f74-4a8d-a7b4-1c96e6edd9a8', 'Place les nombres et calcule une addition de décimaux (jusqu’aux millièmes)'),
    'e8db6091': ('e8db6091-2d87-4f76-aab4-af17aa3071f3', 'Multiplier par $1.5$'),
    'eca617ae': ('eca617ae-eaae-4dcb-b37b-1c27cecfc31c', "Retirer des unités d'un seul rang"),
    'f1295102': ('f1295102-f779-4e3a-adcb-4072410a2f99', 'Exécuter un programme pour un nombre de départ'),
    'f5651c7d': ('f5651c7d-363a-48fa-bf62-3cff037076ef', "Un produit de décimaux par l'aire"),
    'ff3ee576': ('ff3ee576-e032-4c82-a428-9f49f046c313', 'Calculer une somme'),
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte), phase 0
NEUFS_PAR_BILAN = {4: ['C2', 'M1', 'M2'], 13: ['C4', 'M3', 'C6', 'M4', 'M5'], 18: ['M6', 'M7', 'M8']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/6e-series-operations/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[0]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 14, len(neufs)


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

doc = {'modeleDeChapitre': {'titre': 'Prévoir avant de calculer : opérations sur les décimaux',
                            'id': 'e4e551f6-c9a3-4b9c-97ac-cd47e321a602'},
       'grade': '6', 'niveauxAcceptes': [], 'niveauxPreparation': ['CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/6-operations-sur-les-decimaux.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
