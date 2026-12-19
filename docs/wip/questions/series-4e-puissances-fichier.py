"""Fichier des 11 séries (+ 1 de Préparation) de « Abréger un produit répété : les puissances » (4e), d'après la
composition validée (2026-12-19) et la phase 0 du lot des 9 modèles neufs.

Usage : python3 docs/wip/questions/series-4e-puissances-fichier.py <worktree> [<dossier des neufs>]
  - composition : series-4e-puissances-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-19), ci-dessous ;
  - modèles neufs : scripts/questions/4e-series-puissances/ (id écrit par create-questions), ou un autre
    dossier (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/4-puissances.json (ou, avec un 3e argument, ce chemin).
"""

import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-4e-puissances-composition')
S = COMPO.S

W = sys.argv[1]
COURT = '4e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-19)
NOEUDS = {
    'définition': '9ab3a0d8-7a2c-4a7a-973f-92c9a6a757ab',
    'puissances de 10': 'ba16f838-55ac-4080-8a04-d851d9e92809',
    'Puissances : sens et écritures': '81bb757f-9084-4de7-ac7e-196aec4852ea',
    'produit de puissances': 'f713c47b-7fdc-4dc8-a683-fc5fc86a339d',
    'Puissances : calculs': '0440f40d-9150-4dc7-915d-a473affcbcae',
}
# Modèles existants retenus (prod, publiés, 2026-12-19)
EX = {
    'dfe8ca79': ('dfe8ca79-452b-4e6f-a235-ce2166441c60', 'Lire une puissance'),
    '3fe98dd9': ('3fe98dd9-7545-4287-8301-7d87e8c1976f', 'Traduire une puissance en produit'),
    'd9f2003b': ('d9f2003b-d028-4bcb-b5ab-2fe93933c5b4', 'Traduire un produit en puissance'),
    '9f660581': ('9f660581-dcd2-470e-9ad1-6c7b5982ee1c', "Carré et opposé d'un carré"),
    '2d8e7948': ('2d8e7948-bec8-4520-8d3d-4d6ac6d3d34c', 'Puissances de 10'),
    'ac0e5b62': ('ac0e5b62-b6bc-4a82-85c4-d1b25a9d4d69', "Écrire un nombre entier à l'aide d'une puissance de $10$"),
    'ae8ad17a': ('ae8ad17a-39ad-486b-aea5-6d1a61f2a885', "Écrire un nombre entier à l'aide d'une puissance de $10$"),
    '50c3bc2f': ('50c3bc2f-57c4-4f71-852b-128dada545a9', 'Cours : le produit ou le quotient de deux puissances'),
    '31f959ed': ('31f959ed-0147-4aea-be5b-979e81d9214a', 'Cours : vrai ou faux sur les règles de calcul des puissances'),
    '2e9b26b0': ('2e9b26b0-a75f-4531-bb59-49fd2171b2ef', "Puissance d'un produit"),
    '78029184': ('78029184-b834-443c-b7ad-21ea8f095816', 'Méthode : quelle règle de calcul utiliser'),
    '58e55361': ('58e55361-f06b-441f-9372-2a4b4ea03483',
                 'Méthode : calculer un produit de puissances de même exposant sans calculatrice'),
    '27d0361f': ('27d0361f-e935-4443-b631-f69d523928ea', "Multiplier $2$ puissances d'un même nombre."),
    'de2cd6a1': ('de2cd6a1-dd65-41d7-a9ed-92da94178572', 'Multiplier $2$ puissances de $10$.'),
    '0fe6015f': ('0fe6015f-ffa5-4cee-8bd4-9a57de401b84', 'Problèmes avec des puissances'),
    '3107454a': ('3107454a-6271-430b-ab8e-26c28fa69772', 'Calculer un carré'),
    '7b08589b': ('7b08589b-c870-4632-9f36-50d6c441b15b', 'Le cube de 10'),
    '5edc1514': ('5edc1514-51d0-4905-8982-2205086e9ae8', 'Trouver un nombre positif de carré donné'),
    '9d9b2301': ('9d9b2301-700d-4613-bba3-5c62017fb193', 'Calculer avec des carrés et des cubes'),
}

NEUFS = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/4e-series-puissances'
neufs = {}
for f in sorted(glob.glob(NEUFS + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert 'id' in d, f
    neufs[os.path.basename(f).split('-')[1]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 9, sorted(neufs)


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

doc = {'modeleDeChapitre': {'titre': 'Abréger un produit répété : les puissances',
                            'id': 'd1d3ccc6-a4dd-4e31-81aa-7bdb47cef369'},
       'grade': '4', 'niveauxAcceptes': ['3'], 'niveauxPreparation': ['5'],
       'series': series}
out = sys.argv[3] if len(sys.argv) > 3 else W + '/scripts/series/chapitres/4-puissances.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
