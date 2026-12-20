"""Fichier des 27 séries (+ 1 de Préparation) de « Reconnaître un quadrilatère : les parallélogrammes » (5e), d'après la
composition validée (2026-12-20) et le lot des 26 modèles neufs.

Usage : python3 docs/wip/questions/series-5e-parallelogrammes-fichier.py <worktree> [<dossier du lot>]
  - composition : series-5e-parallelogrammes-composition.py (id courts, quantités, neufs par clé C1…P4) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-20), ci-dessous ;
  - modèles neufs : scripts/questions/5e-series-parallelogrammes/ (id écrit par create-questions), ou le dossier
    donné (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/5-parallelogrammes.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-5e-parallelogrammes-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/5e-series-parallelogrammes'
COURT = '5e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-20) : le rangement de chaque groupe, et des bilans (un seul nœud par partie).
NOEUDS = {'parallélogrammes': '8e601d16-b887-4181-8ba4-0d2a171f17af',
          'parallélogramme': '2e16dd97-faa3-4f3d-9bd5-e6a5ebcadd90',
          'Aires': '8f71054a-d8a4-429f-8829-b6eead9c6cd8',
          'unités et conversions': '918e4a82-0b8a-41f4-887d-c992a31f0c38'}
# Modèles existants retenus (prod, publiés, 2026-12-20) : id8 → (id, titre)
EX = {
    '1cc0d48a': ('1cc0d48a-c1f1-4f73-963c-bce809516519', "Cours : l'aire du carré et du rectangle"),
    '1de71a20': ('1de71a20-4bd4-4cb2-a0d3-369bef2e2afd', "Trouver la hauteur d'un parallélogramme."),
    '20907b18': ('20907b18-072c-417e-8a4b-7b863104cedc', 'Côtés parallèles, côtés égaux : les figures usuelles'),
    '273dce6f': ('273dce6f-950b-4379-a7e9-7cd9c937e362', 'Nommer une figure par sa définition'),
    '2db887a1': ('2db887a1-c907-4617-9ff5-8d1f441f2640', "Cours : vrai ou faux sur les conversions d'aire"),
    '57720668': ('57720668-5451-43ed-b965-cbe225a1b257', 'Les relations entre m², dm² et cm²'),
    '5c13d53e': ('5c13d53e-acb3-40ac-8b63-9c07bb836c6a', 'Côtés parallèles, côtés égaux, angles droits : les figures usuelles'),
    '5fb2d24b': ('5fb2d24b-a4d7-4513-a706-1077ace12e48', "Trouver la base d'un parallélogramme."),
    '810fd3be': ('810fd3be-3d56-4638-bd8f-7e29c90deabd', "Calcul de l'aire d'un parallélogramme."),
    '8f25c7e9': ('8f25c7e9-1f67-49ad-8165-e881b62e5f1e', 'Méthode : convertir des m² en cm²'),
    '95bea43b': ('95bea43b-c956-47f0-b66b-31c93a79fde6', "Côtés opposés et diagonales d'un parallélogramme"),
    '9920615f': ('9920615f-cf91-46f6-a2ae-1daf52fd5f90', 'Définir le parallélogramme'),
    'a920904a': ('a920904a-dc76-46fe-9c32-106bfbdf48d0', 'Rectangle, losange, carré : définitions'),
    'b23f88b2': ('b23f88b2-db8a-4934-90c4-438c5a3c6bb9', 'Est-ce un parallélogramme ?'),
    'bd4bc904': ('bd4bc904-6299-4c72-9a1f-08c839bdde0a', 'Rectangle, losange, carré : propriétés'),
    'c2949f9a': ('c2949f9a-bd9d-420f-b23f-c5b901f58800', 'Cours : convertir des aires'),
    'c88deb37': ('c88deb37-e151-459f-9c05-72875f2b3647', 'Convertir des aires en sautant une unité'),
    'dc220b3b': ('dc220b3b-f555-44ba-8425-fcf24f7db10f', "Aire d'une figure composée : ajouter"),
    'e206964d': ('e206964d-c612-43df-a086-33b6180bd14b', "Aire d'une figure composée : retrancher"),
    'f628c809': ('f628c809-526e-4a24-bbb2-2f1c28a3b5fc', "Problèmes de conversions d'aires"),
    'f8606374': ('f8606374-44e4-4462-a242-95d567f53bc5', 'Méthode : convertir des aires, multiplier ou diviser'),
    'fbe65ad1': ('fbe65ad1-dd95-4cf8-a5d3-d08c2546abe3', 'Construire un parallélogramme par ses diagonales'),
    'fc22e0ae': ('fc22e0ae-99fb-472c-9c83-7667ab45e8e7', "Placer le 4e sommet d'un parallélogramme"),
    'fdd849f5': ('fdd849f5-56b8-4da5-82d8-37f819e3ceaf', "Calcul de l'aire d'un rectangle."),
}

neufs = {}
for f in sorted(glob.glob(LOT + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 26, len(neufs)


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

doc = {'modeleDeChapitre': {'titre': 'Reconnaître un quadrilatère : les parallélogrammes',
                            'id': 'deb56f6d-79a3-435c-b0ce-ba3adf1fa4af'},
       'grade': '5', 'niveauxAcceptes': ['6'], 'niveauxPreparation': ['6', 'CM2', 'CM1'],
       'series': series}
out = W + '/scripts/series/chapitres/5-parallelogrammes.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
