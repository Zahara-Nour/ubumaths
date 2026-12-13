"""Fichier des 12 séries (+ 1 de Préparation) de « Faire des parts égales : la division » (6e),
d'après la composition validée (2026-12-13) et la phase 0 du lot des 13 modèles neufs.

Usage : python3 docs/wip/questions/series-6e-division-fichier.py <worktree>
  - composition : series-6e-division-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/6e-series-division/ (id écrit par create-questions).
Écrit scripts/series/chapitres/6-division.json.
"""
import glob
import json
import os
import re
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-6e-division-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '6e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-13)
NOEUDS = {
    'division euclidienne': '52e22cd5-41f6-42fc-b5b7-024e84a89e9e',
    'division': 'c1a01819-c975-42ac-b756-2d427c826be9',
}
# Modèles existants retenus (prod, publiés, 2026-12-13)
EX = {
    '1f2d5097': ('1f2d5097-9ae3-4914-814a-5cfea9c568fe', 'Diviser par $4$'),
    '26aceb03': ('26aceb03-fb1c-4088-9bf3-f4754fc2d1aa', 'Diviser un décimal par un entier'),
    '3437286f': ('3437286f-3395-4d36-adf5-e760097305a8', "Calculer la moitié d'un nombre décimal"),
    '3c9284c5': ('3c9284c5-2277-4b95-956e-c2d287b9d077', 'Poser une division euclidienne'),
    '3f4bacc6': ('3f4bacc6-2ee4-48c7-8ea4-e5ac52af62d4', 'Problèmes de division euclidienne'),
    '4b666c28': ('4b666c28-0357-41b6-ae08-daae13ac0642', 'Poser une division euclidienne'),
    '7f0fbff0': ('7f0fbff0-88ee-41b7-962c-8ddeb3880a9d', 'Calculer un quotient'),
    '87cfa41b': ('87cfa41b-cd8c-4b53-9150-78f91dd71702', 'Problèmes de partage décimal'),
    'b3771f79': ('b3771f79-7df9-4a4a-b03b-5d8ae11ba6d1', 'Problèmes de partage avec un reste'),
    'c04b78f8': ('c04b78f8-04ab-46e9-b8c9-cc330fb84b19', "L'égalité de la division euclidienne"),
    'd6415687': ('d6415687-a82d-40dc-affd-1ef7f0ac37c1', 'Poser une division décimale : dividende décimal'),
    'dfb52584': ('dfb52584-0f74-460e-acd3-7a6c6c6007f7', 'Poser une division décimale : dividende entier'),
    'e55366fc': ('e55366fc-b2f5-4b37-9938-6a8a01938829', 'Problèmes multiplicatifs : partage exact'),
}
# Bilans (numéro de série, depuis 1) : chaque neuf évaluable de la partie une fois (jamais une carte)
NEUFS_PAR_BILAN = {6: ['C2', 'M1', 'M2', 'M3', 'M4'], 12: ['C4', 'M5', 'M6', 'M7', 'M8', 'M9']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/6e-series-division/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[0]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 13, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def existant(m):
    id8, q, *v = m
    return item(*EX[id8], q, v[0] if v else None)


series = []
for num, s in enumerate(S, 1):
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    assert (type_ == 'review') == (num in NEUFS_PAR_BILAN), num
    items = [existant(m) for m in s['m']]
    # Neufs de la série : clé et quantité (« tirés ×N » de la composition ; une carte ×1)
    for ligne in s['ecrire']:
        cle = ligne.split('.')[0]
        q = re.search(r'tirés ×(\d)', ligne)
        ident, nom, carte = neufs[cle]
        assert carte == (q is None), cle
        items.append(item(ident, nom, int(q.group(1)) if q else 1))
    for cle in NEUFS_PAR_BILAN.get(num, []):
        ident, nom, carte = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle ; CM2 hors bilans
places = {l.split('.')[0] for s in S for l in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
    if s['series_type'] == 'review':
        assert not {EX['d6415687'][0], EX['dfb52584'][0]} & set(ids), s['title']

for prep in PREPARATION:
    items = [existant(m) for m in prep['m']]
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items})

doc = {'modeleDeChapitre': {'titre': 'Faire des parts égales : la division',
                            'id': 'b4817adc-7ae3-4f6c-b9e6-04fd00c67251'},
       'grade': '6', 'niveauxAcceptes': ['CM2'], 'niveauxPreparation': ['CM1', 'CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/6-division.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
