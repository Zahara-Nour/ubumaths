"""Fichier des 21 séries (+ 1 de Préparation) de « Calculer un angle sans le mesurer : les triangles » (6e),
d'après la composition validée (2026-12-15) et la phase 0 du lot des 23 modèles neufs.

Usage : python3 docs/wip/questions/series-6e-triangles-fichier.py <worktree>
  - composition : series-6e-triangles-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-15), ci-dessous ;
  - modèles neufs : scripts/questions/6e-series-triangles/ (id écrit par create-questions).
Écrit scripts/series/chapitres/6-triangles.json.

Bilan d'une partie : ses modèles existants (composition), puis chaque modèle neuf évaluable de la partie, une fois
(les cartes de cours n'y vont pas).
"""
import glob
import json
import os
import re
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-6e-triangles-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '6e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-15)
NOEUDS = {'triangles': '892e4d01-7dce-4e31-9242-046c28a418e9'}
# Modèles existants retenus (prod, publiés, 2026-12-15)
EX = {
    '0ecb0f0e': ('0ecb0f0e-f474-4bb0-b465-f23f408650d1', "Construire le cercle circonscrit à un triangle"),
    '20907b18': ('20907b18-072c-417e-8a4b-7b863104cedc', "Côtés parallèles, côtés égaux : les figures usuelles"),
    '3a888b08': ('3a888b08-c7a1-495a-845b-c7540f351c74', "Construire un triangle rectangle de côtés donnés"),
    '4e98c2d6': ('4e98c2d6-fa1b-4458-861c-2cd64d97f52e', "La somme des angles d'un triangle"),
    '5834743b': ('5834743b-875b-469c-ac4a-9640d7951a78', "Les codes : angles et longueurs égaux"),
    '5f2c283f': ('5f2c283f-244d-413a-bfc1-3f0a4479eb1e', "Nommer une figure : du triangle à l'hexagone"),
    '6108cc4c': ('6108cc4c-4ae6-48e1-976a-504cf7054c02', "Lire les codes d'une figure"),
    '7a3e2bc9': ('7a3e2bc9-bdcc-41b0-b54d-86061d0cba1d', "Calculer un angle d'un triangle"),
    'c199bf10': ('c199bf10-42bc-4b5d-b0d9-2ed669da614b', "Les médiatrices d'un triangle sont concourantes"),
    'e4b77481': ('e4b77481-eacd-43f6-bf5a-6d7e37057a79', "Les angles des triangles particuliers"),
    'ec11ca90': ('ec11ca90-97a1-43b3-b36f-65a0e2f17fc8', "Le cercle circonscrit à un triangle"),
    'f06e45e8': ('f06e45e8-45f3-48f7-8bd2-2a16ae86958f', "Construire un triangle"),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/6e-series-triangles/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 23, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def existant(m):
    id8, q, *v = m
    return item(*EX[id8], q, v[0] if v else None)


def quantite(ligne):
    """Quantité d'un neuf : « ×N » de la composition, 1 sinon ; une carte n'en a pas."""
    q = re.search(r'×(\d)\s+—', ligne)
    return int(q.group(1)) if q else 1


series = []
for s in S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · {t}' if type_ == 'review' else f'{COURT} · {g} · {t}'
    items = [existant(m) for m in s['m']]
    if type_ == 'review':
        for x in S:
            if x['p'] != p or x['t'] == 'Algorithmes':
                continue
            for ligne in x['ecrire']:
                ident, nom, carte = neufs[ligne.split('.')[0]]
                if not carte:
                    items.append(item(ident, nom, 1))
    else:
        for ligne in s['ecrire']:
            cle = ligne.split('.')[0]
            ident, nom, carte = neufs[cle]
            assert carte == ('Carte' in ligne.split('. ', 1)[1][:6]), cle
            items.append(item(ident, nom, 1 if carte else quantite(ligne)))
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle
places = {l.split('.')[0] for s in S for l in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Calculer un angle sans le mesurer : les triangles',
                            'id': '87350288-4554-4b59-8749-ea25ba527b62'},
       'grade': '6', 'niveauxPreparation': ['CM1', 'CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/6-triangles.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
