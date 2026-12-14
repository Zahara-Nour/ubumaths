"""Fichier des 18 séries (+ 1 de Préparation) de « Passer d'une quantité à l'autre : la proportionnalité » (6e),
d'après la composition validée (2026-12-14) et la phase 0 du lot des 18 modèles neufs.

Usage : python3 docs/wip/questions/series-6e-proportionnalite-fichier.py <worktree>
  - composition : series-6e-proportionnalite-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-14), ci-dessous ;
  - modèles neufs : scripts/questions/6e-series-proportionnalite/ (id écrit par create-questions).
Écrit scripts/series/chapitres/6-proportionnalite.json.
"""
import glob
import json
import os
import re
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-6e-proportionnalite-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '6e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-14)
NOEUDS = {'caractérisation': '026bc8f6-abd3-42fb-87e8-43eac50c6ca4',
          'triple et tiers': '0b3a8645-fb75-4635-9864-68c6b38cd859',
          'Situations de proportionnalité': '4c009853-c441-4457-9496-e7c20b5b45b7',
          "Échelle d'une carte": '059b0190-891b-41a0-9c73-ed91bd94b48e'}
# Tous les groupes de la composition sont nommés
TITRE_GROUPE = {}
# Modèles existants retenus (prod, publiés, 2026-12-14)
EX = {
    '057a1424': ('057a1424-a50a-41d2-9164-a67e721d3f40', "Résoudre un problème par la linéarité additive"),
    '06df72fd': ('06df72fd-21ad-4c0e-9f3b-13dcfa03a015', "Reconnaître des situations de proportionnalité"),
    '1dd68bdd': ('1dd68bdd-2c62-4dd5-8908-b82b6a013a7d', "Résoudre un problème de proportionnalité"),
    '33d2cad7': ('33d2cad7-dbc4-43e5-80df-a95fd7bd6e48', "Compléter un tableau de proportionnalité"),
    '376e7768': ('376e7768-db5f-4631-9824-2769b6dec423', "Reconnaître les grandeurs d'une situation"),
    '3838457d': ('3838457d-87ce-4b1e-a19e-a59ad2cd0c98', "Représenter une situation de proportionnalité par un tableau"),
    '3cfccd63': ('3cfccd63-1627-4ba5-9243-033aabb651a0', "Résoudre un problème par le retour à l'unité"),
    '496ac62e': ('496ac62e-9ff1-44e5-b85d-0a16752cfcda', "Reconnaître si un tableau est un tableau de proportionnalité"),
    '4b080eed': ('4b080eed-cd49-4e7a-a017-532153d25e66', "Calculer une quatrième proportionnelle"),
    '52bf3fb9': ('52bf3fb9-a815-4a94-9425-f524278fbbc1', "Calculer la longueur réelle"),
    '5343077e': ('5343077e-3b0a-4bbe-980a-e584b216d45e', "Problèmes de proportionnalité (linéarité)"),
    '5600e665': ('5600e665-fd64-41e6-94d9-a51f638d2fd1', "Peut-on le calculer ?"),
    '5e4e5e9d': ('5e4e5e9d-68df-43b4-ac6f-08c4ffd37325', "Calculer la longueur sur une carte"),
    '7981dab0': ('7981dab0-c1f9-4e87-961f-91be61e698dc', "Repérer double, moitié, quadruple, quart et tiers"),
    '833b120a': ('833b120a-b1a7-456f-b8cd-c194865deed3', "Proportionnel ou pas ?"),
    '90d6612d': ('90d6612d-948c-4dcc-8867-2928c18596a1', "Est-ce une situation de proportionnalité ?"),
    'c26597b4': ('c26597b4-c2c6-463c-a5ca-b18cae5e1662', "Reconnaître la proportionnalité par son effet"),
    'd960edfb': ('d960edfb-120f-44ba-a118-cfbcd629caf3', "Comprendre « prix au kilo » et « par minute »"),
    'e0ccaf84': ('e0ccaf84-14b4-4422-8dc0-f5da48c87c42', "Résoudre un petit exercice de proportionnalité"),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/6e-series-proportionnalite/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[0]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 18, len(neufs)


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
    for cle in s.get('neufs', []):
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

doc = {'modeleDeChapitre': {'titre': "Passer d'une quantité à l'autre : la proportionnalité",
                            'id': '11034122-b23d-4abd-b109-c49c6d21d34d'},
       'grade': '6', 'niveauxAcceptes': [], 'niveauxPreparation': ['CM1', 'CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/6-proportionnalite.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
