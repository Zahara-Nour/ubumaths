"""Fichier des 10 séries (+ 2 de Préparation) de « Calculer une longueur inaccessible : le théorème de
Thalès » (3e), d'après la composition validée (2026-12-13) et la phase 0 du lot des 15 modèles neufs.

Usage : python3 docs/wip/questions/series-3e-thales-fichier.py <worktree>
  - composition : series-3e-thales-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (MCP, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/3-series-thales/ (id écrit par create-questions).
Écrit scripts/series/chapitres/3-thales.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-3e-thales-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '3e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13)
NOEUDS = {
    'calcul de longueurs': '63e3a973-dd18-43a2-b3ad-52f6ba48e62f',
    'réciproque': '216be680-7c1e-49a3-81da-b35407dab3d0',
}
# Titre d'une série sans nom de groupe : sa partie
SANS_GROUPE = {'réciproque': 'Réciproque et contraposée'}
# Modèles existants retenus (prod, publiés, 2026-12-13)
EX = {
    '034e6b74': ('034e6b74-8881-488b-b621-af56414378cb', "Écrire l'égalité de Thalès"),
    '16478dab': ('16478dab-5fbe-4300-a8ad-f1895cc81102', 'Reconnaître une configuration de Thalès'),
    '210bffdd': ('210bffdd-3584-494f-893d-2daa9ab51c34', 'Résoudre un problème avec Thalès'),
    '21c79ea0': ('21c79ea0-cb67-445b-b515-a698de63425e', 'Égalités de rapports'),
    '37c13d51': ('37c13d51-d85c-4315-846a-ae51562220e0', 'Réciproque et contraposée de Thalès'),
    '44a3062b': ('44a3062b-4e55-44e8-b40d-ac7218b58cb7', 'Calculer une quatrième proportionnelle'),
    'bdcc75c5': ('bdcc75c5-697a-44ae-824a-41ed7dd8ba81', 'Droite des milieux'),
    'f55d07b0': ('f55d07b0-9256-4cfd-817a-28b7be6bb8ea', 'Calculer une longueur avec Thalès'),
}
# Modèles neufs de chaque série (n° de la composition, à partir de 1) et leur quantité (phase 0)
NEUFS_PAR_SERIE = {
    1: [('C1', 1), ('C2', 2)],
    3: [('M1', 2), ('M2', 1), ('M3', 1), ('M4', 1)],
    5: [('P1', 2), ('P2', 2), ('P3', 2)],
    7: [('C3', 1), ('C4', 2)],
    8: [('M5', 2), ('M6', 1), ('M7', 1)],
    9: [('A1', 1)],
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte)
NEUFS_PAR_BILAN = {6: ['C2', 'M1', 'M2', 'M3', 'M4', 'P1', 'P2', 'P3'],
                   10: ['C4', 'M5', 'M6', 'M7', 'A1']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/3-series-thales/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    neufs[os.path.basename(f)[:2]] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 15, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def items_existants(m):
    out = []
    for e in m:
        id8, q = e[0], e[1]
        out.append(item(*EX[id8], q, e[2] if len(e) > 2 else None))
    return out


series = []
for num, s in enumerate(S, 1):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g or SANS_GROUPE[r]} · {t}'
    items = items_existants(s['m'])
    for cle, q in NEUFS_PAR_SERIE.get(num, []):
        ident, nom, _ = neufs[cle]
        items.append(item(ident, nom, q))
    for cle in NEUFS_PAR_BILAN.get(num, []):
        ident, nom, carte = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle
places = {c for v in NEUFS_PAR_SERIE.values() for c, _ in v}
assert places == set(neufs), set(neufs) - places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items_existants(prep['m'])})

doc = {'modeleDeChapitre': {'titre': 'Calculer une longueur inaccessible : le théorème de Thalès',
                            'id': '983853af-9be7-4f33-9a36-ed038654229c'},
       'grade': '3', 'niveauxAcceptes': ['4'], 'niveauxPreparation': ['4'],
       'series': series}
out = W + '/scripts/series/chapitres/3-thales.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
