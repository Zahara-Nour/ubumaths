"""Fichier des 12 séries (+ 1 de Préparation) de « Résumer une série : médiane et quartiles » (3e),
d'après la composition validée (2026-12-14) et la phase 0 du lot des 12 modèles neufs.

Usage : python3 docs/wip/questions/series-3e-statistiques-fichier.py <worktree>
  - composition : series-3e-statistiques-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-14), ci-dessous ;
  - modèles neufs : scripts/questions/3-series-statistiques/ (id écrit par create-questions).
Pas de « Pour aller plus loin » (aucun prolongement du BO).
Écrit scripts/series/chapitres/3-statistiques.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-3e-statistiques-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '3e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-14)
NOEUDS = {
    'fréquences cumulées': '765e86f9-ed84-4b45-b954-e0936e9077d2',
    'médiane': '97ed51ec-1f15-4458-b21a-03862c032ec5',
    'quartiles': 'afbcd648-55c3-41ed-9ecf-64da22229487',
    'boîte à moustaches': 'f2167091-16be-4aa5-8f14-d44522dcd8ab',
    'Indicateurs': '54b0242b-0477-4443-a9d4-f7b09a9ddbae',
    'Statistiques': 'e00fbb8a-3363-4fdf-9881-420651325080',
}
# Modèles existants retenus (prod, publiés, 2026-12-14)
EX = {
    '1bd7378d': ('1bd7378d-e2e3-4c28-af26-16fa904e58dd', 'Lire une boîte à moustaches'),
    '3afa8d97': ('3afa8d97-c45c-49af-b1f2-6a42dc9d93e2', 'Comparer deux séries'),
    '410c104b': ('410c104b-81cd-4a6b-8796-01a303d88f54', 'Ajouter une valeur extrême'),
    '4604b429': ('4604b429-1559-4406-800a-4d73340c8b8a', 'Calculer une étendue'),
    '5c092e43': ('5c092e43-3bb3-4f5d-8eaf-5f9da9a70039', 'Formules du tableur'),
    '6acde723': ('6acde723-b599-40ec-99b5-eb22f3c578a4', 'Effectifs cumulés croissants'),
    '96992ea8': ('96992ea8-a78f-433d-90e4-5824ed7afb45', "Médiane d'une série à effectifs"),
    '9a9026fc': ('9a9026fc-8baf-4d1f-b1ff-0d6758de63fe', 'Construire une boîte à moustaches'),
    'acaa7317': ('acaa7317-3003-4b1a-bde4-ac95bcd3016c', "Quartiles d'une série à effectifs"),
    'b2908d52': ('b2908d52-9b12-478e-a0d9-acebce7b013f', 'Déterminer la médiane'),
    'c2497d96': ('c2497d96-498e-463a-82a0-611705a6e249', 'Moyenne pondérée'),
    'e8990535': ('e8990535-33cf-43c2-ae54-c72a94136afb', 'Interpréter la médiane'),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1) et leur quantité (phase 0)
NEUFS_PAR_SERIE = {
    2: [('C1', 1), ('C2', 3)],
    3: [('M1', 2), ('M2', 2)],
    5: [('C3', 1), ('C4', 3)],
    6: [('M3', 2)],
    8: [('C5', 1), ('C6', 2)],
    9: [('M4', 1)],
    12: [('P1', 1), ('P2', 1)],
}
# Bilan : chaque neuf évaluable de la partie une fois (jamais une carte)
NEUFS_PAR_BILAN = {13: ['C2', 'M1', 'M2', 'C4', 'M3', 'C6', 'M4', 'P1', 'P2']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/3-series-statistiques/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert 'id' in d, f
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 12, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def items_existants(m):
    return [item(*EX[e[0]], e[1], e[2] if len(e) > 2 else None) for e in m]


def serie(s, neufs_serie=(), neufs_bilan=()):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g or p} · {t}'
    items = items_existants(s['m'])
    for cle, q in neufs_serie:
        ident, nom, _ = neufs[cle]
        items.append(item(ident, nom, q))
    for cle in neufs_bilan:
        ident, nom, carte = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    if g is None and type_ != 'review':
        # Sans nom de groupe, la page montre le nœud en minuscule (« blocs personnalisés ») : nom
        # du groupe donné, titre et rangement inchangés.
        g = r[0].upper() + r[1:]
    return {'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
            'group_name': g, 'part_name': p, 'form': forme, 'items': items}


series = [serie(s, NEUFS_PAR_SERIE.get(n, []), NEUFS_PAR_BILAN.get(n, [])) for n, s in enumerate(S, 1)]

# Tous les neufs placés ; chaque série sans doublon de modèle ; bilan sans algorithme
places = {c for v in NEUFS_PAR_SERIE.values() for c, _ in v}
assert places == set(neufs), set(neufs) - places
algos = {i['templateId'] for s in series if s['series_type'] == 'algorithms' for i in s['items']}
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
    if s['series_type'] == 'review':
        assert not algos & set(ids), s['title']

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items_existants(prep['m'])})

doc = {'modeleDeChapitre': {'titre': 'Résumer une série : médiane et quartiles',
                            'id': '927de39e-4f5e-49e4-b068-3fa9a315002d'},
       'grade': '3', 'niveauxAcceptes': ['4'], 'niveauxPreparation': ['4'],
       'series': series}
out = W + '/scripts/series/chapitres/3-statistiques.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
