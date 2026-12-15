"""Fichier des 11 séries (+ 2 de Préparation) de « Relier angles et longueurs : la trigonométrie » (3e),
d'après la composition validée (2026-12-15) et la phase 0 du lot des 13 modèles neufs.

Usage : python3 docs/wip/questions/series-3e-trigonometrie-fichier.py <worktree> [<dossier des neufs>]
  - composition : series-3e-trigonometrie-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-15), ci-dessous ;
  - modèles neufs : scripts/questions/3-series-trigonometrie/ (id écrit par create-questions), ou le
    dossier donné (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/3-trigonometrie.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-3e-trigonometrie-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
DOSSIER_NEUFS = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/3-series-trigonometrie'
COURT = '3e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-15)
NOEUDS = {
    'Trigonométrie du triangle rectangle': '8809d4ee-ab67-4036-b312-868a4e848110',
    'calcul de longueurs': 'cb12c9a6-fd51-42ef-92ac-12c5e41d8e94',
    'calcul d\'angles': '27425ad9-ea54-4b6d-89aa-fb79616e8dda',
}
# Modèles existants retenus (prod, publiés, 2026-12-15)
EX = {
    '1e018c93': ('1e018c93-0969-475d-a7b4-f2d4b0e8b5a2', 'Quel calcul donne la longueur ? (trigonométrie)'),
    '22d947f4': ('22d947f4-1093-44d1-8d58-96a976520fb7', 'Calculer une longueur avec Pythagore'),
    '2fd12448': ('2fd12448-b61c-4345-86f1-3df7a8222464', 'Problèmes concrets de trigonométrie'),
    '4484919e': ('4484919e-9328-4b84-9a3b-5b6ecede23ae', 'Résoudre une équation trigonométrique'),
    '44a3062b': ('44a3062b-4e55-44e8-b40d-ac7218b58cb7', 'Calculer une quatrième proportionnelle'),
    '4e98c2d6': ('4e98c2d6-fa1b-4458-861c-2cd64d97f52e', "La somme des angles d'un triangle"),
    '57c73be1': ('57c73be1-c98c-45a0-8828-94987041ab60', 'Calculer une longueur ou un angle (trigonométrie)'),
    'dbd5debf': ('dbd5debf-38d2-48f3-ae13-05701f5b09fc', "Écrire cos, sin ou tan d'un angle"),
    'e75cb1a3': ('e75cb1a3-56f6-4498-b6bf-06e852b3252d', 'Arrondir un nombre décimal'),
    'ed662be1': ('ed662be1-4a51-4453-93d8-377df181d52d', 'Deux triangles rectangles accolés : tous les angles'),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1) et leur quantité (phase 0).
# Cartes en tête de leur série de Cours ; en Cours et Méthodes, les neufs d'abord ; en Problèmes, après
# les publiés.
NEUFS_PAR_SERIE = {
    1: [('C1', 1), ('C2', 2), ('C3', 2)],
    2: [('M1', 1), ('M2', 2)],
    4: [('M3', 2), ('M4', 1)],
    6: [('P1', 2)],
    7: [('C4', 1), ('C5', 2)],
    8: [('M5', 1), ('M6', 1)],
    10: [('P2', 2)],
}
# Bilan : chaque neuf évaluable retenu par la composition, une fois (jamais une carte)
NEUFS_PAR_BILAN = {11: [x[0] for x in S[10]['ecrire']]}

neufs = {}
for f in sorted(glob.glob(DOSSIER_NEUFS + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert 'id' in d, f
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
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

doc = {'modeleDeChapitre': {'titre': 'Relier angles et longueurs : la trigonométrie',
                            'id': '79ca9a2d-f16c-4677-926a-4f0f1ef474fd'},
       'grade': '3', 'niveauxAcceptes': [], 'niveauxPreparation': ['4', '6'],
       'series': series}
out = W + '/scripts/series/chapitres/3-trigonometrie.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
