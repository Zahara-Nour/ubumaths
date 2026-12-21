"""Fichier des 17 séries (+ 1 de Préparation) de « Comparer des séries : moyenne, médiane, étendue » (4e),
d'après la composition validée (2026-12-21) et la phase 0 du lot des 15 modèles neufs.

Usage : python3 docs/wip/questions/series-4e-statistiques-fichier.py <worktree> [<dossier des neufs>] [<sortie>]
  - composition : series-4e-statistiques-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-21), ci-dessous ;
  - modèles neufs : scripts/questions/4-series-statistiques/ (id écrit par create-questions), ou un autre
    dossier (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/4-statistiques.json (ou, avec un 3e argument, ce chemin).
"""

import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-4e-statistiques-composition')
S = COMPO.S

W = sys.argv[1]
COURT = '4e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-21)
NOEUDS = {
    'moyenne': '7855ef87-35da-4b40-b1dc-6df8bdf88589',
    'médiane': '97ed51ec-1f15-4458-b21a-03862c032ec5',
    'étendue': 'ea03e599-1f39-4172-a5b7-1a78e670b4a8',
    'Indicateurs': '54b0242b-0477-4443-a9d4-f7b09a9ddbae',
}
# Modèles existants retenus (prod, publiés, 2026-12-21 ; titres exacts)
EX = {
    'c2497d96': ('c2497d96-498e-463a-82a0-611705a6e249', 'Moyenne pondérée'),
    'e8990535': ('e8990535-33cf-43c2-ae54-c72a94136afb', 'Interpréter la médiane'),
    'b2908d52': ('b2908d52-9b12-478e-a0d9-acebce7b013f', 'Déterminer la médiane'),
    '4604b429': ('4604b429-1559-4406-800a-4d73340c8b8a', 'Calculer une étendue'),
    'e4d9eb0f': ('e4d9eb0f-a896-45f4-af15-12a737b2da5a', 'Interpréter une étendue'),
    '5c092e43': ('5c092e43-3bb3-4f5d-8eaf-5f9da9a70039', 'Formules du tableur'),
    '410c104b': ('410c104b-81cd-4a6b-8796-01a303d88f54', 'Ajouter une valeur extrême'),
    '3afa8d97': ('3afa8d97-c45c-49af-b1f2-6a42dc9d93e2', 'Comparer deux séries'),
    '10559df3': ('10559df3-81ca-4497-87ee-a242b76cd8fc', 'Deux séries : même moyenne, même médiane ?'),
    '7bb351d0': ('7bb351d0-be4f-4b90-a70c-471560537518', 'Problèmes avec les indicateurs'),
    'c73289f0': ('c73289f0-0dbc-44d4-b66b-f88afb4960d4', 'Calculer une moyenne'),
    '087c7c9c': ('087c7c9c-e359-4f9a-8ef8-7cf7b29c1730', 'Calculer une moyenne non entière'),
    '8190200a': ('8190200a-4e24-41b2-b53d-e317a1fb1d7e', 'Interpréter une moyenne'),
    '21ebfb57': ('21ebfb57-d44b-4be7-878e-d159fefda924', 'Calculer une fréquence'),
}

NEUFS = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/4-series-statistiques'
neufs = {}
for f in sorted(glob.glob(NEUFS + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert 'id' in d, f
    neufs[os.path.basename(f).split('-')[1]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 15, sorted(neufs)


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

doc = {'modeleDeChapitre': {'titre': 'Comparer des séries : moyenne, médiane, étendue',
                            'id': '8aac489a-92a8-40c4-a6b0-0e21cc0d9b6f'},
       'grade': '4', 'niveauxPreparation': ['5'],
       'series': series}
out = sys.argv[3] if len(sys.argv) > 3 else W + '/scripts/series/chapitres/4-statistiques.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
