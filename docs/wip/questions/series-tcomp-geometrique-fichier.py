"""Fichier des 13 séries de « Prévoir l'attente du premier succès : la loi géométrique » (Tle comp.),
d'après la composition validée (2026-12-14) et la phase 0 du lot des 10 modèles neufs (W1 à W10).

Usage : python3 docs/wip/questions/series-tcomp-geometrique-fichier.py <worktree>
  - composition : series-tcomp-geometrique-composition.py (id courts, quantités, variations retenues) ;
  - modèles existants : ids, titres et nombre de variations lus en prod (MCP, lecture seule, 2026-12-14), ci-dessous ;
  - modèles neufs : scripts/questions/tcomp-series-geometrique/ (id écrit par create-questions).
Écrit scripts/series/chapitres/T_COMP-geometrique.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-tcomp-geometrique-composition')

W = sys.argv[1]
COURT = 'Term Comp'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Démonstrations': ('proofs', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-14) : Probabilités > Autres lois > …
NOEUDS = {
    'Autres lois': '5c6cb025-fb7c-458b-ab90-06ae6f329e11',
    'loi géométrique': 'ee1b508c-10fc-4bc1-aac3-ca62f9bdd855',
    'absence de mémoire': 'e50f72be-53ba-4964-b05e-97e7bcb41f4b',
}
# Modèles existants retenus (prod, tous publiés, 2026-12-14) : id8 -> (id, titre, nombre de variations)
EX = {
    '13e2d419': ('13e2d419-770b-4e97-a2f8-972d467cf2fc', 'Loi géométrique : P(X = k), P(X ⩽ k), P(X > k)', 3),
    '162adccd': ('162adccd-5ef0-437d-aca9-68581f178dfd', "Le diagramme en bâtons d'une loi géométrique", 4),
    '30b597c3': ('30b597c3-a350-4027-8c6f-b6678ab0868f', 'Loi binomiale ou non : identifier la loi', 2),
    '526ea067': ('526ea067-42c0-4eae-82a6-678a503374ca', 'Cours : définition de la probabilité conditionnelle', 3),
    '592249c4': ('592249c4-79c8-46aa-8d72-f69815a73e34', 'Cours : la loi géométrique, rang du premier succès', 4),
    '6ed30b1a': ('6ed30b1a-27f7-4c1e-8f14-4734d9dde1fc', "L'expression de P(X = k) pour une loi géométrique", 4),
    '76b4061b': ('76b4061b-1b1a-4513-9aeb-c991ca3d5334', 'Loi géométrique : nombre moyen de tentatives', 1),
    '7d3632bb': ('7d3632bb-f590-446f-8a4e-26e1e5fdcdbf', 'Loi géométrique : absence de mémoire', 1),
    '85f4e5b0': ('85f4e5b0-8be9-4e1a-a10e-4f8dd49e27c0', 'Cours : vrai ou faux sur la probabilité conditionnelle', 4),
    '92efdd46': ('92efdd46-a36b-4f98-bf7b-67f3820c5e1f', 'Programmer en Python une expérience aléatoire', 3),
    'ad1e88e2': ('ad1e88e2-3ccb-4f7b-9845-46a7009e0f14', 'Cours : formule du produit', 4),
    'b535b8fd': ('b535b8fd-1ae5-414d-b20d-964936a307f2', 'Succession de plusieurs épreuves indépendantes', 3),
    'c8e91340': ('c8e91340-5779-444a-9b16-4f795e9f46d0', 'Cours : la loi géométrique est sans mémoire', 4),
    'd3b10d41': ('d3b10d41-5fa7-4b2c-8856-9bb34b4cb24e', 'Démontrer que la loi géométrique est sans mémoire', 6),
    'd5780995': ('d5780995-4cd1-49f9-af54-45edca0a27b8', 'Deux épreuves indépendantes : « au moins une fois »', 2),
    'd8c9cb60': ('d8c9cb60-e9c5-4f38-a8d9-b5c2b83de908', "Probabilités d'une répétition (n ⩽ 4)", 3),
    'ea8d7ae6': ('ea8d7ae6-6740-4abf-b488-cc55f8296add', 'Loi géométrique : identifier la loi', 1),
    'f2ed0ea0': ('f2ed0ea0-e285-49fc-93df-9e388cc36eb0', 'Répéter une épreuve de Bernoulli', 2),
    'fea56448': ('fea56448-9589-40c5-8953-1e70b5ac229d', "Utiliser l'espérance d'une loi dans un problème", 5),
}
# Quantité de chaque neuf dans sa série (notes de la composition, phase 0) ; 1 dans le bilan
QUANTITE_NEUF = {'W1': 1, 'W2': 1, 'W3': 5, 'W4': 2, 'W5': 4, 'W6': 3, 'W7': 3, 'W8': 3, 'W9': 3, 'W10': 2}
# Total par série annoncé à la composition (dans l'ordre de S), puis la Préparation
TOTAUX = [6, 7, 9, 4, 6, 5, 5, 6, 4, 3, 4, 18, 9]

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/tcomp-series-geometrique/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[os.path.basename(f).split('-')[0]] = (d['id'], d['title'],
                                                bool(d.get('options', {}).get('courseCard')), len(d['variations']))
assert sorted(neufs) == sorted(QUANTITE_NEUF), sorted(neufs)
assert all(n[0] for n in neufs.values())


def item(ident, titre, q, nv, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        assert all(0 <= v < nv for v in variations), (titre, variations)
        it['variations'] = variations
    else:
        assert q <= nv, (titre, q, nv)
    return it


def existant(m):
    ident, titre, nv = EX[m[0]]
    return item(ident, titre, m[1], nv, m[2] if len(m) > 2 else None)


def neuf(cle, bilan):
    ident, titre, carte, nv = neufs[cle]
    assert not (bilan and carte), cle
    return item(ident, titre, 1 if bilan else QUANTITE_NEUF[cle], nv)


series = []
places = set()
for s in COMPO.S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    bilan = t == 'Bilan'
    items = [existant(m) for m in s['m']] + [neuf(c, bilan) for c in s['ecrire']]
    if not bilan:
        places.update(s['ecrire'])
    titre = f'{COURT} · {p} · {t}' if bilan else f'{COURT} · {g} · {t}'
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})
for prep in COMPO.PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

assert places == set(neufs), set(neufs) - places
titres = [s['title'] for s in series]
assert len(set(titres)) == len(titres), titres
assert len(series) == 13, len(series)
totaux = [sum(i['quantity'] for i in s['items']) for s in series]
assert totaux == TOTAUX, totaux

doc = {'modeleDeChapitre': {'titre': "Prévoir l'attente du premier succès : la loi géométrique",
                            'id': 'd9e62784-857e-4fb6-b455-2aed529e2000'},
       'grade': 'T_COMP', 'niveauxAcceptes': COMPO.NIVEAUX_ACCEPTES, 'niveauxPreparation': ['2', '1_SPE'],
       'series': series}
out = W + '/scripts/series/chapitres/T_COMP-geometrique.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(totaux), 'questions ->', out)
