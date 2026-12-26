"""Fichier des 18 séries (+ 2 de Préparation) de « Prévoir le signe : multiplier et diviser les relatifs » (4e),
d'après la composition validée (2026-12-18) et la phase 0 du lot des 14 modèles neufs.

Usage : python3 docs/wip/questions/series-4e-relatifs-fichier.py <worktree>
  - composition : series-4e-relatifs-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-18), ci-dessous ;
  - modèles neufs : scripts/questions/4e-series-relatifs/ (id écrit par create-questions).
Écrit scripts/series/chapitres/4-relatifs.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-4e-relatifs-composition')
S = COMPO.S

W = sys.argv[1]
COURT = '4e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-18)
NOEUDS = {
    'produit': '0f961289-d6d5-4527-97c5-9df46222de3f',
    'quotient': 'aec06198-49de-47d8-b09a-8c835a0b6bbc',
    'sommes': 'f92ee100-8145-475e-8df6-e7603fb23094',
    'Relatifs : calculs': 'd56d6f94-b1b0-4924-9477-7d23bbc684ea',
    "écriture d'une expression": 'e1e716d6-61d1-4a9e-b9c4-607469463883',
    'instructions conditionnelles': '195147df-81b9-4bc6-8470-6ebc4ad72174',
    'Nombres et calculs': 'ba60d71a-751d-42f2-96ab-ef3d1780351e',
}
# Modèles existants retenus (prod, publiés, 2026-12-18)
EX = {
    '4bee24f9': ('4bee24f9-60bc-47f3-aab9-e8904c8772bf', "Déterminer le signe d'un produit"),
    'ace89247': ('ace89247-0194-4049-b365-76c3a644069b', "Déterminer le signe d'un facteur"),
    '74a31e06': ('74a31e06-3cb6-4360-823b-299e7cb55e03', "Déterminer le signe d'un produit"),
    'aa8d6e3b': ('aa8d6e3b-256f-4b8e-b7eb-9493dbf7f193', "Déterminer le signe d'un produit"),
    '2da974f7': ('2da974f7-133c-4ad3-9053-dc18a48e4afd', 'Calculer un produit'),
    '4d13f5d6': ('4d13f5d6-8350-4c34-96de-a5e31fb9759b', "Déterminer le signe d'un quotient"),
    '4b07cd65': ('4b07cd65-5d06-4fd4-ac56-d2388f4a66fe', 'Déterminer le signe dans un quotient'),
    '995bd551': ('995bd551-58e8-4295-bd06-f2d377784a64', 'Diviser'),
    '92be516e': ('92be516e-abb8-44a7-b628-f0db0fd3ce65', 'Somme de deux opposés'),
    '6c9c9649': ('6c9c9649-5334-4f78-b3a4-3330424e14e5', 'Représenter une condition'),
    'c3db6174': ('c3db6174-0271-44cd-bb99-8dfd4b802824', 'Écrire une condition'),
    '25c02016': ('25c02016-377f-434a-9b05-c6539c902c96', "Nommer un enchaînement d'opérations"),
    '78feafed': ('78feafed-650f-44e0-a2c3-1e677809722b', 'Traduire une phrase en expression mathématique'),
    '32469cec': ('32469cec-a95f-4a47-9672-870707027eba', 'Calculer une somme'),
    '1d41e370': ('1d41e370-b662-4c43-89c5-519495d8fd2b', 'Soustraire (cas général)'),
    '8c7942e4': ('8c7942e4-b81a-4049-9e78-7e2f14d5b055', "Simplifier l'écriture"),
    'b92b4b51': ('b92b4b51-5ad2-45d9-bd32-a83547f7cc6c', 'Additionner plusieurs nombres relatifs'),
    '8e571049': ('8e571049-5485-4812-bdbd-3ae0b2b0942b', 'Enchaîner des opérations'),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/4e-series-relatifs/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert 'id' in d, f
    neufs[os.path.basename(f).split('-')[1]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 14, sorted(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def items_existants(m):
    return [item(*EX[e[0]], e[1], e[2] if len(e) > 2 else None) for e in m]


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

doc = {'modeleDeChapitre': {'titre': 'Prévoir le signe : multiplier et diviser les relatifs',
                            'id': 'd309350c-7716-4447-9b15-158a947ef82e'},
       'grade': '4', 'niveauxAcceptes': [], 'niveauxPreparation': ['5'],
       'series': series}
out = W + '/scripts/series/chapitres/4-relatifs.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
