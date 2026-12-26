"""Fichier des 15 séries (+ 1 de Préparation) de « Mesurer une ouverture : les angles » (6e),
d'après la composition validée (2026-12-14) et la phase 0 du lot des 14 modèles neufs.

Usage : python3 docs/wip/questions/series-6e-angles-fichier.py <worktree>
  - composition : series-6e-angles-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-14), ci-dessous ;
  - modèles neufs : scripts/questions/6e-series-angles/ (id écrit par create-questions).
Écrit scripts/series/chapitres/6-angles.json.
"""
import glob
import json
import os
import re
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-6e-angles-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '6e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-14)
NOEUDS = {'Angles': '97a91bc8-2594-4024-bd7c-6eccc491e92e',
          'mesure en degrés': '8bbc723f-36b2-4942-8df2-4b7c4f2e0862',
          'construction': 'af1a8e34-bf80-4889-932f-76b85d254012',
          'médiatrice et bissectrice': '4f60ebf4-e50e-4488-97fd-e3f050cf3f40',
          'Préalgorithmique': '3854295b-677f-44bc-9eb2-9b5c717c81c8'}
# Tous les groupes de la composition sont nommés
TITRE_GROUPE = {}
# Modèles existants retenus (prod, publiés, 2026-12-14)
EX = {
    '03bf0d26': ('03bf0d26-9b40-4908-827e-b679a6eebfaf', "Construire la bissectrice d'un angle"),
    '2291c83c': ('2291c83c-8082-49cd-aafb-ef9b154f96cd', 'Construire un angle de mesure donnée'),
    '3be08965': ('3be08965-fb6c-4e2a-8878-f06dd04a54d3', 'Mesurer un angle au rapporteur'),
    '47ec40d1': ('47ec40d1-eada-40e2-8c00-5f85fe37b667', 'Calculer un angle sur une figure simple'),
    '4c1ce174': ('4c1ce174-15a0-4613-9df1-d4674350459e', 'Noter un angle'),
    '6ff9a5e2': ('6ff9a5e2-011d-494a-92b5-3f2e9c6fcc4e', "Les noms d'un même angle"),
    '87623856': ('87623856-4845-4fc7-8ce6-b9549be51bfb', 'Estimer un angle sans rapporteur'),
    '8da9f669': ('8da9f669-17bd-46a5-a28a-098c13381fc8', "Sommet, côtés et nature d'un angle"),
    '94d75415': ('94d75415-2ff0-4d5d-8fdc-e80929b43198', 'Programmer un chemin sur quadrillage'),
    '97f2374b': ('97f2374b-6491-4d5d-b07e-be6e2640427d', 'Comparer des angles'),
    'a741e3dd': ('a741e3dd-351f-428c-a48e-4145dd3dada0', "L'angle droit mesure 90°"),
    'c8741112': ('c8741112-74d0-47e5-8131-e31eec8cf93f', 'Le vocabulaire des angles'),
    'e60b68f8': ('e60b68f8-4e58-452f-a92f-d17382d8043f', "Définition de la bissectrice d'un angle"),
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte), composition validée
NEUFS_PAR_BILAN = {11: ['C3', 'M1', 'M2', 'C5', 'M3', 'M4', 'M5'], 15: ['C7', 'M6', 'M7']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/6e-series-angles/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[0]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 14, len(neufs)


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
    if type_ == 'review':
        titre = f'{COURT} · {p} · {t}'
    else:
        g = g or TITRE_GROUPE[r]
        titre = f'{COURT} · {g} · {t}'
    items = [existant(m) for m in s['m']]
    # Neufs de la série : clé et quantité (« ×N » de la composition ; une carte ×1)
    for ligne in s['ecrire']:
        cle = ligne.split('.')[0]
        q = re.search(r'×(\d)', ligne)
        ident, nom, carte = neufs[cle]
        assert carte == (q is None), cle
        items.append(item(ident, nom, int(q.group(1)) if q else 1))
    for cle in NEUFS_PAR_BILAN.get(num, []):
        ident, nom, carte = neufs[cle]
        assert not carte, cle
        items.append(item(ident, nom, 1))
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle ; tous les existants connus
places = {l.split('.')[0] for s in S for l in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']

for prep in PREPARATION:
    items = [existant(m) for m in prep['m']]
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': items})

doc = {'modeleDeChapitre': {'titre': 'Mesurer une ouverture : les angles',
                            'id': '8a3f30d6-80d2-4111-a4b1-65d44c485150'},
       'grade': '6', 'niveauxAcceptes': [], 'niveauxPreparation': ['CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/6-angles.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
