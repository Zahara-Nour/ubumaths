"""Écrit scripts/series/chapitres/2-equations-inequations.json à partir de la composition validée
(docs/wip/questions/series-seconde-equations-composition.py) et des 14 modèles neufs
(scripts/questions/2-series-equations/, publiés le 2026-12-14).

Ids et titres des modèles existants, ids des nœuds : relevés en prod (lecture seule) le 2026-12-14.

Usage : python3 docs/wip/questions/series-seconde-equations-fichier.py
"""
import glob
import json
import os

COMPOSITION = 'docs/wip/questions/series-seconde-equations-composition.py'
NEUFS = 'scripts/questions/2-series-equations'
SORTIE = 'scripts/series/chapitres/2-equations-inequations.json'
COURT = '2nde'

ns = {}
exec(open(COMPOSITION, encoding='utf-8').read(), ns)
S, PREP = ns['S'], ns['PREPARATION']

# Modèles existants : id8 → (id, titre), relevés en prod (tous publiés)
EXISTANTS = {
    '206a24c4': ('206a24c4-d39e-4257-9569-b3423527178b', "Trouver l'erreur dans une résolution"),
    '214f7500': ('214f7500-0e36-4208-b688-44ddabde06d8', 'Formuler une implication'),
    '29d74cf6': ('29d74cf6-a8bc-4545-b83c-d772ec6e3f0f', 'Résoudre une inéquation a + x ⩾ b'),
    '2a98fb0b': ('2a98fb0b-f1c1-4d5f-923d-90a59e953924', 'Position relative de deux droites'),
    '4563f7c5': ('4563f7c5-b7bb-4c0d-bc39-6be10205f6c4', 'Résoudre une équation ax = b'),
    '57585d68': ('57585d68-65d1-42ce-b146-99b924b517b3', 'Ajouter des inégalités'),
    '58984eff': ('58984eff-03a7-4cf6-9050-a486e7eefee9', 'Résoudre une équation a + x = b'),
    '75439740': ('75439740-73da-4257-8896-6b64a9332e21', 'Résoudre une inéquation ax + b > 0'),
    '7560468d': ('7560468d-36cf-44bc-83b0-925ef8153a26', 'Ces nombres sont-ils solutions ?'),
    '75d0fc89': ('75d0fc89-24b1-4edb-abf2-82b7e76f272e', 'Implication ou équivalence ?'),
    '779ee55a': ('779ee55a-2fc4-4778-b7b0-4ea4b99e5646', 'Équation linéaire du premier degré'),
    '834c734f': ('834c734f-7887-4b08-8758-9f5002011f3f', 'Résoudre une équation ax + b = cx + d'),
    '911fab6d': ('911fab6d-e392-4789-a819-29666ed9c082', 'Raisonner sans tout résoudre'),
    'ab668c94': ('ab668c94-7f69-4cb9-9d50-cdeec974af6c', 'Mettre un problème en inéquation'),
    'ac9579d6': ('ac9579d6-7d48-4b88-8d2f-e8c5319867db', 'Résoudre une équation x² = a'),
    'bb3b8e76': ('bb3b8e76-e6de-4987-94c4-207e4f5acec0', 'Résoudre une équation produit nul'),
    'bb5fa6ef': ('bb5fa6ef-004d-4828-8277-a2aa3a2a6eba', 'Résoudre une inéquation ax + b ⩾ cx + d'),
    'bf8a9d2d': ('bf8a9d2d-5d7a-442e-8180-9b55dbc2b53f', 'Résoudre un problème par une équation'),
    'c178b28c': ('c178b28c-7de4-436e-a3b3-0b8021cf19d9', 'Résoudre un problème par une équation'),
    'c81c5852': ('c81c5852-9be1-4bd0-bc87-855faabb54f5', 'Équation linéaire du premier degré'),
    'cf796fab': ('cf796fab-520e-4d68-9d6f-756e7c2afaa9', 'Résoudre une inéquation ax ⩾ b'),
    'd15b096f': ('d15b096f-50d8-49c5-9b5b-9d9363d55f1d', 'Multiplier une inégalité par un réel'),
    'e05203b0': ('e05203b0-9833-4647-b6dc-39b10f2ae5be', 'Une implication est-elle vraie ?'),
    'e8ce1278': ('e8ce1278-4f9c-4be5-9e45-e6323239a42b', 'Résoudre une équation ax + b = 0'),
    'ea999fe0': ('ea999fe0-0831-41bc-bc63-7ab0da4fef26', 'Démontrer que $\\sqrt{ab}\\leqslant\\frac{a+b}{2}$'),
}

# Nœuds de rangement (nom de la composition → id en prod)
NOEUDS = {
    'Équations : premier degré': 'f4d9a099-6f97-4dcb-8cc9-a9eaa78d9db7',
    'Implication et équivalence': '68973ff5-f847-491c-b602-375673d5d080',
    'Équations : produit et quotient': '63af2945-e48e-4883-bf28-4cca6b57fdba',
    'Algèbre': '600d983b-da8d-4d22-8c9a-e5e8eda869fa',
    'règles de calcul': '6788d3d0-a735-46df-9af2-d494b891a53e',
    'Inéquations : premier degré': '3a3a3e35-b1f9-49c9-8c70-24d9aa7d3ccf',
    'Inégalités': '1492dc67-e345-414a-b2b0-6d51d796dfb3',
}

# Modèles neufs : préfixe du fichier → (id, titre)
NEUF = {}
for f in sorted(glob.glob(os.path.join(NEUFS, '*.json'))):
    d = json.load(open(f, encoding='utf-8'))
    NEUF[os.path.basename(f).split('-')[0]] = (d['id'], d['title'])

# Modèles neufs de chaque série (composition et phase 0 validées), placés en tête : (préfixe, quantité)
NEUFS_PAR_SERIE = {
    0: [('C1', 1), ('C2', 2)],
    1: [('M1', 2)],
    4: [('C3', 1), ('C4', 2)],
    6: [('C5', 1), ('C6', 2)],
    7: [('M2', 3)],
    9: [('C2', 1), ('M1', 1), ('C4', 1), ('C6', 1), ('M2', 1)],
    10: [('C7', 1), ('C8', 2)],
    11: [('M3', 2)],
    13: [('C9', 1), ('C10', 2)],
    14: [('M4', 2)],
    17: [('C8', 1), ('M3', 1), ('C10', 1), ('M4', 1)],
}

TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}


def item(idt, titre, q, variations=None):
    it = {'modele': titre, 'templateId': idt, 'quantity': q, 'delay': 0}
    if variations is not None:
        it['variations'] = variations
    return it


def existant(m):
    k, q = m[0], m[1]
    return item(*EXISTANTS[k], q, m[2] if len(m) > 2 else None)


assert len(S) == 19, len(S)
assert len(NEUF) == 14, len(NEUF)
series = []
for i, s in enumerate(S):
    typ, forme = TYPES[s['t']]
    assert bool(s['ecrire']) == (i in NEUFS_PAR_SERIE and s['t'] != 'Bilan'), i
    items = [item(*NEUF[p], q) for p, q in NEUFS_PAR_SERIE.get(i, [])]
    items += [existant(m) for m in s['m']]
    if s['t'] == 'Bilan':
        titre = f"{COURT} · {s['p']} · Bilan"
    elif s['g'] == 'Pour aller plus loin':
        titre = f"{COURT} · {s['p']} · Pour aller plus loin · {s['t']}"
    else:
        titre = f"{COURT} · {s['g']} · {s['t']}"
    serie = {'title': titre, 'series_type': typ, 'notion': s['r'],
             'notion_node_id': NOEUDS[s['r']], 'group_name': s['g'], 'part_name': s['p'],
             'form': forme, 'items': items}
    series.append(serie)
for p in PREP:
    series.append({'title': f"{COURT} · Préparation · {p['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in p['m']]})

fichier = {
    'modeleDeChapitre': {'titre': 'Trouver toutes les solutions : équations et inéquations',
                         'id': '4b91988c-8224-46e6-9072-4cc6b6d30bb3'},
    'grade': '2',
    'niveauxAcceptes': ['3'],
    'niveauxPreparation': ['4', '3'],
    'series': series,
}
with open(SORTIE, 'w', encoding='utf-8') as f:
    json.dump(fichier, f, ensure_ascii=False, indent='\t')
    f.write('\n')
print(len(series), 'séries →', SORTIE)
tot = 0
for s in series:
    n = sum(it['quantity'] for it in s['items'])
    tot += n
    print(f"  {n:>3}  {s['title']}")
print('total', tot)
