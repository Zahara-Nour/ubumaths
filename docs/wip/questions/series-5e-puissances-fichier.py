"""Fichier des 13 séries (+ 1 de Préparation) de « Écrire un produit répété : carrés et cubes » (5e), d'après la
composition validée (2026-12-20) et le lot des 17 modèles neufs.

Usage : python3 docs/wip/questions/series-5e-puissances-fichier.py <worktree> [<dossier du lot>]
  - composition : series-5e-puissances-composition.py (id courts, quantités, neufs par clé C1…P4) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-20), ci-dessous ;
  - modèles neufs : scripts/questions/5e-series-puissances/ (id écrit par create-questions), ou le dossier
    donné (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/5-puissances.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-5e-puissances-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/5e-series-puissances'
COURT = '5e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-20) : le rangement de chaque groupe, et le nœud commun du bilan de la partie 1.
NOEUDS = {'définition': '9ab3a0d8-7a2c-4a7a-973f-92c9a6a757ab',
          'carrés': 'bb441284-1276-4b20-8558-08bff4e0f30e',
          'Puissances : calculs': '0440f40d-9150-4dc7-915d-a473affcbcae',
          'Nombres et calculs': 'ba60d71a-751d-42f2-96ab-ef3d1780351e'}
# Modèles existants retenus (prod, publiés, 2026-12-20) : id8 → (id, titre)
EX = {
    '1cc0d48a': ('1cc0d48a-c1f1-4f73-963c-bce809516519', "Cours : l'aire du carré et du rectangle"),
    '3fe98dd9': ('3fe98dd9-7545-4287-8301-7d87e8c1976f', 'Traduire une puissance en produit'),
    '50a9d91c': ('50a9d91c-9647-4b98-bec1-5a7b939e3180', 'Tables de multiplication'),
    '5edc1514': ('5edc1514-51d0-4905-8982-2205086e9ae8', 'Trouver un nombre positif de carré donné'),
    '6243c462': ('6243c462-ef78-41c1-8f24-b5545d06fda3', "Aire d'un carré"),
    '650dcfc6': ('650dcfc6-19f5-40a5-a9a1-13d3e657d60f', "Volume d'un assemblage de cubes"),
    '7b08589b': ('7b08589b-c870-4632-9f36-50d6c441b15b', 'Le cube de 10'),
    '7caa084f': ('7caa084f-655c-49ce-8658-1e253efbbeda', 'Décomposer un entier en produit'),
    '819df2a9': ('819df2a9-5dd9-40c5-9525-c68e626c04b6', 'Calculer un produit'),
    '9d9b2301': ('9d9b2301-700d-4613-bba3-5c62017fb193', 'Calculer avec des carrés et des cubes'),
    'be35cd63': ('be35cd63-cbd3-4a8e-9171-77c5b2b8f3c6', 'Connaître les carrés'),
    'd9f2003b': ('d9f2003b-d028-4bcb-b5ab-2fe93933c5b4', 'Traduire un produit en puissance'),
    'dfe8ca79': ('dfe8ca79-452b-4e6f-a235-ce2166441c60', 'Lire une puissance'),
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
        if q > len(variations):
            print(f'  ⚠ {titre} : {q} questions sur {len(variations)} variation(s) retenue(s)')
        it['variations'] = variations
    return it


def existant(m):
    id8, q, *v = m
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

# Tous les neufs placés ; chaque série sans doublon de modèle ; aucun titre en double
places = {cle for s in S for cle, _, _ in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
titres = [s['title'] for s in series]
assert len(titres) == len(set(titres))

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Écrire un produit répété : carrés et cubes',
                            'id': '6d31ea5a-b58e-4d68-8347-31c41253108a'},
       'grade': '5', 'niveauxAcceptes': ['4'], 'niveauxPreparation': ['6', 'CM2', 'CM1'],
       'series': series}
out = W + '/scripts/series/chapitres/5-puissances.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
