"""Fichier des 20 séries (+ 1 de Préparation) de « Faire le tour et couvrir : périmètres et aires » (6e),
d'après la composition validée (2026-12-14) et la phase 0 du lot des 30 modèles neufs.

Usage : python3 docs/wip/questions/series-6e-perimetres-aires-fichier.py <worktree>
  - composition : series-6e-perimetres-aires-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-15), ci-dessous ;
  - modèles neufs : scripts/questions/6e-series-perimetres-aires/ (id écrit par create-questions).
Écrit scripts/series/chapitres/6-perimetres-et-aires.json.

Bilan d'une partie : ses modèles existants (composition), puis chaque modèle neuf évaluable de la partie, une fois
(les cartes de cours, non évaluables, n'y vont pas), comme le compte de la composition.
"""
import glob
import json
import os
import re
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-6e-perimetres-aires-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
COURT = '6e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-15)
NOEUDS = {'Périmètres': '390f3077-a13b-4556-9e85-e304a77c71c5',
          'disque': '29609fdb-7291-4f70-9214-07b218a3fe39',
          'Aires': '8f71054a-d8a4-429f-8829-b6eead9c6cd8',
          'unités et conversions': '918e4a82-0b8a-41f4-887d-c992a31f0c38'}
# Modèles existants retenus (prod, publiés, 2026-12-15)
EX = {
    '00e255ee': ('00e255ee-0b1f-4ace-8097-d744bedfde8d', "Trouver le côté d'un carré connaissant son périmètre."),
    '01e205ed': ('01e205ed-e30a-402f-8517-fd308a2fb26a', "Calcul de l'aire d'un carré."),
    '059e3fc9': ('059e3fc9-bc87-40b4-a8d8-b37e632fd3db', "Trouver la largeur d'un rectangle."),
    '060086c8': ('060086c8-2576-4b6f-a2c1-5994b83530db', "Calcul du périmètre d'un carré."),
    '087df1a4': ('087df1a4-6e57-4121-930d-e08c744220c4', "Choisir l'unité d'aire"),
    '0d55c1de': ('0d55c1de-d67f-472f-97aa-7680fae761b4', "La formule du périmètre du rectangle"),
    '31d64c00': ('31d64c00-144e-4c0f-887f-475be9ac001e', "Aire en carreaux"),
    '36b7d2e8': ('36b7d2e8-5709-4b2e-a015-16406434cbd2', "Aire en cm² sur un quadrillage"),
    '3a6017c8': ('3a6017c8-133c-4c1c-a0b9-d49e4cb5aeb0', "Calculer le périmètre d'un polygone"),
    '3e3c05d6': ('3e3c05d6-29a2-4d69-93b0-62ddde23b74e', "Rectangles accolés"),
    '4343af4c': ('4343af4c-1549-4eb3-8471-8fd3f9233c38', "Le périmètre d'un disque est proportionnel à son diamètre"),
    '533bb8d0': ('533bb8d0-4964-42cb-b1c4-340fcfeec547', "La formule de l'aire du carré"),
    '57720668': ('57720668-5451-43ed-b965-cbe225a1b257', "Les relations entre m², dm² et cm²"),
    '60f165a8': ('60f165a8-3aba-4983-95c0-6b92b0cc6257', "Périmètres de figures composées"),
    '66f9abbf': ('66f9abbf-6e85-42ff-bf3c-af6d573491c3', "Calcul du périmètre d'un rectangle."),
    '6aef6255': ('6aef6255-ece6-456a-a90f-c249a60a48d6', "La formule de l'aire du rectangle"),
    '7a8294a4': ('7a8294a4-fdfc-4528-a65d-eb6e7da4b85f', "Aire et périmètre d'un rectangle"),
    '82748db8': ('82748db8-01fe-4c2e-86b6-4ef8c1dde805', "Convertir dans une autre unité"),
    '84648b3b': ('84648b3b-b4ae-417e-97cc-e088a985fba8', "Comparer des périmètres sans mesurer"),
    '8ac28cf5': ('8ac28cf5-dd60-47af-b7aa-a84044ec42d4', "Périmètre d'une portion de disque"),
    '9c9c7081': ('9c9c7081-addb-4c56-a1ed-fb8710dfd892', "Comparer des aires sans mesurer"),
    '9f33998e': ('9f33998e-af2a-4109-b664-10e5c9469d44', "Trouver le côté d'un carré connaissant son aire."),
    'a43667e9': ('a43667e9-410c-4a75-8536-590ec613f256', "Qu'est-ce que le périmètre ?"),
    'c26b4d4c': ('c26b4d4c-ce49-4f6b-98ec-0df2f7c4215a', "La formule du périmètre du carré"),
    'ccb4f5e5': ('ccb4f5e5-3494-4447-9f6a-3bc3b3622eab', "Connaître la formule du périmètre d'un disque"),
    'cfb4c692': ('cfb4c692-04d8-4cd9-9849-3b5cb94628e5', "Calculer le périmètre d'un disque"),
    'd6633d24': ('d6633d24-6d18-43e1-9306-e556e777178d', "Problèmes : retrouver un côté connaissant le périmètre"),
    'da2e705f': ('da2e705f-ca7b-4715-b0fc-992d440f02b5', "Relations entre les unités de longueur"),
    'fdd849f5': ('fdd849f5-56b8-4da5-82d8-37f819e3ceaf', "Calcul de l'aire d'un rectangle."),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/6e-series-perimetres-aires/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[0]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 30, len(neufs)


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
            if x['p'] != p:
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

doc = {'modeleDeChapitre': {'titre': 'Faire le tour et couvrir : périmètres et aires',
                            'id': 'd0300d34-8947-4454-82ea-350ec8423009'},
       'grade': '6', 'niveauxAcceptes': ['CM1'], 'niveauxPreparation': ['CM1', 'CM2'],
       'series': series}
out = W + '/scripts/series/chapitres/6-perimetres-et-aires.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'questions ->', out)
