"""Fichier des 14 séries (+ 1 de Préparation) de « Prendre une part d'une part : multiplier des fractions » (4e),
d'après la composition validée (2026-12-18) et la phase 0 du lot des 12 modèles neufs.

Usage : python3 docs/wip/questions/series-4e-fractions-fichier.py <worktree>
  - composition : series-4e-fractions-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-19), ci-dessous ;
  - modèles neufs : scripts/questions/4e-series-fractions/ (id écrit par create-questions).
Écrit scripts/series/chapitres/4-fractions.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-4e-fractions-composition')
S = COMPO.S

W = sys.argv[1]
COURT = '4e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-19)
NOEUDS = {
    'simplification': '3e2f28ab-8ab7-469a-bb82-bfb19b4ed4f3',
    'définition': 'b8bf2b58-e194-481e-9785-f771f46df574',
    'multiplication': 'ba8077bb-4aa8-473e-ae4f-c4a38b2a32ca',
    "fraction d'une quantité": '30897b1d-e910-4196-8cf0-408d71ea0315',
    'Fractions : sens et écritures': 'df0b929e-ea8b-4f76-a7e3-8c19c7886184',
    'Fractions : calculs': '20b2daba-a64f-4020-96a7-8b13cad55139',
}
# Modèles existants retenus (prod, publiés, 2026-12-19)
EX = {
    '47e9210d': ('47e9210d-d7b4-4ba2-8e41-dfe7d2924086', 'Cours : la bonne façon de simplifier une fraction'),
    'd14fe0cf': ('d14fe0cf-cbbf-4349-a32d-4fd30de05c7f', 'Simplifier une fraction'),
    '4f4a5c94': ('4f4a5c94-b162-4250-bc7c-255f9951c365', 'Simplifier une fraction'),
    '90dca27a': ('90dca27a-fc58-4821-9648-9cdc406b263f', 'Simplifier une fraction'),
    '6ee07e5a': ('6ee07e5a-3297-4d2f-9c85-90cfc252a666', 'Cours : vrai ou faux sur la fraction quotient'),
    '70c52ae9': ('70c52ae9-4bdf-45be-b1e5-6fbde1ede513', 'Nombre rationnel'),
    'b2af6f39': ('b2af6f39-9f24-4491-95ba-7d25d53813fe', 'Simplifier une fraction'),
    'c415d81d': ('c415d81d-64be-453a-a30e-fb5625530a68', 'Définition par quotient'),
    'f4e3c18f': ('f4e3c18f-54ec-489a-8712-182c5ed53637', 'Calculer un produit'),
    'f705befd': ('f705befd-9b37-45a9-8ee5-1f431e99b884', 'Calculer un produit'),
    '25b78a6f': ('25b78a6f-7a6e-4067-a729-761351333b27', 'Calculer un produit'),
    '4bbe387a': ('4bbe387a-6577-437f-8ae5-58619f22c115', 'Calculer un produit'),
    '23b29a15': ('23b29a15-e08d-4c9c-bccf-97e589587578', 'Compléter une multiplication à trou'),
    'b7b0cfb6': ('b7b0cfb6-4916-48cb-a94f-bdb431d71cd6', "Vrai ou faux : la fraction d'un nombre"),
    'ece43e92': ('ece43e92-c87e-4ea5-b1d1-28045635996f', 'Traduire « de » par une multiplication'),
    'a635df43': ('a635df43-313d-47f7-a445-2020867ed2e4', "Fraction d'une fraction"),
    '63a06b04': ('63a06b04-a830-47e2-a588-ade704b930af', "Représenter une fraction d'une fraction"),
    'c9c3a8a3': ('c9c3a8a3-575a-4d8d-b278-cc22d348f274', 'Appliquer une fraction à un entier'),
    'eede19fb': ('eede19fb-a23a-4a94-af93-3f3163370155', "Une partie d'une partie"),
    '1764d709': ('1764d709-57a0-45aa-bd29-c430454e95a5', 'Une partie, puis une partie du reste'),
    '87122074': ('87122074-bc9c-409b-9b91-427f51398f25', 'Cours : la fraction, un quotient'),
    '9c28439b': ('9c28439b-9a44-4c0f-862a-d5b3509b235a', "Cours : prendre une fraction d'un nombre"),
    '6fdcdda1': ('6fdcdda1-abba-44d5-9e10-610599ff8b06', 'Définition par quotient'),
    '378aa770': ('378aa770-4d92-4c21-aa2f-05d8f9cc4fb4', 'Multiplier une fraction par un entier'),
    '9293eb9a': ('9293eb9a-8b9a-43c1-b6bf-d2f71134dd44', "Calculer une fraction d'une quantité"),
    '0be55013': ('0be55013-6c7d-447b-98f4-bdfa574ad506', "Calculer une fraction d'une quantité"),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/4e-series-fractions/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert 'id' in d, f
    neufs[os.path.basename(f).split('-')[1]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 12, sorted(neufs)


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

doc = {'modeleDeChapitre': {'titre': "Prendre une part d'une part : multiplier des fractions",
                            'id': '9a4fc290-6429-467e-ac4d-1baae392ac15'},
       'grade': '4', 'niveauxAcceptes': ['3', '6'], 'niveauxPreparation': ['6'],
       'series': series}
out = W + '/scripts/series/chapitres/4-fractions.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
