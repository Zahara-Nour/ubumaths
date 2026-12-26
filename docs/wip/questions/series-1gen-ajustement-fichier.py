"""Fichier des 23 séries (22 + 1 de Préparation) de « Prévoir à partir de données : l'ajustement affine »
(1re générale), d'après la composition validée (2026-12-15) et la phase 0 du lot des 9 modèles neufs.

Usage : python3 docs/wip/questions/series-1gen-ajustement-fichier.py <worktree>
  - composition : series-1gen-ajustement-composition.py (id courts, quantités, variations, Préparation) ;
  - modèles existants : ids et titres lus en prod (lecture seule, 2026-12-15), ci-dessous ;
  - modèles neufs : scripts/questions/1gen-series-ajustement/ (id écrit par create-questions).
Écrit scripts/series/chapitres/1_GEN-ajustement.json.

Bilan d'une partie : ses modèles existants (composition), puis chaque modèle neuf de la partie, une fois, sauf la
carte de cours C4.
"""
import glob
import json
import os
import re
import sys
from importlib import import_module

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
COMPO = import_module('series-1gen-ajustement-composition')
S, PREPARATION, NIVEAU = COMPO.S, COMPO.PREPARATION, COMPO.NIVEAU

W = sys.argv[1]
TYPES = {'Cours': ('course', 'flash'), 'Méthodes': ('methods', 'typing'),
         'Applications': ('applications', 'typing'), 'Problèmes': ('problems', 'typing'),
         'Bilan': ('review', 'interactive')}
# Nœuds de l'arbre (prod, 2026-12-15)
NOEUDS = {"tableau croisé d'effectifs": '20901f3c-0801-4b82-9701-2bc81b72d608',
          'fréquences marginales et conditionnelles': '794d04f6-7bf8-4694-9f1e-95e462adfe1c',
          'Tableaux croisés': '6924738e-9806-4033-98a9-44a4b9ff2a78',
          'Représenter des données': 'd5f49f81-c74a-4e91-a2ec-405f6962c296',
          'Statistiques': 'e00fbb8a-3363-4fdf-9881-420651325080',
          'nuage de points': 'e3b66731-139d-42ef-9ba5-71cfa5bcc03c',
          'point moyen': '18fac696-97b0-4c0f-9577-2491f4fb0262',
          'ajustement affine': '61aaeaa9-33cf-4147-bc08-ce66e50c5ec4',
          'Statistique à deux variables': '492d0ee4-d488-4a34-877d-6c569bbd881d'}
# Modèles existants retenus (prod, publiés, 2026-12-15)
EX = {
    '1c65d58e': ('1c65d58e-8596-4e11-b917-6c8a86d8ef0f', 'Statistique à deux variables : coordonnées du point moyen'),
    '2405ca31': ('2405ca31-d856-454d-9e1e-682ec371e088', "Tableau croisé d'après des données brutes"),
    '2e898e54': ('2e898e54-bad7-4a92-b5ca-5d40561ca24d', 'Formules du tableur pour un tableau croisé'),
    '387e71e4': ('387e71e4-7207-4464-b638-94c97183cce5', 'Méthode : quelle démarche pour estimer avec un ajustement ?'),
    '3fec6b41': ('3fec6b41-b401-430b-b602-017bd51e5f10', 'Déterminer un ajustement affine'),
    '45a3c8bd': ('45a3c8bd-f01b-407b-974f-b9fd1cd89313', "Cours : proportion d'une partie dans un tout"),
    '49d6cb57': ('49d6cb57-9866-4a3c-8753-9b8c8b466dbb', "Cours : le point moyen d'un nuage (carte)"),
    '49fac266': ('49fac266-f622-4ef5-8a2b-5638ca5a4c99', "Ajustement affine : interpréter le coefficient directeur et l'ordonnée à l'origine"),
    '4f328c8c': ('4f328c8c-16c8-40b0-b192-bc2eaa94a867', "Le point moyen d'un nuage de points"),
    '526af634': ('526af634-88af-4625-a915-2756dbf8e1d4', 'Méthode : proportion, partie ou tout, quel calcul'),
    '583d6552': ('583d6552-e822-4a11-9404-646ada03c82b', 'Cours : interpoler et extrapoler avec un ajustement (carte)'),
    '5b3bef9f': ('5b3bef9f-f2b0-49e0-8b15-9ef7d19c9c4b', 'Effectifs, proportions et pourcentages'),
    '62105594': ('62105594-17b0-4a0e-91e1-f5be360db13f', 'Calculer une fréquence marginale'),
    '7461bb44': ('7461bb44-6811-4f56-9397-6fb3ff82c1b9', 'Lire un nuage de points'),
    '7c28efae': ('7c28efae-186e-4248-931a-8ed79b5776a5', 'Vocabulaire statistique : population, caractère'),
    '89e928a4': ('89e928a4-e0bf-4ba7-a3b8-46ff8abae375', 'Compléter un tableau croisé par les effectifs'),
    '8a679d73': ('8a679d73-d155-44cd-88b4-9ec9f45c3dff', 'Méthode : moyenne, que faire ?'),
    '9852d62c': ('9852d62c-4109-4155-aa56-afef8c72d923', "Angle d'un secteur d'un diagramme circulaire"),
    '9bedbaf4': ('9bedbaf4-d5d1-4464-947d-19b8946452ab', "Comparer deux groupes à l'aide de diagrammes"),
    'a573d517': ('a573d517-be46-442b-a298-03469d286e79', 'Droite de régression donnée par la calculatrice : estimer une valeur'),
    'a625b2ba': ('a625b2ba-ddd4-4131-88d5-eddf0e875bcf', "Cours : point moyen d'un nuage (choix)"),
    'b6ab5599': ('b6ab5599-6995-4eea-9701-cde577c43541', 'Compléter un tableau croisé avec une fréquence conditionnelle'),
    'ba16b4f4': ('ba16b4f4-65d2-4850-8a9c-2b543f8cb379', 'Reconnaître une fréquence conditionnelle'),
    'c2497d96': ('c2497d96-498e-463a-82a0-611705a6e249', 'Moyenne pondérée'),
    'd64946e4': ('d64946e4-9383-484b-a9e8-41c9d8e208c3', 'Reconnaître une fréquence marginale'),
    'd751d7b3': ('d751d7b3-f0b5-443f-9446-d922cc616aae', 'Cours : moyenne, vrai ou faux'),
    'eb0dcd85': ('eb0dcd85-af63-442c-9bf4-3848b15891ea', "Lire un tableau croisé d'effectifs"),
    'ed96107e': ('ed96107e-a0ba-49a2-afad-e5c75d5c4c3e', 'Calculer une fréquence conditionnelle'),
    'ef8ade24': ('ef8ade24-f79c-4bd8-b51c-77852ed0496c', 'Interpolation ou extrapolation ?'),
    'f00a198a': ('f00a198a-2792-453a-90e4-ad48517c4077', "Cours : le nuage de points d'une série à deux variables (carte)"),
    'f3cb0c7a': ('f3cb0c7a-5fa9-4578-ba55-769581dcc64b', 'Représenter une série à deux variables par un nuage de points'),
    'ffabe2ce': ('ffabe2ce-50b2-4e99-ac9f-f58f66cc004e', 'Problème : extrapoler avec un ajustement affine'),
}

neufs = {}
for f in sorted(glob.glob(W + '/scripts/questions/1gen-series-ajustement/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    cle = os.path.basename(f).split('-')[0]
    neufs[cle] = (d['id'], d['title'])
assert len(neufs) == 9, len(neufs)


def item(ident, titre, q, variations=None):
    it = {'modele': titre, 'templateId': ident, 'quantity': q, 'delay': 0}
    if variations is not None:
        assert q <= len(variations), (titre, q, variations)
        it['variations'] = variations
    return it


def existant(m):
    id8, q, *v = m
    return item(*EX[id8], q, v[0] if v else None)


def neuf(ligne, q):
    return item(*neufs[ligne.split(' ')[0]], q)


series = []
for s in S:
    p, g, t, r = s['p'], s['g'], s['t'], s['r']
    type_, forme = TYPES[t]
    items = [existant(m) for m in s['m']]
    if type_ == 'review':
        items += [neuf(l, 1) for x in S if x['p'] == p for l in x['ecrire']
                  if l.split(' ')[0] not in COMPO.CARTES]
    else:
        items += [neuf(l, COMPO.NEUFS[l.split(' ')[0]]) for l in s['ecrire']]
    series.append({'title': COMPO.titre(s), 'series_type': type_, 'notion': r, 'notion_node_id': NOEUDS[r],
                   'group_name': g, 'part_name': p, 'form': forme, 'items': items})

# Tous les neufs placés ; chaque série sans doublon de modèle
places = {l.split(' ')[0] for s in S for l in s['ecrire']}
assert places == set(neufs), set(neufs) ^ places
for s in series:
    ids = [i['templateId'] for i in s['items']]
    assert len(ids) == len(set(ids)), s['title']

for prep in PREPARATION:
    series.append({'title': prep['titre'], 'section': 'Préparation', 'items': [existant(m) for m in prep['m']]})

doc = {'modeleDeChapitre': {'titre': "Prévoir à partir de données : l'ajustement affine",
                            'id': 'd2bf309e-47fa-4bb4-a7b5-f1a09ba978f5'},
       'grade': '1_GEN', 'niveauxAcceptes': ['1_TECHNO', '2', '4', 'T_COMP'], 'niveauxPreparation': ['2', '4'],
       'series': series}
out = W + '/scripts/series/chapitres/1_GEN-ajustement.json'
with open(out, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent='\t')
    f.write('\n')
for s in series:
    print(f"{sum(i['quantity'] for i in s['items']):3}  {s['title']}")
print(len(series), 'séries,', sum(i['quantity'] for s in series for i in s['items']), 'items ->', out)
