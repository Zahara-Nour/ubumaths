"""Fichier des 17 séries (+ 1 de Préparation) de « Construire en miroir : médiatrice et symétrie axiale » (6e),
d'après la composition validée (2026-12-14) et la phase 0 du lot des 20 modèles neufs.

Usage : python3 docs/wip/questions/series-6e-symetrie-fichier.py <worktree>
  - composition : series-6e-symetrie-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-14), ci-dessous ;
  - modèles neufs : scripts/questions/6e-series-symetrie/ (id écrit par create-questions).
Écrit scripts/series/chapitres/6-mediatrice-et-symetrie-axiale.json.
"""
import glob
import json
import os
import re
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-6e-symetrie-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '6e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Algorithmes': ('algorithms', 'typing'), 'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-14)
NOEUDS = {'médiatrice et bissectrice': '4f60ebf4-e50e-4488-97fd-e3f050cf3f40',
          'Symétrie axiale': '4ca0318e-b40f-496c-8ce4-003b3bfb7be0'}
# Tous les groupes de la composition sont nommés
TITRE_GROUPE = {}
# Modèles existants retenus (prod, publiés, 2026-12-14)
EX = {
    '0cb5aa4f': ('0cb5aa4f-f1b2-4a34-befa-6c7c0903d172', 'Le symétrique, axe sur une diagonale'),
    '15f9d78b': ('15f9d78b-f1b0-4d20-b72f-a4eb2bdeefe4', "Définition de la médiatrice d'un segment"),
    '1b2ed3a5': ('1b2ed3a5-7080-4bd2-8c0d-962df1814cf7', 'Problèmes avec la médiatrice'),
    '44b44f53': ('44b44f53-50fb-4121-a9be-f7e4aa6bfa7c', "Retrouver l'image d'une figure dans un pavage"),
    '5110b71f': ('5110b71f-a5dd-4714-a734-f9d091c475d7', 'Reconnaître deux figures symétriques'),
    '54c0f87f': ('54c0f87f-748c-4286-95d4-f0b8a49d5c08', 'Ces droites sont-elles perpendiculaires ?'),
    '59694d66': ('59694d66-a33e-44c6-bc80-fef29871d7ac', "Construire le symétrique d'une figure"),
    '62f506d2': ('62f506d2-b56e-4df8-bf32-e0d4427db0eb', 'Placer les symétriques de points'),
    '66b4d4ed': ('66b4d4ed-f238-4075-b339-5c09c1e89592', 'Tracer la perpendiculaire à une droite par un point'),
    '74e6d19d': ('74e6d19d-8d55-44b6-a3d0-48735a25f2bf', 'Compléter une figure pour la rendre symétrique'),
    '9e83ea34': ('9e83ea34-494f-4fd5-b270-8e5f3d087d1d', "Le symétrique d'un point par rapport à une droite"),
    '9e90342c': ('9e90342c-2426-4f9f-93bd-f4e6dd3d6670', 'Propriété caractéristique de la médiatrice'),
    'c52b5ea3': ('c52b5ea3-361f-42dd-b1dc-4989b19765fb', "Tracer la médiatrice d'un segment sur quadrillage"),
    'e781301f': ('e781301f-8e34-42e3-8fdd-c311b7f0995b', "Nommer l'image d'une figure par une symétrie axiale"),
    'e9b966de': ('e9b966de-109a-4238-baaf-5b6782c72b5c', 'Propriétés de la symétrie axiale'),
    'eadf2049': ('eadf2049-599d-40bf-ab90-9091dbf38f1d', 'Calculer avec la médiatrice'),
    'ed444b1d': ('ed444b1d-6cba-402a-99f7-6dee2f5fc1dd', "Construire la médiatrice d'un segment"),
    'f521ccf8': ('f521ccf8-e812-40c4-ad47-5e2b43ccc1ff', 'Les axes de symétrie des figures usuelles'),
}
# Bilans : chaque neuf évaluable de la partie une fois (jamais une carte), composition validée
NEUFS_PAR_BILAN = {8: ['C2', 'M1', 'M2', 'M3', 'M4', 'C4', 'M5', 'M6', 'P1'],
                   17: ['C6', 'M7', 'M8', 'M9', 'M10', 'C8', 'M11']}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/6e-series-symetrie/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[0]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 20, len(neufs)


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

doc = {'modeleDeChapitre': {'titre': 'Construire en miroir : médiatrice et symétrie axiale',
                            'id': '83723d23-7e58-4882-905b-e78916866a9a'},
       'grade': '6', 'niveauxAcceptes': [], 'niveauxPreparation': ['CM1', 'CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/6-mediatrice-et-symetrie-axiale.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
