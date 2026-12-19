"""Fichier des 12 séries (+ 1 de Préparation) de « Résoudre x² = a : racine carrée et fonction carré »
(3e), d'après la composition validée (2026-12-15) et la phase 0 du lot des 13 modèles neufs.

Usage : python3 docs/wip/questions/series-3e-racine-carree-fichier.py <worktree> [<dossier des neufs>]
  - composition : series-3e-racine-carree-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-15), ci-dessous ;
  - modèles neufs : scripts/questions/3-series-racine-carree/ (id écrit par create-questions), ou le
    dossier donné (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/3-racine-carree.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-3e-racine-carree-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
DOSSIER_NEUFS = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/3-series-racine-carree'
COURT = '3e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive'), 'Algorithmes': ('algorithms', 'typing')}
# Nœuds de l'arbre (prod, 2026-12-15)
NOEUDS = {
    'x² = a': '56e495a5-ffa7-4a4e-a950-b59d7acbfb15',
    'techniques de calcul': '3a66f13e-8bcd-4388-9eca-3a9fb794c7e1',
    'définition et courbe': '9f59bc2b-0a83-479d-b925-f17908e0cd79',
    'x² = k, x² < k': 'b43e40ab-8f4c-448e-a92a-89144d6d8577',
    'Fonction carré': 'fef2a93e-22b4-48b3-9dd4-2bd1b043e9dc',
    'boucle non bornée': '04da83a6-8fb2-4896-b4ae-834eade061c1',
}
# Modèles existants retenus (prod, publiés, 2026-12-15)
EX = {
    '207d451a': ('207d451a-7aba-4824-8bf0-8c70a33a8ad0', 'Encadrer une racine carrée'),
    '3806ee3d': ('3806ee3d-efc7-4f7d-ba23-966101aff103', 'Résoudre x² = a'),
    '4ce8eb3c': ('4ce8eb3c-e00a-4a26-adf7-d4f215b8cc3b', "Boucle « répéter jusqu'à ce que »"),
    '70449b92': ('70449b92-5917-4aa1-97db-2ae9774ce8e7', 'Problèmes avec la racine carrée'),
    '7407f328': ('7407f328-e770-49da-8bc8-38cdf6081b6d', 'La courbe de la fonction carré'),
    '8cb2cdfd': ('8cb2cdfd-d905-4e37-bff4-cceeb774fdc9', 'Résoudre x² = a graphiquement'),
    '99f5a54a': ('99f5a54a-6ff7-4d8a-abc3-5a942147e0f0', 'Trouver une racine carrée'),
    '9fa43ab4': ('9fa43ab4-12a1-49f4-8ecc-f44383c073c4', 'Une droite et un cercle'),
    'b14419e7': ('b14419e7-d24f-4e82-a564-a48723b2dd24', 'Échelle contre un mur'),
    'be35cd63': ('be35cd63-cbd3-4a8e-9171-77c5b2b8f3c6', 'Connaître les carrés'),
    'ce6c3465': ('ce6c3465-9f48-4a95-a0eb-457e54e9095b', "Carré d'une racine"),
    'd9eb247d': ('d9eb247d-70e3-49f2-b96a-1f5686cb7e66', 'Agrandir une aire'),
    'ee4e4979': ('ee4e4979-12cf-46c6-b631-ac148b1df005', "Existence d'une racine carrée"),
    'ee87b7b1': ('ee87b7b1-5c23-465d-b506-d00d18bfc96b', "Boucle « répéter jusqu'à » en blocs"),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1) et leur quantité (phase 0).
# Cartes en tête de leur série de Cours ; en Cours et Méthodes, les neufs d'abord ; en Problèmes, après
# les publiés.
NEUFS_PAR_SERIE = {
    1: [('C1', 1), ('C2', 2), ('C3', 2)],
    2: [('M1', 2), ('M2', 1)],
    4: [('M3', 2)],
    5: [('P1', 2)],
    7: [('C4', 1), ('C5', 2)],
    9: [('M4', 2)],
    10: [('A1', 1)],
    12: [('ALG1', 2), ('ALG2', 1)],
}
# Bilan : chaque neuf évaluable retenu par la composition, une fois (jamais une carte)
NEUFS_PAR_BILAN = {6: [x[0] for x in S[5]['ecrire']], 11: [x[0] for x in S[10]['ecrire']]}

neufs = {}
for f in sorted(glob.glob(DOSSIER_NEUFS + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert 'id' in d, f
    neufs[os.path.basename(f).split('-')[0]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 13, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def items_existants(m):
    return [item(*EX[x[0]], x[1], x[2] if len(x) > 2 else None) for x in m]


def serie(s, neufs_serie=(), neufs_bilan=()):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    cartes, autres = [], []
    for cle, q in neufs_serie:
        ident, nom, carte = neufs[cle]
        (cartes if carte else autres).append(item(ident, nom, q))
    if t in ('Cours', 'Méthodes'):
        items = cartes + autres + items_existants(s['m'])
    else:
        items = cartes + items_existants(s['m']) + autres
    for cle in neufs_bilan:
        ident, nom, carte = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    return {'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
            'group_name': g, 'part_name': p, 'form': forme, 'items': items}


series = [serie(s, NEUFS_PAR_SERIE.get(n, []), NEUFS_PAR_BILAN.get(n, [])) for n, s in enumerate(S, 1)]

# Tous les neufs placés ; chaque série sans doublon de modèle ; le bilan sans étapes à ranger
places = {c for v in NEUFS_PAR_SERIE.values() for c, _ in v}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items_existants(prep['m'])})

doc = {'modeleDeChapitre': {'titre': 'Résoudre x² = a : racine carrée et fonction carré',
                            'id': '4cdc72a5-0938-48ea-93f0-d570232dfb8b'},
       'grade': '3', 'niveauxAcceptes': [], 'niveauxPreparation': ['4', '5'],
       'series': series}
out = W + '/scripts/series/chapitres/3-racine-carree.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
