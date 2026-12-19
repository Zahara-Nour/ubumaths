"""Fichier des 27 séries (+ 1 de Préparation) de « Prouver avec les angles : les triangles » (5e), d'après la
composition validée (2026-12-19) et le lot des 33 modèles neufs.

Usage : python3 docs/wip/questions/series-5e-triangles-fichier.py <worktree> [<dossier du lot>]
  - composition : series-5e-triangles-composition.py (id courts, quantités, neufs par clé C1…P6 ; quantité 0 =
    carte de cours) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-19), ci-dessous ;
  - modèles neufs : scripts/questions/5e-series-triangles/ (id écrit par create-questions), ou le dossier donné
    (copie d'essai local, ids locaux).
Écrit scripts/series/chapitres/5-triangles.json.
"""
import glob
import json
import os
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-5e-triangles-composition')
S, PREPARATION = COMPO.S, COMPO.PREPARATION

W = sys.argv[1]
LOT = sys.argv[2] if len(sys.argv) > 2 else W + '/scripts/questions/5e-series-triangles'
COURT = '5e'
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Démonstrations': ('proofs', 'typing'), 'Applications': ('applications', 'typing'),
         'Problèmes': ('problems', 'typing'), 'Algorithmes': ('algorithms', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-19). Le groupe « Tracer un triangle avec un programme » est rangé sous
# « triangles » (découpage validé), même si ses modèles sont sous Algorithmique.
NOEUDS = {'triangles': '892e4d01-7dce-4e31-9242-046c28a418e9',
          'triangle quelconque': 'c686ea35-288c-46b1-b08c-cb8e7a5d2224'}
# Modèles existants retenus (prod, publiés, 2026-12-19) : id8 → (id, titre)
EX = {
    '050cfad9': ('050cfad9-4d34-4a39-8e6c-5b0be9dbbffc', 'Choisir la figure bien codée'),
    '0b7c4059': ('0b7c4059-9ab3-48f0-86a8-1731ac53965b', "Cercle circonscrit d'un triangle particulier"),
    '15f9d78b': ('15f9d78b-f1b0-4d20-b72f-a4eb2bdeefe4', "Définition de la médiatrice d'un segment"),
    '1cc0d48a': ('1cc0d48a-c1f1-4f73-963c-bce809516519', "Cours : l'aire du carré et du rectangle"),
    '28cbee57': ('28cbee57-88e6-4180-a537-443b4963cc36', "Tracer une médiane d'un triangle"),
    '2b80162e': ('2b80162e-94fd-48ec-afa9-d4018564113d', "Les hauteurs d'un triangle sont concourantes"),
    '2f8cec2b': ('2f8cec2b-3a21-4938-a534-cae6b6314ef6', "Cours : la médiatrice d'un segment"),
    '3bdd5e93': ('3bdd5e93-5ae6-4ece-af6a-0138527fcf56', "Méthode : les angles d'un triangle isocèle"),
    '3ec74bbc': ('3ec74bbc-fe33-4362-a3ad-184a6bac2649', "Milieu d'un segment"),
    '4a1e0767': ('4a1e0767-7d1a-416c-aff4-9818165924e3', "Trouver la base d'un triangle quelconque."),
    '500804ed': ('500804ed-d34a-4a3a-b21a-a7d8de298b3b', 'Quelle est la médiane issue de A ?'),
    '5969f1a7': ('5969f1a7-1f27-43d8-b7e5-f5376f5f6f8c', 'Cours : le cercle circonscrit à un triangle'),
    '5e39bc16': ('5e39bc16-4e80-41bd-ad60-9e2edee8b284', "Cours : la somme des angles d'un triangle"),
    '62736560': ('62736560-5e11-4a96-a88a-0f5aa4a240ef', "Méthode : trouver le troisième angle d'un triangle"),
    '66b4d4ed': ('66b4d4ed-f238-4075-b339-5c09c1e89592', 'Tracer la perpendiculaire à une droite par un point'),
    '6aef6255': ('6aef6255-ece6-456a-a90f-c249a60a48d6', "La formule de l'aire du rectangle"),
    '6bf0a792': ('6bf0a792-4b71-4117-af9d-1fcbce1ca65c', "Le troisième angle d'un triangle"),
    '6e7cab1e': ('6e7cab1e-90bf-4af5-a4ad-488ede78c168', 'Vrai ou faux : construire un triangle'),
    '72ac333e': ('72ac333e-4d40-44d3-bd27-25e8fd775729', "Calcul de l'aire d'un triangle quelconque."),
    '74faa0b3': ('74faa0b3-b2c0-4705-815c-370b86faa17f', 'Méthode : quels instruments pour construire un triangle ?'),
    '7a3e2bc9': ('7a3e2bc9-bdcc-41b0-b54d-86061d0cba1d', "Calculer un angle d'un triangle"),
    '7b64a012': ('7b64a012-8fa8-4a3b-b737-79f5d43ead66', "Cours : le milieu d'un segment"),
    '80bfd3d6': ('80bfd3d6-4812-4624-8b45-7017a0470aa8', 'Quelle est la hauteur issue de A ?'),
    '91c0f9a0': ('91c0f9a0-3c4d-4ee1-86be-aed4b02b38fa', "Trouver la hauteur d'un triangle quelconque."),
    '9c4db29c': ('9c4db29c-15da-4695-ad94-9c528281abb1', 'Problème : deux triangles côte à côte'),
    '9dc37ad2': ('9dc37ad2-1b22-40dc-ade2-8b486328a66b', "Tracer une hauteur d'un triangle"),
    '9e90342c': ('9e90342c-2426-4f9f-93bd-f4e6dd3d6670', 'Propriété caractéristique de la médiatrice'),
    'ab48749e': ('ab48749e-434f-4bc6-8b9f-84947931ffaa', "Vrai ou faux : la somme des angles d'un triangle"),
    'b9060b9c': ('b9060b9c-cb7a-4256-9f6d-ef3f04d1080a', 'Cours : construire un triangle'),
    'd006d936': ('d006d936-c7a9-431f-819e-2f06da722c0e', "Trouver le deuxième côté de l'angle droit."),
    'd8991c01': ('d8991c01-e90b-482e-8daf-3b19cd623248', 'Hauteurs et médianes des triangles particuliers'),
    'd8e6cefc': ('d8e6cefc-2747-4efb-b721-c0bbc69937c6', 'Cours : les angles des triangles particuliers'),
    'eb816ebf': ('eb816ebf-b7fb-4d11-b19b-5029a7b1a242', "Méthode : les angles aigus d'un triangle rectangle"),
    'ec11ca90': ('ec11ca90-97a1-43b3-b36f-65a0e2f17fc8', 'Le cercle circonscrit à un triangle'),
    'ec60179c': ('ec60179c-9ad7-4876-901a-8f52ee888d31', 'Méthode : trois longueurs donnent-elles un triangle ?'),
    'f06e45e8': ('f06e45e8-45f3-48f7-8bd2-2a16ae86958f', 'Construire un triangle'),
    'f3ae46e9': ('f3ae46e9-f305-429e-b9e9-f33d0062b7f0', "Calcul de l'aire d'un triangle rectangle."),
    'f4f9235d': ('f4f9235d-30d3-4beb-8caa-0117834d2a9d', 'Méthode : calculer un angle avant de construire'),
}

neufs = {}
for f in sorted(glob.glob(LOT + '/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[1]
    neufs[cle] = (d['id'], d['title'], bool(d.get('options', {}).get('courseCard')))
assert len(neufs) == 33, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def existant(m):
    id8, q, *v = m
    return item(*EX[id8], q or 1, v[0] if v else None)


series = []
for s in S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    titre = f'{COURT} · {p} · Bilan' if type_ == 'review' else f'{COURT} · {g} · {t}'
    items = [existant(m) for m in s['m']]
    for cle, q, _ in s['ecrire']:
        ident, nom, carte = neufs[cle]
        assert not (carte and type_ == 'review'), (cle, titre)
        items.append(item(ident, nom, 1 if carte else q))
    series.append({'title': titre, 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle ; aucun titre en double
places = {cle for s in S for cle, _, _ in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']
titres = [s['title'] for s in series]
assert len(titres) == len(set(titres))

for prep in PREPARATION:
    series.append({'title': f"{COURT} · Préparation · {prep['titre']}", 'section': 'Préparation',
                   'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': 'Prouver avec les angles : les triangles',
                            'id': 'd54c9a30-cf75-4da0-9823-438ebad11eb3'},
       'grade': '5', 'niveauxAcceptes': ['6'], 'niveauxPreparation': ['6', 'CM2', 'CM1'],
       'series': series}
out = W + '/scripts/series/chapitres/5-triangles.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
