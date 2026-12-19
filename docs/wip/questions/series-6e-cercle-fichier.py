"""Fichier des 15 séries (+ 1 de Préparation) de « Tracer à distance égale : le cercle » (6e),
d'après la composition validée (2026-12-13) et la phase 0 du lot des 13 modèles neufs.

Usage : python3 docs/wip/questions/series-6e-cercle-fichier.py <worktree>
  - composition : series-6e-cercle-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (export, lecture seule, 2026-12-13), ci-dessous ;
  - modèles neufs : scripts/questions/6e-series-cercle/ (id écrit par create-questions).
Écrit scripts/series/chapitres/6-cercle.json.
"""
import glob
import json
import os
import re
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-6e-cercle-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '6e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœud de l'arbre (prod, 2026-12-13) : les 5 points du chapitre sont sous « Géométrie › Figures planes › cercle »
NOEUDS = {'cercle': '2c566c85-ae7f-42cb-90cc-9dcdcee9219e'}
# Tous les groupes de la composition sont nommés
TITRE_GROUPE = {}
# Modèles existants retenus (prod, publiés, 2026-12-13)
EX = {
    '10d20825': ('10d20825-99e7-4e1f-9779-9323728ad792', "Retrouver le programme d'un cercle tracé"),
    '2e15c33a': ('2e15c33a-d21b-449b-ba3b-b9591db2bd1c', 'Tracer un cercle de rayon donné'),
    '2f3da9ce': ('2f3da9ce-ec43-407a-bbb9-70759bbe3027', 'Problèmes de distances à un point'),
    '3ec74bbc': ('3ec74bbc-fe33-4362-a3ad-184a6bac2649', "Milieu d'un segment"),
    '48524505': ('48524505-717f-4dd1-a69e-c9cf016406d1', 'Cercle et disque : des ensembles de points'),
    '4a86db27': ('4a86db27-ae09-4095-97a6-e29eb29927eb', 'Distance entre deux points'),
    '7d048525': ('7d048525-862b-425b-9037-c455303bd68f', 'Tracer un segment de longueur donnée'),
    'b8939937': ('b8939937-5201-406f-885a-0e5a0b5eec4e', 'Cercle, disque, rayon, diamètre, corde'),
    'c9bc598a': ('c9bc598a-ffcd-4222-98d6-96292c7be4c7', "Construire des cercles d'après un programme"),
    'f988f07a': ('f988f07a-5f4f-4740-9895-f2a675b16c9b', 'Cercle, disque, rayon, diamètre, corde, arc'),
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte), phase 0
NEUFS_PAR_BILAN = {7: ['C2', 'M1', 'C4', 'M2', 'M3'], 15: ['C6', 'M4', 'M5', 'M6']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/6e-series-cercle/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[0]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 13, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        # 48524505 ×2 sur v4 seule (composition validée) : deux tirages distincts de la même variation
        assert q <= len(variations) or ident.startswith('48524505'), (titre, q, variations)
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

doc = {'modeleDeChapitre': {'titre': 'Tracer à distance égale : le cercle',
                            'id': '8f1859d2-1577-4b24-b6be-e87e2c4a160b'},
       'grade': '6', 'niveauxAcceptes': [], 'niveauxPreparation': ['CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/6-cercle.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
