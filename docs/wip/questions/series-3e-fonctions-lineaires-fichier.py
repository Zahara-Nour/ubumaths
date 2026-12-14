"""Fichier des 16 séries (+ 2 de Préparation) de « Modéliser la proportionnalité : les fonctions linéaires » (3e),
d'après la composition validée (2026-12-14) et la phase 0 du lot des 14 modèles neufs.

Usage : python3 docs/wip/questions/series-3e-fonctions-lineaires-fichier.py <worktree>
  - composition : series-3e-fonctions-lineaires-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-14), ci-dessous ;
  - modèles neufs : scripts/questions/3-series-fonctions-lineaires/ (id écrit par create-questions).
Écrit scripts/series/chapitres/3-fonctions-lineaires.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-3e-fonctions-lineaires-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '3e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-14)
NOEUDS = {
    'fonction linéaire': '144df13a-2426-4590-a64f-d2d75bedf097',
    'caractérisation': '026bc8f6-abd3-42fb-87e8-43eac50c6ca4',
    'variations en pourcentage': '4eb20dcf-a706-4d5b-a639-45816d694ef2',
    'Proportionnalité': '57453fce-aabe-4909-be20-5ed46a437d0e',
}
# Modèles existants retenus (prod, publiés, 2026-12-14)
EX = {
    '0612be84': ('0612be84-01ce-42a3-aa33-2e2051502450', 'Reconnaître une fonction linéaire'),
    '19889310': ('19889310-745e-4dba-b236-38b3f813e71d', 'Proportionnalité, graphique et Thalès'),
    '24f7a007': ('24f7a007-bb6a-42a4-b1b0-de257308b375', 'Diminution'),
    '290dcf6f': ('290dcf6f-02ee-4c2b-a38f-fa4e860e601c', 'Augmentation'),
    '40a9edf0': ('40a9edf0-b946-49c6-9246-478f99060806', 'Caractériser graphiquement la proportionnalité'),
    '44a3062b': ('44a3062b-4e55-44e8-b40d-ac7218b58cb7', 'Calculer une quatrième proportionnelle'),
    '45247528': ('45247528-23f3-44cc-860e-afe643abaf2b', 'Fonction linéaire et proportionnalité'),
    '4f599434': ('4f599434-9927-4420-bf62-f8047ca65bec', 'Calculer avec des pourcentages'),
    '5465dec6': ('5465dec6-d0a8-4b09-9a81-3d3ca3cd9905', 'Cours : le tableau de proportionnalité'),
    '570a6e6b': ('570a6e6b-5a4c-448e-bbf2-0eff29c4e0ba', 'Reconnaître la proportionnalité par les quotients'),
    '73f8782c': ('73f8782c-16ff-4252-9a31-fa1fe35a3f43', 'Cours : reconnaître une situation de proportionnalité'),
    '76f5f143': ('76f5f143-14c0-4181-8e8c-525aa4f99292', 'Diminution et coefficient multiplicateur'),
    '77500c81': ('77500c81-ffb6-4404-a096-89476d219565', 'Résoudre f(x) ⩽ k sur un graphique'),
    '81dda1bd': ('81dda1bd-cd4f-4055-9427-072d8f7f513c', 'Calculer une image par une fonction linéaire'),
    'ae7a332e': ('ae7a332e-c69a-4f4a-aa32-cb38c6b1ef42', 'Déterminer le coefficient de proportionnalité'),
    'ccb51039': ('ccb51039-cf8d-4edf-8d8e-9288e8fa11e2', 'Augmentation et coefficient multiplicateur'),
    'd727be44': ('d727be44-bd71-4697-ba1e-c56167b8ac63', 'Le coefficient multiplicateur'),
    'eb04ebf7': ('eb04ebf7-8476-4c01-8e6b-25fc488a1acb', 'Résoudre f(x) = k sur un graphique'),
    'ef08a256': ('ef08a256-64ee-49d4-aad7-d87a8a9d7d02', 'Utiliser un pourcentage : réduction'),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1) et leur quantité (phase 0).
# Les cartes passent en tête de leur série de Cours.
NEUFS_PAR_SERIE = {
    1: [('C1', 1), ('C2', 4)],
    3: [('M1', 2), ('M2', 2)],
    5: [('P1', 2)],
    6: [('C3', 3)],
    7: [('M3', 2), ('M4', 2)],
    8: [('T1', 2), ('A1', 2)],
    10: [('F1', 2)],
    12: [('C4', 1), ('C5', 4)],
    13: [('M5', 3)],
}
# Bilan : chaque neuf évaluable de la partie une fois (jamais une carte)
NEUFS_PAR_BILAN = {9: ['C2', 'M1', 'M2', 'P1', 'C3', 'M3', 'M4', 'T1', 'A1'], 16: ['C5', 'M5']}
PLUS_LOIN = 'Pour aller plus loin'

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/3-series-fonctions-lineaires/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert 'id' in d, f
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 14, len(neufs)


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
    if type_ == 'review':
        titre = f'{COURT} · {p} · {t}'
    elif g == PLUS_LOIN:
        titre = f'{COURT} · {p} · {g} · {t}'
    else:
        titre = f'{COURT} · {g} · {t}'
    cartes, autres = [], []
    for cle, q in neufs_serie:
        ident, nom, carte = neufs[cle]
        (cartes if carte else autres).append(item(ident, nom, q))
    items = cartes + items_existants(s['m']) + autres
    for cle in neufs_bilan:
        ident, nom, carte = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    return {'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
            'group_name': g, 'part_name': p, 'form': forme, 'items': items}


series = [serie(s, NEUFS_PAR_SERIE.get(n, []), NEUFS_PAR_BILAN.get(n, [])) for n, s in enumerate(S, 1)]

# Tous les neufs placés ; chaque série sans doublon de modèle ; « Pour aller plus loin » hors bilan
places = {c for v in NEUFS_PAR_SERIE.values() for c, _ in v}
assert places == set(neufs), set(neufs) ^ places
plus_loin = {i['templateId'] for s in series if s['group_name'] == PLUS_LOIN for i in s['items']}
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
    if s['series_type'] == 'review':
        assert not plus_loin & set(ids), s['title']

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items_existants(prep['m'])})

doc = {'modeleDeChapitre': {'titre': 'Modéliser la proportionnalité : les fonctions linéaires',
                            'id': '71427326-b72f-4693-9f11-c5a1740d8049'},
       'grade': '3', 'niveauxAcceptes': ['4'], 'niveauxPreparation': ['4', '5', '6'],
       'series': series}
out = W + '/scripts/series/chapitres/3-fonctions-lineaires.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
