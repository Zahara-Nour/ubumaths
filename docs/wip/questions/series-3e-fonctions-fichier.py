"""Fichier des 11 séries (+ 2 de Préparation) de « Décrire une dépendance : la notion de fonction »
(3e), d'après la composition validée (2026-12-13) et la phase 0 du lot des 11 modèles neufs.

Usage : python3 docs/wip/questions/series-3e-fonctions-fichier.py <worktree>
  - composition : series-3e-fonctions-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/3-series-fonctions/ (id écrit par create-questions).
Pas de « Pour aller plus loin » (prolongement du BO renvoyé aux fonctions linéaires, chapitre 7).
Écrit scripts/series/chapitres/3-fonctions.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-3e-fonctions-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '3e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13)
NOEUDS = {
    'Généralités sur les fonctions': 'acb6a17e-fce8-4647-86bc-972dfdad0c8f',
    'images et antécédents': '233d6b1b-cfd9-4fd6-9655-209506598322',
    'blocs personnalisés': '262c14e2-07ed-4a8f-bf2d-f565351f07cf',
}
# Modèles existants retenus (prod, publiés, 2026-12-13)
EX = {
    '0a470416': ('0a470416-e296-4f2b-b11d-dee7150ebc7a', 'Bloc personnalisé'),
    '4aaa75c0': ('4aaa75c0-835b-43c4-bd19-19b03fba0fcd',
                 'Calculer des images puis placer les points de la courbe'),
    '6897aa8b': ('6897aa8b-6685-4a6a-95ff-25c155e1578d', 'Traduire f(a) = b avec image et antécédent'),
    '6ad254b4': ('6ad254b4-69c3-49db-9541-fa921964cefc', 'Formule, tableau de valeurs, courbe'),
    '6f3c6c5f': ('6f3c6c5f-97ed-4a95-9c86-8410543a7216', 'Lire un graphique cartésien'),
    '7c7b7593': ('7c7b7593-a9c3-409f-bb1d-eaa9d6dacd84',
                 'Calculer une image ou un antécédent avec une formule'),
    '87e396e4': ('87e396e4-dd51-43a5-b209-2ba406005ff6', 'Lire un tableau de valeurs'),
    'bd2aa548': ('bd2aa548-31ca-4cbc-9ae0-b38f93dbcedb', 'Remonter un programme de calcul'),
    'cb545bd7': ('cb545bd7-befe-4bec-94f2-1fe37328b73b', 'Produire une formule'),
    'd820232a': ('d820232a-62a0-422f-9c08-33b279258af1', 'Image et antécédent'),
    'e678f1d0': ('e678f1d0-9b29-4829-a3fa-96420eb9cff2', 'Formule, tableau et graphique'),
    'edcc194a': ('edcc194a-bf2a-45ea-a20f-dd1d06713cdc', 'Appliquer un programme de calcul'),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1) et leur quantité (phase 0)
NEUFS_PAR_SERIE = {
    1: [('C1', 1), ('C2', 2)],
    2: [('M1', 2), ('M2', 1)],
    4: [('M3', 1)],
    6: [('C3', 1), ('C4', 2)],
    7: [('M4', 2)],
    9: [('P1', 1), ('P2', 1)],
    11: [('G1', 2)],
}
# Bilan : chaque neuf évaluable de la partie une fois (jamais une carte, jamais un algorithme)
NEUFS_PAR_BILAN = {10: ['C2', 'M1', 'M2', 'M3', 'C4', 'M4', 'P1', 'P2']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/3-series-fonctions/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    assert 'id' in d, f
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 11, len(neufs)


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

doc = {'modeleDeChapitre': {'titre': 'Décrire une dépendance : la notion de fonction',
                            'id': 'c6382096-af98-4b72-8ddb-8f1befe9dd31'},
       'grade': '3', 'niveauxAcceptes': ['4', '5'], 'niveauxPreparation': ['4', '5'],
       'series': series}
out = W + '/scripts/series/chapitres/3-fonctions.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
